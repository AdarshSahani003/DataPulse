"""User management schemas."""

from datetime import datetime
from typing import Optional

from pydantic import EmailStr, Field

from app.schemas.common import BaseSchema


class UserManagementSchema(BaseSchema):
    """Schema for user management endpoints."""

    id: int
    email: EmailStr
    username: str
    first_name: Optional[str] = None
    last_name: Optional[str] = None
    role_name: str
    is_active: bool
    is_verified: bool
    last_login: Optional[datetime] = None
    created_at: datetime
    updated_at: datetime


class UserRoleUpdateSchema(BaseSchema):
    """Schema for updating user role."""

    role_id: int


class UserStatusUpdateSchema(BaseSchema):
    """Schema for updating user status."""

    is_active: bool


class AuditLogSchema(BaseSchema):
    """Audit log schema."""

    id: int
    user_id: int
    action: str
    resource_type: str
    resource_id: Optional[int] = None
    changes: Optional[dict] = None
    ip_address: Optional[str] = None
    user_agent: Optional[str] = None
    created_at: datetime
