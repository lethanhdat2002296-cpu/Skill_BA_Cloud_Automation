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

Enrolment staff and centre staff share one calendar to view visits, Open Days, Trials, events and public holidays (BBA-156). Users can filter by centre, host and item type (BBA-157). Events such as Staff training and Learning Journey can affect visit times. Users can add, view, edit and cancel these events directly on the calendar. When an event is created, the system shows the visit Slots that fall within the event time ==so the creator can choose to cancel them. Public holidays come from the Public holiday list, configured by country and described in a separate document. Events can overlap other events and can fall on Public holidays.==

# 3. Scope

| In Scope | Out of Scope |
|---|---|
| View Visits, available Slots, Open Days, Trials, events and public holidays in four views: Day, Week, Month and Agenda. The calendar uses colours to distinguish item types, supports navigation with Today, Prev and Next, and shows operating hours and periods that cannot be booked (BBA-156). Add, view, edit and cancel centre events directly on the calendar, including Staff training. Check the visit Slots affected when an event is created. ==Show public holidays from the Public holiday list.== Export events by date range (BBA-156). Filter the calendar by centre, host and type (BBA-157). | Booking, editing, cancelling and rescheduling visits and recording outcomes (BBA-158, BBA-160, BBA-161, BBA-162, BBA-164, BBA-165, BBA-168). Slot availability and capacity (BBA-159). Visit Slot Schedule configuration and Slot cancellation (BBA-63, BBA-65). Creating Open Days. Side panel Not confirmed / Needs reschedule / Waiting to book (2.4.1.03, Phase 2). ==Public holiday list (separate document).== Fire drill (not in this phase). Importing events from Excel. Parents App and mobile notifications (this document covers web only). |

## Related Items

| Item ID / Feature | Requirement Name | Relevance to BBA-156 / BBA-157 |
|---|---|---|
| BBA-63 · 2.8.2.01 | Slot schedules (Visit slot setting) – CRUD | Visit Slot Schedule defines the visit type, repeat days, time range, host, effective dates and the Exclude public holidays option per centre. The system uses this setting to generate the Slots shown on the calendar. |
| BBA-65 · 2.8.2.03 | Cancel a generated slot | Users cannot book a Slot whose status is Pending approve or Canceled. |

# 4. Actors, Roles and Access

| Actor | Scope | Permissions / Responsibilities |
|---|---|---|
| Enrolment staff (CS / Enrolment), Principal / Centre Director | Assigned centres. | View and filter the calendar. |
| Centre Director, Centre Admin | Own centre. | Create all event types, including Staff training; edit, cancel and export events. |
| Teacher | Own centre. | View the calendar; create Event, Learning journey, Other (BR-OPS-035). |
| HQ Admin | Whole system. | All permissions on the calendar. |
| System | Calendar, Slots, events. | ==Automatically shows public holidays from the Public holiday list,== birthdays and visits on the calendar, excludes Slots according to the rules, and checks affected Slots when an event is created. |

# 5. Feature Overview and Breakdown

| **Module** | **Feature** | **Description** | **User Story** |
|---|---|---|---|
| **Visit calendar** | Calendar views Day / Week / Month / Agenda | Uses colours to distinguish item types, allows moving between date ranges and shows the centre's operating hours. | US-001 · BBA-156 |
| **Visit calendar** | Event management | Add, view, edit and cancel events. Check affected Slots and export data. | US-002 · BBA-156 |
| **Visit calendar** | Calendar filters | Filter by centre, host, type. | US-003 · BBA-157 |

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
| BR-003 | ==Each item type has one colour: Public holiday, Trial, Event, Slot visit, Staff Training, Open Day.== |
| BR-004 | ==Public holidays shown on the calendar come from the Public holiday list (separate document).== If Visit Slot Schedule has Exclude public holidays turned on, the system excludes Slots that fall on public holidays (BBA-63). |
| BR-005 | The calendar marks time outside the centre's operating hours and time excluded because of public holidays under BR-004 as periods that cannot be booked (Plane BBA-156). |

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
| DATA-001 | Read Visits (date and time, centre, host, type, status, linked Enquiry), Slots (date and time, centre, visit type, host, status, capacity), Open Days, Trial sessions, events (type, title, time, brand, centre, audience), ==public holidays from the Public holiday list, and the centre's operating hours.== |

