**[FRS] Centre School Schedules**

Project: Busy Bees Asia CRM / SMS     Module: Learning › School schedules

Feature: Centre school schedules: Add / Edit / View / Remove / Restore to default / Update default / Change log

Document ID: FRS_School_Schedules

Version: 0.1     Status: Pending confirmation     Date: 23/12/2026

Prepared by: Business Analysis     Approved by: Hai Nguyen     Sign-off: BBA

# 1. Document Control

| Version | Date | Author | Change Summary | Approval |
|---|---|---|---|---|
| 0.1 | 23/12/2026 | Business Analysis | Document created from an internal task and the Sprint 6 School schedules prototype. | Pending confirmation |

# 2. Objectives and Context

Each centre has its own school days and hours in the week, in the centre's local time. The HQ Admin sets school schedules on the web at the Country, Brand or Centre level. A schedule has one or more blocks: school days in the week, a start time and an end time. A centre uses its own schedule first, then its brand, its country and the default schedule. Every change is recorded in the Change log.

# 3. Scope

| In Scope | Out of Scope |
|---|---|
| **Web:** list of centre school schedules with search and filters; view details; add a schedule at the Country, Brand or Centre level for one, several or All items; edit a schedule; update the default schedule (All other centres); remove a centre's own schedule (Remove); return one or more centres to the default schedule (Restore to default); change history per row (Change log). | Export. Public holidays (Public holiday list). Centre events and centre-specific days off (FRS-S6-06). Class schedules and timetables. Showing school schedules in the Parents App. |

# 4. Actors, Roles and Access

| Actor | Scope | Permissions / Responsibilities |
|---|---|---|
| HQ Admin | All countries, brands, centres. | View, add, edit, Remove, Restore to default schedules; update the default schedule; view the Change log. |
| System | All centres. | Determines the schedule applied to each centre, records the Change log. |

# 5. Feature Overview and Breakdown

| **Module** | **Feature** | **Description** | **User Story** |
|---|---|---|---|
| **School schedules** | View schedules | List of centre schedules, search, filters, details, Change log. | US-001 |
| School schedules | Add a schedule | Choose the applied level, items, school days, start time, end time; add several hour blocks. | US-002 |
| School schedules | Edit a schedule | Edit a centre's schedule; update the default schedule. | US-003 |
| School schedules | Remove, Restore to default | Remove a centre's own schedule; return one or more centres to the default schedule. | US-004 |

# 6. Functional Requirements by User Story

## 6.1 School schedules: US-001 - View school schedules

### User Story

As an HQ Admin, I want to see the schedule applied to each centre, so that I know which days and hours each centre runs and at which level the schedule is set.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-001 | View the list of centre schedules; search and filter the list. |
| FR-002 | View the schedule details of a centre. |
| FR-003 | View the change history of a schedule per row (Change log). |

### Functional Flow - Main

1\. The HQ Admin opens Learning › School schedules. The system shows the All other centres row and the schedule applied to each centre (FR-001, BR-001, BR-002).
2\. The HQ Admin searches and filters the list by Country, Brand, Centre, school day or applied level (FR-001).
3\. The HQ Admin selects View on a row. The system shows the centre's schedule details (FR-002).

### Functional Flow - Alternative

1\. The HQ Admin selects Change log on a row or View history in the details. The system shows the changes of that row (FR-003, BR-003).

### Functional Flow - Exceptions

1\. No schedule matches the search or filters. The system shows an empty list (VAL-001).

### Business Rules

| BR ID | Rule |
|---|---|
| BR-001 | A centre uses the schedule of the nearest level that has one, in this order: Centre → Brand → Country → default schedule. The centre's Set at is that level. |
| BR-002 | The list has one row per block of the schedule applied to a centre: Centre, Country, Brand, School days, Start time, End time, Set at, Set by. The All other centres row shows the default schedule. |
| BR-003 | Each add, edit, Remove, Restore to default of a centre's schedule and each update of the default schedule is recorded in the Change log: When, Activity, From, To, Note, By. The Change log is view-only and cannot be edited or deleted. |

### Validation Rules

| VAL ID | Condition | System Response |
|---|---|---|
| VAL-001 | No schedule matches the search or filters. | Show an empty list with the message “No schedules found.” |

### UI References

