"""Analytics and AI schemas."""

from datetime import datetime
from typing import Any, Optional

from pydantic import Field

from app.schemas.common import BaseSchema


class AIQueryCreateSchema(BaseSchema):
    """Schema for creating an AI query."""

    query_text: str = Field(min_length=1, max_length=5000)
    dataset_id: Optional[int] = None


class AIQueryResponseSchema(BaseSchema):
    """AI query response schema."""

    id: int
    query_text: str
    response_text: Optional[str] = None
    model: str
    tokens_used: int
    cost_usd: int
    execution_time_ms: Optional[int] = None
    created_at: datetime


class ReportCreateSchema(BaseSchema):
    """Schema for creating a report."""

    name: str = Field(min_length=1, max_length=255)
    description: Optional[str] = None
    dataset_id: Optional[int] = None
    content: dict
    format: str = Field(default="json", pattern="^(json|pdf|html)$")


class ReportUpdateSchema(BaseSchema):
    """Schema for updating a report."""

    name: Optional[str] = Field(None, min_length=1, max_length=255)
    description: Optional[str] = None
    content: Optional[dict] = None
    format: Optional[str] = None


class ReportResponseSchema(BaseSchema):
    """Report response schema."""

    id: int
    name: str
    description: Optional[str] = None
    format: str
    file_path: Optional[str] = None
    created_at: datetime


class ForecastResponseSchema(BaseSchema):
    """Forecast response schema."""

    id: int
    dataset_id: int
    column_name: str
    method: str
    forecast_periods: int
    forecast_data: dict
    model_metrics: Optional[dict] = None
    created_at: datetime


class ForecastCreateSchema(BaseSchema):
    """Schema for creating a forecast."""

    dataset_id: int
    column_name: str
    method: str = Field(default="prophet", pattern="^(arima|prophet|exponential_smoothing)$")
    forecast_periods: int = Field(default=30, ge=1, le=365)


class AnalyticsMetricsSchema(BaseSchema):
    """Analytics metrics schema."""

    total_datasets: int
    total_pipelines: int
    total_jobs_run: int
    total_data_processed_gb: float
    failed_jobs: int
    average_job_duration_seconds: Optional[float] = None
    data_quality_score: float = Field(ge=0, le=100)


class DataQualityReportSchema(BaseSchema):
    """Data quality report schema."""

    dataset_id: int
    total_rows: int
    null_values_count: int
    duplicate_rows: int
    outliers: int
    quality_score: float = Field(ge=0, le=100)
    issues: list[dict]
    timestamp: datetime


class AnomalyDetectionSchema(BaseSchema):
    """Anomaly detection schema."""

    dataset_id: int
    column_name: str
    anomalies_detected: list[dict]
    anomaly_percentage: float
    threshold: float
    method: str  # isolation_forest, zscore, etc
    timestamp: datetime
