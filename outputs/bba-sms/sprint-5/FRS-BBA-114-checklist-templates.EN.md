# Functional Requirements Specification — Checklist Templates – CRUD

Project: Busy Bees Asia SMS     Module: SMS — Learning › Learning setup     Feature: BBA-114 Checklist templates – CRUD

Document code: FRS-3.4.4.01_Checklist_Templates     Sprint: 5     Version: 0.4     Status: DRAFT PENDING CONFIRMATION     Date: 09 Dec 2026

Author: Business Analysis     Reviewer: HaiNguyen     Approver: BBA

## 1. Document control

| Version | Date | Author | Summary of changes | Approved by |
|---|---|---|---|---|
| 0.1 | 09/12/2026 | Business Analysis | Initial draft |  |

Readiness: Draft with user stories, functional requirements, business rules, validation rules, data requirements and acceptance criteria.

## 2. Purpose and background

This document specifies how checklist templates are managed on the SMS: HQ Admin and HQ Curriculum view the list of templates; add a template by importing the sample file or creating it manually; delete Draft or Scheduled templates; publish a template with an effective date; manage the domains, sub-domains and objectives of a template and copy a template to the next year; manage the Centres that use a template. The system keeps Versions and a log.

## 3. Scope and phase boundaries

| In scope | Out of scope |
|---|---|
| Template list filtered by Brand, Level, Language, Year and status; add a template by importing the sample file or creating it manually; duplicate check for drafts; publish with an effective date, with several Versions possibly waiting for their effective dates; delete Draft or Scheduled templates; add, edit and delete domains, sub-domains and objectives; change their order; copy to the next year with the assigned Centres; edit a Scheduled template (it goes back to Draft); add and remove assigned Centres; Versions; log. | Rating scales (BBA-115); portfolio layouts (BBA-116); report release calendar (BBA-117); academic year and terms (Learning setup › Academic year & terms); rating progress reports. |

## 4. Actors, roles and access

| Actor | Scope | Permissions / Responsibilities |
|---|---|---|
| HQ Admin, HQ Curriculum | By brand. | Create, import, publish and delete templates; manage domains, sub-domains and objectives; manage assigned Centres. |
| Centre Director, teachers | Their own Centre and classes. | Use the template that applies to them when rating reports; cannot make changes. |

## 5. Feature overview and breakdown

| Module | Feature | Description | User Story |
|---|---|---|---|
| Learning setup | Template list, deleting templates | Filter the template list; template status; delete Draft or Scheduled Versions. | BBA-114: US-001 |
| Learning setup | Create a template and build its content | Create a Draft Version by importing, entering manually, Copy to next year, Edit as a new draft or editing a Scheduled Version; add, edit, delete and reorder domains, sub-domains and objectives. | BBA-114: US-002 |
| Learning setup | Manage the Centres using a template | View, add and remove assigned Centres; a Centre that already has classes rating with the template cannot be removed. | BBA-114: US-003 |
| Learning setup | Versions and log | Versions; action, who did it and when. | BBA-114: US-004 |

## 6. Functional requirements by user story

### 6.1 BBA-114: US-001 - Template list, publishing and deleting

#### User Story

As HQ Curriculum, I want to see the list of checklist template Versions, publish a Version that is ready and delete Versions that are no longer needed, so that only a Version that is published and has reached its effective date is used for reports.

#### Functional Requirements

| FR ID | Functional requirement |
|---|---|
| FR-001 | The system shows the list of template Versions. Each row is one Version: Brand, Level, Language, Year, Version and status (Draft, Scheduled, Published, Expired). |
| FR-002 | The system lets users filter by Brand, Level, Language, Year and status. |
| FR-003 | HQ publishes a Draft Version with an effective date. If the effective date is today, the Version becomes Published; if it is a future date, the Version becomes Scheduled. |
| FR-004 | HQ deletes a Draft or Scheduled Version after confirming. Deleting does not need approval. |

#### Functional Flow - Main

1. HQ Curriculum opens Learning › Setup › Checklist templates and filters the list (FR-001; FR-002; BR-001; BR-002).
2. HQ Curriculum selects a Draft Version whose content is ready (US-002) and which already has Centres assigned (US-003), selects Publish and enters the effective date (FR-003; BR-005; VAL-001; VAL-002; VAL-003).
3. The system changes the Version to Published or Scheduled depending on the effective date (FR-003; BR-004; BR-006).

