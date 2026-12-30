**[FRS] Progress Reports and Centre Director Approval (BBA-213, BBA-214, BBA-215, BBA-216)**

Project: Busy Bees Asia CRM / SMS     Module: Learning › Progress reports

Feature: Create class reports by period, assign teachers, mark objectives, write summaries, submit to the Centre Director, approve, send back for changes

Document ID: FRS-S7_BBA-213_BBA-214_BBA-215_BBA-216

Version: 0.1     Status: Pending confirmation     Date: 23/12/2026

Prepared by: Business Analysis     Approved by: Hai Nguyen     Sign-off: BBA

# 1. Document Control

| Version | Date | Author | Change Summary | Approval |
|---|---|---|---|---|
| 0.1 | 23/12/2026 | Business Analysis | Create the document for BBA-213, BBA-214, BBA-215, BBA-216. | Pending confirmation |

# 2. Purpose and Background

For each reporting period, HQ Admin creates a report for the class and assigns teachers. The assigned teachers mark each child’s objectives together against the centre’s checklist and rating scale, write the summary, then submit to the Centre Director. The Centre Director approves the report or sends it back with a comment. Approved reports reach parents on the release date; the default is the last day of the period.

# 3. Scope

| In Scope | Out of Scope |
|---|---|
| **BBA-213:** report list, create a class report, assign teachers, mark one child or in bulk, comments, summary, save draft, history.<br>**BBA-214:** submit one report and submit in bulk.<br>**BBA-215:** edit, approve one report and approve in bulk in the class report, publish by release date.<br>**BBA-216:** send back with a comment, edit and resubmit. | Checklist, rating scale, release calendar (BBA-114, BBA-115, BBA-117).<br>Set a separate release date for a centre or class.<br>Set up academic years and terms.<br>Mark reports on the Teacher App, approve on the CD App.<br>Remind teachers who have not submitted; generate PDFs; the parent view screen.<br>Withdraw published reports; export raw data; portfolio. |

# 4. Actors, Roles and Access

| Actor | Scope | Permissions / Responsibilities |
|---|---|---|
| Homeroom teacher | Reports of own class. | Mark, comment and write summaries; submit reports; view previous reports of the children in own class. |
| Assigned teacher (Teacher) | Reports of own class and assigned reports. | Mark, comment and write summaries for all children in the report; save drafts; view previous reports of the children in own class. |
| Centre Director | Reports of own centre. | View, edit, approve and send back submitted reports. |
| HQ Admin | All reports. | Create reports; assign teachers; all permissions of the homeroom teacher; does not approve or send back. |
| HQ Curriculum | All reports. | View only. |
| System | All reports. | Get periods, checklists and rating scales; update statuses; publish on the release date; send notifications; record history. |

# 5. Feature Overview and Breakdown

| **Module** | **Feature** | **Description** | **User Story** |
|---|---|---|---|
| **Progress reports** | Create and manage class reports | List, create, assign teachers, history. | US-001 |
| Progress reports | Mark objectives and write summaries | Mark one child, mark in bulk, summary, save draft. | US-002 |
| Progress reports | Submit to the Centre Director | Check that content is complete, submit one report or in bulk. | US-003 |
| Progress reports | Approve and publish | Edit, approve one report or in bulk, publish. | US-004 |
| Progress reports | Send back and resubmit | Send back with a comment; teachers edit and resubmit. | US-005 |

# 6. Functional Requirements by User Story

## 6.1 BBA-213: US-001 - Create and Manage Class Reports

### User Story

As HQ Admin, I want to create a report for the class in each period and assign teachers to mark it, so that every child in the class has a report on time.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-001 | View the list of class reports; search and filter the list. |
| FR-002 | Create a report for one class in one reporting period. |
| FR-003 | Open a class report to view the child list, statuses, progress and history. |
| FR-004 | Assign teachers to mark the report: add and remove teachers. |
| FR-005 | View a child’s reports from previous periods. |

### Functional Flow - Main

1\. The user opens Learning › Progress reports. The system shows the reports within the user’s view scope (FR-001, BR-001, BR-002).
2\. HQ Admin selects Create report, then chooses the brand, centre, class, academic year, reporting period and teachers (FR-002, BR-003, BR-004).
3\. The system shows the checklist and rating scale that will be used for the class (BR-005).
4\. HQ Admin selects Save. The system creates the report; each eligible child has one Not started report (FR-002, BR-006, BR-008, BR-009).
5\. The user opens the class report. The system shows the child list (FR-003, BR-006, BR-008).

### Functional Flow - Alternative

1\. HQ Admin selects Assign teachers and adds or removes teachers of the report (FR-004, BR-004, BR-007).
2\. The user opens the History tab of the report (FR-003, BR-010).
3\. The teacher selects Past reports in the child’s ⋯ menu. The system shows the child’s reports from previous periods, view-only (FR-005, BR-011).

### Functional Flow - Exceptions

1\. A required field is missing. The system does not save and shows the error at the field (VAL-001).
2\. The class has no checklist or rating scale. The system does not create the report and states what is missing (VAL-002).
3\. The academic year has no release calendar or no period is still Held. The system states the reason in the period selector (VAL-003).
4\. The period gets a report or becomes Released while the form is open. The system does not save and shows an error (VAL-004).

### Business Rules

