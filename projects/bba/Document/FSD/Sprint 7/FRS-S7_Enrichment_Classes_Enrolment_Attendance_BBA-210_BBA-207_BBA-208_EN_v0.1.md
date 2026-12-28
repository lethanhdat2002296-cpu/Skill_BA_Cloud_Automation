**[FRS] Enrichment Classes, Child Enrolment and Attendance (BBA-210, BBA-207, BBA-208)**

Project: Busy Bees Asia CRM / SMS     Module: Learning › Enrichment

Feature: Manage Enrichment classes; enrol children in classes; take Enrichment attendance by session

Document ID: FRS-S7_BBA-210_BBA-207_BBA-208

Version: 0.1     Status: Pending confirmation     Date: 23/12/2026

Prepared by: Business Analysis     Approved by: Hai Nguyen     Sign-off: BBA

# 1. Document Control

| Version | Date | Author | Change Summary | Approval |
|---|---|---|---|---|
| 0.1 | 23/12/2026 | Business Analysis | Initial document for BBA-210, BBA-207 and BBA-208. | HaiNguyen |

# 2. Purpose and Background

The HQ Enrichment team manages the Enrichment classes of each centre by term: schedule, trainer, classroom, capacity and fee item, and enrols children in classes. Enrichment Trainers take attendance for each session of the classes they are in charge of. Enrichment attendance is stored separately and does not count towards centre attendance.

# 3. Scope

| In Scope | Out of Scope |
|---|---|
| **Enrichment classes (BBA-210):** view, search, filter, create, edit, close and delete classes; build the class schedule; prevent classroom clashes; select a fee item; history of each class and general history.<br>**Child enrolment (BBA-207):** add children one at a time, import a list of children, edit and end enrolments; the child’s status in the class.<br>**Attendance (BBA-208):** select a session by month, mark children Present / Absent / On leave one at a time or in bulk, edit attendance, total sessions attended, history. | Accepting children from outside the class for a trial session; scheduling make-up sessions, counting and deducting sessions owed.<br>Showing Enrichment classes on the child record (BBA-67).<br>Calculating fees per child, creating charges by period and sending them to invoicing (BBA-209).<br>Creating fee items and setting prices (BBA-84).<br>Setting up academic years and terms.<br>Moving a single session manually; exporting lists; enrolment from the Parents App; approving enrolment requests. |

# 4. Actors, Roles and Access

| Actor | Scope | Permissions / Responsibilities |
|---|---|---|
| HQ Enrichment team | All Enrichment classes. | View, create, edit, close and delete classes; add, import, edit and end child enrolments; take and edit attendance. |
| HQ Admin | All Enrichment classes. | All permissions of the HQ Enrichment team. |
| Enrichment Trainer | Assigned Enrichment classes. | View classes and enrolments; take attendance for their own classes; edit attendance during the session; after the session, mark the children still missing attendance. |
| View-only users | All Enrichment classes. | View classes, enrolments, attendance and history. |
| System | All Enrichment classes and enrolments. | Builds the class schedule, closes the class after the last session, calculates total sessions attended and records history. |

# 5. Feature Overview and Breakdown

| **Module** | **Feature** | **Description** | **User Story** |
|---|---|---|---|
| **Enrichment classes** | View Enrichment classes | List, search, filters, overview and history. | US-001 |
| Enrichment classes | Create, edit, close and delete classes | Class details, term, schedule, number of sessions, capacity and fee item. | US-002 |
| **Enrichment enrolment** | Enrol children in a class | Add, import, edit and end enrolments; the child’s status in the class. | US-003 |
| **Enrichment attendance** | Take attendance by session | Select a session, take and edit attendance, total sessions attended, history. | US-004 |

# 6. Functional Requirements by User Story

## 6.1 BBA-210: US-001 - View Enrichment classes

### User Story

As a member of the HQ Enrichment team, I want to view the Enrichment classes of each centre by term, so that I know which classes are running, when they run, who teaches them, how many children they have and which fee item they use.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-001 | View the list of Enrichment classes; search and filter the list. |
| FR-002 | View the overview and change history of a class. |
| FR-003 | View the general history of Enrichment classes. |

### Functional Flow - Main

1\. The user opens Learning › Enrichment, Courses tab. The system shows the class list (FR-001, BR-001, BR-002).
2\. The user searches or filters the list (FR-001).
3\. The user selects a class. The system opens the class with the Overview, Students, Attendance and History tabs (FR-002).

### Functional Flow - Alternative

1\. The user opens the History tab on the list screen to view the general history (FR-003, BR-003).

### Functional Flow - Exceptions

1\. No class matches the search or filters. The system shows an empty list (VAL-001).

### Business Rules

| BR ID | Rule |
|---|---|
| BR-001 | The HQ Enrichment team and HQ Admin create, edit, close and delete classes. Trainers only view the classes assigned to them. View-only users see all classes and have no actions. |
| BR-002 | Each row in the list is one class at one centre in one term. By default the list is sorted by class name A–Z; select a column heading to sort by that column. Pagination is 20 / 50 / 100 rows. |
| BR-003 | The history of a class covers changes to the class, its enrolments and its attendance. The general history covers all classes within the user’s view and keeps every entry of deleted classes; the trainer in charge of the class when it was deleted can still view these entries. The newest entry is shown first. |

### Validation Rules

| VAL ID | Condition | System Response |
|---|---|---|
| VAL-001 | No data matches the search or filters. | Show an empty list with the message “No matching records”. |

### UI References

| Screen ID / Version | Reference / Link |
|---|---|
| BBA-210: UI-US-001-01 - Enrichment courses | Learning › Enrichment, Courses tab: https://prototypeweb-six.vercel.app/index.html?sprint=7&tab=enrichment |
| BBA-210: UI-US-001-02 - Course overview | Select the class name, or ⋯ › View; Overview tab |
| BBA-210: UI-US-001-03 - Enrichment history | History tab on the list screen, or History tab of the class |

### UI Components / Field Specification

| Field / Component | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| **Enrichment courses screen** |  |  |  |  |  |
| Search | Search box | — | Blank | FR-001 | Search by class name, trainer, centre, brand or classroom. |
| Brand / Centre / Term / Status / Level filters | Select | — | All | FR-001 | Filters apply together. When a Brand is selected, the Centre list only shows centres of that brand. Changing Brand or Centre resets Term to All. |
| Class table | Table | — | As in BR-002 | BR-002 | Columns: Class name, Centre (with brand), Classroom, Term, Weekdays, From, To, Trainer, Sessions, Students, Status, Actions. Sessions is the total number of sessions of the class and equals the number on Overview. A class without a classroom shows “—” in Classroom. |
| Total | Text | — | Number of classes matching the filters | FR-001 | Total number of classes in the list. |
| Actions | Menu | — | By permission and class status | BR-001; BR-011 | View, Close class, Delete. Close class is only available for Active classes. |
| Create course | Button | — | Shown to users with permission | BR-001 | Opens the create class form in US-002. |
| **Course overview screen** |  |  |  |  |  |
| All courses | Link | — | — | FR-001 | Returns to the list and keeps the current search and filters. |
| Heading | Text | — | — | FR-002 | Class name; centre and term; Active / Closed status. |
| Tab | Tab | — | Overview | FR-002 | Overview, Students, Attendance, History. |
| Edit | Button | — | Overview tab of an Active class | BR-001; BR-011 | Opens the edit class form in US-002. |
| Class details | Table | — | — | FR-002 | Class name, Course type, Brand, Centre, Level, Classroom, Trainer, Description. |
| Schedule and fees | Table | — | — | FR-002; BR-010 | Term, Start date, End date, Weekdays, From, To, Sessions, Students (number of children / capacity), Fee item, price. Start date and End date are the dates of the class. If the last session is after End date, a Last session line is shown under Sessions. The price source, Centre or Brand, is shown under the price. |
| **Enrichment history screen** |  |  |  |  |  |
| History | Table | — | Newest first | FR-002; FR-003; BR-003 | Columns: When, Centre, Class name, Record, Action, Details, By. Search; filter by Action. The general history also has Brand, Centre and Term filters. |

### Data and Audit

| ID | Requirement |
|---|---|
| DATA-001 | Read Enrichment classes from DATA-002, enrolments from DATA-003, attendance from DATA-004 and the history of these three data types. |

### Acceptance Criteria

