from enum import Enum
from pydantic import BaseModel, field_validator, Field, ConfigDict
from uuid import UUID, uuid4


class Severity(str, Enum):
    LOW = "low"
    MEDIUM = "medium"
    HIGH = "high"
    CRITICAL = "critical"


class IncidentStatus(str, Enum):
    RECEIVED = "received"
    ANALYSING = "analysing"
    ACTION_REQUIRED = "action_required"
    AWAITING_APPROVAL = "awaiting_approval"
    REMEDIATING = "remediating"
    VERIFYING = "verifying"
    RESOLVED = "resolved"
    ESCALATED = "escalated"


class Incident(BaseModel):
    model_config = ConfigDict(frozen=True)

    incident_id: UUID = Field(default_factory=uuid4)

    service: str = Field(min_length=1, max_length=100)

    severity: Severity = Field(default=Severity.LOW)

    description: str = Field(default="No description added", min_length=1)

    status: IncidentStatus = Field(default=IncidentStatus.RECEIVED)

    @field_validator("service", "description")
    @classmethod
    def validate_text(cls, value):
        if not value.strip():
            raise ValueError("Placeholder cannot be empty")
        return value.strip()