| BR ID | Rule |
|---|---|
| BR-001 | Teachers see the reports of their own class; the Centre Director sees the reports of their own centre; HQ Admin and HQ Curriculum see all reports. HQ Admin creates reports and assigns teachers. |
| BR-002 | Each row in the list is the report of one class for one term, one month or one half-year. Each month, term or half-year is a separate report and they are not combined. By default, the list shows the most recently created reports first; for the Centre Director, classes with Submitted reports come first. Pagination is 20 / 50 / 100 rows. |
| BR-003 | Reporting periods come from the centre’s Release calendar (BBA-117) for the selected academic year: by month, by term or by half-year. Only periods that are Held can be selected; Released periods are not shown. Example: Odyssey Orchard releases by month, so the selector has months and no terms. |
| BR-004 | Each report has at least one teacher. The system preselects the teachers of the class; HQ Admin adds other teachers of the centre or removes teachers. |
| BR-005 | A class must have a checklist and a rating scale before a report can be created. The checklist is the latest published version for the brand, level and academic year, assigned to the centre and effective no later than the last day of the period (BBA-114). The rating scale is the centre’s scale; a centre without its own scale uses the brand’s shared scale (BBA-115). |
| BR-006 | Only children who have attended the centre for a full 3 months by the first day of the period have a report. Other children are not shown in the child list and are not counted. The number of months is a setting, with a default of 3. How it is calculated is pending in OQ-008. |
| BR-007 | Every assigned teacher can mark every child. When a teacher is removed from the report, what they have already marked is kept. |
| BR-008 | Each child’s report has one of six statuses.<br>+ **Not started:** no content yet.<br>+ **Draft:** has content, not submitted yet.<br>+ **Submitted:** submitted, waiting for Centre Director approval.<br>+ **Returned:** sent back for changes.<br>+ **Approved:** approved, waiting for the release date.<br>+ **Published:** visible to parents. |
| BR-009 | A class report cannot be deleted once created, even when it has no content. |
| BR-010 | The report history includes create, assign teachers, save draft, bulk mark, submit, resubmit, edit during approval, send back, approve and publish. The newest entry is shown first. |
| BR-011 | Current teachers of the class, including teachers who have just taken over the class, can view all reports from previous periods of the children in the class, including reports written by other teachers or in the child’s previous class. Reports opened from Past reports are view-only and cannot be edited. |

### Validation Rules

| VAL ID | Condition | System Response |
|---|---|---|
| VAL-001 | A required field in the Create report form is missing, or Assign teachers has no teacher left. | Do not save. Show under the field: “This field is required.” |
| VAL-002 | The class has no checklist or rating scale according to BR-005. | Do not create the report. Show: “No matching published checklist.”, “No rating scale for this centre or brand.” or “No matching published checklist or rating scale.” |
| VAL-003 | The academic year has no release calendar, or no period is still Held. | Show in the Term / Month field: “No release calendar for this academic year” or “No period can be selected”. |
| VAL-004 | On Save, the period already has a report for the class or has become Released. | Do not save. Show under Term / Month: “This class already has a report for this period.” or “This period is released. Its reports can only be viewed.” |

### UI References

| Screen ID / Version | Reference / Link |
|---|---|
| BBA-213: UI-US-001-01 - Progress reports | Learning › Progress reports, tab All reports: https://prototypeweb-six.vercel.app/index.html?sprint=7&tab=reports7 |
| BBA-213: UI-US-001-02 - Create report | Create report button on the list screen |
| BBA-213: UI-US-001-03 - Class report | Select the class name, or ⋯ › View; Child list and History tabs |
| BBA-213: UI-US-001-04 - Assign teachers | ⋯ › Assign teachers on the class report page |
| BBA-213: UI-US-001-05 - Past reports | Child’s ⋯ › Past reports on the class report page |

### UI Components / Field Specification

| Field / Component | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| **Progress reports screen** |  |  |  |  |  |
| Search | Search box | — | Blank | FR-001 | Search by brand, centre, class or teacher. |
| Brand / Centre / Class / Teacher / Academic year filters | Select | — | All | FR-001 | Filters apply together. When a Brand is selected, the Centre list has only that brand’s centres; when a Centre is selected, Class and Teacher have only that centre’s values. |
| Report table | Table | — | As in BR-002 | BR-002; BR-006; BR-008 | Columns: Centre (with brand), Class (with level), Teacher, Term / Month, Children, Not started, Draft, Submitted, Returned, Approved, Published, Created by, Created on, Actions. Children is the number of children with a report; the six status columns are the number of reports in each status. |
| Actions | Menu | — | — | BR-001; BR-009 | View. There is no Delete. |
| Create report | Button | — | Shown to HQ Admin | BR-001 | Open the create report form. |
| **Create report form** |  |  |  |  |  |
| Brand / Centre / Class | Select | Yes | Blank | BR-001; VAL-001 | Each choice filters the next list. |
| Academic year | Select | Yes | Current year | VAL-001 | The centre’s academic years. |
| Term / Month | Select | Yes | The most recent period that has started and can still be selected | BR-003; VAL-001; VAL-003; VAL-004 | Period name with first and last day. |
| Teachers | Searchable multi-select | Yes | Teachers of the class | BR-004; VAL-001 | Select from the centre’s teachers; each teacher can be removed. |
| Checklist, Rating scale | Text | — | Shown when a period is selected | BR-005; VAL-002 | Checklist name and version for each language, and rating scale name; or what is missing. |
| Cancel / Save | Button | — | — | FR-002 | Cancel closes the form without saving; Save creates the report. |
| **Class report screen** |  |  |  |  |  |
| Heading | Text | — | — | FR-003 | Class name and period; centre, level, period type, first and last day of the period; release date according to BR-023 (with the time when set separately), or the Released label. |
| Report count by status | Text | — | — | BR-006; BR-008 | Six numbers, each showing the number of children in one status. |
| Child list table | Table | — | Child name A–Z | FR-003; BR-006 | Columns: checkbox, Child, Child status, Report language (with checklist name), Objectives (marked / total), Status, Last edited by, Actions. Child status is the child’s status in the class (BBA-67), display only. Under Status: Submitted shows the submitted date and the Centre Director’s name, while the Centre Director sees the submitter’s name; Returned shows the comment; Approved shows the date parents can view the report. Search by child name; filter by Report language and Status. |
| Class ⋯ | Menu | — | Shown to users with available actions | BR-001 | Mark whole class for each language; Submit whole class for the homeroom teacher and HQ Admin; Assign teachers for HQ Admin; the Centre Director has only Approve whole class. When children are selected, the commands change to “selected” with the number of children. |
| Child ⋯ | Menu | — | By permission and status | BR-011; BR-014; BR-019; BR-022 | Teachers and HQ Admin: View; Mark report when the report can be marked; Submit report when the content is complete. Teachers also have Past reports. Centre Director on a Submitted report: Edit, Approve, Send back; on other reports: View. |
| Past reports | List | — | Newest first | FR-005; BR-011 | Each row is one period: Term / Month, Class, Report language, Status, Last edited by. Select a row to open the report, view-only. The list is empty when the child has no previous report. |
| History | Table | — | Newest first | BR-010 | Columns: When, Child, Action, Details, By. Search; filter by Action. |
| **Assign teachers form** |  |  |  |  |  |
| Teachers | Searchable multi-select | Yes | Teachers of the report | BR-004; BR-007; VAL-001 | Add or remove teachers of the centre. |

