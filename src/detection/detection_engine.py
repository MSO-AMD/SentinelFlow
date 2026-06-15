class DetectionEngine:

    def analyze(self, event):

        suspicious_events = [
            "FAILED_LOGIN",
            "UNAUTHORIZED_ACCESS",
            "POLICY_VIOLATION"
        ]

        if event.event_type in suspicious_events:

            return True

        return False