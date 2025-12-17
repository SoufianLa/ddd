"""Phone verification use case."""

from datetime import datetime, UTC, timezone

from src.application.dtos.verification_dtos import (
    PhoneVerificationRequest,
    VerificationResponse,
)
from src.application.interfaces.services import ISMSService
from src.domain.exceptions import (
    InvalidVerificationTokenError,
    VerificationTokenExpiredError,
)
from src.domain.repositories.user_repository import IUserRepository
from src.domain.value_objects.phone_number import PhoneNumber


class VerifyPhoneUseCase:
    """Use case for phone number verification."""
    
    def __init__(
        self,
        user_repository: IUserRepository,
        sms_service: ISMSService,
    ):
        self.user_repository = user_repository
        self.sms_service = sms_service
    
    async def execute(self, request: PhoneVerificationRequest) -> VerificationResponse:
        """Execute phone verification process.
        
        Args:
            request: Phone verification request with code and phone number
            
        Returns:
            VerificationResponse with verification status
            
        Raises:
            InvalidVerificationTokenError: If code is invalid
            VerificationTokenExpiredError: If code has expired
        """
        # Create phone number value object
        phone_number = PhoneNumber(request.phone_number)
        
        # Find user by verification code and phone number
        user = await self.user_repository.get_by_phone_verification_code(
            code=request.code,
            phone=phone_number,
        )
        
        if not user:
            raise InvalidVerificationTokenError()
        
        # Check if already verified
        if user.phone_verified:
            return VerificationResponse(
                success=True,
                message="Phone number already verified",
                verified_email=user.email_verified,
                verified_phone=True,
            )
        
        # Check if code has expired
        if user.verification_token_expires_at:
            if datetime.now(timezone.utc) > user.verification_token_expires_at:
                raise VerificationTokenExpiredError()
        
        # Verify phone
        user.verify_phone()
        await self.user_repository.update(user)
        
        # Send welcome SMS if fully verified
        if user.is_verified:
            try:
                await self.sms_service.send_welcome_sms(
                    to_phone=str(user.phone_number),
                    user_name=user.first_name,
                )
            except Exception as e:
                # Log error but don't fail verification
                print(f"Failed to send welcome SMS: {e}")
        
        return VerificationResponse(
            success=True,
            message="Phone number verified successfully",
            verified_email=user.email_verified,
            verified_phone=True,
        )
