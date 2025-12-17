"""Unit tests for use cases."""

import pytest
from datetime import datetime, timedelta, UTC, timezone
from unittest.mock import AsyncMock, MagicMock

from src.application.dtos.auth_dtos import LoginRequest, UserSignUpRequest
from src.application.dtos.verification_dtos import EmailVerificationRequest, PhoneVerificationRequest
from src.application.use_cases.login import LoginUseCase
from src.application.use_cases.signup import SignUpUseCase
from src.application.use_cases.verify_email import VerifyEmailUseCase
from src.application.use_cases.verify_phone import VerifyPhoneUseCase
from src.domain.entities.user import User, UserStatus
from src.domain.exceptions import (
    InvalidCredentialsError,
    InvalidVerificationTokenError,
    UserAlreadyExistsError,
)
from src.domain.value_objects.email import Email
from src.domain.value_objects.phone_number import PhoneNumber


class TestSignUpUseCase:
    """Test cases for SignUpUseCase."""
    
    @pytest.mark.asyncio
    async def test_signup_success(self):
        """Test successful user registration."""
        # Arrange
        mock_repo = AsyncMock()
        mock_repo.exists_by_email.return_value = False
        mock_repo.exists_by_phone.return_value = False
        mock_repo.create.return_value = User(
            email=Email("test@example.com"),
            phone_number=PhoneNumber("+1234567890"),
            hashed_password="hashed",
            first_name="John",
            last_name="Doe",
        )
        
        mock_password_service = MagicMock()
        mock_password_service.hash_password.return_value = "hashed"
        
        mock_token_service = MagicMock()
        mock_token_service.generate_verification_token.return_value = "token123"
        mock_token_service.generate_verification_code.return_value = "123456"
        
        mock_email_service = AsyncMock()
        mock_sms_service = AsyncMock()
        
        use_case = SignUpUseCase(
            mock_repo,
            mock_password_service,
            mock_token_service,
            mock_email_service,
            mock_sms_service,
        )
        
        request = UserSignUpRequest(
            email="test@example.com",
            phone_number="+1234567890",
            password="SecurePass123!",
            first_name="John",
            last_name="Doe",
        )
        
        # Act
        result = await use_case.execute(request)
        
        # Assert
        assert result.user.email == "test@example.com"
        assert result.user.first_name == "John"
        mock_repo.create.assert_called_once()
        mock_email_service.send_verification_email.assert_called_once()
        mock_sms_service.send_verification_sms.assert_called_once()
    
    @pytest.mark.asyncio
    async def test_signup_duplicate_email(self):
        """Test signup with existing email."""
        # Arrange
        mock_repo = AsyncMock()
        mock_repo.exists_by_email.return_value = True
        
        use_case = SignUpUseCase(
            mock_repo,
            MagicMock(),
            MagicMock(),
            AsyncMock(),
            AsyncMock(),
        )
        
        request = UserSignUpRequest(
            email="existing@example.com",
            phone_number="+1234567890",
            password="SecurePass123!",
            first_name="John",
            last_name="Doe",
        )
        
        # Act & Assert
        with pytest.raises(UserAlreadyExistsError):
            await use_case.execute(request)


class TestLoginUseCase:
    """Test cases for LoginUseCase."""
    
    @pytest.mark.asyncio
    async def test_login_success(self):
        """Test successful login."""
        # Arrange
        user = User(
            email=Email("test@example.com"),
            phone_number=PhoneNumber("+1234567890"),
            hashed_password="hashed",
            first_name="John",
            last_name="Doe",
            status=UserStatus.ACTIVE,
        )
        
        mock_repo = AsyncMock()
        mock_repo.get_by_email.return_value = user
        mock_repo.update.return_value = user
        
        mock_password_service = MagicMock()
        mock_password_service.verify_password.return_value = True
        
        mock_token_service = MagicMock()
        mock_token_service.create_access_token.return_value = "access_token"
        mock_token_service.create_refresh_token.return_value = "refresh_token"
        
        use_case = LoginUseCase(
            mock_repo,
            mock_password_service,
            mock_token_service,
        )
        
        request = LoginRequest(
            email="test@example.com",
            password="SecurePass123!",
        )
        
        # Act
        result = await use_case.execute(request)
        
        # Assert
        assert result.access_token == "access_token"
        assert result.refresh_token == "refresh_token"
        assert result.token_type == "bearer"
    
    @pytest.mark.asyncio
    async def test_login_invalid_password(self):
        """Test login with invalid password."""
        # Arrange
        user = User(
            email=Email("test@example.com"),
            phone_number=PhoneNumber("+1234567890"),
            hashed_password="hashed",
            first_name="John",
            last_name="Doe",
        )
        
        mock_repo = AsyncMock()
        mock_repo.get_by_email.return_value = user
        
        mock_password_service = MagicMock()
        mock_password_service.verify_password.return_value = False
        
        use_case = LoginUseCase(
            mock_repo,
            mock_password_service,
            MagicMock(),
        )
        
        request = LoginRequest(
            email="test@example.com",
            password="WrongPassword",
        )
        
        # Act & Assert
        with pytest.raises(InvalidCredentialsError):
            await use_case.execute(request)


class TestVerifyEmailUseCase:
    """Test cases for VerifyEmailUseCase."""
    
    @pytest.mark.asyncio
    async def test_verify_email_success(self):
        """Test successful email verification."""
        # Arrange
        user = User(
            email=Email("test@example.com"),
            phone_number=PhoneNumber("+1234567890"),
            hashed_password="hashed",
            first_name="John",
            last_name="Doe",
            email_verification_token="token123",
            verification_token_expires_at= datetime.now(timezone.utc) + timedelta(hours=1),
        )
        
        mock_repo = AsyncMock()
        mock_repo.get_by_email_verification_token.return_value = user
        mock_repo.update.return_value = user
        
        mock_email_service = AsyncMock()
        
        use_case = VerifyEmailUseCase(mock_repo, mock_email_service)
        
        request = EmailVerificationRequest(token="token123" * 5)
        
        # Act
        result = await use_case.execute(request)
        
        # Assert
        assert result.success is True
        assert result.verified_email is True
        mock_repo.update.assert_called_once()
    
    @pytest.mark.asyncio
    async def test_verify_email_invalid_token(self):
        """Test email verification with invalid token."""
        # Arrange
        mock_repo = AsyncMock()
        mock_repo.get_by_email_verification_token.return_value = None
        
        use_case = VerifyEmailUseCase(mock_repo, AsyncMock())
        
        request = EmailVerificationRequest(token="invalid_token" * 4)
        
        # Act & Assert
        with pytest.raises(InvalidVerificationTokenError):
            await use_case.execute(request)
