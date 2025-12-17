"""Email service implementation (placeholder/mock)."""

from src.application.interfaces.services import IEmailService


class EmailService(IEmailService):
    """Email service implementation.
    
    This is a placeholder implementation. In production, integrate with
    actual email providers like SendGrid, AWS SES, or Mailgun.
    """
    
    async def send_verification_email(
        self,
        to_email: str,
        verification_token: str,
        user_name: str
    ) -> bool:
        """Send email verification message.
        
        TODO: Integrate with actual email service provider.
        """
        # Placeholder implementation - logs to console
        verification_url = f"http://localhost:8000/api/auth/verify-email?token={verification_token}"
        
        print(f"""
        ========================================
        EMAIL VERIFICATION
        ========================================
        To: {to_email}
        Subject: Verify Your Email Address
        
        Hello {user_name},
        
        Please verify your email address by clicking the link below:
        {verification_url}
        
        This link will expire in 24 hours.
        
        If you didn't create an account, please ignore this email.
        ========================================
        """)
        
        return True
    
    async def send_welcome_email(
        self,
        to_email: str,
        user_name: str
    ) -> bool:
        """Send welcome email after successful verification.
        
        TODO: Integrate with actual email service provider.
        """
        # Placeholder implementation - logs to console
        print(f"""
        ========================================
        WELCOME EMAIL
        ========================================
        To: {to_email}
        Subject: Welcome to Our Platform!
        
        Hello {user_name},
        
        Welcome! Your account has been successfully verified.
        You can now access all features of our platform.
        
        Thank you for joining us!
        ========================================
        """)
        
        return True
