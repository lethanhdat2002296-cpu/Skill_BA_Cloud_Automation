Functional Requirements Specification

**[FRS-S6-12] Child Record Lookup Tabs**

Project: Busy Bees Asia SMS Module: Children & families › Child record Feature: BBA-67 · 3.1.1.02 Child record tabs: Enrolment, Enrichment, Attendance, Finance (read views)

Document ID: FRS-S6-12_BBA-67 Version: 0.2 Status: Pending confirmation Date: 22/12/2026

Prepared by: Business Analysis Approved by: Hai Nguyen Sign-off: BBA

# 1. Document Control

| Version | Date | Author | Change Summary | Approval |
|---|---|---|---|---|
| 0.1 | 18/12/2026 | Business Analysis | Document created | Pending confirmation |

# 2. Purpose and Background

The child record brings together what other modules record about a child, so that teachers and Centre and HQ staff can quickly view the child's information and answer parents without opening each module. This document describes what each tab shows and which module the data comes from.

# 3. Scope

| In Scope | Out of Scope |
|---|---|
| **- Enrolment tab:** the child's enrolment history: each time the child joins a class (new enrolment, re-enrolment, class transfer, level promotion, Centre transfer) is one row, newest first; temporary withdrawal, withdrawal and graduation do not add a row, they only change the status of the current row; view only. **- Enrichment tab:** the child's enrichment classes, current and ended (class name, programme, schedule, trainer, start date, end date, status); view only, changes are made in Learning › Enrichment. **- Attendance tab:** the child's daily attendance — Present / Absent / On leave, check-in time, check-out time, temperature, Temperature alert of the day, leave type; view only, edits and voids are made in Daily Operations › Child attendance. **- Finance tab:** summary of how the family pays, items to resolve, payments, amount owed, payment schedule, GIRO / CDA accounts, subsidies and subsidy alert, discounts, deposit; view only, except Bill to, which can be edited on the tab. Links to module screens, view permissions, empty states. | Edit, create and send actions (owned by the owning module). Header and Overview tab Guardians, Health, Documents, History tabs Parent view Reports and data export of each module. |

## Related Items

| Item ID / Feature | Requirement Name | Relevance to BBA-67 |
|---|---|---|
| BBA-66 · 3.1.1.01 | Child record – Overview | Child record frame, header, Overview tab, permission to open the record. The Medical alert and the Edit button are shown only on the Overview tab, not on the other tabs. |
| BBA-142 · 3.7.2.01 | Temporary withdrawal | Records the child's temporary withdrawal. The Enrolment and Enrichment tabs change the status of the current class to Temporary withdrawal; the Attendance tab has no rows for the days the child is temporarily withdrawn. |
| BBA-137 – BBA-141 · 3.7.1.01 – 3.7.1.06 | Withdrawal | Records the withdrawal: last day, reason for leaving. The Enrolment tab changes the status of the current row to Withdrawn; the child's enrichment classes end on the last day. |
| BBA-143 · 3.7.2.03 | Graduation – mass mode | Records graduation. The Enrolment tab changes the status of the current row to Finished. |
| CRUD Class | Class management (Class) | Classes (Class code, Class name, Centre, Level, Programme type, Academic year) and the child's status in the class. The Enrolment tab shows the class information, the child's status in the class and opens the Class Detail of the class. |
| BBA-74 · 3.2.1.02 | Temperature readings | Records the temperature readings of the day and the fever threshold. The Attendance tab shows the temperatures and the Temperature alert. |
| BBA-149, BBA-150, BBA-151 · 4.4.1.03 – 4.4.1.05 | Handover photo, pickup verification, gate temperature entry | Check-in and check-out at the gate in the Attendance App: handover photo, choosing an approved pickup person, entering the temperature at check-in and check-out. The Attendance tab shows the check-in time, check-out time and temperature. |
| BBA-77 · 3.2.1.07 | Attendance correction with reason | Edits and voids attendance records with a reason. The Attendance tab shows the data after the edit; voided records are not shown and do not count as attendance days. |
| BBA-113 · 3.2.2.01 | Subsidy compliance alert | Settings and conditions for alerting when a child has not attended enough days to keep the subsidy. The Finance tab shows the subsidy alert at the top of the tab. |
| BBA-80 · 3.6.7.01 | Payment schedule – edit per child | The child's payment template (Bill to) and payment schedule. The Finance tab shows Bill to and the Payment schedule; Bill to can be edited on the tab. |
| BBA-132, BBA-133, BBA-135, BBA-136 | Invoice confirm, email, delete and void | Invoice status and payment status. The Finance tab shows the payments and the amount owed. |
| BBA-86 · 3.6.8.03 | Discount – approve / reject | Discounts assigned to the child and their status. The Finance tab shows the Discounts block. |
| BBA-89 · 3.6.9.01, BBA-91 · 3.6.9.03 | GIRO mandate list, GIRO mandate status | The child's GIRO accounts and their status. The Finance tab shows the GIRO and CDA accounts group; there is no link to the GIRO accounts screen. |
| BBA-95 · 3.6.9.07 | Subsidy per child | The child's subsidies. The Finance tab shows the Subsidies group; subsidies are edited on the Subsidy per child screen. |

# 4. Actors, Roles and Access

