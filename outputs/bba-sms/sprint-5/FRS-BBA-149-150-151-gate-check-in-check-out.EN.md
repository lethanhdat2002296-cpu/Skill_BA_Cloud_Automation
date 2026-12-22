Gate Check-in and Check-out

Project: Busy Bees Asia SMS     Module: Attendance App (Kiosk)
Feature: BBA-149 · 4.4.1.03 Handover photo capture; BBA-150 · 4.4.1.04 Authorised pickup verification; BBA-151 · 4.4.1.05 Gate temperature entry

Document ID: BBA-149_BBA-150_BBA-151_Gate_Check_In_Check_Out
Version: 0.1     Status: Pending confirmation     Date: 14/12/2026

Prepared by: Business Analysis     Approved by: Hai Nguyen     Sign-off: BBA

# Functional Requirements Specification — 1. Document Control

| Version | Date | Author | Change Summary | Approval |
|---|---|---|---|---|
| 0.1 | 14/12/2026 | Business Analysis | Combined BBA-149, BBA-150 and BBA-151 into one document | Pending confirmation |
| 0.1.1 | 22/12/2026 | Business Analysis | BR-002, DATA-001, AC-005: store the account name of the logged-in user who performs check-in/check-out instead of the staff member's name | Pending confirmation |

# Functional Requirements Specification — 2. Purpose and Background

At the gate, staff use the Attendance App on an iPad to receive children (check-in) and hand them over (check-out). Every attendance visit needs a handover photo (BBA-149) and the child's temperature (BBA-151). At check-out, the staff member only hands the child to someone on the approved pickup list (BBA-150).

The system saves the photo, pickup person and reading in the attendance record, sends parents a check-out notification with the pickup person's name, and sends a warning when a reading is above the fever threshold. Parents see their child's handover photos on the Parents App.

# Functional Requirements Specification — 3. Scope

| In Scope | Out of Scope |
|---|---|
| A handover photo is required at check-in and check-out; switch camera, review and retake before saving; show the handover photo on the Parents App (BBA-149). Show the approved pickup list, select the pickup person at check-out, save the pickup person's name and include it in the check-out notification (BBA-150). Recording the temperature is required at both check-in and check-out using the picker, typing it in or a Bluetooth thermometer; flag and notify readings above the fever threshold (BBA-151). | Face recognition (outside Phase 1). Check-in and check-out of children who travel by school bus. Parents adding or removing pickup people on the Parents App and the Centre's review. One-time temporary pickup. Setting the fever threshold on SMS Web. Showing temperatures to parents. Other temperature readings during the day (Temperature entry on the Teacher App). |

## Related Items

| Item ID / Feature | Requirement Name | Relevance to BBA-149 / BBA-150 / BBA-151 |
|---|---|---|
| BBA-74 | Temperature readings | Defines the fever threshold by country (default 37.5°C), the valid range and the fever notification content that BBA-151 uses when saving a gate reading. |
| Authorised pickup | Add and approve pickup people | Parents add pickup people on the Parents App, and the Centre Director or School Admin approves them on the SMS. BBA-150 only reads the approved pickup list. |
| Parents App · Attendance | The child's attendance on the Parents App | Shows the handover photo for check-in and check-out (BBA-149) and the pickup person's name in the check-out notification (BBA-150). |
| Attendance void | Cancel an attendance result | The staff member sends a request with a reason to cancel an attendance record when a photo needs replacing or a saved record needs correcting (BBA-149). |
| Teacher App, Centre Director App, SMS | Notifications | Receive a warning when a temperature reading is above the fever threshold (BBA-151). |

# Functional Requirements Specification — 4. Actors, Roles and Access

| Actor | Scope | Permissions / Responsibilities |
|---|---|---|
| Gate staff member | Children of the Centre linked to the gate iPad. | Take the handover photo, select an approved pickup person and record the temperature at check-in and check-out. Contact the parent when the person who has come is not on the list. |
| Parent (Guardian) | Their own children. | View the child's handover photos on the Parents App. Add pickup people on the Parents App. Receive the check-out notification with the pickup person's name. |
| Class teacher, Centre Director | The Centre they are responsible for. | Receive a notification when a child's reading is above the fever threshold. The Centre Director or School Admin approves new pickup people on the SMS. |
| HQ Admin | By country. | Set the fever threshold for each country. |
| System | The child's attendance records. | Check the photo, pickup person and reading before saving; save the record; send the check-out notification and the fever warning. |

