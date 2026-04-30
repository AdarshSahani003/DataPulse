"""Core module for DataPulse backend."""

from app.core.config import settings
from app.core.constants import ROLE_PERMISSIONS, Roles
from app.core.exceptions import (
    AuthenticationError,
    AuthorizationError,
    DataPulseException,
    DatabaseError,
    DuplicateResourceError,
    ExternalServiceError,
    InvalidRoleError,
    InvalidTokenError,
    OpenAIError,
    RateLimitError,
    ResourceNotFoundError,
    S3Error,
    TokenExpiredError,
    ValidationError,
)
from app.core.logging import configure_logging, log_api_call, log_authentication_attempt

__all__ = [
    "settings",
    "configure_logging",
    "log_api_call",
    "log_authentication_attempt",
    "Roles",
    "ROLE_PERMISSIONS",
    "DataPulseException",
    "ValidationError",
    "AuthenticationError",
    "AuthorizationError",
    "ResourceNotFoundError",
    "DuplicateResourceError",
    "DatabaseError",
    "ExternalServiceError",
    "RateLimitError",
    "InvalidTokenError",
    "TokenExpiredError",
    "InvalidRoleError",
    "S3Error",
    "OpenAIError",
]