### Acceptance Criteria

| AC ID | Given | When | Then | Related Rules |
|---|---|---|---|---|
| AC-001 | Centre A has Visits, available Slots, an Open Day and a public holiday in the week. The user has access to centre A. | Open the calendar in Week view. | The calendar shows all items in the week, coloured by type. | FR-001, FR-002, BR-001, BR-003, DATA-001 |
| AC-002 | A Booked Slot, a Canceled Slot and a Slot with capacity left on the same day. | View the calendar for that day. | Only the Slot with capacity left is shown as available. The Canceled Slot does not appear on the calendar. | BR-002 |
| AC-003 | Visit Slot Schedule has Exclude public holidays turned on and there is a public holiday on Monday. | View the week with the public holiday. | Monday has no available Slots and is marked as unbookable. | FR-004, BR-004, BR-005 |
| AC-004 | Viewing Month for December. | Select Next, then Today. | The calendar moves to January, then back to the month containing the current date. | FR-003 |
| AC-005 | The displayed week has no items. | Open the calendar. | The calendar is empty and shows the no-schedule message. | VAL-001 |

## 6.2 BBA-156: US-002 - Manage centre events

### User Story

As a Centre Director, I want to add, view, edit and cancel events directly on the calendar, so that staff can follow the centre's schedule and I know which visit Slots fall within the event time.

### Functional Requirements

| FR ID | Functional Requirements |
|---|---|
| FR-005 | The system shall allow creating an event with type, title, date and time, brand, centre, attendees, event owner and description. |
| FR-006 | The system shall allow viewing, editing and cancelling events. |
| FR-007 | The system shall allow exporting events using the current filters. |
| FR-008 | The system shall display the list of affected available Slots when the user creates an event or edits its date or time. |
| FR-009 | The system shall allow the user to keep or cancel the affected available Slots when saving the event. |

### Functional Flow - Main

1\. The Centre Director selects add event on the calendar, selects a type (Event, PTC, Learning journey, Staff training, Other), and enters the title, date and time, brand, centre, audience and description (FR-005, BR-006, BR-008).

2\. The system checks the available visit Slots of the selected centre whose time falls within the event time (from the start date and time to the end date and time). If there are any, the system shows the list of affected available Slots with date and time, visit type, host and status. If there are none, the system does not show the list (FR-008, BR-010).

3\. The Centre Director saves the event. If there are affected available Slots, the system shows the message "Do you want to keep these visit slots?" (FR-009, BR-010).

4\. The system saves the event and shows it on the calendar (FR-005).

5\. The Centre Director opens the event to view or edit it before the event date (FR-006, BR-009).

### Functional Flow - Alternative

1\. The Centre Director chooses No to keeping the Slots. The system cancels the affected available Slots and saves the event (FR-009, BR-010).

2\. The Centre Director chooses Yes to keeping the Slots. The system keeps the available Slots unchanged and saves the event. The event and the visit Slots take place at overlapping times (FR-009, BR-010).

3\. The Centre Director cancels the event and enters a reason. The system changes the status to Canceled and keeps the event in the history (FR-006, BR-009).

4\. The Centre Director selects the Staff training type. The system sets the audience to Staff only and does not allow changing it (FR-005, BR-011).

5\. The Centre Director edits the event date or time, for example extending 09:00–11:00 to 09:00–12:00, or 01/01–03/01 to 01/01–04/01. The system checks the affected Slots again for the new period and handles them as in steps 2 and 3 of the main flow. Slots canceled earlier stay Canceled (FR-008, FR-009, BR-010, BR-012).

### Functional Flow - Exceptions

1\. A required field is missing or the user has no permission to create the selected type. The system does not save and shows an error (VAL-002).

### Business Rules

