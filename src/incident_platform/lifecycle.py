from incident_platform.models import IncidentStatus

TRANSITION_POLICY = {
    IncidentStatus.RECEIVED: {
        IncidentStatus.ANALYSING,
    },
    IncidentStatus.ANALYSING: {
        IncidentStatus.ESCALATED,
        IncidentStatus.VERIFYING,
    },
    IncidentStatus.ESCALATED: {
        IncidentStatus.VERIFYING,
    },
    IncidentStatus.VERIFYING: {
        IncidentStatus.RESOLVED,
    },
    IncidentStatus.RESOLVED: set()

}


class InvalidTransitionError(Exception):
    pass


def can_transition(current_status: IncidentStatus, new_status: IncidentStatus) -> bool:
    return new_status in TRANSITION_POLICY.get(current_status, set())


def transition_incident(incident, new_status: IncidentStatus):
    if not isinstance(new_status, IncidentStatus):
        raise InvalidTransitionError("new_status must be an IncidentStatus")
    if not can_transition(incident.status, new_status):
        raise InvalidTransitionError(
            f"Invalid incident status transition"
            f"{incident.status} -> {new_status}"
        )

    updated_incident = incident.model_copy(
        update={"status": new_status}
    )

    return updated_incident
