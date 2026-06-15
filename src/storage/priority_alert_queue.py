import heapq

class PriorityAlertQueue:

    def __init__(self):

        self.heap = []

    def add_alert(self, alert):

        heapq.heappush(
            self.heap,
            (-alert.priority, alert.alert_id, alert)
        )

        print(
            f"Alert Added -> "
            f"{alert.alert_id} "
            f"({alert.severity})"
        )

    def get_next_alert(self):

        if not self.heap:

            return None

        return heapq.heappop(self.heap)[2]

    def is_empty(self):

        return len(self.heap) == 0

    def display(self):

        print("\nPriority Queue:")

        for item in self.heap:

            alert = item[2]

            print(
                f"{alert.alert_id} "
                f"- {alert.severity}"
            )