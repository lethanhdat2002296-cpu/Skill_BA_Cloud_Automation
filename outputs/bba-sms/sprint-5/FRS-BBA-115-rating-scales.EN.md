# Functional Requirements Specification — Rating Scales – CRUD

Project: Busy Bees Asia SMS     Module: SMS — Learning › Learning setup     Feature: BBA-115 Rating scales – CRUD

Document code: FRS-3.4.4.03_Rating_Scales     Sprint: 5     Version: 0.1     Status: DRAFT PENDING CONFIRMATION     Date: 09 Dec 2026

Author: Business Analysis     Reviewer: HaiNguyen     Approver: BBA

## 1. Document control

| Version | Date | Author | Summary of changes | Approved by |
|---|---|---|---|---|
| 0.1 | 01/12/2026 | Business Analysis | Initial draft |  |

Readiness: Draft with user stories, functional requirements, business rules, validation rules, data requirements and acceptance criteria.

## 2. Purpose and background

HQ Admin and HQ Curriculum manage the list of rating scales by Brand and Centre on the Rating scales screen. When adding a scale, HQ selects a Brand, selects a Centre or leaves it blank to apply the scale to all Centres of the Brand, and enters the scale information: the scale name and its levels. Selecting a scale opens the detail screen, where HQ edits the scale name, adds, edits and deletes levels and views the history. In the levels table, HQ marks which levels are skip options and chooses which levels are shown to parents on the report. The configuration takes effect once saved successfully, with no approval step, and the system records the action history.

## 3. Scope

| In scope | Out of scope |
|---|---|
| Rating scale list by Brand, Centre and filters. Adding a rating scale for a Brand and Centre. Rating scale detail: edit the scale name; add, edit, delete and reorder levels; the text shown on the parent report for each level; mark levels as skip options; choose the levels shown to parents; view the history. Each level has a name, a display order and may have a printed symbol with a repeat count. | Adding, editing and deleting Brands and Centres (managed in Administration › Organisation). Grading objectives, generating PDF reports for parents, Checklist Template, Portfolio Layout and an approval flow when adding or editing rating scales. |

## 4. Actors, roles and access

| Actor | Scope | Permissions / Responsibilities |
|---|---|---|
| HQ Admin, HQ Curriculum | Within the Brands they are assigned to. | Add rating scales for a Brand and Centre; edit rating scales and their levels; choose which levels are skip options and which levels are shown to parents. |
| Centre Director, teachers | Within the Centre or classes they are responsible for. | Use rating scales when grading reports within the Centre or classes in charge. Editing rights belong to HQ Admin and HQ Curriculum. |

## 5. Feature overview and breakdown

| Module | Feature | Description | User Story |
|---|---|---|---|
| Learning setup | Rating scale list by Brand and Centre | View and filter the rating scale list by Brand, Centre and scale name; add a rating scale; open the detail. | BBA-115: US-001 |
| Learning setup | Rating scale detail and action history | Edit the scale name; add, edit, delete and reorder levels; the text shown on the report for each level; mark skip options; choose the levels shown to parents; view the history. | BBA-115: US-002 |

## 6. Functional requirements by user story

### 6.1 BBA-115: US-001 - Rating scale list by Brand and Centre

#### User Story

As HQ Curriculum, I want to view and filter the list of rating scales by Brand and Centre and add new rating scales, so that each Centre has a scale to use when grading reports.

#### Functional Requirements

| FR ID | Functional requirement |
|---|---|
| FR-001 | The system shows the list of rating scales by Brand and Centre. |
| FR-002 | HQ filters the list by Brand, Centre and scale name. |
| FR-003 | HQ adds a rating scale: selects a Brand, selects one Centre of the Brand or leaves it blank, enters the scale name and the levels, then saves. |
| FR-004 | When HQ selects Edit on a row, the system opens the detail of the selected rating scale (US-002). |

#### Functional Flow - Main

1. HQ opens Learning › Setup › Rating scales. The system shows the list of rating scales (FR-001; BR-001).
2. HQ selects Add rating scale, selects a Brand, selects a Centre or leaves it blank, enters the scale name, selects Add level for each level and arranges them in display order; HQ enters the name of each level and a printed symbol if needed (FR-003; BR-002; BR-003; BR-005; BR-006; BR-011; VAL-001; VAL-002).
3. HQ selects Save. The rating scale appears in the list and takes effect immediately (FR-001; FR-003).

#### Functional Flow - Alternative