| AC ID | Given | When | Then | Related Rules |
|---|---|---|---|---|
| AC-001 | Small Wonder Tampines has three classes: Speech & Drama, Mandarin Explorers and Art Studio. | The HQ Enrichment team opens the Courses tab. | The list shows Art Studio, Mandarin Explorers, Speech & Drama in that order, with all the columns in Class table. | FR-001; BR-002 |
| AC-002 | Mandarin Explorers uses the classroom Language room. | The HQ Enrichment team searches for “language”. | The list includes Mandarin Explorers. | FR-001 |
| AC-003 | Swimming has 20 sessions in the classroom Partner pool. Art Studio has 10 sessions and no classroom entered. | The HQ Enrichment team opens the Courses tab, then opens Swimming. | The Swimming row shows Classroom Partner pool and Sessions 20; the Art Studio row shows Classroom “—” and Sessions 10; the Overview of Swimming shows Sessions 20. | FR-001; FR-002 |
| AC-004 | Mandarin Explorers runs at Small Wonder Tampines and Small Wonder Bukit Timah; the list is filtered by Term 1 · 2027. | The HQ Enrichment team filters Centre = Small Wonder Tampines. | The list only shows classes at Small Wonder Tampines; Term resets to All. | FR-001 |
| AC-005 | Mandarin Explorers runs on Tuesdays 15:30–16:15 in Studio 1, Start date 04/01/2027, End date 12/03/2027, with the fee item Mandarin tuition. | The HQ Enrichment team opens Mandarin Explorers. | The Overview tab shows all the fields in Class details and Schedule and fees; Classroom is Studio 1; there is no table of fees by child. | FR-002; DATA-001 |
| AC-006 | The trainer of Swimming is Daniel Wong. | The HQ Enrichment team changes Trainer to Mei Ling Chua, selects Save, then opens the History tab of Swimming. | The top entry is the Trainer change: who made it, when, Daniel Wong → Mei Ling Chua. | FR-002; BR-003 |
| AC-007 | The HQ Enrichment team created, edited and then deleted the class Creative Movement; its trainer at the time of deletion was Rachel Lee. | The HQ Enrichment team, then Rachel Lee, open the History tab on the list screen. | Both see all the create, edit and delete entries of Creative Movement, with the delete entry at the top, including the time and the user for each entry. | FR-003; BR-003 |
| AC-008 | A view-only user. | The user opens the Courses tab and an Active class. | All classes are visible; Create course, Edit, Close class and Delete are not available. | BR-001 |
| AC-009 | Mei Ling Chua is assigned to Mandarin Explorers and not to Speech & Drama. | Mei Ling Chua opens the Courses tab. | Mandarin Explorers is shown; Speech & Drama is not. | BR-001 |
| AC-010 | No class has a name, trainer, centre or brand containing “abc”. | The HQ Enrichment team searches for “abc”. | The list is empty and shows “No matching records”. | VAL-001 |

## 6.2 BBA-210: US-002 - Create, edit, close and delete Enrichment classes

### User Story

As a member of the HQ Enrichment team, I want to create and manage Enrichment classes by centre and term, so that the schedule, number of sessions, capacity and fee item are correct when children are enrolled and attendance is taken.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-004 | Create an Enrichment class. |
| FR-005 | Build the class schedule from the start date, end date, weekdays, number of sessions and Public Holidays. |
| FR-006 | Prevent two classes from using the same classroom on the same day at the same time. |
| FR-007 | Select a fee item; show the price. |
| FR-008 | Edit the details of an Active class. |
| FR-009 | Close a class. |
| FR-010 | Delete a class that has not been used. |

### Functional Flow - Main

1\. The user selects Create course (FR-004, BR-001).
2\. The user enters the class name and selects the centre, level, trainer, classroom, term, capacity, weekdays and class time (BR-004, BR-005).
3\. The user enters the start date, end date and number of sessions, and keeps or turns off the option to skip Public Holidays (BR-006, BR-007).
4\. The system builds the class schedule and shows the date of the last session (FR-005, BR-006, BR-007).
5\. The user selects a fee item. The system shows the price (FR-007, BR-009, BR-010).
6\. The user selects Save. The system checks for a classroom clash, saves the class as Active, opens the class and records the history (FR-004, FR-006, BR-008, BR-011).

### Functional Flow - Alternative

1\. The user selects Edit, changes the details and selects Save. The system saves the changes and records the history (FR-008, BR-012).
2\. The user selects Close class and confirms. The system closes the class (FR-009, BR-013, BR-015).
3\. The user selects Delete and confirms. The system deletes the class (FR-010, BR-014).
4\. Some sessions fall after the end date. The system shows those dates and still allows saving (BR-006, BR-007, VAL-014).
5\. The fee item has no effective price. The system shows a warning and still allows saving (BR-010, VAL-015).
6\. The user selects Cancel. The system does not change any data (FR-004, FR-008, FR-009, FR-010).

### Functional Flow - Exceptions

1\. A required field is missing or a value is invalid. The system does not save and shows the error at the field (VAL-002, VAL-004, VAL-005, VAL-006, VAL-008).
2\. The class name already exists in the same centre and term. The system does not save and shows an error (VAL-003).
3\. The start date or end date is invalid. The system does not save and shows an error (VAL-009, VAL-010).
4\. The new capacity is lower than the number of places taken. The system does not save and shows an error (VAL-007).
5\. There is no class day between the start date and the end date. The system does not save and shows an error (VAL-011).
6\. The new number of sessions removes a session with recorded attendance, or ends the class before a child’s start date. The system does not save and shows an error (VAL-012).
7\. The classroom is already used by another class on the same day at the same time. The system does not save, names the class using the classroom and suggests an available date (VAL-013).
8\. The class has been used. The system does not delete it and shows an error (VAL-016).
9\. The user selects Save without changing anything. The system does not save and shows a message (VAL-017).

### Business Rules

| BR ID | Rule |
|---|---|
| BR-004 | Terms come from the academic year of the centre; a centre without its own academic year uses the general academic year of the brand. The create form does not show terms that have ended. |
| BR-005 | Each class has one level, or All levels when the class is for every level. The level list is configurable and has 6 levels by default: Infant Care, Playgroup, Pre-Nursery, Nursery, K1, K2. The form only shows All levels and the levels offered by the selected centre. |
| BR-006 | The user enters the start date, end date and number of sessions. The start date and end date are within the same selected term. The system schedules sessions from the start date, on the selected weekdays, until the number of sessions entered is reached. Example: a class on Mondays that starts on 08/12 with 3 sessions runs on 14/12, 21/12 and 28/12. If the number of sessions is greater than the number of class days up to the end date, the remaining sessions are scheduled after the end date. Each class day has one session, and all class days use the same time slot. |
| BR-007 | The Exclude public holidays option is on by default. A session that falls on a Public Holiday of the centre’s country moves to the next class day, even if that is after the end date; the number of sessions does not change. Example: a class on Mondays, Wednesdays and Fridays from 31/08 to 11/09 with 6 sessions and a holiday on 02/09 still has 6 sessions, and the last session is on 14/09. When the option is off, the class still runs on public holidays. |
| BR-008 | Within the same centre, two classes cannot use the same classroom on the same day at overlapping times. The system compares the actual date of each session, including sessions moved because of a holiday; when a class is edited, only sessions after today are compared. Example: classroom A already has a class on Tuesdays and Thursdays 09:00–10:00. A new class over the same dates at 09:30–10:30 in classroom A cannot be saved; at 10:00–11:00, or in classroom B, it can be saved. The classroom becomes available again after the last session of the class using it, or when that class is closed or deleted. If no classroom is entered, there is no check. |
| BR-009 | Fee items are created in Fees & Payments (BBA-84); the class form only selects a fee item and does not accept an amount. The list only shows Active fee items in the Enrichment category that belong to the centre or are shared (Global). The class is charged by the unit of the selected fee item. If the centre changes and the fee item no longer matches, the system clears the selected fee item. |
| BR-010 | The system shows the currently effective price of the fee item, before tax, in the currency of the country. The price follows the level of the class; for an All levels class, it follows the level of each child. If both a centre price and a brand price exist, the centre price is used. The screen does not show the price lookup date. If the price differs between children, because an All levels class has different prices by level or because prices are set by programme type or citizenship, “Varies by child” is shown. If there is no effective price, “No effective price” is shown. |
| BR-011 | A class is either Active or Closed. A new class is Active. A class changes to Closed automatically after the date of its last session. |
| BR-012 | Once a class has enrolments or attendance, Centre, Level, Term, Start date and Fee item are locked; the HQ Enrichment team and HQ Admin can still edit the other fields. If Finance deactivates the fee item, the class keeps it, it cannot be changed and no new child can be added. When the weekdays, class time or public holiday option changes, the new schedule applies from the next day. Example: if the class changes from Tuesday to Thursday on 13/01, past Tuesday sessions stay unchanged and the class runs on Thursdays from 14/01. |
| BR-013 | Closing a class takes effect immediately; the closing date is the last day of class and there are no sessions after it; the enrolments of the children in the class end with the class. Recorded attendance is kept. A Closed class cannot be edited, and enrolments cannot be added, imported, edited or ended. Attendance for past sessions can still be taken and edited under BR-025. |
| BR-014 | A class can only be deleted if it has never had an enrolment and has no attendance. |
| BR-015 | “Today” and class times follow the local time of the country where the centre is located. |

### Validation Rules

