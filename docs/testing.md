# SentinelFlow Testing & Validation

## Test Case T1 – Suspicious Event Detection

Input:
FAILED_LOGIN

Expected Result:
Event classified as suspicious.
Alert generated.
Incident created.

Actual Result:
Event classified as suspicious.
Alert generated.
Incident created.

Status:
PASS

---

## Test Case T2 – Safe Event Detection

Input:
FILE_CHANGE

Expected Result:
Event classified as safe.
No alert generated.
No incident created.

Actual Result:
Event classified as safe.
No alert generated.
No incident created.

Status:
PASS

---

## Test Case T3 – Unauthorized Access Detection

Input:
UNAUTHORIZED_ACCESS

Expected Result:
Event classified as suspicious.
Alert generated.
Incident created.

Actual Result:
Event classified as suspicious.
Alert generated.
Incident created.

Status:
PASS

---

## Test Case T4 – Duplicate Event Prevention

Input:
Two events with the same Event ID.

Expected Result:
Second event rejected by EventTracker.

Actual Result:
Duplicate event detected and rejected.

Status:
PASS

---

## Test Case T5 – Priority Queue Processing

Input:
LOW, MEDIUM, HIGH and CRITICAL alerts.

Expected Result:
Alerts processed according to severity priority.

Actual Result:
Critical alerts processed before lower severity alerts.

Status:
PASS


# Edge Case Testing

## EC1 – Empty Event Queue

Expected Result:
System should not crash.

Actual Result:
Queue processed successfully with no errors.

Status:
PASS

---

## EC2 – Only Safe Events

Expected Result:
No alerts or incidents generated.

Actual Result:
Dashboard recorded safe events only.

Status:
PASS

---

## EC3 – Only Suspicious Events

Expected Result:
Every event generates an alert and incident.

Actual Result:
Alerts and incidents created for all suspicious events.

Status:
PASS

---

## EC4 – Duplicate Event IDs

Expected Result:
Duplicate events rejected.

Actual Result:
Duplicate events prevented from entering the processing pipeline.

Status:
PASS
