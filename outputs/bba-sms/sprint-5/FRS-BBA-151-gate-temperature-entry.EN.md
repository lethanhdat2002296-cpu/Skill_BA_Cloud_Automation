# Functional Requirements Specification — Gate Temperature Entry

Project: Busy Bees Asia SMS     Module: Attendance App (gate iPad) — Kiosk     Feature: BBA-151 Gate temperature entry

Document code: FRS-4.4.1.05_Gate_Temperature_Entry     Sprint: 5     Version: 0.2     Status: DRAFT PENDING CONFIRMATION     Date: 01 Dec 2026

Author: Business Analysis     Reviewer: HaiNguyen     Approver: BBA

## 1. Document control

| Version | Date | Author | Summary of changes | Approved by |
|---|---|---|---|---|
| 0.1 | 26/11/2026 | Business Analysis | Initial draft |  |

Readiness: The document has user stories, functional requirements, business rules, data validation, data storage requirements and acceptance criteria.

## 2. Purpose and background

Gate staff use the Attendance App to record a child's temperature on arrival (check-in) and on going home (check-out). The system flags the reading and sends a notification if it is above the configured fever threshold.

## 3. Functional scope

| In scope | Out of scope |
|---|---|
| Recording the temperature is required at both check-in and check-out at the gate. The staff member picks a value on the picker (default 36.5°C), types it in, or takes the reading from a Bluetooth thermometer. The system flags readings above the threshold and sends a notification. | Setting the fever threshold on SMS Web, done by HQ Admin. Showing temperatures to parents. Recording other temperature readings during the day (before nap, before pickup), which belong to Temperature entry on the Teacher App and Temperature readings on SMS Web. |

## 4. Actors, roles and access

| Actor | Scope | Permissions / Responsibilities |
|---|---|---|
| Gate staff member | Children of the Centre linked to the gate iPad. | Record the child's temperature at check-in and check-out. |
| Class teacher, Centre Director | The Centre they are responsible for. | Receive a notification when a child's reading is above the fever threshold. |
| HQ Admin | By country. | Set the fever threshold for each country. |

## 5. Feature overview and breakdown

| Module | Feature | Description | User Story |
|---|---|---|---|
| Attendance App | Gate temperature entry | Recording the temperature is required at check-in and check-out. The system warns when a reading is above the threshold. | BBA-151: US-001 |

## 6. Functional requirements by user story

### 6.1 BBA-151: US-001 - Enter temperature at the gate

#### User Story

As a gate staff member, I want to quickly record a child's temperature on arrival and on going home, so that teachers and the Centre Director are told when a reading is above the threshold.

#### Functional Requirements

| FR ID | Functional requirement |
|---|---|
| FR-001 | The system requires the child's temperature to complete check-in. |
| FR-002 | The system requires the child's temperature to complete check-out at the gate. |
| FR-003 | When a reading is above the fever threshold, the system shows it in red and sends a notification to the teacher and the Centre Director. |

#### Functional Flow - Main

1. The staff member opens check-in or check-out for the child. The system asks for the temperature (FR-001; FR-002).
2. The staff member picks a value on the picker, types it in, or uses the reading from the Bluetooth thermometer (BR-002; BR-003; VAL-002).
3. The staff member saves. If the reading is above the fever threshold, the system shows it in red and sends a notification (FR-003; BR-004).

#### Functional Flow - Exception

1. If there is no reading yet, the system asks for the temperature before saving check-in or check-out (FR-001; FR-002; VAL-001).
2. The system only saves when the reading is between 36.0 and 40.0°C, in steps of 0.1°C (VAL-002).

#### Business Rules

| BR ID | Rule |
|---|---|
| BR-001 | The Attendance App records the child's temperature at both gate visits. Each reading stores the time, the value and the visit it belongs to (check-in or check-out). |
| BR-002 | The picker defaults to 36.5°C. The staff member picks another value between 36.0 and 40.0°C or types a value in directly. The picker does not show a list of quick-pick values. |
| BR-003 | If a Bluetooth thermometer is paired, the system fills in the reading. The staff member can change it before saving. |
| BR-004 | The fever threshold is set for each country, with a default of 37.5°C. If a reading is above the threshold, the system shows it in red and sends a notification to the teacher and the Centre Director through the Teacher App and the Centre Director App, and shows a notification on the SMS. The notification reads “{{Child Name}} – {{Class Name}} has a temperature above the fever threshold of {{X}}°C. Current temperature: {{Y}}°C.” |
| BR-005 | Red is used for cases that need someone to act, such as a temperature above the threshold. |
| BR-006 | Valid values are between 36.0 and 40.0°C, in steps of 0.1°C. |

