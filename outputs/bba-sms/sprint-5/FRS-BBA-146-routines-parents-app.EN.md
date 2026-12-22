# Functional Requirements Specification — Routines (Parents App)

Project: Busy Bees Asia SMS     Module: Parents App — Daily life     Feature: BBA-146 Routines

Document code: FRS-4.1.2.01_Routines     Sprint: 5     Version: 0.1     Status: DRAFT PENDING CONFIRMATION     Date: 26 Nov 2026

Author: Business Analysis     Reviewer: HaiNguyen     Approver: BBA

## 1. Document control

| Version | Date | Author | Summary of changes | Approved by |
|---|---|---|---|---|
| 0.1 | 26 Nov 2026 | Business Analysis | Initial draft | HaiNguyen |
| 0.1.1 | 22 Dec 2026 | Business Analysis | Added US-002: parents write a note for today (Add a note for today) |  |

Readiness: Fully specified with user stories, functional requirements, rules, validation, data and acceptance criteria.

## 2. Purpose and background

This document specifies the Routines screen on the Parents App: parents see the Routines of the selected child by day, can filter by Routine type and can write a note for today.

## 3. Scope and phase boundaries

| In scope | Out of scope |
|---|---|
| View the selected child's Routines by day: time, details, note and photo if any; filter by Routine type; choose a day from the child's start date up to today; write a note for today (Add a note for today), which is shown in that day's list; | Recording, editing and deleting Routines; managing the Routine list and settings (BBA-78, BBA-148); notifications about Routines and notification settings; attendance, temperature, check-out; selecting a child (BBA-145); comments, reactions, automatic translation; chat-style conversation. |

## 4. Actors, roles and access

| Actor | Scope | Permissions / Responsibilities |
|---|---|---|
| Parent (Guardian) | The parent's own child, as selected. | View Routines; write a note for today; |
| System | Recorded Routines | Show Routines by child and day; save and show the parent's note; |

## 5. Feature overview and breakdown

| Module | Feature | Description | User Story |
|---|---|---|---|
| Daily life | View Routines | View the selected child's Routines by day; filter by Routine type; choose a day. | BBA-146: US-001 |
| Daily life | Note for today | Parents write a note for today; teachers see the note on the Teacher App. | BBA-146: US-002 |

## 6. Functional requirements by user story

### 6.1 BBA-146: US-001 - View Routines

#### User Story

As a parent, I want to see my child's Routines during the day at school so that I know how my child's day went.

#### Functional Requirements

| FR ID | Functional requirement |
|---|---|
| FR-001 | The system must show the selected child's Routines for the selected day. |
| FR-002 | The system lets the parent filter by Routine type and choose another day from the child's start date up to today. |

#### Functional Flow - Main

1. The parent opens Routines. The system shows the selected child's Routines for today, in time order (FR-001; BR-002).
2. The parent selects another day or a Routine type. The system shows the Routines that match the filter (FR-002).
3. The parent sees the time, details, note and photo of each Routine, and taps a photo to view it full screen (FR-001).

#### Functional Flow - Alternative

1. The selected day has no class (public holiday or event) or the child was absent: the app shows the matching information: the public holiday, the event or the absence (FR-001; BR-006).
2. The selected day is a school day and the child was not absent, but teachers or staff have not recorded any Routine: the app shows an empty state saying there is no Routine yet, without giving a reason (FR-001; BR-007).
3. The filter returns nothing: the app shows a no-results state (FR-002).

#### Functional Flow - Exception

1. The child is not the parent's child: the app does not show that child's Routines (BR-001).

#### Business Rules

| BR ID | Rule |
|---|---|
| BR-001 | A parent can only see the Routines of their own child. |
| BR-002 | Routines are shown in time order. The filter defaults to All and only lists Routine types. |
| BR-003 | An edited Routine shows its latest content. A deleted Routine is not shown. The name of the staff member who created or edited the Routine is shown. |
| BR-004 | Each Routine shows Time it happened, the name of the staff member who created / edited it (BR-003), Note and Photograph if any, and information by Routine type (per BBA-78):<br>• Meals: <br>+ Meal type (Breakfast / Morning snack / Lunch / Afternoon snack / Late snack); <br>+ Amount eaten (All / Most / Some / None);.<br>• Milk: <br>+ Milk prepared (ml); Milk consumed (ml).<br>• Sleep: <br>+ Sleep start time; Sleep end time; Sleep duration; Sleep quality (Slept well / Disrupted sleep).<br>• Toileting & nappy changes: <br>+ Toileting / nappy changes (Diaper / Potty / Accident); Contents (Wet / BM / Dry).<br>• Mood: Mood (per the list in BBA-78).<br>Fields with no data are not shown. |
| BR-005 | Date and time are shown in the Centre's time zone, in DD/MM/YYYY format and 24-hour time. |
| BR-006 | No class or child absent: if the selected day is a public holiday, has an event (no class takes place) or the child was absent, the system shows the matching information instead of the Routine list. |
| BR-007 | No Routine yet: apart from the cases in BR-006, if teachers or staff have not recorded any Routine, the system shows an empty state saying there is no Routine yet, without giving a reason. |