#### Functional Flow - Alternative

1. Publishing when the template already has another Scheduled Version: the newly published Version becomes another Scheduled Version with its own effective date (BR-004; BR-006).
2. Delete: HQ selects Delete on a Draft or Scheduled Version and confirms; the Version is no longer in the list (FR-004; BR-007).

#### Functional Flow - Exception

1. Publishing without any Centre assigned: publishing is not completed (VAL-001).
2. The effective date is missing or before today: the Version is not published (VAL-002).
3. The effective date is the same as that of another Scheduled Version: the Version is not published (VAL-003).
4. Published or Expired Version: there is no Delete action (BR-007).

#### Business Rules

| BR ID | Rule |
|---|---|
| BR-001 | Checklist templates are set up by HQ Admin and HQ Curriculum for each brand; Centres and teachers cannot change them. |
| BR-002 | Each template belongs to one Brand, one Level, one Language and one Year. Chinese and Malay templates are separate templates with their own domains and objectives, not translations of the English template. |
| BR-003 | Only a Published Version is used for reports; it applies to every class at the level in the assigned Centres (US-003). Draft and Scheduled Versions are not used. |
| BR-004 | Each template (Brand, Level, Language, Year) has at most one Draft Version, any number of Scheduled Versions and exactly one Published Version in use. Expired Versions are for reference only and cannot be edited or deleted. |
| BR-005 | HQ enters the effective date when publishing. There is no default date, including for templates copied from the previous year, and the date cannot be before today. |
| BR-006 | On the effective date, the Scheduled Version with that date becomes Published and the previously Published Version becomes Expired. |
| BR-007 | Only Draft or Scheduled Versions can be deleted. Published and Expired Versions cannot be deleted. |

#### Validation Rules

| VAL ID | Condition | System response |
|---|---|---|
| VAL-001 | Publishing a template that has no Centres assigned. | Warning “Choose at least one Centre”; publishing is not completed until a Centre is chosen. |
| VAL-002 | Publishing without an effective date, or with an effective date before today. | Not published; message “Choose an effective date from today onwards”. |
| VAL-003 | Publishing with an effective date that is the same as that of another Scheduled Version of the same template. | Not published; message “Another Version is already scheduled for this effective date”. |

#### UI Reference

| Screen code / Version | Reference / Link |
|---|---|
| BBA-114: UI-US-001 - Template list, publishing and deleting | https://bba-sms-crm.lovable.app/learning/setup?tab=checklists |

#### UI Components / Field Specification

| Field / Control | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Brand / Level / Language / Year / Status | Filter | No | — | FR-002;BR-002 | Language: English, Chinese, Malay. |
| Status, Version | Display | — | — | FR-001 | For example Published · v3. |
| Publish this checklist | Dialog | Effective from: Yes | Effective from is empty; Draft only | FR-003;BR-005;VAL-001;VAL-002;VAL-003 | Choose the effective date. |
| Delete Version | Action | — | Draft or Scheduled only | FR-004;BR-007 | Asks for confirmation, then deletes. |

#### Data and Audit

| ID | Requirement |
|---|---|
| DATA-001 | Store the template: Brand, Level, Language, Year, Version, status; domains, sub-domains, objectives and their order. |
| DATA-002 | Each Version stores its Version number, status, effective date, number of objectives, created by and published by. |

#### Acceptance Criteria

