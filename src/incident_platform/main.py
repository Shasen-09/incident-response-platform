from incident_platform.models import incident
from uuid import uuid4


def main():
    incident_id = uuid4()
    service = input("Enter service name: ").strip()
    severity = input("Enter high/medium/low: ").strip().lower()
    description = input("Enter description: ").strip()

    new_incident = incident(
        incident_id=incident_id,
        service=service,
        severity=severity,
        description=description

    )

    print(new_incident.model_dump_json())


if __name__ == "__main__":
    main()
