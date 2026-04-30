"""API module."""

from app.api.auth_routes import router as auth_router
from app.api.health_routes import router as health_router
from app.api.user_routes import router as user_router

__all__ = ["auth_router", "user_router", "health_router"]
