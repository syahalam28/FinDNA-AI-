"""Tests for Platform Configuration."""

from findna.platform.config import Settings, get_settings


def test_default_settings() -> None:
    """Verifies default settings are initialized properly."""
    settings = Settings()
    assert settings.app_name == "FinDNA AI Backend"
    assert settings.environment == "development"
    assert "sqlite+aiosqlite" in settings.database_url
    assert "http://localhost:3000" in settings.cors_origins


def test_custom_settings_override() -> None:
    """Verifies environment settings can be customized."""
    settings = Settings(
        app_name="Custom FinDNA",
        environment="staging",
        debug=True,
    )
    assert settings.app_name == "Custom FinDNA"
    assert settings.environment == "staging"
    assert settings.debug is True


def test_get_settings_caching() -> None:
    """Verifies get_settings returns a cached instance."""
    s1 = get_settings()
    s2 = get_settings()
    assert s1 is s2