1. HQ selects a Brand or Centre, or enters a scale name in the filter; the list keeps only the matching scales (FR-002).
2. HQ selects Edit on a row to open the rating scale detail (FR-004).
3. HQ leaves Centre blank when adding: the scale applies to all Centres of the Brand and the Centre column shows “All” (FR-001; FR-003; BR-002).

#### Functional Flow - Exception

1. Brand or scale name is missing, there is no level, or a level has no name: the system blocks saving (VAL-001).
2. The selected Centre already has another rating scale of the same Brand (including a scale that applies to “All”): the system blocks saving (VAL-002).

#### Business Rules

| BR ID | Rule |
|---|---|
| BR-001 | HQ Admin and HQ Curriculum set up rating scales. Centre Directors and teachers only use rating scales when grading reports. |
| BR-002 | Scope: a rating scale applies to one Brand and one Centre of that Brand. If Centre is left blank, the scale applies to all Centres of the Brand and shows “All”. |
| BR-003 | No duplicates: each Centre has only one rating scale. If a Brand already has an “All” scale, no scale can be added for any Centre of that Brand; if a Brand already has a scale for a Centre, no “All” scale can be added. |
| BR-004 | Usage: every class of a Centre uses that Centre's rating scale, at every Level. Brands and Centres come from existing SMS data. |
| BR-005 | Levels: a scale must have at least one level, with no maximum number of levels. The level name is required. |
| BR-006 | Printed symbol: optional, with a default repeat count of 1. If the symbol is blank, the printout uses the level's display text. |

#### Validation Rules

| VAL ID | Condition | System response |
|---|---|---|
| VAL-001 | Saving a rating scale with no Brand, no scale name, no level, or a level with no name. | The system blocks saving and highlights the information that must be completed. |
| VAL-002 | Saving a rating scale whose Centre is the same as another scale of the same Brand, or leaving Centre blank when the Brand already has a scale for any Centre. | The system blocks saving and shows “A rating scale already exists for this Brand and Centre.” |

#### UI Reference

| Screen code / Version | Reference / Link |
|---|---|
| BBA-115: UI-US-001 - Rating scale list by Brand and Centre | https://bba-sms-crm.lovable.app/learning/setup?tab=scales |

#### UI Components / Field Specification

| Field / Control | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Brand / Centre / Scale name filter | Select / Enter | No | All | FR-002 | Filters the list. |
| Rating scale table | Table | — | Sorted by Brand | FR-001;BR-001 | Columns Brand, Centre, Scale name, Levels, Actions (Edit). |
| Add rating scale | Action | — | — | FR-003;VAL-002 | Opens the add scale form. |
| Brand | Select | Yes | — | FR-003;BR-002;BR-004;VAL-001 | Brands the user is assigned to. |
| Centre | Select | No | Blank = all Centres of the Brand | FR-003;BR-002;BR-003;VAL-002 | Only lists Centres of the selected Brand. |
| Scale name | Enter | Yes | — | FR-003;VAL-001 | For example 3-point developmental scale. |
| Levels | Enter and arrange | Name: Yes | Symbol repeat count defaults to 1 | FR-003;BR-005;BR-006;BR-011;VAL-001 | Each level has Level name, Display text instead of Level name, Printed symbol, Repeat, Skip option, Show to parents. HQ adds, removes or reorders levels. |

#### Data and Audit

| ID | Requirement |
|---|---|
| DATA-001 | Store the rating scale: Brand, applicable Centre (or All), scale name, creator, creation time. For each level, store the display order, level name, report display text, printed symbol, symbol repeat count, skip option flag and show-to-parents setting. |

#### Acceptance Criteria

