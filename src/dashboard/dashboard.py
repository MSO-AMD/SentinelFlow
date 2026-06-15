class Dashboard:

    def __init__(self):

        self.stats = {
            "events": 0,
            "safe_events": 0,
            "suspicious_events": 0,
            "alerts": 0,
            "incidents": 0
        }

    def record_event(self):
        self.stats["events"] += 1

    def record_safe(self):
        self.stats["safe_events"] += 1

    def record_suspicious(self):
        self.stats["suspicious_events"] += 1

    def record_alert(self):
        self.stats["alerts"] += 1

    def record_incident(self):
        self.stats["incidents"] += 1

    def display(self):

        print("\n========================")
        print("SENTINELFLOW DASHBOARD")
        print("========================")

        print(f"Total Events: {self.stats['events']}")
        print(f"Suspicious Events: {self.stats['suspicious_events']}")
        print(f"Safe Events: {self.stats['safe_events']}")
        print(f"Alerts Generated: {self.stats['alerts']}")
        print(f"Incidents Created: {self.stats['incidents']}")