"""Phone number value object with validation."""

import re
from dataclasses import dataclass

from src.domain.exceptions import InvalidPhoneNumberError


@dataclass(frozen=True)
class PhoneNumber:
    """Phone number value object with international format support.
    
    This is an immutable value object that validates and normalizes
    phone numbers to E.164 format.
    """
    
    value: str
    
    # E.164 format: +[country code][number] (max 15 digits)
    PHONE_REGEX = re.compile(r'^\+?[1-9]\d{1,14}$')
    
    def __post_init__(self):
        """Validate and normalize phone number after initialization."""
        if not self.value:
            raise InvalidPhoneNumberError("Phone number cannot be empty")
        
        # Remove common formatting characters
        cleaned = re.sub(r'[\s\-\(\)\.]', '', self.value)
        
        # Ensure it starts with +
        if not cleaned.startswith('+'):
            # Assume it's missing the + prefix
            cleaned = '+' + cleaned
        
        # Validate format
        if not self.PHONE_REGEX.match(cleaned):
            raise InvalidPhoneNumberError(self.value)
        
        # Store normalized value
        object.__setattr__(self, 'value', cleaned)
    
    def __str__(self) -> str:
        """Return string representation of phone number."""
        return self.value
    
    def __eq__(self, other) -> bool:
        """Compare phone numbers by value."""
        if not isinstance(other, PhoneNumber):
            return False
        return self.value == other.value
    
    def __hash__(self) -> int:
        """Make PhoneNumber hashable for use in sets and dicts."""
        return hash(self.value)
    
    @property
    def country_code(self) -> str:
        """Extract country code from phone number."""
        # Simple extraction - first 1-3 digits after +
        match = re.match(r'\+(\d{1,3})', self.value)
        return match.group(1) if match else ""
    
    @property
    def national_number(self) -> str:
        """Get national number without country code."""
        return self.value[len(self.country_code) + 1:]