| AC ID | Given | When | Then | Linked Rule |
|---|---|---|---|---|
| AC-001 | Small Wonder · N2 · English · 2026 has v3 Published | HQ applies exactly those filters | Published · v3 is shown | FR-001;FR-002;DATA-001 |
| AC-002 | N2 has English, Chinese and Malay templates | HQ changes Language to Chinese | the separate Chinese template is shown | FR-002;BR-002 |
| AC-003 | Centre Director opens Checklist templates | The CD looks for create, import, edit, delete and publish | these actions are not available | BR-001 |
| AC-004 | N2 · English · 2026 v3 Published is used by Tampines; HQ imports Draft v4 | HQ opens Publish for v4 | Draft v4 has no Centres yet; HQ must choose Centres before publishing | BR-011;VAL-001 |
| AC-005 | Draft N2 · English · 2027 v1 has Centres assigned; no N2 · English template is in use yet | HQ publishes with effective date 04/01/2027 | the template is Scheduled and no class uses it yet; on 04/01/2027 it becomes Published | FR-003;BR-003;BR-004;BR-006 |
| AC-006 | Draft N2 · English · 2027 | HQ publishes with no effective date, or chooses yesterday | not published; message asks for an effective date from today onwards | BR-005;VAL-002 |
| AC-007 | v3 Published; v4 Scheduled for 01/03/2027; HQ has Draft v5 | HQ publishes the Draft with effective date 01/06/2027 | v5 is Scheduled for 01/06/2027; v4 stays Scheduled for 01/03/2027 | FR-003;BR-004 |
| AC-008 | v4 Scheduled for 01/03/2027, v5 Scheduled for 01/06/2027 | 00:00 on 01/03/2027 and then 00:00 on 01/06/2027, Centre time | v4 becomes Published and v3 becomes Expired; on 01/06/2027 v5 becomes Published and v4 becomes Expired | BR-006;BR-012 |
| AC-009 | v4 Scheduled for 01/03/2027 | HQ publishes the Draft with effective date 01/03/2027 | not published; message says another Version is already scheduled for this effective date | VAL-003 |
| AC-010 | N2 · English · 2027 has Draft v5 | HQ selects Delete and confirms, then imports a new file | v5 is no longer in the list; the new draft is v6 | FR-004;BR-012;BR-007 |
| AC-011 | v3 Published; v4 Scheduled for 01/03/2027 | on 20/02/2027 HQ deletes v4 and confirms | v4 is no longer in the list; v3 stays Published after 01/03/2027 | FR-004;BR-007 |
| AC-012 | Published or Expired template | HQ looks for the Delete action | there is no Delete action | BR-007 |

#### Dependencies

Academic year (Learning setup › Academic year & terms); progress reports; US-003. US-002.

### 6.2 BBA-114: US-002 - Create a template and build its content

#### User Story

As HQ Curriculum, I want to create a new template Version by importing, entering it manually, using Copy to next year or Edit as a new draft, and then add, edit, delete and reorder domains, sub-domains and objectives, so that every class at the level uses the right set of objectives when rating.

#### Functional Requirements

| FR ID | Functional requirement |
|---|---|
| FR-005 | HQ downloads the sample file, chooses the Brand, Level, Language and Year, then imports the file to create a new Draft Version. |
| FR-006 | HQ creates a template manually: on the Create template screen, chooses the Brand, Level, Language and Year, enters the domains, sub-domains and objectives, then saves it as a new Draft Version. |
| FR-007 | Before creating a Draft Version in any way, the system checks for duplicates under BR-010. If there is a duplicate, the system shows a warning and does not create it. |
| FR-008 | The system shows the content (domains, sub-domains, objectives) of the open Version. |
| FR-009 | On a Draft, the system lets users add, edit and delete domains, sub-domains and objectives, and change the order of objectives within a domain or sub-domain. |
| FR-010 | The system lets users copy a template to the next academic year: all domains, sub-domains, objectives, their order and the assigned Centres are copied into a new Draft template for the next year. |
| FR-011 | A Published Version cannot be edited directly. Edit as a new draft copies the Published Version (domains, sub-domains, objectives, their order and assigned Centres) into a new Draft Version for the same Brand, Level, Language and Year, so that HQ can edit it instead of importing a new file; duplicates are checked under BR-010. |
| FR-012 | HQ can edit a Scheduled Version. When HQ starts editing, the system asks for confirmation and then changes the Version back to Draft under BR-016. |

#### Functional Flow - Main

1. HQ Curriculum selects Create template, then imports a file based on the sample file (FR-005; BR-008; VAL-004) or enters the content manually on the Create template screen (FR-006).
2. The system checks for duplicates (FR-007; BR-010; VAL-005), assigns a Version number (BR-012) and creates the Version as a Draft with no Centres assigned (BR-009; BR-011).
3. HQ Curriculum opens the Objectives screen of the Draft Version, adds, edits or deletes domains, sub-domains and objectives, and changes their order (FR-008; FR-009; BR-013; VAL-006).
4. HQ Curriculum chooses the Centres (US-003) and then publishes (US-001).

