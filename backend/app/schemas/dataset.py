"""Dataset and pipeline schemas."""

from datetime import datetime
from typing import Any, Optional

from pydantic import Field

from app.schemas.common import BaseSchema


class DatasetCreateSchema(BaseSchema):
    """Schema for creating a dataset."""

    name: str = Field(min_length=1, max_length=255)
    description: Optional[str] = None
    file_type: Optional[str] = None


class DatasetUpdateSchema(BaseSchema):
    """Schema for updating a dataset."""

    name: Optional[str] = Field(None, min_length=1, max_length=255)
    description: Optional[str] = None


class DatasetResponseSchema(BaseSchema):
    """Dataset response schema."""

    id: int
    name: str
    description: Optional[str] = None
    file_type: Optional[str] = None
    schema: Optional[dict] = None
    row_count: int
    size_bytes: int
    status: str
    version: int
    created_at: datetime
    updated_at: datetime


class DatasetDetailSchema(DatasetResponseSchema):
    """Detailed dataset schema."""

    owner_id: int
    storage_path: Optional[str] = None
    is_deleted: bool


class DatasetVersionSchema(BaseSchema):
    """Dataset version schema."""

    id: int
    version_number: int
    schema_changes: Optional[dict] = None
    row_count: int
    size_bytes: int
    created_at: datetime


class PipelineCreateSchema(BaseSchema):
    """Schema for creating a pipeline."""

    name: str = Field(min_length=1, max_length=255)
    description: Optional[str] = None
    config: dict
    schedule: Optional[str] = None


class PipelineUpdateSchema(BaseSchema):
    """Schema for updating a pipeline."""

    name: Optional[str] = Field(None, min_length=1, max_length=255)
    description: Optional[str] = None
    config: Optional[dict] = None
    schedule: Optional[str] = None
    status: Optional[str] = None


class PipelineResponseSchema(BaseSchema):
    """Pipeline response schema."""

    id: int
    name: str
    description: Optional[str] = None
    config: dict
    status: str
    schedule: Optional[str] = None
    is_active: bool
    created_at: datetime
    updated_at: datetime


class PipelineDetailSchema(PipelineResponseSchema):
    """Detailed pipeline schema."""

    owner_id: int
    last_run: Optional[datetime] = None
    next_run: Optional[datetime] = None


class PipelineJobResponseSchema(BaseSchema):
    """Pipeline job response schema."""

    id: int
    pipeline_id: int
    celery_task_id: Optional[str] = None
    status: str
    rows_processed: int
    rows_failed: int
    started_at: Optional[datetime] = None
    completed_at: Optional[datetime] = None
    error_message: Optional[str] = None
    created_at: datetime


class PipelineExecuteSchema(BaseSchema):
    """Schema for executing a pipeline."""

    params: Optional[dict] = None


class AlertResponseSchema(BaseSchema):
    """Alert response schema."""

    id: int
    alert_type: str
    title: str
    message: str
    severity: str
    is_read: bool
    metadata: Optional[dict] = None
    created_at: datetime


class NotificationResponseSchema(BaseSchema):
    """Notification response schema."""

    id: int
    notification_type: str
    title: str
    content: str
    is_read: bool
    metadata: Optional[dict] = None
    created_at: datetime
