# Functional Requirements Specification — Routines Bulk Record

Project: Busy Bees Asia SMS     Module: Teacher App — Teaching day     Feature: BBA-148 Routines – bulk record

Document code: FRS-4.2.1.04_Routines_Bulk_Record     Sprint: 5     Version: 0.1     Status: DRAFT PENDING CONFIRMATION     Date: 01 Dec 2026

Author: Business Analysis     Reviewer: HaiNguyen     Approver: BBA

## 1. Document control

| Version | Date | Author | Summary of changes | Approved by |
|---|---|---|---|---|
| 0.1 | 26/11/2026 | Business Analysis | Initial draft | HaiNguyen |
| 0.1.1 | 22/12/2026 | Business Analysis | Notify parents both when a routine is created and when it is edited; added the notification template (FR-006, BR-011, AC-016, AC-023); added the “From the family” box (FR-011, AC-025) | |

Readiness: The document includes user stories, functional requirements, business rules, data validation rules and acceptance criteria.

## 2. Purpose and background

On the Teacher App, teachers can see how the class's daily routines are being recorded. A teacher enters the details once for several selected children, adjusts them for individual children when needed, then saves a separate record for each child. Routine types are Meals, Milk, Sleep, Toileting & nappy changes and Mood. Teachers can also view, edit or delete routines already recorded.

The Teacher App and SMS Web share the same routine data. The Teacher App's entry method is designed for quickly recording several children in a class.

## 3. Functional scope

| In scope | Out of scope |
|---|---|
| View the class's routine recording status for the day, including children with no routine yet and required routines still missing. Record for several selected children and adjust for individual children. Notify parents when a routine is created or edited successfully. View a child's routines for the day and edit or delete recorded routines. View the note the parent wrote for that day (From the family). | Attendance and temperature (Attendance App), viewing routines on the Parents App, configuring applicable routine types, required types and Visible to Parents by class level, and the food list (SMS) |

## 4. Actors, roles and access

| Actor | Scope | Permissions / Responsibilities |
|---|---|---|
| Teacher | Assigned classes. | View, create, edit and delete routines for children in assigned classes. |
| System | Routine data, class lists, teacher assignments, daily attendance and routine settings by class level. | Shows the class's children with their attendance. On save, creates a separate record for each selected child, calculates the time since the last entry and the sleep duration, logs the action, sends a notification when a routine is created or edited and provides the data to the Parents App. |

## 5. Feature overview and breakdown

| Module | Feature | Description | User Story |
|---|---|---|---|
| Teaching day | Class routine overview | Shows the children checked in today, recorded routines, children with no routine yet (To do) and required routines still missing. | BBA-148: US-001 |
| Teaching day | Record routines for several children | Enter shared details once, choose children and adjust individually if needed. The system saves each record and notifies parents when a new routine is created. | BBA-148: US-002 |
| Teaching day | View, edit and delete a child's routines | View a child's routines in time order for the day; edit or delete each item. | BBA-148: US-003 |

## 6. Functional requirements by user story

### 6.1 BBA-148: US-001 - Class routine overview

#### User Story

As a teacher, I want to know which children have had their routines recorded today and which are still missing some, so that I can keep track of the whole class.

#### Functional Requirements

| FR ID | Functional requirement |
|---|---|
| FR-001 | The system shows the children checked in today in the selected class, with each child's recorded routines. |
| FR-002 | The system labels children with no routine today as To do and shows the required routines each child is still missing. |

#### Functional Flow - Main

1. The teacher opens Routines and chooses a class, or All my classes to see every assigned class (BR-001; BR-004).
2. The system shows the children checked in today, each child's recorded routines and the number of children labelled To do in the class (FR-001; FR-002; BR-002).
3. For each child, the system lists the required routines that have not been fully recorded (FR-002; BR-003).
4. The teacher selects a child to see their routines for the day (US-003), or selects Record for the class to record for several children (US-002).

#### Functional Flow - Alternative

1. With All my classes, the system groups children by class and shows each class's To do count (BR-004).
2. If no child has checked in, the screen shows a no-data state. If children have checked in but no routine has been recorded, the list still shows the children labelled To do. The system does not create routines automatically.