#### Functional Flow - Alternative

1. Copy to next year: HQ selects Copy to next year on the source template; the system creates a Draft for the next year with all domains, sub-domains, objectives, their order and the assigned Centres (FR-010; BR-011; VAL-007).
2. Scheduled Version: HQ selects Edit and confirms; the Version goes back to Draft, keeping its Version number and assigned Centres and removing the effective date (FR-012; BR-016; VAL-005).
3. Published Version: HQ selects Edit as a new draft; the system checks for duplicates, assigns a new Version number and creates a Draft Version that is a copy, including the assigned Centres (FR-011; BR-010; BR-011; BR-012; VAL-005).

#### Functional Flow - Exception

1. The file has a row missing the Domain, Sub-domain or Objective, or its columns do not match the sample file: errors are shown row by row and no template is created (VAL-004).
2. The template already has a Draft Version: no other Draft Version can be created, including through Edit as a new draft or by editing a Scheduled Version (VAL-005).
3. An action would leave the template with no domain, sub-domain or objective: the change is not saved (VAL-006).
4. The target year already has a template for the same brand, level and language: no copy is created (VAL-007).

#### Business Rules

| BR ID | Rule |
|---|---|
| BR-008 | The import file must follow the sample file: one objective per row, with Domain, Sub-domain and Objective. |
| BR-009 | A Version that has just been imported, created manually, copied, created with Edit as a new draft, or is being edited, is a Draft; a Draft Version is not used for reports yet. |
| BR-010 | Each Version is identified by its Brand, Level, Language, Year, Version number and status. The system does not allow a Draft Version to be created (import, manual creation, Edit as a new draft, moving a Scheduled Version back to Draft) when the same Brand, Level, Language and Year already has a Draft Version. |
| BR-011 | Copy to next year and Edit as a new draft also copy the list of assigned Centres to the new Draft. A Draft created by import or manually has no Centres assigned; HQ chooses the Centres before publishing. |
| BR-012 | The Version number is a running number (v1, v2, v3…) within the same Brand, Level, Language and Year. The system assigns it when a Draft Version is created, as the highest number already assigned plus 1. The number does not change when the Version is published, moved from Scheduled back to Draft, or becomes Published from Scheduled. A number is never reused, even if that Version is deleted. A template created with Copy to next year starts again at v1 for the new Year. |
| BR-013 | The content of every template on the system (not the import file) must have at least one domain, one sub-domain and one objective, whether it was imported, created manually, copied or edited as a Draft. |
| BR-014 | A report that has started rating keeps the Version that was in use when rating started. Version numbers are assigned under BR-012. |
| BR-015 | Every class at the level in the assigned Centres uses the same set of objectives from the template; objectives do not differ from class to class. |
| BR-016 | When a Scheduled Version goes back to Draft: the effective date is removed; the Version number and assigned Centres stay the same. This is only allowed when the same Brand, Level, Language and Year does not already have another Draft Version (BR-010). |

#### Validation Rules

| VAL ID | Condition | System response |
|---|---|---|
| VAL-004 | A row is missing the Domain, Sub-domain or Objective, or the file's columns do not match the sample file. | Errors are shown row by row; no template is created. |
| VAL-005 | Creating a Draft Version when the same Brand, Level, Language and Year already has a Draft Version. | Not created; message “This template already has draft {Version}. Edit or delete that draft first.” |
| VAL-006 | Saving or publishing a template that has no domain, sub-domain or objective left. | Not saved; message “The template needs at least one domain, one sub-domain and one objective” (BR-013). |
| VAL-007 | The target year already has a template for the same brand, level and language. | No copy is created; message says the target year already has a template. |

#### UI Reference

| Screen code / Version | Reference / Link |
|---|---|
| BBA-114: UI-US-002 - Create a template and build its content | https://bba-sms-crm.lovable.app/learning/setup?tab=checklists |

#### UI Components / Field Specification

