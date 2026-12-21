**[FRS-S6-06] Calendar and Event Management**

Project: Busy Bees Asia CRM / SMS     Module: Visits, Open Days & Trials › Visit calendar
Feature: BBA-156 · 2.4.1.01 Calendar views (Day/Week/Month/Agenda); BBA-157 · 2.4.1.02 Calendar filters (centre, host, type)

Document ID: FRS-S6-06_BBA-156_BBA-157
Version: 0.1     Status: Pending confirmation     Date: 17/12/2026

Prepared by: Business Analysis     Approved by: Hai Nguyen     Sign-off: BBA

# 1. Document Control

| Version | Date | Author | Change Summary | Approval |
|---|---|---|---|---|
| 0.1 | 17/12/2026 | Business Analysis | Document created. | Pending confirmation |

# 2. Purpose and Background

Enrolment staff and centre staff share one calendar to view visits, Open Days, Trials, events and public holidays (BBA-156). Users can filter by centre, host and item type (BBA-157). ==Centre events, including Staff training and Learning journey, are shown on the calendar; creating, editing, cancelling and exporting events are described in the Event Management document.== Public holidays come from the Public holiday list, configured by country and described in a separate document.

# 3. Scope

| In Scope | Out of Scope |
|---|---|
| View Visits, available Slots, Open Days, Trials, events and public holidays in four views: Day, Week, Month and Agenda. The calendar uses colours to distinguish item types, supports navigation with Today, Prev and Next, and shows operating hours and periods that cannot be booked (BBA-156). Show public holidays from the Public holiday list. Filter the calendar by centre, host and type (BBA-157). | Booking, editing, cancelling and rescheduling visits and recording outcomes (BBA-158, BBA-160, BBA-161, BBA-162, BBA-164, BBA-165, BBA-168). Slot availability and capacity (BBA-159). Visit Slot Schedule configuration and Slot cancellation (BBA-63, BBA-65). Creating Open Days. Side panel Not confirmed / Needs reschedule / Waiting to book (2.4.1.03, Phase 2). Public holiday list (separate document). ==Fire drill (not in this phase). Creating, editing, cancelling and exporting centre events (Event Management document).== Parents App and mobile notifications (this document covers web only). |

## Related Items

| Item ID / Feature | Requirement Name | Relevance to BBA-156 / BBA-157 |
|---|---|---|
| BBA-63 · 2.8.2.01 | Slot schedules (Visit slot setting) – CRUD | Visit Slot Schedule defines the visit type, repeat days, time range, host, effective dates and the Exclude public holidays option per centre. The system uses this setting to generate the Slots shown on the calendar. |
| BBA-65 · 2.8.2.03 | Cancel a generated slot | Users cannot book a Slot whose status is Pending approve or Canceled. |

# 4. Actors, Roles and Access

| Actor | Scope | Permissions / Responsibilities |
|---|---|---|
| Enrolment staff (CS / Enrolment), Principal / Centre Director | Assigned centres. | View and filter the calendar. |
| Centre Director, Centre Admin | Own centre. | ==View and filter the calendar.== |
| Teacher | Own centre. | ==View and filter the calendar.== |
| HQ Admin | Whole system. | All permissions on the calendar. |
| System | Calendar, Slots, events. | ==Automatically shows public holidays from the Public holiday list, birthdays and visits on the calendar, and excludes Slots according to the rules.== |

# 5. Feature Overview and Breakdown

| **Module** | **Feature** | **Description** | **User Story** |
|---|---|---|---|
| **Visit calendar** | Calendar views Day / Week / Month / Agenda | Uses colours to distinguish item types, allows moving between date ranges and shows the centre's operating hours. | US-001 · BBA-156 |
| **Visit calendar** | Calendar filters | Filter by centre, host, type. | ==US-002 · BBA-157== |

# 6. Functional Requirements by User Story

## 6.1 BBA-156: US-001 - View the calendar by Day, Week, Month and Agenda

### User Story

As a staff member, I want to view the calendar by day, week, month or as a list and tell item types apart by colour, so that I can quickly see which time slots are still available and what is scheduled for the day.

### Functional Requirements

