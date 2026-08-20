"""Re-export platform middleware for backwards compatibility."""

from findna.platform.middleware import CorrelationIdMiddleware

__all__ = ["CorrelationIdMiddleware"]
