"""Main FastAPI application."""

import asyncio

from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from loguru import logger

from app.api import auth_router, health_router, user_router
from app.core.config import settings
from app.core.database import create_tables, get_db
from app.core.exceptions import DataPulseException
from app.core.logging import configure_logging
from app.models import Base, Role
from sqlalchemy import select

# Configure logging
configure_logging()

# Create FastAPI app
app = FastAPI(
    title=settings.API_TITLE,
    description=settings.API_DESCRIPTION,
    version=settings.API_VERSION,
    openapi_url="/api/openapi.json",
    docs_url="/api/docs",
    redoc_url="/api/redoc",
)

# Add CORS middleware
app.add_middleware(
    CORSMiddleware,
    allow_origins=settings.ALLOWED_ORIGINS,
    allow_credentials=settings.CORS_CREDENTIALS,
    allow_methods=["*"],
    allow_headers=["*"],
)


# Exception handlers
@app.exception_handler(DataPulseException)
async def datapulse_exception_handler(request, exc):
    """Handle DataPulse exceptions."""
    return {
        "detail": exc.message,
        "error_code": exc.__class__.__name__,
        "status_code": exc.status_code,
    }


@app.exception_handler(Exception)
async def general_exception_handler(request, exc):
    """Handle general exceptions."""
    logger.error(f"Unhandled exception: {str(exc)}", exc_info=True)
    return {
        "detail": "Internal server error",
        "error_code": "INTERNAL_ERROR",
        "status_code": 500,
    }


# Startup event
@app.on_event("startup")
async def startup_event():
    """Initialize database and seed default data."""
    logger.info("Starting DataPulse API...")

    try:
        # Create tables
        await create_tables()
        logger.info("Database tables created/verified")

        # Seed default roles if they don't exist
        from sqlalchemy.ext.asyncio import AsyncSession

        async for db in get_db():
            # Check if roles exist
            stmt = select(Role)
            result = await db.execute(stmt)
            existing_roles = result.scalars().all()

            if not existing_roles:
                logger.info("Seeding default roles...")

                default_roles = [
                    Role(
                        name="admin",
                        description="Administrator with full access",
                        permissions=[
                            "manage_users",
                            "create_dataset",
                            "delete_dataset",
                            "view_audit_logs",
                        ],
                    ),
                    Role(
                        name="analyst",
                        description="Data analyst with analysis permissions",
                        permissions=["create_dataset", "read_dataset", "create_report"],
                    ),
                    Role(
                        name="viewer",
                        description="Viewer with read-only access",
                        permissions=["read_dataset"],
                    ),
                ]

                for role in default_roles:
                    db.add(role)

                await db.commit()
                logger.info("Default roles created")

            break

        logger.info("DataPulse API started successfully")

    except Exception as e:
        logger.error(f"Startup failed: {str(e)}", exc_info=True)
        raise


@app.on_event("shutdown")
async def shutdown_event():
    """Cleanup on shutdown."""
    logger.info("Shutting down DataPulse API...")
    logger.info("DataPulse API shutdown complete")


# Include routers
app.include_router(health_router, prefix="/api")
app.include_router(auth_router, prefix="/api")
app.include_router(user_router, prefix="/api")


@app.get("/")
async def root():
    """Root endpoint."""
    return {
        "name": settings.API_TITLE,
        "version": settings.API_VERSION,
        "status": "running",
        "docs": "/api/docs",
    }


if __name__ == "__main__":
    import uvicorn

    uvicorn.run(
        "app.main:app",
        host="0.0.0.0",
        port=8000,
        reload=settings.DEBUG,
        log_level="info",
    )
