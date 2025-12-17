"""Global exception handler middleware."""

from fastapi import Request, status
from fastapi.responses import JSONResponse

from src.domain.exceptions import (
    DomainException,
    InvalidCredentialsError,
    InvalidEmailError,
    InvalidPhoneNumberError,
    InvalidVerificationTokenError,
    UserAlreadyExistsError,
    UserNotFoundError,
    UserNotVerifiedError,
    VerificationTokenExpiredError,
)


async def domain_exception_handler(request: Request, exc: DomainException) -> JSONResponse:
    """Handle domain exceptions and convert to HTTP responses."""
    
    # Map domain exceptions to HTTP status codes
    exception_map = {
        UserAlreadyExistsError: (status.HTTP_409_CONFLICT, "User already exists"),
        UserNotFoundError: (status.HTTP_404_NOT_FOUND, "User not found"),
        InvalidCredentialsError: (status.HTTP_401_UNAUTHORIZED, "Invalid credentials"),
        InvalidEmailError: (status.HTTP_400_BAD_REQUEST, "Invalid email format"),
        InvalidPhoneNumberError: (status.HTTP_400_BAD_REQUEST, "Invalid phone number format"),
        InvalidVerificationTokenError: (status.HTTP_400_BAD_REQUEST, "Invalid verification token"),
        VerificationTokenExpiredError: (status.HTTP_400_BAD_REQUEST, "Verification token expired"),
        UserNotVerifiedError: (status.HTTP_403_FORBIDDEN, "User not verified"),
    }
    
    # Get status code and default message
    status_code, default_message = exception_map.get(
        type(exc),
        (status.HTTP_500_INTERNAL_SERVER_ERROR, "Internal server error")
    )
    
    # Use exception message if available, otherwise use default
    message = str(exc) if str(exc) else default_message
    
    return JSONResponse(
        status_code=status_code,
        content={
            "error": type(exc).__name__,
            "message": message,
            "detail": str(exc)
        }
    )


async def general_exception_handler(request: Request, exc: Exception) -> JSONResponse:
    """Handle general exceptions."""
    return JSONResponse(
        status_code=status.HTTP_500_INTERNAL_SERVER_ERROR,
        content={
            "error": "InternalServerError",
            "message": "An unexpected error occurred",
            "detail": str(exc) if request.app.debug else None
        }
    )
