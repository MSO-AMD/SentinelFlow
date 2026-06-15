from src.core.sentinelflow import SentinelFlow
from src.events.event import Event


system = SentinelFlow()


event1 = Event(
    "E001",
    "FAILED_LOGIN",
    "Server-01",
    "Multiple failed logins"
)

event2 = Event(
    "E002",
    "FILE_CHANGE",
    "Server-02",
    "Configuration updated"
)

event3 = Event(
    "E003",
    "UNAUTHORIZED_ACCESS",
    "Server-03",
    "Unauthorized access detected"
)


system.add_event(event1)
system.add_event(event2)
system.add_event(event3)

system.process_events()

system.dashboard.display()