**View and Edit Daily Routines**

Project: Busy Bees Asia SMS Module: Daily Operations Function: BBA-78 -
Daily routines - view & edit (web)

Document ID: BBA-78-3.2.3.01_Daily_Routines_View_and_Edit_Web Version:
0.1 Status: DRAFT - PENDING CONFIRMATION Date: 19/11/2026

Prepared by: Business Analysis Approved by: BA Manager Sign-off: BBA

# 1. Document Control

| Version | Date       | Author            | Change Summary    | Approval  |
|---------|------------|-------------------|-------------------|-----------|
| 0.1     | 19/11/2026 | Business Analysis | Initial document. | HaiNguyen |

# 2. Purpose and Context

This FRS covers viewing, recording, editing and deleting children’s
daily routines on SMS web. Users can check records by class and day,
find missing entries and set which routine types apply to each level,
which are required and which parents can see.

The data includes meals, milk, sleep, toileting and nappy changes, and
mood. The related apps record or display the same records. This document
covers SMS web functions only.

# 3. Scope

| In scope                                                                                                                                                                                                                                      | Out of scope                                                                                                                                                                                    |
|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| View, search and filter routines by class/day and record source; record for one child or a class; edit, delete and view history; add, edit and delete images by routine type; set applicable, mandatory and parent-visible routines by level. | Screens and actions on Teacher App, Parents App, CD App or tablets; menu management; attendance; health records; medication; approval workflow design and app notification delivery mechanisms. |

# 4. Actors, Roles and Access

| Actor                              | Scope                                                 | Permissions / Responsibilities                                                                                                                                                                     |
|------------------------------------|-------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Authorised SMS user                | Classes, Centres and data within the permitted scope. | View, record, edit and delete routines and manage images according to permissions. Teachers/Senior Teachers work within their assigned classes; CD/Admin users work within their configured scope. |
| User with configuration permission | Permitted configuration scope.                        | Set applicable, mandatory and parent-visible routine types by level within the permitted scope.                                                                                                    |
| System                             | Routine records and related settings.                 | Check permissions, calculate sleep duration, identify missing entries, and save data and history.                                                                                                  |

# 5. Feature Overview and Functional Breakdown

BBA-78 contains four User Stories. Section 6 gives the detailed
requirements.

| Module         | Function                                    | Description                                                                                         | User Story     |
|----------------|---------------------------------------------|-----------------------------------------------------------------------------------------------------|----------------|
| Daily routines | View and search                             | View by class/day; search by child name and filter missing entries and record source.               | BBA-78: US-001 |
| Daily routines | Record routines                             | Record for one child or the whole class on SMS web.                                                 | BBA-78: US-002 |
| Daily routines | View details, edit, delete and view history | View the full record, edit, delete, manage images and view change history according to permissions. | BBA-78: US-003 |
| Daily routines | Routine settings                            | Set applicable, mandatory and parent-visible routine types by level.                                | BBA-78: US-004 |

# 6. Functional Requirements by User Story

## 6.1 BBA-78: US-001 - View and search daily routines

### User Story

As an authorised SMS user, I want to view children’s routines by class
and day and find missing entries so that I can monitor care within my
assigned scope.

### Functional Requirements

| FR ID  | Functional Requirements                                                                                                                                                                                                                                 |
|--------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| FR-001 | The system displays each child’s routines for the selected class and day, including missing required entries. Routine types appear in this order: Meals, Milk, Sleep, Toileting & nappy changes, Mood. Class defaults to All and Day defaults to Today. |
| FR-002 | Users can search by child name and filter by class, missing entries and record source: SMS, Teacher app or CD app. The record source filter defaults to All.                                                                                            |

### Functional Flow - Main

1\. The user opens Daily operations \> Daily routines. Class defaults to
All and Day defaults to Today. The user can select another class or day.

2\. The system displays each child, their recorded routines and any
missing required entries based on the settings.

3\. The user searches or filters the list. The system displays the
matching results.

### Functional Flow - Alternative

1\. No routines have been recorded for the selected day: The system
shows that no data is available. It does not create records
automatically.

