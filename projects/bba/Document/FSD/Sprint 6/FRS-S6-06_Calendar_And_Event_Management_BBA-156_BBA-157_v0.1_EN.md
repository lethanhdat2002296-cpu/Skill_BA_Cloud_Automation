**[FRS-S6-06] Calendar and Event Management**

Project: Busy Bees Asia CRM / SMS     ==Module: Visits, Open Days & Trials › Visit calendar; Administration › Event List==
Feature: BBA-156 · 2.4.1.01 Calendar views (Day/Week/Month/Agenda); BBA-157 · 2.4.1.02 Calendar filters (centre, host, type)

Document ID: FRS-S6-06_BBA-156_BBA-157
Version: 0.1     Status: Pending confirmation     Date: 17/12/2026

Prepared by: Business Analysis     Approved by: Hai Nguyen     Sign-off: BBA

# 1. Document Control

| Version | Date | Author | Change Summary | Approval |
|---|---|---|---|---|
| 0.1 | 17/12/2026 | Business Analysis | Document created. | Pending confirmation |

# 2. Purpose and Background

Enrolment staff and centre staff share one calendar to view visits, Open Days, Trials, events and public holidays (BBA-156). Users can filter by centre, host and item type (BBA-157). ==Centre events, including Staff training and Learning journey, are shown on the calendar. Events are created, edited, cancelled and exported in the Event List, not on the calendar. When an event is created or its date or time is changed, the system lists the affected available visit Slots so that the creator can choose to keep or cancel them.==

# 3. Scope

| In Scope | Out of Scope |
|---|---|
| View Visits, available Slots, Open Days, Trials, events and public holidays in four views: Day, Week, Month and Agenda. ==Supports navigation with Today, Prev and Next, and shows operating hours and periods that cannot be booked (BBA-156).== Show public holidays from the Public holiday list. ==Filter the calendar by centre, host and type (BBA-157). View and filter the Event List; create, view and edit centre events in the Event List, including Staff training. Check the available visit Slots affected when an event is created or its date or time is changed; choose to keep or cancel these Slots on save. Cancel events with a reason. Export events by the filtered date range.== | Booking, editing, cancelling and rescheduling visits and recording outcomes (BBA-158, BBA-160, BBA-161, BBA-162, BBA-164, BBA-165, BBA-168). Slot availability and capacity (BBA-159). Visit Slot Schedule configuration and Slot cancellation (BBA-63, BBA-65). Creating Open Days. Side panel Not confirmed / Needs reschedule / Waiting to book (2.4.1.03, Phase 2). Public holiday list (separate document). Fire drill (not in this phase). ==Creating events directly on Visit calendar. Importing events from Excel.== Parents App and mobile notifications (this document covers web only). |

## Related Items

| Item ID / Feature | Requirement Name | Relevance to BBA-156 / BBA-157 |
|---|---|---|
| BBA-63 · 2.8.2.01 | Slot schedules (Visit slot setting) – CRUD | Visit Slot Schedule defines the visit type, repeat days, time range, host, effective dates and the Exclude public holidays option per centre. ==The system uses this setting to generate the Slots shown on the calendar. An available Slot whose time falls within the event time is an affected Slot.== |
| BBA-65 · 2.8.2.03 | Cancel a generated slot | ==Users cannot book a Slot whose status is Pending approve or Canceled. Slots with these two statuses are not counted as affected Slots.== |

# 4. Actors, Roles and Access

| Actor | Scope | Permissions / Responsibilities |
|---|---|---|
| Enrolment staff (CS / Enrolment), Principal / Centre Director | Assigned centres. | View and filter the calendar. |
| Centre Director, Centre Admin | Own centre. | ==View and filter the calendar. Create all event types, including Staff training; view, edit, cancel and export events.== |
| Teacher | Own centre. | ==View and filter the calendar. Create Event, Learning journey, Other.== |
| HQ Admin | Whole system. | ==All permissions on the calendar and events.== |
| System | Calendar, Slots, events. | Automatically shows public holidays from the Public holiday list, birthdays and visits on the calendar, ==excludes Slots according to the rules; checks affected Slots when an event is created or its date or time is changed; cancels Slots when the user chooses not to keep them; records action history.== |