| VAL ID | Condition | System Response |
|---|---|---|
| VAL-002 | A required field in the class form is missing. | Do not save. Show under the field: “This field is required.” |
| VAL-003 | A class with the same name, centre and term already exists, ignoring upper and lower case. When editing, the class is not compared with itself. | Do not save. Show: “This class already exists for this centre and term.” |
| VAL-004 | Centre, Level or Trainer is not in the list. | Do not save. Show under the field: “Choose a value from the list.” |
| VAL-005 | The fee item is not in the list defined in BR-009. | Do not save. Show under Fee item: “Choose a valid fee item.” |
| VAL-006 | Capacity or Number of sessions is not a whole number of 1 or more. | Do not save. Show: “Enter a whole number of 1 or more.” |
| VAL-007 | Capacity is lower than the number of places taken at any point in the class. | Do not save. Show: “Capacity cannot be lower than existing enrolment.” |
| VAL-008 | The end time is not after the start time. | Do not save. Show: “End time must be after start time.” |
| VAL-009 | The start date is outside the selected term, or is not after the class creation date. | Do not save. Show under Start date: “Start date must be within the selected term.” or “Start date must be after the class creation date.” |
| VAL-010 | The end date is outside the selected term, or is before the start date. | Do not save. Show under End date: “End date must be within the selected term.” or “The end date cannot be before the start date.” |
| VAL-011 | No date between the start date and the end date falls on a selected weekday. | Do not save. Show: “No sessions remain. Choose another term or weekday.” |
| VAL-012 | The new last session is before a session with recorded attendance, or before the start date of a child in the class. | Do not save. Show: “Keep all sessions with recorded attendance.” or “The last session cannot be before a student’s start date.” |
| VAL-013 | The classroom is already used by another class under BR-008. | Do not save. Show under Classroom: “This classroom is already used by {name} on {date}, {time}. Choose another classroom, date or time.” When creating a class, if a date is still available before End date, show: “… Choose another classroom or time, or start from {date}.” |
| VAL-014 | A session that falls on a public holiday has moved, or there are sessions after the end date. | Saving is still allowed. Show under the number of sessions: “Public holidays skipped: {dates}” and “{m} sessions after {end date} ({dates}).” For more than four dates, show the first three and the last one. |
| VAL-015 | The fee item has no effective price for the centre. | Show a warning and still allow saving. Show under Fee item: “Check the price dates and applicable criteria in the price book.” with the link View price book. |
| VAL-016 | Deleting a class that has enrolments or attendance. | Do not delete. Show: “This class is in use. Close the class instead.” |
| VAL-017 | Save is selected when editing a class, an enrolment or attendance and no value has changed. | Close the form, do not save and do not record history. Show: “No changes to save.” |

### UI References

| Screen ID / Version | Reference / Link |
|---|---|
| BBA-210: UI-US-002-01 - Create / Edit course | Create course button on the list screen; Edit button on the Overview tab |
| BBA-210: UI-US-002-02 - Close class | ⋯ › Close class on the list screen |
| BBA-210: UI-US-002-03 - Delete course | ⋯ › Delete on the list screen |

### UI Components / Field Specification

| Field / Component | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| **Create / Edit course form** |  |  |  |  |  |
| Class name | Text input | Yes | Blank | VAL-002; VAL-003 | Maximum 150 characters; leading and trailing spaces are removed. |
| Course type | Select | Yes | Enrichment | VAL-002 | Currently has one value: Enrichment. |
| Centre | Searchable select | Yes | Blank | BR-012; VAL-002; VAL-004 | Select one centre; the system takes the Brand, country and currency from the centre. |
| Level | Searchable select | Yes | Blank | BR-005; BR-010; BR-012; VAL-002; VAL-004 | Select All levels or one level from BR-005. The list is not available until a Centre is selected. If the Centre changes and the new centre does not offer the selected level, the system clears the level. Changing Level refreshes the price. |
| Trainer | Searchable select | Yes | Blank | VAL-002; VAL-004 | Select one person from the trainer list. |
| Classroom | Searchable select | No | Blank | BR-008; VAL-013 | Maximum 100 characters. Select from the classrooms already used at the centre, or type a new classroom name. |
| Description | Multiline text | No | Blank | — | Class description. |
| Term | Select | Yes | First term that has not ended | BR-004; BR-012; VAL-002 | Term name with its first and last dates. If there is no term, show “No terms available”. |
| Capacity | Number | Yes | 12 | VAL-002; VAL-006; VAL-007 | Maximum number of children. |
| Weekdays | Searchable multi-select | Yes | Blank | VAL-002; VAL-011 | The days of the week the class runs; each selected day can be removed. The class schedule is changed here. |
| Start time / End time | Time | Yes | Blank | VAL-002; VAL-008 | One time slot for all class days. |
| Start date | Date | Yes | Blank | BR-006; BR-012; VAL-002; VAL-009 | The date the class starts, within the selected term. |
| End date | Date | Yes | Blank | BR-006; VAL-002; VAL-010 | The date the class ends, within the selected term. |
| Exclude public holidays | Checkbox | — | On | BR-007 | On: move sessions that fall on a public holiday. Off: the class still runs on public holidays. |
| Number of sessions | Number | Yes | Blank | BR-006; VAL-002; VAL-006; VAL-012; VAL-014 | Entered by the user. The skipped public holidays, the date of the last session or the sessions after End date are shown under the field. |
| Fee item | Searchable select | Yes | Blank | BR-009; BR-012; VAL-002; VAL-005 | Search by name or code; each fee item shows its code and unit. If no Centre is selected, the field is disabled and shows “Select a centre first”. If no fee item matches, it shows “No fee item for this centre”. Read-only once the class has enrolments or attendance; if the fee item has been deactivated, the message in VAL-019 is shown under the field. |
| Fee per {unit} | Text | — | From the selected fee item | BR-010; VAL-015 | Read-only. The label follows the unit of the fee item, for example Fee per session, Fee per month, Fee per term. If no fee item is selected, the label is Fee. |
| **Close class and Delete course dialogs** |  |  |  |  |  |
| Close class | Confirmation dialog | — | Shown for Active classes | FR-009; BR-013 | Class name, Centre, Last day set to today; a note that closing the class ends its enrolments and keeps recorded attendance; Cancel and Confirm buttons. |
| Delete course | Confirmation dialog | — | — | BR-014; VAL-016 | Shows “Delete this class?”, Class name and Centre; Cancel and Delete buttons. |
| Cancel / Save | Button | — | — | FR-004; FR-008 | Cancel closes the form without saving; Save saves the class. |

### Data and Audit

| ID | Requirement |
|---|---|
| DATA-002 | Store the class: Class name, Course type, Brand, Centre, Level, Trainer, Classroom, Description, Term, Start date, End date, Capacity, Weekdays, Start time, End time, Exclude public holidays, skipped public holidays, Number of sessions, fee item code, class creation date, session dates, status and closing date. Record history for each create, edit, close and delete: user, time, old value and new value. |

### Acceptance Criteria