### Data and Audit

| ID | Requirement |
|---|---|
| DATA-001 | Store the class report: class, academic year, reporting period, marking teachers, created by, created on. Record history according to BR-010: user, time, old value, new value. |
| DATA-002 | Read the release calendar (BBA-117), checklist (BBA-114), rating scale (BBA-115), academic years and terms, the children and teachers of the class, and each child’s centre start date. |

### Acceptance Criteria

| AC ID | Given | When | Then | Related Rules |
|---|---|---|---|---|
| AC-001 | Class Explorers at Odyssey Orchard has reports for 11/2026 and 12/2026. | HQ Admin opens Progress reports and searches for “Explorers”. | There are two separate rows, one for each month; the most recently created row is on top; each row has the number of reports in each status. | FR-001; BR-002 |
| AC-002 | Priya is the homeroom teacher of class Sunbeams; Mei is another teacher of Sunbeams. | HQ Admin, Priya, Mei, HQ Curriculum and the Centre Director each open Progress reports. | Only HQ Admin has Create report. Priya and Mei see the Sunbeams reports and not those of other classes; the Centre Director sees only the reports of their own centre; HQ Admin and HQ Curriculum see all reports. | FR-001; BR-001 |
| AC-003 | Small Wonder Tampines releases by term in 2027; Term 1 runs from 04/01/2027 to 12/03/2027 and is Held; Sunbeams has no Term 1 report. | HQ Admin creates a report for Sunbeams, year 2027, Term 1, keeps the two preselected teachers and selects Save. | The list has one row for Sunbeams, Term 1 · 2027, with Priya and Mei under Teacher; all child reports are Not started; the history has a create entry. | FR-002; BR-003; BR-004; BR-008; DATA-001 |
| AC-004 | Odyssey Orchard releases by month; the months of 2027 are Held and 12/2026 is Released. | HQ Admin opens Create report, selects Explorers, then year 2027 and then year 2026. | Year 2027: Term / Month has months and no terms. Year 2026: December is not in the list. | BR-003 |
| AC-005 | Class Stars has an N2 checklist, the centre has no rating scale of its own and the brand has a shared scale. | HQ Admin selects Stars and a period in the Create report form. | The form shows the checklist name and version and the name of the brand’s shared rating scale; Save creates the report. | BR-005; DATA-002 |
| AC-006 | The period starts on 04/01/2027. Ryan joined the centre on 01/10/2026 and Toby on 02/11/2026; both are in class Daisies. | The homeroom teacher opens the Daisies report. | The child list has Ryan and not Toby; Toby is not counted in the Children column or in the status counts. | FR-003; BR-006 |
| AC-007 | The Sunbeams report has Priya; the class has 20 children. Mei is a teacher at the same centre. | HQ Admin opens Assign teachers, adds Mei and selects Save. | The report’s Teacher is Priya, Mei; Mei sees the Sunbeams report and can mark every child; the history has who added Mei and when. | FR-004; BR-004; BR-007; DATA-001 |
| AC-008 | The Sunbeams report has Priya and Mei; Mei has marked 3 children. | HQ Admin opens Assign teachers, removes Mei and selects Save. | The report’s Teacher is now only Priya; the ratings of the 3 children marked by Mei are kept. | FR-004; BR-007 |
| AC-009 | The Acorns report has 5 children, all Not started. | The homeroom teacher and HQ Admin open the report’s ⋯ menu. | The menu has only View and no Delete. | BR-009 |
| AC-010 | The Honeycombs report has been created, saved as a draft, submitted and sent back. | The homeroom teacher opens the History tab. | All entries are there, with the send-back on top; each entry has the time, child and user. | FR-003; BR-010 |
| AC-011 | In the previous period, Ethan was in class Sunbeams and his report was written by Priya. In this period, Ethan moves to Honeycombs; Chloe is a new teacher of Honeycombs and does not teach Sunbeams. | Chloe opens the Honeycombs report, selects Past reports in Ethan’s ⋯ menu and opens the previous report. | The list has the previous report from Sunbeams; Chloe can view its content and there is no Edit. Chloe still does not see the reports of other children in Sunbeams. | FR-005; BR-001; BR-011 |
| AC-012 | The Create report form is open; at another time, the Assign teachers form is open. | HQ Admin leaves all fields blank and selects Save; at the other time, removes all teachers and selects Save. | Not saved; “This field is required.” is shown under each blank field. | VAL-001 |
| AC-013 | A K2 class has a rating scale but no published checklist for the academic year. | HQ Admin selects the class and period, then Save. | The report is not created; “No matching published checklist.” is shown. | BR-005; VAL-002 |
| AC-014 | The centre has a release calendar for 2026 and none for 2027; all periods of 2026 are Released. | HQ Admin selects the class, then year 2027 and then year 2026. | Term / Month shows “No release calendar for this academic year” and “No period can be selected” respectively. | VAL-003 |
| AC-015 | Two HQ Admins have the Create report form open for Sunbeams, Term 1; one of them has saved. | The other one selects Save. | Not saved; “This class already has a report for this period.” is shown. | VAL-004 |

