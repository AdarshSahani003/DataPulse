"""Authentication API routes."""

from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.auth import AuthService, get_current_user
from app.auth.service import AuthService
from app.core.config import settings
from app.core.database import get_db
from app.core.exceptions import (
    AuthenticationError,
    DuplicateResourceError,
    ResourceNotFoundError,
)
from app.core.logging import log_authentication_attempt
from app.models import User
from app.schemas import (
    MessageResponse,
    PasswordChangeSchema,
    PasswordResetRequestSchema,
    PasswordResetSchema,
    RefreshTokenSchema,
    TokenResponseSchema,
    TokenSchema,
    UserCreateSchema,
    UserDetailSchema,
    UserLoginSchema,
    UserResponseSchema,
    UserUpdateSchema,
)

router = APIRouter(prefix="/auth", tags=["authentication"])


@router.post("/register", response_model=UserResponseSchema, status_code=status.HTTP_201_CREATED)
async def register(
    user_data: UserCreateSchema,
    db: AsyncSession = Depends(get_db),
) -> User:
    """Register a new user."""
    try:
        auth_service = AuthService(db)
        user = await auth_service.register_user(
            email=user_data.email,
            username=user_data.username,
            password=user_data.password,
            first_name=user_data.first_name,
            last_name=user_data.last_name,
        )
        log_authentication_attempt(user_data.email, True, "user_registration")
        return user
    except DuplicateResourceError as e:
        log_authentication_attempt(user_data.email, False, str(e))
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(e)) from e
    except Exception as e:
        log_authentication_attempt(user_data.email, False, str(e))
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="Registration failed"
        ) from e


@router.post("/login", response_model=TokenResponseSchema)
async def login(
    credentials: UserLoginSchema,
    db: AsyncSession = Depends(get_db),
) -> dict:
    """Login user and receive tokens."""
    try:
        auth_service = AuthService(db)
        user = await auth_service.authenticate_user(credentials.email, credentials.password)

        access_token, refresh_token, token_info = await auth_service.create_tokens(user)
        log_authentication_attempt(credentials.email, True, "login")

        # Get updated user with role relationship
        user_detail = await auth_service.get_user(user.id)

        return {
            **token_info,
            "user": UserDetailSchema.from_orm(user_detail),
        }
    except AuthenticationError as e:
        log_authentication_attempt(credentials.email, False, str(e))
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail=str(e)) from e
    except Exception as e:
        log_authentication_attempt(credentials.email, False, str(e))
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Login failed") from e


@router.post("/refresh", response_model=TokenSchema)
async def refresh_token(
    token_data: RefreshTokenSchema,
    db: AsyncSession = Depends(get_db),
) -> dict:
    """Refresh access token using refresh token."""
    try:
        auth_service = AuthService(db)
        new_access_token, new_refresh_token = await auth_service.refresh_access_token(
            token_data.refresh_token
        )
        return {
            "access_token": new_access_token,
            "refresh_token": new_refresh_token,
            "token_type": "bearer",
            "expires_in": settings.JWT_ACCESS_TOKEN_EXPIRY,
        }
    except Exception as e:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail=str(e)) from e


@router.post("/logout", response_model=MessageResponse)
async def logout(
    token_data: RefreshTokenSchema,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> dict:
    """Logout user by revoking refresh token."""
    try:
        auth_service = AuthService(db)
        await auth_service.logout(current_user.id, token_data.refresh_token)
        return {"message": "Successfully logged out"}
    except Exception:
        return {"message": "Logout processed"}


@router.get("/me", response_model=UserDetailSchema)
async def get_current_user_info(
    current_user: User = Depends(get_current_user),
) -> User:
    """Get current authenticated user information."""
    return current_user


@router.get("/profile", response_model=UserDetailSchema)
async def get_profile(
    current_user: User = Depends(get_current_user),
) -> User:
    """Get current user profile."""
    return current_user


@router.put("/profile", response_model=UserDetailSchema)
async def update_profile(
    profile_data: UserUpdateSchema,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> User:
    """Update user profile."""
    try:
        auth_service = AuthService(db)
        updated_user = await auth_service.update_user_profile(
            current_user.id,
            first_name=profile_data.first_name,
            last_name=profile_data.last_name,
            username=profile_data.username,
        )
        return updated_user
    except DuplicateResourceError as e:
        raise HTTPException(status_code=status.HTTP_409_CONFLICT, detail=str(e)) from e
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="Profile update failed"
        ) from e


@router.put("/password", response_model=MessageResponse)
async def change_password(
    password_data: PasswordChangeSchema,
    current_user: User = Depends(get_current_user),
    db: AsyncSession = Depends(get_db),
) -> dict:
    """Change user password."""
    try:
        auth_service = AuthService(db)
        await auth_service.update_user_password(
            current_user.id,
            password_data.old_password,
            password_data.new_password,
        )
        return {"message": "Password changed successfully"}
    except AuthenticationError as e:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail=str(e)) from e
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="Password change failed"
        ) from e


@router.post("/password-reset", response_model=MessageResponse)
async def request_password_reset(
    request_data: PasswordResetRequestSchema,
) -> dict:
    """Request password reset (placeholder)."""
    # This is a placeholder implementation
    # In production, send email with reset token
    return {"message": "If user exists, password reset email has been sent"}


@router.post("/password-reset/confirm", response_model=MessageResponse)
async def confirm_password_reset(
    reset_data: PasswordResetSchema,
) -> dict:
    """Confirm password reset with token (placeholder)."""
    # This is a placeholder implementation
    # In production, validate token and reset password
    return {"message": "Password has been reset"}