| AC ID | Given | When | Then | Related Rules |
|---|---|---|---|---|
| AC-011 | There is no class named Swimming. Term 1 · 2027 runs from 04/01/2027 to 12/03/2027. No Public Holiday in the term falls on a Monday or Wednesday. Today is 23/12/2026. | The HQ Enrichment team creates the class Swimming at Small Wonder Tampines, level K1, classroom Partner pool, Term 1 · 2027, Mondays and Wednesdays, 14:45–15:45, Start date 04/01/2027, End date 12/03/2027, Number of sessions 20, fee item Swimming Enrichment, and selects Save. | The class has 20 sessions and the last session is on 10/03/2027; the class is Active, Capacity is 12 and Brand is Small Wonder; the history has a create entry with the user and time. | FR-004; FR-005; BR-006; BR-011; DATA-002 |
| AC-012 | Small Wonder Tampines already has a class that uses the classroom Drama studio. | The HQ Enrichment team creates a class at this centre and opens the Classroom suggestions, then types “Hall 2” and selects Save. | The suggestions include Drama studio; the class is saved with the classroom Hall 2. | FR-004 |
| AC-013 | The term runs from 01/12/2026 to 31/12/2026. Today is Monday 07/12/2026. | The HQ Enrichment team opens the create class form, selects the term and Monday, then enters Start date 08/12/2026, End date 31/12/2026 and Number of sessions 3. | Before input, the three fields are blank. After input, the class runs on 14/12, 21/12 and 28/12/2026. | FR-005; BR-006 |
| AC-014 | The create form for Swimming as in AC-011. | The HQ Enrichment team enters Number of sessions 8. | The last session is on 27/01/2027. | FR-005; BR-006 |
| AC-015 | Term 1 · 2027 runs from 04/01/2027 to 12/03/2027; the only Public Holiday on a Monday or Wednesday is 08/02/2027. Today is 23/12/2026. | The HQ Enrichment team creates a class on Mondays and Wednesdays, Start date 04/01/2027, End date 12/03/2027, with 20 sessions, then turns off Exclude public holidays. | When on: 20 sessions, no session on 08/02/2027, last session on 15/03/2027. When off: 20 sessions, a session on 08/02/2027, last session on 10/03/2027. | FR-005; BR-007; VAL-014 |
| AC-016 | Small Wonder Tampines has the class Ballet in Studio 1 on Tuesdays and Thursdays, 09:00–10:00, from 05/01/2027 to 28/01/2027. | The HQ Enrichment team creates the class Yoga in Studio 1 on Tuesdays and Thursdays, Start date 05/01/2027, End date 28/01/2027, 8 sessions, 09:30–10:30, then changes the time to 10:00–11:00. | The first attempt is not saved, and the message says the classroom is used by Ballet on 05/01/2027, 09:00–10:00. After the time is changed, the class is saved. | FR-006; BR-008; VAL-013 |
| AC-017 | The fee item Mandarin tuition, unit Session, has a Small Wonder brand price of SGD 32 and a Small Wonder Tampines price of SGD 30. | The HQ Enrichment team creates a class at Small Wonder Tampines and selects this fee item. | Fee per session shows SGD 30.00 and cannot be edited; the price lookup date is not shown. | FR-007; BR-010 |
| AC-018 | Global fee items: Mandarin tuition (Enrichment category, Session, Active), Art club (Enrichment category, Session, Inactive), Monthly club (Enrichment category, Month, Active), Drama term (Enrichment category, Term, Active), School uniform (Resource category, Item, Active). | The HQ Enrichment team opens the Fee item list and selects Mandarin tuition, then changes it to Monthly club. | The list has Mandarin tuition, Monthly club and Drama term; it does not have Art club or School uniform. The price label changes from Fee per session to Fee per month. | FR-007; BR-009 |
| AC-019 | Mandarin Explorers runs on Tuesdays and has enrolments. Today is 13/01/2027. | The HQ Enrichment team opens the Overview tab, selects Edit, changes Weekdays to Thursday and selects Save. | Centre, Level, Term, Start date and Fee item are read-only; the sessions on 05/01 and 12/01/2027 are unchanged; the next session is on 14/01/2027. | FR-008; BR-012 |
| AC-020 | The Edit form of Swimming is open and Description has been changed. | The HQ Enrichment team selects Cancel. | The Description of Swimming is unchanged; the history has no new entry. | FR-008; DATA-002 |
| AC-021 | Mandarin Explorers has enrolments; Finance has set the fee item of the class to Inactive. | The HQ Enrichment team opens Edit, changes Trainer and selects Save. | Fee item is still the old fee item and is read-only; “The fee item of this class is no longer available, so no child can be added.” is shown; the new Trainer is saved. | FR-008; BR-012 |
| AC-022 | Art Studio is Active, has 3 children attending and has recorded attendance. | The HQ Enrichment team selects Close class and confirms on 26/02/2027. | Art Studio is Closed; there are no sessions after 26/02/2027; recorded attendance is kept; Edit, Add child and Import are not available. | FR-009; BR-013 |
| AC-023 | Swimming has no enrolments and no attendance. | The HQ Enrichment team selects Delete and confirms. | Swimming is no longer in the list; the general history has a delete entry. | FR-010; BR-014 |
| AC-024 | Today is 23/12/2026. The centre has Term 4 · 2026, which ended on 11/12/2026, and Term 1 · 2027. | The HQ Enrichment team opens the Term list when creating a class. | Term 4 · 2026 is not shown; Term 1 · 2027 is shown. | BR-004 |
| AC-025 | At Small Wonder Tampines, the fee item Music & movement has a K1 price of SGD 24 and a Nursery price of SGD 22. | The HQ Enrichment team creates a class at this centre, selects this fee item with Level K1, then changes to Nursery, then to All levels. | Fee per session shows SGD 24.00, then SGD 22.00, and finally “Varies by child”. | BR-005; BR-010 |
| AC-026 | Small Wonder Tampines only offers Nursery, K1 and K2. | The HQ Enrichment team creates a class, selects this centre and opens the Level list. | The list has All levels, Nursery, K1 and K2; only one value can be selected. | BR-005 |
| AC-027 | Small Wonder Tampines offers Nursery, K1 and K2; Small Wonder Mountbatten does not offer Nursery. The create form has Small Wonder Tampines selected and Level is Nursery. | The HQ Enrichment team changes Centre to Small Wonder Mountbatten. | Level becomes blank; the Level list only has All levels and the levels of Small Wonder Mountbatten. | BR-005 |
| AC-028 | The create form for Swimming as in AC-011. | The HQ Enrichment team enters Number of sessions 22, selects Save, then reopens the class. | 2 sessions after 12/03/2027 are shown: 15/03/2027 and 17/03/2027; the class is saved with 22 sessions; End date is still 12/03/2027; Overview shows Last session 17/03/2027. | BR-006; VAL-014 |
| AC-029 | The form in AC-028 has Number of sessions 22 and has not been saved. | The HQ Enrichment team also selects Friday. | Number of sessions is still 22; the last session is on 22/02/2027; the line about sessions after End date is no longer shown. | BR-006 |
| AC-030 | Today is 24/08/2026. The only Public Holiday in the term is 02/09/2026. | The HQ Enrichment team creates a class on Mondays, Wednesdays and Fridays, Start date 31/08/2026, End date 11/09/2026, with 6 sessions. | The class has 6 sessions; the last session is on 14/09/2026; the skipped public holiday 02/09/2026 is shown; the class can be saved. | BR-007; VAL-014 |
| AC-031 | As in AC-016, with Yoga at 09:30–10:30. | The HQ Enrichment team changes Classroom to Studio 2 and selects Save; in a separate attempt, leaves Classroom blank and selects Save. | Both attempts are saved. | BR-008 |
| AC-032 | Term 1 · 2027 runs from 04/01/2027 to 12/03/2027. Ballet runs in Studio 1 on Tuesdays, 09:00–10:00, End date 26/01/2027, with 2 sessions on 05/01 and 12/01/2027. | The HQ Enrichment team creates the class Yoga in Studio 1 on Tuesdays, 09:00–10:00, Start date 05/01/2027, End date 09/03/2027, 4 sessions, then changes Start date to the suggested date. | The first attempt is not saved and 13/01/2027 is suggested as the start date. After the change, the class is saved; the first session is on 19/01/2027. | BR-008; VAL-013 |
| AC-033 | The fee item Dance club has separate prices by citizenship. | The HQ Enrichment team selects this fee item on the create class form. | Fee per session shows “Varies by child”; the class can be saved. | BR-010 |
| AC-034 | The fee item Junior science only has a price from 01/02/2027. Today is 23/12/2026. | The HQ Enrichment team selects this fee item and selects Save. | Fee per session shows “No effective price” with the warning in VAL-015; the class is still saved. | BR-010; VAL-015 |
| AC-035 | The last session of Swimming is on 17/03/2027. | View the class status on 17/03/2027 and on 18/03/2027. | On 17/03/2027 it is Active; on 18/03/2027 it is Closed. | BR-011 |
| AC-036 | Mandarin Explorers has one enrolment that has ended. | The HQ Enrichment team selects Delete and confirms. | The class is not deleted; the message in VAL-016 is shown. | BR-014; VAL-016 |
| AC-037 | The centre is in Singapore. The current time is 00:30 on 13/01/2027 in Singapore and 23:30 on 12/01/2027 in Vietnam. | The HQ Enrichment team in Vietnam selects Close class. | Last day is 13/01/2027. | BR-015 |
| AC-038 | The Create course form is open. | The HQ Enrichment team leaves Class name, Centre, Level, Trainer, Weekdays, Start date, End date, Number of sessions and Fee item blank and selects Save. | Not saved; “This field is required.” is shown under each blank field. | VAL-002 |
| AC-039 | Small Wonder Tampines has the class Swimming in Term 1 · 2027. | The HQ Enrichment team creates the class “swimming” in the same centre and term, then changes Centre to Small Wonder Bukit Timah. | The first attempt is not saved and shows “This class already exists for this centre and term.”; after Centre is changed, the class is saved. | VAL-003 |
| AC-040 | All the other fields in the Create course form have been filled in. | The HQ Enrichment team enters Centre “abc”, Trainer “abc” and selects Save. | Not saved; “Choose a value from the list.” is shown under both fields. | VAL-004 |
| AC-041 | Small Wonder Tampines is selected in the Create course form. | The HQ Enrichment team types Fee item “zzz” and selects Save. | Not saved; “Choose a valid fee item.” is shown. | VAL-005 |
| AC-042 | All the other fields in the Create course form have been filled in. | The HQ Enrichment team enters Capacity 0, Number of sessions 0 and selects Save. | Not saved; “Enter a whole number of 1 or more.” is shown under both fields. | VAL-006 |
| AC-043 | Mandarin Explorers has 5 children attending. | The HQ Enrichment team changes Capacity to 4 and selects Save. | Not saved; “Capacity cannot be lower than existing enrolment.” is shown. | VAL-007 |
| AC-044 | All the other fields in the Create course form have been filled in. | The HQ Enrichment team enters Start time 15:30, End time 15:30 and selects Save. | Not saved; “End time must be after start time.” is shown. | VAL-008 |
| AC-045 | Term 1 · 2027 runs from 04/01/2027 to 12/03/2027. Today is 23/12/2026. | The HQ Enrichment team enters Start date 15/03/2027 and selects Save. | Not saved; “Start date must be within the selected term.” is shown. | VAL-009 |
| AC-046 | Term 1 · 2027 runs from 04/01/2027 to 12/03/2027; Start date is 01/02/2027. | The HQ Enrichment team enters End date 30/04/2027, then enters 05/01/2027. | The first time, “End date must be within the selected term.” is shown; the second time, “The end date cannot be before the start date.” is shown; the class cannot be saved. | VAL-010 |
| AC-047 | The term ends on Thursday 31/12/2026. Today is Monday 28/12/2026. | The HQ Enrichment team creates a class on Mondays, Start date 29/12/2026, End date 31/12/2026, with 1 session. | Not saved; “No sessions remain. Choose another term or weekday.” is shown. | VAL-011 |
| AC-048 | Mandarin Explorers has 10 sessions from 05/01/2027, with attendance taken on 12/01/2027; Amira’s Start date is 26/01/2027. | The HQ Enrichment team changes Number of sessions to 1, then to 3. | Neither attempt is saved; the first shows “Keep all sessions with recorded attendance.” and the second shows “The last session cannot be before a student’s start date.” | VAL-012 |
| AC-049 | The Edit form of Swimming is open and nothing has been changed. | The HQ Enrichment team selects Save. | The form closes and “No changes to save.” is shown; the class history has no new entry. | VAL-017 |

