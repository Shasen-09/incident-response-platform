from incident_platform.models import incident, Severity
import pytest
from pydantic import ValidationError


def test_incident_creation():
    new_incident = incident(
        incident_id="cd1b3bb2-5bad-40e6-a4b2-6d07dfab654b",
        service="payment service",
        severity="high",
        description="Testing incidnet creation"
    )

    assert new_incident.service == "payment service"
    assert new_incident.severity == "high"


def test_default():
    new_incident = incident(
        incident_id="cd1b3bb2-5bad-40e6-a4b2-6d07dfab654d",
        service="payment service",
    )

    assert new_incident.severity == Severity.LOW
    assert new_incident.description == "No description added"


def test_rejection():
    with pytest.raises(ValidationError):

        incident(
            incident_id="cd1b3bb2-5bad-40e6-a4b2-6d07dfab654b",
            service="payment service",
            severity="banana",
            description="Testing incidnet creation"
        )


def test_empty_service():
    with pytest.raises(ValidationError):
        incident(
            incident_id="cd1b3bb2-5bad-40e6-a4b2-6d07dfab654b",
            service="     payment service    ",
        )
