"""SMS service interface."""

from abc import ABC, abstractmethod


class ISMSService(ABC):
    """Interface for SMS service."""
    
    @abstractmethod
    async def send_verification_sms(
        self,
        to_phone: str,
        verification_code: str
    ) -> bool:
        """Send SMS verification code.
        
        Args:
            to_phone: Recipient phone number (E.164 format)
            verification_code: Verification code to send
            
        Returns:
            True if sent successfully, False otherwise
        """
        pass
    
    @abstractmethod
    async def send_welcome_sms(
        self,
        to_phone: str,
        user_name: str
    ) -> bool:
        """Send welcome SMS after successful verification.
        
        Args:
            to_phone: Recipient phone number (E.164 format)
            user_name: User's name for personalization
            
        Returns:
            True if sent successfully, False otherwise
        """
        pass
