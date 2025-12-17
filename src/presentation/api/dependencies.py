"""Dependency injection for FastAPI."""

from typing import Annotated

from fastapi import Depends, HTTPException, status
from fastapi.security import HTTPAuthorizationCredentials, HTTPBearer
from sqlalchemy.ext.asyncio import AsyncSession

from src.application.interfaces.services import (
    IEmailService,
    IPasswordService,
    ISMSService,
    ITokenService,
)
from src.application.use_cases.login import LoginUseCase
from src.application.use_cases.signup import SignUpUseCase
from src.application.use_cases.verify_email import VerifyEmailUseCase
from src.application.use_cases.verify_phone import VerifyPhoneUseCase
from src.domain.repositories.user_repository import IUserRepository
from src.infrastructure.database.connection import get_db
from src.infrastructure.repositories.user_repository import UserRepository
from src.infrastructure.security.password import PasswordService
from src.infrastructure.services.email_service import EmailService
from src.infrastructure.services.sms_service import SMSService
from src.infrastructure.services.token_service import JWTTokenService


# Security
security = HTTPBearer()


# Repository dependencies
def get_user_repository(
    session: Annotated[AsyncSession, Depends(get_db)]
) -> IUserRepository:
    """Get user repository instance."""
    return UserRepository(session)


# Service dependencies
def get_password_service() -> IPasswordService:
    """Get password service instance."""
    return PasswordService()


def get_token_service() -> ITokenService:
    """Get token service instance."""
    return JWTTokenService()


def get_email_service() -> IEmailService:
    """Get email service instance."""
    return EmailService()


def get_sms_service() -> ISMSService:
    """Get SMS service instance."""
    return SMSService()


# Use case dependencies
def get_signup_use_case(
    user_repository: Annotated[IUserRepository, Depends(get_user_repository)],
    password_service: Annotated[IPasswordService, Depends(get_password_service)],
    token_service: Annotated[ITokenService, Depends(get_token_service)],
    email_service: Annotated[IEmailService, Depends(get_email_service)],
    sms_service: Annotated[ISMSService, Depends(get_sms_service)],
) -> SignUpUseCase:
    """Get signup use case instance."""
    return SignUpUseCase(
        user_repository=user_repository,
        password_service=password_service,
        token_service=token_service,
        email_service=email_service,
        sms_service=sms_service,
    )


def get_login_use_case(
    user_repository: Annotated[IUserRepository, Depends(get_user_repository)],
    password_service: Annotated[IPasswordService, Depends(get_password_service)],
    token_service: Annotated[ITokenService, Depends(get_token_service)],
) -> LoginUseCase:
    """Get login use case instance."""
    return LoginUseCase(
        user_repository=user_repository,
        password_service=password_service,
        token_service=token_service,
    )


def get_verify_email_use_case(
    user_repository: Annotated[IUserRepository, Depends(get_user_repository)],
    email_service: Annotated[IEmailService, Depends(get_email_service)],
) -> VerifyEmailUseCase:
    """Get verify email use case instance."""
    return VerifyEmailUseCase(
        user_repository=user_repository,
        email_service=email_service,
    )


def get_verify_phone_use_case(
    user_repository: Annotated[IUserRepository, Depends(get_user_repository)],
    sms_service: Annotated[ISMSService, Depends(get_sms_service)],
) -> VerifyPhoneUseCase:
    """Get verify phone use case instance."""
    return VerifyPhoneUseCase(
        user_repository=user_repository,
        sms_service=sms_service,
    )


# Authentication dependency
async def get_current_user(
    credentials: Annotated[HTTPAuthorizationCredentials, Depends(security)],
    token_service: Annotated[ITokenService, Depends(get_token_service)],
    user_repository: Annotated[IUserRepository, Depends(get_user_repository)],
):
    """Get current authenticated user from JWT token."""
    token = credentials.credentials
    
    # Verify token
    payload = token_service.verify_token(token)
    if not payload:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="Invalid or expired token",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    # Get user from database
    from uuid import UUID
    user_id = UUID(payload.get("sub"))
    user = await user_repository.get_by_id(user_id)
    
    if not user:
        raise HTTPException(
            status_code=status.HTTP_401_UNAUTHORIZED,
            detail="User not found",
            headers={"WWW-Authenticate": "Bearer"},
        )
    
    return user
