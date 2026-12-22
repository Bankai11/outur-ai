"""Models for discovery providers."""

from __future__ import annotations

from pydantic import BaseModel, Field


class ProviderConfig(BaseModel):
    """Configuration for a discovery provider."""

    retry_limit: int = Field(default=3, description="Maximum number of retries.")
    timeout_ms: int = Field(default=30000, description="Timeout in milliseconds for LLM calls.")
    cache_ttl: int = Field(default=86400, description="Time to live for cache entries in seconds.")
    parallelism: int = Field(
        default=1, description="Maximum concurrent requests allowed for this provider."
    )


class ProviderMetrics(BaseModel):
    """Metrics tracking for a discovery provider."""

    healthy: bool = Field(default=True, description="Whether the provider is currently healthy.")
    last_error: str | None = Field(default=None, description="The last error message encountered.")
    latency_ms: float = Field(default=0.0, description="Moving average latency in milliseconds.")
    success_rate: float = Field(default=0.0, description="Success rate percentage (0-100).")
    requests: int = Field(default=0, description="Total number of requests made.")
    failures: int = Field(default=0, description="Total number of failed requests.")
    retries: int = Field(default=0, description="Total number of retries performed.")
    average_confidence: float = Field(
        default=0.0, description="Average confidence score of discovered records."
    )


class EvidenceModel(BaseModel):
    """Strict model for validating evidence of a discovered entity."""

    source_url: str
    source_title: str | None = None
    source_type: str
    retrieved_at: str | None = None


class CompanyOutputModel(BaseModel):
    """Strict model for validating LLM output for a discovered company."""

    name: str
    website: str | None = None
    linkedin_url: str | None = None
    industry: str | None = None
    location: str | None = None
    careers_page: str | None = None
    evidence: list[EvidenceModel] = Field(default_factory=list)


class ContactOutputModel(BaseModel):
    """Strict model for validating LLM output for a discovered contact."""

    full_name: str
    job_title: str | None = None
    email: str | None = None
    linkedin_url: str | None = None
    location: str | None = None
    evidence: list[EvidenceModel] = Field(default_factory=list)