# 5. Feature Overview and Breakdown

| **Module** | **Feature** | **Description** | **User Story** |
|---|---|---|---|
| **Visit calendar** | Calendar views Day / Week / Month / Agenda | ==Distinguishes the types of information on the calendar,== allows moving between date ranges and shows the centre's operating hours. | US-001 · BBA-156 |
| **Visit calendar** | Calendar filters | Filter by centre, host, type. | US-002 · BBA-157 |
| ==**Event List**== | ==View the Event List== | ==List of centre events in scope; filter, search; open details.== | ==US-003 · BBA-156== |
| ==**Event List**== | ==Create and edit events== | ==Enter event details; check affected Slots; choose to keep or cancel Slots on save; view and edit events.== | ==US-004 · BBA-156== |
| ==**Event List**== | ==Cancel events== | ==Cancel an event with a reason; Slots cancelled because of the event are not restored.== | ==US-005 · BBA-156== |
| ==**Event List**== | ==Export events== | ==Export events by the filtered date range.== | ==US-006 · BBA-156== |

# 6. Functional Requirements by User Story

## 6.1 BBA-156: US-001 - View the calendar by Day, Week, Month and Agenda

### User Story

==As a staff member, I want to view the calendar by day, week, month or as a list, so that I can quickly see which time slots are still available and what is scheduled for the day.==

### Functional Requirements

| FR ID | Functional Requirements |
|---|---|
| FR-001 | The system shall display the calendar in four views: Day, Week, Month, Agenda. |
| FR-002 | ==The system shall display booked Visits, available Slots, centre events, Staff training and public holidays.== |
| FR-003 | Staff use Today, Prev and Next to navigate within the current view. |
| FR-004 | The system shall display the centre's operating hours and mark periods that cannot be booked. |

### Functional Flow - Main

1. The user opens Visit calendar. The system opens the default view on the current date for the centres in the user's scope (FR-001, BR-001).
2. The system loads the items in the displayed range: Visits (date and time, centre, host, status), available Slots, Open Days, Trials, events, Staff training and public holidays (FR-002, BR-002).
3. ==The calendar marks time outside operating hours and periods excluded because of public holidays or events (FR-002, FR-004, BR-003, BR-004).==
4. The user switches between Day / Week / Month / Agenda or selects Today / Prev / Next. The system reloads the matching date range (FR-001, FR-003).

### Functional Flow - Alternative

1. When the user selects Agenda, the system groups items by day and sorts the items within each day by start time, earliest first (FR-001).

### Functional Flow - Exceptions

1. There are no items in the displayed range. The system shows an empty calendar and a no-schedule message (VAL-001).

### Business Rules

| BR ID | Rule |
|---|---|
| BR-001 | The calendar shows only data of the centres in the user's scope. |
| BR-002 | The calendar shows a Slot as available only when the Slot is active and has capacity left. Slots with status Pending approve or Canceled are not shown on the calendar (BBA-65). |
| BR-003 | Public holidays shown on the calendar come from the Public holiday list (separate document). If Visit Slot Schedule has Exclude public holidays turned on, the system excludes Slots that fall on public holidays (BBA-63). |
| BR-004 | The calendar marks time outside the centre's operating hours and time excluded because of public holidays under BR-003 as periods that cannot be booked. |
| BR-005 | Children's birthdays are shown on the calendar automatically by the system. |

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
| Unbookable area | Greyed background | — | — | BR-004 | Outside operating hours, excluded public holidays. |

### Data and Audit

| ID | Requirement |
|---|---|
| DATA-001 | Read Visits (date and time, centre, host, type, status, linked Enquiry), Slots (date and time, centre, visit type, host, status, capacity), Open Days, Trial sessions, events (type, title, time, brand, centre, audience), public holidays from the Public holiday list, and the centre's operating hours. |