### Functional Flow - Exception

1\. The class or data is outside the user’s permitted scope: The system
denies access under VAL-001.

2\. Data cannot be loaded: The system shows an error under the standard
system rules. It does not present a loading failure as a successful
empty result.

### Business Rules

| BR ID  | Rule                                                                                                                                                                                                                                                                                               |
|--------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| BR-001 | Users can view and work with data only within their permitted scope.                                                                                                                                                                                                                               |
| BR-002 | Required routine types are set by level. By default, applicable routines are mandatory for Infant and Playgroup; routines are not mandatory for other levels. A routine type is complete when all its required fields are filled in. The class screen shows each child’s missing required entries. |

### Validation Rules

| VAL ID  | Condition                                                             | System Response                                           |
|---------|-----------------------------------------------------------------------|-----------------------------------------------------------|
| VAL-001 | The user lacks permission or the data is outside the permitted scope. | Deny access or reject the action.                         |
| VAL-002 | A class or day has not been selected when searching routines.         | Ask the user to complete the selections before searching. |

### UI Reference

| Screen ID / Version                             | Reference / Link                                                                                          |
|-------------------------------------------------|-----------------------------------------------------------------------------------------------------------|
| BBA-78: US-001 - View and search daily routines | [<u>View in Figma</u>](https://www.figma.com/design/XQIu6r5iEJrvd3zzVpXvBa/%E2%9C%A6-BBA?node-id=2224-76) |

### UI Components / Field Specifications - Filters

| Field / Component        | Type   | Required | Default / State | Validation             | Behaviour                                                                                       |
|--------------------------|--------|----------|-----------------|------------------------|-------------------------------------------------------------------------------------------------|
| Class                    | Select | Yes      | All.            | VAL-001; VAL-002.      | Show all permitted classes by default; allow the user to select another class.                  |
| Day                      | Date   | Yes      | Today.          | VAL-002.               | Default to today and allow another day. Display DD MMM YYYY; times follow the Centre’s country. |
| Search                   | Input  | No       | Blank.          | Standard search rules. | Search by child name.                                                                           |
| Missing required entries | Filter | No       | As selected.    | BR-002.                | Filter children with missing required entries.                                                  |
| Record source            | Filter | No       | All.            | FR-002.                | Select SMS, Teacher app or CD app to filter records by source.                                  |

### UI Components / Field Specifications - List

| Field / Component       | Type    | Required | Default / State         | Validation      | Behaviour                                                                                                       |
|-------------------------|---------|----------|-------------------------|-----------------|-----------------------------------------------------------------------------------------------------------------|
| Child name and routines | Display | Yes      | Based on the class/day. | BR-001; BR-002. | Show entries in this order: Meals, Milk, Sleep, Toileting & nappy changes, Mood. Detailed fields are in US-002. |
| Attendance result       | Label   | By child | For the selected day.   | BR-005.         | Show Present, Absent, On leave or Not yet recorded on each child’s row.                                         |

### Data and Audit

| ID       | Requirement                                                                                                           |
|----------|-----------------------------------------------------------------------------------------------------------------------|
| DATA-001 | Viewing and searching do not change routine records. Log access to protected data under the standard SMS audit rules. |

### Acceptance Criteria

| AC ID  | Given                                                                            | When                                                  | Then                                                                                                                                                 | Related Rules   |
|--------|----------------------------------------------------------------------------------|-------------------------------------------------------|------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------|
| AC-001 | The user has permission and the classes have routine data.                       | The user opens the list or changes the class/day.     | Class defaults to All and Day to Today. Show records for the selected class/day within the permitted scope.                                          | FR-001; BR-001  |
| AC-002 | The class has required routines and some children have incomplete entries.       | The user filters missing entries.                     | Show the children and missing entries based on the settings.                                                                                         | FR-002; BR-002  |
| AC-003 | The list contains several children and records from SMS, Teacher app and CD app. | The user searches by child name or filters by source. | Results match the name and selected source. Source defaults to All. Types appear in this order: Meals, Milk, Sleep, Toileting & nappy changes, Mood. | FR-001; FR-002  |
| AC-004 | Data is outside the user’s permitted scope.                                      | The user tries to access it.                          | The system denies access.                                                                                                                            | BR-001; VAL-001 |

## 6.2 BBA-78: US-002 - Record routines on SMS web

### User Story

As an authorised SMS user, I want to record routines for one child or
the whole class so that I can update care information without entering
the same details for each child.

### Functional Requirements

| FR ID  | Functional Requirements                                                                                                                               |
|--------|-------------------------------------------------------------------------------------------------------------------------------------------------------|
| FR-003 | Users can record meals, milk, sleep, toileting/nappy changes and mood for each child on SMS web, based on the routine types configured for the level. |
| FR-004 | The system provides whole-class entry, lets users select children and allows separate changes for each child.                                         |
| FR-005 | The system shows fields by routine type, calculates sleep duration and displays the record after a successful save.                                   |
| FR-006 | Users can add, edit and delete routine images according to permissions. Images for each routine type are stored in a separate album for the child.    |
| FR-007 | The system sends a notification when a new routine record is saved successfully. It does not send another notification when the record is edited.     |

### Functional Flow - Main

1\. The user chooses to add a routine for one child or selects Record
for the whole class.

2\. The system displays the routine types and their fields. For
whole-class entry, it lists children currently enrolled in the class,
excluding children on temporary withdrawal. Each child has an attendance
result label to help the user select children.

3\. The user enters the details, selects the children and selects Save.

4\. The system validates the data, saves a separate record for each
selected child, logs each successful save and updates the screen. A
notification is sent when a new record is saved successfully. The system
shows how many children were updated successfully.

### Functional Flow - Alternative

1\. The user selects Close: The modal closes without saving the entered
data.

2\. After recording for the class, the user changes one child’s entry:
The system updates only that child’s record under US-003.

### Functional Flow - Exception

1\. The user lacks permission or a child is outside the permitted scope:
The system rejects the action under VAL-001.

2\. The data fails validation: The system does not save it and shows the
error at the relevant field.

3\. Only some records can be saved: The system saves and logs the
successful updates and shows how many children were updated
successfully. Errors for records that could not be saved follow the
standard system rules.

### Business Rules

| BR ID  | Rule                                                                                                                                                                                                                                                           |
|--------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| BR-003 | Whole-class entry creates a separate record for each selected child. Changing one child’s record does not change other children’s records.                                                                                                                     |
| BR-004 | Sleep duration is calculated from the start and end times. Users do not enter the duration directly.                                                                                                                                                           |
| BR-005 | The child list is based on the selected class. It includes currently enrolled children and excludes children on temporary withdrawal. Each child has an attendance label: Present, Absent, On leave or Not yet recorded. Users select children from this list. |
| BR-006 | Record the milk consumed and prepared. Milk consumed must not exceed milk prepared.                                                                                                                                                                            |
| BR-007 | Sleep start and end times default to the sleep period entered when the class was created. For other routine types, Time it happened defaults to the record creation time and can be edited.                                                                    |
| BR-008 | A notification is sent when a new record is saved successfully. Editing updates the data and audit log without sending another notification.                                                                                                                   |
| BR-009 | Users can add, edit and delete routine images according to permissions. Each routine type has a separate image album for the child.                                                                                                                            |

### Validation Rules

| VAL ID  | Condition                                         | System Response                                                             |
|---------|---------------------------------------------------|-----------------------------------------------------------------------------|
| VAL-003 | No child or routine type is selected when saving. | Ask the user to select a child and routine type.                            |
| VAL-004 | A milk entry has no amount consumed.              | Do not save; ask the user to enter the milk consumed.                       |
| VAL-005 | Sleep end time is not later than the start time.  | Do not save; ask for an end time later than the start time.                 |
| VAL-006 | Milk consumed exceeds milk prepared.              | Do not save; ask for a consumed amount no greater than the prepared amount. |
| VAL-007 | The routine date is in the future.                | Do not save; ask for a date no later than today.                            |

### UI Reference

| Screen ID / Version                         | Reference / Link                                                                                           |
|---------------------------------------------|------------------------------------------------------------------------------------------------------------|
| BBA-78: US-002 - Record routines on SMS web | [<u>View in Figma</u>](https://www.figma.com/design/XQIu6r5iEJrvd3zzVpXvBa/%E2%9C%A6-BBA?node-id=2224-218) |

### UI Components / Field Specifications

### Common Fields

| Field / Component | Type    | Required      | Default / State                                  | Validation                                            | Behaviour                                                                                                                              |
|-------------------|---------|---------------|--------------------------------------------------|-------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------|
| Selected children | Select  | Yes           | Based on the current child/class.                | VAL-001; VAL-003.                                     | Select one or more currently enrolled children, excluding temporary withdrawals. Show an attendance label for each child under BR-005. |
| Routine type      | Select  | Yes           | Based on the action.                             | VAL-003.                                              | Meals, Milk, Sleep, Toileting/nappy changes and Mood, based on the types configured for the level.                                     |
| Routine date      | Display | Yes           | Selected routine day.                            | VAL-007; SMS date format.                             | Link the routine to the child’s day. Do not record routines for future dates.                                                          |
| Time it happened  | Time    | No            | Record creation time for types other than Sleep. | BR-007.                                               | For types other than Sleep, default to the creation time and allow edits. For Sleep, record the start time in the Sleep fields.        |
| Note              | Input   | No            | As entered.                                      | Standard system rules.                                | Add a note to the routine.                                                                                                             |
| Photograph        | Image   | No            | Based on the record.                             | VAL-001; BR-009.                                      | Add, edit or delete images according to permissions. Each routine type has a separate album for the child.                             |
| Save / Close      | Action  | By permission | While the modal is open.                         | VAL-001; VAL-003, VAL-004, VAL-005, VAL-006, VAL-007. | Save validates and saves the entry. Close exits without saving.                                                                        |

### Meals Fields

| Field / Component | Type   | Required | Default / State    | Validation                    | Behaviour                                                     |
|-------------------|--------|----------|--------------------|-------------------------------|---------------------------------------------------------------|
| Meal type         | Select | No       | Based on the meal. | Based on the routine type.    | Breakfast, Morning snack, Lunch, Afternoon snack, Late snack. |
| Amount eaten      | Select | No       | As selected.       | Based on the configured list. | All / Most / Some / None.                                     |
| What was served   | Input  | No       | As entered.        | Based on the routine type.    | Record the food served.                                       |

### Milk Fields

| Field / Component  | Type   | Required         | Default / State | Validation        | Behaviour                                                         |
|--------------------|--------|------------------|-----------------|-------------------|-------------------------------------------------------------------|
| Milk prepared (ml) | Number | No               | As entered.     | BR-006; VAL-006.  | Record the amount of milk prepared.                               |
| Milk consumed (ml) | Number | For milk entries | As entered.     | VAL-004; VAL-006. | Record the milk consumed; it must not exceed the amount prepared. |

### Sleep Fields

| Field / Component      | Type    | Required                       | Default / State                                                               | Validation                    | Behaviour                                                                  |
|------------------------|---------|--------------------------------|-------------------------------------------------------------------------------|-------------------------------|----------------------------------------------------------------------------|
| Sleep start / end time | Time    | For sleep entries              | Start and end times from the sleep period entered when the class was created. | VAL-005; BR-007.              | Default to the class sleep period; allow edits to record the sleep period. |
| Sleep quality          | Select  | No                             | As selected.                                                                  | Based on the configured list. | Slept well / Disrupted sleep.                                              |
| Sleep duration         | Display | When sleep times are available | Calculated by the system.                                                     | BR-004.                       | Read-only; not entered directly.                                           |

### Toileting and Nappy Changes Fields

| Field / Component         | Type   | Required | Default / State | Validation                    | Behaviour                  |
|---------------------------|--------|----------|-----------------|-------------------------------|----------------------------|
| Toileting / nappy changes | Select | No       | As selected.    | Based on the configured list. | Diaper / Potty / Accident. |
| Contents                  | Select | No       | As selected.    | Based on the configured list. | Wet / BM / Dry.            |

### Mood Fields

| Field / Component | Type   | Required | Default / State | Validation                    | Behaviour                |
|-------------------|--------|----------|-----------------|-------------------------------|--------------------------|
| Mood              | Select | No       | As selected.    | Based on the configured list. | Record the child’s mood. |

### Data and Audit

| ID       | Requirement                                                                                                                                                                                                                                                                                                    |
|----------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| DATA-002 | Save the child, related class/Centre, day, routine type, time, type-specific data, note, images, record source (SMS, Teacher app or CD app), creator and creation time. Each child has a separate record under BR-003. Log successful saves. Store images in a separate album for each routine type and child. |

### Acceptance Criteria

| AC ID  | Given                                                                                    | When                                                                         | Then                                                                                                                                        | Related Rules            |
|--------|------------------------------------------------------------------------------------------|------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------|--------------------------|
| AC-005 | The user has permission and has selected a child.                                        | The user enters valid routine data and selects Save.                         | Save the record for the child and display it on the relevant day.                                                                           | FR-003; FR-005; DATA-002 |
| AC-006 | The user selects 10 children in a class.                                                 | The user records Lunch as All for the group, then changes one child to Some. | Nine children remain All and one shows Some.                                                                                                | FR-004; BR-003           |
| AC-007 | Sleep starts at 13:00 and ends at 14:30.                                                 | The user saves the entry.                                                    | Display a duration of 1 hour 30 minutes.                                                                                                    | FR-005; BR-004           |
| AC-008 | Sleep starts at 13:00.                                                                   | The user enters 12:30 or 13:00 as the end time and saves.                    | Do not save; ask for an end time later than the start time.                                                                                 | VAL-005                  |
| AC-009 | The user records milk.                                                                   | The consumed amount is left blank and the user saves.                        | Do not save; ask for the milk consumed.                                                                                                     | VAL-004                  |
| AC-010 | The modal contains unsaved data.                                                         | The user selects Close.                                                      | Close the modal without creating a record from the unsaved data.                                                                            | FR-003; FR-004           |
| AC-011 | Milk prepared is 100 ml.                                                                 | The user enters 120 ml consumed and saves.                                   | Do not save; ask for a consumed amount no greater than the prepared amount.                                                                 | VAL-006; BR-006          |
| AC-012 | The class has enrolled children, temporary withdrawals and different attendance results. | The user opens Record for the whole class.                                   | Show enrolled children only, excluding temporary withdrawals. Each child has an attendance label for selection.                             | BR-005                   |
| AC-013 | The sleep period was entered when the class was created.                                 | The user opens a Sleep or other routine entry.                               | Sleep start/end times default to the class sleep period. For other types, Time it happened defaults to the creation time and can be edited. | BR-007                   |
| AC-014 | The user saves routines for several children and only some succeed.                      | The system finishes the action.                                              | Save and log successful records, show the number of children updated successfully and show errors for records that failed.                  | DATA-002                 |
| AC-015 | A new routine is saved successfully.                                                     | The system finishes saving.                                                  | Send a notification for the new record. Do not send another when it is edited.                                                              | FR-007; BR-008           |
| AC-016 | The user creates or edits a routine.                                                     | The user selects a future routine date and saves.                            | Do not save; ask for a date no later than today.                                                                                            | VAL-007; BR-011          |

## 6.3 BBA-78: US-003 - View details, edit, delete and view routine history

### User Story

As an authorised SMS user, I want to view routine details, edit or
delete records and view their change history so that I can check the
full care information and see who updated it.

### Functional Requirements

| FR ID  | Functional Requirements                                                                                                                                                                                      |
|--------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| FR-008 | Authorised users can edit all routine data fields, including records created by other users or apps. Entries can be created or edited for today and past dates, but not future dates.                        |
| FR-009 | Users can view routine record details, including the child, day, type, time, type-specific data, note and saved images. Authorised users can select Edit. Updated data is displayed after a successful save. |
| FR-010 | Users can view the creation and change history of a routine record.                                                                                                                                          |
| FR-011 | Authorised users can delete/remove a routine record on SMS. The system logs the action.                                                                                                                      |

### Functional Flow - Main

1\. The user opens a routine record to view its details.

2\. The system displays all saved details. An authorised user can edit
all routine data fields for today and past dates, regardless of who or
which app created the record. Routines cannot be recorded for future
dates.

3\. The user selects Save change. The system checks permissions and
validates the data for the routine type.

4\. The system updates the record, logs the change and displays the
saved data. Editing does not send another notification.

### Functional Flow - Alternative

1\. The user selects Close: The modal closes without saving changes.

2\. The user opens the change history: The system shows the creator and
the recorded changes.

3\. An authorised user selects Delete/remove record: The system performs
the action, logs it and updates the screen.

4\. The user only views details: The system displays the saved record.
Closing the detail screen does not change the data.

### Functional Flow - Exception

1\. The user lacks Edit permission or the record is outside the
permitted scope: The system rejects the save under VAL-001.

2\. Edited data is invalid: The system does not save it and shows the
relevant error. Milk quantities and sleep times follow VAL-004, VAL-005
and VAL-006.

3\. Only some updates succeed: The system logs each successful update
and shows how many children were updated successfully. Errors for
records that could not be saved follow the standard system rules.

### Business Rules

| BR ID  | Rule                                                                                                                                                                                                                                                                                                         |
|--------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| BR-010 | Change history is retained. Users cannot edit or delete history entries.                                                                                                                                                                                                                                     |
| BR-011 | Routines can be recorded or edited for today and any past date, with no limit on how far back. Future dates are not allowed. Records are not restricted by their creator or source app. Authorised users can edit all routine data fields. Deleting/removing records and managing images follow permissions. |

### Validation Rules

Apply VAL-001 to permissions and data scope, VAL-004, VAL-005 and
VAL-006 to routine data, and VAL-007 to the routine date. Authorised
users can edit all fields for today and past dates. Routines cannot be
recorded for future dates.

### UI Reference

| Screen ID / Version                                                  | Reference / Link                                                                                           |
|----------------------------------------------------------------------|------------------------------------------------------------------------------------------------------------|
| BBA-78: US-003 - View details, edit, delete and view routine history | [<u>View in Figma</u>](https://www.figma.com/design/XQIu6r5iEJrvd3zzVpXvBa/%E2%9C%A6-BBA?node-id=2224-460) |

### UI Components / Field Specifications

| Field / Component      | Type     | Required             | Default / State               | Validation                                   | Behaviour                                                                                          |
|------------------------|----------|----------------------|-------------------------------|----------------------------------------------|----------------------------------------------------------------------------------------------------|
| Child / day / type     | By field | Yes                  | Based on the selected record. | VAL-001; VAL-007.                            | Display the record data. Routine fields can be edited according to permissions.                    |
| Time it happened       | Time     | By record            | Saved value.                  | BR-007; BR-011.                              | Edit the routine time.                                                                             |
| Routine details        | By field | By routine type      | Saved value.                  | VAL-004, VAL-005, VAL-006; BR-011.           | Use the fields in US-002. Authorised users can edit all routine fields.                            |
| Note                   | Input    | No                   | Saved note.                   | Standard system rules.                       | Edit the routine note.                                                                             |
| Save change / Close    | Action   | By permission        | While the modal is open.      | VAL-001; VAL-004, VAL-005, VAL-006, VAL-007. | Save changes or close the modal without saving.                                                    |
| Change history         | Display  | When viewing history | Recorded data.                | BR-010.                                      | Show the creator, editor, time and changes.                                                        |
| Photograph             | Image    | No                   | Saved images.                 | VAL-001; BR-009.                             | Add, edit or delete images according to permissions. Each type has a separate album for the child. |
| Delete / remove record | Action   | By permission        | Selected record.              | VAL-001; BR-011.                             | Delete/remove the record and log the action.                                                       |
| View details           | Action   | By permission        | Selected record.              | VAL-001; FR-009.                             | Open all saved routine details. Allow Edit, Delete or View history according to permissions.       |

### Data and Audit

| ID       | Requirement                                                                                                                                                                                                                                                                  |
|----------|------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| DATA-003 | Log every successful edit, deletion/removal or image update: related record, old and new values, user and time. Keep the original creator and earlier history. For updates to several children, log successful records and show how many children were updated successfully. |

### Acceptance Criteria

| AC ID  | Given                                                              | When                                                                | Then                                                                                                                            | Related Rules                    |
|--------|--------------------------------------------------------------------|---------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------|----------------------------------|
| AC-017 | The user has permission and the record time is 13:00.              | The user changes it to 13:15 and saves successfully.                | Display 13:15. The history shows 13:00 → 13:15, the editor and the time.                                                        | FR-008; FR-009; DATA-003         |
| AC-018 | The record has a change history.                                   | The user views the history.                                         | Show saved changes as read-only.                                                                                                | FR-010; BR-010                   |
| AC-019 | The user is editing a record.                                      | The user selects Close.                                             | Close the modal and keep the previously saved data.                                                                             | FR-009                           |
| AC-020 | The user lacks Edit permission.                                    | The user tries to save changes.                                     | Reject the action.                                                                                                              | BR-001; VAL-001                  |
| AC-021 | A past record was created by another user or app.                  | An authorised user edits the fields and saves valid data.           | Allow the update and log it regardless of the record source. Future routine dates are not allowed.                              | FR-008; BR-011; DATA-003         |
| AC-022 | The user has permission to manage routines and images.             | The user adds, edits or deletes images or deletes/removes a record. | Perform and log the action according to permissions. Each routine type has a separate image album for the child.                | FR-011; FR-006; BR-009; DATA-003 |
| AC-023 | The user has View permission and the record contains routine data. | The user opens the record details.                                  | Show the child, day, type, time, type-specific data, note and saved images. Viewing or closing the screen does not change data. | FR-009; VAL-001                  |

## 6.4 BBA-78: US-004 - Set applicable, required and parent-visible routines

### User Story

As a user with configuration permission, I want to set which routine
types apply to each level, which are required and which parents can see
so that care and display settings meet the needs of each level.

### Functional Requirements

| FR ID  | Functional Requirements                                                                                                                                                                                                                                                                                                                                 |
|--------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| FR-012 | Users can set Applicable and Mandatory routine types for each level. By default, all types apply to all levels, except Bottle/Milk, which applies only to Infant. Applicable routines are mandatory by default for Infant and Playgroup; other levels have no mandatory routines. The mandatory settings determine missing entries on the class screen. |
| FR-013 | Authorised users can set which routine types parents can see by level. Parents can see all types by default. Changes apply to all records, including past records.                                                                                                                                                                                      |

### Functional Flow - Main

1\. An authorised user opens the routine settings.

2\. The system displays the settings for each level: Applicable,
Mandatory and Visible to Parents.

3\. The user changes the settings within their permissions. The system
shows that the changes apply to all records for the level, including
past records.

4\. The user confirms Save. The system checks permissions, saves the
settings and logs the changes.

### Functional Flow - Alternative

1\. The user cancels before saving: The settings remain unchanged.

2\. A level has no required routines: The system does not mark entries
as missing based on required routines for that level.

### Functional Flow - Exception

1\. The user lacks Configure permission: The system rejects the change
under VAL-001.

2\. The settings cannot be saved: The system shows an error under the
standard system rules. Error handling follows the system rules.

### Business Rules

| BR ID  | Rule                                                                                                                                                                     |
|--------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| BR-012 | Parents can view only their own child’s routines. Making a routine type visible does not give access to another child’s data.                                            |
| BR-013 | Parent-visible routine settings apply by level and permissions. All types are visible by default. Changes apply to all records within the scope, including past records. |

### Validation Rules

Apply VAL-001 to Configure permission and the permitted configuration
scope by level.

### UI Reference

| Screen ID / Version               | Reference / Link                                                                                           |
|-----------------------------------|------------------------------------------------------------------------------------------------------------|
| BBA-78: US-004 - Routine settings | [<u>View in Figma</u>](https://www.figma.com/design/XQIu6r5iEJrvd3zzVpXvBa/%E2%9C%A6-BBA?node-id=2224-632) |

### Routine Settings Illustrations

Routine settings list by Country, Brand and Level

[hình minh hoạ — xem docx gốc]

Routine settings by type

[hình minh hoạ — xem docx gốc]

The values and checkboxes in these illustrations are examples, not the
default settings.

### UI Components / Field Specifications

| Field / Component        | Type             | Required      | Default / State                                                                             | Validation       | Behaviour                                                                                      |
|--------------------------|------------------|---------------|---------------------------------------------------------------------------------------------|------------------|------------------------------------------------------------------------------------------------|
| Applicable level         | Select           | As configured | Selected level.                                                                             | BR-002; VAL-001. | Select a level to set applicable, mandatory and parent-visible routine types.                  |
| Applicable routine types | Setting          | As configured | All types for all levels; Bottle/Milk applies only to Infant.                               | FR-012; VAL-001. | Select the routine types to record for each level.                                             |
| Mandatory routine types  | Select           | No            | Applicable routines are mandatory for Infant and Playgroup; not mandatory for other levels. | BR-002.          | Select required types by level. A type is complete when all its required fields are filled in. |
| Visible to Parents       | Setting          | As configured | All types.                                                                                  | BR-012; BR-013.  | Select parent-visible routine types by level. Apply to past records too.                       |
| Applies to               | Display / Select | As configured | Levels within the permitted scope.                                                          | BR-013; VAL-001. | Set the levels covered by the settings within the user’s permissions.                          |
| Save / Cancel            | Action           | By permission | When settings change.                                                                       | VAL-001.         | Save the settings or cancel the changes.                                                       |

### Data and Audit

| ID       | Requirement                                                                                                      |
|----------|------------------------------------------------------------------------------------------------------------------|
| DATA-004 | Save settings and log changes: old and new values, scope, user and time, under the standard configuration rules. |

### Acceptance Criteria

| AC ID  | Given                                                                        | When                                                    | Then                                                                                                                                                                                                                           | Related Rules                  |
|--------|------------------------------------------------------------------------------|---------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|--------------------------------|
| AC-024 | The default settings have not been changed.                                  | An authorised user opens routine settings.              | Applicable: all types for all levels except Bottle/Milk, which applies only to Infant. Mandatory: applicable types are required for Infant and Playgroup; not required for other levels. Parents can see all types by default. | FR-012; FR-013; BR-002; BR-013 |
| AC-025 | An authorised user changes applicable or required routine types for a level. | The user saves successfully.                            | Entry screens show applicable types for the level. The class screen identifies missing entries based on mandatory settings. Log the change.                                                                                    | FR-012; BR-002; DATA-004       |
| AC-026 | A routine type is visible to parents.                                        | A family views their child’s routines.                  | The setting does not give the family access to another child’s routines.                                                                                                                                                       | FR-013; BR-012                 |
| AC-027 | The user lacks Configure permission.                                         | The user tries to save settings.                        | Reject the change.                                                                                                                                                                                                             | VAL-001                        |
| AC-028 | Past and current records belong to the configured level.                     | An authorised user changes the visible types and saves. | Apply the level settings to all records, including past records. Parents can still view only their own child.                                                                                                                  | FR-013; BR-013; BR-012         |

# 7. Glossary

| Term                       | Definition in this FRS                                                                                                                                                     |
|----------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Daily routines             | Care records for each child: meals, milk, sleep, toileting/nappy changes and mood.                                                                                         |
| Level                      | The class level used to set applicable, required and parent-visible routine types.                                                                                         |
| Missing required entries   | A required routine type whose required fields are not yet complete for the child on that day.                                                                              |
| Record for the whole class | Enter shared details and create a separate record for each selected child.                                                                                                 |
| Bottle / Milk              | A milk record with the amounts prepared and consumed in ml. Consumed must not exceed prepared. By default, it is shown only for Infant; applicable types are set by level. |
| Diaper / Potty / Accident  | Nappy change / potty use / toileting accident.                                                                                                                             |
| Wet / BM / Dry             | Wet / bowel movement / dry.                                                                                                                                                |
