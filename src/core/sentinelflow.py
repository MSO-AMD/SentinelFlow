from src.storage.event_tracker import EventTracker
from src.storage.event_queue import EventQueue
from src.dashboard.dashboard import Dashboard
from src.utils.workflow import Workflow


class SentinelFlow:

    def __init__(self):

        self.tracker = EventTracker()

        self.event_queue = EventQueue()

        self.dashboard = Dashboard()

        self.workflow = Workflow()


    def add_event(self, event):

        print(f"\nReceiving Event: {event.event_id}")

        if self.tracker.is_duplicate(event):

            print("Duplicate Event Detected")

            return

        print("Unique Event")

        self.event_queue.enqueue(event)

        self.dashboard.record_event()


    def process_events(self):

        while not self.event_queue.is_empty():

            event = self.event_queue.dequeue()

            print(
                f"\nProcessing Event: "
                f"{event.event_id}"
                 )

            alert, incident = self.workflow.process_event(event)

            if alert is None:

                self.dashboard.record_safe()

            else:

                self.dashboard.record_suspicious()

                self.dashboard.record_alert()

                self.dashboard.record_incident()