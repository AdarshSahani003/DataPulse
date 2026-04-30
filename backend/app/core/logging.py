"""Logging configuration for DataPulse backend."""

import json
import sys
from datetime import datetime
from pathlib import Path

from loguru import logger

from app.core.config import settings


def configure_logging() -> None:
    """Configure Loguru logging."""
    # Create logs directory
    log_dir = Path(settings.LOG_FILE).parent
    log_dir.mkdir(parents=True, exist_ok=True)

    # Remove default handler
    logger.remove()

    # Add console handler
    if settings.LOG_FORMAT == "json":
        logger.add(
            sys.stdout,
            format="{message}",
            level=settings.LOG_LEVEL,
            serialize=True,
        )
    else:
        logger.add(
            sys.stdout,
            format="<level>{time:YYYY-MM-DD HH:mm:ss}</level> | <level>{level: <8}</level> | <cyan>{name}</cyan>:<cyan>{function}</cyan>:<cyan>{line}</cyan> - <level>{message}</level>",
            level=settings.LOG_LEVEL,
            colorize=True,
        )

    # Add file handler
    logger.add(
        settings.LOG_FILE,
        format="{message}" if settings.LOG_FORMAT == "json" else None,
        level=settings.LOG_LEVEL,
        serialize=settings.LOG_FORMAT == "json",
        rotation="10 MB",
        retention="7 days",
    )

    # Add error file handler
    logger.add(
        log_dir / "error.log",
        format="{message}" if settings.LOG_FORMAT == "json" else None,
        level="ERROR",
        serialize=settings.LOG_FORMAT == "json",
        rotation="10 MB",
        retention="30 days",
    )

    logger.info(f"Logging configured | Level: {settings.LOG_LEVEL} | Format: {settings.LOG_FORMAT}")


def log_async_error(exception: Exception, context: str = "") -> None:
    """Log async operation errors."""
    logger.error(f"Async Error | Context: {context} | Error: {str(exception)}", exc_info=True)


def log_database_error(query: str, error: Exception) -> None:
    """Log database errors."""
    logger.error(f"Database Error | Query: {query} | Error: {str(error)}", exc_info=True)


def log_api_call(
    method: str, path: str, status_code: int, duration_ms: float, user_id: int | None = None
) -> None:
    """Log API calls."""
    logger.info(
        f"API Call | Method: {method} | Path: {path} | Status: {status_code} | Duration: {duration_ms}ms | User: {user_id}"
    )


def log_authentication_attempt(email: str, success: bool, reason: str = "") -> None:
    """Log authentication attempts."""
    level = "info" if success else "warning"
    message = f"Auth Attempt | Email: {email} | Success: {success}"
    if reason:
        message += f" | Reason: {reason}"
    if level == "info":
        logger.info(message)
    else:
        logger.warning(message)