# Functional Requirements Specification — 5. Feature Overview and Breakdown

| Module | Feature | Description | User Story |
|---|---|---|---|
| Attendance App | Handover photo capture | Every check-in or check-out needs one handover photo; the photo is saved with the attendance record. | US-001 · BBA-149 |
| Attendance App | Pickup verification | Select the pickup person from the approved list at check-out. | US-002 · BBA-150 |
| Attendance App | Gate temperature entry | Recording the temperature is required at check-in and check-out; warn when a reading is above the threshold. | US-003 · BBA-151 |

# Functional Requirements Specification — 6. Functional Requirements by User Story

## 6.1 BBA-149: US-001 - Take a handover photo

### User Story

As a gate staff member, I want to take a photo of the child with the person dropping off or picking up at every check-in and check-out, so that there is a photo to refer back to when needed.

### Functional Requirements

| FR ID | Functional Requirements |
|---|---|
| FR-001 | Every check-in and check-out needs one handover photo. The system only saves the record once there is a photo. |
| FR-002 | The system opens the camera so the staff member can take, retake and save the photo. |
| FR-003 | The system saves the handover photo with the child's matching attendance record. |
| FR-004 | On the Parents App, parents can see their own child's handover photo for check-in and for check-out. |

### Functional Flow - Main

Take a photo at check-in or check-out

1. The staff member opens check-in or check-out for the child.

2. The staff member opens the camera and takes a photo of the child with the person dropping off or picking up (FR-001, FR-002).

3. The staff member reviews the photo, then chooses to use it or retake it (FR-002).

4. The staff member saves the check-in or check-out. The system saves the photo with the matching attendance record (FR-003, BR-001).

5. The parent sees the child's handover photo on the Parents App (FR-004, BR-003).

### Functional Flow - Alternative

1. The staff member switches between the front and back camera before taking the photo (FR-002).

### Functional Flow - Exceptions

1. No photo yet: the system asks for a photo before the check-in or check-out can be saved (FR-001, VAL-001).

### Business Rules

| BR ID | Rule |
|---|---|
| BR-001 | Each check-in or check-out stores one handover photo and the time it was done. |
| BR-002 | The system stores the account name of the logged-in user who performs the check-in or check-out in the attendance record, not the staff member's name, because the Attendance App may use only one shared account. The Parents App does not show who performed it. |
| BR-003 | Parents can only see the handover photos of their own children. |
| BR-004 | Once saved, the staff member cannot edit or delete the attendance record or its photo. If a record needs to be cancelled, the staff member sends a cancellation request with a reason through the attendance void function. |

### Validation Rules

| VAL ID | Condition | System Response |
|---|---|---|
| VAL-001 | The staff member saves a check-in or check-out without a photo. | The system asks for a photo before saving and keeps the attendance entry unsaved. |

### UI References

*Note: The current UX/UI is for reference only and has not been finalised.*

| Screen ID / Version | Reference / Link |
|---|---|
| BBA-149: UI-US-001-01 - Take a handover photo | https://bba-attendance-visitor.lovable.app/ |

### UI Components / Field Specification

| Field / Component | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Camera | Camera screen | Yes | — | FR-002 | Take a photo, switch between the front and back camera, retake and save. |
| Handover photo | Photo | Yes | — | FR-001, VAL-001 | Lets the staff member review the photo before saving. |

### Data and Audit

| ID | Requirement |
|---|---|
| DATA-001 | Save the handover photo with the matching attendance record: child, date, visit (check-in or check-out), time and the account name of the logged-in user who performed the check-in or check-out. |

### Acceptance Criteria

