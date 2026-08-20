"""Correlation ID & Request Timing Middleware."""

import time
import uuid

from starlette.middleware.base import BaseHTTPMiddleware, RequestResponseEndpoint
from starlette.requests import Request
from starlette.responses import Response

from findna.platform.logging import correlation_id_ctx, get_logger, user_id_ctx

logger = get_logger(__name__)


class CorrelationIdMiddleware(BaseHTTPMiddleware):
    """
    Middleware that ensures every request has a correlation ID,
    records execution latency, and attaches standard tracking headers to responses.
    """

    async def dispatch(self, request: Request, call_next: RequestResponseEndpoint) -> Response:
        # Extract or generate correlation ID
        correlation_id = request.headers.get("X-Correlation-ID")
        if not correlation_id:
            correlation_id = str(uuid.uuid4())

        user_id = request.headers.get("X-User-ID")

        # Set context variables
        token_corr = correlation_id_ctx.set(correlation_id)
        token_user = user_id_ctx.set(user_id)

        start_time = time.perf_counter()

        # Log request start
        logger.info(
            f"HTTP {request.method} {request.url.path} started",
            extra={
                "operation": "http_request",
                "http_method": request.method,
                "http_path": request.url.path,
                "client_ip": request.client.host if request.client else None,
            },
        )

        try:
            response = await call_next(request)
            duration_ms = round((time.perf_counter() - start_time) * 1000, 2)

            # Attach headers
            response.headers["X-Correlation-ID"] = correlation_id
            response.headers["X-Response-Time-Ms"] = str(duration_ms)

            # Log request completion
            logger.info(
                f"HTTP {request.method} {request.url.path} completed with {response.status_code}",
                extra={
                    "operation": "http_request_complete",
                    "status_code": response.status_code,
                    "duration_ms": duration_ms,
                },
            )
            return response

        except Exception as exc:
            duration_ms = round((time.perf_counter() - start_time) * 1000, 2)
            logger.exception(
                f"HTTP {request.method} {request.url.path} unhandled exception",
                extra={
                    "operation": "http_request_error",
                    "duration_ms": duration_ms,
                    "error": str(exc),
                },
            )
            raise
        finally:
            correlation_id_ctx.reset(token_corr)
            user_id_ctx.reset(token_user)