## 6.2 BBA-213: US-002 - Mark Objectives and Write Summaries

### User Story

As a teacher of the report, I want to mark one child or the whole class over several sittings, so that I can complete the report without losing what I have done.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-006 | Mark each objective against the Rating scale and write Remarks. Remarks are required only when the Rating scale sets that rating as requiring Remarks. |
| FR-007 | Write domain comments and the summary. |
| FR-008 | Automatically show each child’s report in the child’s own language. |
| FR-009 | Mark in bulk for the whole class or the selected children. |
| FR-010 | Save a draft and continue later. |

### Functional Flow - Main

1\. The teacher opens a child’s report. The system automatically shows the checklist in the child’s language and the rating scale; the teacher selects Edit to mark (FR-008, BR-012, BR-013, BR-014).
2\. The teacher selects a rating for each objective and writes Remarks when needed (FR-006, BR-013, BR-014).
3\. The teacher writes domain comments and the summary (FR-007, BR-015).
4\. The teacher selects Save draft. The system saves; a Not started report becomes Draft (FR-010, BR-008).

### Functional Flow - Alternative

1\. The teacher selects Mark whole class, or selects children and then Mark selected, chooses shared ratings, writes a shared summary and saves (FR-009, BR-016).
2\. The period is Released. The system allows editing only of Returned reports; the teacher’s other reports are view-only (BR-017).

### Functional Flow - Exceptions

1\. The teacher saves with no changes. The system does not save and shows a message (VAL-005).
2\. No report can be marked. The system states the reason (VAL-006).

### Business Rules

| BR ID | Rule |
|---|---|
| BR-012 | Each child’s report is in the child’s own language and automatically shows the checklist in that language. Teachers do not choose or change the language in the report. The checklist for each language is its own set of objectives, not a translation. |
| BR-013 | Ratings are only the ratings in the rating scale. An objective with no rating selected is not marked yet. Remarks are required only when the Rating scale (BBA-115) sets that rating as requiring Remarks; for other ratings, Remarks are up to the teacher. A report with required Remarks missing can be saved as a draft, but cannot be submitted or approved. A report with content keeps the checklist and rating scale versions in use when marking started. |
| BR-014 | When a report has several teachers, each of them, including the homeroom teacher, can mark and comment. HQ Admin can mark all domains. When two people edit the same report, each save stores only what that person changed and keeps what the other person saved. |
| BR-015 | Each report has one summary, written in the report language. The input box has no character limit and shows the number of characters entered. Domain comments are optional. |
| BR-016 | Bulk marking is done for each language and applies to Not started, Draft and Returned reports. Each objective takes one shared rating or stays at No change; the shared summary is optional. The ratings and summary entered replace the existing ones for all selected children; objectives left at No change and a blank summary keep the existing content. Bulk marking can be repeated. The form states which ratings need Remarks. To write for one child, including Remarks, open that child’s report. |
| BR-017 | When a period is Released, no report is created and no new report of the period is marked; only Submitted or Returned reports can be completed. Other reports are view-only. |

### Validation Rules

| VAL ID | Condition | System Response |
|---|---|---|
| VAL-005 | Save draft, bulk marking or Assign teachers is saved with no value changed. | Do not save and do not record history. Show: “No changes to save.” |
| VAL-006 | Bulk marking is selected when no report is in a status that can be marked. | Do not open the marking form. Show: “No report can be marked now. Reports waiting for approval, approved or published are read-only. A returned report can be marked again.” |

### UI References

| Screen ID / Version | Reference / Link |
|---|---|
| BBA-213: UI-US-002-01 - Mark report | Select the child name › Edit, or ⋯ › Mark report |
| BBA-213: UI-US-002-02 - Mark the class | Class ⋯ › Mark whole class, Mark selected |

### UI Components / Field Specification

