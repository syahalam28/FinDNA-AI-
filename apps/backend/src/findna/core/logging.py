"""Re-export platform logging for backwards compatibility."""

from findna.platform.logging import (
    JSONFormatter,
    StructuredLoggerAdapter,
    correlation_id_ctx,
    get_logger,
    mask_pii,
    setup_logging,
    user_id_ctx,
)

__all__ = [
    "JSONFormatter",
    "StructuredLoggerAdapter",
    "correlation_id_ctx",
    "get_logger",
    "mask_pii",
    "setup_logging",
    "user_id_ctx",
]
