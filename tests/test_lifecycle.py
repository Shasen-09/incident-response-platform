from incident_platform.models import Incident, IncidentStatus, Severity
from incident_platform.lifecycle import transition_incident, InvalidTransitionError
from uuid import uuid4
import pytest
from pydantic import ValidationError


def test_transition():
    incident = Incident(
        incident_id=uuid4(),
        service="payment",
        severity="low",
        status="received",
        description="dsd"
    )
    result = transition_incident(incident, IncidentStatus.ANALYSING)
    assert result.status == IncidentStatus.ANALYSING


def test_transition2():
    incident = Incident(
        incident_id=uuid4(),
        service="payment",
        severity="low",
        status="received",
        description="dsd"
    )
    with pytest.raises(InvalidTransitionError):
        transition_incident(incident, IncidentStatus.RESOLVED)


def test_transition0():
    with pytest.raises(ValidationError):
        Incident(
            incident_id=uuid4(),
            service="payment",
            severity="low",
            status="banana",
            description="dsd"
        )


def test_transition3():
    incident = Incident(
        incident_id=uuid4(),
        service="payment",
        severity="low",
        status="resolved",
        description="dsd"
    )
    with pytest.raises(InvalidTransitionError):
        transition_incident(incident, IncidentStatus.ANALYSING)


def test_original_transition():
    incident = Incident(
        incident_id=uuid4(),
        service="payment",
        severity="low",
        status="received",
        description="dsd"
    )
    result = transition_incident(incident, IncidentStatus.ANALYSING)

    assert result.status == IncidentStatus.ANALYSING
    assert incident.status == IncidentStatus.RECEIVED
    assert result is not incident


def test_runtime_transition():
    incident = Incident(
        incident_id=uuid4(),
        service="payment",
        severity="low",
        status="received",
        description="dsd"
    )
    with pytest.raises(InvalidTransitionError):
        transition_incident(incident, "analysing")


def test_uuid():
    first = Incident(
        incident_id=uuid4(),
        service="payment",
        severity="low",
        status="received",
        description="dsd"
    )
    second = Incident(
        incident_id=uuid4(),
        service="payment",
        severity="low",
        status="received",
        description="dsd"
    )

    assert first.incident_id != second.incident_id