| Field / Component | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| **Child report** |  |  |  |  |  |
| Report information | Text | — | Read-only | BR-012 | Child name and period, status, Class, Teacher, Term / Month, Checklist template, Rating scale. |
| Report language | Text | — | The child’s language | FR-008; BR-012 | Display only; cannot be selected. |
| Objective table | Table | — | One table for each domain | FR-006; BR-014 | Columns: Sub-domain, Objective, Rating, Remarks. |
| Rating | Select | Yes when submitting | Not selected | BR-013 | The ratings in the rating scale. |
| Remarks | Text input | Yes when set by the Rating scale | Blank | BR-013; VAL-007 | The teacher’s remark on the objective. When a rating that requires Remarks is selected, the box shows “Remark required”. |
| Domain comment | Multiline text | No | Blank | FR-007; BR-014 | Comment for each domain. |
| Summary | Multiline text | Yes when submitting | Blank | FR-007; BR-015 | The box name includes the language, for example Summary (English); shows the character count; the box grows with the content. |
| Edit | Button | — | Shown when the user has permission and the report can be marked | BR-014; BR-017 | Switch from view to edit. |
| Save draft | Button | — | — | FR-010; VAL-005 | Save the entered content. |
| **Mark the class form** |  |  |  |  |  |
| General information | Text | — | Read-only | BR-016 | Class, Term / Month, Rating scale, number and names of the children being marked. |
| Rating for the class | Select | No | No change, or the rating all children currently have | BR-014; BR-016 | Table by domain: Sub-domain, Objective, Already rated (children marked / total), Rating for the class. |
| Summary for the class | Multiline text | No | Blank, or the summary all children currently have | BR-015; BR-016 | Show the number of children who already have a summary. |
| Cancel / Save draft | Button | — | — | FR-009 | Cancel does not save; Save draft saves for the children and states the number of reports saved. |

### Data and Audit

| ID | Requirement |
|---|---|
| DATA-003 | Store by child and reporting period: language, checklist version, rating scale, ratings, Remarks, domain comments, summary. Store the status, last edited by and time. |

### Acceptance Criteria

| AC ID | Given | When | Then | Related Rules |
|---|---|---|---|---|
| AC-016 | Ethan’s English report has 20 objectives and is Not started; the rating scale has Beginning, Developing, Proficient. | The homeroom teacher selects Edit, marks 5 objectives, writes Remarks for one objective and selects Save draft. | The Rating box has only the three ratings of the scale; the report is Draft and Objectives is 5 / 20; Last edited by is the homeroom teacher. | FR-006; FR-010; BR-008; BR-013; DATA-003 |
| AC-017 | Marking of Ethan’s report started with checklist v3; HQ publishes v4 during the period. | The teacher reopens Ethan’s report. | The report still has the objectives of v3. | BR-013 |
| AC-018 | The Rating scale sets Not taught yet as requiring Remarks; Developing does not require them. | The teacher selects Developing for objective 3 and Not taught yet for objective 4, leaves both Remarks blank and selects Save draft; then the homeroom teacher submits the report. | Only the Remarks box of objective 4 shows “Remark required”. Save draft succeeds. The report is not submitted and “1 required remark is missing.” is shown; selecting it goes to the Remarks box of objective 4. | FR-006; BR-013; BR-018; VAL-007 |
| AC-019 | The Sunbeams report has Priya, the homeroom teacher, and Mei, both assigned. Kim is not assigned. | Priya, Mei, HQ Admin and Kim each open the report to edit it. | Priya, Mei and HQ Admin can mark and comment for every child; Kim cannot mark. | BR-007; BR-014 |
| AC-020 | Priya and Mei have Ethan’s report open for editing at the same time. | Mei marks Numeracy and selects Save draft; then Priya marks Literacy and selects Save draft. | The report has both Mei’s Numeracy ratings and Priya’s Literacy ratings; Last edited by is Priya. | FR-006; FR-010; BR-014 |
| AC-021 | The homeroom teacher enters a summary of 4,000 characters and leaves domain comments blank. | The teacher selects Save draft, then reopens the report. | The full summary is kept; the character count shows 4,000. | FR-007; FR-010; BR-015 |
| AC-022 | Mia’s language is Chinese and Noah’s is English. The class has an English checklist and a Chinese checklist. | The teacher opens Mia’s report and Noah’s report. | Mia’s report automatically shows the Chinese checklist, with Report language Chinese; Noah’s report automatically shows the English checklist, with Report language English. | FR-008; BR-012 |
| AC-023 | Noah’s report is Draft, with Report language English. | The homeroom teacher and HQ Admin select Edit. | Report language is display only, with no option to choose another language. | BR-012; DATA-003 |
| AC-024 | The class has 4 English reports that can be marked: 3 children already have a rating for objective 1 and 1 child does not. | The teacher selects Mark whole class for English, selects Developing for objective 1, leaves the other objectives at No change, leaves the summary blank and saves. | All 4 children have Developing for objective 1; each child’s ratings for the other objectives and summary are kept. | FR-009; BR-016 |
| AC-025 | As in AC-024. | The teacher selects 2 children, selects Mark selected, selects Proficient for objective 1, enters a summary and saves. | The 2 children have Proficient and the same summary; the other 2 children are unchanged; the history of the 2 children has a bulk marking entry. | FR-009; BR-010; BR-016 |
| AC-026 | Term 3 is Released; the class has 1 Draft report, 1 Returned report and 1 Published report. | The homeroom teacher opens each report. | Only the Returned report has Edit; the other two are view-only. | BR-017 |
| AC-027 | Ethan’s report is open for editing. | The teacher selects Save draft without changing anything. | Not saved; “No changes to save.” is shown; the history has no new entry. | VAL-005 |
| AC-028 | All reports of the class are Submitted or Published. | The teacher selects Mark whole class. | The marking form does not open; the message in VAL-006 is shown. | VAL-006 |

## 6.3 BBA-214: US-003 - Submit Reports to the Centre Director

### User Story

As a homeroom teacher, I want to submit one report or the whole class to the Centre Director, so that reports are approved on time.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-011 | Check that the report is complete and signed before submitting. |
| FR-012 | Submit one child’s report. |
| FR-013 | Submit in bulk for the whole class or the selected children. |

### Functional Flow - Main

1\. The homeroom teacher opens the child’s report, signs in the Signature box and selects Submit report. The system checks that the content is complete and signed (FR-011, BR-018, BR-019).
2\. The homeroom teacher confirms. The system changes the report to Submitted and notifies the Centre Director (FR-012, BR-020).

