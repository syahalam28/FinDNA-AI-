"""FastAPI Application Factory with Middleware, CORS, and Exception Handlers."""

from collections.abc import AsyncGenerator
from contextlib import asynccontextmanager

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from sqlalchemy.ext.asyncio import AsyncEngine

from findna.platform.config import Settings, get_settings
from findna.platform.database import init_db
from findna.platform.exceptions import register_exception_handlers
from findna.platform.logging import get_logger, setup_logging
from findna.platform.middleware import CorrelationIdMiddleware

logger = get_logger(__name__)


def create_app(settings: Settings | None = None, engine: AsyncEngine | None = None) -> FastAPI:
    """
    Creates and configures a FastAPI application instance with lifespan management,
    CORS, structured logging, correlation ID tracking, and RFC 7807 error handlers.
    """
    if settings is None:
        settings = get_settings()

    setup_logging(level="DEBUG" if settings.debug else "INFO")

    @asynccontextmanager
    async def lifespan(app: FastAPI) -> AsyncGenerator[None, None]:
        logger.info(
            f"Starting {settings.app_name} v{settings.app_version} in {settings.environment} environment",
            extra={"operation": "app_startup"},
        )
        if engine is not None:
            logger.info("Initializing database schema...", extra={"operation": "db_init"})
            await init_db(engine)
            logger.info("Database schema initialized.", extra={"operation": "db_init_complete"})
        yield
        logger.info("Shutting down FinDNA AI application...", extra={"operation": "app_shutdown"})
        if engine is not None:
            await engine.dispose()
            logger.info("Database engine connections disposed.", extra={"operation": "db_dispose"})

    app = FastAPI(
        title=settings.app_name,
        version=settings.app_version,
        description="FinDNA AI - Gamified Behavioral Financial Assessment Platform for CIMB Bank",
        lifespan=lifespan,
        docs_url="/docs",
        redoc_url="/redoc",
        openapi_url="/openapi.json",
    )

    # Register Middlewares (Order matters: outer wraps inner)
    app.add_middleware(CorrelationIdMiddleware)
    app.add_middleware(
        CORSMiddleware,
        allow_origins=settings.cors_origins,
        allow_credentials=True,
        allow_methods=["*"],
        allow_headers=["*"],
        expose_headers=["X-Correlation-ID", "X-Response-Time-Ms"],
    )

    # Register standard RFC 7807 problem exception handlers
    register_exception_handlers(app)

    return app
