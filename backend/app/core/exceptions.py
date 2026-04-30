"""Custom exceptions for DataPulse backend."""


class DataPulseException(Exception):
    """Base exception for DataPulse."""

    def __init__(self, message: str, status_code: int = 400) -> None:
        self.message = message
        self.status_code = status_code
        super().__init__(message)


class ValidationError(DataPulseException):
    """Validation error."""

    def __init__(self, message: str) -> None:
        super().__init__(message, status_code=422)


class AuthenticationError(DataPulseException):
    """Authentication error."""

    def __init__(self, message: str = "Invalid credentials") -> None:
        super().__init__(message, status_code=401)


class AuthorizationError(DataPulseException):
    """Authorization error."""

    def __init__(self, message: str = "Insufficient permissions") -> None:
        super().__init__(message, status_code=403)


class ResourceNotFoundError(DataPulseException):
    """Resource not found error."""

    def __init__(self, resource: str, identifier: str | int) -> None:
        message = f"{resource} with identifier '{identifier}' not found"
        super().__init__(message, status_code=404)


class DuplicateResourceError(DataPulseException):
    """Duplicate resource error."""

    def __init__(self, resource: str, field: str, value: str) -> None:
        message = f"{resource} with {field} '{value}' already exists"
        super().__init__(message, status_code=409)


class DatabaseError(DataPulseException):
    """Database operation error."""

    def __init__(self, message: str = "Database operation failed") -> None:
        super().__init__(message, status_code=500)


class ExternalServiceError(DataPulseException):
    """External service error."""

    def __init__(self, service: str, message: str) -> None:
        msg = f"{service} error: {message}"
        super().__init__(msg, status_code=502)


class RateLimitError(DataPulseException):
    """Rate limit exceeded."""

    def __init__(self, retry_after: int = 60) -> None:
        self.retry_after = retry_after
        super().__init__("Rate limit exceeded", status_code=429)


class InvalidTokenError(AuthenticationError):
    """Invalid token error."""

    def __init__(self, message: str = "Invalid or expired token") -> None:
        super().__init__(message)


class TokenExpiredError(AuthenticationError):
    """Token expired error."""

    def __init__(self, message: str = "Token has expired") -> None:
        super().__init__(message)


class InvalidRoleError(AuthorizationError):
    """Invalid role error."""

    def __init__(self, role: str) -> None:
        super().__init__(f"Invalid role: {role}")


class S3Error(ExternalServiceError):
    """AWS S3 error."""

    def __init__(self, message: str) -> None:
        super().__init__("AWS S3", message)


class OpenAIError(ExternalServiceError):
    """OpenAI API error."""

    def __init__(self, message: str) -> None:
        super().__init__("OpenAI API", message)


class CeleryTaskError(DataPulseException):
    """Celery task error."""

    def __init__(self, task_name: str, message: str) -> None:
        msg = f"Task '{task_name}' failed: {message}"
        super().__init__(msg, status_code=500)