| Actor | Scope | 4 tabs |
|---|---|---|
| HQ Admin | All Centres. | Sees all 4 tabs, all data; can view Bill to but not edit it. |
| HQ Enrolment | All Centres. | Enrolment, Enrichment, Attendance; Finance by permission |
| HQ Finance | All Centres. | Sees all 4 tabs; focus on Finance; can edit Bill to. |
| Centre Director, School Admin | Their own Centre. | Sees all 4 tabs; can edit Bill to. |
| Teacher | Their own class. | Enrolment, Enrichment, Attendance; does not see Finance |
| Enrichment Trainer | Their own enrichment classes. | Enrichment only |
| System | Whole system. | Reads module data, calculates summaries, applies permissions, hides or masks protected fields. |

**General rule:** permissions by area, special permissions and protected fields (Hidden / Masked / Read / Edit); what a user cannot do is not shown ; HQ sees children of all Centres, Centre staff see children of their own Centre, Teachers see children of their own class .

# 5. Feature Overview and Breakdown

| **Tab** | **Function** | **Owning Module** | **User Story** |
|---|---|---|---|
| **Enrolment** | Enrolment history: one row each time the child joins a class, status Not start / Inprocess / Temporary withdrawal / Withdrawn / Finished; view only. | Enrolment; Joining & Leaving; Classes | US-001 |
| **Enrichment** | The child's enrichment classes: class, schedule, trainer, start date, end date, status; view only. | Learning › Enrichment | US-002 |
| **Attendance** | Daily attendance: Present / Absent / On leave, check-in time, check-out time, temperature, Temperature alert, leave type; view only. | Daily Operations › Child attendance | US-003 |
| **Finance** | Summary, items to resolve, payments, amount owed, payment schedule, GIRO / CDA, subsidies and subsidy alert, discounts, deposit; view only, except Bill to, which can be edited on the tab. | Fees & Payments | US-004 |

# 6. Functional Requirements by User Story

## 6.1 BBA-67: US-001 - Enrolment tab: the child's enrolment history

### User Story

As a Teacher, I want to quickly see which Centre, class and programme the child is enrolled in, from which date, and what has changed since (temporary withdrawal, withdrawal, Centre transfer, class transfer, graduation), so that I know the child's situation and can answer parents without opening Enrolment or Joining & leaving.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-001 | The Enrolment tab is view-only, with no edit, create or start-case actions; it has one table, "Enrolment history". Data comes from Enrolment, Joining & leaving and Classes. |
| FR-002 | ==Enrolment history shows the rows as set out in BR-003, newest first. Each row shows: Centre, Level, Class code, Class name, Programme type, Academic year, enrolment date, start date, last day, reason for leaving, the child's status in the class. Empty cells show "—".== |
| FR-003 | Unborn child: the enrolment row also shows the expected date of birth. |
| FR-004 | Selecting a row opens the matching screen: an enrolment row opens the enrolment screen in Enrolment; a class transfer or level promotion row opens the Class Detail of the class in Classes; a Centre transfer row opens the matching screen in Joining & leaving. |

### Functional Flow - Main

1\. The user opens the child record and selects the Enrolment tab (FR-001).
2\. The system shows the Enrolment history table, newest first (FR-002).
3\. The user selects a row to open the owning module's screen (FR-004).

### Functional Flow - Alternative

1\. The child is enrolled but has not reached the start date: status Not start with the start date (FR-002; BR-001).
2\. Unborn child: the enrolment row shows the expected date of birth (FR-003).
3\. The child withdraws or graduates: no row is added; the current row changes to Withdrawn or Finished; the tab still shows all rows (FR-002; BR-003; BR-004).
4\. The child re-enrols after withdrawal, moves class, is promoted to the next level or moves Centre: a new row is added at the top; the old row is kept (FR-002; BR-003).
5\. The child is temporarily withdrawn: no row is added; the current row changes to Temporary withdrawal and returns to Inprocess when the temporary withdrawal ends (FR-002; BR-004).

### Functional Flow - Exceptions

1\. None. The tab is view-only; permission to open the child record follows Child record – Overview (BBA-66).

### Business Rules

| BR ID | Rule |
|---|---|
| BR-001 | When the enrolment is confirmed but the start date has not been reached, the child has the status Not start; the start date is still shown. |
| BR-002 | Every change after enrolment (temporary withdrawal, withdrawal, Centre transfer, graduation) belongs to Joining & leaving; class transfers and level promotions belong to Classes; the Enrolment tab only displays them. |
| BR-003 | ==Each time the child joins a class is a separate row; new enrolment, re-enrolment, class transfer, level promotion and Centre transfer create a new row with the child's new class, and the start date is the effective date; the old row is not overwritten or deleted; withdrawn and graduated children remain viewable. Temporary withdrawal, withdrawal and graduation do not add a row; they only change the status of the current row. When the child belongs to several classes in the same Academic year, each class is one row.== |
| BR-004 | ==The child's status in a class on the Enrolment tab is one of: Not start (the start date has not been reached); Inprocess (attending); Temporary withdrawal (temporarily away); Withdrawn (left the school or removed from the class); Finished (moved class, promoted to the next level, moved Centre, graduated or the class ended). The status follows the child's status in the class in Classes.== |

### UI References

| Screen ID / Version | Reference / Link |
|---|---|
| BBA-67: UI-US-001-01 - Enrolment tab | . |

### UI Components / Field Specification

| Field / Control | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Enrolment history | Table | Yes | Newest first | — | FR-002; FR-003; BR-004; selecting a row opens the owning module's screen (FR-004). |

### Data and Audit