### Acceptance Criteria

| AC ID | Given | When | Then | Related Rules |
|---|---|---|---|---|
| AC-001 | Centre A has Visits, available Slots, an Open Day and a public holiday in the week. The user has access to centre A. | Open the calendar in Week view. | ==The calendar shows all items in the week.== | FR-001, FR-002, BR-001, BR-003, DATA-001 |
| AC-002 | A Booked Slot, a Canceled Slot and a Slot with capacity left on the same day. | View the calendar for that day. | Only the Slot with capacity left is shown as available. The Canceled Slot does not appear on the calendar. | BR-002 |
| AC-003 | Visit Slot Schedule has Exclude public holidays turned on and there is a public holiday on Monday. | View the week with the public holiday. | Monday has no available Slots and is marked as unbookable. | FR-004, BR-003, BR-004 |
| AC-004 | Viewing Month for December. | Select Next, then Today. | The calendar moves to January, then back to the month containing the current date. | FR-003 |
| AC-005 | The displayed week has no items. | Open the calendar. | The calendar is empty and shows the no-schedule message. | VAL-001 |
| AC-006 | Child X of centre A has a birthday on 15/1. | Open the centre A calendar for the week containing 15/1. | The calendar shows child X's birthday on 15/1. | BR-005 |

## 6.2 BBA-157: US-002 - Filter the calendar by centre, host and type

### User Story

As an enrolment staff member, I want to filter the calendar by centre, host and type, so that I see only the items I need to handle.

### Functional Requirements

| FR ID | Functional Requirements |
|---|---|
| FR-005 | The system shall allow filtering the calendar by the centres the user is assigned to, by host and by item type (Tour, Tour + trial, Trial, Open day, Event, Public holiday). |
| FR-006 | Filters shall apply to all views. |

### Functional Flow - Main

1. The user selects centre, host and type in the filters (FR-005, BR-006).
2. The system shows only the items that match the filters and keeps the current view and date range (FR-006).

### Functional Flow - Alternative

1. When the user clears the filters, the system shows all items within the user's assigned scope again (FR-005).

### Functional Flow - Exceptions

1. No items match the filters. The system shows an empty calendar under VAL-001.

### Business Rules

| BR ID | Rule |
|---|---|
| BR-006 | The Centre filter lists only the centres the user is assigned to. A host is an enrolment staff member or Principal assigned to a Slot or Visit. The Type filter includes Tour, Tour + trial, Trial, Open day, Event and Public holiday. Filtering only changes the items shown. |

### UI References

| Screen ID / Version | Reference / Link |
|---|---|
| BBA-157: UI-US-002-01 - Calendar filters |  |

### UI Components / Field Specification

| Field / Component | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Centre | Multi-select | No | All centres in scope | BR-006 | Assigned centres only. |
| Host | Multi-select | No | All | BR-006 | Enrolment staff or Principals assigned as host. |
| Type | Multi-select | No | All | BR-006 | Tour, Tour + trial, Trial, Open day, Event, Public holiday. |
| Clear filters | Button | — | — | FR-005 | Shows all items within the user's assigned scope again. |

### Data and Audit

| ID | Requirement |
|---|---|
| DATA-002 | Read the list of assigned centres, the hosts assigned to Slots or Visits and the type of each calendar item. Filtering only reads data. |

### Acceptance Criteria

| AC ID | Given | When | Then | Related Rules |
|---|---|---|---|---|
| AC-007 | Centre A's calendar has Visits of hosts H1 and H2. | Filter Host = H1. | The calendar shows only H1's Visits and Slots. | FR-005, BR-006, DATA-002 |
| AC-008 | The calendar has a Tour, Trial, Open day, Event and Public holiday. | Filter Type = Event, Public holiday. | The calendar shows only the Event and Public holiday, and keeps the current view and week. | FR-005, FR-006 |
| AC-009 | The user has access to centre A only. | Open the Centre filter. | Only centre A is in the list. | BR-006 |