| AC ID | Given | When | Then | Related Rules |
|---|---|---|---|---|
| AC-001 | Emma has no check-in record yet. | The staff member saves the check-in without taking a photo. | The system asks for a photo before saving. | FR-001, VAL-001 |
| AC-002 | The staff member has taken a photo but it is blurred. | The staff member retakes the photo and saves. | The check-in record stores the new photo. | FR-002, BR-001 |
| AC-003 | Emma was checked out at 17:30 with a handover photo. | Emma's mother opens Attendance on the Parents App. | Emma's mother sees Emma's check-out handover photo. Parents can only see photos of their own children. | FR-003, FR-004, BR-003, DATA-001 |
| AC-004 | Emma's check-in record has been saved. | The staff member wants to replace the handover photo. | The saved photo and record cannot be edited or deleted. The staff member sends a cancellation request with a reason. | BR-004 |
| AC-005 | The staff member checks Emma in using the Centre's shared account. | Emma's mother views the check-in on the Parents App. | The Parents App does not show who performed it. The attendance record stores the name of the shared account that was logged in at check-in. | BR-002 |

## 6.2 BBA-150: US-002 - Verify the pickup person at check-out

### User Story

As a gate staff member, I want to check the person who has come against the approved list, so that I hand the child to the right person.

### Functional Requirements

| FR ID | Functional Requirements |
|---|---|
| FR-005 | When the staff member opens check-out, the system shows the child's approved pickup list. Each person has a photo, full name and relationship to the child. |
| FR-006 | The system only lets the staff member select a pickup person from the child's approved list. |
| FR-007 | The system saves the pickup person's name in the check-out record and includes it in the check-out notification sent to parents. |

### Functional Flow - Main

Select the pickup person at check-out

1. The staff member opens the child's check-out screen.

2. The system shows the child's approved pickup list (FR-005, BR-006).

3. The staff member compares the person who has come with the photos in the list, then selects the right person (FR-006, BR-005).

4. The staff member completes check-out. The system saves the pickup person's name in the record and sends a notification to the parents (FR-007, BR-008).

### Functional Flow - Alternative

1. The person who has come is not on the list: the staff member stops the check-out and the Centre calls the parent. The parent adds the person on the Parents App and the Centre reviews the request. Only once the person is approved and appears in the list can the staff member select them and continue the check-out (BR-007).

### Functional Flow - Exceptions

1. The child has no approved pickup person: the system does not allow check-out to be completed. The Centre contacts the parent, the details are added and reviewed as in the alternative flow (BR-005, BR-007).

### Business Rules

| BR ID | Rule |
|---|---|
| BR-005 | The staff member only hands the child to someone on the child's approved list. The same rule applies to every pickup. |
| BR-006 | The list only shows pickup people whose status is approved. People pending approval, rejected or removed are not in the list. |
| BR-007 | BBA does not allow exceptional pickups (override). If the person who has come is not on the list, the Centre contacts the parent so the parent can fill in that person's details. That person can only pick up the child after the Centre approves them. |
| BR-008 | The check-out notification to parents shows the pickup person's name. The gate staff member's name does not appear in the notification. |

### Validation Rules

| VAL ID | Condition | System Response |
|---|---|---|
| VAL-002 | The staff member completes check-out without selecting a pickup person. | The system asks the staff member to select a person from the list before saving the check-out. |

### UI References

*Note: The current UX/UI is for reference only and has not been finalised.*

| Screen ID / Version | Reference / Link |
|---|---|
| BBA-150: UI-US-002-01 - Verify the pickup person at check-out | https://bba-attendance-visitor.lovable.app/ |

### UI Components / Field Specification

| Field / Component | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Pickup list | Selection list | Yes | The child's approved pickup people | FR-005, BR-006 | Shows photo, full name and relationship to the child. |
| Pickup person | Select | Yes | Not selected | FR-006, VAL-002 | Select one person from the approved pickup list. |

### Data and Audit

| ID | Requirement |
|---|---|
| DATA-002 | Save the selected pickup person in the check-out record. |

### Acceptance Criteria

