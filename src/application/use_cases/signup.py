"""User sign-up use case."""

from datetime import datetime, timedelta, UTC, timezone
from uuid import UUID

from src.application.dtos.auth_dtos import UserSignUpRequest
from src.application.dtos.user_dtos import SignUpResponse, UserResponse
from src.application.interfaces.services import (
    IEmailService,
    IPasswordService,
    ISMSService,
    ITokenService,
)
from src.domain.entities.user import User
from src.domain.exceptions import UserAlreadyExistsError
from src.domain.repositories.user_repository import IUserRepository
from src.domain.value_objects.email import Email
from src.domain.value_objects.phone_number import PhoneNumber


class SignUpUseCase:
    """Use case for user registration."""
    
    def __init__(
        self,
        user_repository: IUserRepository,
        password_service: IPasswordService,
        token_service: ITokenService,
        email_service: IEmailService,
        sms_service: ISMSService,
    ):
        self.user_repository = user_repository
        self.password_service = password_service
        self.token_service = token_service
        self.email_service = email_service
        self.sms_service = sms_service
    
    async def execute(self, request: UserSignUpRequest) -> SignUpResponse:
        """Execute user sign-up process.
        
        Args:
            request: User registration request data
            
        Returns:
            SignUpResponse with created user data
            
        Raises:
            UserAlreadyExistsError: If user with email or phone already exists
            InvalidEmailError: If email format is invalid
            InvalidPhoneNumberError: If phone number format is invalid
        """
        # Create value objects (will validate format)
        email = Email(request.email)
        phone_number = PhoneNumber(request.phone_number)
        
        # Check if user already exists
        if await self.user_repository.exists_by_email(email):
            raise UserAlreadyExistsError(f"email: {email.value}")
        
        if await self.user_repository.exists_by_phone(phone_number):
            raise UserAlreadyExistsError(f"phone: {phone_number.value}")
        
        # Hash password
        hashed_password = self.password_service.hash_password(request.password)
        
        # Create user entity
        user = User(
            email=email,
            phone_number=phone_number,
            hashed_password=hashed_password,
            first_name=request.first_name,
            last_name=request.last_name,
        )
        
        # Generate verification tokens
        email_token = self.token_service.generate_verification_token()
        phone_code = self.token_service.generate_verification_code()
        expires_at = datetime.now(timezone.utc) + timedelta(hours=24)
        
        user.set_email_verification_token(email_token, expires_at)
        user.set_phone_verification_code(phone_code, expires_at)
        
        # Save user
        created_user = await self.user_repository.create(user)
        
        # Send verification messages (async, don't wait for completion)
        await self._send_verification_messages(
            created_user, email_token, phone_code
        )
        
        # Prepare response
        user_response = UserResponse(
            id=created_user.id,
            email=str(created_user.email),
            phone_number=str(created_user.phone_number),
            first_name=created_user.first_name,
            last_name=created_user.last_name,
            status=created_user.status.value,
            email_verified=created_user.email_verified,
            phone_verified=created_user.phone_verified,
            created_at=created_user.created_at,
            last_login_at=created_user.last_login_at,
        )
        
        return SignUpResponse(user=user_response)
    
    async def _send_verification_messages(
        self, user: User, email_token: str, phone_code: str
    ) -> None:
        """Send verification email and SMS."""
        try:
            await self.email_service.send_verification_email(
                to_email=str(user.email),
                verification_token=email_token,
                user_name=user.first_name,
            )
        except Exception as e:
            # Log error but don't fail registration
            print(f"Failed to send verification email: {e}")
        
        try:
            await self.sms_service.send_verification_sms(
                to_phone=str(user.phone_number),
                verification_code=phone_code,
            )
        except Exception as e:
            # Log error but don't fail registration
            print(f"Failed to send verification SMS: {e}")
