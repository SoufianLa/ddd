"""User entity representing the core domain model."""

from dataclasses import dataclass, field
from datetime import datetime, UTC, timezone
from enum import Enum
from typing import Optional
from uuid import UUID, uuid4

from src.domain.value_objects.email import Email
from src.domain.value_objects.phone_number import PhoneNumber


class UserStatus(str, Enum):
    """User account status."""
    PENDING_VERIFICATION = "pending_verification"
    ACTIVE = "active"
    SUSPENDED = "suspended"
    DELETED = "deleted"


@dataclass
class User:
    """User entity representing a user in the system.
    
    This is the core domain entity for user management.
    It encapsulates user data and business rules.
    """
    
    id: UUID = field(default_factory=uuid4)
    email: Email = field(default=None)
    phone_number: PhoneNumber = field(default=None)
    hashed_password: str = field(default="")
    first_name: str = field(default="")
    last_name: str = field(default="")
    status: UserStatus = field(default=UserStatus.PENDING_VERIFICATION)
    email_verified: bool = field(default=False)
    phone_verified: bool = field(default=False)
    email_verification_token: Optional[str] = field(default=None)
    phone_verification_code: Optional[str] = field(default=None)
    verification_token_expires_at: Optional[datetime] = field(default=None)
    created_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    updated_at: datetime = field(default_factory=lambda: datetime.now(timezone.utc))
    last_login_at: Optional[datetime] = field(default=None)
    
    def __post_init__(self):
        """Validate user data after initialization."""
        if not self.email:
            raise ValueError("Email is required")
        if not self.phone_number:
            raise ValueError("Phone number is required")
    
    @property
    def full_name(self) -> str:
        """Get user's full name."""
        return f"{self.first_name} {self.last_name}".strip()
    
    @property
    def is_verified(self) -> bool:
        """Check if user has completed all verifications."""
        return self.email_verified and self.phone_verified
    
    @property
    def is_active(self) -> bool:
        """Check if user account is active."""
        return self.status == UserStatus.ACTIVE
    
    def verify_email(self) -> None:
        """Mark email as verified and update status if fully verified."""
        self.email_verified = True
        self.email_verification_token = None
        self.verification_token_expires_at = None
        self._update_status_if_verified()
        self.updated_at = datetime.now(timezone.utc)
    
    def verify_phone(self) -> None:
        """Mark phone as verified and update status if fully verified."""
        self.phone_verified = True
        self.phone_verification_code = None
        self.verification_token_expires_at = None
        self._update_status_if_verified()
        self.updated_at = datetime.now(timezone.utc)
    
    def _update_status_if_verified(self) -> None:
        """Update user status to active if all verifications are complete."""
        if self.is_verified and self.status == UserStatus.PENDING_VERIFICATION:
            self.status = UserStatus.ACTIVE
    
    def set_email_verification_token(self, token: str, expires_at: datetime) -> None:
        """Set email verification token with expiration."""
        self.email_verification_token = token
        self.verification_token_expires_at = expires_at
        self.updated_at = datetime.now(timezone.utc)
    
    def set_phone_verification_code(self, code: str, expires_at: datetime) -> None:
        """Set phone verification code with expiration."""
        self.phone_verification_code = code
        self.verification_token_expires_at = expires_at
        self.updated_at = datetime.now(timezone.utc)
    
    def record_login(self) -> None:
        """Record user login timestamp."""
        self.last_login_at = datetime.now(timezone.utc)
        self.updated_at = datetime.now(timezone.utc)
    
    def suspend(self) -> None:
        """Suspend user account."""
        self.status = UserStatus.SUSPENDED
        self.updated_at = datetime.now(timezone.utc)
    
    def activate(self) -> None:
        """Activate user account (requires verification)."""
        if not self.is_verified:
            raise ValueError("Cannot activate unverified user")
        self.status = UserStatus.ACTIVE
        self.updated_at = datetime.now(timezone.utc)
    
    def soft_delete(self) -> None:
        """Soft delete user account."""
        self.status = UserStatus.DELETED
        self.updated_at = datetime.now(timezone.utc)