#### UI Reference

*Note: The current UX/UI is for reference only and has not been finalised.*

| Screen code / Version | Reference / Link |
|---|---|
| BBA-146: UI-US-001 - Routines | https://bba-parents.lovable.app/routines |

#### UI Components / Field Specification

| Field / Control | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Selected child | Display | — | Theo BBA-145 | FR-001;BR-001 | Name of the child whose Routines are being viewed. |
| Date picker | Choose a date | Yes | Today | FR-002;VAL-001 | Choose a day within the allowed range. |
| Routine type filter | Choose | No | All | FR-002;BR-002 | Only lists the Routine types shown to parents. |
| Routine | List | — | In time order | FR-001;BR-003 | Type, time, details, note, photo if any. |
| Photo | Photo | — | Thumbnail | FR-001 | Tap to view full screen. |
| Empty state | Message | — | Hidden | FR-001;FR-002;BR-006;BR-007 | No class or child absent: shows the matching information (BR-006). No Routine yet or no filter result: shows the empty state, with no reason given (BR-007). |
| Try again | Action | — | Hidden | FR-001 | Shown when Routines cannot be displayed. |

#### Data and Audit

| ID | Requirement |
|---|---|
| DATA-001 | Viewing Routines does not create or change any recorded Routine information. |

#### Acceptance Criteria

| AC ID | Given | When | Then | Linked Rule |
|---|---|---|---|---|
| AC-001 | Emma has two Routines today, at 11:45 and 12:30 | Sarah opens Routines | Emma's Routines for today are shown, with the 11:45 entry before the 12:30 entry | FR-001;BR-002 |
| AC-002 | Emma has Routines of several types today | Sarah selects one Routine type | only Routines of the selected type are shown | FR-002;BR-002 |
| AC-003 | Emma has no Routine of the selected type today | Sarah filters by that type | a no-results state is shown | FR-002 |
| AC-004 | 20 Nov 2026 is a school day, Emma was not absent and no Routine was recorded for Emma | Sarah selects 20 Nov 2026 | an empty state is shown saying there is no Routine yet, without giving a reason | FR-001;FR-002;BR-007 |
| AC-005 | Emma has a Routine yesterday | Sarah selects yesterday | Emma's Routines for yesterday are shown | FR-002 |
| AC-006 | Emma started school on 3 Nov 2026; today is 30 Nov 2026 | Sarah opens the date picker | days before 3 Nov 2026 or after 30 Nov 2026 cannot be selected | FR-002;VAL-001 |
| AC-007 | Emma's 10:00 Routine has been deleted | Sarah opens Routines | there is no 10:00 Routine | FR-001;BR-003 |
| AC-008 | Emma's 11:45 Routine was edited after Sarah had viewed it | Sarah reopens Routines | the 11:45 Routine shows the latest content | FR-001;BR-003 |
| AC-009 | A Routine type is not shown to parents; Emma has a Routine of that type | Sarah opens Routines | there is no Routine of that type and the filter does not list that type | FR-001;FR-002;BR-002 |
| AC-010 | Emma's Routine has a photo | Sarah taps the photo | the photo opens full screen | FR-001 |
| AC-011 | Noah is not Sarah's child | Sarah opens Noah's Routines | Noah's Routines are not shown | FR-001;BR-001 |
| AC-012 | Emma's Centre is in Singapore; a Routine was recorded at 14:05 on 30 Nov 2026, Centre time | Sarah opens Routines | the Routine is shown with the date 30 Nov 2026 and the time 14:05 | FR-001;BR-004 |
| AC-013 | Teacher Lan records Meals for Emma: Meal type Lunch, Amount eaten Most, What was served “Chicken rice”, at 11:45 | Sarah opens Routines | the Meals entry shows 11:45, Lunch, Most, “Chicken rice” and Teacher Lan's name | FR-001;BR-003;BR-004 |
| AC-014 | Emma has Sleep: Sleep start time 12:30, Sleep end time 14:05, Sleep quality Slept well | Sarah opens Routines | the Sleep entry shows 12:30, 14:05, Sleep duration 1 hour 35 minutes and Slept well | FR-001;BR-004 |
| AC-015 | Emma has Milk: Milk prepared 150 ml, Milk consumed 120 ml | Sarah opens Routines | the Milk entry shows Milk prepared 150 ml and Milk consumed 120 ml | FR-001;BR-004 |
| AC-016 | Emma has Toileting & nappy changes: Diaper, Contents Wet, no Note | Sarah opens Routines | the Toileting & nappy changes entry shows Diaper, Wet; no Note is shown | FR-001;BR-004 |
| AC-017 | Emma has a Mood recorded at 09:00 | Sarah opens Routines | the Mood entry shows 09:00 and the recorded Mood | FR-001;BR-004 |
| AC-018 | 21 Nov 2026 is a public holiday at Emma's Centre | Sarah selects 21 Nov 2026 | the public holiday information is shown, not the empty state | FR-001;BR-006 |
| AC-019 | Emma was absent on 24 Nov 2026 | Sarah selects 24 Nov 2026 | the information that Emma was absent that day is shown, not the empty state | FR-001;BR-006 |