| AC ID | Given | When | Then | Linked Rule |
|---|---|---|---|---|
| AC-001 | Small Wonder has a 3-point developmental scale for Tampines; Agape has the Agape developmental scale for all Centres | HQ opens Rating scales | The table has 2 rows: Small Wonder · Tampines · 3-point developmental scale; Agape · All · Agape developmental scale | FR-001;DATA-001 |
| AC-002 | Same as AC-001 | HQ filters Centre = Tampines | Only the Small Wonder row remains | FR-002 |
| AC-003 | Small Wonder Mountbatten has no scale yet | HQ adds a scale for Small Wonder · Mountbatten with three levels Beginning, Developing, Proficient, then saves | The Small Wonder · Mountbatten row appears in the table; the scale takes effect immediately | FR-003;BR-005;DATA-001 |
| AC-004 | Small Wonder Tampines already has a rating scale | HQ adds another scale for Small Wonder · Tampines, or adds a scale for Small Wonder with Centre left blank | The system blocks saving and says a rating scale already exists for this Brand and Centre | BR-003;VAL-002 |
| AC-005 | Bright Path has no scale yet | HQ adds a scale for Bright Path, leaving Centre blank | The scale applies to all Centres of Bright Path; the Centre column shows “All”; every class of these Centres uses the scale at every Level | FR-003;BR-002;BR-004 |
| AC-006 | — | HQ adds a scale, leaves the name of level 2 blank and saves | The system blocks saving and says the level name is required | VAL-001 |
| AC-007 | Agape has level Beginning with symbol ✿, repeat 1; Developing ✿, repeat 2 | Print the report of a child at Agape | Beginning in ✿, Developing in ✿✿ | BR-006 |
| AC-008 | Centre Director opens Rating scales | The CD looks for the Add rating scale or Edit action | The screen does not show any add or edit action. | BR-001 |

#### Dependencies

Brands and Centres on the SMS (Administration › Organisation); US-002.

### 6.2 BBA-115: US-002 - Rating scale detail and action history

#### User Story

As HQ Curriculum, I want to edit a rating scale, freely add, edit and delete levels, choose which levels are skip options and which levels are shown to parents, and know who changed what and when.

#### Functional Requirements

| FR ID | Functional requirement |
|---|---|
| FR-005 | The rating scale detail shows the Brand, Centre, scale name and levels. |
| FR-006 | HQ edits the scale name; adds, edits and deletes levels; marks levels as skip options; chooses the levels shown to parents. Changes take effect as soon as they are saved, with no approval step. |
| FR-007 | The system records the action history when HQ adds, deletes or edits. Each row shows the action, the person who did it and the time. |

#### Functional Flow - Main

1. HQ selects Edit on a row of the list; the system opens the rating scale detail (FR-004; FR-005).
2. HQ renames the scale; adds, edits or deletes levels, edits the display text, marks skip options, chooses what is shown to parents or reorders levels, then selects Save (FR-006; BR-005; BR-007; BR-009; BR-010; BR-011; VAL-003).
3. The system saves, applies the change immediately and records the history (FR-006; FR-007; BR-008).

#### Functional Flow - Alternative

1. View history: HQ opens the History tab from the Rating scales screen to see the overall history, or from the rating scale detail to see the history of that scale. The system shows the latest action first (FR-007; BR-008).

#### Functional Flow - Exception

1. Saving when the scale name is missing, all levels are deleted or a level has no name: the system blocks saving (VAL-003).

#### Business Rules

| BR ID | Rule |
|---|---|
| BR-007 | HQ can freely add, edit and delete levels, as long as the scale keeps at least one level (BR-005). The detail screen has no action to delete the whole scale. |
| BR-008 | Every action to add a scale, edit a scale or edit a level is recorded with the person who did it and the time. |
| BR-009 | Skip option: when HQ ticks Skip option for a level, that level is not used for grading. Not ticked by default when created. |
| BR-010 | Choose which objectives parents can see: HQ ticks Show to parents to choose which levels are shown on the report. By default, grading levels are shown and levels ticked as Skip option are hidden. If HQ turns this option off for a level, objectives recorded at that level are hidden from the report. |
| BR-011 | Content shown to parents: for levels allowed to be shown, the report uses the content of the Display text field. If HQ leaves this field blank, the report uses the level name. |

#### Validation Rules

| VAL ID | Condition | System response |
|---|---|---|
| VAL-003 | HQ selects Save when the scale name is missing, no level is left or a level has no name. | The system blocks saving and highlights the information that must be completed. |

#### UI Reference

| Screen code / Version | Reference / Link |
|---|---|
| BBA-115: UI-US-002 - Rating scale detail | https://bba-sms-crm.lovable.app/learning/setup?tab=scales |
| BBA-115: UI-US-002 - Action history | https://bba-sms-crm.lovable.app/learning/setup?tab=scales |

#### UI Components / Field Specification

