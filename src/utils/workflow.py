from src.alerts.alert import Alert
from src.incidents.incident import Incident
from src.detection.detection_engine import DetectionEngine


class Workflow:

    def __init__(self):

        self.detector = DetectionEngine()
        self.alert_counter = 1
        self.incident_counter = 1

    def process_event(self, event):

        print("\n==============================")
        print("SENTINELFLOW WORKFLOW")
        print("==============================")

        print(f"\nEvent Received: {event.event_type}")

        is_suspicious = self.detector.analyze(event)

        if not is_suspicious:

            print("Result: SAFE EVENT")

            return None, None

        print("Result: SUSPICIOUS EVENT")
        severity_map = {

            "FAILED_LOGIN": "MEDIUM",

            "UNAUTHORIZED_ACCESS": "HIGH",

            "POLICY_VIOLATION": "CRITICAL"
        }

        severity = severity_map.get(
            event.event_type,
            "LOW"
        )

        alert_id = f"A{self.alert_counter:03d}"

        self.alert_counter += 1

        alert = Alert(
            alert_id,
            event.event_id,
            "Security Alert",
            severity
        )

        print(
            f"Alert Generated: "
            f"{alert.alert_id} | "
            f"{alert.alert_type} | "
            f"{alert.severity}"
        )

        incident_id = f"I{self.incident_counter:03d}"

        self.incident_counter += 1

        incident = Incident(
            incident_id,
            alert.alert_id,
            "Security Investigation",
            severity
        )

        print(
        f"Incident Created: "
        f"{incident.incident_id} | "
        f"{incident.title} | "
        f"{incident.priority}"
        )

        return alert, incident