#### Dependencies

Selected child (BBA-145); Routines and the Routine types shown to parents (BBA-78, BBA-148); parent–child relationship and the child's start date (Children & Families); the Centre's public holidays and events and the child's attendance on the SMS.

### 6.2 BBA-146: US-002 - Add a note for today

#### User Story

As a parent, I want to write a note for my child's day today so that the teachers know the information from home.

#### Functional Requirements

| FR ID | Functional requirement |
|---|---|
| FR-003 | The system shows the “Add a note for today” button at the bottom of the Routine list when the parent views today. |
| FR-004 | The system saves the parent's note and shows it in the list for that day. |

#### Functional Flow - Main

1. The parent opens Routines, views today and selects “Add a note for today” at the bottom of the list (FR-003; BR-008).
2. The parent writes the note and saves it. The system saves the note for the selected child (FR-004; BR-009).
3. The note is shown in today's list. Teachers see the note in the “From the family” box on the Teacher App (FR-004; BR-010).

#### Functional Flow - Alternative

1. The parent selects a day other than today: the “Add a note for today” button is not shown (FR-003; BR-008).

#### Functional Flow - Exception

1. The child is not the parent's own child: the parent cannot write a note for that child (BR-009).

#### Business Rules

| BR ID | Rule |
|---|---|
| BR-008 | Parents can only write a note for today. The “Add a note for today” button is shown only when viewing today. |
| BR-009 | Parents can only write notes for their own children. The note is linked to the selected child and today's date. |
| BR-010 | The parent's note is shown to teachers in the “From the family” box on the Teacher App, with “Written by [writer's name]” (BBA-148). |

#### UI Reference

*Note: The current UX/UI is for reference only and has not been finalised.*

| Screen code / Version | Reference / Link |
|---|---|
| BBA-146: UI-US-002 - Add a note for today | https://bba-parents.lovable.app/routines |

#### UI Components / Field Specification

| Field / Control | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| “Add a note for today” button | Action | — | Shown when viewing today | FR-003;BR-008 | Opens the note entry. |
| Note | Input | — | Empty | FR-004 | The parent writes the note. |
| Note in the list | Display | — | Hidden when there is no note | FR-004 | Shows the saved note in that day's list. |

#### Data and Audit

| ID | Requirement |
|---|---|
| DATA-002 | Each note stores the child, date, content and writer. |

#### Acceptance Criteria

| AC ID | Given | When | Then | Linked Rule |
|---|---|---|---|---|
| AC-020 | Today is 30 Nov 2026 | Sarah opens Emma's Routines for today | the “Add a note for today” button is shown at the bottom of the list | FR-003;BR-008 |
| AC-021 | Sarah is viewing Emma's Routines for today | Sarah selects “Add a note for today”, writes “Emma slept late last night” and saves | the note is shown in Emma's list for today | FR-004;BR-009 |
| AC-022 | Sarah is viewing Emma's Routines | Sarah selects yesterday | the “Add a note for today” button is not shown | FR-003;BR-008 |
| AC-023 | Sarah has saved a note for Emma today | Teacher Lan opens Routines on the Teacher App and selects Emma | the “From the family” box shows Sarah's note and “Written by Sarah” | BR-010 |

#### Dependencies

Selected child (BBA-145); showing the note to teachers in the “From the family” box on the Teacher App (BBA-148).

## 7. Appendix

### Appendix A. Glossary

| Term | Definition in this FRS |
|---|---|
| Routine | A care activity recorded for a child in the source requirements (BBA-78, BBA-148). The Routine types follow the source requirements. |
| Routine types shown to parents | Routine types that are set to be visible to parents in the source requirements (BBA-78). |
| Empty state | Message shown when a school day has no Routine yet (BR-007) or the filter has no result; no reason is given. |
| Note from home | A note a parent writes for the child's day today on the Parents App (Add a note for today). Teachers see it in the “From the family” box on the Teacher App (BBA-148). |