| FR ID | Functional Requirements |
|---|---|
| FR-001 | The system shall display the calendar in four views: Day, Week, Month, Agenda. |
| FR-002 | The system shall display booked Visits, available Slots, centre events, Staff training and public holidays. Item types are distinguished by colour. |
| FR-003 | Staff use Today, Prev and Next to navigate within the current view. |
| FR-004 | The system shall display the centre's operating hours and mark periods that cannot be booked. |

### Functional Flow - Main

1\. The user opens Visit calendar. The system opens the default view on the current date for the centres in the user's scope (FR-001, BR-001).

2\. The system loads the items in the displayed range: Visits (date and time, centre, host, status), available Slots, Open Days, Trials, events, Staff training and public holidays (FR-002, BR-002).

3\. The system uses colours to distinguish item types. The calendar marks time outside operating hours and periods excluded because of public holidays or events (FR-002, FR-004, BR-003, BR-004, BR-005).

4\. The user switches between Day / Week / Month / Agenda or selects Today / Prev / Next. The system reloads the matching date range (FR-001, FR-003).

### Functional Flow - Alternative

1\. When the user selects Agenda, the system groups items by day and sorts the items within each day by start time, earliest first (FR-001).

### Functional Flow - Exceptions

1\. There are no items in the displayed range. The system shows an empty calendar and a no-schedule message (VAL-001).

### Business Rules

| BR ID | Rule |
|---|---|
| BR-001 | The calendar shows only data of the centres in the user's scope. |
| BR-002 | The calendar shows a Slot as available only when the Slot is active and has capacity left. Slots with status Pending approve or Canceled are not shown on the calendar (BBA-65). |
| BR-003 | Each item type has one colour: Public holiday, Trial, Event, Slot visit, Staff Training, Open Day. |
| BR-004 | Public holidays shown on the calendar come from the Public holiday list (separate document). If Visit Slot Schedule has Exclude public holidays turned on, the system excludes Slots that fall on public holidays (BBA-63). |
| BR-005 | The calendar marks time outside the centre's operating hours and time excluded because of public holidays under BR-004 as periods that cannot be booked. |
| BR-006 | ==Children's birthdays are shown on the calendar automatically by the system.== |

### Validation Rules

| VAL ID | Condition | System Response |
|---|---|---|
| VAL-001 | There are no items in the displayed date range and filters. | Show an empty calendar with the message "There is nothing scheduled for this period." |

### UI References

| Screen ID / Version | Reference / Link |
|---|---|
| BBA-156: UI-US-001-01 - Visit calendar (Day / Week / Month / Agenda) |  |

### UI Components / Field Specification

| Field / Component | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| View | Button group | — | — | FR-001 | Day, Week, Month, Agenda. |
| Today / Prev / Next | Button | — | Today = current date | FR-003 | Moves the date range according to the current view. |
| Visit item | Calendar card | — | — | BR-001 | Time, centre, host, status. |
| Available Slot | Calendar cell | — | — | BR-002 | Shows only available Slots under BR-002. |
| Open Day / Trial / Event / Staff training / Public holiday | Calendar card | — | — | BR-003 | Colour by type. |
| Unbookable area | Greyed background | — | — | BR-005 | Outside operating hours, excluded public holidays. |

### Data and Audit

| ID | Requirement |
|---|---|
| DATA-001 | Read Visits (date and time, centre, host, type, status, linked Enquiry), Slots (date and time, centre, visit type, host, status, capacity), Open Days, Trial sessions, events (type, title, time, brand, centre, audience), public holidays from the Public holiday list, and the centre's operating hours. |

### Acceptance Criteria

| AC ID | Given | When | Then | Related Rules |
|---|---|---|---|---|
| AC-001 | Centre A has Visits, available Slots, an Open Day and a public holiday in the week. The user has access to centre A. | Open the calendar in Week view. | The calendar shows all items in the week, coloured by type. | FR-001, FR-002, BR-001, BR-003, DATA-001 |
| AC-002 | A Booked Slot, a Canceled Slot and a Slot with capacity left on the same day. | View the calendar for that day. | Only the Slot with capacity left is shown as available. The Canceled Slot does not appear on the calendar. | BR-002 |
| AC-003 | Visit Slot Schedule has Exclude public holidays turned on and there is a public holiday on Monday. | View the week with the public holiday. | Monday has no available Slots and is marked as unbookable. | FR-004, BR-004, BR-005 |
| AC-004 | Viewing Month for December. | Select Next, then Today. | The calendar moves to January, then back to the month containing the current date. | FR-003 |
| AC-005 | The displayed week has no items. | Open the calendar. | The calendar is empty and shows the no-schedule message. | VAL-001 |
| AC-006 | ==Child X of centre A has a birthday on 15/1.== | ==Open the centre A calendar for the week containing 15/1.== | ==The calendar shows child X's birthday on 15/1.== | ==BR-006== |

