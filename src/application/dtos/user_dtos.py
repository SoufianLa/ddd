"""User-related DTOs (Data Transfer Objects)."""

from datetime import datetime
from typing import Optional
from uuid import UUID

from pydantic import BaseModel, EmailStr, Field


class UserResponse(BaseModel):
    """Response model for user data."""
    
    id: UUID = Field(..., description="User's unique identifier")
    email: str = Field(..., description="User's email address")
    phone_number: str = Field(..., description="User's phone number")
    first_name: str = Field(..., description="User's first name")
    last_name: str = Field(..., description="User's last name")
    status: str = Field(..., description="User account status")
    email_verified: bool = Field(..., description="Email verification status")
    phone_verified: bool = Field(..., description="Phone verification status")
    created_at: datetime = Field(..., description="Account creation timestamp")
    last_login_at: Optional[datetime] = Field(None, description="Last login timestamp")
    
    model_config = {
        "from_attributes": True,
        "json_schema_extra": {
            "examples": [
                {
                    "id": "123e4567-e89b-12d3-a456-426614174000",
                    "email": "user@example.com",
                    "phone_number": "+1234567890",
                    "first_name": "John",
                    "last_name": "Doe",
                    "status": "active",
                    "email_verified": True,
                    "phone_verified": True,
                    "created_at": "2024-01-01T00:00:00Z",
                    "last_login_at": "2024-01-15T10:30:00Z"
                }
            ]
        }
    }


class UserProfile(BaseModel):
    """Detailed user profile model."""
    
    id: UUID = Field(..., description="User's unique identifier")
    email: str = Field(..., description="User's email address")
    phone_number: str = Field(..., description="User's phone number")
    first_name: str = Field(..., description="User's first name")
    last_name: str = Field(..., description="User's last name")
    full_name: str = Field(..., description="User's full name")
    status: str = Field(..., description="User account status")
    email_verified: bool = Field(..., description="Email verification status")
    phone_verified: bool = Field(..., description="Phone verification status")
    is_verified: bool = Field(..., description="Overall verification status")
    is_active: bool = Field(..., description="Account active status")
    created_at: datetime = Field(..., description="Account creation timestamp")
    updated_at: datetime = Field(..., description="Last update timestamp")
    last_login_at: Optional[datetime] = Field(None, description="Last login timestamp")
    
    model_config = {
        "from_attributes": True
    }


class SignUpResponse(BaseModel):
    """Response model for user registration."""
    
    user: UserResponse = Field(..., description="Created user data")
    message: str = Field(
        default="User registered successfully. Please verify your email and phone number.",
        description="Success message"
    )
    
    model_config = {
        "json_schema_extra": {
            "examples": [
                {
                    "user": {
                        "id": "123e4567-e89b-12d3-a456-426614174000",
                        "email": "user@example.com",
                        "phone_number": "+1234567890",
                        "first_name": "John",
                        "last_name": "Doe",
                        "status": "pending_verification",
                        "email_verified": False,
                        "phone_verified": False,
                        "created_at": "2024-01-01T00:00:00Z",
                        "last_login_at": None
                    },
                    "message": "User registered successfully. Please verify your email and phone number."
                }
            ]
        }
    }
