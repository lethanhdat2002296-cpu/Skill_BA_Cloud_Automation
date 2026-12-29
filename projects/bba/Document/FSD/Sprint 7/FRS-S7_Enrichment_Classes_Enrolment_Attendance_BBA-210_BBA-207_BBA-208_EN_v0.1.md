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

The HQ Enrichment team opens Enrichment classes from the Enrichment programmes of each centre and manages them by term: schedule, trainer, classroom, capacity and fee item, and enrols children in classes. Attendance is taken for each session of the class. Enrichment attendance is kept separately and does not count towards centre attendance.

# 3. Scope

| In Scope | Out of Scope |
|---|---|
| **Enrichment classes (BBA-210):** view, search, filter, create, edit and close classes; build the class schedule and set own times for individual sessions; prevent classroom and trainer clashes; select a fee item; history of each class and general history.<br>**Child enrolment (BBA-207):** add children one by one, import a list of children, edit and end enrolments; status of each child in the class.<br>**Attendance (BBA-208):** select a session by month, mark Present / Absent child by child or in bulk, edit attendance, total sessions attended, history. | Accepting children from outside the class for a trial session; scheduling make-up sessions, counting and deducting sessions owed.<br>Showing Enrichment classes on the child record (BBA-67).<br>Calculating fees per child, creating charges by period and sending them for invoicing (BBA-209).<br>Creating fee items and setting prices (BBA-84).<br>Setting up academic years and terms.<br>Setting up Enrichment programmes (Enrichment programme CRUD document).<br>Moving a session to another date by the user; exporting lists; enrolling from the Parents App; approving enrolment requests. |

# 4. Actors, Roles and Access

| Actor | Scope | Permissions / Responsibilities |
|---|---|---|
| HQ Enrichment team | All Enrichment classes. | View, create, edit and close classes; add, import, edit and end child enrolments; mark and edit attendance. |
| HQ Admin | All Enrichment classes. | All permissions of the HQ Enrichment team. |
| Enrichment Trainer | Assigned Enrichment classes. | View classes and enrolments; mark and edit attendance for their own classes. |
| View-only users | All Enrichment classes. | View classes, enrolments, attendance and history. |
| System | All Enrichment classes and enrolments. | Suggest and build the schedule, determine the class status, calculate total sessions attended, record history. |

# 5. Feature Overview and Breakdown

| **Module** | **Feature** | **Description** | **User Story** |
|---|---|---|---|
| **Enrichment classes** | View Enrichment classes | List, search, filters, overview and history. | US-001 |
| Enrichment classes | Create, edit and close classes | Programme, class details, term, schedule, time of each session, capacity, fee item. | US-002 |
| **Enrichment enrolment** | Enrol children in a class | Add, import, edit and end enrolments; the child’s status in the class. | US-003 |
| **Enrichment attendance** | Take attendance by session | Select a session, take and edit attendance, total sessions attended, history. | US-004 |

# 6. Functional Requirements by User Story

## 6.1 BBA-210: US-001 - View Enrichment classes

### User Story

As a member of the HQ Enrichment team, I want to view the Enrichment classes of each centre by term, so that I know which classes are running, when they run, who teaches them and how many children they have.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-001 | View the list of Enrichment classes; search and filter the list. |
| FR-002 | View the overview of a class (Overview tab) and its change history. |
| FR-003 | View the general history of Enrichment classes. |

### Functional Flow - Main

1\. The user opens Learning › Enrichment, tab Enrichment classes. The system shows the list of classes (FR-001, BR-001, BR-002).
2\. The user searches or filters the list (FR-001).
3\. The user selects a class. The system opens the Overview tab with the class details and the schedule of each session (FR-002, BR-004).
4\. The user switches to the Students, Attendance or History tab when needed (FR-002, BR-003).

### Functional Flow - Alternative

1\. The user opens the History tab on the list screen to view the general history (FR-003, BR-003).

### Functional Flow - Exceptions

1\. No class matches the search or filters. The system shows an empty list (VAL-001).
2\. The class has no sessions. The system shows a message in Class schedule (FR-002, BR-004).

### Business Rules

| BR ID | Rule |
|---|---|
| BR-001 | The HQ Enrichment team and HQ Admin create, edit and close classes. Trainers only view the classes assigned to them. View-only users see all classes and do not create, edit or close them. Classes cannot be deleted; a class that is no longer used is closed. |
| BR-002 | Each row in the list is one class at one centre in one term. By default the list is sorted by class name A–Z; select a column heading to sort by that column. Pagination is 20 / 50 / 100 rows. |
| BR-003 | The history of a class covers changes to the class, its enrolments and its attendance. The general history covers all classes the user can view. The newest entry is shown first. |
| BR-004 | The Overview tab opens first when a class is selected. It is view-only and has two parts. Class details shows the information of the class. Class schedule lists every session of the class by date, one row per session; the number of rows equals the Sessions column in the list. A session with its own time shows that time. A closed class only has sessions up to the closing date. Overview does not show the fee item or price. |

### Validation Rules

| VAL ID | Condition | System Response |
|---|---|---|
| VAL-001 | No data matches the search or filters. | Show an empty list with the message “No matching records”. |

### UI References

| Screen ID / Version | Reference / Link |
|---|---|
| BBA-210: UI-US-001-01 - Enrichment classes | Learning › Enrichment, tab Enrichment classes: https://prototypeweb-six.vercel.app/index.html?sprint=7&tab=enrichment |
| BBA-210: UI-US-001-02 - Enrichment overview | Select the class name, or ⋯ › View; Overview tab |
| BBA-210: UI-US-001-03 - Enrichment history | History tab on the list screen, or History tab of the class |

### UI Components / Field Specification

| Field / Component | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| **Enrichment classes screen** |  |  |  |  |  |
| Search | Search box | — | Blank | FR-001 | Search by class name, trainer, centre, brand or classroom. |
| Brand / Centre / Term / Status / Level filters | Select | — | All | FR-001 | Filters apply together. When a Brand is selected, the Centre list only shows centres of that brand. Changing Brand or Centre resets Term to All. Status has the four values in BR-015. Filtering by Level shows the classes that include that level. |
| Class table | Table | — | As in BR-002 | BR-002 | Columns: Class name, Centre (with brand), Classroom, Term, Weekdays, From, To, Trainer, Sessions, Students, Status, Created by, Created on, Actions. Sessions is the total number of sessions of the class and equals the number of rows of Class schedule on Overview. A class without a classroom shows “—” in Classroom. A class with sessions that have their own time shows the Custom times label under Weekdays. |
| Total | Text | — | Number of classes matching the filters | FR-001 | Total number of classes in the list. |
| Actions | Menu | — | By permission and class status | BR-001; BR-015 | View, Close class. Close class is only available for Not started or In progress classes. |
| Create Enrichment | Button | — | Shown to users with permission | BR-001 | Opens the create class form in US-002. |
| **Enrichment overview screen** |  |  |  |  |  |
| All classes | Link | — | — | FR-001 | Returns to the list and keeps the current search and filters. |
| Heading | Text | — | — | FR-002 | Class name; centre and term; class status. |
| Tab | Tab | — | Overview | FR-002 | Overview, Students, Attendance, History. |
| Edit | Button | — | Not started or In progress classes; available on every tab | BR-001; BR-015 | Opens the edit class form in US-002. |
| Class details | Table | — | Read-only | FR-002; BR-004 | Class name, Programme name, Type, Brand, Centre, Level, Classroom, Trainer, Description, Created by, Created on. Level is the levels of the class or All levels. A class without a classroom shows “—” in Classroom. Description is taken from the programme. |
| Class schedule | Table | — | Read-only; by session date | FR-002; BR-004; BR-008; BR-010 | Each row is one session: Session (number), Date, Weekdays, From, To. If the class has no sessions, “There are no sessions in this date range.” is shown. |
| **Enrichment history screen** |  |  |  |  |  |
| History | Table | — | Newest first | FR-002; FR-003; BR-003 | Columns: When, Centre, Class name, Record, Action, Details, By; the history inside a class has no Centre and Class name columns. Search; filter by Action. The general history also has Brand, Centre and Term filters. |

### Data and Audit

| ID | Requirement |
|---|---|
| DATA-001 | Read Enrichment classes from DATA-002, enrolments from DATA-003, attendance from DATA-004 and the history of these three data types. |

### Acceptance Criteria

