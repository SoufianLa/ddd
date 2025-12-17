"""Unit tests for repositories."""

import pytest
from sqlalchemy.ext.asyncio import AsyncSession

from src.domain.entities.user import User
from src.domain.exceptions import UserAlreadyExistsError
from src.domain.value_objects.email import Email
from src.domain.value_objects.phone_number import PhoneNumber
from src.infrastructure.repositories.user_repository import UserRepository


class TestUserRepository:
    """Test cases for UserRepository."""
    
    @pytest.mark.asyncio
    async def test_create_user(self, db_session: AsyncSession):
        """Test creating a new user."""
        # Arrange
        repo = UserRepository(db_session)
        user = User(
            email=Email("test@example.com"),
            phone_number=PhoneNumber("+1234567890"),
            hashed_password="hashed",
            first_name="John",
            last_name="Doe",
        )
        
        # Act
        created_user = await repo.create(user)
        
        # Assert
        assert created_user.id is not None
        assert str(created_user.email) == "test@example.com"
        assert created_user.first_name == "John"
    
    @pytest.mark.asyncio
    async def test_create_duplicate_email(self, db_session: AsyncSession):
        """Test creating user with duplicate email."""
        # Arrange
        repo = UserRepository(db_session)
        user1 = User(
            email=Email("test@example.com"),
            phone_number=PhoneNumber("+1234567890"),
            hashed_password="hashed",
            first_name="John",
            last_name="Doe",
        )
        user2 = User(
            email=Email("test@example.com"),
            phone_number=PhoneNumber("+9876543210"),
            hashed_password="hashed",
            first_name="Jane",
            last_name="Doe",
        )
        
        # Act
        await repo.create(user1)
        
        # Assert
        with pytest.raises(UserAlreadyExistsError):
            await repo.create(user2)
    
    @pytest.mark.asyncio
    async def test_get_by_email(self, db_session: AsyncSession):
        """Test getting user by email."""
        # Arrange
        repo = UserRepository(db_session)
        user = User(
            email=Email("test@example.com"),
            phone_number=PhoneNumber("+1234567890"),
            hashed_password="hashed",
            first_name="John",
            last_name="Doe",
        )
        await repo.create(user)
        
        # Act
        found_user = await repo.get_by_email(Email("test@example.com"))
        
        # Assert
        assert found_user is not None
        assert str(found_user.email) == "test@example.com"
    
    @pytest.mark.asyncio
    async def test_get_by_phone(self, db_session: AsyncSession):
        """Test getting user by phone number."""
        # Arrange
        repo = UserRepository(db_session)
        user = User(
            email=Email("test@example.com"),
            phone_number=PhoneNumber("+1234567890"),
            hashed_password="hashed",
            first_name="John",
            last_name="Doe",
        )
        await repo.create(user)
        
        # Act
        found_user = await repo.get_by_phone(PhoneNumber("+1234567890"))
        
        # Assert
        assert found_user is not None
        assert str(found_user.phone_number) == "+1234567890"
    
    @pytest.mark.asyncio
    async def test_update_user(self, db_session: AsyncSession):
        """Test updating user."""
        # Arrange
        repo = UserRepository(db_session)
        user = User(
            email=Email("test@example.com"),
            phone_number=PhoneNumber("+1234567890"),
            hashed_password="hashed",
            first_name="John",
            last_name="Doe",
        )
        created_user = await repo.create(user)
        
        # Act
        created_user.verify_email()
        updated_user = await repo.update(created_user)
        
        # Assert
        assert updated_user.email_verified is True
    
    @pytest.mark.asyncio
    async def test_exists_by_email(self, db_session: AsyncSession):
        """Test checking if user exists by email."""
        # Arrange
        repo = UserRepository(db_session)
        user = User(
            email=Email("test@example.com"),
            phone_number=PhoneNumber("+1234567890"),
            hashed_password="hashed",
            first_name="John",
            last_name="Doe",
        )
        await repo.create(user)
        
        # Act
        exists = await repo.exists_by_email(Email("test@example.com"))
        not_exists = await repo.exists_by_email(Email("other@example.com"))
        
        # Assert
        assert exists is True
        assert not_exists is False
