from pydantic import BaseModel, Field


class CampaignRequirements(BaseModel):
    industry: str | None = None
    employee_range: str | None = None
    country: str | None = None
    region: str | None = None
    growth_stage: str | None = None
    funding_stage: str | None = None
    technologies_used: list[str] = Field(default_factory=list)
    hiring_activity: str | None = None
    keywords: list[str] = Field(default_factory=list)
    exclude_industries: list[str] = Field(default_factory=list)
    exclude_company_sizes: list[str] = Field(default_factory=list)
    exclude_existing_customers: bool = False

    # Discovery configuration
    min_confidence: float = 0.5
    min_icp_score: int = 50


class RankedCompany(BaseModel):
    company_name: str
    website: str | None = None
    industry: str | None = None
    employee_count: str | None = None
    country: str | None = None
    lead_score: int = Field(ge=0, le=100)
    icp_match_score: int = Field(ge=0, le=100)
    buying_signals: list[str] = Field(default_factory=list)
    growth_signals: list[str] = Field(default_factory=list)
    confidence: float = Field(ge=0.0, le=1.0)
    reason_for_selection: str


class RankedProspectList(BaseModel):
    companies: list[RankedCompany]