## 6.3 BBA-156: US-003 - View the Event List

### User Story

==As a Centre Director, I want to view the list of centre events on a separate screen, filter it and open each event, so that event management is kept separate from the visit calendar.==

### Functional Requirements

| FR ID | Functional Requirements |
|---|---|
| FR-007 | ==The system shall display the Event List with the type, title, date and time, centre, audience, person in charge and status of each event.== |
| FR-008 | ==The system shall allow filtering the Event List by centre, type, date range and status, and searching by title.== |

### Functional Flow - Main

1. ==The user opens the Event List. The system shows the events of the centres in the user's scope, sorted by start date and time (FR-007, BR-007).==
2. ==The user selects filters or enters a title. The system reloads the list according to the filters (FR-008).==
3. ==The user selects an event. The system opens the event details (FR-007).==

### Functional Flow - Alternative

1. ==No events match the filters. The system shows an empty list (FR-008).==

### Functional Flow - Exceptions

1. ==None.==

### Business Rules

| BR ID | Rule |
|---|---|
| BR-007 | ==The list shows only events of the centres in the user's scope, including Cancelled events. Events are created, edited and cancelled only in the Event List; Visit calendar only shows events and has no action to create events.== |

### UI References

| Screen ID / Version | Reference / Link |
|---|---|
| BBA-156: UI-US-003-01 - ==Event List== |  |

### UI Components / Field Specification

| Field / Component | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| ==Event list== | ==Table== | — | ==Sorted by start date and time== | FR-007; BR-007 | ==Type, title, date and time, centre, audience, person in charge, status; selecting a row opens the details.== |
| ==Filters== | ==Select / search== | ==No== | ==All== | FR-008 | ==Centre, type, date range, status; search by title.== |
| ==Create new== | ==Button== | — | — | BR-007 | ==Opens the create event screen (US-004).== |

### Data and Audit

| ID | Requirement |
|---|---|
| DATA-003 | ==The list only reads event data: type, title, date and time, centre, audience, person in charge, status.== |

### Acceptance Criteria

| AC ID | Given | When | Then | Related Rules |
|---|---|---|---|---|
| AC-010 | ==Centre A has 3 events in January, 1 of which is Cancelled. The user has access to centre A.== | ==Open the Event List and filter January.== | ==The list shows 3 events with type, title, date and time, centre, audience, person in charge and status.== | FR-007; FR-008; BR-007; DATA-003 |
| AC-011 | ==The user has permission to create events.== | ==Open Visit calendar.== | ==The calendar shows events and has no action to create events; events can be created only from the Event List.== | BR-007 |

## 6.4 BBA-156: US-004 - Create and edit events

### User Story

==As a Centre Director, I want to add, view and edit events, so that staff can follow the centre's schedule and I know which visit Slots overlap with the event time.==

### Functional Requirements

| FR ID | Functional Requirements |
|---|---|
| FR-009 | ==The system shall allow creating events with type, title, date and time, brand, centre, audience, person in charge and description.== |
| FR-010 | ==The system shall allow viewing and editing events.== |
| FR-011 | ==The system shall display the list of affected available Slots when the user creates an event or edits its date or time.== |
| FR-012 | ==The system shall allow the user to choose to keep or cancel the affected available Slots when saving the event.== |

### Functional Flow - Main

1. ==The Centre Director opens the Event List, selects Create new, selects the type (Event, PTC, Learning journey, Staff training, Other), and enters the title, date and time, brand, centre, audience and description (FR-009, BR-008, BR-009).==
2. ==The system checks the available visit Slots of the selected centre whose time falls within the event time (from the start date and time to the end date and time). If there are any, the system shows the list of affected available Slots with date and time, visit type, host and status. If there are none, no list is shown (FR-011, BR-011).==
3. ==The Centre Director saves the event. If there are affected available Slots, the system shows the message "Do you want to keep these visit slots?" (FR-012, BR-011).==
4. ==The system saves the event and shows it in the Event List and on Visit calendar (FR-009).==
5. ==The Centre Director opens the event to view or edit it before the event date (FR-010, BR-010).==

