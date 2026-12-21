**[FRS] Public Holiday List**

Project: Busy Bees Asia CRM / SMS     Module: Administration › Public holiday list

Feature: Public holiday list: Create / Edit / Copy to next year / Delete / View (source of public holidays for BBA-156 · 2.4.1.01 Calendar views)

Document ID: FRS_Public_Holiday

Version: 0.1     Status: Pending confirmation     Date: 17/12/2026

Prepared by: Business Analysis     Approved by: Hai Nguyen     Sign-off: BBA

# 1. Document Control

| Version | Date | Author | Change Summary | Approval |
|---|---|---|---|---|
| 0.1 | 17/12/2026 | Business Analysis | Document created based on the internal discussion on 15/12/2026: Holiday configuration separated from the calendar into its own list. | Pending confirmation |

# 2. Objectives and Context

A Public holiday is a national public holiday, managed by HQ Admin in a separate list and applied to one or more countries. The list is the source of public holidays on the Visit calendar (FRS-S6-06) and of the days excluded from Slots when Visit Slot Schedule has Exclude public holidays turned on (BBA-63). ==When a Public holiday is saved, HQ Admin chooses to keep or cancel the visit Slots on those days; events stay unchanged.== Days off specific to a brand or centre (for example 20/11) are created as events on the calendar and are not set up here.

# 3. Scope

| In Scope | Out of Scope |
|---|---|
| View the list, details and creation history of Public holidays; filter by year and country. Create, edit and delete Public holidays that apply to one or more countries. Copy Public holidays to the next year and edit the dates before saving. Show visit Slots and events on the same dates when creating, editing or copying a Public holiday; ==on save, choose to keep or cancel those Slots; canceling a Slot also cancels the Visits booked on it; events stay unchanged.== | Showing Public holidays on the Visit calendar (FRS-S6-06). Visit Slot Schedule configuration and the Exclude public holidays option (BBA-63). Manual Slot cancellation (BBA-65). Creating, editing and canceling centre events, including days off specific to a brand or centre (FRS-S6-06). Brand-level and Centre-level days off. Exporting the list. Public holidays repeating automatically every year. Notifications to the creators of canceled visit Slots and to the people who booked canceled visits. Importing Public holidays from Excel. Showing Public holidays on the Parents App. |

## Related Items

| Item ID / Feature | Requirement Name | Relation to the Public holiday list |
|---|---|---|
| BBA-156 · 2.4.1.01 | Calendar views (Day/Week/Month/Agenda) | The calendar shows public holidays taken from this list. |
| BBA-63 · 2.8.2.01 | Slot schedules (Visit slot setting) – CRUD | A Schedule with Exclude public holidays turned on does not generate Slots on Public holiday dates (BR-004 of BBA-63); with it turned off, Slots are generated as usual. ==Slots already generated within the Public holiday period are kept or canceled according to the user's choice when the Public holiday is saved.== |
| BBA-65 · 2.8.2.03 | Cancel a generated slot | Slot statuses Pending approve, Canceled. |

# 4. Actors, Roles and Access

| Actor | Scope | Permissions / Responsibilities |
|---|---|---|
| HQ Admin | All countries. | View, create, edit, copy and delete Public holidays. |
| Centre Director, Centre Admin | Own centre. | View the Public holidays of the country that contains their centre. |
| Users with calendar view access | Assigned centres. | View the Public holidays of the countries that contain the centres in scope. |
| System | Public holiday list, visit Slots, events, calendar. | Validate data; find Slots and events on the same dates; ==cancel Slots and the Visits booked on them when the user chooses not to keep the Slots;== record history. |

# 5. Feature Overview and Breakdown

| **Module** | **Feature** | **Description** | **User Story** |
|---|---|---|---|
| **Public holiday** | View the list | List, filters, details, history. | US-001 |
| Public holiday | Create and edit Public holidays | Enter details and the applicable countries; ==warn about overlapping dates; keep or cancel affected Slots;== show events on the same dates. | US-002 |
| Public holiday | Copy to next year | Select Public holidays, preview and edit next year's dates, save. | US-003 |
| Public holiday | Delete Public holidays | Delete a Public holiday that has not started, with confirmation. | US-004 |

# 6. Functional Requirements by User Story

## 6.1 Public holiday: US-001 - View the Public holiday list

### User Story