#### Functional Flow - Exception

1. The system refuses access to classes the teacher is not assigned to (VAL-001).
2. If loading fails, the system shows an error message following the common standard, distinct from the no-data state.

#### Business Rules

| BR ID | Rule |
|---|---|
| BR-001 | Teachers only see the classes they are assigned to. |
| BR-002 | To do is the label for a child who has checked in but has no routine for the day. Each class shows the total number of children with this label. |
| BR-003 | The SMS sets which routine types are required by class level. By default, Infant and Playgroup must record every applicable routine type; other class levels have no required types. A routine type counts as fully recorded when all its required fields are filled in. Teachers see the result; the settings are managed on the SMS. |
| BR-004 | In All my classes mode, every list is grouped by class. |
| BR-005 | Dates and times are shown in the local time of the country where the Centre operates. |

#### Validation Rules

| VAL ID | Condition | System response |
|---|---|---|
| VAL-001 | The teacher opens a class or data outside their assignment. | Access or action is refused. |

#### UI Reference

*Note: The current UX/UI is for reference only and has not been finalised.*

| Screen code / Version | Reference / Link |
|---|---|
| BBA-148: UI-US-001 - Routines: class overview | https://bba-teacher.lovable.app/routines |

#### UI Components / Field Specification

| Field / Control | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Class switcher | Select | Yes | Last selection | BR-001;BR-004;VAL-001 | Choose a class, or All my classes to see every assigned class. |
| Class To do count | Display | — | By class | FR-002;BR-002 | Counts the children checked in today who have no routine for the day. |
| Child row | List | — | Checked-in children | FR-001;BR-002 | Shows the child's name and today's recorded routines. A child with no routine is labelled To do. |
| Missing required routines | Label | — | Hidden | FR-002;BR-003 | Shows the child's missing required routine types, for example Sleep and Toileting & nappy changes. |
| Record for the class | Action | — | Always shown | — | Opens routine entry for several children in the class (US-002). |

#### Data and Audit

| ID | Requirement |
|---|---|
| DATA-001 | Viewing the overview does not create or change routines. |

#### Acceptance Criteria

| AC ID | Given | When | Then | Linked Rule |
|---|---|---|---|---|
| AC-001 | Class Infant A has 12 children, 10 have checked in, no routines yet | Ms Priya opens Routines | The list shows the 10 checked-in children. All 10 are labelled To do and the class To do total is 10. | FR-001;FR-002;BR-002;DATA-001 |
| AC-002 | Mia (Infant) has Meals but no Sleep or Toileting & nappy changes | Ms Priya looks at Mia's row | Mia's row shows two missing required routines: Sleep and Toileting & nappy changes. | FR-002;BR-003 |
| AC-003 | Ms Priya teaches Nursery 2 and K1 Blue | she selects All my classes | The list is split into two groups, Nursery 2 and K1 Blue. Each group shows its class's To do count. | BR-001;BR-004 |
| AC-004 | Ms Priya is not assigned to class K2 Red | she opens the class switcher | The class switcher does not include K2 Red. The teacher also cannot access that class's data. | BR-001;VAL-001 |
| AC-005 | The Centre is in Singapore; Mia's Meals was recorded at 14:05 on 01/12/2026 Singapore time | Ms Priya views Mia's routines | shows 01/12/2026 and 14:05 | BR-005 |

#### Dependencies

Class assignment on the SMS. Check-in and check-out results from the Attendance App. Routine types that apply and required types by class level, configured on the SMS.

### 6.2 BBA-148: US-002 - Record routines for several children

#### User Story

As a teacher, I want to enter shared routine details once for several children in the class and adjust them where they differ, so that I work quickly while still recording each child correctly.

#### Functional Requirements