| Field / Control | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Import from Excel | Dialog | — | — | FR-005;FR-007;BR-008;VAL-004;VAL-005 | Download sample file; upload the file; The file sets the order outright. |
| Create template | Screen | Brand, Level, Language, Year: Yes | — | FR-006;FR-007;BR-013;VAL-005;VAL-006 | Choose the Brand, Level, Language and Year; add domains, sub-domains and objectives; Save draft. |
| Objectives | List | — | By domain | FR-008 | Domains, sub-domains, number of objectives; objectives are numbered. |
| Add / Edit / Delete domain, sub-domain, objective; ↑ / ↓ | Action | — | On a Draft; a Scheduled Version goes back to Draft first | FR-009;FR-012;BR-013;VAL-006 | Add, edit and delete each domain, sub-domain and objective; change the order of objectives. |
| Edit as a new draft | Action | — | Published only | FR-011;BR-010;VAL-005 | Creates a copy as a new Draft with a new Version number, keeping the assigned Centres. |
| Copy to next year | Action | — | — | FR-010;VAL-007 | Creates a Draft for the next year, including the assigned Centres. |

#### Acceptance Criteria

| AC ID | Given | When | Then | Linked Rule |
|---|---|---|---|---|
| AC-013 | N2 · English · 2027 has no template yet | HQ imports a 15-row file for Small Wonder · N2 · English · 2027 | a Draft v1 template with 15 objectives grouped by domain is created | FR-005;BR-008;BR-009;BR-012 |
| AC-014 | Row 5 of the file has no Sub-domain | HQ import | an error is shown for row 5 and no template is created | VAL-004 |
| AC-015 | N2 · Chinese · 2027 has no template yet | HQ creates a template manually with domain Literacy, sub-domain Reading and objective “Reads simple words”, then selects Save draft | a Draft v1 template with 1 domain, 1 sub-domain and 1 objective is created | FR-006;BR-009;BR-012;BR-013 |
| AC-016 | N2 · English · 2027 already has Draft v2 | HQ imports a new file for N2 · English · 2027 | not created; message says the template already has draft v2 | FR-007;BR-010;VAL-005 |
| AC-017 | A 2027 Draft has just been imported | a teacher works on a report | the report does not use the Draft | BR-009;BR-003 |
| AC-018 | Small Wonder · N2 · English · 2026 v3 has 4 domains and 15 objectives | HQ opens the Objectives screen | Literacy 5, Numeracy 4, Motor Skills 3, Social-Emotional 3 are shown, with numbered objectives | FR-008 |
| AC-019 | Draft N2 · English · 2027 | HQ renames the domain Literacy to Language & Literacy, adds sub-domain Reading and objective “Reads simple words” | the Draft saves the renamed domain, sub-domain Reading and the new objective | FR-009 |
| AC-020 | Draft N2 · English · 2027 | HQ adds objective “Counts to 30” to Numeracy and moves it to the top | Numeracy has 5 objectives, with “Counts to 30” in position 1 | FR-009 |
| AC-021 | The Draft has only 1 domain, 1 sub-domain and 1 objective left | HQ deletes the last objective and saves | not saved; message says the template needs at least one domain, one sub-domain and one objective | BR-013;VAL-006 |
| AC-022 | Small Wonder · N2 · English · 2026 has 15 objectives and is used by Tampines and Bukit Timah; 2027 has no template yet | HQ selects Copy to next year | a 2027 · Draft v1 template is created with the same 15 objectives in the same order, used by Tampines and Bukit Timah | FR-010;BR-011;BR-012 |
| AC-023 | 2027 already has an N2 · English template | HQ selects Copy to next year from 2026 | no copy is created; message says the target year already has a template | VAL-007 |
| AC-024 | N2 · English · 2026 v3 Published, 15 objectives, used by Tampines; no Draft yet | HQ selects Edit as a new draft on v3 | Draft v4 is created with the same 15 objectives in the same order, used by Tampines; v3 stays Published and cannot be edited directly | FR-011;BR-011;BR-012 |
| AC-025 | N2 · English · 2026 v3 Published; Draft v4 already exists | HQ selects Edit as a new draft on v3 | not created; message says the template already has draft v4 | FR-011;BR-010;VAL-005 |
| AC-026 | v4 Scheduled for 01/03/2027, used by Tampines; no Draft yet | HQ edits an objective in v4 and confirms moving it back to Draft | v4 is a Draft with no effective date; it is still v4 and still used by Tampines | FR-012;BR-016 |
| AC-027 | v4 Scheduled; Draft v5 already exists | HQ selects Edit on v4 | not moved; message says the template already has draft v5; v4 stays Scheduled | BR-010;BR-016;VAL-005 |
| AC-028 | v3 Published; class Sunbeams has started rating 1 report with v3 | v4 becomes Published | Sunbeams' report still uses v3; every class at the level shares the same set of objectives for each Version | BR-014;BR-015 |