#### Validation Rules

| VAL ID | Condition | System response |
|---|---|---|
| VAL-001 | The staff member saves check-in or check-out without a reading. | The system asks for the temperature before saving. |
| VAL-002 | The typed value is outside 36.0–40.0°C or not in steps of 0.1°C. | The system does not save the attendance entry and shows “Check the temperature: it must be between 36.0 and 40.0 °C, in steps of 0.1.” |

#### UI Reference

*Note: The current UX/UI is for reference only and has not been finalised.*

| Screen code / Version | Reference / Link |
|---|---|
| BBA-151: UI-US-001 - Enter temperature at the gate | https://bba-attendance-visitor.lovable.app/ |

#### UI Components / Field Specification

| Field / Control | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Temperature | Number picker | Yes, at check-in and check-out | Default 36.5°C. | BR-002;BR-006;VAL-001;VAL-002 | Pick a value between 36.0 and 40.0°C, or choose Enter manually to type it in. Valid range 36.0–40.0°C, in steps of 0.1°C. |
| Enter manually | Action | — | — | BR-002 | Lets the staff member type the reading in. |
| Visit | Display | — | From the action | BR-001 | The system records the visit from the action in progress: check-in or check-out. |
| Fever warning label | Label | — | Hidden | BR-004;BR-005 | Shown in red when the reading is above the threshold. |

#### Data and Audit

| ID | Requirement |
|---|---|
| DATA-001 | Each reading stores the child, date, time, value and the visit it belongs to (check-in or check-out). |

#### Acceptance Criteria

| AC ID | Given | When | Then | Linked Rule |
|---|---|---|---|---|
| AC-001 | The staff member is checking Emma in. | The staff member saves without entering a temperature. | The system asks for the temperature before saving. | FR-001;VAL-001 |
| AC-002 | The staff member opens temperature entry. | The staff member looks at the options on the picker. | The picker defaults to 36.5°C, any value from 36.0 to 40.0°C can be picked in steps of 0.1°C, and there is an Enter manually button; there is no list of quick-pick values. | BR-002 |
| AC-003 | The Bluetooth thermometer fills in 36.9°C. | The staff member changes the reading to 37.0°C and saves. | The system saves 37.0°C. | BR-003 |
| AC-004 | Singapore's fever threshold is 37.5°C. | The staff member enters 37.8°C for Emma, class Nursery 2. | The system shows the reading in red. The teacher and the Centre Director receive the notification “Emma – Nursery 2 has a temperature above the fever threshold of 37.5°C. Current temperature: 37.8°C.” | FR-003;BR-004;BR-005 |
| AC-005 | Emma was checked in at 08:10 with a reading of 36.6°C. | At 17:30, the staff member checks Emma out and enters 36.8°C. | The system saves two separate readings. Check-in at 08:10 records 36.6°C. Check-out at 17:30 records 36.8°C. | FR-002;BR-001;DATA-001 |
| AC-006 | The staff member is checking Emma out. | The staff member saves without entering a temperature. | The system asks for the temperature before saving. | FR-002;VAL-001 |
| AC-007 | The configured fever threshold is 37.5°C. | The staff member enters 37.5°C for Emma. | The reading keeps its normal colour and no notification is sent. | BR-004 |
| AC-008 | The staff member chooses to type the temperature in. | The staff member enters 41.0°C and saves. | The system does not save the attendance entry and shows “Check the temperature: it must be between 36.0 and 40.0 °C, in steps of 0.1.” | BR-006;VAL-002 |

## 7. Appendices

### Appendix A. Glossary

| Term | Meaning in this FRS |
|---|---|
| Fever threshold | The temperature used to decide when the system warns of a fever. Only readings above this value trigger a warning. It is set for each country, with a default of 37.5°C. |
| Visit | The attendance visit linked to a gate reading: check-in on arrival and check-out on going home. |