| AC ID | Given | When | Then | Related Rules |
|---|---|---|---|---|
| AC-001 | Small Wonder Tampines has three classes: Speech & Drama, Mandarin Explorers and Art Studio. | The HQ Enrichment team opens the Enrichment classes tab. | The list shows Art Studio, Mandarin Explorers, Speech & Drama in that order, with all the columns in Class table. | FR-001; BR-002 |
| AC-002 | Mandarin Explorers uses the classroom Language room. | The HQ Enrichment team searches for “language”. | The list includes Mandarin Explorers. | FR-001 |
| AC-003 | Swimming has 20 sessions in the classroom Partner pool. Art Studio has 10 sessions and no classroom entered. | The HQ Enrichment team opens the Enrichment classes tab, then opens the Swimming class. | The Swimming row shows Classroom Partner pool and Sessions 20; the Art Studio row shows Classroom “—” and Sessions 10; Class schedule on the Overview of Swimming has 20 rows. | FR-001; FR-002; BR-004 |
| AC-004 | Mandarin Explorers runs at Small Wonder Tampines and Small Wonder Bukit Timah; the list is filtered by Term 1 · 2027. | The HQ Enrichment team filters Centre = Small Wonder Tampines. | The list only shows classes at Small Wonder Tampines; Term resets to All. | FR-001 |
| AC-005 | Mandarin Explorers belongs to the Mandarin programme and runs on Tuesday 15:30–16:15 in Studio 1 with 10 sessions. | The HQ Enrichment team opens Mandarin Explorers. | The Overview tab shows all the fields in Class details, with Programme name Mandarin; Class schedule has 10 rows, each with date, weekday and time; no fee item or price is shown. | FR-002; BR-004; DATA-001 |
| AC-006 | Mandarin Explorers runs on Tuesday 15:30–16:15; the session on 19/01/2027 has its own time 16:30–17:15. | The HQ Enrichment team opens Mandarin Explorers. | In Class schedule, the 19/01/2027 row has From 16:30 and To 17:15; the other rows have 15:30 and 16:15. | FR-002; BR-004; BR-010 |
| AC-007 | Swimming starts on 04/01/2027; the HQ Enrichment team closed the class on 30/12/2026. | The HQ Enrichment team opens the Swimming class. | The status is Closed and there is no Edit; Class details shows all the fields; Class schedule shows “There are no sessions in this date range.” | FR-002; BR-004 |
| AC-008 | The trainer of Swimming is Daniel Wong. | The HQ Enrichment team changes Trainer to Mei Ling Chua, selects Save, then opens the History tab of Swimming. | The top entry is the Trainer change: who made it, when, Daniel Wong → Mei Ling Chua. | FR-002; BR-003 |
| AC-009 | The HQ Enrichment team has created, edited and then closed the Creative Movement class. | The HQ Enrichment team opens the History tab on the list screen. | The create, edit and close entries of Creative Movement are all shown, with the close entry at the top, each with its time and the person who did it. | FR-003; BR-003 |
| AC-010 | The user is view-only; the Swimming class is In progress. | The user opens the Enrichment classes tab and the Swimming class; then HQ Admin opens the ⋯ menu of Swimming. | The view-only user sees all classes, without Create Enrichment, Edit or Close class. HQ Admin has View and Close class; there is no Delete. | BR-001 |
| AC-011 | Mei Ling Chua is assigned to Mandarin Explorers and not to Speech & Drama. | Mei Ling Chua opens the Enrichment classes tab. | Mandarin Explorers is shown; Speech & Drama is not. | BR-001 |
| AC-012 | No class has a name, trainer, centre or brand containing “abc”. | The HQ Enrichment team searches for “abc”. | The list is empty and shows “No matching records”. | VAL-001 |

## 6.2 BBA-210: US-002 - Create, edit and close Enrichment classes

### User Story

As a member of the HQ Enrichment team, I want to open and manage Enrichment classes from the programmes of each centre by term, so that the schedule, number of sessions, capacity and fee item are correct when children are enrolled and attendance is taken.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-004 | Create an Enrichment class. |
| FR-005 | Suggest and build the schedule from the term, start date, end date, weekdays, number of sessions and Public Holidays. |
| FR-006 | Set an own time for individual sessions. |
| FR-007 | Prevent two classes from using the same classroom or the same trainer on the same day at the same time. |
| FR-008 | Select a fee item; show the price. |
| FR-009 | Edit a class that is not closed and has not ended. |
| FR-010 | Close a class with a reason. |

### Functional Flow - Main

1\. The user selects Create Enrichment (FR-004, BR-001).
2\. The user enters the class name and selects the centre, Enrichment programme, level, trainer, classroom, term, capacity, weekdays and class time (BR-005, BR-006, BR-007).
3\. The system suggests the start date, end date and number of sessions, and shows the date of the last session. The user keeps or changes them (FR-005, BR-008, BR-009).
4\. The user sets an own time for one or more sessions when needed (FR-006, BR-010).
5\. The user selects a fee item. The system shows the price (FR-008, BR-013, BR-014).
6\. The user selects Save. The system checks for classroom and trainer clashes, saves the class, opens it and records the history (FR-004, FR-007, BR-011, BR-012, BR-015).

### Functional Flow - Alternative

1\. The user selects Edit, changes the details and selects Save. The system saves the changes and records the history (FR-009, BR-016).
2\. The user selects Close class, enters a reason and confirms. The system closes the class (FR-010, BR-017, BR-018).
3\. The user increases the number of sessions beyond the end date. The system moves the end date automatically and still allows saving (BR-008, VAL-015).
4\. The fee item has no effective price. The system shows a warning and still allows saving (BR-014, VAL-016).
5\. The user selects Cancel. The system does not change any data (FR-004, FR-009, FR-010).

### Functional Flow - Exceptions

1\. A required field is missing or a value is invalid. The system does not save and shows the error at the field (VAL-002, VAL-004, VAL-005, VAL-006, VAL-008).
2\. The class name already exists in the same centre and term. The system does not save and shows an error (VAL-003).
3\. The start date or end date is invalid. The system does not save and shows an error (VAL-009, VAL-010).
4\. The new capacity is lower than the number of places taken. The system does not save and shows an error (VAL-007).
5\. There is no class day between the start date and the end date. The system does not save and shows an error (VAL-011).
6\. The new number of sessions removes a session with recorded attendance, or ends the class before a child’s start date. The system does not save and shows an error (VAL-012).
7\. The classroom is already used by another class on the same day at the same time. The system does not save, names the class using the classroom and suggests an available date (VAL-013).
8\. The trainer already has another class on the same day at the same time. The system does not save and names the clashing class (VAL-014).
9\. The user selects Save without changing anything. The system does not save and shows a message (VAL-017).

### Business Rules

| BR ID | Rule |
|---|---|
| BR-005 | Each class belongs to one Enrichment programme of the centre. The list only shows Active programmes of the selected centre. One programme can have many classes. When a class is edited, its programme is still shown and can be kept even if it is now Inactive. The class description is taken from the programme; level, trainer and fee item are selected for each class. |
| BR-006 | Terms come from the academic year of the centre; a centre without its own academic year uses the general academic year of the brand. The create form does not show terms that have ended. |
| BR-007 | Each class has one or more levels, or All levels when it is open to every level. All levels cannot be combined with other levels. The list of levels is configurable and has 6 levels by default: Infant Care, Playgroup, Pre-Nursery, Nursery, K1, K2. The form only shows All levels and the levels offered by the selected centre. |
| BR-008 | When a term is selected, the system suggests the start date as the first day of the term, or the day after the class creation date if the term has already started; the end date as the last day of the term; and the number of sessions as the number of class days in that period on the selected weekdays. The user can change all three. When the dates, weekdays, term or public holiday option change, the number of sessions is suggested again. If the user enters more sessions than suggested, the end date moves automatically to the date of the last session, even beyond the term. Example: a Monday class from 08/12 to 31/12 is suggested 3 sessions on 14/12, 21/12, 28/12; entering 4 sessions makes the end date 04/01. Each class day has one session. |
| BR-009 | The Exclude public holidays option is on by default. The class has no session on a Public Holiday of the country of the centre, and the suggested number of sessions does not count those days. Example: a Monday, Wednesday and Friday class from 31/08 to 11/09 with a holiday on 02/09 is suggested 5 sessions; entering 6 sessions puts the last session on 14/09. When the option is off, the class still runs on public holidays. |
| BR-010 | Each session uses the class time, unless it has its own time. The user changes the time of one session, or selects several sessions (one by one, all, or by weekday) and sets the time once. A session with its own time shows the Own time label and can be returned to the class time. When a class is edited, sessions up to and including today and sessions with recorded attendance cannot change time. Example: a class runs 09:00–10:00 and the session on 13/01 is set to 14:00–15:00; the other sessions still run 09:00–10:00. |
| BR-011 | Within the same centre, two classes cannot use the same classroom on the same day at overlapping times. The system compares the date and time of each session, including own times; when a class is edited, only sessions after today are compared. Example: classroom A already has a class on Tuesday and Thursday 09:00–10:00. A new class in the same period at 09:30–10:30 in classroom A cannot be saved; at 10:00–11:00, or in classroom B, it can be saved. The classroom becomes free after the last session of the class using it, or when that class is closed. If no classroom is entered, no check is made. |
| BR-012 | A trainer cannot teach two classes on the same day at overlapping times, even in different classrooms or different centres. Sessions are compared one by one in the same way as BR-011. Two back-to-back sessions, such as 09:00–10:00 and 10:00–11:00, are not a clash. |
| BR-013 | Fee items are created in Fees & Payments (BBA-84); the class form only selects a fee item and does not accept an amount. The list only shows Active fee items in the Enrichment category that belong to the centre or are shared (Global). The class is charged by the unit of the selected fee item. If the centre changes and the fee item no longer matches, the system clears the selected fee item. |
| BR-014 | The system shows the price of the fee item currently in effect, excluding tax, in the currency of the country. If the class has one level, the price is taken for that level; if the class has several levels or All levels, it is taken for the level of each child. If both a centre price and a brand price exist, the centre price is used. The screen does not show the date of the price check. When the price differs between children, because the class has several levels with prices by level or because prices are set by programme type or nationality, “Varies by child” is shown. When no price is in effect, “No effective price” is shown. |
| BR-015 | Class status, checked in this order: Closed is a class that has been closed; Not started is before the start date; Ended is after the date of the last session; otherwise the class is In progress. The list, the filter and the class page use the same status. |
| BR-016 | Once a class has enrolments or attendance, Centre, Level, Term, Start date and Fee item are locked; the HQ Enrichment team and HQ Admin can still edit the other fields. If Finance deactivates the fee item, the class keeps it, it cannot be changed and no new children can be added. When the weekdays, class time or public holiday option change, the new schedule applies from the next day. Ended and Closed classes cannot be edited. Example: on 13/01 the class moves from Tuesday to Thursday; past Tuesday sessions stay as they are, and from 14/01 the class runs on Thursday. |
| BR-017 | A Not started or In progress class can be closed, and a reason is required. Closing takes effect immediately; the closing date is the last class day and there are no sessions after it. Children still in the class end on the closing date with status Finished; children with an earlier end date keep it. Recorded attendance is kept. The closing reason is recorded in the history of the class and of each child who ends with the class. Past sessions of the class can still have attendance marked and edited under BR-029. |
| BR-018 | “Today” and class times follow the local time of the country where the centre is located. |

