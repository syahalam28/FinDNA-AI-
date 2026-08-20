"""Structured JSON Logger with Correlation ID Tracing & PII Scrubbing."""

import contextvars
import json
import logging
import sys
from collections.abc import MutableMapping
from datetime import UTC, datetime
from typing import Any

# Context variables for distributed tracing across async operations
correlation_id_ctx: contextvars.ContextVar[str] = contextvars.ContextVar(
    "correlation_id", default="unknown-trace"
)
user_id_ctx: contextvars.ContextVar[str | None] = contextvars.ContextVar("user_id", default=None)

PII_KEYS = {"password", "secret", "token", "nric", "credit_card", "cvv", "auth_token", "api_key"}


def mask_pii(data: Any) -> Any:
    """Recursively scrub sensitive PII keys from dictionary structures."""
    if isinstance(data, dict):
        cleaned: dict[str, Any] = {}
        for k, v in data.items():
            if any(pii_term in str(k).lower() for pii_term in PII_KEYS):
                cleaned[str(k)] = "[REDACTED_PII]"
            else:
                cleaned[str(k)] = mask_pii(v)
        return cleaned
    elif isinstance(data, list):
        return [mask_pii(item) for item in data]
    return data


class JSONFormatter(logging.Formatter):
    """Custom logging formatter that outputs log records as structured JSON."""

    def format(self, record: logging.LogRecord) -> str:
        log_data: dict[str, Any] = {
            "timestamp": datetime.now(UTC).isoformat(),
            "level": record.levelname,
            "logger": record.name,
            "message": record.getMessage(),
            "correlation_id": getattr(record, "correlation_id", correlation_id_ctx.get()),
        }

        user_id = getattr(record, "user_id", user_id_ctx.get())
        if user_id:
            log_data["user_id"] = user_id

        # Merge custom extra attributes
        for key, value in record.__dict__.items():
            if key not in {
                "name",
                "msg",
                "args",
                "levelname",
                "levelno",
                "pathname",
                "filename",
                "module",
                "exc_info",
                "exc_text",
                "stack_info",
                "lineno",
                "funcName",
                "created",
                "msecs",
                "relativeCreated",
                "thread",
                "threadName",
                "processName",
                "process",
                "message",
                "correlation_id",
                "user_id",
            }:
                log_data[key] = mask_pii(value)

        if record.exc_info:
            log_data["exception"] = self.formatException(record.exc_info)

        return json.dumps(log_data, default=str)


class StructuredLoggerAdapter(logging.LoggerAdapter):
    """Logger adapter that automatically attaches correlation_id and user_id."""

    def process(
        self, msg: Any, kwargs: MutableMapping[str, Any]
    ) -> tuple[Any, MutableMapping[str, Any]]:
        extra = kwargs.setdefault("extra", {})
        if "correlation_id" not in extra:
            extra["correlation_id"] = correlation_id_ctx.get()
        if "user_id" not in extra and user_id_ctx.get() is not None:
            extra["user_id"] = user_id_ctx.get()
        return msg, kwargs


def setup_logging(level: str = "INFO") -> None:
    """Configures the root logger with JSONFormatter."""
    root_logger = logging.getLogger()
    root_logger.setLevel(getattr(logging, level.upper(), logging.INFO))

    # Remove existing handlers to avoid duplicates
    for handler in root_logger.handlers[:]:
        root_logger.removeHandler(handler)

    handler = logging.StreamHandler(sys.stdout)
    handler.setFormatter(JSONFormatter())
    root_logger.addHandler(handler)


def get_logger(name: str) -> StructuredLoggerAdapter:
    """Returns a structured logger adapter for the given module name."""
    logger = logging.getLogger(name)
    return StructuredLoggerAdapter(logger, {})