## 6.3 BBA-207: US-003 - Enrol children in Enrichment classes

### User Story

As a member of the HQ Enrichment team, I want to add children to Enrichment classes and end their enrolment when they stop attending, so that I know which children are in each class, from which date, and how many sessions each child has attended.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-011 | View the enrolment list of a class; search and filter the list. |
| FR-012 | Add a child to a class with a start date. |
| FR-013 | Import a list of children into a class from a file or pasted rows. |
| FR-014 | Edit the start date and end date of an enrolment. |
| FR-015 | End a child’s enrolment. |
| FR-016 | View the history of an enrolment. |

### Functional Flow - Main

1\. The user opens a class, Students tab. The system shows the enrolment list of the class (FR-011, BR-016, BR-017).
2\. The user selects Add child, selects a child and a start date, then selects Save (FR-012, BR-018, BR-019).
3\. The system checks for duplicates and capacity (BR-020, BR-021, VAL-022).
4\. The system saves the enrolment, shows the child in the class list and records the history (FR-016, BR-023).

### Functional Flow - Alternative

1\. The user selects Import, uploads a file or pastes rows, previews them and selects Import. The system adds the children in valid rows and skips rows with errors (FR-013, BR-022).
2\. The user selects Edit, changes the enrolment and selects Save. The system saves the changes and records the history (FR-014, FR-016).
3\. The user selects End enrolment, enters the end date and confirms. The system ends the enrolment (FR-015, BR-024).
4\. The child has a last day at the centre that is today or later. The system shows a warning and still allows saving (VAL-024).

### Functional Flow - Exceptions

1\. A required field is missing or a value is invalid. The system does not save and shows the error at the field (VAL-018, VAL-027).
2\. The child is not eligible, the start date is invalid, the child is already in the class or the class is full. The system does not save and shows an error (VAL-020, VAL-021, VAL-022, VAL-023).
3\. An import row has an error. The system shows the error on the row and does not import it (VAL-025).
4\. The list has no valid rows or the file cannot be read. The system does not import any rows (VAL-026).
5\. The fee item of the class is no longer valid. The system does not add or import the child and shows an error (VAL-019).
6\. No enrolment matches the search or filters. The system shows an empty list (VAL-001).
7\. The user selects Save without changing anything. The system does not save and shows a message (VAL-017).

### Business Rules

| BR ID | Rule |
|---|---|
| BR-016 | Only the HQ Enrichment team and HQ Admin add, import, edit and end enrolments, on the Students tab of the class. |
| BR-017 | Enrolments can only be added, imported, edited or ended while the class is Active. Children who have left or finished the class are view-only and their menu only has View. Adding a child takes effect immediately and needs no approval. |
| BR-018 | Only children of the same brand and centre as the class who have not left the centre can be added. If the class has one level, the child must be at that level. An All levels class accepts children of any level. |
| BR-019 | The start date is within the class period and not after the child’s last day at the centre. The start date does not have to be a class day: if the class runs on Tuesdays and the child starts on Wednesday 06/01, the child’s first session is on Tuesday 12/01. |
| BR-020 | Children who have not started, are attending or are on temporary withdrawal each hold a place. The number of places held never exceeds the capacity on any day. Example: a class with capacity 12 that has 10 children attending, 1 on temporary withdrawal and 1 starting next week is full. |
| BR-021 | A child can attend several classes at the same time. A child who has left a class can be added to it again, with a start date after the previous end date. The previous enrolment stays unchanged in the list. |
| BR-022 | The import list has three columns in this order: Child ID, Class name, Start date. Class name must match the name of the open class, ignoring upper and lower case. Each row is checked in the same way as adding a child; the capacity check includes the valid rows above it. Valid rows are imported and rows with errors are not. Example: if 1 of 10 rows in the file is wrong, 9 rows are imported. |
| BR-023 | The child’s status in the class is one of: Not start, Inprocess, Withdrawn, Temporary withdrawal, Finished. Withdrawn means the child has left the class. |
| BR-024 | End date is the child’s last day in this class, entered by the user when the child leaves the class. The child still attends on that day; from the next day the child’s status is Withdrawn. Example: with End date 26/01, the child attends the session on 26/01 and is no longer in the session on 02/02. A child without an End date attends until the last session of the class or the day the class is closed. Recorded attendance is kept. |

### Validation Rules

| VAL ID | Condition | System Response |
|---|---|---|
| VAL-018 | Child or Start date is missing when adding; Start date is missing when editing; End date is missing when ending an enrolment. | Do not save. Show under the field: “This field is required.” |
| VAL-019 | The fee item of the class is no longer in the list defined in BR-009 when a child is added or imported. | Do not save. If the class has no enrolments and no attendance, show: “Select an active fee item on the course before adding students.” If the class has enrolments or attendance, show: “The fee item of this class is no longer available, so no child can be added.” |
| VAL-020 | The child is not eligible under BR-018. | Do not save. Show: “Check the child’s centre, brand and level.” |
| VAL-021 | The start date or end date is outside the class period; the start date is after the child’s last day at the centre; there is no session between the start date and the end date or the child’s last day at the centre. | Do not save. Show the message for the error: “Choose dates within the class period.”, “Start date must be on or before the child’s last day at the centre.”, “There are no sessions in this date range.” |
| VAL-022 | The enrolment period overlaps by at least one day with another enrolment of the same child in the same class, including the end date of that enrolment. | Do not save. Show: “This child is already in this class.” |
| VAL-023 | The number of places held exceeds the capacity. | Do not save. Show: “No places left for these dates.” |
| VAL-024 | The child’s last day at the centre is today or later. | Show a warning and still allow saving. Show: “{Child name} is leaving the centre on {date}. Add them only if the family still wants the programme until then.” |
| VAL-025 | An import row has a child ID that does not exist, a child ID repeated in the list, a missing Class name, a Class name different from the open class, a Start date not in YYYY-MM-DD format, or breaks VAL-020, VAL-021, VAL-022 or VAL-023. | Do not import the row. Show the message for the error on the row: “Child ID not found.”, “Duplicate child ID.”, “Class name is missing.”, “The class name does not match the open class.”, “Use YYYY-MM-DD.” or the message of the corresponding VAL. |
| VAL-026 | The list has no valid rows; the file cannot be read. | The Import button is disabled and no rows are imported. Show: “No valid rows to import.” or “Cannot read file. Use a CSV, TXT or XLSX file.” |
| VAL-027 | The end date is before the start date. | Do not save. Show: “The end date cannot be before the start date.” |

### UI References

| Screen ID / Version | Reference / Link |
|---|---|
| BBA-207: UI-US-003-01 - Class students | Students tab of the class |
| BBA-207: UI-US-003-02 - Add child / Edit enrolment | Add child button; ⋯ › Edit |
| BBA-207: UI-US-003-03 - End enrolment | ⋯ › End enrolment |
| BBA-207: UI-US-003-04 - Import students | Import button |

### UI Components / Field Specification

| Field / Component | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| **Students tab** |  |  |  |  |  |
| Students (number of children / capacity) | Text | — | — | BR-020 | Number of places held out of the capacity. The table includes children who have left the class, so it has more rows than places held. |
| Add child / Import | Button | — | Active class, with permission | BR-016; BR-017 | Opens the Add child or Import students form. |
| Search | Search box | — | Blank | FR-011 | Search by child name or child ID. |
| Status filter | Select | — | All | FR-011 | Filter by the five statuses in BR-023. |
| Enrolment table | Table | — | Child name A–Z | FR-011; BR-023 | Columns: Child name (with child ID), Main class, Start date, End date, Sessions attended in class, Status, Actions. |
| Actions | Menu | — | By permission and status | BR-016; BR-017 | View, Edit, End enrolment. Children who have left or finished the class only have View. |
| Enrolment details | Details dialog | — | — | FR-016 | Opens when the child name or ⋯ › View is selected: Child ID, Main class, Home centre, Class, Schedule, Start date, End date, Status; Change log; Close and Edit buttons. |
| **Add child, Edit enrolment and End enrolment forms** |  |  |  |  |  |
| Class name / Centre | Text | — | The open class | FR-012 | Read-only. |
| Child | Searchable select | Yes | Blank | BR-018; VAL-018; VAL-020 | Read-only when editing. |
| Start date | Date | Yes | Today, or the date of the first session if the class has not started | BR-019; VAL-018; VAL-021 | The date the child starts attending this class. |
| End date | Date | Yes, when ending an enrolment | Blank | BR-024; VAL-018; VAL-021; VAL-027 | The child’s last day in the class. Not shown on the add form. |
| End enrolment | Confirmation dialog | — | Shown while the enrolment has not ended | FR-015; BR-024 | Child name, class, End date; Cancel and Confirm buttons. |
| **Import students form** |  |  |  |  |  |
| Download CSV template | Link | — | — | BR-022 | Template file with the three columns in BR-022. |
| File / Paste rows | File upload, multiline text | One of the two | Blank | VAL-025; VAL-026 | Accepts CSV, TXT, XLSX (first worksheet) or pasted rows. |
| Preview | Table | — | Shown when there is data | VAL-024; VAL-025 | Columns: Child ID, Child, Start date, Result. Result is Ready, a warning or the error of the row. |
| Import | Button | — | Disabled when there are no valid rows | FR-013; VAL-026 | Imports the valid rows into the class. |
| History | List | — | Newest first | FR-016 | Add, import, edit and end entries, with user and time. |