| ID | Requirement |
|---|---|
| DATA-001 | The tab reads from Enrolment: each enrolment (Centre, enrolment date, start date, last day, reason for leaving); from the child record: expected date of birth; from Joining & leaving: temporary withdrawal, withdrawal, Centre transfer, graduation (effective date, new Centre, last day, reason for leaving); from Classes: class (Class code, Class name, Level, Programme type, Academic year), the child's status in the class, class transfer, level promotion (new class, effective date). The tab does not write data. |

### Acceptance Criteria

| AC ID | Given | When | Then | Related Rules |
|---|---|---|---|---|
| AC-001 | Ethan was enrolled at Small Wonder Tampines on 2025-11-24, start date 2026-01-05, Level Nursery, class Nursery 1 · Sunbeams, Programme type Full Day, Academic year 2026 | The Teacher opens the Enrolment tab | Enrolment history has 1 row with Centre, Level, Class code, Class name, Programme type, Academic year, the 2 dates, last day "—" and status Inprocess; no edit or start-case button | FR-001; FR-002; DATA-001 |
| AC-002 | Chloe's enrolment was confirmed on 2026-11-11, start date 2027-01-04 | The Teacher opens the Enrolment tab on 2026-11-12 | Status Not start, start date 2027-01-04 | FR-002; BR-001 |
| AC-003 | An unborn child, expected date of birth 2027-01-15, enrolled in Level Infant Care | The Teacher opens the Enrolment tab | The enrolment row shows the expected date of birth 2027-01-15 | FR-003 |
| AC-004 | Mia Wong withdraws, last day 2026-06-30 | The Teacher opens Mia's Enrolment tab | No row is added; Mia's current row has last day 2026-06-30, the reason for leaving the school and status Withdrawn | FR-002; BR-003; BR-004 |
| AC-005 | Ethan has the status Inprocess | The Teacher opens the Enrolment tab | No action to change the status or start a case on the tab | BR-002 |
| AC-006 | Mia has a Centre transfer row | The user selects that row | The matching Joining & leaving screen opens | FR-004 |
| AC-007 | Mia withdrew from Small Wonder Tampines, last day 2026-06-30, then re-enrolled at Small Wonder Punggol, start date 2026-09-01 | The Teacher opens Mia's Enrolment tab | Enrolment history has the Punggol row at the top with status Inprocess; the Tampines row keeps last day 2026-06-30, the reason for leaving the school and status Withdrawn | FR-002; BR-003 |
| AC-008 | Ethan moves from class Nursery 1 · Sunbeams to class K1 1 · Sunflowers, effective date 2027-01-04 | The Teacher opens the Enrolment tab on 2027-01-04 | Enrolment history has a new row at the top with class K1 1 · Sunflowers, start date 2027-01-04, status Inprocess; the Nursery 1 · Sunbeams row is kept with status Finished | FR-002; BR-002; BR-003 |
| AC-009 | Mia is temporarily withdrawn from 2026-11-02 to 2026-11-13 | The Teacher opens Mia's Enrolment tab on 2026-11-05 | No row is added; Mia's current row has status Temporary withdrawal | FR-002; BR-004 |
| AC-010 | Sophie Tan graduates, last day 2026-11-27 | The Teacher opens Sophie's Enrolment tab | No row is added; Sophie's current row has last day 2026-11-27 and status Finished | FR-002; BR-004 |

## 6.2 BBA-67: US-002 - Enrichment tab: the child's enrichment classes

### User Story

As a Teacher, I want to quickly see which enrichment classes the child has taken and is taking, with schedule, trainer, start and end dates, so that I know the child's schedule for the day and can answer parents.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-005 | The Enrichment tab only displays the enrichment classes the child has taken and is taking; there are no actions to add, edit or remove the child from a class. Data comes from Learning › Enrichment. |
| FR-006 | ==Shows each time the child is registered in an enrichment class: Class name, Programme, Schedule, Trainer, Start date, End date, Status as set out in BR-011: Not start / Inprocess / Temporary withdrawal / Withdrawn / Finished.== |
| FR-007 | All / Current / Past filter, All by default: Current shows classes with status Not start, Inprocess, Temporary withdrawal; Past shows classes with status Withdrawn, Finished. |
| FR-008 | A class the child is currently taking shows End date "—". |
| FR-009 | A class with status Withdrawn or Finished shows the reason the child left the class, one of three values: "Removed from the class", "Class closed", "Left the school". |
| FR-010 | View the details of an enrichment class the child is taking. Selecting a class the child is taking on the Enrichment tab takes the user to Learning |
| FR-011 | The child has not taken any enrichment class: show "No enrichment programme for this child." |

### Functional Flow - Main

1\. The user selects the Enrichment tab; the system shows the child's classes (FR-005, FR-006, FR-007).
2\. The user views the schedule, trainer, start date and end date to answer parents (FR-006).
3\. The user selects a class name (FR-010).

### Functional Flow - Alternative

1\. The user selects Past to see ended classes and the reasons for leaving (FR-007, FR-009).
2\. The child withdraws from the Centre: all current enrichment classes end on the last day (FR-009; BR-009).
3\. The child has no enrichment: empty state (FR-011).

### Functional Flow - Exceptions

1\. An Enrichment Trainer opens the record of a child not in their enrichment classes: the record does not open (VAL-001).

### Business Rules

