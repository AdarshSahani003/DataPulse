"""Authentication module."""

from app.auth.dependencies import (
    get_current_user,
    optional_current_user,
    require_admin,
    require_analyst_or_admin,
    require_permission,
    require_role,
)
from app.auth.security import (
    create_access_token,
    create_refresh_token,
    decode_token,
    extract_user_from_token,
    hash_password,
    verify_password,
)
from app.auth.service import AuthService

__all__ = [
    "AuthService",
    "get_current_user",
    "optional_current_user",
    "require_admin",
    "require_analyst_or_admin",
    "require_role",
    "require_permission",
    "hash_password",
    "verify_password",
    "create_access_token",
    "create_refresh_token",
    "decode_token",
    "extract_user_from_token",
]
