"""Application constants."""

# Roles
class Roles:
    ADMIN = "admin"
    ANALYST = "analyst"
    VIEWER = "viewer"

    @staticmethod
    def is_valid(role: str) -> bool:
        return role in [Roles.ADMIN, Roles.ANALYST, Roles.VIEWER]

    @staticmethod
    def get_all() -> list[str]:
        return [Roles.ADMIN, Roles.ANALYST, Roles.VIEWER]


# User Permissions
class Permissions:
    # User management
    MANAGE_USERS = "manage_users"
    VIEW_USERS = "view_users"
    DELETE_USERS = "delete_users"

    # Datasets
    CREATE_DATASET = "create_dataset"
    READ_DATASET = "read_dataset"
    UPDATE_DATASET = "update_dataset"
    DELETE_DATASET = "delete_dataset"
    VIEW_DATASET_DETAILS = "view_dataset_details"

    # Pipelines
    CREATE_PIPELINE = "create_pipeline"
    READ_PIPELINE = "read_pipeline"
    UPDATE_PIPELINE = "update_pipeline"
    DELETE_PIPELINE = "delete_pipeline"
    EXECUTE_PIPELINE = "execute_pipeline"

    # Analytics
    VIEW_ANALYTICS = "view_analytics"
    CREATE_REPORT = "create_report"
    VIEW_REPORTS = "view_reports"

    # AI Features
    USE_AI_FEATURES = "use_ai_features"
    VIEW_AI_QUERIES = "view_ai_queries"

    # System
    VIEW_AUDIT_LOGS = "view_audit_logs"
    VIEW_MONITORING = "view_monitoring"
    MANAGE_SETTINGS = "manage_settings"


# Role-based permissions mapping
ROLE_PERMISSIONS = {
    Roles.ADMIN: [
        Permissions.MANAGE_USERS,
        Permissions.VIEW_USERS,
        Permissions.DELETE_USERS,
        Permissions.CREATE_DATASET,
        Permissions.READ_DATASET,
        Permissions.UPDATE_DATASET,
        Permissions.DELETE_DATASET,
        Permissions.VIEW_DATASET_DETAILS,
        Permissions.CREATE_PIPELINE,
        Permissions.READ_PIPELINE,
        Permissions.UPDATE_PIPELINE,
        Permissions.DELETE_PIPELINE,
        Permissions.EXECUTE_PIPELINE,
        Permissions.VIEW_ANALYTICS,
        Permissions.CREATE_REPORT,
        Permissions.VIEW_REPORTS,
        Permissions.USE_AI_FEATURES,
        Permissions.VIEW_AI_QUERIES,
        Permissions.VIEW_AUDIT_LOGS,
        Permissions.VIEW_MONITORING,
        Permissions.MANAGE_SETTINGS,
    ],
    Roles.ANALYST: [
        Permissions.READ_DATASET,
        Permissions.UPDATE_DATASET,
        Permissions.VIEW_DATASET_DETAILS,
        Permissions.CREATE_PIPELINE,
        Permissions.READ_PIPELINE,
        Permissions.UPDATE_PIPELINE,
        Permissions.EXECUTE_PIPELINE,
        Permissions.VIEW_ANALYTICS,
        Permissions.CREATE_REPORT,
        Permissions.VIEW_REPORTS,
        Permissions.USE_AI_FEATURES,
        Permissions.VIEW_AI_QUERIES,
    ],
    Roles.VIEWER: [
        Permissions.READ_DATASET,
        Permissions.VIEW_DATASET_DETAILS,
        Permissions.READ_PIPELINE,
        Permissions.VIEW_ANALYTICS,
        Permissions.VIEW_REPORTS,
    ],
}


# Dataset Status
class DatasetStatus:
    UPLOADING = "uploading"
    PROCESSING = "processing"
    READY = "ready"
    ERROR = "error"
    ARCHIVED = "archived"


# Pipeline Status
class PipelineStatus:
    DRAFT = "draft"
    ACTIVE = "active"
    PAUSED = "paused"
    COMPLETED = "completed"
    FAILED = "failed"


# Job Status
class JobStatus:
    PENDING = "pending"
    RUNNING = "running"
    COMPLETED = "completed"
    FAILED = "failed"
    CANCELLED = "cancelled"


# Alert Types
class AlertTypes:
    ANOMALY = "anomaly"
    PIPELINE_FAILURE = "pipeline_failure"
    QUALITY_WARNING = "quality_warning"
    SYSTEM = "system"


# Notification Types
class NotificationTypes:
    PIPELINE_COMPLETED = "pipeline_completed"
    PIPELINE_FAILED = "pipeline_failed"
    ANOMALY_DETECTED = "anomaly_detected"
    QUALITY_ISSUE = "quality_issue"
    SYSTEM_ALERT = "system_alert"


# API Response Constants
class APIMessages:
    SUCCESS = "Success"
    ERROR = "Error"
    VALIDATION_ERROR = "Validation error"
    NOT_FOUND = "Not found"
    UNAUTHORIZED = "Unauthorized"
    FORBIDDEN = "Forbidden"
    CONFLICT = "Conflict"
    INTERNAL_ERROR = "Internal server error"


# Pagination
DEFAULT_PAGE_SIZE = 20
MAX_PAGE_SIZE = 100
MIN_PAGE_SIZE = 1

# Rate limiting
DEFAULT_RATE_LIMIT = 100
DEFAULT_RATE_LIMIT_WINDOW = 60

# File uploads
MAX_UPLOAD_SIZE = 100 * 1024 * 1024  # 100 MB
ALLOWED_UPLOAD_FORMATS = [".csv", ".xlsx", ".json", ".parquet"]

# Cache expiration times (seconds)
CACHE_DEFAULT_TTL = 3600
CACHE_USER_TTL = 1800
CACHE_DATASET_TTL = 7200
