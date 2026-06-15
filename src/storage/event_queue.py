from collections import deque


class EventQueue:

    def __init__(self):

        self.queue = deque()

    def enqueue(self, event):

        self.queue.append(event)

        print(f"Event Added: {event.event_id}")

    def dequeue(self):

        if self.is_empty():

            return None

        return self.queue.popleft()

    def is_empty(self):

        return len(self.queue) == 0

    def size(self):

        return len(self.queue)

    def display(self):

        print("\nCurrent Queue:")

        for event in self.queue:

            print(
                f"{event.event_id} - {event.event_type}"
            )