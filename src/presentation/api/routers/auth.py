"""Authentication API routes."""

from typing import Annotated

from fastapi import APIRouter, Depends, status

from src.application.dtos.auth_dtos import (
    LoginRequest,
    TokenResponse,
    UserSignUpRequest,
)
from src.application.dtos.user_dtos import SignUpResponse, UserProfile, UserResponse
from src.application.dtos.verification_dtos import (
    EmailVerificationRequest,
    PhoneVerificationRequest,
    VerificationResponse,
)
from src.application.use_cases.login import LoginUseCase
from src.application.use_cases.signup import SignUpUseCase
from src.application.use_cases.verify_email import VerifyEmailUseCase
from src.application.use_cases.verify_phone import VerifyPhoneUseCase
from src.domain.entities.user import User
from src.presentation.api.dependencies import (
    get_current_user,
    get_login_use_case,
    get_signup_use_case,
    get_verify_email_use_case,
    get_verify_phone_use_case,
)


router = APIRouter(prefix="/auth", tags=["Authentication"])


@router.post(
    "/signup",
    response_model=SignUpResponse,
    status_code=status.HTTP_201_CREATED,
    summary="Register a new user",
    description="Create a new user account with email and phone verification",
)
async def signup(
    dto: UserSignUpRequest,
    use_case: Annotated[SignUpUseCase, Depends(get_signup_use_case)],
) -> SignUpResponse:
    """Register a new user."""
    return await use_case.execute(dto)


@router.post(
    "/login",
    response_model=TokenResponse,
    status_code=status.HTTP_200_OK,
    summary="User login",
    description="Authenticate user and return JWT tokens",
)
async def login(
    request: LoginRequest,
    use_case: Annotated[LoginUseCase, Depends(get_login_use_case)],
) -> TokenResponse:
    """Authenticate user and return tokens."""
    return await use_case.execute(request)


@router.post(
    "/verify-email",
    response_model=VerificationResponse,
    status_code=status.HTTP_200_OK,
    summary="Verify email address",
    description="Verify user's email address using verification token",
)
async def verify_email(
    request: EmailVerificationRequest,
    use_case: Annotated[VerifyEmailUseCase, Depends(get_verify_email_use_case)],
) -> VerificationResponse:
    """Verify user's email address."""
    return await use_case.execute(request)


@router.post(
    "/verify-phone",
    response_model=VerificationResponse,
    status_code=status.HTTP_200_OK,
    summary="Verify phone number",
    description="Verify user's phone number using verification code",
)
async def verify_phone(
    request: PhoneVerificationRequest,
    use_case: Annotated[VerifyPhoneUseCase, Depends(get_verify_phone_use_case)],
) -> VerificationResponse:
    """Verify user's phone number."""
    return await use_case.execute(request)


@router.get(
    "/me",
    response_model=UserProfile,
    status_code=status.HTTP_200_OK,
    summary="Get current user profile",
    description="Get authenticated user's profile information",
)
async def get_me(
    current_user: Annotated[User, Depends(get_current_user)],
) -> UserProfile:
    """Get current authenticated user's profile."""
    return UserProfile(
        id=current_user.id,
        email=str(current_user.email),
        phone_number=str(current_user.phone_number),
        first_name=current_user.first_name,
        last_name=current_user.last_name,
        full_name=current_user.full_name,
        status=current_user.status.value,
        email_verified=current_user.email_verified,
        phone_verified=current_user.phone_verified,
        is_verified=current_user.is_verified,
        is_active=current_user.is_active,
        created_at=current_user.created_at,
        updated_at=current_user.updated_at,
        last_login_at=current_user.last_login_at,
    )