### Functional Flow - Alternative

1\. The homeroom teacher selects Submit whole class, or selects children and then Submit selected. The system lists the complete and incomplete reports; the teacher signs once and submits the complete reports (FR-013, BR-021).
2\. The homeroom teacher selects Cancel in the confirmation dialog. The report keeps its status (FR-012, FR-013).

### Functional Flow - Exceptions

1\. The report is incomplete or not signed. The system does not submit it and points to what is missing (VAL-007).
2\. Bulk submission is selected when no report is complete. The system does not submit and states the reason (VAL-008).
3\. The report has already been processed by another user. The system does not save and shows the latest status (VAL-009).

### Business Rules

| BR ID | Rule |
|---|---|
| BR-018 | A report can be submitted when every objective has a rating, all Remarks required by the Rating scale are entered, and it has a summary and the submitter’s signature. The submitter signs by entering their full name in the Signature box. Domain comments are optional. Saving a draft does not need a signature. |
| BR-019 | Only the homeroom teacher of the class and HQ Admin submit reports, when the report meets BR-018. When a class has several homeroom teachers, any of them can submit. |
| BR-020 | A Submitted report is view-only for teachers and HQ Admin. The Centre Director of the centre receives an in-system notification. |
| BR-021 | Bulk submission submits only complete reports in Draft or Returned status. The submitter signs once in the Submit reports dialog, and the signature applies to all submitted reports. Incomplete reports are unchanged and show what is missing. The Centre Director receives one notification stating the class, period and number of reports. |

### Validation Rules

| VAL ID | Condition | System Response |
|---|---|---|
| VAL-007 | A report that is incomplete according to BR-018 is submitted or approved. | Do not proceed. Show: “{n} objectives not marked yet.”, “{n} required remarks are missing.”, “The summary is missing.”, “Sign the report before submitting it.” according to what is missing; selecting a message goes to the missing item. |
| VAL-008 | Bulk submission has no report that meets the conditions. | Do not submit. Show: “No report is ready to send.” |
| VAL-009 | The report status has changed since it was opened. | Do not save. Show: “This report has already been processed.” and the latest status. |

### UI References

| Screen ID / Version | Reference / Link |
|---|---|
| BBA-214: UI-US-003-01 - Submit report | Submit report button in the child’s report; ⋯ › Submit report |
| BBA-214: UI-US-003-02 - Submit reports | Class ⋯ › Submit whole class, Submit selected |

### UI Components / Field Specification

| Field / Component | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Signature | Text input | Yes when submitting | Blank; shown to users who can submit | BR-018; VAL-007 | At the end of the report, enter the full name to sign. |
| Submit report | Button + confirmation dialog | — | Shown to users who can submit according to BR-019 | FR-012; VAL-007 | The confirmation dialog states the child name, period and Centre Director’s name; Cancel and Submit buttons. Newly entered content is saved together with the submission. |
| Missing items | List of links | — | Shown when items are missing | VAL-007 | Select an item to go to it. |
| Submit reports dialog | Table | — | — | FR-013; BR-021; VAL-008 | States the class, period and Centre Director. Columns: Child, Report language, Status, Result. Result is Submitted or what is missing. Has a required Signature box. The Submit button shows the number of reports to submit. |

### Data and Audit

| ID | Requirement |
|---|---|
| DATA-004 | Store each submission and resubmission: submitter, signature, time, report content at submission. |

### Acceptance Criteria

| AC ID | Given | When | Then | Related Rules |
|---|---|---|---|---|
| AC-029 | Ethan’s report is Draft, with 20 / 20 objectives marked, a summary and no Remarks. | The homeroom teacher enters their full name in Signature, selects Submit report and confirms. | The status is Submitted; the report has the signature and submission time; the Centre Director receives a notification; the teacher can only view the report. | FR-011; FR-012; BR-018; BR-020; DATA-004 |
| AC-030 | Sunbeams has Priya, the homeroom teacher, and Mei. | Priya and Mei open Ethan’s Draft report to edit it. | Priya has Submit report; Mei has only Save draft. | BR-019 |
| AC-031 | The class has 5 reports: 2 complete Draft, 1 complete Returned, 1 Draft missing 5 objectives and the summary, 1 Not started. | The homeroom teacher selects Submit whole class, signs once and confirms. | The confirmation dialog states the 3 reports to submit and what is missing in the other 2 reports. The 3 reports become Submitted with the same signature and the other 2 reports are unchanged; the Centre Director receives one notification. | FR-013; BR-021 |
| AC-032 | Noah’s report has 2 objectives not marked, no summary and no signature. | The homeroom teacher selects Submit report. | Not submitted; “2 objectives not marked yet.”, “The summary is missing.” and “Sign the report before submitting it.” are shown; selecting the first line goes to the unmarked objective. | FR-011; VAL-007 |
| AC-033 | All reports of the class that can be marked are missing a summary. | The homeroom teacher selects Submit whole class. | Not submitted; “No report is ready to send.” is shown. | VAL-008 |
| AC-034 | Two homeroom teachers have Ethan’s report open; one of them has submitted it. | The other one selects Save draft. | Not saved; “This report has already been processed.” and the status Submitted are shown. | VAL-009 |

## 6.4 BBA-215: US-004 - Approve and Publish Reports

### User Story

As a Centre Director, I want to review and approve submitted reports right in the class report, so that parents receive reports on the release date.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-014 | View submitted reports in the class report. |
| FR-015 | Edit the content of a submitted report and save it without deciding yet. |
| FR-016 | Approve one child’s report. |
| FR-017 | Approve in bulk for the whole class or the selected children. |
| FR-018 | Publish approved reports to parents by release date. |