### Data and Audit

| ID | Requirement |
|---|---|
| DATA-003 | Store enrolments by child ID and class ID: start date, end date and status. Record history for each add, import, edit and end: user, time, old value and new value. |

### Acceptance Criteria

| AC ID | Given | When | Then | Related Rules |
|---|---|---|---|---|
| AC-050 | Ethan is in K1 at Small Wonder Tampines. Mandarin Explorers at this centre runs on Tuesdays 15:30–16:15 and is Active. Today is 04/01/2027. | The HQ Enrichment team adds Ethan to the class with Start date 05/01/2027 and selects Save. | The Students tab shows Ethan with Start date 05/01/2027; ⋯ › View for Ethan has a history entry for the new enrolment. | FR-011; FR-012; FR-016; DATA-003 |
| AC-051 | The class has children attending and children who have left the class. | The HQ Enrichment team opens the Status filter and selects Withdrawn. | The filter has all five statuses in BR-023; the list only shows children who have left the class. | FR-011; BR-023 |
| AC-052 | Mandarin Explorers · A is open and has enough places. The file has 10 rows: 9 valid rows and 1 row with Class name “Mandarin Explorers · B”. | The HQ Enrichment team uploads the file and selects Import. | The wrong row shows “The class name does not match the open class.”; 9 children are added to the class; the history has 9 import entries. | FR-013; BR-022; VAL-025 |
| AC-053 | Ethan’s enrolment has Start date 05/01/2027. | The HQ Enrichment team selects Edit, changes Start date to 12/01/2027 and selects Save. | The form only has Start date and End date; Start date is 12/01/2027; the history has the old value 05/01/2027 and the new value 12/01/2027. | FR-014; FR-016 |
| AC-054 | Ethan’s enrolment started on 05/01/2027 and has recorded attendance. Mandarin Explorers runs on Tuesdays. | The HQ Enrichment team selects End enrolment, enters End date 26/01/2027 and confirms. | Ethan is in the session on 26/01/2027 and not in the session on 02/02/2027; from 27/01/2027 Status is Withdrawn; recorded attendance is kept. | FR-015; BR-023; BR-024 |
| AC-055 | The class has children; Finance has set the fee item of the class to Inactive. | The HQ Enrichment team adds a child to the class. | Not saved; “The fee item of this class is no longer available, so no child can be added.” is shown. | BR-012; VAL-019 |
| AC-056 | The Enrichment Trainer of the class, then a view-only user, open the Students tab of an Active class. | Both users view the list of children. | Neither has Add child, Import, Edit or End enrolment. | BR-016 |
| AC-057 | Ethan left Mandarin Explorers on 26/01/2027. Today is 27/01/2027. | The HQ Enrichment team opens the ⋯ menu on Ethan’s row. | The menu only has View. | BR-017 |
| AC-058 | Hana is in K1 at Small Wonder Bukit Timah; at Small Wonder Tampines, Chloe is in Nursery and Ethan is in K1. Swimming is a K1 class at Small Wonder Tampines. | The HQ Enrichment team opens the Child list of Swimming. | Ethan is shown; Hana and Chloe are not. | BR-018 |
| AC-059 | Art club is an All levels class at Small Wonder Tampines. At this centre, Chloe is in Nursery and Ethan is in K1. | The HQ Enrichment team adds Chloe, then imports a list that includes Ethan. | Both children are added to the class. | BR-018 |
| AC-060 | Noah has left the centre. | The HQ Enrichment team searches for Noah in Add child. | Noah is not in the list. | BR-018 |
| AC-061 | Sophia’s last day at the centre is 31/01/2027. Today is 04/01/2027. | The HQ Enrichment team adds Sophia to Mandarin Explorers with Start date 02/02/2027, then changes it to 05/01/2027. | When Sophia is selected, the warning in VAL-024 is shown; Start date 02/02/2027 is not saved and “Start date must be on or before the child’s last day at the centre.” is shown; Start date 05/01/2027 is saved. | BR-019; VAL-021; VAL-024 |
| AC-062 | The last session of Mandarin Explorers is on 09/03/2027. | The HQ Enrichment team adds Amira with Start date 10/03/2027. | Not saved; “Choose dates within the class period.” is shown. | BR-019; VAL-021 |
| AC-063 | Mandarin Explorers runs on Tuesdays. Today is 04/01/2027. | The HQ Enrichment team adds Zara with Start date Wednesday 06/01/2027. | Saved; the first session that includes Zara is on 12/01/2027. | BR-019 |
| AC-064 | Swimming has Capacity 3; Ethan and Noah are attending and Rayyan starts next week. | The HQ Enrichment team adds Amira with a Start date after Rayyan’s start date. | Not saved; “No places left for these dates.” is shown. | BR-020; VAL-023 |
| AC-065 | Ethan is attending Mandarin Explorers. | The HQ Enrichment team adds Ethan to Speech & Drama. | The Students tabs of both classes include Ethan. | BR-021 |
| AC-066 | Ethan left Mandarin Explorers on 26/01/2027. | The HQ Enrichment team adds Ethan to this class again with Start date 02/03/2027. | Ethan has a new row; the old row keeps End date 26/01/2027. | BR-021 |
| AC-067 | The class has 1 place left. The file has 2 eligible children. | The HQ Enrichment team uploads the file and selects Import. | The second row shows “No places left for these dates.”; only the child in the first row is added. | BR-022; VAL-025 |
| AC-068 | The file has one valid row for Sophia, whose last day at the centre is 31/01/2027. | The HQ Enrichment team uploads the file and selects Import. | The row shows the warning in VAL-024 and is imported. | BR-022; VAL-024 |
| AC-069 | A child is selected in the Add child form; the End enrolment form for Ethan is open. | The HQ Enrichment team leaves Start date blank in the first form and End date blank in the second form, then selects Save and Confirm. | Neither is saved; “This field is required.” is shown under the blank field. | VAL-018 |
| AC-070 | A K1 class at Small Wonder Tampines. Hana is in K1 at Small Wonder Bukit Timah; Chloe is in Nursery at Small Wonder Tampines. | The HQ Enrichment team imports a list with Hana and Chloe into this class. | The rows for Hana and Chloe show “Check the child’s centre, brand and level.” and are not imported. | VAL-020; VAL-025 |
| AC-071 | Mandarin Explorers runs on Tuesdays. Sophia’s last day at the centre is 31/01/2027. | The HQ Enrichment team adds Sophia with Start date Wednesday 27/01/2027. | Not saved; “There are no sessions in this date range.” is shown. | VAL-021 |
| AC-072 | Ethan has an enrolment in Mandarin Explorers with End date 26/01/2027. | The HQ Enrichment team imports a list that includes Ethan with Start date 2027-01-26. | Ethan’s row shows “This child is already in this class.” and is not imported. | VAL-022 |
| AC-073 | In the file, row 1 has a child ID that does not exist, row 2 has no Class name and row 3 has Start date 05/01/2027. | The HQ Enrichment team uploads the file. | The three rows show “Child ID not found.”, “Class name is missing.” and “Use YYYY-MM-DD.” respectively; “No valid rows to import.” is shown; the Import button is disabled. | VAL-025; VAL-026 |
| AC-074 | The file has two rows with the same valid child ID. | The HQ Enrichment team uploads the file and selects Import. | The second row shows “Duplicate child ID.”; the child is added once, from the first row. | VAL-025 |
| AC-075 | The Import form is open. | The HQ Enrichment team uploads a PDF file. | No rows are read; “Cannot read file. Use a CSV, TXT or XLSX file.” is shown. | VAL-026 |
| AC-076 | Ethan’s enrolment starts on 05/01/2027. | The HQ Enrichment team ends the enrolment with End date 04/01/2027. | Not saved; “The end date cannot be before the start date.” is shown. | VAL-027 |

## 6.4 BBA-208: US-004 - Take Enrichment attendance by session

### User Story

As an Enrichment Trainer, I want to take attendance for each session of my classes and know how many sessions each child has attended, so that I can follow each child’s participation in the Enrichment class.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-017 | Select a class session by month and view the children in the session. |
| FR-018 | Mark each child in the session Present, Absent or On leave; attendance can be saved while some children are still not marked. |
| FR-019 | Mark the whole session in bulk with one result: Present, Absent or On leave (Mark all as). |
| FR-020 | Fill in On leave automatically for children with an approved leave request on the session date. |
| FR-021 | Edit saved attendance. |
| FR-022 | View the attendance history of a session. |
| FR-023 | Show the total sessions attended by each child in the class. |

### Functional Flow - Main

1\. The Enrichment Trainer opens a class, Attendance tab, and selects a month and a session. The system shows the children in the session and their status in the class; children with an approved leave request are On leave (FR-017, FR-020, BR-025, BR-026, BR-027, BR-029).
2\. The Enrichment Trainer selects Take attendance, selects Mark all as Present, changes each absent child to Absent, then selects Save (FR-018, FR-019, BR-028, BR-030).
3\. The system saves the attendance to the Enrichment stream, updates total sessions attended and records the history (FR-022, FR-023, BR-032, BR-033).