| FR ID | Functional requirement |
|---|---|
| FR-003 | The teacher chooses a routine type that applies to the class level, enters the shared details once and applies them to several children. |
| FR-004 | The system shows the class's children checked in today, all preselected. The teacher can deselect children it does not apply to and adjust details for individual children in two ways: / • Quick edit on the child's row: Meals changes Amount eaten; Toileting & nappy changes changes Contents; Mood changes Mood. / • Open the child's full form (Open form) to edit every field of the routine type being recorded, including time, type-specific fields, Note and photo. Only that child's record changes. / Milk and Sleep can only be adjusted individually through the full form. |
| FR-005 | On save, the system creates a separate routine record for each selected child. The recorder is the teacher who is logged in. |
| FR-006 | When a new routine is saved or an existing routine is edited successfully, the system sends a push notification on the Parents App to the parents of that child:<br>**Title:** Daily Log Update<br>**Content:** [Child's Name]'s daily log has been updated. Take a look at your child's day at school! |
| FR-007 | For Meals, Milk and Toileting & nappy changes, the system shows how long it has been since the child's last entry of the same type. |

#### Functional Flow - Main

1. The teacher selects Record for the class, then a routine type. The list only shows the types that apply to the class level among Meals, Milk, Sleep, Toileting & nappy changes and Mood (FR-003; BR-008).
2. The teacher enters the shared details once, using the fields of the chosen routine type (BR-009; FR-007; BR-010; BR-014).
3. The system shows the children checked in today, all preselected. The teacher deselects children it does not apply to and adjusts details for individual children (quick edit or the full form) if needed (FR-004; BR-007).
4. The teacher selects Save. The system validates the data (VAL-002 to VAL-006), saves a separate record for each selected child (FR-005; BR-006; BR-012), notifies parents (FR-006; BR-011) and shows how many children were saved successfully.

#### Functional Flow - Alternative

1. Select Close to close the form and discard unsaved details.
2. When recording from a child's routines for the day (US-003), the teacher uses the same form and the system applies it directly to that child.

#### Functional Flow - Exception

1. If data is invalid, the system stops saving and shows the error at the relevant field (VAL-002 to VAL-006).
2. If only some children can be saved, the system keeps the saved records, shows how many children were saved and reports errors for the rest following the common standard.

#### Business Rules

| BR ID | Rule |
|---|---|
| BR-006 | Each selected child has a separate record. Adjusting one child's routine does not affect other children's records. |
| BR-007 | The selection list only includes the class's children checked in today, the same as the overview (FR-001). All children in the list are preselected. Children who have not checked in are not in the list. |
| BR-008 | The Teacher App only shows the routine types the SMS has set to apply to the class level. By default, Milk only applies to Infant and the other types apply to every class level. |
| BR-009 | The form uses the same data fields as SMS Web. / + Meals has Time it happened, Meal type (Breakfast, Morning snack, Lunch, Afternoon snack or Late snack), Amount eaten (All, Most, Some or None) and What was served. / + Milk has Time it happened, Milk prepared (ml) and Milk consumed (ml). / + Sleep has Sleep start time, Sleep end time, Sleep quality (Slept well or Disrupted sleep) and Sleep duration. / + Toileting & nappy changes has Time it happened, Toileting / nappy changes (Diaper, Potty or Accident) and Contents (Wet, BM or Dry). / + Mood has Time it happened and Mood. / Every routine type has a Note and a Photograph. For Milk, Milk consumed is required. For Sleep, Sleep start time and Sleep end time are required. |
| BR-010 | Time it happened defaults to the time the record is created. Sleep start time and Sleep end time default to the nap time window set for the class on the SMS. The teacher can change these times. The system calculates Sleep duration from the start and end times. |
| BR-011 | The system notifies parents every time a save succeeds, both when a new routine is created and when an existing routine is edited. The notification follows the template in FR-006. |
| BR-012 | The Logged by field shows the name of the teacher who is logged in, for example “Logged by Ms Priya Raman”. The teacher cannot change it. |
| BR-013 | Parents only see their own child's routines, and only the types switched on as Visible to Parents for the child's class level. |
| BR-014 | The system saves photos to each child's album by routine type. Before the teacher adds a photo, the Teacher App explains that the photo also appears in the child's album on the Parents App. |
| BR-015 | The system calculates and shows the time since the child's last routine of the same type, for example “3h 10m since the last Milk”. If it is the first today, the system shows “First one today”. Teachers use this for reference. The saved data still follows the SMS Web standard. |

#### Validation Rules

| VAL ID | Condition | System response |
|---|---|---|
| VAL-002 | No child or routine type selected when saving. | Asks the teacher to select children and a routine type. |
| VAL-003 | The teacher has not entered Milk consumed. | Asks for the amount of milk consumed before saving. |
| VAL-004 | The sleep end time is the same as or earlier than the start time. | Asks for an end time after the start time before saving. |
| VAL-005 | Milk consumed is greater than Milk prepared. | Asks for milk consumed that does not exceed milk prepared before saving. |
| VAL-006 | The routine date is after today. | Asks for today or an earlier date before saving. |

#### UI Reference

*Note: The current UX/UI is for reference only and has not been finalised.*

| Screen code / Version | Reference / Link |
|---|---|
| BBA-148: UI-US-002 - Record routines for several children | https://bba-teacher.lovable.app/routines |

#### UI Components / Field Specification

| Field / Control | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Routine type | Select | Yes | — | VAL-002;BR-008 | Options are Meals, Milk, Sleep, Toileting & nappy changes and Mood, based on the settings for the class level. |
| Time it happened | Time | No | Time the routine is created | BR-010 | Applies to Meals, Milk, Toileting & nappy changes and Mood. The teacher can change the time. |
| Time since the last entry | Display | — | Calculated by the system | FR-007;BR-015 | Shown when recording Meals, Milk or Toileting & nappy changes. |
| Meal type / Amount eaten / What was served | Select / Enter | No | — | BR-009 | The options and inputs are listed in BR-009. |
| Milk prepared (ml) | Number | No | — | VAL-005 | Amount of milk prepared. |
| Milk consumed (ml) | Number | Yes (Milk) | — | VAL-003;VAL-005 | Amount of milk consumed; not more than the amount prepared. |
| Sleep start time / Sleep end time | Time | Yes (Sleep) | From the class nap time window (SMS) | VAL-004;BR-010 | Can be changed. |
| Sleep quality | Select | No | — | BR-009 | Slept well / Disrupted sleep. |
| Sleep duration | Display | — | Calculated by the system | BR-010 | Not entered manually. |
| Toileting / nappy changes / Contents | Select | No | — | BR-009 | Diaper / Potty / Accident; Wet / BM / Dry. |
| Mood | Select | No | — | BR-009 | The Mood list is still to be confirmed under OQ-04. |
| Note | Enter | No | Empty | BR-009 | Visible to parents. |
| Photograph | Photo | No | — | BR-014 | Shows a notice before a photo is added. The system saves the photo to the child's album by routine type. |
| Children list | Selection list | Yes | All children checked in today are preselected | FR-004;BR-007;VAL-002 | Only children checked in today. Before saving, the teacher can deselect a child (Remove), quick-edit on the child's row or open the full form (Open form). |
| Save / Close | Action | — | — | VAL-002 to VAL-006 | Save validates and saves the data. Close closes the form and discards unsaved details. |

#### Data and Audit

| ID | Requirement |
|---|---|
| DATA-002 | Each record includes the child, class, Centre, date, routine type, time, type-specific fields, Note, photo, source Teacher App, created by and created at. The system logs the history for every successfully saved record. |

#### Acceptance Criteria

| AC ID | Given | When | Then | Linked Rule |
|---|---|---|---|---|
| AC-006 | Infant A has 10 checked-in children | Ms Priya records Meals for 10 children, chooses Lunch and Amount eaten All, changes Mia alone to Some, then selects Save. | There are 9 records with Amount eaten All and Mia's record with Some. Each record shows “Logged by Priya”, has the source Teacher App and can only be seen by that child's parents. | FR-003;FR-004;FR-005;BR-006;BR-012;BR-013;DATA-002 |
| AC-007 | The class has 10 enrolled children; 8 have checked in and 2 are Absent | the teacher selects Record for the class | The list has the 8 checked-in children, all preselected. The 2 absent children are not in the list. | FR-004;BR-007 |
| AC-008 | Class K1 Blue is at level K1, with the default settings | the teacher selects Record for the class | the routine type list does not include Milk | FR-003;BR-008 |
| AC-009 | The class nap time window on the SMS is 12:00–14:00 | the teacher records Sleep for the whole class | The start time defaults to 12:00, the end time defaults to 14:00 and the system calculates Sleep duration as 2 hours. | BR-010 |
| AC-010 | The Sleep form has Sleep start time 13:00 | the teacher enters Sleep end time 12:30 and selects Save | The system asks for an end time after the start time before saving. | VAL-004;BR-009 |
| AC-011 | Form Milk | the teacher leaves Milk consumed empty and selects Save | The system asks for the amount of milk consumed before saving. | VAL-003 |
| AC-012 | The Milk form has Milk prepared 100 ml | the teacher enters Milk consumed 120 ml and selects Save | The system asks for milk consumed to be reduced to the amount prepared or less before saving. | VAL-005 |
| AC-013 | The teacher deselects all children | the teacher selects Save | The system asks for at least one child to be selected before saving. | VAL-002 |
| AC-014 | The teacher has filled in the Meals form for the whole class | the teacher selects Close | The system closes the form without creating routines or sending notifications. | FR-003 |
| AC-015 | The teacher records Meals for 10 children and 2 cannot be saved | the system finishes saving | The system keeps the 8 saved records, reports 8 children saved successfully and shows the errors for the other 2. | FR-005;BR-006 |
| AC-016 | The teacher creates a new Meals entry for Mia and it saves successfully | the system finishes saving | Mia's parents receive a push notification on the Parents App with the title “Daily Log Update” and the content “Mia's daily log has been updated. Take a look at your child's day at school!”. | FR-006;BR-011 |
| AC-017 | Leo's last Milk was at 09:00 | at 12:10 the teacher opens the Milk form for Leo | The form shows “3h 10m since the last Milk”. | FR-007;BR-015 |
| AC-018 | The teacher records Meals for Mia only | the teacher adds a photo and selects Save | Before the photo is added, the Teacher App explains that it also appears on the Parents App. After saving, the photo is in Mia's Meals album. | BR-014 |
| AC-019 | Today is 01/12/2026 | the teacher records a routine for 02/12/2026 and selects Save | The system asks for today or an earlier date before saving. | VAL-006 |

#### Dependencies

US-001 and the routine screen on the Parents App. Applicable routine types, Visible to Parents and the class nap time window (SMS). The child's photo album and parent notifications.

### 6.3 BBA-148: US-003 - View, edit and delete a child's routines

#### User Story

As a teacher, I want to edit or delete routines recorded by mistake, so that parents see accurate information about their child.

#### Functional Requirements

| FR ID | Functional requirement |
|---|---|
| FR-008 | The system shows a child's routines for the day in time order. |
| FR-009 | The teacher can edit the time and details of a routine. The system records who edited it. |
| FR-010 | The teacher can delete a routine after confirming. The system hides the deleted routine from the Parents App and keeps it in the history. |
| FR-011 | When the teacher selects a child, the system shows the “From the family” box with the note the parent wrote for that day on the Parents App, with “Written by [writer's name]” (BBA-146). |

#### Functional Flow - Main

1. The teacher selects a child on the class overview. The system shows the child's routines for the day in time order (FR-008). If the parent has written a note for that day, the system shows the “From the family” box (FR-011).
2. The teacher opens the routine to edit, updates the details and selects Save. The system validates the data as in US-002, saves the change and records the history. The system notifies the child's parents (FR-006; FR-009; BR-011; BR-016; BR-018).
3. The teacher selects delete on a routine and confirms. The system hides the routine from the Parents App (FR-010; BR-017).

#### Functional Flow - Alternative

1. The teacher can record another routine for the child directly from the child's routines for the day (US-002).
2. Select Close while editing to keep the saved data unchanged.
3. If the teacher cancels the delete confirmation, the system keeps the routine.

#### Functional Flow - Exception

1. If the edited data is invalid, the system keeps the record unchanged and shows the error at the relevant field (VAL-007).
2. If saving fails, the system keeps the previously saved data and shows an error message following the common standard.

#### Business Rules

| BR ID | Rule |
|---|---|
| BR-016 | Editing only updates the selected child's record, even if the record was originally created for several children at once. |
| BR-017 | The teacher must confirm before deleting. After deletion, the routine is hidden from the Parents App and can still be looked up in the history. |
| BR-018 | Each routine stores who created it and who last edited it. The Teacher App shows Logged by and the editor. The change history is kept for reference only. |
| BR-019 | The date of a recorded or edited routine must be today or earlier. Whether routines from previous days can be edited or deleted on the Teacher App is still to be confirmed under OQ-06. |

#### Validation Rules

| VAL ID | Condition | System response |
|---|---|---|
| VAL-007 | Editing a routine with invalid data. | The system applies VAL-003 to VAL-006 and keeps the record unchanged if the data fails. |

#### UI Reference

*Note: The current UX/UI is for reference only and has not been finalised.*

| Screen code / Version | Reference / Link |
|---|---|
| BBA-148: UI-US-003 - Child's routines for the day | https://bba-teacher.lovable.app/routines |

#### UI Components / Field Specification

| Field / Control | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Routine row | List | — | Sorted by time | FR-008;BR-018 | Shows the routine type, Time it happened, type-specific details, Note, photo, Logged by and editor. |
| Edit | Action | — | — | FR-009;BR-016;VAL-007 | Opens the edit form. |
| Delete | Action | — | — | FR-010;BR-017 | Asks for confirmation before deleting. |
| Add another | Action | — | — | — | Opens the routine form for the child being viewed (US-002). |
| “From the family” box | Display | — | Hidden when the parent has not written a note | FR-011 | Shows the parent's note for that day and “Written by [writer's name]”. |

#### Data and Audit

| ID | Requirement |
|---|---|
| DATA-003 | When a routine is edited or deleted, or its photo is updated, the system stores a history entry with the record, old value, new value, who did it and when. The original creator is kept. Deleted routines remain in the history for reference. |

#### Acceptance Criteria

| AC ID | Given | When | Then | Linked Rule |
|---|---|---|---|---|
| AC-020 | Mia has Meals at 11:45 and Sleep at 12:30 | Ms Priya opens Mia's routines for the day. | Meals is shown before Sleep | FR-008 |
| AC-021 | Ms Priya records Meals for the whole class of 10 children, Amount eaten All | Ms Priya changes Mia's Amount eaten to Some and selects Save | Only Mia's record changes. The other 9 children's records stay the same. The screen shows the editor and the history records the change from All to Some. | FR-009;BR-016;BR-018;DATA-003 |
| AC-022 | Mia's 10:00 Milk was recorded by mistake | the teacher deletes it and confirms | The 10:00 Milk is no longer shown to parents. The history records who deleted it and when. | FR-010;BR-017;DATA-003 |
| AC-023 | Mia's Meals has been created | the teacher edits Amount eaten and selects Save | The new details are saved and Mia's parents receive the “Daily Log Update” notification as in FR-006. | FR-006;FR-009;BR-011 |
| AC-024 | Mia's Milk has Milk prepared 120 ml | the teacher changes Milk consumed to 150 ml and selects Save | The system asks for milk consumed that does not exceed milk prepared before saving. | VAL-007;BR-019 |
| AC-025 | Mia's mother has written a note for Mia today on the Parents App | Ms Priya selects Mia on Routines | The “From the family” box shows the mother's note, with “Written by” and her name. | FR-011 |

#### Dependencies

US-001 and US-002. The parent's note written on the Parents App (BBA-146). The full history is viewed on the SMS.

## 7. Appendices

### Appendix A. Glossary

| Term | Meaning in this FRS |
|---|---|
| Routine | A record of one care activity for a child, of type Meals, Milk, Sleep, Toileting & nappy changes or Mood. |
| Record for the class | The button that opens the form to enter shared details once and save a separate record for each selected child in the class. |
| To do | The label for a child who has checked in today and has no routine for the day. |
| Required routine | A routine type that must be recorded every day under the class level settings on the SMS. A routine counts as fully recorded when all required fields are filled in. |
| All my classes | The view of every assigned class, with children grouped by class. |
| Visible to Parents | The SMS setting that decides which routine types parents can see, based on the child's class level. |
| Logged by | The name of the teacher logged in when the routine is recorded. This field is display-only. |
