"""User repository interface defining data access contract."""

from abc import ABC, abstractmethod
from typing import Optional
from uuid import UUID

from src.domain.entities.user import User
from src.domain.value_objects.email import Email
from src.domain.value_objects.phone_number import PhoneNumber


class IUserRepository(ABC):
    """Interface for user repository following repository pattern.
    
    This interface defines the contract for user data access,
    allowing the domain layer to remain independent of infrastructure.
    """
    
    @abstractmethod
    async def create(self, user: User) -> User:
        """Create a new user.
        
        Args:
            user: User entity to create
            
        Returns:
            Created user with generated ID
            
        Raises:
            UserAlreadyExistsError: If user with email or phone already exists
        """
        pass
    
    @abstractmethod
    async def get_by_id(self, user_id: UUID) -> Optional[User]:
        """Get user by ID.
        
        Args:
            user_id: User's unique identifier
            
        Returns:
            User if found, None otherwise
        """
        pass
    
    @abstractmethod
    async def get_by_email(self, email: Email) -> Optional[User]:
        """Get user by email address.
        
        Args:
            email: User's email address
            
        Returns:
            User if found, None otherwise
        """
        pass
    
    @abstractmethod
    async def get_by_phone(self, phone_number: PhoneNumber) -> Optional[User]:
        """Get user by phone number.
        
        Args:
            phone_number: User's phone number
            
        Returns:
            User if found, None otherwise
        """
        pass
    
    @abstractmethod
    async def get_by_email_verification_token(self, token: str) -> Optional[User]:
        """Get user by email verification token.
        
        Args:
            token: Email verification token
            
        Returns:
            User if found, None otherwise
        """
        pass
    
    @abstractmethod
    async def get_by_phone_verification_code(self, code: str, phone: PhoneNumber) -> Optional[User]:
        """Get user by phone verification code and phone number.
        
        Args:
            code: Phone verification code
            phone: User's phone number
            
        Returns:
            User if found, None otherwise
        """
        pass
    
    @abstractmethod
    async def update(self, user: User) -> User:
        """Update existing user.
        
        Args:
            user: User entity with updated data
            
        Returns:
            Updated user
            
        Raises:
            UserNotFoundError: If user doesn't exist
        """
        pass
    
    @abstractmethod
    async def delete(self, user_id: UUID) -> bool:
        """Delete user by ID.
        
        Args:
            user_id: User's unique identifier
            
        Returns:
            True if deleted, False if not found
        """
        pass
    
    @abstractmethod
    async def exists_by_email(self, email: Email) -> bool:
        """Check if user exists with given email.
        
        Args:
            email: Email to check
            
        Returns:
            True if exists, False otherwise
        """
        pass
    
    @abstractmethod
    async def exists_by_phone(self, phone_number: PhoneNumber) -> bool:
        """Check if user exists with given phone number.
        
        Args:
            phone_number: Phone number to check
            
        Returns:
            True if exists, False otherwise
        """
        pass