| BR ID | Rule |
|---|---|
| BR-005 | An Enrichment Trainer only sees the enrichment classes assigned to them. |
| BR-006 | The HQ Enrichment team manages enrichment classes and students; every change (adding a child to a class, removing a child from a class, closing a class) is made in Learning › Enrichment; the child record only displays it. |
| BR-007 | A child can take several enrichment classes; all classes appear in the child record. |
| BR-008 | Each child in a class has a start date; End date exists only when the child leaves the class. When the Enrichment team removes a child from a class, they must enter the end date; the status is Withdrawn and the reason for leaving the class is "Removed from the class". |
| BR-009 | When the child withdraws from the Centre, every enrichment class the child attends ends: End date is the child's last day, the status is Withdrawn and the reason for leaving the class is "Left the school". When the child is temporarily withdrawn from the Centre, the current enrichment classes have status Temporary withdrawal for that period. |
| BR-010 | When a class is closed, the children attending it have End date set to the closing date, status Finished and reason for leaving the class "Class closed". |
| BR-011 | ==The child's status in an enrichment class is one of: Not start (the start date has not been reached); Inprocess (attending); Temporary withdrawal (temporarily away from the Centre); Withdrawn (removed from the class or left the Centre); Finished (the class was closed).== |

### Validation Rules

| VAL ID | Condition | System Response |
|---|---|---|
| VAL-001 | The child is not in any enrichment class of the Enrichment Trainer. | Do not show the child record to the Enrichment Trainer. |

### UI References

| Screen ID / Version | Reference / Link |
|---|---|
| BBA-67: UI-US-002-01 - Enrichment tab | No wireframe for this draft yet. |

### UI Components / Field Specification

| Field / Control | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| All / Current / Past | Filter | Yes | All | — | FR-007. |
| Enrichment programmes section | List | Yes | Newest start date first | — | Columns in FR-006; the class name is a link (FR-010). |
| Reason for leaving the class | Text | When status is Withdrawn or Finished | — | — | FR-009; BR-008; BR-009; BR-010. |
| Empty state | Text | When there is no class | "No enrichment programme for this child." | — | FR-011. |

### Data and Audit

| ID | Requirement |
|---|---|
| DATA-002 | ==The tab reads from Learning › Enrichment: class (class name, programme, weekdays, start time, end time, trainer, status Active / Closed, closing date), children in the class (start date, end date, status as set out in BR-011, how it ended: removed from the class, class closed, left the Centre); from Joining & leaving: temporary withdrawal period. The tab does not write data.== |

### Acceptance Criteria

| AC ID | Given | When | Then | Related Rules |
|---|---|---|---|---|
| AC-011 | Ethan attends Mandarin Explorers (Tuesday 15:30–16:15) and Speech & Drama (Thursday 15:30–16:30) from 2026-07-01 | The Teacher opens the Enrichment tab | 2 rows, each with Class name, Programme, Schedule, Trainer, Start date 2026-07-01, End date "—", Status Inprocess | FR-006; FR-007; FR-008; DATA-002 |
| AC-012 | Ethan takes 2 enrichment classes | The Teacher views the Enrichment tab | No button to add, edit or remove the child from a class | FR-005; BR-006; BR-007 |
| AC-013 | The Enrichment team removes Ethan from Little Chefs, End date 2026-06-30 | The Teacher selects Past | Little Chefs shows Status Withdrawn, End date 2026-06-30, "Removed from the class" | FR-007; FR-009; BR-008 |
| AC-014 | The class Art Explorers is closed on 2026-12-18 while Ethan is attending | The Teacher selects Past | Art Explorers shows Status Finished, End date 2026-12-18, "Class closed" | FR-009; BR-010 |
| AC-015 | Lucas withdraws from the Centre, last day 2026-10-31, while attending Speech & Drama | The Teacher opens the Enrichment tab after 2026-10-31 | Speech & Drama is under Past with Status Withdrawn, End date 2026-10-31 and "Left the school" | FR-009; BR-009 |
| AC-016 | The Teacher is viewing the Enrichment tab | Selects "Mandarin Explorers" | The Mandarin Explorers class details screen in Learning › Enrichment opens | FR-010 |
| AC-017 | Adam has no enrichment | The Teacher opens the Enrichment tab | Shows "No enrichment programme for this child." | FR-011 |
| AC-018 | An Enrichment Trainer teaches Speech & Drama; Adam is not in this class | The trainer searches for Adam | Adam's record cannot be opened | VAL-001; BR-005 |
| AC-019 | Ethan attends Mandarin Explorers (Inprocess) and was removed from Little Chefs (Withdrawn) | The Teacher opens the Enrichment tab, then selects Current, then Past | All (default) shows both classes; Current shows only Mandarin Explorers; Past shows only Little Chefs | ==FR-007; BR-011== |

## 6.3 BBA-67: US-003 - Attendance tab: the child's attendance information

### User Story

As a Teacher, I want to quickly see the child's attendance by day (present, absent or on leave, check-in time, check-out time, temperature) and know at once when the child has a fever today.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-012 | The Attendance tab is view-only, with data from Daily Operations › Child attendance; the tab has no edit or void actions. |
| FR-013 | The "Attendance" table lists attendance by day, newest first, with the columns: Date, Status, Check-in, Temp-In, Check-out, Temp-Out, Leave. There are no Child, Class or Centre columns because the tab is inside one child's record. Cells without a value show "—". |
| FR-014 | Leave day: Status is On leave and the Leave column shows the leave type (Personal / Medical). |
| FR-015 | When today's attendance record has a reading at or above the fever threshold, the top of the tab shows a "Temperature alert" bar with the date, each reading at or above the fever threshold (check, time, temperature) and the temperature limit (Temperature limit). |
| FR-016 | The tab only shows main class attendance at the Centre; it does not show enrichment class attendance. |
| FR-017 | The child has no attendance record yet (for example, before the start date): show "No attendance recorded yet." |
| FR-018 | The "Days attended" block above the Attendance table shows: days attended this month (this month); days attended this term (this term), or, between two terms, in the term that just ended (last term); absences recorded (absences recorded). |

