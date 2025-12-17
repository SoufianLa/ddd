"""Email value object with validation."""

import re
from dataclasses import dataclass

from src.domain.exceptions import InvalidEmailError


@dataclass(frozen=True)
class Email:
    """Email value object ensuring valid email format.
    
    This is an immutable value object that validates email format
    and provides equality comparison.
    """
    
    value: str
    
    # RFC 5322 compliant email regex (simplified)
    EMAIL_REGEX = re.compile(
        r'^[a-zA-Z0-9._%+-]+@[a-zA-Z0-9.-]+\.[a-zA-Z]{2,}$'
    )
    
    def __post_init__(self):
        """Validate email format after initialization."""
        if not self.value:
            raise InvalidEmailError("Email cannot be empty")
        
        if not self.EMAIL_REGEX.match(self.value):
            raise InvalidEmailError(self.value)
        
        # Normalize email to lowercase
        object.__setattr__(self, 'value', self.value.lower().strip())
    
    def __str__(self) -> str:
        """Return string representation of email."""
        return self.value
    
    def __eq__(self, other) -> bool:
        """Compare emails by value."""
        if not isinstance(other, Email):
            return False
        return self.value == other.value
    
    def __hash__(self) -> int:
        """Make Email hashable for use in sets and dicts."""
        return hash(self.value)
