"""User login use case."""

from src.application.dtos.auth_dtos import LoginRequest, TokenResponse
from src.application.interfaces.services import IPasswordService, ITokenService
from src.domain.exceptions import InvalidCredentialsError, UserNotFoundError
from src.domain.repositories.user_repository import IUserRepository
from src.domain.value_objects.email import Email


class LoginUseCase:
    """Use case for user authentication."""
    
    # Token expiration times (in seconds)
    ACCESS_TOKEN_EXPIRE_SECONDS = 3600  # 1 hour
    REFRESH_TOKEN_EXPIRE_SECONDS = 604800  # 7 days
    
    def __init__(
        self,
        user_repository: IUserRepository,
        password_service: IPasswordService,
        token_service: ITokenService,
    ):
        self.user_repository = user_repository
        self.password_service = password_service
        self.token_service = token_service
    
    async def execute(self, request: LoginRequest) -> TokenResponse:
        """Execute user login process.
        
        Args:
            request: Login request with email and password
            
        Returns:
            TokenResponse with access and refresh tokens
            
        Raises:
            InvalidCredentialsError: If email or password is incorrect
            UserNotVerifiedError: If user hasn't completed verification
        """
        # Create email value object
        email = Email(request.email)
        
        # Get user by email
        user = await self.user_repository.get_by_email(email)
        if not user:
            raise InvalidCredentialsError()

        # Verify password
        if not self.password_service.verify_password(
            request.password, user.hashed_password
        ):
            print('pwd nok')
            raise InvalidCredentialsError()
        
        # Check if user is verified (optional - uncomment if you want to enforce)
        # if not user.is_verified:
        #     raise UserNotVerifiedError("account")
        
        # Check if user is active
        #if not user.is_active:
        #    raise InvalidCredentialsError()  # Don't reveal account status
        
        # Generate tokens
        access_token = self.token_service.create_access_token(
            user_id=user.id,
            email=str(user.email),
        )
        
        refresh_token = self.token_service.create_refresh_token(
            user_id=user.id
        )
        
        # Record login
        user.record_login()
        await self.user_repository.update(user)
        
        return TokenResponse(
            access_token=access_token,
            refresh_token=refresh_token,
            token_type="bearer",
            expires_in=self.ACCESS_TOKEN_EXPIRE_SECONDS,
        )
