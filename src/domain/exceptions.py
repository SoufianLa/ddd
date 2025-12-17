"""Domain exceptions for the authentication system."""


class DomainException(Exception):
    """Base exception for domain layer."""
    pass


class UserAlreadyExistsError(DomainException):
    """Raised when attempting to create a user that already exists."""
    
    def __init__(self, identifier: str):
        self.identifier = identifier
        super().__init__(f"User with identifier '{identifier}' already exists")


class UserNotFoundError(DomainException):
    """Raised when a user cannot be found."""
    
    def __init__(self, identifier: str):
        self.identifier = identifier
        super().__init__(f"User with identifier '{identifier}' not found")


class InvalidCredentialsError(DomainException):
    """Raised when login credentials are invalid."""
    
    def __init__(self):
        super().__init__("Invalid email or password")


class InvalidEmailError(DomainException):
    """Raised when email format is invalid."""
    
    def __init__(self, email: str):
        self.email = email
        super().__init__(f"Invalid email format: '{email}'")


class InvalidPhoneNumberError(DomainException):
    """Raised when phone number format is invalid."""
    
    def __init__(self, phone: str):
        self.phone = phone
        super().__init__(f"Invalid phone number format: '{phone}'")


class VerificationTokenExpiredError(DomainException):
    """Raised when a verification token has expired."""
    
    def __init__(self):
        super().__init__("Verification token has expired")


class InvalidVerificationTokenError(DomainException):
    """Raised when a verification token is invalid."""
    
    def __init__(self):
        super().__init__("Invalid verification token")


class UserNotVerifiedError(DomainException):
    """Raised when attempting an action that requires verification."""
    
    def __init__(self, verification_type: str):
        self.verification_type = verification_type
        super().__init__(f"User {verification_type} is not verified")