### Functional Flow - Alternative

1. ==The Centre Director chooses not to keep the Slots. The system cancels the affected available Slots and saves the event (FR-012, BR-011).==
2. ==The Centre Director chooses to keep the Slots. The system keeps the available Slots unchanged and saves the event. The event and the visit Slots take place in the same overlapping time (FR-012, BR-011).==
3. ==The Centre Director selects the Staff training type. The system sets the audience to Staff only and does not allow it to be changed (FR-009, BR-012).==
4. ==The Centre Director changes the event date or time, for example extending 09:00–11:00 to 09:00–12:00, or 01/01–03/01 to 01/01–04/01. The system checks the affected Slots again for the new period and handles them as in steps 2 and 3 of the main flow. Slots cancelled earlier stay Canceled (FR-011, FR-012, BR-011, BR-016).==

### Functional Flow - Exceptions

1. ==A required field is missing or the user has no permission to create the selected type. The system does not save and shows an error (VAL-002).==

### Business Rules

| BR ID | Rule |
|---|---|
| BR-008 | ==Event types are Event, PTC, Learning journey, Staff training and Other. Teachers can create Event, Learning journey and Other. Centre Directors and Centre Admins can create all event types for their own centre.== |
| BR-009 | ==Before saving an event, the user must select the audience: "Staff only" or "Staff and parents".== |
| BR-010 | ==Users can edit all fields of an event until the event date.== |
| BR-011 | ==When an event is created or its date or time is edited, the centre's available visit Slots whose time falls within the event time are affected Slots. Pending approve and Canceled Slots are not included. On save, the system asks "Do you want to keep these visit slots?". Yes keeps the Slots unchanged; No changes the Slots to Canceled.== |
| BR-012 | ==Staff training (internal training) is an event type for staff only. The audience is always Staff only and cannot be changed. Teachers cannot create this type (BR-008).== |
| BR-013 | ==Users can create events on Public holidays and events that overlap other events. When HQ Admin saves a Public holiday, existing events on that day stay unchanged, are not cancelled and are not moved; the Public holiday create and edit screen only lists these events for HQ Admin's information (Public holiday list document). Visit Slots on that day are kept or cancelled according to HQ Admin's choice when the Public holiday is saved.== |
| BR-014 | ==When an event is created, the creator is also the person in charge of the event. The creator can choose another staff member as the person in charge.== |

### Validation Rules

| VAL ID | Condition | System Response |
|---|---|---|
| VAL-002 | ==Type, title, date and time, centre, audience or person in charge is missing. The end date and time is not after the start date and time. The user has no permission for the selected event type.== | ==Not saved. An error is shown under the field to fix.== |

### UI References

| Screen ID / Version | Reference / Link |
|---|---|
| BBA-156: UI-US-004-01 - ==Create / edit event== |  |

### UI Components / Field Specification

| Field / Component | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| ==Type== | ==Single select== | ==Yes== | — | BR-008;VAL-002 | ==Event, PTC, Learning journey, Staff training, Other; only the types the user can create are shown.== |
| ==Title== | ==Text== | ==Yes== | ==Empty== | VAL-002 | — |
| ==Date and time== | ==Start / end date and time== | ==Yes== | — | VAL-002;BR-011 | ==The end date and time is after the start date and time. Changing the date or time recalculates the list of affected Slots.== |
| ==Brand== | ==Select== | — | — | FR-009 | ==Brand of the event.== |
| ==Centre== | ==Select== | ==Yes== | ==Centre being viewed== | VAL-002 | ==Centres in the user's scope.== |
| ==Audience== | ==Single select== | ==Yes== | — | BR-009;BR-012;VAL-002 | ==Staff only / Staff and parents. For Staff training, fixed to Staff only.== |
| ==Person in charge== | ==Select== | ==Yes== | ==Creator== | BR-014;VAL-002 | ==The creator can choose another staff member.== |
| ==Description== | ==Multi-line text== | ==No== | ==Empty== | — | — |
| ==Affected Slots== | ==List== | — | ==Hidden when there are no Slots== | FR-011;BR-011 | ==Shows the date, time, visit type, host and status of each Slot, sorted by time.== |
| ==Keep Slots message== | ==Dialog, Yes / No buttons== | — | — | FR-012;BR-011 | =="Do you want to keep these visit slots?" Shown when saving an event with affected Slots.== |

