"""Re-export platform exceptions for backwards compatibility."""

from findna.platform.exceptions import (
    ErrorItem,
    ErrorResponse,
    FinDNAException,
    NotFoundException,
    ValidationException,
    register_exception_handlers,
)

__all__ = [
    "ErrorItem",
    "ErrorResponse",
    "FinDNAException",
    "NotFoundException",
    "ValidationException",
    "register_exception_handlers",
]
