"""User management API routes."""

from fastapi import APIRouter, Depends, HTTPException, Query, status
from sqlalchemy import select
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth import require_admin
from app.core.database import get_db
from app.models import AuditLog, User
from app.schemas import (
    AuditLogSchema,
    MessageResponse,
    PaginatedResponse,
    PaginationParams,
    UserManagementSchema,
    UserRoleUpdateSchema,
    UserStatusUpdateSchema,
)

router = APIRouter(prefix="/users", tags=["user-management"])


@router.get("", response_model=PaginatedResponse[UserManagementSchema])
async def list_users(
    current_user: User = Depends(require_admin),
    db: AsyncSession = Depends(get_db),
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
) -> dict:
    """List all users (admin only)."""
    stmt = select(User).offset((page - 1) * page_size).limit(page_size)
    result = await db.execute(stmt)
    users = result.scalars().all()

    # Get total count
    count_stmt = select(User)
    count_result = await db.execute(count_stmt)
    total = len(count_result.scalars().all())

    total_pages = (total + page_size - 1) // page_size

    return {
        "data": [
            UserManagementSchema(
                id=u.id,
                email=u.email,
                username=u.username,
                first_name=u.first_name,
                last_name=u.last_name,
                role_name=u.role.name,
                is_active=u.is_active,
                is_verified=u.is_verified,
                last_login=u.last_login,
                created_at=u.created_at,
                updated_at=u.updated_at,
            )
            for u in users
        ],
        "total": total,
        "page": page,
        "page_size": page_size,
        "total_pages": total_pages,
    }


@router.get("/{user_id}", response_model=UserManagementSchema)
async def get_user(
    user_id: int,
    current_user: User = Depends(require_admin),
    db: AsyncSession = Depends(get_db),
) -> dict:
    """Get specific user details (admin only)."""
    stmt = select(User).where(User.id == user_id)
    result = await db.execute(stmt)
    user = result.scalars().first()

    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

    return UserManagementSchema(
        id=user.id,
        email=user.email,
        username=user.username,
        first_name=user.first_name,
        last_name=user.last_name,
        role_name=user.role.name,
        is_active=user.is_active,
        is_verified=user.is_verified,
        last_login=user.last_login,
        created_at=user.created_at,
        updated_at=user.updated_at,
    )


@router.put("/{user_id}/role", response_model=MessageResponse)
async def update_user_role(
    user_id: int,
    role_data: UserRoleUpdateSchema,
    current_user: User = Depends(require_admin),
    db: AsyncSession = Depends(get_db),
) -> dict:
    """Update user role (admin only)."""
    stmt = select(User).where(User.id == user_id)
    result = await db.execute(stmt)
    user = result.scalars().first()

    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

    user.role_id = role_data.role_id
    await db.commit()

    return {"message": "User role updated successfully"}


@router.put("/{user_id}/status", response_model=MessageResponse)
async def update_user_status(
    user_id: int,
    status_data: UserStatusUpdateSchema,
    current_user: User = Depends(require_admin),
    db: AsyncSession = Depends(get_db),
) -> dict:
    """Update user active status (admin only)."""
    stmt = select(User).where(User.id == user_id)
    result = await db.execute(stmt)
    user = result.scalars().first()

    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

    user.is_active = status_data.is_active
    await db.commit()

    return {"message": "User status updated successfully"}


@router.delete("/{user_id}", response_model=MessageResponse)
async def delete_user(
    user_id: int,
    current_user: User = Depends(require_admin),
    db: AsyncSession = Depends(get_db),
) -> dict:
    """Soft delete user (admin only)."""
    stmt = select(User).where(User.id == user_id)
    result = await db.execute(stmt)
    user = result.scalars().first()

    if not user:
        raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="User not found")

    # Soft delete by deactivating
    user.is_active = False
    await db.commit()

    return {"message": "User deleted successfully"}


@router.get("/audit-logs/all", response_model=PaginatedResponse[AuditLogSchema])
async def get_audit_logs(
    current_user: User = Depends(require_admin),
    db: AsyncSession = Depends(get_db),
    page: int = Query(1, ge=1),
    page_size: int = Query(20, ge=1, le=100),
) -> dict:
    """Get audit logs (admin only)."""
    stmt = (
        select(AuditLog)
        .order_by(AuditLog.created_at.desc())
        .offset((page - 1) * page_size)
        .limit(page_size)
    )
    result = await db.execute(stmt)
    logs = result.scalars().all()

    # Get total count
    count_stmt = select(AuditLog)
    count_result = await db.execute(count_stmt)
    total = len(count_result.scalars().all())

    total_pages = (total + page_size - 1) // page_size

    return {
        "data": [AuditLogSchema.from_orm(log) for log in logs],
        "total": total,
        "page": page,
        "page_size": page_size,
        "total_pages": total_pages,
    }
