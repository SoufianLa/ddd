"""SMS service implementation (placeholder/mock)."""

from src.application.interfaces.services import ISMSService


class SMSService(ISMSService):
    """SMS service implementation.
    
    This is a placeholder implementation. In production, integrate with
    actual SMS providers like Twilio, AWS SNS, or Vonage.
    """
    
    async def send_verification_sms(
        self,
        to_phone: str,
        verification_code: str
    ) -> bool:
        """Send SMS verification code.
        
        TODO: Integrate with actual SMS service provider (e.g., Twilio).
        """
        # Placeholder implementation - logs to console
        print(f"""
        ========================================
        SMS VERIFICATION
        ========================================
        To: {to_phone}
        
        Your verification code is: {verification_code}
        
        This code will expire in 24 hours.
        ========================================
        """)
        
        return True
    
    async def send_welcome_sms(
        self,
        to_phone: str,
        user_name: str
    ) -> bool:
        """Send welcome SMS after successful verification.
        
        TODO: Integrate with actual SMS service provider.
        """
        # Placeholder implementation - logs to console
        print(f"""
        ========================================
        WELCOME SMS
        ========================================
        To: {to_phone}
        
        Hello {user_name}! Welcome to our platform.
        Your account is now fully verified.
        ========================================
        """)
        
        return True
