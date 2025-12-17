"""Email verification use case."""

from datetime import datetime, UTC, timezone

from src.application.dtos.verification_dtos import (
    EmailVerificationRequest,
    VerificationResponse,
)
from src.application.interfaces.services import IEmailService
from src.domain.exceptions import (
    InvalidVerificationTokenError,
    UserNotFoundError,
    VerificationTokenExpiredError,
)
from src.domain.repositories.user_repository import IUserRepository


class VerifyEmailUseCase:
    """Use case for email verification."""
    
    def __init__(
        self,
        user_repository: IUserRepository,
        email_service: IEmailService,
    ):
        self.user_repository = user_repository
        self.email_service = email_service
    
    async def execute(self, request: EmailVerificationRequest) -> VerificationResponse:
        """Execute email verification process.
        
        Args:
            request: Email verification request with token
            
        Returns:
            VerificationResponse with verification status
            
        Raises:
            InvalidVerificationTokenError: If token is invalid
            VerificationTokenExpiredError: If token has expired
        """
        # Find user by verification token
        user = await self.user_repository.get_by_email_verification_token(
            request.token
        )
        
        if not user:
            raise InvalidVerificationTokenError()
        
        # Check if already verified
        if user.email_verified:
            return VerificationResponse(
                success=True,
                message="Email already verified",
                verified_email=True,
                verified_phone=user.phone_verified,
            )
        
        # Check if token has expired
        if user.verification_token_expires_at:
            if datetime.now(timezone.utc) > user.verification_token_expires_at:
                raise VerificationTokenExpiredError()
        
        # Verify email
        user.verify_email()
        await self.user_repository.update(user)
        
        # Send welcome email if fully verified
        if user.is_verified:
            try:
                await self.email_service.send_welcome_email(
                    to_email=str(user.email),
                    user_name=user.first_name,
                )
            except Exception as e:
                # Log error but don't fail verification
                print(f"Failed to send welcome email: {e}")
        
        return VerificationResponse(
            success=True,
            message="Email verified successfully",
            verified_email=True,
            verified_phone=user.phone_verified,
        )
