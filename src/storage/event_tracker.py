class EventTracker:

    def __init__(self):

        self.event_ids = set()

    def is_duplicate(self, event):

        if event.event_id in self.event_ids:

            return True

        self.event_ids.add(event.event_id)

        return False