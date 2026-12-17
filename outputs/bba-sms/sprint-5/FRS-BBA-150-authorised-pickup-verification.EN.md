# Functional Requirements Specification — Authorised Pickup Verification

Project: Busy Bees Asia SMS     Module: Attendance App (gate iPad) — Kiosk     Feature: BBA-150 Authorised pickup verification

Document code: FRS-4.4.1.04_Authorised_Pickup_Verification     Sprint: 5     Version: 0.1     Status: DRAFT PENDING CONFIRMATION     Date: 01 Dec 2026

Author: Business Analysis     Reviewer: HaiNguyen     Approver: BBA

## 1. Document control

| Version | Date | Author | Summary of changes | Approved by |
|---|---|---|---|---|
| 0.1 | 26/11/2026 | Business Analysis | Initial draft |  |

Readiness: The document has user stories, functional requirements, business rules, validation rules, data requirements and acceptance criteria.

## 2. Purpose and background

At check-out at the gate, the Attendance App shows the list of people allowed to pick up the child, with their names and photos. The staff member uses the list to choose the person who has come, and to handle cases where that person is not on the list.

The staff member only hands a child to someone on the child's approved pickup list. This applies to every check-out.

## 3. Functional scope

| In scope | Out of scope |
|---|---|
| Show the approved pickup list and let the staff member select the pickup person at check-out. Save the pickup person's name in the record and include it in the check-out notification to parents. | Parents adding or removing pickup people on the Parents App and the Centre's review. The handover photo and other check-out steps. One-time temporary pickup. |

## 4. Actors, roles and access

| Actor | Scope | Permissions / Responsibilities |
|---|---|---|
| Gate staff member | Children of the Centre linked to the gate iPad. | Check and select an approved pickup person. Contact the parent if the person who has come is not on the list. |
| Parent (Guardian) | Their own children. | Add pickup people on the Parents App. Receive the check-out notification with the pickup person's name. |
| Centre Director / School Admin | The Centre they are responsible for. | Approve new pickup people on the SMS. |

## 5. Feature overview and breakdown

| Module | Feature | Description | User Story |
|---|---|---|---|
| Attendance App | Pickup verification | Select the pickup person from the approved list. If the person who has come is not on the list, the parent must add their details and the Centre must approve them before the child is handed over. | BBA-150: US-001 |

## 6. Functional requirements by user story

### 6.1 BBA-150: US-001 - Verify the pickup person at check-out

#### User Story

As a gate staff member, I want to check the person who has come against the approved list, so that I hand the child to the right person.

#### Functional Requirements

| FR ID | Functional requirement |
|---|---|
| FR-001 | When the staff member opens check-out, the system shows the child's approved pickup list. Each person has a photo, full name and relationship to the child. |
| FR-002 | The system only lets the staff member select a pickup person from the child's approved list. |
| FR-003 | The system saves the pickup person's name in the check-out record and includes it in the check-out notification sent to parents. |

#### Functional Flow - Main

1. The staff member opens the child's check-out screen.
2. The system shows the child's approved pickup list (FR-001; BR-002).
3. The staff member compares the person who has come with the photos in the list, then selects the right person (FR-002; BR-001).
4. The staff member completes check-out. The system saves the pickup person's name in the record and sends a notification to the parents (FR-003; BR-004).

#### Functional Flow - Alternative

1. If the person who has come is not on the list, the staff member stops the check-out and the Centre calls the parent. The parent adds the person on the Parents App and the Centre reviews the request. Only once the person is approved and appears in the list can the staff member select them and continue the check-out (BR-003).

#### Functional Flow - Exception

1. If the child has no approved pickup person, the system does not allow check-out to be completed. The Centre contacts the parent, the details are added and reviewed as in the alternative flow (BR-001; BR-003).

#### Business Rules

| BR ID | Rule |
|---|---|
| BR-001 | The staff member only hands the child to someone on the child's approved list. The same rule applies to every pickup. |
| BR-002 | The list only shows pickup people whose status is approved. People pending approval, rejected or removed are not in the list. |
| BR-003 | BBA does not allow exceptional pickups (override). If the person who has come is not on the list, the Centre contacts the parent so the parent can fill in that person's details. That person can only pick up the child after the Centre approves them. |
| BR-004 | The check-out notification to parents shows the pickup person's name. The gate staff member's name does not appear in the notification. |

#### Validation Rules

| VAL ID | Condition | System response |
|---|---|---|
| VAL-001 | The staff member completes check-out without selecting a pickup person. | The system asks the staff member to select a person from the list before saving the check-out. |

#### UI Reference

*Note: The current UX/UI is for reference only and has not been finalised.*

| Screen code / Version | Reference / Link |
|---|---|
| BBA-150: UI-US-001 - Verify the pickup person at check-out | https://bba-attendance-visitor.lovable.app/ |

#### UI Components / Field Specification

| Field / Control | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Pickup list | Selection list | Yes | The child's approved pickup people | FR-001;BR-002 | Shows photo, full name and relationship to the child. |
| Pickup person | Select | Yes | Not selected | FR-002;VAL-001 | Select one person from the approved pickup list. |

#### Data and Audit

| ID | Requirement |
|---|---|
| DATA-001 | The system saves the selected pickup person in the check-out record. |

#### Acceptance Criteria

| AC ID | Given | When | Then | Linked Rule |
|---|---|---|---|---|
| AC-001 | Emma's mother and grandmother are both approved pickup people. | The staff member opens Emma's check-out screen. | The list shows Emma's mother and grandmother, with their photos, full names and relationship to Emma. | FR-001;BR-002 |
| AC-002 | The parent has just added a helper to the pickup list and the Centre has not approved her yet. | The staff member opens Emma's check-out screen. | The helper does not yet appear in the list of people who can be selected. | BR-002 |
| AC-003 | Someone who is not on the list comes to pick up Emma. | The staff member checks Emma out. | The staff member cannot select this person or approve an exceptional pickup. The Centre calls the parent to add the details, then the Centre reviews the pickup person. | FR-002;BR-001;BR-003 |
| AC-004 | Emma's grandmother comes to pick her up. | The staff member selects the grandmother in the list and completes check-out. | The check-out record stores the grandmother's name. Emma's mother receives a notification with the grandmother's name and without the staff member's name. | FR-003;BR-004;DATA-001 |
| AC-005 | The staff member has not selected a pickup person | The staff member completes check-out. | The system asks for a pickup person before saving, so the check-out is not saved yet. | VAL-001 |

## 7. Appendices

### Appendix A. Glossary

| Term | Meaning in this FRS |
|---|---|
| Approved pickup person | A person added by the parent on the Parents App and approved by the Centre Director or School Admin. |
| Override | A way of letting someone who is not on the approved list pick up a child in an exceptional case. BBA does not use it. |
