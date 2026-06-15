from datetime import datetime


class Event:

    def __init__(self, event_id, event_type, source, description):

        self.event_id = event_id
        self.event_type = event_type
        self.source = source
        self.description = description

        self.timestamp = datetime.now()

        self.status = "NEW"

    def display(self):

        print("\n----- EVENT -----")
        print(f"ID: {self.event_id}")
        print(f"Type: {self.event_type}")
        print(f"Source: {self.source}")
        print(f"Description: {self.description}")
        print(f"Time: {self.timestamp}")
        print(f"Status: {self.status}")