As an HQ Admin or Centre Director, I want to view the list of Public holidays by year and country, so that I know which centres are closed on which days.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-001 | The system shall display the list of Public holidays with: name, start date, end date, number of days, applicable countries, and the user and time of the last update. |
| FR-002 | The system shall allow filtering by year and country and searching by name. |
| FR-003 | The system shall allow opening the details of a Public holiday, including the applicable countries and the change history. |

### Functional Flow - Main

1\. The user opens Administration › Public holiday list. The system shows the Public holidays of the current year within the user's scope, sorted by start date ascending (FR-001, BR-001).

2\. The user selects filters or enters a name. The system reloads the list according to the filters (FR-002, BR-002).

3\. The user selects a Public holiday. The system opens the details: Public holiday information, applicable countries, change history (FR-003, DATA-001).

### Functional Flow - Alternative

1\. Filter by one country. The system shows every Public holiday that has that country in its list of applicable countries (FR-002, BR-002).

2\. A Centre Director or Centre Admin opens the list. The system shows only the Public holidays of the country that contains their centre, without the Create, Edit, Delete and Copy to next year buttons (BR-001, BR-003).

### Functional Flow - Exceptions

1\. No Public holiday matches the filters. The system shows an empty list with a message (VAL-001).

### Business Rules

| BR ID | Rule |
|---|---|
| BR-001 | HQ Admin views all Public holidays. Centre Directors, Centre Admins and users with calendar view access only view the Public holidays of the countries that contain the centres in their scope. |
| BR-002 | Public holidays are configured only at Country level. A Public holiday applies to one or more countries and to every centre in those countries. There are no Brand-level or Centre-level Public holidays; days off specific to a brand or centre are created as events on the calendar (FRS-S6-06). |

### Validation Rules

| VAL ID | Condition | System Response |
|---|---|---|
| VAL-001 | No Public holiday matches the filters. | Show "No Public holidays match the filters." |

### UI References

| Screen ID / Version | Reference / Link |
|---|---|
| Public holiday: UI-US-001-01 - Public holiday list |  |

### UI Components / Field Specification

| Field / Component | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Year | Single select | — | Current year | FR-002 | Filters Public holidays with dates in the year. |
| Country | Multi-select | — | All in scope | BR-001, BR-002 | Filters Public holidays that apply to the selected countries. |
| Search by name | Search box | — | Empty | FR-002 | Partial match, case-insensitive. |
| Public holiday table | Table | — | Sorted by start date ascending | FR-001 | Columns: Select, Name, Start date, End date, Days, Applicable countries, Last updated, Actions. |
| Actions | Button | — | By permission | BR-003 | View; Edit and Delete only for HQ Admin. |
| Create / Copy to next year | Button | — | Shown only to HQ Admin | BR-003 | Opens US-002, US-003. |

### Data and Audit

| ID | Requirement |
|---|---|
| DATA-001 | Read the Public holiday: name, list of applicable countries, start date, end date, note, creator, last updater, time; change history. |

### Acceptance Criteria

| AC ID | Given | When | Then | Linked Rule |
|---|---|---|---|---|
| AC-001 | "New Year's Day" on 01/1 applies to Singapore and Malaysia, "National Day" on 09/8 applies to Singapore, and "Merdeka Day" on 31/8 applies to Malaysia. | Filter Country = Singapore. | The list shows New Year's Day and National Day with all columns; Merdeka Day is not shown. | FR-001, FR-002, BR-002 |
| AC-002 | As in AC-001. Centre Director of centre Small Wonder Tampines (Singapore). | Open the list. | Sees New Year's Day and National Day; does not see Merdeka Day; there are no Create, Edit, Delete or Copy to next year buttons. | BR-001, BR-003 |
| AC-003 | No Public holiday has a name containing "abc". | Search for the name "abc". | The list is empty and shows "No Public holidays match the filters." | VAL-001 |
| AC-004 | A Public holiday has been renamed twice. | Open the details. | The history shows the 2 edits with old value, new value, editor and time. | FR-003, DATA-001 |

## 6.2 Public holiday: US-002 - Create and edit Public holidays

### User Story

As an HQ Admin, I want to create and edit Public holidays for one or more countries, so that the calendar and visit Slot generation use the correct public holidays.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-004 | The system shall allow creating a Public holiday with a name, applicable countries, start date, end date and note. |
| FR-005 | The system shall allow editing a Public holiday. |
| FR-006 | When a Public holiday is created, or its dates or applicable countries are edited, the system shall show the list of affected visit Slots and the list of events on the same dates before saving. |
| FR-007 | ==The system shall let the user choose to keep or cancel the affected visit Slots when the Public holiday is saved.== |