| BR ID | Rule |
|---|---|
| BR-006 | Event types are Event, PTC, Learning journey, Staff training and Other. Teachers can create Event, Learning journey and Other. Centre Directors and Centre Admins can create all event types for their own centre (BR-OPS-035). |
| BR-007 | Children's birthdays are shown on the calendar automatically by the system. |
| BR-008 | Before saving an event, the user must select the audience: Staff only, or Staff and parents. |
| BR-009 | Users can edit every field of an event until the event date. Cancelling an event requires a reason. |
| BR-010 | When an event is created or its date or time is edited, the centre's available visit Slots whose time falls within the event time are affected Slots. Slots with status Pending approve or Canceled are not considered. On save, the system asks "Do you want to keep these visit slots?". Yes keeps the Slots unchanged; No changes the Slots to Canceled. |
| BR-011 | Staff training (internal training) is an event type for staff only. The audience is always Staff only and cannot be changed. Teachers cannot create this type (BR-006). |
| BR-012 | Visit Slots changed to Canceled by an event are not restored, even when the event date or time changes or the event is canceled. |
| BR-013 | ==Users can create an event on a Public holiday, move an event to a Public holiday, and create an event that overlaps another event in time. When HQ Admin saves a Public holiday, events already on that date stay as they are; they are not canceled and not moved. The create and edit Public holiday screen only lists these events so that HQ Admin is aware of them (Public holiday list document). Only visit Slots on that date are canceled when the Public holiday is saved.== |
| BR-014 | When an event is created, the event creator is also the event owner. The creator can choose another staff member as the owner. |

### Validation Rules

| VAL ID | Condition | System Response |
|---|---|---|
| VAL-002 | Type, title, date and time, centre, attendees or event owner is missing. The end date and time is not after the start date and time. The user lacks permission for the selected event type. The user cancels the event without entering a reason. | Do not save. Show the error under the field to correct. |

### UI References

| Screen ID / Version | Reference / Link |
|---|---|
| BBA-156: UI-US-002-01 - Create / edit / cancel event |  |

### UI Components / Field Specification

| Field / Component | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Type | Single select | Yes | — | BR-006, VAL-002 | Event, PTC, Learning journey, Staff training, Other; shows only the types the user can create. |
| Title | Text | Yes | Empty | VAL-002 | — |
| Date and time | Start / end date and time | Yes | — | VAL-002, BR-010 | The end date and time is after the start date and time. Changing the date or time recalculates the list of affected Slots. |
| Brand | Select | — | — | FR-005 | Brand of the event. |
| Centre | Select | Yes | Centre being viewed | VAL-002 | Centres in the user's scope. |
| Audience | Single select | Yes | — | BR-008, BR-011, VAL-002 | Staff only / Staff and parents. Fixed to Staff only for Staff training. |
| Description | Multi-line text | No | Empty | — | — |
| Cancel event | Button + reason | Reason required | — | VAL-002 | Cancels the event and changes its status to Canceled. |
| Export | Button | — | — | FR-007 | Exports the events in the filtered period. |
| Affected Slots | List | — | Hidden when there are no Slots | FR-008, BR-010 | Shows the date, time, visit type, host and status of each Slot, sorted by time. |
| Keep Slots message | Dialog, Yes / No buttons | — | — | FR-009, BR-010 | "Do you want to keep these visit slots?" Shown when saving an event with affected Slots. |

### Data and Audit

| ID | Requirement |
|---|---|
| DATA-002 | Store the event's type, title, date and time, brand, centre, attendees, event owner, description, status (including Canceled) and cancellation reason. Store the user and time of each create, edit or cancel action. Record the keep or cancel Slot choice when saving the event, the list of canceled Slots, the user who chose and the time. For each Slot canceled by an event, store the event that caused it. |

### Acceptance Criteria