| Screen ID / Version | Reference / Link |
|---|---|
| School schedules: UI-US-001-01 - Centre schedules |  |

### UI Components / Field Specification

| Field / Component | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Search | Search box | — | Empty | FR-001 | Searches by centre, value, level or set by. |
| Country / Brand / Centre / School days / Level filters | Select | — | All countries; All brands; All centres; All days; All levels | FR-001 | Filters the list. School days: Mon … Sun. Level: Default, Country, Brand, Centre. |
| Schedule table | Table | — | All other centres row on top | BR-002 | Columns: Select, Centre, Country, Brand, School days, Start time, End time, Set at, Set by, Actions. The total number of rows is shown above the table. |
| All other centres | Default row | — | Mon – Fri, 07:00 – 17:00, Set at Default, Set by System | BR-001 | Has Update (US-003) and Change log buttons. |
| Row menu | Menu | — | — | FR-002 | View, Edit, Remove, Restore to default. |
| Schedule details | Details dialog | — | — | FR-002 | Country, Brand, Centre, school days and hours of each block, Set at, Set by, Updated at; Close, View history, Edit buttons. |
| Change log | Button on the row; View history in the details | — | — | FR-003; BR-003 | List of the row's changes, newest first. With no changes, shows “No changes found.” |

### Data and Audit

| ID | Requirement |
|---|---|
| DATA-001 | Reads schedules by applied level and item (country, brand, centre) and the default schedule: blocks (school days, start time, end time), set by, updated at; Change log per BR-003. |

### Acceptance Criteria

| AC ID | Given | When | Then | Linked Rule |
|---|---|---|---|---|
| AC-001 | Default schedule Mon – Fri 07:00 – 17:00. Small Wonder Tampines has a Centre-level schedule Mon – Fri 08:00 – 17:00; Agape Little Uni has no own schedule. | The HQ Admin opens School schedules. | The All other centres row shows Mon – Fri, 07:00, 17:00, Default, System; Small Wonder Tampines shows 08:00, 17:00, Centre, HQ Admin; Agape Little Uni shows 07:00, 17:00, Default. | FR-001; BR-001; BR-002 |
| AC-002 | Small Wonder Bukit Timah has a Centre-level schedule with two blocks: Mon – Fri 07:30 – 18:30 and Sat 08:00 – 12:00. | The HQ Admin opens School schedules. | Small Wonder Bukit Timah has two rows: Mon – Fri 07:30 – 18:30 and Sat 08:00 – 12:00. | BR-002 |
| AC-003 | Small Wonder Tampines has a Centre-level schedule and Small Wonder Kuala Lumpur a Country-level schedule. | The HQ Admin filters Level = Centre. | The list shows only rows with Set at Centre. | FR-001 |
| AC-004 | Small Wonder Tampines has a Centre-level schedule set by the HQ Admin. | The HQ Admin selects View on the Small Wonder Tampines row. | The details show Singapore, Small Wonder, Small Wonder Tampines, Mon – Fri · 08:00 – 17:00, Set at Centre, Set by HQ Admin, Updated at; Close, View history, Edit buttons. | FR-002 |
| AC-005 | The Small Wonder Tampines schedule has changed 2 times. | The HQ Admin selects Change log on the Small Wonder Tampines row. | 2 rows are shown, newest first; there are no edit or delete buttons. | FR-003; BR-003 |
| AC-006 | No centre name contains “abc”. | The HQ Admin searches “abc”. | The list is empty and shows “No schedules found.” | VAL-001 |

## 6.2 School schedules: US-002 - Add a school schedule

### User Story

As an HQ Admin, I want to add a school schedule for a whole country, for each brand or for each centre, so that each centre has the correct school days and hours.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-004 | Add a schedule at the Country, Brand or Centre level for one, several or All items of that level. |
| FR-005 | Add and remove hour blocks in a schedule. |
| FR-006 | Preview the affected centres (See impact) when adding a schedule at the Country or Brand level. |

### Functional Flow - Main

1\. The HQ Admin selects Add schedule (FR-004).
2\. The HQ Admin chooses the applied level (Country, Brand or Centre), selects one or more items or turns on All (FR-004, BR-004).
3\. The HQ Admin chooses the school days, start time, end time and selects Save. The system saves the schedule and records the Change log (FR-004, BR-005, BR-003).

### Functional Flow - Alternative

