"""User repository implementation."""

from typing import Optional
from uuid import UUID

from sqlmodel import select
from sqlalchemy.ext.asyncio import AsyncSession

from src.domain.entities.user import User, UserStatus
from src.domain.exceptions import UserAlreadyExistsError, UserNotFoundError
from src.domain.repositories.user_repository import IUserRepository
from src.domain.value_objects.email import Email
from src.domain.value_objects.phone_number import PhoneNumber
from src.infrastructure.database.models import UserModel


class UserRepository(IUserRepository):
    """SQLAlchemy implementation of user repository."""
    
    def __init__(self, session: AsyncSession):
        self.session = session
    
    async def create(self, user: User) -> User:
        """Create a new user."""
        # Check if user already exists
        if await self.exists_by_email(user.email):
            raise UserAlreadyExistsError(f"email: {user.email.value}")
        
        if await self.exists_by_phone(user.phone_number):
            raise UserAlreadyExistsError(f"phone: {user.phone_number.value}")
        
        # Convert domain entity to ORM model
        user_model = self._to_model(user)
        
        self.session.add(user_model)
        await self.session.flush()
        await self.session.refresh(user_model)
        
        return self._to_entity(user_model)
    
    async def get_by_id(self, user_id: UUID) -> Optional[User]:
        """Get user by ID."""
        stmt = select(UserModel).where(UserModel.id == user_id)
        result = await self.session.execute(stmt)
        user_model = result.scalar_one_or_none()
        
        return self._to_entity(user_model) if user_model else None
    
    async def get_by_email(self, email: Email) -> Optional[User]:
        """Get user by email address."""
        stmt = select(UserModel).where(UserModel.email == email.value)
        result = await self.session.execute(stmt)
        user_model = result.scalar_one_or_none()
        
        return self._to_entity(user_model) if user_model else None
    
    async def get_by_phone(self, phone_number: PhoneNumber) -> Optional[User]:
        """Get user by phone number."""
        stmt = select(UserModel).where(UserModel.phone_number == phone_number.value)
        result = await self.session.execute(stmt)
        user_model = result.scalar_one_or_none()
        
        return self._to_entity(user_model) if user_model else None
    
    async def get_by_email_verification_token(self, token: str) -> Optional[User]:
        """Get user by email verification token."""
        stmt = select(UserModel).where(UserModel.email_verification_token == token)
        result = await self.session.execute(stmt)
        user_model = result.scalar_one_or_none()
        
        return self._to_entity(user_model) if user_model else None
    
    async def get_by_phone_verification_code(
        self, code: str, phone: PhoneNumber
    ) -> Optional[User]:
        """Get user by phone verification code and phone number."""
        stmt = select(UserModel).where(
            UserModel.phone_verification_code == code,
            UserModel.phone_number == phone.value
        )
        result = await self.session.execute(stmt)
        user_model = result.scalar_one_or_none()
        
        return self._to_entity(user_model) if user_model else None
    
    async def update(self, user: User) -> User:
        """Update existing user."""
        stmt = select(UserModel).where(UserModel.id == user.id)
        result = await self.session.execute(stmt)
        user_model = result.scalar_one_or_none()
        
        if not user_model:
            raise UserNotFoundError(str(user.id))
        
        # Update model fields
        user_model.email = user.email.value
        user_model.phone_number = user.phone_number.value
        user_model.hashed_password = user.hashed_password
        user_model.first_name = user.first_name
        user_model.last_name = user.last_name
        user_model.status = user.status.value
        user_model.email_verified = user.email_verified
        user_model.phone_verified = user.phone_verified
        user_model.email_verification_token = user.email_verification_token
        user_model.phone_verification_code = user.phone_verification_code
        user_model.verification_token_expires_at = user.verification_token_expires_at
        user_model.updated_at = user.updated_at
        user_model.last_login_at = user.last_login_at
        
        await self.session.flush()
        await self.session.refresh(user_model)
        
        return self._to_entity(user_model)
    
    async def delete(self, user_id: UUID) -> bool:
        """Delete user by ID."""
        stmt = select(UserModel).where(UserModel.id == user_id)
        result = await self.session.execute(stmt)
        user_model = result.scalar_one_or_none()
        
        if not user_model:
            return False
        
        await self.session.delete(user_model)
        await self.session.flush()
        
        return True
    
    async def exists_by_email(self, email: Email) -> bool:
        """Check if user exists with given email."""
        stmt = select(UserModel.id).where(UserModel.email == email.value)
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none() is not None
    
    async def exists_by_phone(self, phone_number: PhoneNumber) -> bool:
        """Check if user exists with given phone number."""
        stmt = select(UserModel.id).where(UserModel.phone_number == phone_number.value)
        result = await self.session.execute(stmt)
        return result.scalar_one_or_none() is not None
    
    def _to_entity(self, model: UserModel) -> User:
        """Convert ORM model to domain entity."""
        return User(
            id=model.id,
            email=Email(model.email),
            phone_number=PhoneNumber(model.phone_number),
            hashed_password=model.hashed_password,
            first_name=model.first_name,
            last_name=model.last_name,
            status=UserStatus(model.status),
            email_verified=model.email_verified,
            phone_verified=model.phone_verified,
            email_verification_token=model.email_verification_token,
            phone_verification_code=model.phone_verification_code,
            verification_token_expires_at=model.verification_token_expires_at,
            created_at=model.created_at,
            updated_at=model.updated_at,
            last_login_at=model.last_login_at,
        )
    
    def _to_model(self, entity: User) -> UserModel:
        """Convert domain entity to ORM model."""
        return UserModel(
            id=entity.id,
            email=entity.email.value,
            phone_number=entity.phone_number.value,
            hashed_password=entity.hashed_password,
            first_name=entity.first_name,
            last_name=entity.last_name,
            status=entity.status.value,
            email_verified=entity.email_verified,
            phone_verified=entity.phone_verified,
            email_verification_token=entity.email_verification_token,
            phone_verification_code=entity.phone_verification_code,
            verification_token_expires_at=entity.verification_token_expires_at,
            created_at=entity.created_at,
            updated_at=entity.updated_at,
            last_login_at=entity.last_login_at,
        )
