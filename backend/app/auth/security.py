"""Security utilities for authentication."""

from datetime import datetime, timedelta, timezone
from typing import Optional

from jose import JWTError, jwt
from passlib.context import CryptContext

from app.core.config import settings
from app.core.exceptions import InvalidTokenError, TokenExpiredError

# Password hashing context
pwd_context = CryptContext(schemes=["bcrypt"], deprecated="auto")


def hash_password(password: str) -> str:
    """Hash a password using bcrypt."""
    return pwd_context.hash(password)


def verify_password(plain_password: str, hashed_password: str) -> bool:
    """Verify a plain password against a hash."""
    return pwd_context.verify(plain_password, hashed_password)


def create_access_token(
    user_id: int, email: str, role: str, expires_delta: Optional[timedelta] = None
) -> str:
    """Create JWT access token."""
    if expires_delta is None:
        expires_delta = timedelta(seconds=settings.JWT_ACCESS_TOKEN_EXPIRY)

    expire = datetime.now(timezone.utc) + expires_delta
    to_encode = {
        "sub": str(user_id),
        "email": email,
        "role": role,
        "exp": expire,
        "iat": datetime.now(timezone.utc),
        "type": "access",
    }

    encoded_jwt = jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.JWT_ALGORITHM)
    return encoded_jwt


def create_refresh_token(user_id: int) -> tuple[str, datetime]:
    """Create JWT refresh token.

    Returns:
        Tuple of (token, expiration_datetime)
    """
    expires_delta = timedelta(seconds=settings.JWT_REFRESH_TOKEN_EXPIRY)
    expire = datetime.now(timezone.utc) + expires_delta

    to_encode = {
        "sub": str(user_id),
        "exp": expire,
        "iat": datetime.now(timezone.utc),
        "type": "refresh",
    }

    encoded_jwt = jwt.encode(to_encode, settings.SECRET_KEY, algorithm=settings.JWT_ALGORITHM)
    return encoded_jwt, expire


def decode_token(token: str, token_type: str = "access") -> dict:
    """Decode and validate JWT token.

    Args:
        token: JWT token string
        token_type: Type of token (access or refresh)

    Returns:
        Decoded token payload

    Raises:
        InvalidTokenError: If token is invalid or has wrong type
        TokenExpiredError: If token has expired
    """
    try:
        payload = jwt.decode(token, settings.SECRET_KEY, algorithms=[settings.JWT_ALGORITHM])

        # Check token type
        if payload.get("type") != token_type:
            raise InvalidTokenError(f"Invalid token type. Expected {token_type}")

        return payload

    except jwt.ExpiredSignatureError as e:
        raise TokenExpiredError() from e
    except JWTError as e:
        raise InvalidTokenError() from e


def extract_user_from_token(token: str) -> dict:
    """Extract user information from access token."""
    payload = decode_token(token, token_type="access")
    return {
        "user_id": int(payload["sub"]),
        "email": payload["email"],
        "role": payload["role"],
    }
