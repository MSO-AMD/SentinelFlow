# SentinelFlow

## Overview

SentinelFlow is a cybersecurity event processing and incident simulation system developed using Python, Object-Oriented Programming (OOP), and Data Structures & Algorithms (DSA).

The project demonstrates how security events can be received, validated, processed, analyzed, transformed into alerts and incidents, and summarized through a dashboard.

---

## Objectives

* Simulate a cybersecurity monitoring workflow.
* Demonstrate practical use of OOP concepts.
* Implement multiple DSA concepts in a realistic scenario.
* Model the flow from event generation to incident creation.

---

## System Workflow

Event
→ Event Tracker
→ Event Queue
→ Detection Engine
→ Alert Generation
→ Incident Creation
→ Dashboard

---

## Data Structures Used

### Queue

Used for First-In-First-Out (FIFO) event processing.

### Priority Queue

Used for severity-based alert prioritization.

### Set

Used to detect and prevent duplicate events.

### Dictionary

Used to store dashboard statistics.

---

## Core Components

1. Event Module
2. Event Tracker
3. Event Queue
4. Detection Engine
5. Alert Module
6. Priority Alert Queue
7. Incident Module
8. Dashboard Module
9. Workflow Engine
10. SentinelFlow Controller

---

## Technologies

* Python
* Object-Oriented Programming (OOP)
* Data Structures & Algorithms (DSA)

---

## Example Event Types

* FAILED_LOGIN
* UNAUTHORIZED_ACCESS
* POLICY_VIOLATION
* FILE_CHANGE

---

## Project Structure

SentinelFlow/

├── docs/

├── src/

│ ├── alerts/

│ ├── core/

│ ├── dashboard/

│ ├── detection/

│ ├── events/

│ ├── incidents/

│ ├── storage/

│ └── utils/

├── tests/

├── integration_test.py

├── main.py

└── README.md

---

## Author

Developed as an academic cybersecurity and DSA integration project.