### Functional Flow - Main

1\. The user selects Create, enters a name and selects one or more countries, the start date, end date and note (FR-004, BR-002, BR-003).

2\. The system checks the required fields and dates (VAL-002 to VAL-004). If another Public holiday exists in the same date range and country, the system shows a warning (BR-004).

3\. The system finds the affected visit Slots and the events on the same dates. If there are any, it shows two lists: ==Slots (centre, date and time, visit type, host, status), and== events (centre, event, type, date and time, creator) with the line "The events below fall on the Public holiday and will stay unchanged."; if there are none, nothing is shown (FR-006, BR-006, BR-009).

4\. ==The user saves. If there are affected Slots, the system shows the message "Do you want to keep these visit slots?" The system saves the Public holiday, keeps or cancels the affected Slots according to the user's choice, keeps the events on the same dates unchanged,== records history and shows the Public holiday on the calendar of the centres in the applicable countries (FR-007, BR-006, BR-007, BR-009, DATA-002).

### Functional Flow - Alternative

1\. Edit a Public holiday that has not started. The user opens the Public holiday and edits the fields to change. If the dates or applicable countries change, the system checks Slots and events again as in steps 3 and 4 (FR-005, FR-006, BR-009). Slots canceled earlier stay canceled (BR-008).

2\. Edit a Public holiday that has started or ended. The system locks the date and applicable country fields; only the name and note can be edited (FR-005, BR-005).

3\. Another Public holiday exists in the same date range with at least one country in common. The system shows a warning with the name of that Public holiday; the user can still save (BR-004).

4\. A multi-day event only partly overlaps the Public holiday. The event is included in the list of events on the same dates and stays unchanged on save (BR-009).
5\. ==The user chooses not to keep the Slots. The system changes the affected Slots to Canceled, changes the Visits booked on those Slots to Cancelled and saves the Public holiday (FR-007, BR-006).==
6\. ==The user chooses to keep the Slots. The system keeps the affected Slots and the Visits booked on them unchanged and saves the Public holiday (FR-007, BR-006).==

### Functional Flow - Exceptions

1\. A required field is missing or a date is invalid. The system does not save and shows the error at the field (VAL-002 to VAL-004).

### Business Rules

| BR ID | Rule |
|---|---|
| BR-003 | Only HQ Admin can create, edit, copy and delete Public holidays. Centre Directors, Centre Admins and other users only view Public holidays under BR-001. |
| BR-004 | When creating or editing, if another Public holiday exists in the same date range with at least one country in common, the system shows a warning with the name of that Public holiday. The user can still save. |
| BR-005 | A Public holiday that has not started can be fully edited; one that has started or ended can only have its name and note edited. |
| BR-006 | Affected Slots are Available or Booked visit Slots of the centres in the applicable countries (BR-002) with dates within the Public holiday period (Pending approve and Canceled Slots are not included). ==When a Public holiday with affected Slots is saved, the system asks "Do you want to keep these visit slots?" Yes keeps the Slots and booked Visits unchanged; No changes the Slots to Canceled, and Visits booked on canceled Booked Slots change to Cancelled.== No notifications are sent to Slot creators or to people who booked visits in this phase. |
| BR-007 | The Public holiday is shown on the calendar of the centres in the applicable countries. A Visit Slot Schedule with Exclude public holidays turned on does not generate Slots on Public holiday dates; a Schedule with Exclude public holidays turned off generates Slots as usual, including on Public holiday dates (BBA-63). When the Public holiday is saved, ==Slots already generated within the Public holiday period are kept or canceled under BR-006,== regardless of the Exclude public holidays option. |
| BR-008 | Slots and Visits canceled because of a Public holiday are not restored, even when the Public holiday dates or applicable countries change or the Public holiday is deleted. |
| BR-009 | When a Public holiday is created, or its dates or countries are edited, the system lists the events that fall within that Public holiday period so that HQ Admin is aware of them. Saving the Public holiday does not change events: they are not canceled and not moved. Users can still create events on Public holiday dates (FRS-S6-06). |

### Validation Rules

