from pydantic import BaseModel, Field, field_validator
from uuid import UUID
from enum import Enum


class Severity(str, Enum):
    HIGH = "high"
    LOW = "low"
    MEDIUM = "medium"


class incident(BaseModel):
    incident_id: UUID
    service: str = Field(min_length=1)
    severity: Severity = Severity.LOW
    description: str = Field(default="No description added")

    @field_validator("service")
    @classmethod
    def validate_service(cls, value):
        if not value.strip():
            raise ValueError("Service cannot be empty")

        return value
