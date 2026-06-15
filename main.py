from src.alerts.alert import Alert
from src.storage.priority_alert_queue import PriorityAlertQueue


queue = PriorityAlertQueue()


a1 = Alert(
    "A001",
    "E001",
    "Login Alert",
    "HIGH"
)

a2 = Alert(
    "A002",
    "E002",
    "File Alert",
    "LOW"
)

a3 = Alert(
    "A003",
    "E003",
    "Access Alert",
    "CRITICAL"
)

a4 = Alert(
    "A004",
    "E004",
    "Policy Alert",
    "MEDIUM"
)


queue.add_alert(a1)
queue.add_alert(a2)
queue.add_alert(a3)
queue.add_alert(a4)


print("\nProcessing Order:\n")


while not queue.is_empty():

    alert = queue.get_next_alert()

    print(
        f"{alert.alert_id} "
        f"{alert.severity}"
    )

