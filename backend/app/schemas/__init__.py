"""Schemas module."""

from app.schemas.analytics import (
    AIQueryCreateSchema,
    AIQueryResponseSchema,
    AnomalyDetectionSchema,
    AnalyticsMetricsSchema,
    DataQualityReportSchema,
    ForecastCreateSchema,
    ForecastResponseSchema,
    ReportCreateSchema,
    ReportResponseSchema,
    ReportUpdateSchema,
)
from app.schemas.auth import (
    EmailVerificationSchema,
    PasswordChangeSchema,
    PasswordResetRequestSchema,
    PasswordResetSchema,
    RefreshTokenSchema,
    RoleSchema,
    TokenResponseSchema,
    TokenSchema,
    UserCreateSchema,
    UserDetailSchema,
    UserLoginSchema,
    UserResponseSchema,
    UserUpdateSchema,
)
from app.schemas.common import (
    APIResponse,
    BaseSchema,
    ErrorResponse,
    MessageResponse,
    PaginatedResponse,
    PaginationParams,
)
from app.schemas.dataset import (
    AlertResponseSchema,
    DatasetCreateSchema,
    DatasetDetailSchema,
    DatasetResponseSchema,
    DatasetUpdateSchema,
    DatasetVersionSchema,
    NotificationResponseSchema,
    PipelineCreateSchema,
    PipelineDetailSchema,
    PipelineExecuteSchema,
    PipelineJobResponseSchema,
    PipelineResponseSchema,
    PipelineUpdateSchema,
)
from app.schemas.user import AuditLogSchema, UserManagementSchema, UserStatusUpdateSchema

__all__ = [
    # Common
    "BaseSchema",
    "PaginationParams",
    "PaginatedResponse",
    "APIResponse",
    "ErrorResponse",
    "MessageResponse",
    # Auth
    "UserCreateSchema",
    "UserLoginSchema",
    "UserResponseSchema",
    "UserDetailSchema",
    "UserUpdateSchema",
    "PasswordChangeSchema",
    "PasswordResetRequestSchema",
    "PasswordResetSchema",
    "EmailVerificationSchema",
    "TokenSchema",
    "RefreshTokenSchema",
    "TokenResponseSchema",
    "RoleSchema",
    # User
    "UserManagementSchema",
    "UserStatusUpdateSchema",
    "AuditLogSchema",
    # Dataset
    "DatasetCreateSchema",
    "DatasetUpdateSchema",
    "DatasetResponseSchema",
    "DatasetDetailSchema",
    "DatasetVersionSchema",
    # Pipeline
    "PipelineCreateSchema",
    "PipelineUpdateSchema",
    "PipelineResponseSchema",
    "PipelineDetailSchema",
    "PipelineJobResponseSchema",
    "PipelineExecuteSchema",
    # Analytics
    "AIQueryCreateSchema",
    "AIQueryResponseSchema",
    "ReportCreateSchema",
    "ReportUpdateSchema",
    "ReportResponseSchema",
    "ForecastCreateSchema",
    "ForecastResponseSchema",
    "AnalyticsMetricsSchema",
    "DataQualityReportSchema",
    "AnomalyDetectionSchema",
    # Alerts
    "AlertResponseSchema",
    "NotificationResponseSchema",
]