### Validation Rules

| VAL ID | Condition | System Response |
|---|---|---|
| VAL-002 | A required field of the class form is missing, or the closing reason is missing. | Do not save. Show under the field: “This field is required.” |
| VAL-003 | A class with the same name, centre and term already exists, ignoring upper and lower case. When editing, the class is not compared with itself. | Do not save. Show: “This class already exists for this centre and term.” |
| VAL-004 | Centre, Level or Trainer is not in the list. | Do not save. Show under the field: “Choose a value from the list.” |
| VAL-005 | The fee item is not in the list defined in BR-013. | Do not save. Show under Fee item: “Choose a valid fee item.” |
| VAL-006 | Capacity or Number of sessions is not a whole number of 1 or more. | Do not save. Show: “Enter a whole number of 1 or more.” |
| VAL-007 | Capacity is lower than the number of places taken at any point in the class. | Do not save. Show: “Capacity cannot be lower than existing enrolment.” |
| VAL-008 | The end time is not after the start time, for the class time or for the own time of a session. | Do not save. Show: “End time must be after start time.” |
| VAL-009 | The start date is outside the selected term, or is not after the class creation date. | Do not save. Show under Start date: “Start date must be within the selected term.” or “Start date must be after the class creation date.” |
| VAL-010 | The end date entered by the user is outside the selected term, or is before the start date. | Do not save. Show under End date: “End date must be within the selected term.” or “The end date cannot be before the start date.” |
| VAL-011 | No date between the start date and the end date falls on a selected weekday. | Do not save. Show: “No sessions remain. Choose another term or weekday.” |
| VAL-012 | The new last session is before a session with recorded attendance, or before the start date of a child in the class. | Do not save. Show: “Keep all sessions with recorded attendance.” or “The last session cannot be before a student’s start date.” |
| VAL-013 | The classroom is already used by another class under BR-011. | Do not save. Show under Classroom: “This classroom is already used by {name} on {date}, {time}. Choose another classroom, date or time.” When creating a class, if a date is still available before End date, show: “… Choose another classroom or time, or start from {date}.” |
| VAL-014 | The trainer already has another class under BR-012. | Do not save. Show under Trainer: “This trainer already teaches {name} on {date} from {time} to {time}. Choose another time or trainer.” |
| VAL-015 | Public holidays are skipped, or the date of the last session is after the selected term. | Saving is still allowed. Show under the number of sessions: “Public holidays skipped: {dates}.” and “Ends after the selected term.” |
| VAL-016 | The fee item has no effective price for the centre. | Show a warning and still allow saving. Show under Fee item: “Check the price dates and applicable criteria in the price book.” with the link View price book. |
| VAL-017 | Save is selected when editing a class, an enrolment or attendance and no value has changed. | Do not save and do not record history. Show: “No changes to save.” The class edit form and the enrolment edit form close. |

### UI References

| Screen ID / Version | Reference / Link |
|---|---|
| BBA-210: UI-US-002-01 - Create / Edit Enrichment | Create Enrichment button on the list screen; Edit button on the class page |
| BBA-210: UI-US-002-02 - Close class | ⋯ › Close class on the list screen |

### UI Components / Field Specification

| Field / Component | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| **Form Create / Edit Enrichment** |  |  |  |  |  |
| Class name | Text input | Yes | Blank | VAL-002; VAL-003 | Maximum 150 characters; leading and trailing spaces are removed. |
| Type | Select | Yes | Enrichment | VAL-002 | Currently has one value: Enrichment. |
| Centre | Searchable select | Yes | Blank | BR-016; VAL-002; VAL-004 | Select one centre; the system takes the Brand, country and currency from the centre. |
| Enrichment programme | Select | Yes | Blank | BR-005; VAL-002 | Active programmes of the centre. Before a Centre is selected, the field is disabled and shows “Select a centre first”. If the centre has no programme, “No active programme at this centre” is shown. An Inactive programme of the class being edited is marked Inactive. |
| Level | Searchable multi-select | Yes | Blank | BR-007; BR-014; BR-016; VAL-002; VAL-004 | Select All levels, or one or more levels in BR-007; each selected level can be removed. There is no list until a Centre is selected. When Centre changes, the system clears the levels the new centre does not offer. When Level changes, the price is shown again. |
| Trainer | Searchable select | Yes | Blank | BR-012; VAL-002; VAL-004; VAL-014 | Select one person from the trainer list. |
| Classroom | Searchable select | No | Blank | BR-011; VAL-013 | Maximum 100 characters. Select from the classrooms already used at the centre, or type a new classroom name. |
| Term | Select | Yes | First term that has not ended | BR-006; BR-016; VAL-002 | Term name with its first and last day. When the term changes, the dates and number of sessions are suggested again. If there is no term, “No terms available” is shown. |
| Capacity | Number | Yes | 12 | VAL-002; VAL-006; VAL-007 | Maximum number of children. |
| Weekdays | Searchable multi-select | Yes | Blank | VAL-002; VAL-011 | The days of the week the class runs; each selected day can be removed. The class schedule is changed here. |
| Start time / End time | Time | Yes | Blank | VAL-002; VAL-008 | Class time; applies to every session without its own time. |
| Start date | Date | Yes | As suggested in BR-008 | BR-008; BR-016; VAL-002; VAL-009 | The date the class starts, within the selected term. Type DD/MM/YYYY or select on the calendar. |
| End date | Date | Yes | As suggested in BR-008 | BR-008; VAL-002; VAL-010 | The date the class ends. Type DD/MM/YYYY or select on the calendar, within the selected term. Moves automatically when the number of sessions increases. |
| Exclude public holidays | Checkbox | — | On | BR-009 | On: no session on public holidays. Off: the class still runs on public holidays. |
| Number of sessions | Number | Yes | As suggested in BR-008 | BR-008; BR-009; VAL-002; VAL-006; VAL-012; VAL-015 | The user can change it. Under the field, the skipped public holidays, the date of the last session and the warning for going beyond the term are shown. |
| Session times | Table | — | Shown once there is a schedule; class time | FR-006; BR-010; VAL-008 | Each row is one session: checkbox, Session, Date, Weekdays, Start time, End time, the Own time label and the button to return to the class time. Sessions whose time cannot change are read-only and have no checkbox. |
| Select several sessions | Button | — | — | BR-010 | All sessions and each weekday, with the number of sessions. Select again to clear. |
| Apply to selected / Use class times | Button | — | Shown when sessions are selected | BR-010; VAL-008 | Apply to selected sets Start time and End time for the selected sessions; Use class times returns the selected sessions to the class time. |
| Fee item | Searchable select | Yes | Blank | BR-013; BR-016; VAL-002; VAL-005 | Search by name or code; each fee item shows its code and unit. If no Centre is selected, the field is disabled and shows “Select a centre first”. If no fee item matches, it shows “No fee item for this centre”. Read-only once the class has enrolments or attendance; if the fee item has been deactivated, the message in VAL-019 is shown under the field. |
| Fee per {unit} | Text | — | From the selected fee item | BR-014; VAL-016 | Read-only. The label follows the unit of the fee item, for example Fee per session, Fee per month, Fee per term. If no fee item is selected, the label is Fee. |
| **Close class dialog** |  |  |  |  |  |
| Close class | Confirmation dialog | — | Shown for Not started or In progress classes | FR-010; BR-017 | Class name, Centre, Last day set to today; a note that closing the class ends its enrolments and keeps recorded attendance; Cancel and Confirm buttons. |
| Reason for closure | Multiline text | Yes | Blank | BR-017; VAL-002 | Reason for closing the class. |
| Cancel / Save | Button | — | — | FR-004; FR-009 | Cancel closes the form without saving; Save saves the class. |

### Data and Audit

| ID | Requirement |
|---|---|
| DATA-002 | Store the class: Class name, Type, programme ID, Brand, Centre, levels, Trainer, Classroom, Term, Start date, End date, Capacity, Weekdays, Start time, End time, Exclude public holidays, skipped public holidays, Number of sessions, fee item ID, created by, class creation date, date and time of each session, closing date, closing reason. Record history for each create, edit and close: who did it, when, old value, new value. |

### Acceptance Criteria

