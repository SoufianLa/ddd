"""User model implementation."""

from datetime import datetime, UTC, timezone
from typing import Optional
from uuid import uuid4, UUID
from sqlalchemy import Column, DateTime, func
from datetime import datetime, timezone

from sqlmodel import Field, SQLModel


class UserModel(SQLModel, table=True):
    """SQLModel for User entity."""

    __tablename__ = "users"

    # Primary key
    id: Optional[UUID] = Field(
        default_factory=uuid4,
        primary_key=True,
        index=True,
        nullable=False,
    )

    # User credentials
    email: str = Field(unique=True, index=True, max_length=255, nullable=False)
    phone_number: str = Field(unique=True, index=True, max_length=20, nullable=False)
    hashed_password: str = Field(max_length=255, nullable=False)

    # User information
    first_name: str = Field(max_length=50, nullable=False)
    last_name: str = Field(max_length=50, nullable=False)

    # Status and verification
    status: str = Field(default="pending_verification", max_length=60, nullable=False)
    email_verified: bool = Field(default=False, nullable=False)
    phone_verified: bool = Field(default=False, nullable=False)

    # Verification tokens
    email_verification_token: Optional[str] = Field(default=None, max_length=255, index=True, nullable=True)
    phone_verification_code: Optional[str] = Field(default=None, max_length=10, nullable=True)
    verification_token_expires_at: Optional[datetime] = Field(
        default=None,
        sa_column=Column(DateTime(timezone=True), nullable=True)
    )

    # Timestamps

    created_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        sa_column=Column(
            DateTime(timezone=True),
            nullable=False,
            server_default=func.now(),      # DB-side default
        )
    )

    updated_at: datetime = Field(
        default_factory=lambda: datetime.now(timezone.utc),
        sa_column=Column(
            DateTime(timezone=True),
            nullable=False,
            server_default=func.now(),      # initial default
            onupdate=func.now(),            # DB updates this automatically
        )
    )
    last_login_at: Optional[datetime] = Field(
        default=None,
        sa_column=Column(DateTime(timezone=True), nullable=True)
    )

    def __repr__(self) -> str:
        """String representation of user model."""
        return f"<UserModel(id={self.id}, email={self.email})>"