### Data and Audit

| ID | Requirement |
|---|---|
| DATA-004 | ==Store the event type, title, date and time, brand, centre, audience, person in charge, description and status. Store the user and time of each create and edit action. Record the keep or cancel Slot choice when saving the event, the list of cancelled Slots, the user who chose and the time. For each Slot cancelled because of an event, store the event that caused the cancellation.== |

### Acceptance Criteria

| AC ID | Given | When | Then | Related Rules |
|---|---|---|---|---|
| AC-012 | ==Centre Director of centre A.== | ==Create an Event on 20/1 for centre A, audience Staff and parents.== | ==The event is saved and shown on the centre A calendar on 20/1.== | FR-009;BR-008;BR-009;DATA-004 |
| AC-013 | ==Teacher of centre A.== | ==Open the type list when creating an event.== | ==The list contains only Event, Learning journey and Other.== | BR-008;VAL-002 |
| AC-014 | ==The event on 20/1 has passed.== | ==Open the event to edit the title.== | ==The title cannot be edited.== | FR-010;BR-010 |
| AC-015 | ==Centre A has no visit Slots overlapping 09:00–11:00 on 20/1.== | ==Create an Event on 20/1 from 09:00 to 11:00 for centre A and save.== | ==The system shows no affected Slot list, does not ask to keep Slots and saves the event.== | FR-011;BR-011 |
| AC-016 | ==Centre A has 2 Available visit Slots on 20/1 at 09:30–10:00 and 10:30–11:30.== | ==Create an Event on 20/1 from 09:00 to 11:00 for centre A.== | ==The list shows 2 affected Slots. On save, the system shows "Do you want to keep these visit slots?".== | FR-011;FR-012;BR-011 |
| AC-017 | ==Centre A has Available visit Slots on 20/1 at 08:00–09:00, 11:00–11:30 and 14:00–14:30.== | ==Create an Event on 20/1 from 09:00 to 11:00 for centre A.== | ==No Slot is in the affected Slot list; the system does not ask to keep Slots.== | FR-011;BR-011 |
| AC-018 | ==As in AC-016.== | ==Choose No.== | ==The event is saved; the 2 Slots change to Canceled.== | FR-012;BR-011;DATA-004 |
| AC-019 | ==As in AC-016.== | ==Choose Yes.== | ==The event is saved; the 2 Slots stay Available; the calendar on 20/1 shows both the event and the 2 Slots.== | FR-012;BR-011 |
| AC-020 | ==Centre Director of centre A.== | ==Create a Staff training event on 22/1.== | ==The audience is Staff only and cannot be changed; the event is shown on the calendar in the Staff training colour.== | FR-009;BR-012 |
| AC-021 | ==Teacher of centre A.== | ==Open the type list when creating an event.== | ==The Staff training type is not in the list.== | BR-008;BR-012 |
| AC-022 | ==An Event on 20/1 from 09:00 to 11:00 at centre A; centre A has 1 Available visit Slot on 22/1 at 10:00–10:30.== | ==Change the Event date to 22/1, keep the time, and save.== | ==The list shows 1 affected Slot on 22/1; on save, the system shows "Do you want to keep these visit slots?".== | FR-011;FR-012;BR-011 |
| AC-023 | ==An Event on 20/1 from 09:00 to 10:00 at centre A; centre A has 1 Available visit Slot on 20/1 at 10:30–11:00.== | ==Change the Event end time to 11:00 and save.== | ==The list shows the 10:30–11:00 Slot; on save, the system shows "Do you want to keep these visit slots?".== | FR-011;FR-012;BR-011 |
| AC-024 | ==Centre A has 1 Pending approve visit Slot on 20/1 at 09:30–10:00.== | ==Create an Event on 20/1 from 09:00 to 11:00 for centre A.== | ==The Pending approve Slot is not in the affected Slot list.== | BR-011 |
| AC-025 | ==Event A from 01/01 08:00 to 03/01 17:00 at centre A has cancelled 1 Slot on 02/01 (No was chosen). Centre A has 1 Available visit Slot on 04/01 at 09:00–09:30.== | ==Change A to 01/01 08:00 to 04/01 17:00 and save.== | ==The affected Slot list shows the Slot on 04/01; on save, the system shows "Do you want to keep these visit slots?". The Slot on 02/01 stays Canceled and is not in the list.== | FR-011;FR-012;BR-011;BR-016 |
| AC-026 | ==Centre A has a Public holiday on 25/12 and an Event "Christmas party" on 25/12 from 09:00 to 11:00.== | ==Create another Event on 25/12 from 10:00 to 12:00 for centre A and save.== | ==The event is saved; the calendar on 25/12 shows the Public holiday and both Events.== | BR-013 |
| AC-027 | ==Centre A has a Learning journey from 19/12 to 21/12.== | ==HQ Admin creates a Public holiday on 20/12 for centre A's country and saves.== | ==The Learning journey stays from 19/12 to 21/12 and does not change to Cancelled.== | BR-013 |
| AC-028 | ==The Centre Director creates an Event for centre A.== | ==Open the Person in charge field, select staff member B and save.== | ==By default the person in charge is the Centre Director; after saving, the person in charge is staff member B.== | BR-014;DATA-004 |

