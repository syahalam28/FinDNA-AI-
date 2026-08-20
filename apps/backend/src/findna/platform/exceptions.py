"""RFC 7807 Aligned Application Exceptions and Exception Handlers."""

from datetime import UTC, datetime

from fastapi import FastAPI, HTTPException, Request, status
from fastapi.exceptions import RequestValidationError
from fastapi.responses import JSONResponse
from pydantic import BaseModel, ConfigDict, Field

from findna.platform.logging import correlation_id_ctx, get_logger

logger = get_logger(__name__)


class ErrorItem(BaseModel):
    model_config = ConfigDict(frozen=True)
    field: str | None = Field(default=None, description="Path to invalid property")
    issue: str = Field(..., description="Machine-readable error issue code")
    message: str = Field(..., description="Human-readable explanation of the issue")


class ErrorResponse(BaseModel):
    model_config = ConfigDict(frozen=True)
    type: str = Field(..., description="URI reference identifying the problem type")
    title: str = Field(..., description="Short, human-readable summary of problem")
    status: int = Field(..., description="HTTP status code")
    detail: str = Field(..., description="Human-readable explanation specific to this occurrence")
    instance: str = Field(..., description="URI reference identifying the specific occurrence")
    code: str = Field(..., description="Internal system error code")
    correlation_id: str = Field(..., description="Distributed tracing UUID")
    timestamp: datetime = Field(default_factory=lambda: datetime.now(UTC))
    errors: list[ErrorItem] = Field(
        default_factory=list, description="List of granular validation errors"
    )


class FinDNAException(Exception):
    """Base exception for all FinDNA domain errors."""

    def __init__(
        self,
        title: str,
        detail: str,
        status_code: int = status.HTTP_500_INTERNAL_SERVER_ERROR,
        code: str = "INTERNAL_ERROR",
        errors: list[ErrorItem] | None = None,
        type_uri: str = "https://errors.cimb.findna.ai/v1/internal-error",
    ) -> None:
        super().__init__(detail)
        self.title = title
        self.detail = detail
        self.status_code = status_code
        self.code = code
        self.errors = errors or []
        self.type_uri = type_uri


class NotFoundException(FinDNAException):
    def __init__(
        self,
        resource: str = "Resource",
        identifier: str = "",
        detail: str | None = None,
        error_code: str | None = None,
    ) -> None:
        actual_detail = detail or f"{resource} '{identifier}' does not exist or cannot be accessed."
        actual_code = error_code or (f"{resource.upper()}_NOT_FOUND" if identifier else "NOT_FOUND")
        super().__init__(
            title=f"{resource} Not Found" if identifier else "Not Found",
            detail=actual_detail,
            status_code=status.HTTP_404_NOT_FOUND,
            code=actual_code,
            type_uri="https://errors.cimb.findna.ai/v1/not-found",
        )


class ConflictException(FinDNAException):
    def __init__(self, detail: str, error_code: str = "CONFLICT") -> None:
        super().__init__(
            title="Resource Conflict",
            detail=detail,
            status_code=status.HTTP_409_CONFLICT,
            code=error_code,
            type_uri="https://errors.cimb.findna.ai/v1/conflict",
        )


class ValidationException(FinDNAException):
    def __init__(
        self,
        detail: str,
        error_code: str = "VALIDATION_ERROR",
        errors: list[ErrorItem] | None = None,
    ) -> None:
        super().__init__(
            title="Validation Error",
            detail=detail,
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            code=error_code,
            errors=errors or [],
            type_uri="https://errors.cimb.findna.ai/v1/validation-error",
        )


def register_exception_handlers(app: FastAPI) -> None:
    """Registers standard RFC 7807 exception handlers on the FastAPI application."""

    @app.exception_handler(FinDNAException)
    async def findna_exception_handler(request: Request, exc: FinDNAException) -> JSONResponse:
        correlation_id = correlation_id_ctx.get()
        payload = ErrorResponse(
            type=exc.type_uri,
            title=exc.title,
            status=exc.status_code,
            detail=exc.detail,
            instance=request.url.path,
            code=exc.code,
            correlation_id=correlation_id,
            errors=exc.errors,
        )
        return JSONResponse(status_code=exc.status_code, content=payload.model_dump(mode="json"))

    @app.exception_handler(RequestValidationError)
    async def validation_exception_handler(
        request: Request, exc: RequestValidationError
    ) -> JSONResponse:
        correlation_id = correlation_id_ctx.get()
        error_items: list[ErrorItem] = []
        for error in exc.errors():
            loc = ".".join(str(x) for x in error.get("loc", []))
            error_items.append(
                ErrorItem(
                    field=loc,
                    issue=error.get("type", "invalid_value"),
                    message=error.get("msg", "Invalid value"),
                )
            )

        payload = ErrorResponse(
            type="https://errors.cimb.findna.ai/v1/validation-error",
            title="Invalid Request Body or Parameters",
            status=status.HTTP_422_UNPROCESSABLE_ENTITY,
            detail="The request failed schema validation constraints.",
            instance=request.url.path,
            code="UNPROCESSABLE_ENTITY",
            correlation_id=correlation_id,
            errors=error_items,
        )
        return JSONResponse(
            status_code=status.HTTP_422_UNPROCESSABLE_ENTITY,
            content=payload.model_dump(mode="json"),
        )

    @app.exception_handler(HTTPException)
    async def http_exception_handler(request: Request, exc: HTTPException) -> JSONResponse:
        correlation_id = correlation_id_ctx.get()
        payload = ErrorResponse(
            type="https://errors.cimb.findna.ai/v1/http-error",
            title="HTTP Exception",
            status=exc.status_code,
            detail=str(exc.detail),
            instance=request.url.path,
            code=f"HTTP_{exc.status_code}",
            correlation_id=correlation_id,
            errors=[],
        )
        return JSONResponse(status_code=exc.status_code, content=payload.model_dump(mode="json"))

    @app.exception_handler(Exception)
    async def generic_exception_handler(request: Request, exc: Exception) -> JSONResponse:
        correlation_id = correlation_id_ctx.get()
        logger.exception(f"Unhandled server error on {request.url.path}: {exc}")
        payload = ErrorResponse(
            type="https://errors.cimb.findna.ai/v1/internal-server-error",
            title="Internal Server Error",
            status=status.HTTP_500_INTERNAL_SERVER_ERROR,
            detail="An unexpected error occurred while processing your request. Please reference correlation_id.",
            instance=request.url.path,
            code="INTERNAL_SERVER_ERROR",
            correlation_id=correlation_id,
            errors=[],
        )
        return JSONResponse(
            status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
            content=payload.model_dump(mode="json"),
        )
