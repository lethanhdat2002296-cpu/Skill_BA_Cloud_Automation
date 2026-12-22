# Functional Requirements Specification — Handover Photo Capture

Project: Busy Bees Asia SMS     Module: Attendance App (gate iPad) — Kiosk     Feature: BBA-149 Handover photo capture

Document code: FRS-4.4.1.03_Handover_Photo_Capture     Sprint: 5     Version: 0.1     Status: DRAFT PENDING CONFIRMATION     Date: 01 Dec 2026

Author: Business Analysis     Reviewer: HaiNguyen     Approver: BBA

## 1. Document control

| Version | Date | Author | Summary of changes | Approved by |
|---|---|---|---|---|
| 0.1 | 26/11/2026 | Business Analysis | Initial draft |  |
| 0.1.1 | 22/12/2026 | Business Analysis | BR-002, DATA-001, AC-005: store the account name of the logged-in user who performs check-in/check-out instead of the staff member's name | |

Readiness: The document has user stories, functional requirements, business rules, data validation and acceptance criteria.

## 2. Purpose and background

Each time a child is received (check-in) or handed over (check-out) at the gate, the staff member uses the Attendance App to take a photo of the child with the person dropping off or picking up. The system saves the photo with the attendance record so it can be checked later if needed. Parents can see their own child's handover photos on the Parents App.

## 3. Functional scope

| In scope | Out of scope |
|---|---|
| A photo is required at every check-in and check-out. The staff member can switch camera, review the photo and retake it before saving. The system saves the photo with the attendance record and shows the handover photo on the Parents App. | Face recognition is outside Phase 1. Check-in and check-out of children who travel by school bus. |

## 4. Actors, roles and access

| Actor | Scope | Permissions / Responsibilities |
|---|---|---|
| Staff member / Teacher | Children of the Centres the user has access to. | Take a handover photo at check-in and check-out. The name of the staff member or teacher who did it is not shown on the Parents App. |
| Parent (Guardian) | Their own children. | View their child's handover photos on the Parents App. |
| System | The child's attendance records. | Save the photo with the attendance record. |

## 5. Feature overview and breakdown

| Module | Feature | Description | User Story |
|---|---|---|---|
| Kiosk | Handover photo capture | Every check-in and check-out needs one handover photo. The system saves the photo with the matching attendance record. | BBA-149: US-001 |

## 6. Functional requirements by user story

### 6.1 BBA-149: US-001 - Take a handover photo

#### User Story

As a gate staff member, I want to take a photo of the child with the person dropping off or picking up at every check-in and check-out, so that there is a photo to refer back to when needed.

#### Functional Requirements

| FR ID | Functional requirement |
|---|---|
| FR-001 | Every check-in and check-out needs one handover photo. The system only saves the record once there is a photo. |
| FR-002 | The system opens the camera so the staff member can take, retake and save the photo. |
| FR-003 | The system saves the handover photo with the child's matching attendance record. |
| FR-004 | On the Parents App, parents can see their own child's handover photo for check-in and for check-out. |

#### Functional Flow - Main

1. The staff member opens check-in or check-out for the child.
2. The staff member opens the camera and takes a photo of the child with the person dropping off or picking up (FR-001; FR-002).
3. The staff member reviews the photo, then chooses to use it or retake it (FR-002).
4. The staff member saves the check-in or check-out. The system saves the photo with the matching attendance record (FR-003; BR-001).
5. The parent sees the child's handover photo on the Parents App (FR-004; BR-003).

#### Functional Flow - Alternative

1. The staff member can switch between the front and back camera before taking the photo (FR-002).

#### Functional Flow - Exception

1. If there is no photo yet, the system asks for a photo before the check-in or check-out can be saved (FR-001; VAL-001).

#### Business Rules

| BR ID | Rule |
|---|---|
| BR-001 | Each check-in or check-out stores one handover photo and the time it was done. |
| BR-002 | The system stores the account name of the logged-in user who performs the check-in or check-out in the attendance record, not the staff member's name, because the Attendance App may use only one shared account. The Parents App does not show who performed it. |
| BR-003 | Parents can only see the handover photos of their own children. |
| BR-004 | Once saved, the staff member cannot edit or delete the attendance record or its photo. If a record needs to be cancelled, the staff member sends a cancellation request with a reason through the attendance void function. |

#### Validation Rules

| VAL ID | Condition | System response |
|---|---|---|
| VAL-001 | The staff member saves a check-in or check-out without a photo. | The system asks for a photo before saving and keeps the attendance entry unsaved. |

#### UI Reference

*Note: The current UX/UI is for reference only and has not been finalised.*

| Screen code / Version | Reference / Link |
|---|---|
| BBA-149: UI-US-001 - Take a handover photo | https://bba-attendance-visitor.lovable.app/ |

#### UI Components / Field Specification

| Field / Control | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Camera | Camera screen | Yes | Opens full screen | FR-002 | Take a photo, switch camera, retake and save. |
| Handover photo | Photo | Yes | — | FR-001;VAL-001 | Lets the staff member review the photo before saving. |

#### Data and Audit

| ID | Requirement |
|---|---|
| DATA-001 | The system saves the handover photo with the matching attendance record. The record includes the child, date, attendance type (check-in or check-out), time and the account name of the logged-in user who performed the check-in or check-out. How long photos are kept is still to be confirmed under OQ-01. |

#### Acceptance Criteria

| AC ID | Given | When | Then | Linked Rule |
|---|---|---|---|---|
| AC-001 | Emma has no check-in record yet. | The staff member saves the check-in without taking a photo. | The system asks for a photo before saving. | FR-001;VAL-001 |
| AC-002 | The staff member has taken a photo but it is blurred. | The staff member retakes the photo and saves. | The check-in record stores the new photo. | FR-002;BR-001 |
| AC-003 | Emma was checked out at 17:30 with a handover photo. | Emma's mother opens Attendance on the Parents App. | Emma's mother sees Emma's check-out handover photo. Parents can only see photos of their own children. | FR-003;FR-004;BR-003;DATA-001 |
| AC-004 | Emma's check-in record has been saved. | The staff member wants to replace the handover photo. | The saved photo and record cannot be edited or deleted. The staff member sends a cancellation request with a reason. | BR-004 |
| AC-005 | The staff member checks Emma in using the Centre's shared account. | Emma's mother views the check-in on the Parents App. | The Parents App does not show who performed it. The attendance record stores the name of the shared account that was logged in at check-in. | BR-002 |

## 7. Appendices

### Appendix A. Glossary

| Term | Meaning in this FRS |
|---|---|
| Handover photo | A photo of the child with the person dropping off at check-in, or with the person picking up at check-out. |
| Attendance record | The record of one check-in or check-out for a child on a given day. |