## 6.5 BBA-156: US-005 - Cancel events

### User Story

==As a Centre Director, I want to cancel an event that will no longer take place and record the reason, so that the centre's schedule is always correct.==

### Functional Requirements

| FR ID | Functional Requirements |
|---|---|
| FR-013 | ==The system shall allow cancelling an event with a reason.== |

### Functional Flow - Main

1. ==The Centre Director opens the event and selects cancel event (FR-013).==
2. ==The Centre Director enters a reason and confirms. The system changes the status to Cancelled and keeps the event in the history (FR-013, BR-015).==

### Functional Flow - Alternative

1. ==The event has cancelled visit Slots earlier. When the event is cancelled, these Slots stay Canceled (FR-013, BR-016).==

### Functional Flow - Exceptions

1. ==The user cancels the event without entering a reason. The system does not save and shows an error (VAL-003).==

### Business Rules

| BR ID | Rule |
|---|---|
| BR-015 | ==A reason is required to cancel an event. A cancelled event changes to Cancelled and is still stored.== |
| BR-016 | ==Visit Slots changed to Canceled because of an event are not restored, even when the event date or time changes or the event is cancelled.== |

### Validation Rules

| VAL ID | Condition | System Response |
|---|---|---|
| VAL-003 | ==The user cancels an event without entering a reason.== | ==Not saved. An error is shown under the reason field.== |

### UI References

| Screen ID / Version | Reference / Link |
|---|---|
| BBA-156: UI-US-005-01 - ==Cancel event== |  |

### UI Components / Field Specification

| Field / Component | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| ==Cancel event== | ==Button + reason== | ==Reason required== | — | VAL-003 | ==Cancels the event and changes its status to Cancelled.== |

### Data and Audit

| ID | Requirement |
|---|---|
| DATA-005 | ==Store the Cancelled status, cancellation reason, the user who cancelled and the cancellation time of the event.== |

### Acceptance Criteria