| AC ID | Given | When | Then | Related Rules |
|---|---|---|---|---|
| AC-013 | There is no class named Swimming. Term 1 · 2027 runs from 04/01/2027 to 12/03/2027. No Public Holiday in the term falls on a Monday or Wednesday. Today is 23/12/2026. | The HQ Enrichment team creates the Swimming class at Small Wonder Tampines, programme Swimming, level K1, classroom Partner pool, Term 1 · 2027, Monday and Wednesday, 14:45–15:45, keeps the suggested values, selects the fee item Swimming Enrichment and selects Save. | The suggested values are Start date 04/01/2027, End date 12/03/2027, 20 sessions. The class is saved and the last session is on 10/03/2027; the class is Not started, Capacity is 12, Brand is Small Wonder; the history has a create entry with the creator and time. | FR-004; FR-005; BR-008; BR-015; DATA-002 |
| AC-014 | Small Wonder Tampines already has a class that uses the classroom Drama studio. | The HQ Enrichment team creates a class at this centre and opens the Classroom suggestions, then types “Hall 2” and selects Save. | The suggestions include Drama studio; the class is saved with the classroom Hall 2. | FR-004 |
| AC-015 | The term runs from 01/12/2026 to 31/12/2026. Today is Monday 07/12/2026. | The HQ Enrichment team opens the create form and selects the term and Monday; then enters Number of sessions 4. | The suggested values are Start date 08/12/2026, End date 31/12/2026, 3 sessions on 14/12, 21/12, 28/12/2026. With 4 sessions, End date becomes 04/01/2027 and “Ends after the selected term.” is shown; the class can still be saved. | FR-005; BR-008; VAL-015 |
| AC-016 | The create form for Swimming as in AC-013. | The HQ Enrichment team enters Number of sessions 8. | The last session is on 27/01/2027; End date is still 12/03/2027. | FR-005; BR-008 |
| AC-017 | Term 1 · 2027 runs from 04/01/2027 to 12/03/2027; the only Public Holiday on a Monday or Wednesday is 08/02/2027. Today is 23/12/2026. | The HQ Enrichment team creates a Monday and Wednesday class and keeps the suggested dates; then turns off Exclude public holidays. | When on: 19 sessions are suggested, there is no session on 08/02/2027 and “Public holidays skipped: 08/02/2027.” is shown. When off: 20 sessions are suggested, including a session on 08/02/2027. | FR-005; BR-009; VAL-015 |
| AC-018 | Swimming runs on Monday and Wednesday, 09:00–10:00, has 20 sessions and has not started. | The HQ Enrichment team opens Edit, selects every Wednesday session with the Wednesday button, sets 14:00–15:00, selects Apply to selected and Save. | The 10 Wednesday sessions run 14:00–15:00 and the 10 Monday sessions still run 09:00–10:00; Overview and the Session list on the Attendance tab use the new time; the class list shows the Custom times label. | FR-006; BR-010 |
| AC-019 | Small Wonder Tampines has the Ballet class in Studio 1 with trainer Daphne Soh, Tuesday and Thursday, 09:00–10:00, from 05/01/2027 to 28/01/2027. | The HQ Enrichment team creates the Yoga class in Studio 1 with trainer Amy Lim, Tuesday and Thursday, Start date 05/01/2027, End date 28/01/2027, at 09:30–10:30; then changes the time to 10:00–11:00. | The first attempt is not saved, and the message says the classroom is used by Ballet on 05/01/2027, 09:00–10:00. After the time is changed, the class is saved. | FR-007; BR-011; VAL-013 |
| AC-020 | Amy Lim teaches Robotics at Small Wonder Bukit Timah on Monday 14:00–15:30, with a session on 11/01/2027. | The HQ Enrichment team creates a class at Small Wonder Tampines with trainer Amy Lim, Monday 15:00–16:00, Start date 11/01/2027; then changes the time to 15:30–16:30. | The first time the class is not saved and “This trainer already teaches Robotics on 11/01/2027 from 14:00 to 15:30. Choose another time or trainer.” is shown. After the time is changed, the class is saved. | FR-007; BR-012; VAL-014 |
| AC-021 | The fee item Mandarin tuition, unit Session, has a Small Wonder brand price of SGD 32 and a Small Wonder Tampines price of SGD 30. | The HQ Enrichment team creates a class at Small Wonder Tampines and selects this fee item. | Fee per session shows SGD 30.00 and cannot be edited; the price lookup date is not shown. | FR-008; BR-014 |
| AC-022 | Global fee items: Mandarin tuition (Enrichment category, Session, Active), Art club (Enrichment category, Session, Inactive), Monthly club (Enrichment category, Month, Active), Drama term (Enrichment category, Term, Active), School uniform (Resource category, Item, Active). | The HQ Enrichment team opens the Fee item list and selects Mandarin tuition, then changes it to Monthly club. | The list has Mandarin tuition, Monthly club and Drama term; it does not have Art club or School uniform. The price label changes from Fee per session to Fee per month. | FR-008; BR-013 |
| AC-023 | Mandarin Explorers runs on Tuesdays and has enrolments. Today is 13/01/2027. | The HQ Enrichment team opens the Overview tab, selects Edit, changes Weekdays to Thursday and selects Save. | Centre, Level, Term, Start date and Fee item are read-only; the sessions on 05/01 and 12/01/2027 are unchanged; the next session is on 14/01/2027. | FR-009; BR-016 |
| AC-024 | The Edit form of Swimming is open and Classroom has been changed. | The HQ Enrichment team selects Cancel. | The Classroom of Swimming does not change; the history has no new entry. | FR-009; DATA-002 |
| AC-025 | Mandarin Explorers has enrolments; Finance has set the fee item of the class to Inactive. | The HQ Enrichment team opens Edit, changes Trainer and selects Save. | Fee item is still the old fee item and is read-only; “The fee item of this class is no longer available, so no child can be added.” is shown; the new Trainer is saved. | FR-009; BR-016 |
| AC-026 | Art Studio is In progress, with 3 children attending and attendance recorded; Chloe already has End date 12/02/2027. Today is 26/02/2027. | The HQ Enrichment team selects Close class, leaves the reason empty and selects Confirm; then enters the reason “Not enough children” and selects Confirm. | The first time the class is not closed and “This field is required.” is shown. The second time Art Studio is Closed; there are no sessions after 26/02/2027; the 3 children have End date 26/02/2027 and Status Finished; Chloe keeps End date 12/02/2027; recorded attendance is kept; the history has the reason; there is no Edit, Add child or Import. | FR-010; BR-017; VAL-002 |
| AC-027 | Small Wonder Tampines offers Nursery, K1 and K2; Small Wonder Mountbatten offers K1 and not Nursery. The create form has Small Wonder Tampines selected, with levels Nursery and K1. | The HQ Enrichment team changes Centre to Small Wonder Mountbatten. | Level keeps K1 and Nursery is cleared; Enrichment programme becomes empty. | BR-005; BR-007 |
| AC-028 | Small Wonder Tampines has two Active programmes, Mandarin and Robotics, and one Inactive programme, Art Studio. The Little Artists class belongs to Art Studio and is In progress. | The HQ Enrichment team opens the create form at this centre; then opens Edit for Little Artists, changes Capacity and selects Save. | The create form only has Mandarin and Robotics. The Edit form still has Art Studio selected, marked Inactive; the class is saved. | BR-005 |
| AC-029 | Today is 23/12/2026. The centre has Term 4 · 2026, which ended on 11/12/2026, and Term 1 · 2027. | The HQ Enrichment team opens the Term list when creating a class. | Term 4 · 2026 is not shown; Term 1 · 2027 is shown. | BR-006 |
| AC-030 | At Small Wonder Tampines, the fee item Music & movement has a K1 price of SGD 24 and a Nursery price of SGD 22. | The HQ Enrichment team creates a class at this centre and selects this fee item with Level K1; then adds Nursery; then changes to All levels. | Fee per session shows SGD 24.00, then “Varies by child” in both later cases. | BR-007; BR-014 |
| AC-031 | Small Wonder Tampines only offers Nursery, K1 and K2. | The HQ Enrichment team creates a class, selects this centre and selects K1 and K2; then selects All levels. | The list has All levels, Nursery, K1, K2; both K1 and K2 can be selected; when All levels is selected, K1 and K2 are cleared. | BR-007 |
| AC-032 | The create form for Swimming as in AC-013. | The HQ Enrichment team enters Number of sessions 22, selects Save, then reopens the class. | The two added sessions are on 15/03/2027 and 17/03/2027; End date becomes 17/03/2027 automatically; “Ends after the selected term.” is shown; the class is saved with 22 sessions. | BR-008; VAL-015 |
| AC-033 | The form in AC-032 has Number of sessions 22 and has not been saved. | The HQ Enrichment team also selects Friday. | End date returns to 12/03/2027; Number of sessions is suggested again as 30; the last session is on 12/03/2027. | BR-008 |
| AC-034 | Today is 24/08/2026. The term ends on 18/12/2026 and has only one Public Holiday, 02/09/2026. | The HQ Enrichment team creates a Monday, Wednesday and Friday class, Start date 31/08/2026, End date 11/09/2026; then enters 6 sessions. | 5 sessions are suggested and the skipped public holiday 02/09/2026 is shown. With 6 sessions, the last session and End date are 14/09/2026; the class can be saved. | BR-008; BR-009; VAL-015 |
| AC-035 | Swimming has a session on 13/01/2027 with its own time 14:00–15:00. Today is 11/01/2027. | The HQ Enrichment team opens Edit, selects the button to return to the class time in the 13/01/2027 row, then selects Save. | The session on 13/01/2027 returns to the class time 09:00–10:00; sessions up to and including 11/01/2027 are read-only and have no checkbox. | BR-010 |
| AC-036 | As in AC-019, with Yoga at 09:30–10:30. | The HQ Enrichment team changes Classroom to Studio 2 and selects Save; in a separate attempt, leaves Classroom blank and selects Save. | Both attempts are saved. | BR-011 |
| AC-037 | Term 1 · 2027 runs from 04/01/2027 to 12/03/2027. The Ballet class in Studio 1 with trainer Daphne Soh runs on Tuesday, 09:00–10:00, End date 26/01/2027, with 2 sessions on 05/01 and 12/01/2027. | The HQ Enrichment team creates the Yoga class in Studio 1 with trainer Amy Lim, Tuesday, 09:00–10:00, Start date 05/01/2027, End date 09/03/2027, 4 sessions; then changes Start date to the suggested date. | The first attempt is not saved and 13/01/2027 is suggested as the start date. After the change, the class is saved; the first session is on 19/01/2027. | BR-011; VAL-013 |
| AC-038 | The fee item Dance club has separate prices by citizenship. | The HQ Enrichment team selects this fee item on the create class form. | Fee per session shows “Varies by child”; the class can be saved. | BR-014 |
| AC-039 | The fee item Junior science only has a price from 01/02/2027. Today is 23/12/2026. | The HQ Enrichment team selects this fee item and selects Save. | Fee per session shows “No effective price” with the warning in VAL-016; the class is still saved. | BR-014; VAL-016 |
| AC-040 | Swimming has start date 04/01/2027 and its last session on 17/03/2027. | View the class status on 03/01, 04/01, 17/03 and 18/03/2027; then view the Art Studio class, closed on 26/02/2027. | Swimming is Not started, In progress, In progress and Ended in turn. Art Studio is Closed on every day from 26/02/2027. The Ended class has no Edit or Close class. | BR-015; BR-016 |
| AC-041 | The centre is in Singapore. The current time is 00:30 on 13/01/2027 in Singapore and 23:30 on 12/01/2027 in Vietnam. | The HQ Enrichment team, located in Vietnam, selects Close class, enters a reason and selects Confirm. | Last day is 13/01/2027. | BR-018 |
| AC-042 | The Create Enrichment form is open. | The HQ Enrichment team leaves Class name, Centre, Enrichment programme, Level, Trainer, Weekdays, Start time, End time and Fee item empty and selects Save. | Not saved; “This field is required.” is shown under each blank field. | VAL-002 |
| AC-043 | Small Wonder Tampines has the class Swimming in Term 1 · 2027. | The HQ Enrichment team creates the class “swimming” in the same centre and term, then changes Centre to Small Wonder Bukit Timah. | The first attempt is not saved and shows “This class already exists for this centre and term.”; after Centre is changed, the class is saved. | VAL-003 |
| AC-044 | The Create Enrichment form has all other fields filled in. | The HQ Enrichment team enters Centre “abc”, Trainer “abc” and selects Save. | Not saved; “Choose a value from the list.” is shown under both fields. | VAL-004 |
| AC-045 | The Create Enrichment form has Small Wonder Tampines selected. | The HQ Enrichment team types Fee item “zzz” and selects Save. | Not saved; “Choose a valid fee item.” is shown. | VAL-005 |
| AC-046 | The Create Enrichment form has all other fields filled in. | The HQ Enrichment team enters Capacity 0, Number of sessions 0 and selects Save. | Not saved; “Enter a whole number of 1 or more.” is shown under both fields. | VAL-006 |
| AC-047 | Mandarin Explorers has 5 children attending. | The HQ Enrichment team changes Capacity to 4 and selects Save. | Not saved; “Capacity cannot be lower than existing enrolment.” is shown. | VAL-007 |
| AC-048 | The Create Enrichment form has all other fields filled in. | The HQ Enrichment team enters Start time 15:30, End time 15:30 and selects Save; then corrects the class time, sets the own time of one session to 15:00–14:00 and selects Save. | Both times the class is not saved; “End time must be after start time.” is shown at the incorrect field. | VAL-008 |
| AC-049 | Term 1 · 2027 runs from 04/01/2027 to 12/03/2027. Today is 23/12/2026. | The HQ Enrichment team enters Start date 15/03/2027 and selects Save. | Not saved; “Start date must be within the selected term.” is shown. | VAL-009 |
| AC-050 | Term 1 · 2027 runs from 04/01/2027 to 12/03/2027; Start date is 01/02/2027. | The HQ Enrichment team enters End date 30/04/2027, then enters 05/01/2027. | The first time, “End date must be within the selected term.” is shown; the second time, “The end date cannot be before the start date.” is shown; the class cannot be saved. | VAL-010 |
| AC-051 | The term ends on Thursday 31/12/2026. Today is Monday 28/12/2026. | The HQ Enrichment team creates a class on Mondays, Start date 29/12/2026, End date 31/12/2026, with 1 session. | Not saved; “No sessions remain. Choose another term or weekday.” is shown. | VAL-011 |
| AC-052 | Mandarin Explorers has 10 sessions from 05/01/2027, with attendance taken on 12/01/2027; Amira’s Start date is 26/01/2027. | The HQ Enrichment team changes Number of sessions to 1, then to 3. | Neither attempt is saved; the first shows “Keep all sessions with recorded attendance.” and the second shows “The last session cannot be before a student’s start date.” | VAL-012 |
| AC-053 | The Edit form of Swimming is open and nothing has been changed. | The HQ Enrichment team selects Save. | The form closes and “No changes to save.” is shown; the class history has no new entry. | VAL-017 |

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
| FR-015 | End a child’s enrolment and record the reason. |
| FR-016 | View the history of an enrolment. |