| VAL ID | Condition | System Response |
|---|---|---|
| VAL-002 | Name, country or start date is missing. | Do not save. Show "Please enter <field name>." under the missing field. |
| VAL-003 | The end date is before the start date. | Do not save. Show "End date must be on or after Start date." |
| VAL-004 | The start date is before today when creating or editing. | Do not save. Show "A Public holiday cannot be created on or moved to a past date." |

### UI References

| Screen ID / Version | Reference / Link |
|---|---|
| Public holiday: UI-US-002-01 - Create / edit Public holiday | No prototype yet. |

### UI Components / Field Specification

| Field / Component | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Public holiday name | Text, max 100 characters | Yes | Empty | VAL-002, BR-004 | — |
| Country | Multi-select | Yes | User's country | VAL-002, BR-002 | List of countries; select one or more countries. |
| Start date | Date | Yes | — | VAL-002, VAL-004 | Format DD/MM/YYYY. |
| End date | Date | No | Same as Start date; locked until Start date is selected | VAL-003 | — |
| Note | Multi-line text, max 500 characters | No | Empty | — | — |
| Affected Slots | List, read-only | — | Hidden when there are no Slots | FR-006, BR-006 | ==Centre, date and time, visit type, host, status.== |
| ==Keep Slots message== | ==Dialog, Yes / No buttons== | — | — | ==FR-007, BR-006== | =="Do you want to keep these visit slots?" Shown when a Public holiday with affected Slots is saved.== |
| Events on the same dates | List, read-only | — | Hidden when there are no events | FR-006, BR-009 | Centre, event, type, date and time, creator. Line "The events below fall on the Public holiday and will stay unchanged." |

### Data and Audit

| ID | Requirement |
|---|---|
| DATA-002 | Store the Public holiday: name, list of applicable countries, start date, end date, note, creator, editor, time. Record history for each create and edit with old and new values. ==Record the keep or cancel choice, the list of canceled Slots and Visits, the user who chose and the time.== For each Slot or Visit canceled because of a Public holiday, store the Public holiday that caused the cancellation. |

### Acceptance Criteria

| AC ID | Given | When | Then | Linked Rule |
|---|---|---|---|---|
| AC-005 | HQ Admin. There are no visit Slots on 01/1 in Singapore. | Create the Public holiday "New Year's Day" on 01/1 for Singapore and save. | The Public holiday is saved and no affected Slots are shown; the calendar of every Singapore centre shows 01/1 as a Public holiday. | FR-004, BR-002, BR-007, DATA-002 |
| AC-006 | Centre Small Wonder Tampines has 2 Available visit Slots and 1 Booked Slot on 10/4. | HQ Admin creates a Public holiday on 10/4 for Singapore. | ==The list shows 3 affected Slots. On save, the system shows "Do you want to keep these visit slots?"== | FR-006, BR-006 |
| AC-007 | As in AC-006. | ==Save and choose No.== | The Public holiday is saved; the 3 Slots change to Canceled; the Visit booked on the Booked Slot changes to Cancelled. | FR-007, BR-006, DATA-002 |
| AC-008 | ==As in AC-006.== | ==Save and choose Yes.== | ==The Public holiday is saved; the 3 Slots keep their status; the Visit booked on the Booked Slot stays unchanged.== | ==FR-007, BR-006== |
| AC-009 | Centre Small Wonder Tampines has 1 Pending approve Slot on 10/4. | HQ Admin creates a Public holiday on 10/4 for Singapore and saves. | The Slot is not in the affected list and stays Pending approve. | BR-006 |
| AC-010 | A Public holiday on 10/4 for Singapore has canceled 2 Slots on 10/4 at centre Small Wonder Tampines. The centre has 1 Available visit Slot on 11/4. | ==Change the Public holiday to 10/4 to 11/4, save and choose No.== | The affected Slot list shows only the Slot on 11/4; after saving, the Slot on 11/4 changes to Canceled; the 2 Slots on 10/4 stay Canceled. | FR-006, BR-006, BR-008 |
| AC-011 | "New Year's Day" on 01/1 already applies to Singapore and Malaysia. | Create "Tết Dương lịch" on 01/1 for Malaysia and save. | The system shows a warning with the name "New Year's Day"; the new Public holiday is still saved. | BR-004 |
| AC-012 | "New Year's Day" on 01/1 already applies to Singapore. | Create "New Year's Day" on 01/1 for Malaysia and save. | No warning is shown because there is no country in common; the Public holiday is saved. | BR-004 |
| AC-013 | Today is 15/12. A Public holiday on 10/4 next year has not started. | Change the start date to 10/12 and save. | Not saved; the system shows "A Public holiday cannot be created on or moved to a past date." | VAL-004 |
| AC-014 | The Public holiday on 01/1 has passed. | Open Edit. | Start date, end date and applicable countries are locked; name and note can be edited. | FR-005, BR-005 |
| AC-015 | Today is 15/12. | Create a Public holiday starting 10/12. | Not saved; the system shows "A Public holiday cannot be created on or moved to a past date." | VAL-004 |
| AC-016 | A Public holiday on 10/4 applies to Singapore. Schedule A of centre Small Wonder Tampines has Exclude public holidays turned on, Schedule B has it turned off. | The system generates April Slots from both Schedules. | Schedule A has no Slots on 10/4. Schedule B has Slots on 10/4. | BR-007 |
| AC-017 | HQ Admin is creating a Public holiday. | Open End date before selecting Start date; then select Start date 05/1, leave Country empty and save. | End date cannot be selected while there is no Start date; after Start date is selected, End date is 05/1. Not saved; the system shows "Please enter Country." | VAL-002 |
| AC-018 | Centre Small Wonder Tampines has the Event "Year-end concert" on 20/12. | HQ Admin creates a Public holiday on 20/12 for Singapore and saves. | Before saving, the list of events on the same dates shows the Event on 20/12 and the line "The events below fall on the Public holiday and will stay unchanged." After saving, the Event keeps its status, date and time. | FR-006, BR-009 |
| AC-019 | Centre Small Wonder Tampines has a Learning journey from 19/12 to 21/12. | HQ Admin creates a Public holiday on 20/12 for Singapore and saves. | The Learning journey is in the list of events on the same dates; after saving, the Learning journey stays from 19/12 to 21/12. | BR-009 |
| AC-020 | "Chinese New Year" from 17/02 to 18/02 already applies to Singapore. | Create a Public holiday from 18/02 to 19/02 for Singapore and save. | The system shows a warning with the name "Chinese New Year"; the new Public holiday is still saved. | BR-004 |