| AC ID | Given | When | Then | Related Rules |
|---|---|---|---|---|
| AC-029 | ==An event on 20/1 at centre A.== | ==Cancel without a reason, then cancel with a reason.== | ==Without a reason, the system shows an error and keeps the event status. With a reason, the system changes the event to Cancelled.== | FR-013;BR-015;VAL-003;DATA-005 |
| AC-030 | ==As in AC-025, event A has cancelled the Slot on 02/01.== | ==Cancel event A with a reason.== | ==The event changes to Cancelled; the Slot on 02/01 stays Canceled and the system shows no restore option.== | FR-013;BR-016 |

## 6.6 BBA-156: US-006 - Export events

### User Story

==As a Centre Director, I want to export the events in the filtered date range, so that I can send the event schedule to staff.==

### Functional Requirements

| FR ID | Functional Requirements |
|---|---|
| FR-014 | ==The system shall allow exporting events by the current filters.== |

### Functional Flow - Main

1. ==The Centre Director filters the Event List by centre and date range, then selects Export (FR-014).==
2. ==The system exports a file with the events that match the current filters (FR-014, BR-017).==

### Functional Flow - Alternative

1. ==No events match the filters. The system exports a file with no data rows (FR-014).==

### Functional Flow - Exceptions

1. ==None.==

### Business Rules

| BR ID | Rule |
|---|---|
| BR-017 | ==The exported file contains only events of the centres in the user's scope that match the current filters in the Event List.== |

### UI References

| Screen ID / Version | Reference / Link |
|---|---|
| BBA-156: UI-US-006-01 - ==Export events== |  |

### UI Components / Field Specification

| Field / Component | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| ==Export== | ==Button== | — | — | FR-014 | ==Exports the events in the filtered date range.== |

### Data and Audit

| ID | Requirement |
|---|---|
| DATA-006 | ==Export only reads event data: type, title, date and time, brand, centre, audience, person in charge, description, status.== |

### Acceptance Criteria

| AC ID | Given | When | Then | Related Rules |
|---|---|---|---|---|
| AC-031 | ==Centre A's Event List is filtered to January and has 3 events.== | ==Select Export.== | ==The exported file contains exactly the 3 January events of centre A.== | FR-014;BR-017;DATA-006 |

# 7. Glossary

| Term | Definition in this FRS |
|---|---|
| Slot | A visit time slot generated by the system from Visit Slot Schedule (BBA-63). |
| Host | The person in charge of a visit, assigned on the Slot and Visit. |
| Open Day | The centre's open house day. |
| Agenda | A list view by day. |
| Operating hours | The period in which the centre accepts bookings. Users can book only within this period. |
| Staff training | ==Internal training; an event type for staff only, with the audience always Staff only (BR-012).== |
| ==Affected Slot== | ==An available visit Slot of the same centre whose time overlaps the time of the event being created or having its date or time edited (BR-011).== |
| ==Event List== | ==A separate screen in Administration to view, create, edit, cancel and export centre events; Visit calendar only shows events.== |
| Public holiday list | The list of national public holidays, configured by country and described in a separate document. |

# 8. Appendix

## 8.1 Calendar item types

| Type | Source | Created by |
|---|---|---|
| Visit (tour, tour + trial) | Visit booking (BBA-158) | Users with the Book Visit permission |
| Trial | Trial session (Phase 2 per SRS CRM) | From Enquiry |
| Open Day | Open Day creation (outside this document) | Users with permission |
| Event, PTC, Learning journey, Other | ==Event List (US-003 to US-006)== | Teacher (Event, Learning journey, Other), Centre Director, Centre Admin |
| Staff training | ==Event List (US-003 to US-006)== | Centre Director, Centre Admin |
| Public holiday | Public holiday list (separate document) | Per the Public holiday list |
| Birthday | Child's date of birth | Shown automatically by the system |

## 8.2 Event types

| Type | Audience | Created by |
|---|---|---|
| ==Event, Learning journey, Other== | ==Staff only or Staff and parents== | ==Teacher, Centre Director, Centre Admin== |
| ==PTC== | ==Staff only or Staff and parents== | ==Centre Director, Centre Admin== |
| ==Staff training== | ==Staff only== | ==Centre Director, Centre Admin== |