### Functional Flow - Alternative

1\. The Enrichment Trainer marks only one or some of the children and selects Save. The other children stay Not Marked (FR-018, BR-028).
2\. A child with an approved leave request still attends. The Enrichment Trainer changes On leave to Present (FR-018, BR-029).
3\. During the session, the Enrichment Trainer selects Edit attendance on a session with attendance taken, makes changes, enters a reason and selects Save (FR-021, BR-031).
4\. After the session, the HQ Enrichment team or HQ Admin edits attendance with the same steps (FR-021, BR-025).
5\. The session has ended and some children are not marked, or a child was added late. The Enrichment Trainer marks those children; children already marked are view-only (FR-018, BR-025, BR-028).
6\. The Enrichment Trainer selects Cancel. Attendance stays unchanged (FR-018, FR-021).

### Functional Flow - Exceptions

1\. The user selects Save without marking any child. The system does not save and shows an error (VAL-030).
2\. The reason is missing when attendance is edited. The system does not save and shows an error (VAL-031).
3\. The user changes a saved result back to Not Marked. The system does not save and shows an error (VAL-032).
4\. The session date has not arrived. The system does not allow attendance to be taken (VAL-029).
5\. The Enrichment Trainer edits attendance after the session has ended. The system does not save and shows an error (VAL-033).
6\. The month has no sessions or the session has no children. The system shows a message and no attendance action is available (VAL-028).
7\. The user selects Save without changing anything. The system does not save and shows a message (VAL-017).

### Business Rules

| BR ID | Rule |
|---|---|
| BR-025 | The Enrichment Trainer takes attendance from the start of the session day. Until the session ends, the Enrichment Trainer can mark and edit every child. After the session has ended, the Enrichment Trainer can only mark children who have no result, once per child; children with a result are view-only. Example: a session has 4 children and 2 were marked during the session; after it ends, the trainer can only mark the other 2. The HQ Enrichment team and HQ Admin take and edit attendance for all classes, including after the session has ended. View-only users cannot take attendance. |
| BR-026 | Sessions come from the saved class schedule in BR-006, BR-007, BR-012 and BR-013. A class with Exclude public holidays on has no session on a public holiday; a moved session is shown on its new date. |
| BR-027 | The attendance list of a session includes the children who are in the class on the session date, based on each child’s start date. Example: the session on 24/12 has 3 children; on 30/12 a child is added with a start date of 31/12, so the session on 31/12 has 4 children and the session on 24/12 still has 3 when reopened. Children on temporary withdrawal from the centre stay in the list with Status Temporary withdrawal, but marking them is not required. Withdrawn children are not in sessions after the day they left the class. Status is the child’s status in the class on the session date, as defined in BR-023. |
| BR-028 | Each child in a session has one attendance result: Not Marked (attendance not taken), Present, Absent or On leave. A child with no result selected stays Not Marked. A child added late to a session with attendance taken is Not Marked; the results of the other children stay unchanged. |
| BR-029 | Present means the child attended; Absent means the child was absent; On leave means the child was absent with approved leave. If a child has an approved leave request on the session date, the system fills in On leave automatically; the person taking attendance can change it to another result before saving. When Save is selected, On leave results filled in automatically are saved together with the other children. If a leave request is approved after attendance has been saved, the saved result stays unchanged. |
| BR-030 | Mark all as sets one result for every child in the session, except: children with an approved leave request are On leave; children on temporary withdrawal stay unchanged; children locked under BR-025 stay unchanged. Example: a session has 9 children, 2 with leave requests and 1 on temporary withdrawal; when Present is selected, 6 children are Present, 2 are On leave and the child on temporary withdrawal stays Not Marked. |
| BR-031 | Editing a child’s saved result requires a reason, including when the HQ Enrichment team or HQ Admin makes the change. Marking a child who has no result for the first time does not require a reason. A saved result cannot be changed back to Not Marked. |
| BR-032 | Enrichment attendance is stored in a separate Enrichment stream and does not count towards centre attendance. |
| BR-033 | A child’s total sessions attended = the number of saved sessions in the class with the result Present, up to today. Absent, On leave and Not Marked are not counted. The total does not depend on the month being viewed and is the same on the Students tab and the Attendance tab. When a result is edited, the total is recalculated from the new value. |

### Validation Rules

| VAL ID | Condition | System Response |
|---|---|---|
| VAL-028 | The selected month has no sessions; the selected session has no children. | No attendance action is available. Show: “No sessions this month.” or “No students for this session.” |
| VAL-029 | The session date is after today. | Attendance cannot be opened. Show: “Attendance opens on the day of the session.” |
| VAL-030 | Save is selected without marking any child, and the session has no saved results. | Do not save. Show: “Mark at least one child.” |
| VAL-031 | A saved result is edited without entering a reason. | Do not save. Show: “Enter a reason for the change.” |
| VAL-032 | A child’s saved result is changed back to Not Marked. | Do not save. Show under the child: “Choose a value from the list.” |
| VAL-033 | The Enrichment Trainer saves a change to a saved result after the session has ended. | Do not save. Show: “The session has ended. Contact HQ to correct attendance.” |

### UI References

| Screen ID / Version | Reference / Link |
|---|---|
| BBA-208: UI-US-004-01 - Class attendance | Attendance tab of the class |
| BBA-208: UI-US-004-02 - Session register | Take attendance or Edit attendance button |

### UI Components / Field Specification

| Field / Component | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| **Attendance tab** |  |  |  |  |  |
| Month | Month picker | — | Current month | FR-017; VAL-028 | Filters the session list. |
| Session | Select | — | The latest session in the month that is not after today; otherwise the first session of the month | FR-017; BR-026 | Date and time slot of the session. |
| Children in the session | Table | — | Child name A–Z | FR-020; BR-027; BR-028; BR-033 | Columns: Child name (with the child’s allergies in red), Main class, Status, Sessions attended in class, Attendance. If a child has no result, Attendance is Not Marked, or On leave when there is an approved leave request. |
| Take attendance / Edit attendance | Button | — | By permission, session date and the children’s results | BR-025; VAL-029 | Opens the attendance form of the session. Take attendance is shown while some children are not marked, not counting children on temporary withdrawal. Edit attendance is shown when all of them are marked. Edit attendance is hidden from the Enrichment Trainer after the session has ended. |
| **Session register form** |  |  |  |  |  |
| Class / Session | Text | — | The selected session | FR-018 | Class name; date and time slot. Read-only. |
| Students | Table | — | Child name A–Z | FR-018 | Number of children in the session; Child name (with allergies), Main class, Status, Attendance. |
| Attendance | Single select | — | Saved result; Not Marked; On leave when there is an approved leave request | BR-025; BR-028; BR-029; VAL-030; VAL-032 | Not Marked, Present, Absent, On leave. Selected for each child; a child left as Not Marked can be marked later. Read-only for the Enrichment Trainer once the session has ended and the child has a result. |
| Mark all as | Single select | — | Blank | FR-019; BR-030 | Present, Absent, On leave. Sets one result as defined in BR-030; each child can still be changed before saving. |
| Reason for change | Multiline text | Yes, when editing a saved result | Blank | BR-031; VAL-031 | Reason for editing attendance. Shown when the session has saved results that the user can edit. |
| Cancel / Save | Button | — | — | FR-018; FR-021 | Cancel does not save; Save saves the attendance. |
| History | List | — | Newest first | FR-022 | On the History tab of the class: who took attendance, who edited it, time, old value, new value and reason. |

### Data and Audit

| ID | Requirement |
|---|---|
| DATA-004 | Store attendance by class ID, session ID and the child’s enrolment ID in the Enrichment stream: Present / Absent / On leave, the user who took attendance and the time. Record history for each edit: user, time, old value, new value and reason. |
| DATA-005 | Read from the class in DATA-002: centre, trainer, session dates and times, Active / Closed status and closing date. Read the child’s approved leave requests and temporary withdrawal period at the centre. |

### Acceptance Criteria

