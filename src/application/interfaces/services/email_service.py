"""Email service interface."""

from abc import ABC, abstractmethod


class IEmailService(ABC):
    """Interface for email service."""
    
    @abstractmethod
    async def send_verification_email(
        self,
        to_email: str,
        verification_token: str,
        user_name: str
    ) -> bool:
        """Send email verification message.
        
        Args:
            to_email: Recipient email address
            verification_token: Verification token to include
            user_name: User's name for personalization
            
        Returns:
            True if sent successfully, False otherwise
        """
        pass
    
    @abstractmethod
    async def send_welcome_email(
        self,
        to_email: str,
        user_name: str
    ) -> bool:
        """Send welcome email after successful verification.
        
        Args:
            to_email: Recipient email address
            user_name: User's name for personalization
            
        Returns:
            True if sent successfully, False otherwise
        """
        pass