#### Dependencies

US-001; US-003.

### 6.3 BBA-114: US-003 - Manage the Centres using a template

#### User Story

As HQ Curriculum, I want to view, add and remove the Centres that use a template, so that I do not have to create a new Version just to change Centres.

#### Functional Requirements

| FR ID | Functional requirement |
|---|---|
| FR-013 | On the Objectives screen of a template, the “Centres” tab shows the list of Centres using the template. |
| FR-014 | The system lets HQ add or remove assigned Centres: choose Whole Brand or choose individual Centres. Changing the assigned Centres does not create a new Version. |
| FR-015 | Add Centre: HQ chooses one or more Centres of the Brand that are not yet in the list, then saves. |
| FR-016 | Remove Centre: HQ removes a Centre from the list and confirms. The system checks it under BR-018. |

#### Functional Flow - Main

1. HQ Curriculum opens the template and the Centres tab (FR-013).
2. HQ selects Add Centre, chooses the Centres and saves (FR-014; FR-015; BR-017).
3. HQ selects Remove on a Centre and confirms; if the template is Published, the system checks whether the Centre has classes rating with it (FR-016; BR-018; VAL-008).
4. The system updates the assigned Centres and records the change in the log (VAL-009; BR-019; BR-020).

#### Functional Flow - Alternative

1. HQ selects Whole Brand: every Centre of the Brand uses the template (FR-014).

#### Functional Flow - Exception

1. The Centre already has classes rating with the Published template: the Centre is not removed (VAL-008).
2. All Centres are removed: the change is not saved (VAL-009).

#### Business Rules

| BR ID | Rule |
|---|---|
| BR-017 | Add Centre: every class at the level in the new Centre uses the published Version straight away. |
| BR-018 | A Centre can only be removed from a Published template when it has no classes rating with the template. A class rating with the template is a class that has at least one report where rating has started with the template. For a Draft or Scheduled template, removing a Centre needs no check. |
| BR-019 | Changing the assigned Centres does not create a new Version; the system only records it in the log. Choosing Centres is a separate step from publishing. |
| BR-020 | A template must always have at least one assigned Centre. |

#### Validation Rules

| VAL ID | Condition | System response |
|---|---|---|
| VAL-008 | Removing a Centre that already has classes rating with the Published template. | Not removed; message “This Centre already has classes rating with this template” (BR-018). |
| VAL-009 | Saving the assigned Centres when no Centre is selected. | Warning “Choose at least one Centre”; not saved (BR-020). |

#### UI Reference

| Screen code / Version | Reference / Link |
|---|---|
| BBA-114: UI-US-003 - Manage the Centres using a template | https://bba-sms-crm.lovable.app/learning/setup?tab=checklists |

#### UI Components / Field Specification

| Field / Control | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Centres tab | List | — | On the template's Objectives screen | FR-013 | Centres using the template; the classes at the level in each Centre; number of reports rated with each Version. |
| Add Centre | Dialog | Yes, at least 1 Centre | — | FR-014;FR-015;BR-017 | Whole Brand, or choose individual Centres of the Brand that are not yet in the list. |
| Remove Centre | Action | — | On each Centre row | FR-016;BR-018;VAL-008;VAL-009 | Asks for confirmation; a Centre that already has classes rating with the Published template cannot be removed. |

#### Data and Audit

| ID | Requirement |
|---|---|
| DATA-003 | Store the template's assigned Centres: template, Centre, changed by, changed at. |

#### Acceptance Criteria

