from datetime import datetime

class Incident:

    def __init__(self, incident_id, alert_id, title, priority):

        self.incident_id = incident_id
        self.alert_id = alert_id
        self.title = title
        self.priority = priority

        self.created_at = datetime.now()

        self.status = "OPEN"

    def display(self):

        print("\n----- INCIDENT -----")
        print(f"Incident ID: {self.incident_id}")
        print(f"Alert ID: {self.alert_id}")
        print(f"Title: {self.title}")
        print(f"Priority: {self.priority}")
        print(f"Created: {self.created_at}")
        print(f"Status: {self.status}")