## 6.3 Public holiday: US-003 - Copy Public holidays to the next year

### User Story

As an HQ Admin, I want to copy existing Public holidays to the next year and edit the dates of those that change every year, so that I do not have to create each Public holiday again.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-008 | The system shall allow selecting one or more Public holidays in the list and copying them to the next year. |
| FR-009 | The system shall show a preview of the Public holidays to be created and allow editing the start date and end date and deselecting each row before saving. |

### Functional Flow - Main

1\. The user filters by year, selects the Public holidays to copy and selects "Copy to next year" (FR-008, BR-010).

2\. The system shows a preview; each row has: name, applicable countries, source dates, new start date, new end date, Valid / Error status, error reason and warning (FR-009, BR-011, BR-012).

3\. The user edits the dates of Public holidays whose dates change every year (for example lunar-calendar Public holidays) and deselects rows that are not needed. The system checks the edited row again (FR-009, BR-012, VAL-006).

4\. The system shows the affected visit Slots and the events on the same dates for the selected valid rows (FR-006, BR-006, BR-009).

5\. ==The user saves. If there are affected Slots, the system asks whether to keep them as in US-002. The system creates Public holidays for the selected valid rows, keeps or cancels the affected Slots according to the choice,== keeps events unchanged, records history and shows the result: number of Public holidays created and number of rows skipped (FR-007, BR-012, DATA-003).

### Functional Flow - Alternative

1\. The user selects Cancel on the preview. The system closes the preview and creates no Public holidays.

2\. The source Public holiday has a start date or end date of 29/02. The matching new date is left empty and the row stays in Error status until the user enters a date (BR-011, VAL-006).

### Functional Flow - Exceptions

1\. No Public holiday is selected. The "Copy to next year" button is disabled (VAL-005).

2\. No valid row is selected. The Save button is disabled (VAL-006).

### Business Rules