### Functional Flow - Main

1\. The user opens a class, Students tab. The system shows the enrolment list of the class (FR-011, BR-019, BR-020).
2\. The user selects Add child, selects a child and a start date, then selects Save (FR-012, BR-021, BR-022).
3\. The system checks for duplicates and capacity (BR-023, BR-024, VAL-022).
4\. The system saves the enrolment, shows the child in the class list and records the history (FR-016, BR-027).

### Functional Flow - Alternative

1\. The user selects Import, uploads a file or pastes rows, previews them and selects Import. The system adds the children in valid rows and skips rows with errors (FR-013, BR-026).
2\. The user selects Edit, changes the enrolment and selects Save. The system saves the changes and records the history (FR-014, FR-016).
3\. The user selects End enrolment, enters the end date and, when needed, the reason, then confirms. The system ends the enrolment (FR-015, BR-028).
4\. The child has a last day at the centre that is today or later. The system shows a warning and still allows saving (VAL-024).
5\. The child has another Enrichment class at the same time. The system shows a warning and still allows saving (BR-025, VAL-025).

### Functional Flow - Exceptions

1\. A required field is missing or a value is invalid. The system does not save and shows the error at the field (VAL-018, VAL-028).
2\. The child is not eligible, the start date is invalid, the child is already in the class or the class is full. The system does not save and shows an error (VAL-020, VAL-021, VAL-022, VAL-023).
3\. An import row has an error. The system shows the error on the row and does not import it (VAL-026).
4\. The list has no valid rows or the file cannot be read. The system does not import any rows (VAL-027).
5\. The fee item of the class is no longer valid. The system does not add or import the child and shows an error (VAL-019).
6\. No enrolment matches the search or filters. The system shows an empty list (VAL-001).
7\. The user selects Save without changing anything. The system does not save and shows a message (VAL-017).

### Business Rules

| BR ID | Rule |
|---|---|
| BR-019 | Only the HQ Enrichment team and HQ Admin add, import, edit and end enrolments, on the Students tab of the class. |
| BR-020 | Enrolments are added, imported, edited and ended only when the class is Not started or In progress. Children who have left or finished the class are view-only, and the menu only has View. Adding a child takes effect immediately, without an approval step. |
| BR-021 | Only children of the same brand and centre as the class who have not left the centre can be added. If the class has one or more levels, the child must be in one of those levels. If the class has All levels, it accepts children of every level. |
| BR-022 | The start date is within the class period and not after the child’s last day at the centre. The start date does not have to be a class day: if the class runs on Tuesdays and the child starts on Wednesday 06/01, the child’s first session is on Tuesday 12/01. |
| BR-023 | Children who have not started, are attending or are on temporary withdrawal each hold a place. The number of places held never exceeds the capacity on any day. Example: a class with capacity 12 that has 10 children attending, 1 on temporary withdrawal and 1 starting next week is full. |
| BR-024 | A child can attend several classes at the same time. A child who has left a class can be added to it again, with a start date after the previous end date. The previous enrolment stays unchanged in the list. |
| BR-025 | When an enrolment is added, imported or edited, the system compares the time of each session with the child’s other Enrichment classes during the child’s enrolment period. An overlap only shows a warning and saving is still allowed. |
| BR-026 | The import list has three columns in this order: Child ID, Class name, Start date. Class name must match the name of the open class, ignoring upper and lower case. Each row is checked in the same way as adding a child; the capacity check includes the valid rows above it. Valid rows are imported and rows with errors are not. Example: if 1 of 10 rows in the file is wrong, 9 rows are imported. |
| BR-027 | The child’s status in the class is one of: Not start, Inprocess, Withdrawn, Temporary withdrawal, Finished. Withdrawn means the child has left the class. |
| BR-028 | End date is the child’s last class day in this class, entered by the user when the child leaves the class. The child still attends on that day; from the next day the child’s status is Withdrawn. Example: with End date 26/01, the child still attends the session on 26/01 and is no longer in the session on 02/02. A child without an End date attends until the last session of the class or until the class closing date. The end reason is not required. Recorded attendance is kept. |

### Validation Rules