## 6.2 BBA-157: US-002 - Filter the calendar by centre, host and type

### User Story

As an enrolment staff member, I want to filter the calendar by centre, host and type, so that I see only the items I need to handle.

### Functional Requirements

| FR ID | Functional Requirements |
|---|---|
| FR-005 | The system shall allow filtering the calendar by the centres the user is assigned to, by host and by item type (Tour, Tour + trial, Trial, Open day, Event, Public holiday). |
| FR-006 | Filters shall apply to all views. |

### Functional Flow - Main

1\. The user selects centre, host and type in the filters (FR-005, BR-007).

2\. The system shows only the items that match the filters and keeps the current view and date range (FR-006).

### Functional Flow - Alternative

1\. When the user clears the filters, the system shows all items within the user's assigned scope again (FR-005).

### Functional Flow - Exceptions

1\. No items match the filters. The system shows an empty calendar under VAL-001.

### Business Rules

| BR ID | Rule |
|---|---|
| BR-007 | The Centre filter lists only the centres the user is assigned to. A host is an enrolment staff member or Principal assigned to a Slot or Visit. The Type filter includes Tour, Tour + trial, Trial, Open day, Event and Public holiday. Filtering only changes the items shown. |

### UI References

| Screen ID / Version | Reference / Link |
|---|---|
| BBA-157: UI-US-002-01 - Calendar filters |  |

### UI Components / Field Specification

| Field / Component | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Centre | Multi-select | No | All centres in scope | BR-007 | Assigned centres only. |
| Host | Multi-select | No | All | BR-007 | Enrolment staff or Principals assigned as host. |
| Type | Multi-select | No | All | BR-007 | Tour, Tour + trial, Trial, Open day, Event, Public holiday. |
| Clear filters | Button | — | — | FR-005 | Shows all items within the user's assigned scope again. |

### Data and Audit

| ID | Requirement |
|---|---|
| DATA-002 | Read the list of assigned centres, the hosts assigned to Slots or Visits and the type of each calendar item. Filtering only reads data. |

### Acceptance Criteria

| AC ID | Given | When | Then | Related Rules |
|---|---|---|---|---|
| AC-007 | Centre A's calendar has Visits of hosts H1 and H2. | Filter Host = H1. | The calendar shows only H1's Visits and Slots. | FR-005, BR-007, DATA-002 |
| AC-008 | The calendar has a Tour, Trial, Open day, Event and Public holiday. | Filter Type = Event, Public holiday. | The calendar shows only the Event and Public holiday, and keeps the current view and week. | FR-005, FR-006 |
| AC-009 | The user has access to centre A only. | Open the Centre filter. | Only centre A is in the list. | BR-007 |

# 7. Glossary

| Term | Definition in This FRS |
|---|---|
| Slot | A visit time slot generated by the system from Visit Slot Schedule (BBA-63). |
| Host | The person in charge of a visit, assigned on the Slot and the Visit. |
| Open Day | A centre's open house day. |
| Agenda | A list view grouped by day. |
| Operating hours | The period in which the centre accepts bookings. Users can book only within this period. |
| Staff training | ==Internal training; an event type for staff only, with the audience always Staff only (Event Management document).== |
| Public holiday list | The list of national public holidays, configured by country, described in a separate document. |

# 8. Appendix

## 8.1 Calendar item types

| Type | Source | Created by |
|---|---|---|
| Visit (tour, tour + trial) | Visit booking (BBA-158) | Users with the Book Visit permission |
| Trial | Trial session (Phase 2 per SRS CRM) | From Enquiry |
| Open Day | Create Open Day (out of scope of this document) | Authorised users |
| Event, PTC, Learning journey, Other | ==Event Management document== | Teacher (Event, Learning journey, Other), Centre Director, Centre Admin |
| Staff training | ==Event Management document== | Centre Director, Centre Admin |
| Public holiday | Public holiday list (separate document) | Per the Public holiday list |
| Birthday | Child's date of birth | Shown automatically by the system |
