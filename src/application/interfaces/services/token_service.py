"""Token service interface."""

from abc import ABC, abstractmethod
from typing import Optional
from uuid import UUID


class ITokenService(ABC):
    """Interface for JWT token service."""
    
    @abstractmethod
    def create_access_token(self, user_id: UUID, email: str) -> str:
        """Create JWT access token.
        
        Args:
            user_id: User's unique identifier
            email: User's email address
            
        Returns:
            Encoded JWT token
        """
        pass
    
    @abstractmethod
    def create_refresh_token(self, user_id: UUID) -> str:
        """Create JWT refresh token.
        
        Args:
            user_id: User's unique identifier
            
        Returns:
            Encoded refresh token
        """
        pass
    
    @abstractmethod
    def verify_token(self, token: str) -> Optional[dict]:
        """Verify and decode JWT token.
        
        Args:
            token: JWT token to verify
            
        Returns:
            Decoded token payload if valid, None otherwise
        """
        pass
    
    @abstractmethod
    def generate_verification_token(self) -> str:
        """Generate a random verification token.
        
        Returns:
            Random verification token string
        """
        pass
    
    @abstractmethod
    def generate_verification_code(self, length: int = 6) -> str:
        """Generate a numeric verification code.
        
        Args:
            length: Length of the code (default: 6)
            
        Returns:
            Numeric verification code
        """
        pass