| VAL ID | Condition | System Response |
|---|---|---|
| VAL-018 | Child or Start date is missing when adding; Start date is missing when editing; End date is missing when ending an enrolment. | Do not save. Show under the field: “This field is required.” |
| VAL-019 | The fee item of the class is no longer in the list defined in BR-013 when a child is added or imported. | Do not save. If the class has no enrolments and no attendance, show: “Select an active fee item for the class before adding students.” If the class has enrolments or attendance, show: “The fee item of this class is no longer available, so no child can be added.” |
| VAL-020 | The child is not eligible under BR-021. | Do not save. Show: “Check the child’s centre, brand and level.” |
| VAL-021 | The start date or end date is outside the class period; the start date is after the child’s last day at the centre; there is no session between the start date and the end date or the child’s last day at the centre. | Do not save. Show the message for the error: “Choose dates within the class period.”, “Start date must be on or before the child’s last day at the centre.”, “There are no sessions in this date range.” |
| VAL-022 | The enrolment period overlaps by at least one day with another enrolment of the same child in the same class, including the end date of that enrolment. | Do not save. Show: “This child is already in this class.” |
| VAL-023 | The number of places held exceeds the capacity. | Do not save. Show: “No places left for these dates.” |
| VAL-024 | The child’s last day at the centre is today or later. | Show a warning and still allow saving. Show: “{Child name} is leaving the centre on {date}. Add them only if the family still wants the programme until then.” |
| VAL-025 | The child has another Enrichment class at the same time under BR-025. | Warning; saving is still allowed. Show: “{Child name} already has {name} on {date} from {time} to {time}. The child can still be enrolled.” |
| VAL-026 | An import row has a child ID that does not exist, a child ID repeated in the list, a missing Class name, a Class name different from the open class, a Start date not in YYYY-MM-DD format, or breaks VAL-020, VAL-021, VAL-022 or VAL-023. | Do not import the row. Show the message for the error on the row: “Child ID not found.”, “Duplicate child ID.”, “Class name is missing.”, “The class name does not match the open class.”, “Use YYYY-MM-DD.” or the message of the corresponding VAL. |
| VAL-027 | The list has no valid rows; the file cannot be read. | The Import button is disabled and no rows are imported. Show: “No valid rows to import.” or “Cannot read file. Use a CSV, TXT or XLSX file.” |
| VAL-028 | The end date is before the start date. | Do not save. Show: “The end date cannot be before the start date.” |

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
| Students (number of children / capacity) | Text | — | — | BR-023 | Number of places held out of the capacity. The table includes children who have left the class, so it has more rows than places held. |
| Add child / Import | Button | — | Not started or In progress classes, with permission | BR-019; BR-020 | Opens the Add child or Import students form. |
| Search | Search box | — | Blank | FR-011 | Search by child name or child ID. |
| Status filter | Select | — | All | FR-011 | Filter by the five statuses in BR-027. |
| Enrolment table | Table | — | Child name A–Z | FR-011; BR-027 | Columns: Child name (with child ID), Main class, Start date, End date, Sessions attended in class, Status, Created by, Created on, Actions. For Withdrawn or Finished children, the reason is shown under Status: left the class, left the centre, class closed, class ended. |
| Actions | Menu | — | By permission and status | BR-019; BR-020 | View, Edit, End enrolment. Children who have left or finished the class only have View. |
| Enrolment details | Details dialog | — | — | FR-016 | Opens when the child’s name or ⋯ › View is selected: Child ID, Main class, Home centre, Class, Schedule, Start date, End date, Status, end reason if any; Change log; Close and Edit buttons. |
| **Add child, Edit enrolment and End enrolment forms** |  |  |  |  |  |
| Class name / Centre | Text | — | The open class | FR-012 | Read-only. |
| Child | Searchable select | Yes | Blank | BR-021; VAL-018; VAL-020 | Read-only when editing. |
| Start date | Date | Yes | Today, or the date of the first session if the class has not started | BR-022; VAL-018; VAL-021 | The date the child starts attending this class. |
| End date | Date | Yes, when ending an enrolment | Blank | BR-028; VAL-018; VAL-021; VAL-028 | The child’s last day in the class. Not shown on the add form. |
| End enrolment | Confirmation dialog | — | Shown while the enrolment has not ended | FR-015; BR-028 | Child name, class, End date; Cancel and Confirm buttons. |
| Reason for ending enrolment | Multiline text | No | Blank | BR-028 | The reason the child ends the class; shown in Enrolment details and Change log. |
| **Import students form** |  |  |  |  |  |
| Download CSV template | Link | — | — | BR-026 | Template file with the three columns in BR-026. |
| File / Paste rows | File upload, multiline text | One of the two | Blank | VAL-026; VAL-027 | Accepts CSV, TXT, XLSX (first worksheet) or pasted rows. |
| Preview | Table | — | Shown when there is data | VAL-024; VAL-025; VAL-026 | Columns: Child ID, Child, Start date, Result. Result is Ready, a warning or the error of the row. |
| Import | Button | — | Disabled when there are no valid rows | FR-013; VAL-027 | Imports the valid rows into the class. |
| History | List | — | Newest first | FR-016 | Add, import, edit and end entries, with user and time. |

### Data and Audit

| ID | Requirement |
|---|---|
| DATA-003 | Store the enrolment by child ID and class ID: start date, end date, end reason, created by, created on. Record history for each add, import, edit and end: who did it, when, old value, new value. |

### Acceptance Criteria

| AC ID | Given | When | Then | Related Rules |
|---|---|---|---|---|
| AC-054 | Ethan is in K1 at Small Wonder Tampines. Mandarin Explorers at this centre runs on Tuesday 15:30–16:15 and is In progress. Today is 04/01/2027. | The HQ Enrichment team adds Ethan to the class with Start date 05/01/2027 and selects Save. | The Students tab shows Ethan with Start date 05/01/2027; ⋯ › View for Ethan has a history entry for the new enrolment. | FR-011; FR-012; FR-016; DATA-003 |
| AC-055 | The class has children attending and children who have left the class. | The HQ Enrichment team opens the Status filter and selects Withdrawn. | The filter has all five statuses in BR-027; the list only shows children who have left the class. | FR-011; BR-027 |
| AC-056 | Mandarin Explorers · A is open and has enough places. The file has 10 rows: 9 valid rows and 1 row with Class name “Mandarin Explorers · B”. | The HQ Enrichment team uploads the file and selects Import. | The wrong row shows “The class name does not match the open class.”; 9 children are added to the class; the history has 9 import entries. | FR-013; BR-026; VAL-026 |
| AC-057 | Ethan’s enrolment has Start date 05/01/2027. | The HQ Enrichment team selects Edit, changes Start date to 12/01/2027 and selects Save. | The form only has Start date and End date; Start date is 12/01/2027; the history has the old value 05/01/2027 and the new value 12/01/2027. | FR-014; FR-016 |
| AC-058 | Ethan’s enrolment started on 05/01/2027 and has recorded attendance. Mandarin Explorers runs on Tuesdays. | The HQ Enrichment team selects End enrolment, enters End date 26/01/2027 and the reason “Schedule change”, and confirms. | The session on 26/01/2027 still has Ethan and the session on 02/02/2027 does not; from 27/01/2027 Status is Withdrawn; recorded attendance is kept; ⋯ › View for Ethan shows the reason. | FR-015; BR-027; BR-028 |
| AC-059 | The class has children; Finance has set the fee item of the class to Inactive. | The HQ Enrichment team adds a child to the class. | Not saved; “The fee item of this class is no longer available, so no child can be added.” is shown. | BR-016; VAL-019 |
| AC-060 | The Enrichment Trainer of the class, then a view-only user, open the Students tab of an In progress class. | Both users view the list of children. | Neither has Add child, Import, Edit or End enrolment. | BR-019 |
| AC-061 | Ethan left Mandarin Explorers on 26/01/2027. Today is 27/01/2027. | The HQ Enrichment team opens the ⋯ menu on Ethan’s row. | The menu only has View. | BR-020 |
| AC-062 | Swimming is Ended. | The HQ Enrichment team opens the Students tab of Swimming. | There is no Add child or Import; the ⋯ menu of every child only has View. | BR-020 |
| AC-063 | Hana is in K1 at Small Wonder Bukit Timah; at Small Wonder Tampines, Chloe is in Nursery and Ethan is in K1. Swimming is a K1 class at Small Wonder Tampines. | The HQ Enrichment team opens the Child list of Swimming. | Ethan is shown; Hana and Chloe are not. | BR-021 |
| AC-064 | Art club is an All levels class at Small Wonder Tampines. At this centre, Chloe is in Nursery and Ethan is in K1. | The HQ Enrichment team adds Chloe, then imports a list that includes Ethan. | Both children are added to the class. | BR-021 |
| AC-065 | Swimming at Small Wonder Tampines has levels Nursery and K1. At this centre, Chloe is in Nursery, Ethan is in K1 and Oscar is in K2. | The HQ Enrichment team opens the Child list of Swimming. | Chloe and Ethan are listed; Oscar is not. | BR-021 |
| AC-066 | Noah has left the centre. | The HQ Enrichment team searches for Noah in Add child. | Noah is not in the list. | BR-021 |
| AC-067 | Sophia’s last day at the centre is 31/01/2027. Today is 04/01/2027. | The HQ Enrichment team adds Sophia to Mandarin Explorers with Start date 02/02/2027, then changes it to 05/01/2027. | When Sophia is selected, the warning in VAL-024 is shown; Start date 02/02/2027 is not saved and “Start date must be on or before the child’s last day at the centre.” is shown; Start date 05/01/2027 is saved. | BR-022; VAL-021; VAL-024 |
| AC-068 | The last session of Mandarin Explorers is on 09/03/2027. | The HQ Enrichment team adds Amira with Start date 10/03/2027. | Not saved; “Choose dates within the class period.” is shown. | BR-022; VAL-021 |
| AC-069 | Mandarin Explorers runs on Tuesdays. Today is 04/01/2027. | The HQ Enrichment team adds Zara with Start date Wednesday 06/01/2027. | Saved; the first session that includes Zara is on 12/01/2027. | BR-022 |
| AC-070 | Swimming has Capacity 3; Ethan and Noah are attending and Rayyan starts next week. | The HQ Enrichment team adds Amira with a Start date after Rayyan’s start date. | Not saved; “No places left for these dates.” is shown. | BR-023; VAL-023 |
| AC-071 | Ethan is attending Mandarin Explorers. | The HQ Enrichment team adds Ethan to Speech & Drama. | The Students tabs of both classes include Ethan. | BR-024 |
| AC-072 | Ethan left Mandarin Explorers on 26/01/2027. | The HQ Enrichment team adds Ethan to this class again with Start date 02/03/2027. | Ethan has a new row; the old row keeps End date 26/01/2027. | BR-024 |
| AC-073 | Emma is in Ballet, which has a session on 05/01/2027 09:00–10:00. Swimming at the same centre has a session on 05/01/2027 09:30–10:30. | The HQ Enrichment team adds Emma to Swimming with Start date 05/01/2027 and selects Save; another time, imports a list that includes Emma. | Both times “Emma already has Ballet on 05/01/2027 from 09:00 to 10:00. The child can still be enrolled.” is shown and the enrolment is saved. | BR-025; VAL-025 |
| AC-074 | The class has 1 place left. The file has 2 eligible children. | The HQ Enrichment team uploads the file and selects Import. | The second row shows “No places left for these dates.”; only the child in the first row is added. | BR-026; VAL-026 |
| AC-075 | The file has one valid row for Sophia, whose last day at the centre is 31/01/2027. | The HQ Enrichment team uploads the file and selects Import. | The row shows the warning in VAL-024 and is imported. | BR-026; VAL-024 |
| AC-076 | A child is selected in the Add child form; the End enrolment form for Ethan is open. | The HQ Enrichment team leaves Start date blank in the first form and End date blank in the second form, then selects Save and Confirm. | Neither is saved; “This field is required.” is shown under the blank field. | VAL-018 |
| AC-077 | A K1 class at Small Wonder Tampines. Hana is in K1 at Small Wonder Bukit Timah; Chloe is in Nursery at Small Wonder Tampines. | The HQ Enrichment team imports a list with Hana and Chloe into this class. | The rows for Hana and Chloe show “Check the child’s centre, brand and level.” and are not imported. | VAL-020; VAL-026 |
| AC-078 | Mandarin Explorers runs on Tuesdays. Sophia’s last day at the centre is 31/01/2027. | The HQ Enrichment team adds Sophia with Start date Wednesday 27/01/2027. | Not saved; “There are no sessions in this date range.” is shown. | VAL-021 |
| AC-079 | Ethan has an enrolment in Mandarin Explorers with End date 26/01/2027. | The HQ Enrichment team imports a list that includes Ethan with Start date 2027-01-26. | Ethan’s row shows “This child is already in this class.” and is not imported. | VAL-022 |
| AC-080 | In the file, row 1 has a child ID that does not exist, row 2 has no Class name and row 3 has Start date 05/01/2027. | The HQ Enrichment team uploads the file. | The three rows show “Child ID not found.”, “Class name is missing.” and “Use YYYY-MM-DD.” respectively; “No valid rows to import.” is shown; the Import button is disabled. | VAL-026; VAL-027 |
| AC-081 | The file has two rows with the same valid child ID. | The HQ Enrichment team uploads the file and selects Import. | The second row shows “Duplicate child ID.”; the child is added once, from the first row. | VAL-026 |
| AC-082 | The Import form is open. | The HQ Enrichment team uploads a PDF file. | No rows are read; “Cannot read file. Use a CSV, TXT or XLSX file.” is shown. | VAL-027 |
| AC-083 | Ethan’s enrolment starts on 05/01/2027. | The HQ Enrichment team ends the enrolment with End date 04/01/2027. | Not saved; “The end date cannot be before the start date.” is shown. | VAL-028 |

