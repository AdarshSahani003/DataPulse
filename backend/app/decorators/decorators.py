"""Custom decorators for authentication, logging, and performance."""

import functools
import time
from typing import Callable, Optional

from loguru import logger

from app.core.exceptions import AuthorizationError


def log_execution_time(func: Callable) -> Callable:
    """Decorator to log function execution time."""

    @functools.wraps(func)
    async def async_wrapper(*args, **kwargs):
        start_time = time.time()
        try:
            result = await func(*args, **kwargs)
            execution_time = time.time() - start_time
            logger.info(
                f"Function '{func.__name__}' executed in {execution_time:.3f}s | Status: Success"
            )
            return result
        except Exception as e:
            execution_time = time.time() - start_time
            logger.error(
                f"Function '{func.__name__}' failed after {execution_time:.3f}s | Error: {str(e)}"
            )
            raise

    @functools.wraps(func)
    def sync_wrapper(*args, **kwargs):
        start_time = time.time()
        try:
            result = func(*args, **kwargs)
            execution_time = time.time() - start_time
            logger.info(
                f"Function '{func.__name__}' executed in {execution_time:.3f}s | Status: Success"
            )
            return result
        except Exception as e:
            execution_time = time.time() - start_time
            logger.error(
                f"Function '{func.__name__}' failed after {execution_time:.3f}s | Error: {str(e)}"
            )
            raise

    if hasattr(func, "__await__"):
        return async_wrapper
    return sync_wrapper


def require_permission_decorator(permission: str) -> Callable:
    """Decorator to check user permission."""

    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        async def async_wrapper(*args, current_user=None, **kwargs):
            if not current_user:
                raise AuthorizationError("User not authenticated")

            from app.core.constants import ROLE_PERMISSIONS

            user_permissions = ROLE_PERMISSIONS.get(current_user.role.name, [])
            if permission not in user_permissions:
                raise AuthorizationError(f"Missing permission: {permission}")

            logger.info(
                f"Permission check passed for user {current_user.id} | Permission: {permission}"
            )
            return await func(*args, current_user=current_user, **kwargs)

        return async_wrapper

    return decorator


def audit_log(action: str, resource_type: str) -> Callable:
    """Decorator to automatically log audit trails."""

    def decorator(func: Callable) -> Callable:
        @functools.wraps(func)
        async def wrapper(*args, current_user=None, **kwargs):
            result = await func(*args, current_user=current_user, **kwargs)

            if current_user:
                logger.info(
                    f"Audit | User: {current_user.id} | Action: {action} | Resource: {resource_type} | Status: Success"
                )

            return result

        return wrapper

    return decorator