| AC ID | Given | When | Then | Related Rules |
|---|---|---|---|---|
| AC-006 | Emma's mother and grandmother are both approved pickup people. | The staff member opens Emma's check-out screen. | The list shows Emma's mother and grandmother, with their photos, full names and relationship to Emma. | FR-005, BR-006 |
| AC-007 | The parent has just added a helper to the pickup list and the Centre has not approved her yet. | The staff member opens Emma's check-out screen. | The helper does not appear in the selection list. | BR-006 |
| AC-008 | Someone who is not on the list comes to pick up Emma. | The staff member checks Emma out. | The staff member cannot select this person and there is no exceptional pickup action. The Centre calls the parent to add the details, then the Centre reviews the pickup person. | FR-006, BR-005, BR-007 |
| AC-009 | Emma's grandmother comes to pick her up. | The staff member selects the grandmother in the list and completes check-out. | The check-out record stores the grandmother's name. Emma's mother receives a notification with the grandmother's name and without the staff member's name. | FR-007, BR-008, DATA-002 |
| AC-010 | The staff member has not selected a pickup person. | The staff member completes check-out. | The system asks for a pickup person and the check-out is not saved. | VAL-002 |

## 6.3 BBA-151: US-003 - Enter temperature at the gate

### User Story

As a gate staff member, I want to quickly record a child's temperature on arrival and on going home, so that teachers and the Centre Director are told when a reading is above the threshold.

### Functional Requirements

| FR ID | Functional Requirements |
|---|---|
| FR-008 | The system requires the child's temperature to complete check-in. |
| FR-009 | The system requires the child's temperature to complete check-out at the gate. |
| FR-010 | When a reading is above the fever threshold, the system shows it in red and sends a notification to the teacher and the Centre Director. |

### Functional Flow - Main

Record the temperature at check-in or check-out

1. The staff member opens check-in or check-out for the child. The system asks for the temperature (FR-008, FR-009).

2. The staff member picks a value on the picker, types it in, or uses the reading from the Bluetooth thermometer (BR-010, BR-011, VAL-004).

3. The staff member saves. If the reading is above the fever threshold, the system shows it in red and sends a notification (FR-010, BR-012).

### Functional Flow - Exceptions

1. No reading yet: the system asks for the temperature before saving check-in or check-out (FR-008, FR-009, VAL-003).

2. The reading is outside 36.0–40.0°C or not in steps of 0.1°C: the system does not save (VAL-004).

### Business Rules

| BR ID | Rule |
|---|---|
| BR-009 | The Attendance App records the child's temperature at both gate visits. Each reading stores the time, the value and the visit it belongs to (check-in or check-out). |
| BR-010 | The picker defaults to 36.5°C. The staff member picks another value between 36.0 and 40.0°C or types a value in directly. The picker does not show a list of quick-pick values. |
| BR-011 | If a Bluetooth thermometer is paired, the system fills in the reading. The staff member can change it before saving. |
| BR-012 | The fever threshold is set for each country, with a default of 37.5°C. When a reading is above the threshold, the system shows it in red and sends a notification to the teacher and the Centre Director through the Teacher App and the Centre Director App, and shows a notification on the SMS (content in section 8.1). |
| BR-013 | Red is used for cases that need someone to act, such as a temperature above the threshold. |
| BR-014 | Valid values are between 36.0 and 40.0°C, in steps of 0.1°C. |

### Validation Rules

| VAL ID | Condition | System Response |
|---|---|---|
| VAL-003 | The staff member saves check-in or check-out without a reading. | The system asks for the temperature before saving. |
| VAL-004 | The typed value is outside 36.0–40.0°C or not in steps of 0.1°C. | The system does not save the attendance entry and shows the error message in section 8.2. |

### UI References

*Note: The current UX/UI is for reference only and has not been finalised.*

| Screen ID / Version | Reference / Link |
|---|---|
| BBA-151: UI-US-003-01 - Enter temperature at the gate | https://bba-attendance-visitor.lovable.app/ |

### UI Components / Field Specification

| Field / Component | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Temperature | Number picker | Yes, at check-in and check-out | Default 36.5°C | BR-010, BR-014, VAL-003, VAL-004 | Pick a value between 36.0 and 40.0°C, or choose Enter manually to type it in, in steps of 0.1°C. |
| Enter manually | Action | — | — | BR-010 | Lets the staff member type the reading in. |
| Visit | Display | — | From the action | BR-009 | The system records the visit from the action in progress: check-in or check-out. |
| Fever warning label | Label | — | Hidden | BR-012, BR-013 | Shown in red when the reading is above the threshold. |