1\. The HQ Admin selects Add hours to add an hour block, or Remove hours to remove a block (FR-005).
2\. For the Country or Brand level, the HQ Admin selects See impact before saving. The system shows the centres whose schedule will change (FR-006).

### Functional Flow - Exceptions

1\. The applied level, items, school days, start time or end time is missing, or the end time is not later than the start time. The system does not save and shows an error (VAL-002, VAL-003).

### Business Rules

| BR ID | Rule |
|---|---|
| BR-004 | A schedule is saved by Apply To: one level (Country, Brand or Centre) and one, several or All items of that level. All applies to every item of that level, including items created after saving. |
| BR-005 | Adding a schedule for an item that already has a schedule at the same level replaces the old schedule. |

### Validation Rules

| VAL ID | Condition | System Response |
|---|---|---|
| VAL-002 | No applied level chosen; no item selected and All is off. | Not saved. Shown under the field: “Choose where to apply.”; “Choose at least one item.” |
| VAL-003 | An hour block has no school day, is missing the start time or end time, or the end time is not later than the start time. | Not saved. Shown under the hour block: “Select at least one school day.”; “Enter a start time and an end time.”; “End time must be later than start time.” |

### UI References

| Screen ID / Version | Reference / Link |
|---|---|
| School schedules: UI-US-002-01 - Add schedule |  |

### UI Components / Field Specification

| Field / Component | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Apply To – level | Select | Yes | Empty | VAL-002; BR-004 | Country, Brand or Centre. Changing the level changes the item list. |
| All | Switch | — | Off | BR-004 | When on, applies to every item of the chosen level; items cannot be selected. |
| Apply To – items | Multi-select with search | Yes when All is off | Empty | VAL-002; BR-005 | List of countries, brands or centres of the chosen level. |
| School days | Multi-select buttons: Mon, Tue, Wed, Thu, Fri, Sat, Sun | Yes | Mon – Fri | VAL-003 | Chooses the school days of the block. |
| Start time / End time | Time picker | Yes | 07:00 / 17:00 | VAL-003 | Centre local time. |
| Add hours / Remove hours | Button | — | — | FR-005 | Add hours adds a block (School days, Start time, End time); Remove hours removes that block. |
| Note | Text | — | — | BR-001 | “A centre uses its own schedule first, then its brand, its country and the default.” |
| See impact | Button | — | Shown when the level is Country or Brand | FR-006 | Shows the centres whose schedule will change; not saved. |
| Cancel / Save | Button | — | — | FR-004 | Cancel closes the dialog without saving; Save saves the schedule. |

### Data and Audit

| ID | Requirement |
|---|---|
| DATA-002 | Stores the schedule by applied level and item (country, brand, centre) or All: blocks (school days, start time, end time), set by, set at time. Records the Change log per BR-003. |

### Acceptance Criteria

| AC ID | Given | When | Then | Linked Rule |
|---|---|---|---|---|
| AC-007 | Country Malaysia has centre Small Wonder Kuala Lumpur, with no Brand- or Centre-level schedule. | The HQ Admin selects Add schedule, level Country, selects Malaysia, chooses Mon – Fri, 07:30 – 18:00 and Save. | Small Wonder Kuala Lumpur shows Mon – Fri, 07:30, 18:00, Set at Country; the centre's Change log has a change row. | FR-004; BR-001; BR-004; BR-003 |
| AC-008 | Small Wonder Bukit Timah has no Centre-level schedule. | The HQ Admin adds a Centre-level schedule for Small Wonder Bukit Timah: block Mon – Fri 07:30 – 18:30, selects Add hours, block Sat 08:00 – 12:00 and Save. | Small Wonder Bukit Timah has two rows Mon – Fri 07:30 – 18:30 and Sat 08:00 – 12:00, Set at Centre. | FR-004; FR-005; BR-002 |
| AC-009 | Small Wonder Tampines has a Centre-level schedule Mon – Fri 08:00 – 17:00. | The HQ Admin adds a Centre-level schedule for Small Wonder Tampines Mon – Fri 07:00 – 18:00 and Save. | Small Wonder Tampines has one row Mon – Fri 07:00 – 18:00, Set at Centre. | BR-005 |
| AC-010 | Country Singapore has 9 centres, of which Small Wonder Tampines has a Centre-level schedule. | The HQ Admin chooses level Country, selects Singapore, enters a schedule and selects See impact. | 8 centres whose schedule will change are shown, without Small Wonder Tampines; nothing is saved. | FR-006; BR-001 |
| AC-011 | The HQ Admin opens Add schedule. | Deselects all school days and selects Save. | Not saved; shows “Choose where to apply.”, “Choose at least one item.”, “Select at least one school day.” | VAL-002; VAL-003 |
| AC-012 | The HQ Admin has chosen the level and items. | Enters start time 18:00, end time 08:00 and Save. | Not saved; shows “End time must be later than start time.” | VAL-003 |

