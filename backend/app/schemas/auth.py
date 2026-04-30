"""Authentication schemas."""

from datetime import datetime
from typing import Optional

from pydantic import BaseModel, EmailStr, Field

from app.schemas.common import BaseSchema


class RoleSchema(BaseSchema):
    """Role schema."""

    id: int
    name: str
    description: Optional[str] = None
    permissions: list[str]
    created_at: datetime


class UserBaseSchema(BaseSchema):
    """Base user schema."""

    email: EmailStr
    username: str
    first_name: Optional[str] = None
    last_name: Optional[str] = None


class UserCreateSchema(UserBaseSchema):
    """Schema for user creation."""

    password: str = Field(min_length=8, max_length=255)


class UserLoginSchema(BaseSchema):
    """Schema for user login."""

    email: EmailStr
    password: str


class UserResponseSchema(UserBaseSchema):
    """User response schema."""

    id: int
    role_id: int
    is_active: bool
    is_verified: bool
    last_login: Optional[datetime] = None
    created_at: datetime
    updated_at: datetime


class UserDetailSchema(UserResponseSchema):
    """Detailed user schema."""

    role: RoleSchema


class UserUpdateSchema(BaseSchema):
    """Schema for updating user profile."""

    first_name: Optional[str] = None
    last_name: Optional[str] = None
    username: Optional[str] = None


class PasswordChangeSchema(BaseSchema):
    """Schema for changing password."""

    old_password: str
    new_password: str = Field(min_length=8, max_length=255)


class PasswordResetRequestSchema(BaseSchema):
    """Schema for requesting password reset."""

    email: EmailStr


class PasswordResetSchema(BaseSchema):
    """Schema for resetting password."""

    token: str
    new_password: str = Field(min_length=8, max_length=255)


class EmailVerificationSchema(BaseSchema):
    """Schema for email verification."""

    token: str


class TokenSchema(BaseSchema):
    """Token response schema."""

    access_token: str
    refresh_token: str
    token_type: str = "bearer"
    expires_in: int


class RefreshTokenSchema(BaseSchema):
    """Schema for refresh token request."""

    refresh_token: str


class TokenResponseSchema(BaseSchema):
    """Token response with user info."""

    access_token: str
    refresh_token: str
    token_type: str
    expires_in: int
    user: UserDetailSchema
