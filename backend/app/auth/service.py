"""Authentication service layer."""

import hashlib
from typing import Optional

from sqlalchemy.ext.asyncio import AsyncSession

from app.auth.repository import AuthRepository
from app.auth.security import (
    create_access_token,
    create_refresh_token,
    decode_token,
    hash_password,
    verify_password,
)
from app.core.exceptions import (
    AuthenticationError,
    DuplicateResourceError,
    InvalidTokenError,
    ResourceNotFoundError,
)
from app.models import User


class AuthService:
    """Authentication service."""

    def __init__(self, db: AsyncSession) -> None:
        self.db = db
        self.repo = AuthRepository(db)

    async def register_user(
        self,
        email: str,
        username: str,
        password: str,
        first_name: Optional[str] = None,
        last_name: Optional[str] = None,
    ) -> User:
        """Register a new user."""
        # Check if email or username already exists
        existing_email = await self.repo.get_user_by_email(email)
        if existing_email:
            raise DuplicateResourceError("User", "email", email)

        existing_username = await self.repo.get_user_by_username(username)
        if existing_username:
            raise DuplicateResourceError("User", "username", username)

        # Create user with viewer role (role_id = 3)
        user = await self.repo.create_user(
            email=email,
            username=username,
            password=password,
            first_name=first_name,
            last_name=last_name,
            role_id=3,  # Viewer role
        )

        await self.repo.commit()
        return user

    async def authenticate_user(self, email: str, password: str) -> User:
        """Authenticate user with email and password."""
        user = await self.repo.get_user_by_email(email)

        if not user:
            raise AuthenticationError("Invalid email or password")

        if not user.is_active:
            raise AuthenticationError("User account is inactive")

        if not verify_password(password, user.password_hash):
            raise AuthenticationError("Invalid email or password")

        # Update last login
        await self.repo.update_last_login(user)
        await self.repo.commit()

        return user

    async def create_tokens(self, user: User) -> tuple[str, str, dict]:
        """Create access and refresh tokens for user.

        Returns:
            Tuple of (access_token, refresh_token, token_info_dict)
        """
        access_token = create_access_token(user.id, user.email, user.role.name)
        refresh_token, expires_at = create_refresh_token(user.id)

        # Hash and store refresh token
        refresh_token_hash = hashlib.sha256(refresh_token.encode()).hexdigest()
        await self.repo.save_refresh_token(user.id, refresh_token_hash, expires_at)
        await self.repo.commit()

        return access_token, refresh_token, {
            "access_token": access_token,
            "refresh_token": refresh_token,
            "expires_in": 900,  # 15 minutes
            "token_type": "bearer",
        }

    async def refresh_access_token(self, refresh_token: str) -> tuple[str, str]:
        """Refresh access token using refresh token.

        Returns:
            Tuple of (new_access_token, new_refresh_token)
        """
        # Validate refresh token
        try:
            payload = decode_token(refresh_token, token_type="refresh")
        except Exception as e:
            raise InvalidTokenError("Invalid or expired refresh token") from e

        user_id = int(payload["sub"])

        # Get user
        user = await self.repo.get_user_by_id(user_id)
        if not user or not user.is_active:
            raise AuthenticationError("User not found or inactive")

        # Check if refresh token is in database and valid
        refresh_token_hash = hashlib.sha256(refresh_token.encode()).hexdigest()
        stored_token = await self.repo.get_refresh_token(refresh_token_hash)
        if not stored_token:
            raise InvalidTokenError("Refresh token not found or revoked")

        # Create new tokens
        new_access_token = create_access_token(user.id, user.email, user.role.name)

        # If rotation enabled, create new refresh token
        if import_settings().JWT_REFRESH_TOKEN_ROTATION:
            new_refresh_token, expires_at = create_refresh_token(user.id)
            # Revoke old token
            await self.repo.revoke_refresh_token(stored_token)
            # Store new token
            new_refresh_token_hash = hashlib.sha256(new_refresh_token.encode()).hexdigest()
            await self.repo.save_refresh_token(user.id, new_refresh_token_hash, expires_at)
            await self.repo.commit()
            return new_access_token, new_refresh_token

        return new_access_token, refresh_token

    async def get_user(self, user_id: int) -> User:
        """Get user by ID."""
        user = await self.repo.get_user_by_id(user_id)
        if not user:
            raise ResourceNotFoundError("User", user_id)
        return user

    async def update_user_password(self, user_id: int, old_password: str, new_password: str) -> None:
        """Update user password."""
        user = await self.get_user(user_id)

        # Verify old password
        if not verify_password(old_password, user.password_hash):
            raise AuthenticationError("Current password is incorrect")

        # Update password
        user.password_hash = hash_password(new_password)
        await self.db.flush()

        # Revoke all existing refresh tokens
        await self.repo.revoke_user_tokens(user_id)
        await self.repo.commit()

    async def update_user_profile(
        self,
        user_id: int,
        first_name: Optional[str] = None,
        last_name: Optional[str] = None,
        username: Optional[str] = None,
    ) -> User:
        """Update user profile information."""
        user = await self.get_user(user_id)

        # Check if username is already taken
        if username and username != user.username:
            existing = await self.repo.get_user_by_username(username)
            if existing:
                raise DuplicateResourceError("User", "username", username)

        update_data = {}
        if first_name is not None:
            update_data["first_name"] = first_name
        if last_name is not None:
            update_data["last_name"] = last_name
        if username is not None:
            update_data["username"] = username

        if update_data:
            user = await self.repo.update_user(user, **update_data)
            await self.repo.commit()

        return user

    async def logout(self, user_id: int, refresh_token: str) -> None:
        """Logout user by revoking refresh token."""
        try:
            refresh_token_hash = hashlib.sha256(refresh_token.encode()).hexdigest()
            stored_token = await self.repo.get_refresh_token(refresh_token_hash)
            if stored_token:
                await self.repo.revoke_refresh_token(stored_token)
                await self.repo.commit()
        except Exception:
            pass  # Silently fail for logout


def import_settings():
    """Import settings module."""
    from app.core.config import settings

    return settings