| AC ID | Given | When | Then | Related Rules |
|---|---|---|---|---|
| AC-006 | Centre Director of centre A. | Create an Event on 20/1 for centre A with audience Staff and parents. | The event is saved and shown on centre A's calendar on 20/1. | FR-005, BR-006, BR-008, DATA-002 |
| AC-007 | Teacher of centre A. | Open the type list when creating an event. | The list contains only Event, Learning journey and Other. | BR-006, VAL-002 |
| AC-008 | An event of centre A on 20/1. | Cancel without a reason, then cancel with a reason. | Without a reason, the system shows an error and keeps the event status. With a reason, the system changes the event to Canceled. | FR-006, BR-009, VAL-002 |
| AC-009 | An event on 20/1 that has passed. | Open the event to edit the title. | The title cannot be edited. | FR-006, BR-009 |
| AC-010 | Centre A has no visit Slot within 09:00–11:00 on 20/1. | Create an Event on 20/1 from 09:00 to 11:00 for centre A and save. | The system does not show the affected Slot list, does not ask about keeping Slots, and saves the event. | FR-008, BR-010 |
| AC-011 | Centre A has 2 Available visit Slots on 20/1 at 09:30–10:00 and 10:30–11:30. | Create an Event on 20/1 from 09:00 to 11:00 for centre A. | The list shows 2 affected Slots. On save, the system shows "Do you want to keep these visit slots?". | FR-008, FR-009, BR-010 |
| AC-012 | Centre A has Available visit Slots on 20/1 at 08:00–09:00, 11:00–11:30 and 14:00–14:30. | Create an Event on 20/1 from 09:00 to 11:00 for centre A. | No Slot is in the affected Slot list; the system does not ask about keeping Slots. | FR-008, BR-010 |
| AC-013 | As in AC-011. | Choose No. | The event is saved; the 2 Slots change to Canceled. | FR-009, BR-010, DATA-002 |
| AC-014 | As in AC-011. | Choose Yes. | The event is saved; the 2 Slots stay Available; the calendar on 20/1 shows both the event and the 2 Slots. | FR-009, BR-010 |
| AC-015 | Centre Director of centre A. | Create a Staff training event on 22/1. | The audience is Staff only and cannot be changed; the event is shown on the calendar in the Staff training colour. | FR-005, BR-003, BR-011 |
| AC-016 | Teacher of centre A. | Open the type list when creating an event. | Staff training is not in the list. | BR-006, BR-011 |
| AC-017 | Centre A's calendar is filtered to January and has 3 events. | Select Export. | The exported file contains exactly the 3 January events of centre A. | FR-007 |
| AC-018 | An Event on 20/1 from 09:00 to 11:00 for centre A; centre A has 1 Available visit Slot on 22/1 at 10:00–10:30. | Change the Event date to 22/1, keep the time, and save. | The list shows 1 affected Slot on 22/1; on save, the system shows "Do you want to keep these visit slots?". | FR-008, FR-009, BR-010 |
| AC-019 | An Event on 20/1 from 09:00 to 10:00 for centre A; centre A has 1 Available visit Slot on 20/1 at 10:30–11:00. | Change the Event end time to 11:00 and save. | The list shows the 10:30–11:00 Slot; on save, the system shows "Do you want to keep these visit slots?". | FR-008, FR-009, BR-010 |
| AC-020 | Centre A has 1 Pending approve visit Slot on 20/1 at 09:30–10:00. | Create an Event on 20/1 from 09:00 to 11:00 for centre A. | The Pending approve Slot is not in the affected Slot list. | BR-010, BR-002 |
| AC-021 | Event A from 01/01 08:00 to 03/01 17:00 for centre A has canceled 1 Slot on 02/01 (No was chosen). Centre A has 1 Available visit Slot on 04/01 at 09:00–09:30. | Change A to 01/01 08:00 to 04/01 17:00 and save. | The affected Slot list shows the Slot on 04/01; on save, the system shows "Do you want to keep these visit slots?". The Slot on 02/01 stays Canceled and is not in the list. | FR-008, FR-009, BR-010, BR-012 |
| AC-022 | As in AC-021, event A has canceled the Slot on 02/01. | Cancel event A with a reason. | The event changes to Canceled; the Slot on 02/01 stays Canceled and the system shows no restore option. | FR-006, BR-012 |
| AC-023 | ==Centre A has a Public holiday on 25/12 and an Event "Christmas party" on 25/12 from 09:00 to 11:00.== | ==Create another Event on 25/12 from 10:00 to 12:00 for centre A and save.== | ==The event is saved; the calendar on 25/12 shows the Public holiday and both Events.== | BR-013 |
| AC-024 | Centre A has a Learning journey from 19/12 to 21/12. | ==HQ Admin creates a Public holiday on 20/12 for the country of centre A and saves.== | ==The Learning journey stays from 19/12 to 21/12 and is not changed to Canceled.== | BR-013 |