## 6.4 BBA-208: US-004 - Take Enrichment attendance by session

### User Story

As an Enrichment Trainer, I want to mark attendance directly in the list of each session and know how many sessions each child has attended, so that I can follow each child’s attendance in the Enrichment class.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-017 | Select a class session by month and view the children in the session. |
| FR-018 | Mark Present or Absent for each child directly in the child’s row. |
| FR-019 | Mark attendance in bulk for the selected children with one result (Mark selected as). |
| FR-020 | Edit saved attendance. |
| FR-021 | View the attendance history of a session. |
| FR-022 | Show the total sessions attended by each child in the class. |
| FR-023 | Show the number of children in the session, the number with attendance recorded and the number not marked. |

### Functional Flow - Main

1\. The user opens the class, tab Attendance, and selects the month and session. The system shows the list of children, the number with attendance recorded and the number not marked (FR-017, FR-023, BR-029, BR-030, BR-031).
2\. The user selects Edit in a child’s row, selects a result, enters a reason and saves (FR-018, BR-032, BR-033, BR-035).
3\. The system saves the attendance in the Enrichment stream, updates the figures and records the history (FR-021, FR-022, BR-036, BR-037, BR-038).

### Functional Flow - Alternative

1\. The user selects several children, selects one result in Mark selected as, enters a reason and selects Save (FR-019, BR-034, BR-035).
2\. The user edits a saved result with the same steps (FR-020, BR-035).
3\. The user selects Cancel. The attendance stays the same (FR-018, FR-019, FR-020).

### Functional Flow - Exceptions

1\. No reason is entered. The system does not save and shows an error (VAL-031).
2\. No result is selected, or a saved result is changed back to Not Marked. The system does not save and shows an error (VAL-032).
3\. The session date has not arrived. The system does not allow attendance to be taken (VAL-030).
4\. The month has no sessions or the session has no children. The system shows a message and no attendance action is available (VAL-029).
5\. The user saves without changing anything. The system does not save and shows a message (VAL-017).

### Business Rules

| BR ID | Rule |
|---|---|
| BR-029 | The HQ Enrichment team and HQ Admin mark and edit attendance for all classes; an Enrichment Trainer marks and edits attendance for their own classes. There is no limit by class time. View-only users do not mark attendance. Attendance for a session can be marked from the session day onwards, including past sessions of the class. |
| BR-030 | The sessions of a class come from its saved schedule in BR-008, BR-009, BR-010, BR-016, BR-017. A class with Exclude public holidays on has no session on public holidays. The time of a session is its own time if set, otherwise the class time. |
| BR-031 | The attendance list of a session includes the children who are in the class on the session date, based on each child’s start date. Example: the session on 24/12 has 3 children; on 30/12 a child is added with a start date of 31/12, so the session on 31/12 has 4 children and the session on 24/12 still has 3 when reopened. Children on temporary withdrawal from the centre stay in the list with Status Temporary withdrawal, but marking them is not required. Withdrawn children are not in sessions after the day they left the class. Status is the child’s status in the class on the session date, as defined in BR-027. |
| BR-032 | Each child in the session has one attendance result: Not Marked, Present or Absent. Attendance can be marked child by child and does not have to be complete for the whole session; a child without a result stays Not Marked. A child added late to a session with recorded attendance is Not Marked; the results of the other children stay the same. |
| BR-033 | Present means the child attended; Absent means the child did not attend. The user can change it to another result. |
| BR-034 | Bulk marking applies to the children selected with the checkboxes. A child on temporary withdrawal has no checkbox and is marked with Edit in the child’s row. Example: a session has 9 children and 1 is on temporary withdrawal; selecting all selects 8 children. |
| BR-035 | Every time attendance is saved a reason is required, including the first time and bulk marking. Bulk marking uses one reason for all selected children. A saved result cannot be changed back to Not Marked. |
| BR-036 | Enrichment attendance is stored in a separate Enrichment stream and does not count towards centre attendance. |
| BR-037 | Total sessions attended by a child = the number of saved sessions with result Present for the child in the class, up to today. Absent and Not Marked are not counted. The total does not depend on the month being viewed and is the same on the Students tab and the Attendance tab. When a result is edited, the total is recalculated from the new value. |
| BR-038 | Session figures: Total students is the number of children in the session list; Attendance recorded is the number of children with a result; Not Marked is the number of remaining children, including children on temporary withdrawal who have not been marked. |

### Validation Rules

| VAL ID | Condition | System Response |
|---|---|---|
| VAL-029 | The selected month has no sessions; the selected session has no children. | No attendance action is available. Show: “No sessions this month.” or “No students for this session.” |
| VAL-030 | The session date is after today. | No Edit and no checkboxes. Show: “Attendance opens on the day of the session.” |
| VAL-031 | Attendance is saved without a reason. | Do not save. Show: “Enter a reason for the change.” |
| VAL-032 | A row is saved without a result selected, or a saved result is changed back to Not Marked. | Do not save. Show in that row: “Choose a value from the list.” |

### UI References

| Screen ID / Version | Reference / Link |
|---|---|
| BBA-208: UI-US-004-01 - Class attendance | Attendance tab of the class |

### UI Components / Field Specification