| Field / Control | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Brand | Display | — | — | FR-005 | The Brand of the scale cannot be changed. |
| Scale name | Enter | Yes | Current name | FR-006;VAL-003 | Can be changed. |
| Levels | Enter and arrange | Name: Yes | Current levels | FR-006;BR-007;VAL-003 | Add, edit or delete each level, change the order. |
| Display text instead of Level name | Enter | No | Same as level name | FR-006;BR-011 | The level's text on the parent report; if blank, the level name is used. |
| Skip option | Checkbox | No | Not ticked | FR-006;BR-009 | If ticked, the level is a skip option and appears on the grading screen as “Skip · <level name>”. |
| Show to parents | Checkbox | No | Normal level: ticked; skip option: not ticked | FR-006;BR-010 | If ticked, the level is shown on the parent report; if not ticked, objectives graded with that level are hidden. |
| Save | Action | — | — | FR-006 | The rating scale takes effect immediately after it is saved successfully. |
| Action history | List | — | Most recent first | FR-007;BR-008 | Action, who did it and when. |

#### Data and Audit

| ID | Requirement |
|---|---|
| DATA-002 | History of rating scale saves, the action, the person who did it and the time. |

#### Acceptance Criteria

| AC ID | Given | When | Then | Linked Rule |
|---|---|---|---|---|
| AC-009 | Agape has a scale that uses the Proficient level | HQ renames level 3 to Achieved, adds level 4 Exceeding and saves | The scale shows four levels, including Achieved and Exceeding. The change takes effect immediately after saving. | FR-006;BR-007 |
| AC-010 | Small Wonder has 3 levels | HQ deletes the Developing level and saves | The scale keeps 2 levels: Beginning, Proficient | FR-006;BR-007 |
| AC-011 | The scale has only 1 level left | HQ deletes that level and saves | The system blocks saving and says the scale needs at least one level | BR-005;VAL-003 |
| AC-012 | Small Wonder already has a rating scale | HQ selects Edit on the Small Wonder row | The Small Wonder scale detail opens; there is no action to delete the whole scale; the Brand is shown read-only and cannot be changed | FR-004;FR-005;BR-007 |
| AC-013 | The Developing level of Small Wonder has no display text | HQ enters “Developing well” in the Display text of the Developing level and saves | The parent report prints “Developing well” for objectives graded Developing; if the text is cleared, the report prints “Developing” again | FR-006;BR-011 |
| AC-014 | Priya adds a scale at 10:00 and Minh edits the scale at 11:00 on 02 Dec 2026 | HQ opens the history on the Rating scales screen. | The history shows, in order, Edit scale (Minh, 11:00) and Add scale (Priya, 10:00). | FR-007;BR-008;DATA-002 |
| AC-015 | The Small Wonder · Tampines scale has the levels Beginning, Developing, Proficient | HQ adds the level “Not taught yet”, ticks Skip option and saves | The grading screen gets the extra choice “Skip · Not taught yet”; the Show to parents checkbox of “Not taught yet” is not ticked by default; Beginning, Developing, Proficient stay ticked for Show to parents | FR-006;BR-009;BR-010 |
| AC-016 | Same as AC-015 | HQ enters the Display text “Will be taught later” for “Not taught yet”, ticks Show to parents and saves; the teacher selects Skip · Not taught yet for one of Ethan's objectives | Ethan's parent report shows that objective with the text “Will be taught later” | FR-006;BR-010;BR-011 |
| AC-017 | The scale has the skip option “Taught but not yet assessed” (Display text “To be assessed later”), with Show to parents not ticked | The teacher selects Skip · Taught but not yet assessed for one of Ethan's objectives | Ethan's parent report does not show that objective | BR-009;BR-010 |
| AC-018 | The scale has the level “Not yet achieved” (not a skip option, Display text “Still developing”) | The teacher grades one of Ethan's objectives as “Not yet achieved” | The parent report shows that objective with the text “Still developing” | BR-010;BR-011 |

#### Dependencies

US-001; progress reports use the display settings configured for each level.

## 7. Appendices

### Appendix A. Glossary

| Term | Meaning in this FRS |
|---|---|
| Rating scale | The list of levels used to grade objectives. Each Centre of a Brand uses at most one rating scale. |
| Rating scale detail | The screen that opens when HQ selects Edit on a row of the Rating scales list. Here HQ edits the rating scale and its levels and views the history. |
| Level | One choice in a rating scale, for example Beginning, Developing or Proficient. |
| Display text | The text of a level printed on the parent report; defaults to the level name. |
| Skip option | A level of the scale used as a skip choice when grading, for example Not taught yet, Taught but not yet assessed. |
| Skipped objective | An objective for which the teacher selects a skip option instead of grading a normal level. |
