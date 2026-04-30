"""Health check and status endpoints."""

from datetime import datetime

from fastapi import APIRouter

from app.core.config import settings

router = APIRouter(tags=["health"])


@router.get("/health")
async def health_check() -> dict:
    """Health check endpoint."""
    return {
        "status": "ok",
        "timestamp": datetime.utcnow().isoformat(),
        "environment": settings.ENV,
        "version": "1.0.0",
    }


@router.get("/ready")
async def readiness_check() -> dict:
    """Readiness check endpoint."""
    return {
        "ready": True,
        "timestamp": datetime.utcnow().isoformat(),
    }