### Functional Flow - Main

1\. The user selects the Attendance tab; the system shows the Days attended block and the Attendance table, newest first (FR-018; FR-013).

### Functional Flow - Alternative

1\. Today the child has a temperature reading at or above the fever threshold: the top of the tab shows the Temperature alert (FR-015; BR-013).
2\. Leave day from an approved leave request: Status is On leave and the Leave column shows the leave type (FR-014; BR-014).

### Functional Flow - Exceptions

1\. The child has no attendance record yet: show the empty message (VAL-002).

### Business Rules

| BR ID | Rule |
|---|---|
| BR-012 | Each child is checked in once per day; that check-in is the attendance record; a day with a check-in that is not voided is an attendance day. |
| BR-013 | The Temperature alert only considers today's attendance record and lists every reading of the day at or above the fever threshold. If there is no reading at or above the fever threshold today, it is not shown. |
| BR-014 | Leave days show On leave automatically from approved leave requests. |
| BR-015 | Attendance information is edited; the tab shows the data after the update. Voided records are not shown on the tab and do not count as attendance days; a record re-created after a void is shown as a normal record. |
| BR-016 | Enrichment class attendance is separate; it is not on the tab and does not count towards the child's attendance. |
| BR-017 | Days without attendance and the days the child is temporarily withdrawn have no row on the tab. |
| BR-018 | Days attended counts days with Status Present (BR-012); absences count days with Status Absent; voided records and temporary withdrawal days are not counted. Terms follow the Centre's academic year and terms. |

### Validation Rules

| VAL ID | Condition | System Response |
|---|---|---|
| VAL-002 | The child has no attendance record yet. | Show "No attendance recorded yet." (FR-017). |

### UI References

| Screen ID / Version | Reference / Link |
|---|---|
| BBA-67: UI-US-003-01 - Attendance tab | Prototype: Sprint 6 › Child record › Attendance |

### UI Components / Field Specification

| Field / Control | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Temperature alert | Alert bar | When today has a reading at or above the fever threshold | — | BR-013 | FR-015. |
| Days attended | 3 summary boxes | Yes | — | BR-018 | FR-018. |
| Attendance table | Table | Yes | Newest first | VAL-002 | Columns in FR-013. |

### Data and Audit

| ID | Requirement |
|---|---|
| DATA-003 | The tab reads from Daily Operations › Child attendance: attendance records (date, Status, check-in time, check-out time, voided or not), temperature readings (check, time, temperature), leave (type), temporary withdrawal period; fever threshold by country; from Academic Year - Term: the Centre's terms (name, from date, to date). The tab does not read enrichment attendance or finance data, and does not write data. |

### Acceptance Criteria

| AC ID | Given | When | Then | Related Rules |
|---|---|---|---|---|
| AC-020 | Ethan was present on 29/11/2026: check-in 08:12, temperature 36.5 °C; check-out 17:20, temperature 36.7 °C | The Teacher opens Ethan's Attendance tab | The 29/11/2026 row has Status Present, Check-in 08:12, Temp-In 36.5 °C, Check-out 17:20, Temp-Out 36.7 °C, Leave "—"; no Child, Class or Centre columns | FR-013; BR-012; DATA-003 |
| AC-021 | Today Ethan checks in at 08:05 with a temperature of 37.9 °C and has not checked out; the fever threshold is 37.5 °C | The Teacher opens the Attendance tab | The top of the tab shows the Temperature alert with today's date, the reading Check-in 08:05 · 37.9 °C and Temperature limit 37.5 °C | FR-015; BR-013 |
| AC-022 | Today Ethan checked in with a temperature of 36.6 °C; yesterday had a reading of 37.8 °C | The Teacher opens the Attendance tab | No Temperature alert | FR-015; BR-013 |
| AC-023 | Mia is on Medical leave on 20 and 21/10/2026, request approved | The Teacher opens the Attendance tab | Both days have Status On leave, the Leave column shows Medical, the time and temperature columns show "—" | FR-014; BR-014 |
| AC-024 | Ethan's 14/10/2026 record was voided because the wrong child was checked in, then re-created with check-in 10:25 | The Teacher opens the Attendance tab | There is only one 14/10/2026 row, Check-in 10:25 | BR-015 |
| AC-025 | The Centre Director is viewing Ethan's Attendance tab | The Centre Director views the Attendance table | No edit or void button on the tab | FR-012; BR-015 |
| AC-026 | Mia takes the enrichment class Art Explorers and was marked present in that class on 14/10/2026 | The Teacher opens the Attendance tab | No Art Explorers session in the table | FR-016; BR-016 |
| AC-027 | Mia is temporarily withdrawn from 02/11/2026 to 13/11/2026 | The Teacher opens Mia's Attendance tab | No rows from 02/11/2026 to 13/11/2026 | BR-017 |
| AC-028 | Chloe is enrolled, start date 04/01/2027, with no attendance record yet | The Teacher opens Chloe's Attendance tab | Shows "No attendance recorded yet." | FR-017; VAL-002 |
| AC-029 | Today is 22/12/2026; the Centre's Term 4 ended on 18/12/2026 and the next term has not started; Ethan has 14 Present days in December, 52 Present days in Term 4 and 3 Absent days | The Teacher opens the Attendance tab | The Days attended block shows 14 this month, 52 last term, 3 absences recorded | FR-018; BR-018 |

