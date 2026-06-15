from datetime import datetime

class Alert:

    def __init__(self, alert_id, event_id, alert_type, severity):

        self.alert_id = alert_id
        self.event_id = event_id
        self.alert_type = alert_type
        self.severity = severity
        priority_map = {
            "LOW": 1,
            "MEDIUM": 2,
            "HIGH": 3,
            "CRITICAL": 4
        }

        self.priority = priority_map.get(severity, 1)

        self.timestamp = datetime.now()

        self.status = "OPEN"

    def display(self):

        print("\n----- ALERT -----")
        print(f"Alert ID: {self.alert_id}")
        print(f"Event ID: {self.event_id}")
        print(f"Type: {self.alert_type}")
        print(f"Severity: {self.severity}")
        print(f"Time: {self.timestamp}")
        print(f"Status: {self.status}")