| AC ID | Given | When | Then | Linked Rule |
|---|---|---|---|---|
| AC-029 | N2 · English · 2026 v3 is used by 2 Centres | HQ opens the Centres tab on the Objectives screen of v3 | the 2 Centres are shown, with the N2 classes of each Centre and the number of reports rated with v3 | FR-013 |
| AC-030 | N2 · English · 2026 v3 is used by Tampines and Mountbatten | HQ selects Add Centre, chooses Damansara and saves | Damansara uses v3 straight away; the template is still v3; the log has a row for adding Damansara | FR-014;FR-015;BR-017;BR-019;DATA-003 |
| AC-031 | v3 Published is used by Tampines and Mountbatten; class Willows at Mountbatten has started rating 1 report with v3 | HQ selects Remove on Mountbatten and confirms | not removed; message says the Centre already has classes rating with this template | FR-016;BR-018;VAL-008 |
| AC-032 | v3 Published is used by Tampines and Damansara; Damansara has no report where rating has started with v3 | HQ selects Remove on Damansara and confirms | Damansara is removed from the assigned Centres; the log has a row for removing Damansara | FR-016;BR-018 |
| AC-033 | The template is only used by Tampines | HQ removes Tampines | warning “Choose at least one Centre”; not saved | BR-020;VAL-009 |

#### Dependencies

US-001; Centres and classes (SMS); progress reports.

### 6.4 BBA-114: US-004 - Versions and log

#### User Story

As HQ Curriculum, I want to see the Versions and the log of a template, so that I know who created, imported, edited, deleted or published it, or changed its Centres, and when.

#### Functional Requirements

| FR ID | Functional requirement |
|---|---|
| FR-017 | The system shows the list of template Versions: Version, effective date, status, number of objectives, published by. |
| FR-018 | The system stores and shows the template log: action (manual creation, import, copy, Edit as a new draft, edit, publish, Scheduled back to Draft, delete template, add Centre, remove Centre), who did it and when. |

#### Functional Flow - Main

1. HQ Curriculum opens a template and views its Versions (FR-017).
2. HQ Curriculum opens the log; the system shows each action, most recent first (FR-018; BR-021).

#### Business Rules

| BR ID | Rule |
|---|---|
| BR-021 | Every manual creation, import, copy, Edit as a new draft, edit, publish, Scheduled back to Draft, template deletion, and adding or removing a Centre is logged with the action, who did it and when. |

#### UI Reference

| Screen code / Version | Reference / Link |
|---|---|
| BBA-114: UI-US-004 - Versions and log | https://bba-sms-crm.lovable.app/learning/setup?tab=checklists |

#### UI Components / Field Specification

| Field / Control | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Versions | List | — | — | FR-017 | Version, Effective date, status, number of objectives, published by. |
| Log | List | — | Most recent first | FR-018;BR-021 | Action, who did it and when. |

#### Data and Audit

| ID | Requirement |
|---|---|
| DATA-004 | Store the log: template, action, who did it and when. |

#### Acceptance Criteria

| AC ID | Given | When | Then | Linked Rule |
|---|---|---|---|---|
| AC-034 | HQ Priya publishes v3 with effective date 06/01/2026 | HQ opens Versions | there is a row v3 · Effective 06/01/2026 · Published · 15 objectives · Priya Nair | FR-017;DATA-002 |
| AC-035 | HQ Priya imports at 10:00, publishes at 11:00 and adds Damansara at 14:00 on 02/12/2026 | HQ opens the template log | there are rows Import, Priya, 10:00; Publish, Priya, 11:00; Add Centre Damansara, Priya, 14:00 | FR-018;BR-021;DATA-004 |

#### Dependencies

US-001; US-003.

## 7. Appendices

### Appendix A. Glossary

| Term | Meaning in this FRS |
|---|---|
| Checklist template | The checklist for one Brand, Level, Language and Year. A template has several Versions. |
| Draft / Scheduled / Published / Expired | Draft: being prepared, not used yet. Scheduled: published and waiting for its effective date, not used yet. Published: in use. Expired: replaced by a newer Version, for reference only. |
| Version | One version of a template, with its own Version number (v1, v2, v3…) and status; each row in the Checklist templates list is one Version. The Version number is assigned when a Draft Version is created (BR-012). |
| Sample file | The import file with the columns Domain, Sub-domain and Objective; one objective per row. |
| Assigned Centres | The Centres whose classes at the level use the template; set separately and do not create a Version. |
| Class rating with the template | A class that has at least one report where rating has started with the template. |