## 6.4 BBA-67: US-004 - Finance tab: payments, amount owed, GIRO

### User Story

As HQ Finance, I want to see on the child record how the family pays, the payments and the amount owed, items to resolve, the payment schedule, GIRO / CDA accounts, subsidies, discounts and deposits, change who receives the invoices when the family asks, and quickly open the Fees & Payments screens, so that I can answer parents and follow up on amounts owed.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-019 | The "How this family pays" block shows: - Payment method; - Deposit held with the entity holding the deposit; - Outstanding (total amount owed). |
| FR-020 | When there are items to resolve, the top of the tab shows an "Action needed" bar with the number of items. Selecting View opens the "What needs doing" list; each item opens the payment or the related screen in Fees & Payments. |
| FR-021 | When the child has not attended the minimum number of days in the month to keep the subsidy, the top of the tab shows the subsidy alert with the days attended, the minimum days and the days left in the month. |
| FR-022 | The "Payments" table lists the child's payments, newest first, filterable by All / Outstanding. Columns: Payment No., Type, Payer, No. of invoices, Total payable, Collected, Outstanding, Status. Selecting a row opens the payment details screen. |
| FR-023 | Payment schedule: the amount for each month (Month, Fee, Discount, To pay); view only, no link to other screens. |
| FR-024 | GIRO and CDA accounts: the child's GIRO accounts (Type, Bank · account, DDA reference, Submitted as, Status, Pays by GIRO); view only, no link to other screens. |
| FR-025 | Subsidies: the child's subsidies (Subsidy, Per month, Expires, ECDA form, Reference). |
| FR-026 | Discounts: discounts assigned to the child (Discount, Rate, Period, From → to, Added by, Applied). |
| FR-027 | Deposit: deposit table, one row per deposit (Received, Reference, Amount, Remaining); view only, no link to other screens. |
| FR-028 | The deposit is shown in full or masked depending on the viewer's role. |
| FR-029 | The child has no billing data yet: show "No billing yet for this child." |
| FR-030 | Apart from Bill to, the tab is view-only, with no add, edit or delete actions; |
| FR-031 | ==The "Bill to" section sits below the How this family pays block and shows who receives the child's invoices in a table. Users with permission select Edit to change who receives the invoices: Parent or Company.== |

### Functional Flow - Main

1\. HQ Finance selects the Finance tab; the system shows Action needed (when there are items), the subsidy alert (when the conditions are met), How this family pays, Bill to, the Payments table and the Payment schedule, GIRO and CDA accounts, Subsidies, Discounts and Deposit blocks (FR-019 to FR-022, FR-023 to FR-027).
2\. HQ Finance selects a payment; the system opens the payment details screen (FR-022).
3\. Apart from Bill to, the tab has no add, edit or delete actions; to make a change, HQ Finance opens the Fees & Payments screen (FR-030).

### Functional Flow - Alternative

1\. There are items to resolve: HQ Finance selects View on the Action needed bar, then selects "View payment" or "Open in {screen}" on an item (FR-020; BR-023).
2\. Change who receives the invoices: the user selects Edit in Bill to, chooses Parent or Company, chooses a company when Company is selected, then selects Save changes; the system saves, records the history and shows the new recipient (FR-031; BR-024; BR-030; BR-031).
3\. HQ Finance selects the Outstanding filter: the table shows only payments with Outstanding greater than 0 (FR-022; BR-022).
4\. A Singapore citizen child has not attended the minimum number of days this month: the top of the tab shows the subsidy alert (FR-021; BR-027).
5\. A child at a Malaysia Centre: there is no GIRO and CDA accounts group and no Subsidies group (VAL-003).
6\. A child with no billing data: "No billing yet for this child." is shown (FR-029).

### Functional Flow - Exceptions

1\. The role is not allowed to view the Finance tab: the tab is not shown (VAL-004).
2\. Company is chosen but no company is selected: the system does not save and shows a message at the Company field (VAL-005).

### Business Rules

| BR ID | Rule |
|---|---|
| BR-019 | The GIRO and CDA accounts and Subsidies groups and the subsidy alert only exist for children at Singapore Centres. Amounts are shown in the Centre's currency. |
| BR-020 | GIRO account numbers are always masked, showing only the last 4 digits. |
| BR-021 | The payment method comes from the child record. |
| BR-022 | Payment figures and status (Total payable, Collected, Outstanding, Status, Earliest due date, days overdue) come from Fees & Payments. Outstanding in How this family pays is the total Outstanding of the payments. |
| BR-023 | What needs doing contains the items to resolve recorded by Fees & Payments and the overdue payments. When there are no items, Action needed is not shown. |
| BR-024 | ==Bill to is Parent by default. On the parent side, the invoice recipient is the person with the Billing contact role in the Relationship tab, and is not shown on the Finance tab. When Bill to is Parent, only Recipient Parent is shown, without a name. When Bill to is Company, a company must be selected; the table shows Recipient, Company name, Registration number, Billing email, Billing address.== |
| BR-025 | A child has at most 2 GIRO accounts: GIRO CDA and GIRO. |
| BR-026 | GIRO accounts are registered with the Centre's entity; when the child moves to a Centre of another entity, the parent registers GIRO again. |
| BR-027 | The subsidy alert uses the same conditions and figures as the Subsidy compliance alert; the alert is only a reminder and does not change attendance, subsidies or invoices. |
| BR-028 | A subsidy with at most 30 days left to its expiry date has the "Expires soon" label. |
| BR-029 | A discount not applied to the invoice shows Not applied with the reason. |
| BR-030 | Centre Director, School Admin and HQ Finance can edit Bill to; HQ Admin can only view it. Each save records the history: who edited, when, the old value and the new value. |
| BR-031 | The Company list only includes companies in the same country as the child's Centre. Changing Bill to does not change payments or invoices already created. |