### Data and Audit

| ID | Requirement |
|---|---|
| DATA-003 | Each reading stores the child, date, time, value and the visit it belongs to (check-in or check-out). |

### Acceptance Criteria

| AC ID | Given | When | Then | Related Rules |
|---|---|---|---|---|
| AC-011 | The staff member is checking Emma in. | The staff member saves without entering a temperature. | The system asks for the temperature before saving. | FR-008, VAL-003 |
| AC-012 | The staff member opens temperature entry. | The staff member looks at the options on the picker. | The picker defaults to 36.5°C, any value from 36.0 to 40.0°C can be picked in steps of 0.1°C, and there is an Enter manually button; there is no list of quick-pick values. | BR-010 |
| AC-013 | The Bluetooth thermometer fills in 36.9°C. | The staff member changes the reading to 37.0°C and saves. | The system saves 37.0°C. | BR-011 |
| AC-014 | Singapore's fever threshold is 37.5°C. | The staff member enters 37.8°C for Emma, class Nursery 2. | The system shows the reading in red. The teacher and the Centre Director receive the notification “Emma – Nursery 2 has a temperature above the fever threshold of 37.5°C. Current temperature: 37.8°C.” | FR-010, BR-012, BR-013 |
| AC-015 | Emma was checked in at 08:10 with a reading of 36.6°C. | At 17:30, the staff member checks Emma out and enters 36.8°C. | The system saves two separate readings: check-in at 08:10 records 36.6°C, check-out at 17:30 records 36.8°C. | FR-009, BR-009, DATA-003 |
| AC-016 | The staff member is checking Emma out. | The staff member saves without entering a temperature. | The system asks for the temperature before saving. | FR-009, VAL-003 |
| AC-017 | The configured fever threshold is 37.5°C. | The staff member enters 37.5°C for Emma. | The reading keeps its normal colour and no notification is sent. | BR-012 |
| AC-018 | The staff member chooses to type the temperature in. | The staff member enters 41.0°C and saves. | The system does not save the attendance entry and shows “Check the temperature: it must be between 36.0 and 40.0 °C, in steps of 0.1.” | BR-014, VAL-004 |

# Functional Requirements Specification — 7. Glossary

| Term | Definition in This FRS |
|---|---|
| Attendance record | The record of one check-in or check-out for a child on a given day, including the handover photo, the pickup person (at check-out) and the temperature reading. |
| Handover photo | A photo of the child with the person dropping off at check-in, or with the person picking up at check-out. |
| Approved pickup person | A person added by the parent on the Parents App and approved by the Centre Director or School Admin. |
| Override | A way of letting someone who is not on the approved list pick up a child in an exceptional case. BBA does not use it. |
| Fever threshold | The temperature used to decide when the system warns of a fever. Only readings above this value trigger a warning. Set for each country, with a default of 37.5°C. |
| Visit | The attendance visit linked to a gate reading: check-in on arrival, check-out on going home. |

# Functional Requirements Specification — 8. Appendix

## 8.1 Notifications

| Notification | Content |
|---|---|
| Check-out notification to parents | Includes the pickup person's name and check-out time; does not include the gate staff member's name (BR-008). |
| Fever warning to the teacher and Centre Director | {{Child Name}} – {{Class Name}} has a temperature above the fever threshold of {{X}}°C. Current temperature: {{Y}}°C. |

## 8.2 Error messages

When data does not pass the validation rules in section 6, the error message appears under the field to correct on the check-in or check-out screen.

| Condition | Error message |
|---|---|
| No handover photo taken (VAL-001) | Asks for a photo before saving; the attendance entry is not saved. |
| No pickup person selected (VAL-002) | Asks for a person from the list before saving the check-out. |
| No temperature entered (VAL-003) | Asks for the temperature before saving. |
| Temperature outside the range or not in steps of 0.1 (VAL-004) | Check the temperature: it must be between 36.0 and 40.0 °C, in steps of 0.1. |