## 6.3 School schedules: US-003 - Edit a school schedule

### User Story

As an HQ Admin, I want to edit a centre's schedule and the default schedule, so that school schedules always match reality.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-007 | Edit the school days and hours of the schedule applied to a centre. |
| FR-008 | Update the default schedule (All other centres). |

### Functional Flow - Main

1\. The HQ Admin selects Edit in the row menu or in the details (FR-007).
2\. The HQ Admin edits the school days, start time, end time, adds or removes hour blocks and selects Save. The system saves the centre's schedule at the Centre level and records the Change log (FR-007, BR-006, BR-003).

### Functional Flow - Alternative

1\. The HQ Admin selects Update on the All other centres row, edits the school days and hours and selects Save. The system saves the default schedule and records the Change log (FR-008, BR-007, BR-003).

### Functional Flow - Exceptions

1\. An hour block has no school day, is missing a time, or the end time is not later than the start time. The system does not save and shows an error (VAL-003).

### Business Rules

| BR ID | Rule |
|---|---|
| BR-006 | Edit on a centre row saves that centre's own schedule at the Centre level; Country- and Brand-level schedules do not change. |
| BR-007 | The default schedule applies to centres with no Country-, Brand- or Centre-level schedule. The default schedule cannot be deleted. |

### Validation Rules

| VAL ID | Condition | System Response |
|---|---|---|
| — | Uses VAL-003 (US-002). | — |

### UI References

| Screen ID / Version | Reference / Link |
|---|---|
| School schedules: UI-US-003-01 - Edit schedule |  |
| School schedules: UI-US-003-02 - Update default schedule |  |

### UI Components / Field Specification

| Field / Component | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Edit schedule | Edit dialog | — | Schedule applied to the centre | FR-007; BR-006 | Title is the centre name, subtitle Country · Brand; School days, Start time, End time, Add hours, Cancel, Save. |
| Update default schedule | Edit dialog | — | Default schedule | FR-008; BR-007 | Title All other centres; note “Only centres without a country, brand or centre schedule use these days and hours.”; School days, Start time, End time, Add hours, Cancel, Save. |

### Data and Audit

| ID | Requirement |
|---|---|
| DATA-003 | Stores the edited centre schedule at the Centre level and the default schedule: blocks, changed by, changed at. Records the Change log per BR-003. |

### Acceptance Criteria

| AC ID | Given | When | Then | Linked Rule |
|---|---|---|---|---|
| AC-013 | Small Wonder Tampines has a Centre-level schedule Mon – Fri 08:00 – 17:00. | The HQ Admin selects Edit, changes the end time to 18:00 and Save. | Small Wonder Tampines shows 08:00 – 18:00, Set at Centre; the Change log has a row From Mon – Fri 08:00 – 17:00, To Mon – Fri 08:00 – 18:00. | FR-007; BR-003 |
| AC-014 | Small Wonder Kuala Lumpur follows the Country-level schedule of Malaysia. | The HQ Admin selects Edit on the Small Wonder Kuala Lumpur row, changes the start time to 08:00 and Save. | Small Wonder Kuala Lumpur shows 08:00, Set at Centre; other Malaysia centres do not change. | FR-007; BR-006 |
| AC-015 | Default schedule Mon – Fri 07:00 – 17:00; Small Wonder Tampines has a Centre-level schedule; Agape Little Uni has no own schedule. | The HQ Admin selects Update on the All other centres row, changes the end time to 17:30 and Save. | All other centres and Agape Little Uni show 17:30; Small Wonder Tampines does not change. | FR-008; BR-007 |

## 6.4 School schedules: US-004 - Remove and Restore to default

### User Story