### Validation Rules

| VAL ID | Condition | System Response |
|---|---|---|
| VAL-003 | The child belongs to a Malaysia Centre. | Do not show the GIRO and CDA accounts and Subsidies groups. |
| VAL-004 | The role has no permission to view Fees & Payments (Teacher, HQ Enrolment). | Do not show the Finance tab. |
| VAL-005 | Bill to is Company but no company is selected. | Do not save; show "Select a company." at the Company field. |

### UI References

| Screen ID / Version | Reference / Link |
|---|---|
| BBA-67: UI-US-004-01 - Finance tab | Prototype: Sprint 6 › Child record › Finance |

### UI Components / Field Specification

| Field / Control | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Action needed | Alert bar + View button | When there are items to resolve | — | BR-023 | View opens the What needs doing dialog (FR-020). |
| Subsidy alert | Alert bar | When the conditions are met | — | BR-027 | FR-021. |
| How this family pays | 3 summary boxes | Yes | — | FR-028 | FR-019. |
| Bill to | Table section; Edit button opens a dialog; Parent / Company choice; Company list | Yes; Company is required when Company is chosen | Parent | BR-024; BR-030; BR-031; VAL-005 | FR-031. |
| Payments | Table + All / Outstanding filter | Yes | All; newest first | BR-022 | Selecting a row opens the payment details screen (FR-022). |
| Deposit | Table | Yes | — | FR-028 | One row per deposit (FR-027). |

### Data and Audit

| ID | Requirement |
|---|---|
| DATA-004 | The tab reads the payment method from the child record; from Fees & Payments: bill to (Parent / Company), company (name, registration number, email, billing address, country), payment (number, created date, type, payer, number of invoices, Total payable, Collected, Outstanding, status, earliest due date, days overdue), items to resolve (item name, reference, amount, date, note, handling screen), GIRO / CDA account (type, bank, masked number, DDA reference, submitted as, status, pays by GIRO), subsidy (name, monthly amount, expiry date, ECDA form, reference), children in the Subsidy compliance alert (days attended, minimum days), discount (name, rate, period, from, to, added by, applied / not applied reason), deposit (date, reference, amount, remaining, entity), payment schedule (month, fee, discount). The tab only writes the child's Bill to and the Bill to edit history. |

### Acceptance Criteria