## 6.3 BBA-157: US-003 - Filter the calendar by centre, host and type

### User Story

As an enrolment staff member, I want to filter the calendar by centre, host and type, so that I see only the items I need to handle.

### Functional Requirements

| FR ID | Functional Requirements |
|---|---|
| FR-010 | The system shall allow filtering the calendar by the centres the user is assigned to, by host and by item type ==(Tour, Tour + trial, Trial, Open day, Event, Public holiday)==. |
| FR-011 | Filters shall apply to all views. |

### Functional Flow - Main

1\. The user selects centre, host and type in the filters (FR-010, BR-015).

2\. The system shows only the items that match the filters and keeps the current view and date range (FR-011).

### Functional Flow - Alternative

1\. When the user clears the filters, the system shows all items within the user's assigned scope again (FR-010).

### Functional Flow - Exceptions

1\. No items match the filters. The system shows an empty calendar under VAL-001.

### Business Rules

| BR ID | Rule |
|---|---|
| BR-015 | The Centre filter lists only the centres the user is assigned to. A host is an enrolment staff member or Principal assigned to a Slot or Visit. ==The Type filter includes Tour, Tour + trial, Trial, Open day, Event and Public holiday (Plane BBA-157).== Filtering only changes the items shown (SRS CRM 4.1). |

### UI References

| Screen ID / Version | Reference / Link |
|---|---|
| BBA-157: UI-US-003-01 - Calendar filters |  |

### UI Components / Field Specification

| Field / Component | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Centre | Multi-select | No | All centres in scope | BR-015 | Assigned centres only. |
| Host | Multi-select | No | All | BR-015 | Enrolment staff or Principals assigned as host. |
| Type | Multi-select | No | All | BR-015 | ==Tour, Tour + trial, Trial, Open day, Event, Public holiday.== |
| Clear filters | Button | — | — | FR-010 | Shows all items within the user's assigned scope again. |

### Data and Audit

| ID | Requirement |
|---|---|
| DATA-003 | Read the list of assigned centres, the hosts assigned to Slots or Visits and the type of each calendar item. Filtering only reads data. |

### Acceptance Criteria

| AC ID | Given | When | Then | Related Rules |
|---|---|---|---|---|
| AC-025 | Centre A's calendar has Visits of hosts H1 and H2. | Filter Host = H1. | The calendar shows only H1's Visits and Slots. | FR-010, BR-015, DATA-003 |
| AC-026 | ==The calendar has a Tour, Trial, Open day, Event and Public holiday.== | ==Filter Type = Event, Public holiday.== | ==The calendar shows only the Event and Public holiday,== and keeps the current view and week. | FR-010, FR-011 |
| AC-027 | The user has access to centre A only. | Open the Centre filter. | Only centre A is in the list. | BR-015 |

# 7. Glossary

| Term | Definition in This FRS |
|---|---|
| Slot | A visit time slot generated by the system from Visit Slot Schedule (BBA-63). |
| Host | The person in charge of a visit, assigned on the Slot and the Visit. |
| Open Day | A centre's open house day. |
| Agenda | A list view grouped by day. |
| Operating hours | The period in which the centre accepts bookings. Users can book only within this period. |
| Staff training | Internal training; an event type for staff only, with the audience always Staff only (BR-011). |
| Affected Slot | An available visit Slot of the same centre whose time overlaps with the time of the event being created or having its date or time edited (BR-010). |
| ==Public holiday list== | ==The list of national public holidays, configured by country, described in a separate document.== |

# 8. Appendix

## 8.1 Calendar item types

| Type | Source | Created by |
|---|---|---|
| Visit (tour, tour + trial) | Visit booking (BBA-158) | Users with the Book Visit permission |
| Trial | Trial session (Phase 2 per SRS CRM) | From Enquiry |
| Open Day | Create Open Day (out of scope of this document) | Authorised users |
| Event, PTC, Learning journey, Other | US-002 | Teacher (Event, Learning journey, Other), Centre Director, Centre Admin |
| Staff training | US-002 | Centre Director, Centre Admin |
| Public holiday | ==Public holiday list (separate document)== | ==Per the Public holiday list== |
| Birthday | Child's date of birth | Shown automatically by the system |
