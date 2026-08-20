"""Re-export platform config for backwards compatibility."""

from findna.platform.config import Settings, get_settings

__all__ = ["Settings", "get_settings"]

# apps/backend/src/findna/core/config.py

# Tambahkan http://localhost:3005 dan http://127.0.0.1:3005 ke daftar origins
CORS_ORIGINS: list[str] = [
    "http://localhost:3000",
    "http://localhost:3005",
    "http://127.0.0.1:3000",
    "http://127.0.0.1:3005",
]