| AC ID | Given | When | Then | Related Rules |
|---|---|---|---|---|
| AC-030 | Ethan has payment method GIRO, Bill to Parent, a deposit of SGD 1,180 at Small Wonder Preschools Pte Ltd, total owed SGD 992.98 | HQ Finance opens the Finance tab | How this family pays shows GIRO; "SGD 1,180.00" with Small Wonder Preschools Pte Ltd; Outstanding "SGD 992.98"; the Bill to section has one row with Recipient Parent, no name shown | FR-019; FR-031; BR-022; BR-024; DATA-004 |
| AC-031 | Ethan has 7 payments, 3 with an amount owed: PAY-00118 (SGD 655.40), PAY-00104 (SGD 200.00), PAY-00091 (SGD 137.58) | HQ Finance selects the Outstanding filter | The filter shows All (7) and Outstanding (3); the table only keeps PAY-00118, PAY-00104, PAY-00091 | FR-022; BR-022 |
| AC-032 | PAY-00104 contains invoice SW-TAM-2026-11-0071 (SGD 200.00, not collected) and SW-TAM-2026-11-0072 (SGD 655.40, fully collected); both are 12 days past the due date | HQ Finance views the PAY-00104 row | Total payable "SGD 855.40", Collected "SGD 655.40", Outstanding "SGD 200.00", Status Partially paid, "12 days overdue" | FR-022; BR-022 |
| AC-033 | ADH-00019 is a voided Ad hoc payment | HQ Finance views the Payments table | The ADH-00019 row has Type Ad hoc, Status Voided, Total payable "SGD 0.00" | FR-022; BR-022 |
| AC-034 | Ethan has the items Refund failed (RF-0032, SGD 45.00), GIRO deduction rejected (SW-TAM-2026-11-0071, SGD 200.00, "OCBC · Insufficient funds") and 2 overdue payments PAY-00104, PAY-00091 | HQ Finance opens the Finance tab and selects View | The Action needed bar shows "4 items to resolve"; the What needs doing dialog has 4 items by date, newest first; Payment overdue has the "View payment" button, Refund failed has the "Open in Refunds" button, GIRO deduction rejected has the "Open in GIRO accounts" button | FR-020; BR-023 |
| AC-035 | As AC-034 | HQ Finance selects "View payment" on the Payment overdue item of PAY-00091 | The PAY-00091 details screen opens | FR-020 |
| AC-036 | Ethan has a GIRO CDA account OCBC 501-882-7788 (e-GIRO) and a GIRO account DBS 072-311-4021 (Paper form), both Active | The School Admin selects the GIRO and CDA accounts group | The group shows "GIRO and CDA accounts (2)"; a row "OCBC · •••7788", CDA-2026-0144, e-GIRO, Active, Yes and a row "DBS · •••4021", DDA-2025-0981, Paper form, Active, Yes | FR-024; BR-020; BR-025 |
| AC-037 | Ethan's Basic subsidy expires on 30/06/2027; the Additional subsidy expires in 18 days | The user selects the Subsidies group | The Additional subsidy has the "Expires soon" label; the Basic subsidy has no label | FR-025; BR-028 |
| AC-038 | Ethan is a Singapore citizen at a Singapore Centre; Subsidy compliance alert settings: alert day 18, minimum 4 days; on 20/10/2026 Ethan has attended only 2 days in the month | HQ Finance opens the Finance tab | The top of the tab shows the subsidy alert with Days attended 2, Minimum days 4, Days left this month 12; Ethan's subsidies and invoices do not change | FR-021; BR-027 |
| AC-039 | Ethan at a Singapore Centre has Staff child discount 50% and Second child discount 5%, both applying to school fees | The user selects the Discounts group | Staff child discount shows Applied; Second child discount shows Not applied with the reason "Only one discount applies to an invoice; the higher one is used." | FR-026; BR-029 |
| AC-040 | Ethan's deposit is a masked field for School Admin | The School Admin opens the Finance tab and selects the Deposit group | The Deposit table has 1 row; Deposit held, Amount and Remaining show "SGD •••••" | FR-027; FR-028 |
| AC-041 | Ethan's 2026 payment schedule has Fee SGD 1,710.80 and Discount SGD 855.40 each month | HQ Finance opens the Finance tab | The Payment schedule shows one row per month from Jan 2026 to Dec 2026, To pay "SGD 855.40" | FR-023 |
| AC-042 | Adam belongs to a Malaysia Centre, payment method Bank transfer | HQ Finance opens the Finance tab | Amounts are shown in MYR; no GIRO and CDA accounts or Subsidies groups | VAL-003; BR-019; BR-021 |
| AC-043 | Chloe is enrolled with no billing data yet | HQ Finance opens Chloe's Finance tab | Shows "No billing yet for this child." | FR-029 |
| AC-044 | The Teacher has no permission to view Fees & Payments | The Teacher opens Ethan's record | No Finance tab | VAL-004 |
| AC-045 | HQ Finance has edit permission in Fees & Payments | HQ Finance opens Ethan's Finance tab | Only Bill to has an Edit button; the other blocks have no add, edit or delete buttons, including payment method and Subsidies | FR-030 |
| AC-046 | Ethan's Bill to is Parent | The Centre Director selects Edit in Bill to, chooses Company, chooses ABC Technology Pte Ltd, then selects Save changes | The Bill to table shows Company, ABC Technology Pte Ltd, registration number, email and billing address; the history records Parent → Company · ABC Technology Pte Ltd, who edited and when; the Payments table does not change | FR-031; BR-030; BR-031 |
| AC-047 | The Edit bill to dialog is open | The user chooses Company, selects no company and selects Save changes | The system shows "Select a company."; Bill to does not change | VAL-005 |
| AC-048 | Ethan's Bill to is ABC Technology Pte Ltd | HQ Finance selects Edit, chooses Parent, then selects Save changes | The Bill to table shows only Recipient Parent, with no company information | FR-031; BR-024 |
| AC-049 | Adam is at a Malaysia Centre | The School Admin of the Centre opens Edit bill to and chooses Company | The list shows only companies in Malaysia | BR-031 |
| AC-050 | HQ Admin can only view Bill to | HQ Admin opens Ethan's Finance tab | Bill to shows all information, with no Edit button | BR-030 |
| AC-051 | Ethan has a payment schedule, GIRO accounts, a deposit and items to resolve | HQ Finance opens the Finance tab | Payment schedule, GIRO and CDA accounts and Deposit have no links to other screens; What needs doing still has the "View payment" and "Open in {screen}" buttons | FR-020; FR-023; FR-024; FR-027 |

# 7. Glossary

| Term | Definition in this FRS |
|---|---|
| Read view | A tab that only shows data from another module, with no edit actions. Exception: Bill to on the Finance tab. |
| Enrolment | The final confirmation step after Registration; from this point the child has the Enrolled status, even before the start date or before birth. |
| Day record | All of the child's attendance data for one day. |
| Void | Cancelling an incorrect attendance record; the record is kept in the history and does not count as present. |
| Subsidy alert | An alert when a Singapore citizen child at a Singapore Centre has not attended the minimum number of days in the month to keep the ECDA subsidy; same conditions as the Subsidy compliance alert on the attendance screen. |
| Payment | One collection of money for the child, covering one or more invoices; an Ad hoc payment collects one-off fees and has no invoices. |
| GIRO / CDA | Automatic debit from a bank account / Child Development Account (Singapore). |
| DDA reference | Reference number of the direct debit authorisation with the bank. |
| GIRO CDA / non-CDA | The child's two GIRO accounts: from the Child Development Account and from a regular bank account; invoiced separately. |
