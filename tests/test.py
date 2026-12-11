from incident_platform.models import Incident, IncidentStatus, Severity
from uuid import uuid4


def test_incident():
    new_incident = Incident(
        incident_id=uuid4(),
        service="payment",
        severity="low",
        status="verifying",
        description=" "
    )

    assert new_incident.severity == Severity.LOW
    assert new_incident.status == IncidentStatus.VERIFYING