| Field / Component | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| **Attendance tab** |  |  |  |  |  |
| Month | Month picker | — | Current month; if the class has no session in this month, the month of the most recent past session | FR-017; VAL-029 | Filters the session list. |
| Session | Select | — | The latest session in the month that is not after today; otherwise the first session of the month | FR-017; BR-030 | Date and time of the session. |
| Session figures | Text | — | — | FR-023; BR-038 | Total students, Attendance recorded, Not Marked. |
| Children in the session | Table | — | Child name A–Z | FR-017; BR-031; BR-032; BR-037 | Columns: checkbox, Child name (with the child’s allergies in red), Main class, Status, Sessions attended in class, Attendance, Reason for change, Actions. Reason for change is the reason of the latest save. |
| Edit | Button | — | Shown when the user has permission and the session day has been reached | FR-018; BR-029; VAL-030 | Opens the result and reason fields directly in the row; the other rows are locked for the time being. Selecting the result in the Attendance column opens the same fields as Edit. |
| Attendance | Single select | Yes | Saved result, or Not Marked | BR-032; BR-033; VAL-032 | Not Marked, Present, Absent. |
| ✓ / × | Button | — | Shown in the row being edited | FR-018; FR-020 | ✓ saves the child’s result; × discards the changes. |
| Checkbox | Checkbox | — | Not selected; shown when the user has permission | BR-029; BR-034 | Select children one by one or select all in the header. |
| Mark selected as | Single select | — | Empty; shown when children are selected | FR-019; BR-034 | Present, Absent. Shows the number of selected children. |
| Reason for change | Text input | Yes | Blank | BR-035; VAL-031 | The reason for this attendance entry; in the row when editing one child, below the table when marking in bulk. |
| Cancel / Save | Button | — | Shown when a bulk result is selected | FR-019 | Cancel does not save; Save saves the result of the selected children. |
| History | List | — | Newest first | FR-021 | On the History tab of the class: who took attendance, who edited it, time, old value, new value and reason. |

### Data and Audit

| ID | Requirement |
|---|---|
| DATA-004 | Store attendance by class ID, session ID and enrolment ID of the child in the Enrichment stream: Present / Absent, reason, who marked it, when. Record history for each save: who did it, when, old value, new value, reason. |
| DATA-005 | Read from the class in DATA-002: centre, trainer, date and time of each session, class closing date. Read the child’s temporary withdrawal period at the centre. |

### Acceptance Criteria

| AC ID | Given | When | Then | Related Rules |
|---|---|---|---|---|
| AC-084 | Mandarin Explorers runs on Tuesday 15:30–16:15; the session on 19/01/2027 has its own time 16:30–17:15. Today is 13/01/2027. | Mei Ling Chua opens the Attendance tab for 01/2027. | Session has 4 sessions: 05/01, 12/01, 19/01, 26/01/2027; the session on 19/01/2027 is 16:30–17:15 and the others are 15:30–16:15; the session on 12/01/2027 is selected by default. | FR-017; BR-030; DATA-005 |
| AC-085 | Ethan attends Mandarin Explorers and has a milk allergy on record. | Mei Ling Chua opens a session that includes Ethan. | The milk allergy is shown under Ethan’s name. | FR-017 |
| AC-086 | The session on 19/01/2027 has 4 children and no attendance marked. Today is 19/01/2027. | Mei Ling Chua selects Edit in Ethan’s row, selects Present, enters the reason “Present at start of class” and selects ✓. | Ethan is Present, Reason for change is “Present at start of class” and Ethan’s total sessions attended increases by 1; the other 3 children are Not Marked; the session figures are 4, 1, 3; the history has who marked it, when and the reason. | FR-018; FR-021; FR-022; FR-023; BR-032; BR-035; DATA-004 |
| AC-087 | The session on 12/01/2027 has 4 children, no attendance marked and no child on temporary withdrawal. | Mei Ling Chua selects all children, selects Present in Mark selected as, enters a reason and selects Save. | The 4 children are Present with the same reason; each child’s total sessions attended increases by 1; the session on 05/01/2027 does not change. | FR-019; BR-034; BR-035 |
| AC-088 | The session on 12/01/2027 is saved and Noah is Absent. Today is 15/01/2027. | Mei Ling Chua changes Noah to Present, enters the reason “Marked by mistake” and saves. | Noah is Present; the history has the user, the time, Absent → Present and “Recorded by mistake”. | FR-020; FR-021; BR-029; BR-033; BR-035 |
| AC-089 | Amira has 4 sessions in the class: Present, Present, Absent and one session Not Marked. | Open the Students tab and the Attendance tab. | Amira’s total sessions attended is 2 on both tabs. | FR-022; BR-037 |
| AC-090 | Art Studio was closed on 26/02/2027 and attendance for the session on 19/02/2027 has not been taken. Today is 01/03/2027. | The HQ Enrichment team opens the Attendance tab of Art Studio; then selects the session on 19/02/2027, marks one child and saves. | The tab opens on month 02/2027, session 26/02/2027. The attendance for the session on 19/02/2027 is saved. | BR-017; BR-029 |
| AC-091 | Mandarin Explorers runs on Tuesdays and the session on 19/01/2027 has 4 children. Rayyan is on temporary withdrawal from the centre from 18/01/2027 to 24/01/2027. Today is 19/01/2027. | Mei Ling Chua opens the session on 19/01/2027, selects all children, selects Present in Mark selected as, enters a reason and selects Save; then opens the session on 26/01/2027. | The session on 19/01/2027 has Rayyan with Status Temporary withdrawal, no checkbox and Attendance Not Marked; the other 3 children are Present; the session figures are 4, 3, 1. The session on 26/01/2027 has Rayyan with Status Inprocess. | BR-027; BR-031; BR-034; BR-038 |
| AC-092 | Ethan leaves Mandarin Explorers with End date 26/01/2027. | Open the session on 26/01/2027 and the session on 02/02/2027. | The session on 26/01/2027 includes Ethan; the session on 02/02/2027 does not. | BR-028; BR-031 |
| AC-093 | Mandarin Explorers has a past session on 12/01/2027 with no attendance marked. Today is 15/01/2027. | The HQ Enrichment team, HQ Admin, Mei Ling Chua as the trainer of the class, and then a view-only user open this session. | The first three users have Edit and checkboxes; the view-only user sees the attendance results without Edit or checkboxes. | BR-029 |
| AC-094 | Swimming runs on Monday and Wednesday with Exclude public holidays on; 08/02/2027 was a Public Holiday when the class was created. | The user opens the Attendance tab, month 02/2027. | There is no session on 08/02/2027. | BR-030 |
| AC-095 | The class runs on Thursdays and the session on 24/12/2026 has 3 children. On 30/12/2026, a child is added to the class with Start date 31/12/2026. | Open the session on 31/12/2026, then reopen the session on 24/12/2026. | The session on 31/12/2026 has 4 children; the session on 24/12/2026 has 3 children. | BR-031 |
| AC-096 | The session on 12/01/2027 is saved with 3 children Present. On 13/01/2027, the HQ Enrichment team adds Zara to the class with Start date 12/01/2027. | Mei Ling Chua opens the session on 12/01/2027. | Zara is Not Marked; the other 3 children are still Present; the session figures are 4, 3, 1. | BR-032; BR-038 |
| AC-097 | The session on 12/01/2027 has no attendance marked. | Mei Ling Chua selects Edit in Noah’s row, selects Present, leaves the reason empty and saves; then cancels, selects 2 children, selects Absent in Mark selected as, leaves the reason empty and selects Save. | Both times nothing is saved; “Enter a reason for the change.” is shown. | BR-035; VAL-031 |
| AC-098 | Ethan was present at the centre on 12/01/2027 and Absent from the Mandarin Explorers session on the same day. | View the centre attendance for 12/01/2027. | Ethan is present; the centre attendance data is unchanged. | BR-036 |
| AC-099 | Attendance for the session on 12/01/2027 is saved, Amira is Present and Amira’s total sessions attended is 3. | HQ Admin changes Amira to Absent, enters a reason and saves. | Total sessions attended is 2; the class schedule is unchanged. | BR-037 |
| AC-100 | The session on 12/01/2027 is saved and Noah is Absent. | HQ Admin selects Edit in Noah’s row, keeps Absent, enters a reason and saves. | Nothing is saved and “No changes to save.” is shown; the history has no new entry. | VAL-017 |
| AC-101 | Swimming starts on 04/01/2027. | The user selects the month 12/2026. | “No sessions this month.” is shown. | VAL-029 |
| AC-102 | Mandarin Explorers has a session on 05/01/2027; all the children in the class start from 12/01/2027. | Mei Ling Chua selects the session on 05/01/2027. | “No students for this session.” is shown. | VAL-029 |
| AC-103 | Today is 13/01/2027. | Mei Ling Chua, then HQ Admin, select the session on 19/01/2027. | Neither has Edit or checkboxes; “Attendance opens on the day of the session.” is shown. | VAL-030 |
| AC-104 | The session on 12/01/2027 is saved and Noah is Absent. | Mei Ling Chua changes Noah back to Not Marked, enters a reason and saves. | Nothing is saved; “Choose a value from the list.” is shown in Noah’s row. | VAL-032 |

# 7. Glossary

| Term | Definition in This FRS |
|---|---|
| Enrichment class | An Enrichment class opened from a programme of the centre in one term, for one, several or all levels, with weekdays, class time, trainer, classroom, capacity and fee item. On screen, the list of classes is on the Enrichment classes tab. |
| Enrichment programme | The Enrichment content of a centre, used to open many classes. |
| Not started / In progress / Ended / Closed | The class has not started / is running / is past its last session / has been closed. |
| Class time / Own time | The time used for every session of the class / the time set for one session. |
| Enrolment | A child attending an Enrichment class from a start date to an end date. |
| Session | One occurrence of the class on a specific date. |
| Class period | From the start date of the class to the date of the last saved session. |
| Trainer | The Enrichment Trainer in charge of the class. |
| Fee item | A charge created by Finance in Fees & Payments, with a code, category, unit and prices by effective date. |
| Main class | The child’s main class at the centre. |
| Not Marked / Present / Absent | No attendance marked / attended / did not attend. |
| Enrichment stream | Enrichment attendance data, separate from centre attendance. |
