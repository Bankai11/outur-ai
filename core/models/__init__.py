"""
Models package.

Import all ORM models here so Alembic can discover them via ``Base.metadata``
when auto-generating migrations.

Example (add as you create models)::

    from core.models.company import Company        # noqa: F401
    from core.models.lead import Lead              # noqa: F401
    from core.models.campaign import Campaign      # noqa: F401
"""

from core.models.analytics import (
    AnalyticsSnapshot,
    CampaignMetrics,
    EmailEvent,
    EventAudit,
    ProviderEvent,
    RecipientActivity,
)
from core.models.base import AbstractModel
from core.models.campaign import Campaign
from core.models.company import Company
from core.models.contact import Contact
from core.models.decision import CampaignState, DecisionHistory, RecipientLifecycle
from core.models.deliverability import DomainHealth, EmailAccountWarmup
from core.models.execution import CampaignDelivery, CampaignRun, DeliveryAttempt, DeliveryEvent
from core.models.experiment import ABTestExperiment
from core.models.memory import (
    CampaignMemory,
    CompanyMemory,
    ContactMemory,
    ConversationMemory,
    IndustryMemory,
    MarketMemory,
    OrganizationMemory,
)
from core.models.outreach_draft import OutreachDraft
from core.models.sales_intelligence import SalesIntelligenceProfile
from core.models.sequence import OutreachSequence, SequenceStep

__all__ = [
    "AbstractModel",
    "Company",
    "Contact",
    "SalesIntelligenceProfile",
    "Campaign",
    "OutreachDraft",
    "OutreachSequence",
    "SequenceStep",
    "ABTestExperiment",
    "CompanyMemory",
    "ContactMemory",
    "CampaignMemory",
    "OrganizationMemory",
    "ConversationMemory",
    "IndustryMemory",
    "MarketMemory",
    "DomainHealth",
    "EmailAccountWarmup",
    "CampaignRun",
    "CampaignDelivery",
    "DeliveryAttempt",
    "DeliveryEvent",
    "EmailEvent",
    "ProviderEvent",
    "EventAudit",
    "CampaignMetrics",
    "RecipientActivity",
    "AnalyticsSnapshot",
    "CampaignState",
    "RecipientLifecycle",
    "DecisionHistory",
]