### Functional Flow - Main

1\. The Centre Director opens Progress reports; classes with Submitted reports are on top. The Centre Director opens the class report (FR-014, BR-002, BR-022).
2\. The Centre Director selects Edit in the child’s ⋯ menu to view the content, or selects Approve directly, then confirms (FR-016, BR-022).
3\. The system changes the report to Approved or Published according to the release date (FR-018, BR-023).
4\. On the release date, the system changes Approved reports to Published and notifies parents (FR-018, BR-023, BR-025).

### Functional Flow - Alternative

1\. The Centre Director edits the content and selects Save changes. The system saves; the report stays Submitted (FR-015, BR-024).
2\. The Centre Director edits the content and selects Approve. The system saves the edits and approves the report (FR-015, FR-016, BR-024).
3\. The Centre Director selects Approve whole class, or selects children and then Approve selected. The system approves the complete reports (FR-017, BR-026).

### Functional Flow - Exceptions

1\. Content is missing after editing. The system does not approve the report and points to what is missing (VAL-007).
2\. The report is no longer Submitted. The system does not save and shows the latest status (VAL-009).

### Business Rules

| BR ID | Rule |
|---|---|
| BR-022 | Only the Centre Director of the centre approves and sends back reports, with one approval level. Other roles can only view Submitted reports. |
| BR-023 | The default release date is the last day of the reporting period. A class with its own release date for the period follows that date and time. A report approved before the release date is Approved and automatically becomes Published on that date. A report approved on or after the release date is Published immediately. Example: the January period from 01/01 to 31/01 has the release date 31/01; approval on 29/01 gives Approved and approval on 31/01 gives Published. |
| BR-024 | The Centre Director can edit every part of a Submitted report. Save changes saves the edits and keeps the status Submitted; Approve and Send back also save the edits. Approved and Published reports cannot be edited. The system records who last edited the report, including the Centre Director. |
| BR-025 | Parents see only Published reports and receive an in-app notification when a report is published. Ratings set as hidden from parents in the rating scale (BBA-115) are not shown. |
| BR-026 | Bulk approval is done in the class report menu, for the whole class or the selected children. Incomplete reports are not approved and stay Submitted. The status of each report after approval follows BR-023. |

### UI References

| Screen ID / Version | Reference / Link |
|---|---|
| BBA-215: UI-US-004-01 - Edit, Approve | Child’s ⋯ › Edit, Approve on the class report page |
| BBA-215: UI-US-004-02 - Approve reports | Class ⋯ › Approve whole class, Approve selected |

### UI Components / Field Specification

| Field / Component | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| **Report under approval** |  |  |  |  |  |
| Report content | Form | — | Submitted content | FR-014; FR-015; BR-024 | Same as the child report in US-002, plus the submitter’s signature, Sent by, Last edited by, and the Held or Released status of the period. |
| Release date notice | Text | — | As in BR-023 | BR-023 | “Approval publishes this report to parents.” or the date and time parents can view the report. |
| Save changes | Button | — | — | FR-015; BR-024; VAL-005 | Save the edits and keep the status Submitted. |
| Approve | Button + confirmation dialog | — | — | FR-016; VAL-007; VAL-009 | The confirmation dialog states the child name, period and status after approval; Cancel and Approve buttons. Available in the child’s ⋯ menu and in the open report. |
| Send back | Button | — | — | US-005 | Open the comment dialog. Available in the child’s ⋯ menu and in the open report. |
| **Approve reports dialog** |  |  |  |  |  |
| Report list | Table | — | — | FR-017; BR-026 | Columns: Child, Class, Term / Month, Result. Result is Approved, Published or what is missing. The Approve button shows the number of reports to approve. |

### Data and Audit

| ID | Requirement |
|---|---|
| DATA-005 | Store the approver, approval time, publish time and the content edited by the Centre Director (old value, new value). |

### Acceptance Criteria

| AC ID | Given | When | Then | Related Rules |
|---|---|---|---|---|
| AC-035 | Class Blossoms has 2 Submitted reports; class Acorns was created later and has no Submitted report. | The Centre Director opens Progress reports, opens Blossoms and the ⋯ menu of a Submitted report. | Blossoms is above Acorns; the menu has Edit, Approve and Send back; the submitter and submitted date are under the status. | FR-014; BR-002; BR-022 |
| AC-036 | The user is a homeroom teacher, HQ Admin or HQ Curriculum. | The user opens the class report and the ⋯ menu of a Submitted report. | The report can be viewed; there is no Approve or Send back. | BR-022 |
| AC-037 | The January period runs from 01/01/2027 to 31/01/2027; Orla’s report is Submitted. | The Centre Director approves on 29/01/2027. | The report is Approved and parents do not see it yet. On 31/01/2027 the report becomes Published and parents receive a notification. | FR-016; FR-018; BR-023; BR-025; DATA-005 |
| AC-038 | As in AC-037. | The Centre Director approves on 31/01/2027. | The report is Published immediately; parents receive a notification. | FR-018; BR-023 |
| AC-039 | Ethan’s report is Submitted. | The Centre Director changes objective 2 from Beginning to Developing, then approves. | The report stores Developing; Last edited by is the Centre Director; the history has the old value and new value; the report can no longer be edited. | FR-015; BR-024; DATA-005 |
| AC-040 | Mia’s report is Submitted. | The Centre Director selects Edit, edits the summary and selects Save changes. | The new summary is saved; the report stays Submitted; Last edited by is the Centre Director; the history has an edit entry. | FR-015; BR-024 |
| AC-041 | The January period ends on 31/01/2027; class Explorers has its own release date 25/01/2027, 18:00; class Voyagers does not. | The Centre Director approves the reports of both classes on 26/01/2027. | The Explorers report is Published immediately; the Voyagers report is Approved and becomes Published on 31/01/2027. | FR-018; BR-023 |
| AC-042 | The class has 9 Submitted reports, of which 1 report is missing the summary. | The Centre Director selects Approve whole class and confirms. | The confirmation dialog states the 8 reports to approve and what is missing in 1 report; the 8 reports are approved and 1 report stays Submitted. | FR-017; BR-026 |
| AC-043 | The rating scale has Not taught yet set as hidden from parents; Ethan’s Published report has one objective with this rating. | Ethan’s parents view the report. | The rating Not taught yet is not shown. | BR-025 |
| AC-044 | The Centre Director is viewing Noah’s report and clears the summary. | The Centre Director selects Approve. | Not approved; “The summary is missing.” is shown. | VAL-007 |
| AC-045 | The Centre Director has the report open in two windows and has sent it back in the first window. | The Centre Director selects Approve in the second window. | Not saved; “This report has already been processed.” and the status Returned are shown. | VAL-009 |

