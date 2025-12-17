"""Verification-related DTOs (Data Transfer Objects)."""

from pydantic import BaseModel, EmailStr, Field


class EmailVerificationRequest(BaseModel):
    """Request model for email verification."""
    
    token: str = Field(
        ...,
        description="Email verification token",
        min_length=32,
        max_length=256
    )
    
    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "token": "a1b2c3d4e5f6g7h8i9j0k1l2m3n4o5p6"
                }
            ]
        }
    }


class PhoneVerificationRequest(BaseModel):
    """Request model for phone number verification."""
    
    phone_number: str = Field(
        ...,
        description="User's phone number in international format",
        min_length=10,
        max_length=15
    )
    code: str = Field(
        ...,
        description="Verification code sent via SMS",
        min_length=4,
        max_length=8,
        pattern=r'^\d+$'
    )
    
    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "phone_number": "+1234567890",
                    "code": "123456"
                }
            ]
        }
    }


class VerificationResponse(BaseModel):
    """Response model for verification operations."""
    
    success: bool = Field(..., description="Whether verification was successful")
    message: str = Field(..., description="Human-readable message")
    verified_email: bool = Field(default=False, description="Email verification status")
    verified_phone: bool = Field(default=False, description="Phone verification status")
    
    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "success": True,
                    "message": "Email verified successfully",
                    "verified_email": True,
                    "verified_phone": False
                }
            ]
        }
    }


class ResendVerificationRequest(BaseModel):
    """Request model for resending verification."""
    
    email: EmailStr = Field(..., description="User's email address")
    verification_type: str = Field(
        ...,
        description="Type of verification to resend",
        pattern=r'^(email|phone)$'
    )
    
    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "email": "user@example.com",
                    "verification_type": "email"
                }
            ]
        }
    }