| BR ID | Rule |
|---|---|
| BR-010 | Only HQ Admin copies Public holidays and can select any Public holiday, including past ones. |
| BR-011 | A copied Public holiday keeps the name, applicable countries and note of the source Public holiday. The new start date and end date are the same day and month in the following year; 29/02 is left empty. A copied Public holiday is a new Public holiday, independent of the source. |
| BR-012 | Each row is checked as in manual creation (BR-003, BR-005, VAL-002 to VAL-004). A row with another Public holiday in the same date range and country shows a warning under BR-004 but is still valid. Error rows and deselected rows are not created; the selected valid rows are still created. Affected Slots and events on the same dates are handled as in manual creation (BR-006, BR-009). |

### Validation Rules

| VAL ID | Condition | System Response |
|---|---|---|
| VAL-005 | No Public holiday is selected in the list. | Disable the "Copy to next year" button. |
| VAL-006 | The row breaks BR-012 or has no start date; no valid row is selected. | Mark the row as an error with the reason in section 8.1. Disable the Save button when no valid row is selected. |

### UI References

| Screen ID / Version | Reference / Link |
|---|---|
| Public holiday: UI-US-003-01 - Copy to next year |  |

### UI Components / Field Specification

| Field / Component | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Select | Checkbox on each row of the Public holiday table | — | Not selected; shown only to HQ Admin | BR-010 | Select Public holidays to copy. |
| Copy to next year | Button | — | Disabled when no Public holiday is selected | FR-008, VAL-005 | Opens the preview. |
| Preview table | Table | — | All rows selected | FR-009, VAL-006 | Columns: Select, Name, Applicable countries, Source dates, New start date, New end date, Status, Error reason, Warning. |
| New start date / New end date | Date | New start date: Yes | Same day and month next year | BR-011, VAL-006 | Editable on each row; DD/MM/YYYY. |
| Affected Slots and events on the same dates | List, read-only | — | Hidden when there are none | FR-006, BR-006, BR-009 | As in US-002. |
| Save / Cancel | Button | — | Save disabled when no valid row is selected | VAL-006 | Create Public holidays / close without saving. |

### Data and Audit

| ID | Requirement |
|---|---|
| DATA-003 | Record each copy: user, time, number of Public holidays created, number of rows skipped. Each Public holiday created by copying records history as in DATA-002, with the source Public holiday. |

### Acceptance Criteria

| AC ID | Given | When | Then | Linked Rule |
|---|---|---|---|---|
| AC-021 | In 2026, "New Year's Day" on 01/01/2026 and "Christmas Day" on 25/12/2026 apply to Singapore. | HQ Admin selects both and selects "Copy to next year". | The preview has 2 Valid rows with new dates 01/01/2027 and 25/12/2027. | FR-008, FR-009, BR-011 |
| AC-022 | In 2026, "Chinese New Year" from 17/02/2026 to 18/02/2026 applies to Singapore and Malaysia. | Copy to next year, change the new dates to 06/02/2027 to 07/02/2027 and save. | A new Public holiday is created from 06/02/2027 to 07/02/2027 for Singapore and Malaysia; the 2026 Public holiday is unchanged. | FR-009, BR-011, DATA-003 |
| AC-023 | As in AC-021; in 2027, "New Year's Day" on 01/01/2027 already applies to Singapore. | Copy, then save. | The New Year's Day row is still Valid, with a warning that "New Year's Day" 01/01/2027 already exists. The user deselects this row and saves; only Christmas Day 2027 is created; the result shows 1 created, 1 skipped. | BR-012, BR-004, DATA-003 |
| AC-024 | Today is 18/12/2026. The Public holiday "National Day" on 09/08/2026 for Singapore has passed. | HQ Admin selects this Public holiday and selects "Copy to next year". | The Public holiday can be selected; the preview has 1 Valid row with the new date 09/08/2027. | FR-008, BR-010, BR-011 |
| AC-025 | The source Public holiday starts on 29/02/2028. | Copy to next year. | The new start date is empty; the row shows the error "Missing Start date" until the user enters a date. | BR-011, VAL-006 |
| AC-026 | As in AC-021, the preview has the Christmas Day 25/12/2027 row. | Change the new end date of this row to 24/12/2027. | The row changes to Error with the reason "End date before Start date"; the row is not created on save. | VAL-003, VAL-006 |
| AC-027 | As in AC-021; centre Small Wonder Tampines has 1 Available Slot and 1 Event on 25/12/2027. | ==Copy, then save and choose not to keep the Slots.== | The preview shows the Slot on 25/12/2027 as affected and the Event on 25/12/2027 on the same date; after saving, the Slot changes to Canceled and the Event stays unchanged. | BR-012, BR-006, BR-009 |
| AC-028 | HQ Admin opens the list without selecting any Public holiday. | Look at the "Copy to next year" button. | The button is disabled; selecting 1 Public holiday enables it. | FR-008, VAL-005 |