| AC ID | Given | When | Then | Related Rules |
|---|---|---|---|---|
| AC-077 | Mandarin Explorers runs on Tuesdays 15:30–16:15. Today is 13/01/2027. | Mei Ling Chua opens the Attendance tab for 01/2027. | Session has 4 sessions: 05/01, 12/01, 19/01 and 26/01/2027, at 15:30–16:15; the session on 12/01/2027 is selected by default. | FR-017; BR-026; DATA-005 |
| AC-078 | Ethan attends Mandarin Explorers and has a milk allergy on record. | Mei Ling Chua opens a session that includes Ethan and the attendance form of that session. | The milk allergy is shown under Ethan’s name in both places. | FR-017; FR-018 |
| AC-079 | The session on 12/01/2027 has 4 children and attendance has not been taken. | Mei Ling Chua selects Mark all as Present, changes Noah to Absent and selects Save. | 3 children are Present and Noah is Absent; Take attendance is no longer shown; total sessions attended increases by 1 for each of the 3 children and is unchanged for Noah; the session on 05/01/2027 is unchanged; the history has the user who took attendance and the time. | FR-018; FR-019; FR-022; FR-023; BR-028; DATA-004 |
| AC-080 | The session on 19/01/2027 runs 15:30–16:15, has 4 children and attendance has not been taken. The current time is 15:40 on the same day. | Mei Ling Chua only marks Ethan Present and selects Save. | Ethan is Present and Ethan’s total sessions attended increases by 1; the other 3 children are Not Marked; Take attendance is still shown. | FR-018; BR-028 |
| AC-081 | The session on 19/01/2027 has 4 children and attendance has not been taken; Grace has an approved leave request for 19/01/2027. | Mei Ling Chua opens the session, selects Take attendance, selects Mark all as Present and selects Save. | Before attendance is taken, Grace is On leave and the other 3 children are Not Marked. After saving, the 3 children are Present and Grace is On leave; Grace’s total sessions attended is unchanged. | FR-019; FR-020; BR-028; BR-029; BR-030; BR-033 |
| AC-082 | The session on 12/01/2027 runs 15:30–16:15, attendance is saved and Noah is Absent. The current time is 16:00 on the same day. | Mei Ling Chua changes Noah to Present, enters the reason “Recorded by mistake” and selects Save. | Noah is Present; the history has the user, the time, Absent → Present and “Recorded by mistake”. | FR-021; FR-022; BR-031; DATA-004 |
| AC-083 | The session on 12/01/2027 runs 15:30–16:15 and attendance is saved. The current time is 16:16 on the same day. | Mei Ling Chua, then the HQ Enrichment team, open this session. | Mei Ling Chua does not have Edit attendance; the HQ Enrichment team has Edit attendance and can make changes. | FR-021; BR-025 |
| AC-084 | Amira has 4 saved sessions in the class: Present, Present, Absent, On leave. | Open the Students tab and the Attendance tab. | Amira’s total sessions attended is 2 on both tabs. | FR-023; BR-033 |
| AC-085 | Art Studio was closed on 26/02/2027 and attendance for the session on 19/02/2027 has not been taken. Today is 01/03/2027. | The Enrichment Trainer of the class marks all the children and selects Save, then reopens the session; HQ Admin opens the same session. | The attendance is saved; the Enrichment Trainer does not have Edit attendance; HQ Admin has Edit attendance and can make changes. | BR-013; BR-025 |
| AC-086 | Mandarin Explorers runs on Tuesdays and the session on 19/01/2027 has 4 children. Rayyan is on temporary withdrawal from the centre from 18/01/2027 to 24/01/2027. Today is 19/01/2027. | Mei Ling Chua opens the session on 19/01/2027, selects Mark all as Present and selects Save, then opens the session on 26/01/2027. | The session on 19/01/2027 includes Rayyan with Status Temporary withdrawal and Attendance Not Marked; the other 3 children are Present; Take attendance is no longer shown. The session on 26/01/2027 includes Rayyan with Status Inprocess. | BR-023; BR-027; BR-028; BR-030 |
| AC-087 | Ethan leaves Mandarin Explorers with End date 26/01/2027. | Open the session on 26/01/2027 and the session on 02/02/2027. | The session on 26/01/2027 includes Ethan; the session on 02/02/2027 does not. | BR-024; BR-027 |
| AC-088 | The session of Mandarin Explorers on 12/01/2027 has passed and attendance has not been taken. | The HQ Enrichment team, HQ Admin, then a view-only user open this session. | The HQ Enrichment team and HQ Admin have Take attendance; the view-only user does not. | BR-025 |
| AC-089 | The session on 12/01/2027 ran 15:30–16:15 and attendance has not been taken. The current time is 17:00 on the same day. | Mei Ling Chua selects Take attendance, marks all the children and selects Save, then reopens the session. | The attendance is saved; Mei Ling Chua does not have Edit attendance. | BR-025 |
| AC-090 | The session on 12/01/2027 ran 15:30–16:15 with 4 children; during the session, Mei Ling Chua saved Ethan as Present and Noah as Absent. The current time is 17:00 on the same day. | Mei Ling Chua selects Take attendance, selects Mark all as Present and selects Save, then reopens the session. | Ethan and Noah are read-only and keep their previous results; the other 2 children are Present; Mei Ling Chua does not have Edit attendance. | BR-025; BR-030 |
| AC-091 | As in AC-090, before Mei Ling Chua marks the remaining children. | The HQ Enrichment team opens the session, changes Noah to Present, marks the other 2 children, leaves the reason blank and selects Save, then enters a reason and selects Save. | The first attempt is not saved and shows “Enter a reason for the change.” The second attempt is saved; the history has Absent → Present for Noah, the reason, the user and the time. | BR-025; BR-031; VAL-031 |
| AC-092 | The session on 12/01/2027 ran 15:30–16:15, attendance is saved and 3 children are Present. On 13/01/2027, the HQ Enrichment team adds Zara to the class with Start date 12/01/2027. | Mei Ling Chua opens the session on 12/01/2027, selects Take attendance, marks Zara Present and selects Save. | Before saving: Zara is Not Marked and can be marked; the other 3 children are Present and read-only; the Reason for change field is not shown. After saving: Zara is Present; Mei Ling Chua does not have Edit attendance. | BR-025; BR-028; BR-031 |
| AC-093 | Swimming runs on Mondays and Wednesdays with Exclude public holidays on; End date is 12/03/2027; 08/02/2027 was a Public Holiday when the class was created. | The user opens the Attendance tab for 02/2027, then for 03/2027. | 02/2027 has no session on 08/02/2027; 03/2027 has a session on 15/03/2027. | BR-026 |
| AC-094 | The class runs on Thursdays and the session on 24/12/2026 has 3 children. On 30/12/2026, a child is added to the class with Start date 31/12/2026. | Open the session on 31/12/2026, then reopen the session on 24/12/2026. | The session on 31/12/2026 has 4 children; the session on 24/12/2026 has 3 children. | BR-027 |
| AC-095 | As in AC-081; Grace still attends on 19/01/2027. | Mei Ling Chua changes Grace from On leave to Present, marks the other children and selects Save. | Grace is Present; Grace’s total sessions attended increases by 1. | BR-029; BR-033 |
| AC-096 | Ethan was present at the centre on 12/01/2027 and Absent from the Mandarin Explorers session on the same day. | View the centre attendance for 12/01/2027. | Ethan is present; the centre attendance data is unchanged. | BR-032 |
| AC-097 | Attendance for the session on 12/01/2027 is saved, Amira is Present and Amira’s total sessions attended is 3. | HQ Admin changes Amira to Absent, enters a reason and selects Save. | Total sessions attended is 2; the class schedule is unchanged. | BR-033 |
| AC-098 | Attendance for the session on 12/01/2027 is saved. | HQ Admin selects Edit attendance, enters a reason, does not change any child’s result and selects Save. | The form closes and “No changes to save.” is shown; the history has no new entry. | VAL-017 |
| AC-099 | Swimming starts on 04/01/2027. | The user selects the month 12/2026. | “No sessions this month.” is shown; Take attendance is not available. | VAL-028 |
| AC-100 | Mandarin Explorers has a session on 05/01/2027; all the children in the class start from 12/01/2027. | Mei Ling Chua selects the session on 05/01/2027. | “No students for this session.” is shown; Take attendance is not available. | VAL-028 |
| AC-101 | Today is 13/01/2027. | Mei Ling Chua, then HQ Admin, select the session on 19/01/2027. | Neither can take attendance; “Attendance opens on the day of the session.” is shown. | VAL-029 |
| AC-102 | The session on 19/01/2027 has no saved results and no child has a leave request. | Mei Ling Chua selects Take attendance, does not mark any child and selects Save. | Not saved; “Mark at least one child.” is shown. | VAL-030 |
| AC-103 | Attendance for the session on 12/01/2027 is saved and the session is in progress. | Mei Ling Chua changes Noah to Present, leaves the reason blank and selects Save. | Not saved; “Enter a reason for the change.” is shown. | VAL-031 |
| AC-104 | Attendance for the session on 12/01/2027 is saved, Noah is Absent and the session is in progress. | Mei Ling Chua changes Noah back to Not Marked, enters a reason and selects Save. | Not saved; “Choose a value from the list.” is shown under Noah. | VAL-032 |
| AC-105 | At 16:10, during the 15:30–16:15 session, Mei Ling Chua opens the Edit attendance form and changes Noah from Absent to Present. | Mei Ling Chua selects Save at 16:16. | Not saved; “The session has ended. Contact HQ to correct attendance.” is shown. | VAL-033 |

# 7. Glossary

| Term | Definition in This FRS |
|---|---|
| Enrichment class (Course / Class) | An enrichment class of a centre in a term, for one level or all levels, with weekdays, class time, trainer, classroom, capacity and fee item. On screen, the class list is on the Courses tab. |
| Enrolment | A child attending an Enrichment class from a start date to an end date. |
| Session | One occurrence of the class on a specific date. |
| Class period | From the start date of the class to the date of the last saved session. |
| Trainer | The Enrichment Trainer in charge of the class. |
| Fee item | A charge created by Finance in Fees & Payments, with a code, category, unit and prices by effective date. |
| Main class | The child’s main class at the centre. |
| Not Marked / Present / Absent / On leave | Attendance not taken / attended / absent / absent with an approved leave request. |
| Enrichment stream | Enrichment attendance data, separate from centre attendance. |