As an HQ Admin, I want to remove a centre's own schedule or return a centre to the default schedule, so that the centre uses the shared schedule again.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-009 | Remove a centre's own schedule so the centre follows the next higher level (Remove). |
| FR-010 | Return one or more centres to the default schedule (Restore to default). |

### Functional Flow - Main

1\. The HQ Admin selects Remove in the menu of a row with Set at Centre and confirms. The system removes the centre's Centre-level schedule and records the Change log (FR-009, BR-008, BR-003).

### Functional Flow - Alternative

1\. The HQ Admin selects Restore to default in the row menu, or selects several rows and then Restore to default, and confirms. The system returns the selected centres to the default schedule and records the Change log (FR-010, BR-009, BR-003).
2\. The HQ Admin selects Cancel in the confirmation dialog. The system makes no change (FR-009, FR-010).

### Functional Flow - Exceptions

1\. None.

### Business Rules

| BR ID | Rule |
|---|---|
| BR-008 | Remove is only available on rows with Set at Centre: the centre drops its own schedule and uses the next nearest level that has one (Brand, Country, then the default schedule). |
| BR-009 | Restore to default is only available on rows with Set at other than Default: the centre uses the default schedule, Set at is Default; applies only to the selected centres. |

### Validation Rules

| VAL ID | Condition | System Response |
|---|---|---|
| — | None. | — |

### UI References

| Screen ID / Version | Reference / Link |
|---|---|
| School schedules: UI-US-004-01 - Remove |  |
| School schedules: UI-US-004-02 - Restore to default |  |

### UI Components / Field Specification

| Field / Component | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Remove | Row menu item + confirmation dialog | — | Shown only when Set at is Centre | FR-009; BR-008 | Confirmation: “Remove this centre setting and use the next applicable level?”, number of centres affected, centre name and schedule; Cancel, Remove buttons. |
| Restore to default | Row menu item; button when several rows are selected + confirmation dialog | — | Shown when Set at is not Default | FR-010; BR-009 | Confirmation: “Use the current default for the selected centres only?”, number of centres affected, list of centres and schedules; Cancel, Restore to default buttons. |
| Row select | Checkbox | — | Only on rows with Set at other than Default | FR-010 | Selecting rows shows the number of selected rows and the Restore to default button. |

### Data and Audit

| ID | Requirement |
|---|---|
| DATA-004 | Remove: deletes the centre's Centre-level schedule record. Restore to default: stores the centre's Restored to default status, changed by, changed at. Records the Change log per BR-003. |

### Acceptance Criteria

| AC ID | Given | When | Then | Linked Rule |
|---|---|---|---|---|
| AC-016 | Malaysia has a Country-level schedule Mon – Fri 07:30 – 18:00; Small Wonder Kuala Lumpur has a Centre-level schedule Mon – Fri 08:00 – 18:00. | The HQ Admin selects Remove on the Small Wonder Kuala Lumpur row and confirms. | Small Wonder Kuala Lumpur shows Mon – Fri 07:30 – 18:00, Set at Country; the Change log has a change row. | FR-009; BR-008; BR-003 |
| AC-017 | Small Wonder Tampines has a Centre-level schedule; Agape Little Uni follows a Brand-level schedule. | The HQ Admin selects both rows, selects Restore to default and confirms. | Both centres show the default schedule, Set at Default. | FR-010; BR-009 |
| AC-018 | Small Wonder Tampines has a Centre-level schedule. | The HQ Admin selects Remove on the Small Wonder Tampines row, then Cancel. | The Small Wonder Tampines schedule does not change. | FR-009 |
| AC-019 | Agape Little Uni has Set at Brand; Odyssey Orchard has Set at Default. | The HQ Admin opens the menu of both rows. | Agape Little Uni has Restore to default but no Remove; Odyssey Orchard has neither Remove nor Restore to default. | BR-008; BR-009 |

# 7. Glossary

| Term | Definition in this FRS |
|---|---|
| School schedule | School days and hours in the week of a centre, in the centre's local time; has one or more blocks. |
| Hour block | A group of school days in the week with one start time and one end time (e.g. Mon – Fri 07:30 – 18:30). |
| Apply To | The applied level (Country, Brand or Centre) and the items of that level when adding a schedule. |
| Set at | The level of the schedule applied to a centre: Centre, Brand, Country or Default. |
| Default schedule | The schedule of the All other centres row, applied to centres with no schedule at any level. |