## 6.4 Public holiday: US-004 - Delete Public holidays

### User Story

As an HQ Admin, I want to delete a Public holiday created by mistake before its date, so that the calendar does not show a wrong day off.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-010 | The system shall allow deleting a Public holiday after the user confirms. |

### Functional Flow - Main

1\. The user selects Delete on a Public holiday that has not started. The system shows "Are you sure you want to delete the Public holiday <name>?" (FR-010, BR-013).

2\. The user confirms. The system deletes the Public holiday from the list and from the calendar of the centres in the applicable countries and records history. Slots canceled because of the Public holiday stay canceled (BR-013, BR-014, DATA-004).

### Functional Flow - Alternative

1\. The user selects Cancel in the confirmation dialog. The system closes the dialog without deleting.

### Functional Flow - Exceptions

1\. The Public holiday has started or ended. The system does not show the Delete button (VAL-007).

### Business Rules

| BR ID | Rule |
|---|---|
| BR-013 | A Public holiday can only be deleted when its start date is after today. Delete permission follows BR-003. A deleted Public holiday no longer appears in the list or on the calendar but remains in the history. |
| BR-014 | When a Public holiday is deleted, Slots and Visits canceled because of it stay canceled and are not restored (BR-008). |

### Validation Rules

| VAL ID | Condition | System Response |
|---|---|---|
| VAL-007 | The Public holiday's start date is today or earlier. | Do not show the Delete button. |

### UI References

| Screen ID / Version | Reference / Link |
|---|---|
| Public holiday: UI-US-004-01 - Confirm Public holiday deletion | No prototype yet. |

### UI Components / Field Specification

| Field / Component | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Delete | Button | — | Hidden for Public holidays that have started or ended | BR-013, VAL-007 | Opens the confirmation dialog. |
| Delete confirmation | Dialog, Delete / Cancel buttons | — | — | FR-010 | "Are you sure you want to delete the Public holiday <name>?" |

### Data and Audit

| ID | Requirement |
|---|---|
| DATA-004 | Record the deletion history: Public holiday, user who deleted it, time. |

### Acceptance Criteria

| AC ID | Given | When | Then | Linked Rule |
|---|---|---|---|---|
| AC-029 | The Public holiday on 10/4 has not started. | HQ Admin selects Delete and confirms. | The Public holiday no longer appears in the list or on the calendar; the history records the deletion. | FR-010, BR-013, DATA-004 |
| AC-030 | The Public holiday on 01/1 has passed. | Open the list. | The Public holiday on 01/1 has no Delete button. | BR-013, VAL-007 |
| AC-031 | The Public holiday on 10/4 has changed 2 Slots to Canceled. | Delete the Public holiday on 10/4 and confirm. | The Public holiday is deleted; the dialog shows no restore option; the 2 Slots stay Canceled. | FR-010, BR-014, BR-008 |

# 7. Glossary

| Term | Definition in This FRS |
|---|---|
| Public holiday | A national public holiday, one day or a period (for example New Year's Day, Lunar New Year), set up in the list and applied to one or more countries. Days off specific to a brand or centre are not Public holidays but events (FRS-S6-06). |
| Applicable countries | The countries a Public holiday applies to; every centre in these countries receives the Public holiday (BR-002). |
| Affected Slots | ==An Available or Booked visit Slot of a centre in the applicable countries, with a date within the Public holiday period; it is kept or canceled according to the user's choice when the Public holiday is saved; if it is canceled, the Visit booked on it changes to Cancelled (BR-006).== |
| Events on the same dates | A non-canceled event of a centre in the applicable countries whose date falls within the Public holiday period; it is shown when the Public holiday is created or edited and stays unchanged on save (BR-009). |
| Copy to next year | Create new Public holidays for the following year from the selected Public holidays, with dates editable before saving (BR-011). |

# 8. Appendix

## 8.1 Copy Errors

| Error | Condition |
|---|---|
| Missing Start date | The new start date is empty (for example a source Public holiday on 29/02). |
| Invalid date format | The new start date or new end date is not in DD/MM/YYYY. |
| End date before Start date | Breaks VAL-003. |
| Past date | The new start date is before today. |
