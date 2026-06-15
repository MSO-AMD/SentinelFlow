# SentinelFlow Viva Notes

## What is SentinelFlow?


SentinelFlow is a cybersecurity event processing and incident simulation system developed for educational purposes. It simulates how security monitoring systems process events, detect suspicious activity, generate alerts, create incidents, and present statistics through a dashboard.

---

## Why was SentinelFlow developed?

The project was developed to demonstrate the practical application of Object-Oriented Programming (OOP), Data Structures and Algorithms (DSA), and cybersecurity monitoring concepts within a single integrated system.

---

## What problem does SentinelFlow solve?

Security monitoring systems receive large numbers of events. SentinelFlow demonstrates how these events can be validated, processed, analyzed, prioritized, and transformed into actionable incidents.

---

## What DSA concepts are used?

Queue:
Used for FIFO event processing.

Priority Queue:
Used for alert prioritization based on severity.

Set:
Used for duplicate event detection.

Dictionary:
Used for dashboard statistics storage.

---

## Why use a Queue?

Events should be processed in the order they arrive. Queue provides FIFO processing which accurately represents event handling in monitoring systems.

---

## Why use a Priority Queue?

Critical alerts should be handled before lower-priority alerts. The Priority Queue ensures alerts are processed according to severity.

---

## Why use a Set?

Sets provide efficient duplicate detection and prevent redundant event processing.

---

## Why use a Dictionary?

Dictionaries store dashboard statistics using key-value pairs and allow efficient retrieval of system metrics.

---

## How does the Detection Engine work?

The Detection Engine uses rule-based classification. Events such as FAILED_LOGIN, UNAUTHORIZED_ACCESS, and POLICY_VIOLATION are classified as suspicious, while other events are treated as safe.

---

## Explain the workflow.

Event
→ Event Tracker
→ Event Queue
→ Detection Engine
→ Alert Generation
→ Incident Creation
→ Dashboard