## 6.5 BBA-216: US-005 - Send Back and Resubmit Reports

### User Story

As a Centre Director, I want to send a report back with a comment, so that teachers fix the right part and resubmit it.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-019 | Send a report back with a comment. |
| FR-020 | Teachers view the comment on a returned report. |
| FR-021 | Teachers edit and resubmit the report. |

### Functional Flow - Main

1\. The Centre Director selects Send back in the child’s ⋯ menu or in the open report, enters a comment and confirms. The report is Returned; the submitter receives a notification (FR-019, BR-027).
2\. The teacher opens the report and views the comment, who sent it back and when (FR-020, BR-027).
3\. The teacher edits the report and the homeroom teacher resubmits it. The report returns to Submitted (FR-021, BR-028).

### Functional Flow - Alternative

1\. The Centre Director selects Cancel in the comment dialog. The report keeps its status (FR-019).

### Functional Flow - Exceptions

1\. No comment is entered. The system does not send the report back (VAL-010).
2\. The report is resubmitted with content missing. The system does not submit it (VAL-007).

### Business Rules

| BR ID | Rule |
|---|---|
| BR-027 | A comment is required to send a report back. The Centre Director’s latest edits are saved together with the comment. A Returned report is open again for the teachers of the report to edit, even when the period is Released. |
| BR-028 | Resubmission follows BR-018 and BR-019 and needs a new signature. The report keeps the Returned status and the comment until it is resubmitted, even after a teacher saves a draft. The comments of every send-back are kept in the history. |

### Validation Rules

| VAL ID | Condition | System Response |
|---|---|---|
| VAL-010 | A report is sent back with no comment entered. | Do not send back. Show: “Enter a comment so the teacher knows what to change.” |

### UI References

| Screen ID / Version | Reference / Link |
|---|---|
| BBA-216: UI-US-005-01 - Send back | Child’s ⋯ › Send back, or the Send back button in the open report |
| BBA-216: UI-US-005-02 - Returned report | Child report in Returned status |

### UI Components / Field Specification

| Field / Component | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Comment | Multiline text | Yes | Blank | VAL-010 | Comment to the teacher. |
| Cancel / Send back | Button | — | — | FR-019 | Cancel closes the dialog without sending back; Send back returns the report. |
| Centre Director’s comment | Information block | — | Shown at the top of the report when Returned | FR-020; BR-028 | Comment, who sent it back, time. |

### Data and Audit

| ID | Requirement |
|---|---|
| DATA-006 | Store each send-back: who sent it back, time, comment. |

### Acceptance Criteria

| AC ID | Given | When | Then | Related Rules |
|---|---|---|---|---|
| AC-046 | Noah’s report is Submitted, submitted by Priya. | The Centre Director selects Send back, enters “Add examples to the Numeracy section” and confirms. | The status is Returned; Priya receives a notification; the comment, the Centre Director’s name and the time are shown at the top of the report. | FR-019; FR-020; BR-027; DATA-006 |
| AC-047 | Noah’s report is Returned. | Mei edits the Numeracy section and selects Save draft; then Priya resubmits the report. | After Mei saves, the report is still Returned and keeps the comment. After Priya submits, the report is Submitted; the history has the send-back and the resubmission. | FR-021; BR-028 |
| AC-048 | The Send back dialog is open with no comment. | The Centre Director selects Send back. | The report stays Submitted; “Enter a comment so the teacher knows what to change.” is shown. | VAL-010 |

# 7. Open Questions

| OQ | Decision owner | Question | Current draft assumption |
|---|---|---|---|
| OQ-008 | BBA | How is it determined that a child has attended the centre for at least 3 months? | — |

# 8. Glossary

| Term | Definition in This FRS |
|---|---|
| Class report | The report of one class in one period, made up of each child’s report. |
| Reporting period (Term / Month) | A month, term or half-year, according to the centre’s release calendar. |
| Release date | The date from which parents can view an approved report: the last day of the period, or a date set for the class. |
| Held / Released | The period is still open for working on reports / the period has been closed by HQ and opened to parents. |
| Not started / Draft | No content yet / has content, not submitted yet. |
| Submitted / Returned | Waiting for Centre Director approval / sent back for changes. |
| Approved / Published | Approved, waiting for the release date / published to parents. |
| Remarks | The teacher’s note next to each objective, required only when the Rating scale sets that rating as requiring Remarks. |
