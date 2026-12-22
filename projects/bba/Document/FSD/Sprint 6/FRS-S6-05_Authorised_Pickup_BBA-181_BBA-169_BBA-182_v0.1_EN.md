**[FRS-S6-05] Authorised Pickup**

Project: Busy Bees Asia SMS     Module: Parents App › Requests, child profile; SMS web › My Approvals, child profile › Relationship
Feature: BBA-181 · 4.1.4.01 Authorised pickup – create request; BBA-169 · 3.1.2.01 Authorised pickup – approve / reject parent request; BBA-182 · 4.1.4.02 Authorised pickup – revoke

Document ID: FRS-S6-05_BBA-181_BBA-169_BBA-182
Version: 0.1     Status: Pending confirmation     Date: 20/12/2026

Prepared by: Business Analysis     Approved by: Hai Nguyen     Sign-off: BBA

# 1. Document Control

| Version | Date | Author | Change Summary | Approval |
|---|---|---|---|---|
| 0.1 | 20/12/2026 | Business Analysis | Document created. | Pending confirmation |

# 2. Purpose and Background

Parents add pickup persons in the Parents App, from Requests or the child's Profile; each request is for one child. The Centre Director or School Admin approves on SMS web, in My Approvals or on the Relationship tab of the child profile; only approved persons can pick up the child. When parents cannot add a person themselves, the centre adds, edits and deletes pickup persons on the parents' behalf on the Relationship tab of the child profile, a screen shared by all of the child's relationships; a deletion takes effect only when a parent confirms it. SMS web has no separate pickup person list screen. Parents can remove a pickup person at any time, effective immediately. An authorisation has no validity dates, and there is no one-time pickup person.

The document has two parts: Parents App (sections 6.1 to 6.3) and SMS web (sections 6.4 to 6.6).

# 3. Scope

| In Scope | Out of Scope |
|---|---|
| Parents App: view the pickup person list and statuses, send a request to add a pickup person from Requests or the child profile, re-add a person who was removed or rejected, view results, remove a pickup person, confirm or reject the centre's request to delete a pickup person (BBA-181, BBA-182). SMS web: the Relationship tab of the child profile shows the child's relationships with their roles and approval statuses; approve, reject with a reason, bulk approve in My Approvals and on the Relationship tab; add, edit and delete pickup persons on the parents' behalf on the Relationship tab (deletion requires parent confirmation); notifications (BBA-169). | Verifying the pickup person at check-out. Recording the handover and handover photo. Approval inbox in the Centre Director App (Phase 2). One-time pickup persons, facial recognition (outside Phase 1). General approval workflow configuration. Parent – child relationships and per-pair permissions. A separate pickup person list screen on SMS web, history on the Relationship tab, export of pickup persons by class. |

## Related Items

| Item ID / Feature | Requirement Name | Relevance to BBA-181 / BBA-169 / BBA-182 |
|---|---|---|
| BBA-181 · 4.1.4.01 | Authorised pickup – create request | Prerequisite for BBA-169 and BBA-182 (completed before BA starts the dependent items). |
| BBA-169 · 3.1.2.01 | Authorised pickup – approve / reject parent request | Prerequisite for BBA-182. |
| CRUD Contact | ==Contact management== | ==A pickup person is a Contact. Adding a pickup person on SMS web selects an existing Contact or creates a new Contact; a new Contact is checked for duplicates per that document.== |
| CRUD Relationship | ==Relationship management== | ==A pickup person is a Parent/guardian or Authorised pickup Relationship between the child and a Contact. Source: created on SMS web or received as a parent request from the Parents App.== |

# 4. Actors, Roles and Access

| Actor | Scope | Permissions / Responsibilities |
|---|---|---|
| Parent (Parents App) | Children they are authorised for. | View the pickup person list, send add requests from Requests or the child profile, remove pickup persons, view results, confirm or reject the centre's request to delete a pickup person. |
| Centre Director, School Admin | Their own centre. | Receive notifications; approve, reject and bulk approve in My Approvals and on the Relationship tab; add, edit and delete pickup persons on the parents' behalf on the Relationship tab (deletion requires parent confirmation). |
| Teacher | Their own class. | View approved pickup persons with photos on the Relationship tab of the child profile and the pickup screen. Cannot approve. |
| System | Children, pickup persons, requests. | Stores statuses, sends notifications, updates the list used at check-out, records history. |

# 5. Feature Overview and Breakdown

| **Module** | **Feature** | **Description** | **User Story** |
|---|---|---|---|
| **Parents App** | View the pickup person list | Approved and pending persons, statuses, results. | US-001 · BBA-181 |
| **Parents App** | Send a request to add a pickup person | From Requests or the child profile; photo, full name, relationship, NRIC/FIN, phone, consent to terms. | US-002 · BBA-181 |
| **Parents App** | Revoke a pickup person | Removal with confirmation, effective immediately, centre notified. | US-003 · BBA-182 |
| **SMS web** | Approve / reject requests | In My Approvals and on the Relationship tab of the child profile: approve, reject with a reason, bulk approve. | US-004 · BBA-169 |
| **SMS web** | Add, edit and delete pickup persons on the parents' behalf | On the Relationship tab of the child profile: add pickup persons with Approved status, add photos later, edit, delete once a parent confirms. | US-005 · BBA-169 |
| **SMS web** | Relationship tab of the child profile | List of the child's relationships with their roles and approval statuses; a screen shared by all relationships, with no history. | US-006 · BBA-169 |

# 6. Functional Requirements by User Story

## 6.1 BBA-181: US-001 - Parents App: View the pickup person list

### User Story

As a parent, I want to see who can pick up my child and which requests are pending.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-001 | The system shall display the child's approved and pending pickup persons, with their statuses, in two places: Requests and the child's Profile. |
| FR-002 | The system shall display the request result: Approved, or Rejected with the reason. |
| FR-003 | The system shall display pickup requests in the parent's request list, filterable by the Pickup type. |

### Functional Flow - Main

1\. The parent opens the child's Profile › Authorised pickup. The system displays Approved and Pending pickup persons with photo, full name, relationship and status (FR-001, BR-001).
2\. The parent opens a request. The system displays the status, decision maker, time and, if rejected, the reason (FR-002).

### Functional Flow - Alternative

1\. From Requests. The parent opens Requests and filters by the Pickup type; the system lists pickup persons and pickup requests with the statuses Pending, Approved, Rejected (FR-001, FR-003).

### Functional Flow - Exceptions

1\. The child has no pickup person. The system displays an empty list and the add pickup person function (US-002).

### Business Rules

| BR ID | Rule |
|---|---|
| BR-001 | Pickup person statuses: Pending (awaiting the centre's decision), Approved, Rejected, Removed. The Parents App displays Approved and Pending; Rejected and Removed persons are suggested when re-adding. Parents only see children they are authorised for. The list includes pickup persons added by the centre on SMS web (US-005). |

### UI References

| Screen ID / Version | Reference / Link |
|---|---|
| BBA-181: UI-US-001-01 - Authorised pickup (Parents App) |  |

### UI Components / Field Specification

| Field / Component | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Pickup person list | Card list | — | Approved and Pending | FR-001, BR-001 | Shown in Requests and the child's Profile. Photo, full name, relationship, status. |
| Request details | Detail screen | — | — | FR-002 | Status, decision maker, time, rejection reason. |
| Request type filter | Select | — | All | FR-003 | Leave, Pickup. |

### Data and Audit

| ID | Requirement |
|---|---|
| DATA-001 | Read the child's pickup persons: photo, full name, relationship, ID number (masked), phone, status, decision maker, time, rejection reason. |

### Acceptance Criteria

| AC ID | Given | When | Then | Related Rules |
|---|---|---|---|---|
| AC-001 | Child Emma has Mrs Lim Approved, Mr Tan Pending, Ms Ng Removed. | The parent opens Emma's Authorised pickup. | The list shows Mrs Lim (Approved) and Mr Tan (Pending); Ms Ng is not shown. | FR-001, BR-001, DATA-001 |
| AC-002 | Mr Tan's request was rejected with the reason "Face not clear in photo". | The parent opens the request. | The Rejected status, reason, decision maker and time are displayed. | FR-002 |
| AC-003 | The parent has one leave request and one pickup request. | Filter Requests by Pickup. | Only the pickup request is displayed. | FR-003 |

## 6.2 BBA-181: US-002 - Parents App: Send a request to add a pickup person

### User Story

As a parent, I want to add a person who can pick up my child, with a photo and ID, so that the centre approves and that person can pick up my child.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-004 | The system shall allow parents to add a pickup person from Requests and from the child profile. |
| FR-005 | The system shall allow parents to enter the photo, full name, relationship, ID number, phone number and tick consent to the terms, then send the request. |
| FR-006 | The system shall save the request with Pending status and notify the Centre Director and School Admin. |
| FR-007 | The system shall suggest persons who were removed or rejected so they can be resent as a new request. |

### Functional Flow - Main

1\. The parent chooses to add a pickup person from Requests and selects a child, or from the child profile (the child is preselected) (FR-004, BR-002).
2\. The parent takes or selects a photo, enters the full name, relationship, ID number, phone number and ticks consent to the terms (FR-005, BR-003, BR-005).
3\. The parent sends. The system validates the data, saves the Pending request, displays it in the list and sends an in-app (web) notification to the Centre Director and School Admin of the centre (FR-006, BR-006, BR-008, VAL-001).

### Functional Flow - Alternative

1\. Re-add a previous person. The parent selects a person who was removed or rejected from the suggestion list; the system prefills the information; the parent edits it if needed and sends it as a new request (FR-007, BR-007).
2\. Same pickup person for several children. A parent with two children wants Mrs Lim to pick up both. The parent sends one request for the first child, then another request for the second child (BR-002).

### Functional Flow - Exceptions

1\. A required field is missing, the terms are not ticked, or the person is already in the child's pickup person list. The system does not send and shows an error at the field (VAL-001).

### Business Rules

| BR ID | Rule |
|---|---|
| BR-002 | Each pickup request is linked to one child. A parent with several children sharing one pickup person must send a separate request for each child. When adding from the child profile, that child is preselected; when adding from Requests, the parent selects one child. |
| BR-003 | Pickup person information: photo, full name, relationship, NRIC/FIN number (Singapore) or MyKad (Malaysia), phone number. The parent ticks consent to the terms; no signature. The ID number is stored in full and displayed masked to the last 4 characters. |
| BR-004 | A pickup person added by a parent on the Parents App always has the relationship type Authorised pickup; the parent does not choose the type and only selects a relationship from the Authorised pickup list: Grandparent, Sibling, Uncle, Aunt, Cousin, Helper, Others. |
| BR-005 | No limit on the number of pickup persons. An authorisation has no validity dates and lasts until removed. There is no one-time pickup person. |
| BR-006 | Each new pickup person sent by a parent requires approval by the Centre Director or School Admin. Pending persons do not appear in the list teachers use or in the selection list at check-out. |
| BR-007 | A person who was removed or rejected can be re-added with a new request. |
| BR-008 | A child cannot have two Pending or Approved pickup persons with the same ID number. The rule applies to both the Parents App and SMS web. |

### Validation Rules

| VAL ID | Condition | System Response |
|---|---|---|
| VAL-001 | No child selected; missing photo, full name, relationship, ID number or phone number; ID number or phone number in the wrong format; terms not ticked; ID number duplicates a Pending or Approved pickup person of the child (BR-008). | Not sent. Show an error under the field to fix; for a duplicate ID number, show "This person is already in the child's pickup person list." |

### UI References

| Screen ID / Version | Reference / Link |
|---|---|
| BBA-181: UI-US-002-01 - Add pickup person (Parents App) |  |

### UI Components / Field Specification

| Field / Component | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Add pickup person | Button on Requests and on child profile › Authorised pickup | — | — | FR-004 | Opens the add pickup person form. |
| Child | Single select | Yes | The child being viewed when opened from the child profile; empty when opened from Requests | BR-002, VAL-001 | Only children the parent is authorised for. |
| Photo | Take / select photo | Yes | Empty | VAL-001 | Face photo of the pickup person. |
| Full name | Text | Yes | Empty | VAL-001 | — |
| Relationship | Select | Yes | — | VAL-001, BR-004 | Authorised pickup list; the relationship type is not shown and the system assigns Authorised pickup. |
| ID number | Text | Yes | Empty | VAL-001, BR-003, BR-008 | NRIC/FIN (SG), MyKad (MY). |
| Phone number | Phone | Yes | Empty | VAL-001 | — |
| Consent to terms | Checkbox | Yes | Unticked | VAL-001 | Shows the terms; the parent ticks to consent. |
| Removed / rejected persons | Suggestion list | — | — | FR-007 | Select to prefill. |
| Send | Button | — | — | VAL-001 | Saves as Pending. |

### Data and Audit

| ID | Requirement |
|---|---|
| DATA-002 | Store the request: child, sending parent, photo, full name, relationship type Authorised pickup, relationship, ID type and number (in full), phone number, consent to terms, time sent, Pending status, original request if re-added, source Parents App. |

### Acceptance Criteria

| AC ID | Given | When | Then | Related Rules |
|---|---|---|---|---|
| AC-004 | Emma's parent, Singapore centre. | Enters the photo, full name, relationship, NRIC, phone, ticks the terms and sends. | A Pending request is displayed in the list; the Centre Director and School Admin receive an in-app notification on web. | FR-005, FR-006, BR-003, DATA-002 |
| AC-005 | Emma's parent opens the add pickup person form. | Selects a relationship and sends the request. | The relationship list only contains Grandparent, Sibling, Uncle, Aunt, Cousin, Helper, Others; the request is stored with the relationship type Authorised pickup. | BR-004, DATA-002 |
| AC-006 | As AC-004. | Sends without ticking the terms. | Not sent; an error is shown under the terms checkbox. | VAL-001 |
| AC-007 | Emma already has 5 Approved persons. | Sends a 6th person. | The request is accepted; there is no limit on the number of persons. | BR-005 |
| AC-008 | Mr Tan was rejected. | Selects Mr Tan from the suggestion list and resends. | A new Pending request is created; the old request keeps the Rejected status. | FR-007, BR-007 |
| AC-009 | Mr Tan is Pending. | A teacher opens Emma's pickup person list. | Mr Tan is not in the list. | BR-006 |
| AC-010 | The parent is viewing Emma's profile. | Selects Add pickup person. | The form opens with Child set to Emma. | FR-004, BR-002 |
| AC-011 | The parent has two children, Emma and Liam. | From Requests, adds Mrs Lim, selects Emma and sends. | Only Emma has a Pending request for Mrs Lim; Liam's pickup person list does not include Mrs Lim. For Mrs Lim to pick up Liam, the parent sends another request for Liam. | FR-004, BR-002 |
| AC-012 | Mrs Lim (NRIC S1234567A) is Approved for Emma. | The parent sends a new request for Emma with NRIC S1234567A. | Not sent; "This person is already in the child's pickup person list." is shown. | BR-008, VAL-001 |

## 6.3 BBA-182: US-003 - Parents App: Revoke a pickup person

### User Story

As a parent, I want to remove a person from the pickup list immediately.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-008 | The system shall allow parents to remove a pickup person after confirmation. |
| FR-009 | The system shall remove that person from the list used at check-out immediately and notify the Centre Director and School Admin. |

### Functional Flow - Main

1\. The parent opens Authorised pickup, selects a pickup person and chooses remove (FR-008).
2\. The system asks for confirmation. The parent confirms (FR-008).
3\. The system changes the pickup person to Removed, removes them from the teacher list and the check-out selection list immediately, and sends an in-app (web) notification to the Centre Director and School Admin (FR-009, BR-009).

### Functional Flow - Alternative

1\. Remove a Pending request. The parent removes a Pending person; the system changes the request to Removed and the centre no longer sees the request awaiting approval (FR-008, BR-009).

### Functional Flow - Exceptions

1\. The parent cancels at the confirmation step. The system makes no change.

### Business Rules

| BR ID | Rule |
|---|---|
| BR-009 | Parents can remove a pickup person at any time, without approval, effective immediately; the centre is notified. A removed person can be re-added with a new request (BR-007). Parents can also remove pickup persons added by the centre on SMS web. |

### UI References

| Screen ID / Version | Reference / Link |
|---|---|
| BBA-182: UI-US-003-01 - Remove pickup person (Parents App) |  |

### UI Components / Field Specification

| Field / Component | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Remove pickup person | Button | — | Shown for Approved and Pending | FR-008 | Opens the confirmation dialog. |
| Confirmation dialog | Dialog | — | — | FR-008 | Confirm / Cancel. |

### Data and Audit

| ID | Requirement |
|---|---|
| DATA-003 | Store the Removed status, the removing parent and the time. Record history per DATA-006. |

### Acceptance Criteria

| AC ID | Given | When | Then | Related Rules |
|---|---|---|---|---|
| AC-013 | Mrs Lim is Approved for Emma. | The parent removes Mrs Lim and confirms. | Mrs Lim leaves the list immediately; Mrs Lim cannot be selected at check-out; the Centre Director and School Admin receive a notification. | FR-008, FR-009, BR-009, DATA-003 |
| AC-014 | As AC-013. | The parent selects Cancel in the confirmation dialog. | Mrs Lim remains Approved. | FR-008 |
| AC-015 | Mr Tan is Pending. | The parent removes Mr Tan. | The request changes to Removed and is no longer in the centre's list awaiting approval. | FR-008, BR-009 |

## 6.4 BBA-169: US-004 - SMS web: Approve or reject pickup requests

### User Story

As a Centre Director or School Admin, I want to view pickup requests in My Approvals or per child and approve or reject them with a reason, so that only verified persons can pick up children.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-010 | The system shall display Pending pickup requests in My Approvals and on the Relationship tab of the child profile, with photo, full name, relationship, ID, phone, child and sending parent. |
| FR-011 | The system shall allow approving a single request, rejecting with a mandatory reason, and bulk approving several Pending requests. |
| FR-012 | The system shall notify the parent (push + in-app) when a request is approved or rejected. |

### Functional Flow - Main

1\. The Centre Director opens the new request notification or opens My Approvals. The system lists Pending pickup requests for children of centres within the user's scope (FR-010, BR-010).
2\. The Centre Director opens a request and views the photo, full name, relationship, ID, phone, child and sending parent (FR-010).
3\. The Centre Director selects Approve. The system changes the pickup person to Approved, adds them to the check-out list and the teacher list, and notifies the parent (FR-011, FR-012, BR-011).

### Functional Flow - Alternative

1\. Approve per child. The Centre Director opens child profile › Relationship. The tab shows the child's relationships, including pickup persons and Pending requests; the Centre Director approves or rejects requests here as in My Approvals (FR-010, FR-011, BR-013).
2\. Reject. The Centre Director selects Reject and enters a reason. The system changes the status to Rejected and notifies the parent with the reason (FR-011, FR-012, BR-012).
3\. Bulk approve. The Centre Director selects several Pending requests and Approve. The system approves each request and notifies each parent (FR-011, BR-011).

### Functional Flow - Exceptions

1\. Reject without a reason, or the request is no longer Pending (the parent removed it, someone else decided). The system does not save and shows an error (VAL-002).

### Business Rules

| BR ID | Rule |
|---|---|
| BR-010 | The Centre Director and School Admin of the centre receive an in-app (web) notification when a parent adds a pickup person. My Approvals only includes requests for children of centres within the user's scope, sorted oldest first. |
| BR-011 | The Centre Director or School Admin of the centre approves. Once approved, the pickup person can pick up immediately. |
| BR-012 | Rejection requires a reason. The parent can re-add with a new request. |
| BR-013 | Approval and rejection are done in My Approvals or on the Relationship tab of the child profile; a decision in one place updates the other immediately. SMS web has no separate pickup person list screen. |

### Validation Rules

| VAL ID | Condition | System Response |
|---|---|---|
| VAL-002 | Reject without a reason; the request is no longer Pending when saving; the user has no approval permission at the child's centre. | Not saved. Show an error; if the request is no longer Pending, reload the current status. |

### UI References

| Screen ID / Version | Reference / Link |
|---|---|
| BBA-169: UI-US-004-01 - My Approvals – pickup requests (SMS web) | No prototype yet. |
| BBA-169: UI-US-004-02 - Child profile › Relationship – approve pickup requests (SMS web) | No prototype yet. |

### UI Components / Field Specification

| Field / Component | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Pickup requests | List in My Approvals and on the Relationship tab | — | Pending; oldest first | FR-010, BR-010 | Child, photo, full name, relationship, phone, sending parent, time sent. |
| Approve | Button | — | Pending only | BR-011 | Approves one request. |
| Reject | Button + reason | Reason required | Pending only | VAL-002, BR-012 | — |
| Bulk approve | Multi-select + button | — | Only Pending can be selected | FR-011 | Approves several requests. |

### Data and Audit

| ID | Requirement |
|---|---|
| DATA-004 | Store the decision: new status, decision maker, time, rejection reason. Record the notifications sent. |

### Acceptance Criteria

| AC ID | Given | When | Then | Related Rules |
|---|---|---|---|---|
| AC-016 | Mrs Lim is a Pending request for Emma. | The School Admin selects Approve. | Mrs Lim changes to Approved; teachers see Mrs Lim with her photo in the pickup person list; the parent receives push and in-app notifications. | FR-011, FR-012, BR-011, DATA-004 |
| AC-017 | Mr Tan is Pending. | The Centre Director selects Reject without entering a reason. | Not saved; an error asks for a reason. | VAL-002, BR-012 |
| AC-018 | Mr Tan is Pending. | The Centre Director rejects with the reason "Face not clear in photo". | Mr Tan changes to Rejected; the parent receives a notification with the reason. | FR-011, FR-012, BR-012 |
| AC-019 | There are 3 Pending requests at centre A. | Select all 3 and Bulk approve. | All 3 change to Approved; each parent receives a notification. | FR-011 |
| AC-020 | The list has requests sent on 01/1, 03/1, 02/1. | Open My Approvals. | Order is 01/1, 02/1, 03/1. | FR-010, BR-010 |
| AC-021 | The parent removes Mr Tan's request while the Centre Director has it open. | The Centre Director selects Approve. | Not saved; the current status (Removed) is displayed. | VAL-002 |
| AC-022 | A parent adds a pickup person at centre A. | The system processes the request. | The Centre Director and School Admin of centre A receive an in-app notification; users of centre B do not see the request. | BR-010 |
| AC-023 | Emma has a Pending request for Mr Tan. | The Centre Director opens Emma's profile › Relationship and selects Approve for Mr Tan. | Mr Tan changes to Approved; the request is no longer in My Approvals; the parent receives a notification. | FR-010, FR-011, BR-013 |

## 6.5 BBA-169: US-005 - SMS web: Add, edit and delete pickup persons on the parents' behalf on the Relationship tab

### User Story

As a Centre Director or School Admin, I want to add, edit and delete pickup persons on the Relationship tab of the child profile on the parents' behalf when parents cannot do it themselves in the Parents App and call the centre, so that the child's pickup person list is always correct.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-013 | The system shall allow adding, editing and deleting pickup persons on the Relationship tab of the child profile. |
| FR-014 | ==The system shall allow adding a pickup person for one child: select an existing Contact from the Contact list or create a new Contact (full name, ID number, phone number, photo), then select the relationship type and relationship.== |
| FR-015 | The system shall allow editing pickup person information, including adding a photo. |
| FR-016 | The system shall send the request to delete a pickup person to the parent in the Parents App, allow the parent to confirm or reject it, and delete only when the parent confirms. |

### Functional Flow - Main

1\. The Centre Director opens child profile › Relationship and selects Add pickup person (FR-014, FR-013).
2\. The child being viewed is preselected; ==the Centre Director selects an existing Contact from the Contact list or creates a new Contact (enters the full name, ID number and phone number; uploads a photo if available), then selects the relationship type and relationship (FR-014, BR-014, BR-016, BR-017, BR-019).==
3\. The Centre Director saves. The system validates the data, saves the pickup person with Approved status, adds them to the list teachers use and the check-out selection list, and records history with source SMS web (FR-014, BR-014, BR-015, BR-008, VAL-003).

### Functional Flow - Alternative

1\. Add a photo later. The Centre Director opens a pickup person without a photo, selects Edit, uploads a photo and saves. The system stores the photo and records history (FR-015, BR-016, BR-018).
2\. Edit information. The Centre Director selects Edit on a Pending or Approved pickup person, changes the information and saves. The status stays the same; history records the old and new values (FR-015, BR-014, BR-018).
3\. Delete. The Centre Director selects Delete on a Pending or Approved pickup person and confirms. The system records the deletion request, sends a notification to the parent and shows a label awaiting parent confirmation; the pickup person keeps the current status until the parent decides. If the parent confirms, the pickup person changes to Removed and leaves the teacher list and the check-out selection list immediately; if the parent rejects, the pickup person stays unchanged (FR-016, BR-014, BR-020).

### Functional Flow - Exceptions

1\. A required field is missing, the format is wrong, the ID number duplicates a pickup person of the child, or the user has no permission at the child's centre. The system does not save and shows an error at the field (VAL-003).
2\. The Centre Director cancels in the delete confirmation dialog. The system makes no change.

### Business Rules

| BR ID | Rule |
|---|---|
| BR-014 | The Centre Director and School Admin of the centre add, edit and delete pickup persons on the parents' behalf when parents cannot do it themselves in the Parents App. Every action is recorded in history: action, performed by, time, source SMS web; edits also record the old and new values. |
| BR-015 | A pickup person added by the Centre Director or School Admin is Approved immediately, without the approval step, and appears in the list teachers use and the check-out selection list (BR-021). Consent to the terms is not required. |
| BR-016 | Adding on SMS web requires the child, relationship type, relationship, full name, ID number and phone number. The photo is optional; users add the photo later with the edit function. A pickup person without a photo shows the label "No photo" in the pickup person list and on the teacher's pickup screen. |
| BR-017 | The relationship type when adding on SMS web is Parent/guardian or Authorised pickup. The relationship is selected by type: - Parent/guardian has Mother, Father, Legal Guardian, MSF Foster Parent, Head, Children Home, Any Other Caregiver; - Authorised pickup has Grandparent, Sibling, Uncle, Aunt, Cousin, Helper, Others. Parent/guardian also has a Role group (Primary contact, Emergency contact, Billing contact, Pickup); several roles can be selected, Emergency contact and Pickup are selected by default; a Parent/guardian can pick up the child when they have the Pickup role. Authorised pickup has no Role. |
| BR-018 | Editing does not change the pickup person's status. A deleted person can be re-added with a new add action. |
| BR-019 | ==A pickup person is a Contact, linked to the child by a Parent/guardian or Authorised pickup Relationship. When adding on SMS web, the user selects an existing Contact from the Contact list or creates a new Contact; a new Contact is checked for duplicates per CRUD Contact.== |
| BR-020 | Deleting a pickup person on SMS web by the Centre Director or School Admin requires parent confirmation in the Parents App. Until confirmed, the pickup person keeps the current status; an Approved person can still be selected at check-out. If the parent confirms, the pickup person changes to Removed; if the parent rejects, the pickup person stays unchanged. The Centre Director and School Admin are notified of the result. |

### Validation Rules

| VAL ID | Condition | System Response |
|---|---|---|
| VAL-003 | Missing relationship type, relationship, full name, ID number or phone number; ID number or phone number in the wrong format; ID number duplicates a Pending or Approved pickup person of the child (BR-008); the user has no permission at the child's centre. | Not saved. Show an error under the field to fix; for a duplicate ID number, show "This person is already in the child's pickup person list." |

### UI References

| Screen ID / Version | Reference / Link |
|---|---|
| BBA-169: UI-US-005-02 - Child profile › Relationship – add / edit / delete pickup persons (SMS web) |  |

### UI Components / Field Specification

| Field / Component | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Add pickup person | Button | — | — | FR-014 | Opens the add pickup person form. |
| Child | Display | Yes | The child being viewed | — | The child of the open profile. |
| Contact | ==Select / Create new== | ==Yes== | ==Empty== | ==BR-019== | ==Select an existing Contact from the Contact list, or select Create new Contact to enter the photo, full name, ID number and phone number.== |
| Relationship type | Select | Yes | Empty | VAL-003, BR-017 | Parent/guardian or Authorised pickup; changing the type changes the Relationship list. |
| Photo | Upload photo | No | Empty | BR-016 | Face photo of the pickup person; if left empty, the label "No photo" is shown. |
| Full name | Text | Yes | Empty | VAL-003 | — |
| Relationship | Select | Yes | — | VAL-003, BR-017 | List for the selected relationship type. |
| Role | Checkbox group | No | Emergency contact, Pickup | BR-017 | Only shown when the relationship type is Parent/guardian: Primary contact, Emergency contact, Billing contact, Pickup. |
| ID number | Text | Yes | Empty | VAL-003, BR-003, BR-008 | NRIC/FIN (SG), MyKad (MY). |
| Phone number | Phone | Yes | Empty | VAL-003 | — |
| Save | Button | — | — | BR-015, VAL-003 | New: saves as Approved. Edit: keeps the status. |
| Edit | Button | — | Shown for Pending and Approved | FR-015 | Opens the form with the current information. |
| Delete | Button + confirmation dialog | — | Shown for Pending and Approved without a pending deletion request | FR-016, BR-020 | "Are you sure you want to delete pickup person <name>? The pickup person is deleted only when the parent confirms." Delete / Cancel. |
| Deletion request from the centre (Parents App) | Label + Confirm / Reject buttons | — | Shown when the centre has a pending request to delete a pickup person | FR-016, BR-020 | Confirm: the pickup person changes to Removed. Reject: stays unchanged. |

### Data and Audit

| ID | Requirement |
|---|---|
| DATA-005 | Store pickup persons added on SMS web: child, ==Contact (existing or newly created)==, photo if any, relationship type, relationship, role (for Parent/guardian), full name, ID type and number (in full), phone number, Approved status, source SMS web, created by, time. Record history for each add, edit (old and new values), deletion request sent and the parent's confirmation result per DATA-006. |

### Acceptance Criteria

| AC ID | Given | When | Then | Related Rules |
|---|---|---|---|---|
| AC-024 | Emma's parent calls the centre to ask for Mrs Lim to be added. | The Centre Director adds Mrs Lim for Emma with relationship type Authorised pickup, relationship Grandparent, photo, full name, NRIC and phone and saves. | Mrs Lim has Approved status; teachers see Mrs Lim in the pickup person list; the parent sees Mrs Lim as Approved in the Parents App; history records the add action, source SMS web, performed by and time. | FR-014, BR-014, BR-015, DATA-005 |
| AC-025 | As AC-024 but there is no photo of Mrs Lim yet. | The Centre Director leaves Photo empty and saves; the next day opens Edit, uploads a photo and saves. | First time: Mrs Lim is saved as Approved with the label "No photo". Second time: the photo is displayed and the label disappears; history records the edit. | FR-015, BR-016, BR-018 |
| AC-026 | The Centre Director is adding a pickup person for Emma. | Leaves Phone number empty and saves. | Not saved; an error is shown under Phone number. | VAL-003 |
| AC-027 | The Centre Director is adding a pickup person for Emma. | Selects the relationship type Parent/guardian, then changes it to Authorised pickup. | With Parent/guardian: the Relationship list has Mother, Father, Legal Guardian, MSF Foster Parent, Head, Children Home, Any Other Caregiver; the Role group is shown with Emergency contact and Pickup preselected. With Authorised pickup: the list has Grandparent, Sibling, Uncle, Aunt, Cousin, Helper, Others; there is no Role group. | FR-014, BR-017 |
| AC-028 | Mrs Lim is Approved, phone number 91234567. | The School Admin changes the phone number to 98765432 and saves. | Mrs Lim remains Approved with the new number; the system stores the old value 91234567, the new value 98765432, the editor and the time. | FR-015, BR-014, BR-018 |
| AC-029 | Mrs Lim is Approved for Emma. | The Centre Director selects delete for Mrs Lim and confirms. | Mrs Lim remains Approved with the label awaiting parent confirmation of deletion and can still be selected at check-out; the parent receives the deletion request notification; history records the deletion request. | FR-016, BR-020, DATA-005 |
| AC-030 | Mrs Lim (NRIC S1234567A) is Approved for Emma. | The Centre Director adds a new pickup person for Emma with NRIC S1234567A. | Not saved; "This person is already in the child's pickup person list." is shown. | BR-008, VAL-003 |
| AC-031 | The Centre Director opens Emma's profile › Relationship. | Selects Add pickup person, enters all information and saves. | Child Emma is preselected; the pickup person is saved as Approved and shown on Emma's Relationship tab. | FR-013, BR-015 |
| AC-032 | The Centre Director sent a request to delete Mrs Lim (Approved) for Emma. | The parent opens the notification and selects Confirm. | Mrs Lim changes to Removed; Mrs Lim cannot be selected at check-out; the Centre Director and School Admin receive a notification. | FR-016, BR-020, DATA-005 |
| AC-033 | ==Mr Wong already has a Contact in the system.== | ==The Centre Director adds a pickup person for Emma, selects Mr Wong's Contact from the Contact list, selects relationship type Authorised pickup, relationship Uncle and saves.== | ==Mr Wong is an Approved pickup person for Emma; no new Contact is created.== | ==FR-014, BR-019== |
| AC-034 | As AC-032. | The parent selects Reject. | Mrs Lim remains Approved and can still be selected at check-out; the Centre Director and School Admin receive a notification that the parent rejected. | FR-016, BR-020 |

## 6.6 BBA-169: US-006 - SMS web: Relationship tab of the child profile

### User Story

As a Centre Director, I want to view all of the child's relationships with their roles and approval statuses on the Relationship tab of the child profile, so that I know who can pick up the child and can approve pending requests right away.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-017 | The system shall display on the Relationship tab of the child profile the list of the child's relationships, one row per relationship: full name, role (relationship to the child), approval status if any (Pending, Approved); pickup persons have a photo. Pending rows have Approve / Reject (US-004). |
| FR-018 | The system shall display approved pickup persons with photos on the teacher's pickup screen. |

### Functional Flow - Main

1\. The user opens child profile › Relationship. The system displays the child's relationships with full name, role and approval status; pickup persons have a photo (FR-017, BR-022).


### Functional Flow - Alternative

1\. There is a Pending pickup request. The Centre Director or School Admin selects Approve or Reject on that row (FR-017; US-004).

### Functional Flow - Exceptions

1\. The child has no pickup person. The Relationship tab has no pickup person row; other relationships are still shown (FR-017).

### Business Rules

| BR ID | Rule |
|---|---|
| BR-021 | Only Approved persons appear in the list teachers use; Pending and Removed are never shown to teachers. Check-out only selects persons from the Approved list. |
| BR-022 | The Relationship tab is a screen shared by all of the child's relationships; a pickup person is one type of relationship. The tab only shows the role and the approval status if any, and has no change history; the system still stores the history (DATA-006). |

### UI References

| Screen ID / Version | Reference / Link |
|---|---|
| BBA-169: UI-US-006-01 - Child profile › Relationship | Relationship tab on the child profile. No prototype yet. |

### UI Components / Field Specification

| Field / Component | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Relationship list | Table | — | All of the child's relationships | FR-017, BR-022 | Full name, role, approval status if any, pickup person photo, label awaiting parent confirmation of deletion; Pending rows have Approve / Reject. Teachers only see Approved pickup persons (BR-021). |

### Data and Audit

| ID | Requirement |
|---|---|
| DATA-006 | Record history for every action: add, edit, approve, reject, remove, deletion request, deletion confirmation or rejection; performed by, time, source (Parents App or SMS web), reason; old and new values for edits. |

### Acceptance Criteria

| AC ID | Given | When | Then | Related Rules |
|---|---|---|---|---|
| AC-035 | Emma has Mrs Lim Approved, Mr Tan Pending. | A teacher opens Emma's profile › Relationship. | Only Mrs Lim is shown, with her photo. | FR-017, BR-021 |
| AC-036 | Emma has her father (parent), Mrs Lim (pickup person, Approved), Mr Tan (pickup person, Pending). | The Centre Director opens Emma's profile › Relationship. | 3 rows with roles and approval statuses; Mr Tan's row has Approve / Reject; the tab has no change history. | FR-017, BR-022 |
| AC-037 | Emma has Mrs Lim Approved, Mr Tan Pending. | A teacher opens Emma's pickup screen at check-out. | Only Mrs Lim is shown with her photo and can be selected. | FR-018, BR-021 |

# 7. Glossary

| Term | Definition in this FRS |
|---|---|
| Pickup person (Authorised pickup person) | A person authorised by the parent to pick up the child and approved by the centre. |
| Pending / Approved / Rejected / Removed | Awaiting approval / Approved / Rejected / Removed. |
| Bulk approve | Approving several Pending requests in one action. |
| NRIC/FIN, MyKad | Singapore and Malaysia identity documents; displayed masked to the last 4 characters. |
| Contact | ==A contact person in the system holding shared personal information; a pickup person is a Contact linked to the child by a Relationship.== |
| Add on the parents' behalf | The Centre Director or School Admin adds, edits and deletes pickup persons on SMS web when parents cannot do it themselves in the Parents App (BR-014). |
| Source | Where the pickup person was created: Parents App or SMS web; recorded in history. |
| My Approvals | Approval screen on SMS web; Pending pickup requests are approved or rejected here. |
| Relationship tab | Tab on the child profile shared by all of the child's relationships (including pickup persons): shows roles and approval statuses; allows approving requests and adding, editing and deleting pickup persons; has no history. |
| Deletion request | A request the Centre Director or School Admin creates when deleting a pickup person on SMS web; takes effect only when the parent confirms (BR-020). |

# 8. Appendix

## 8.1 Notifications

| **Notification** | **Recipient** | **Channel** | **When** |
|---|---|---|---|
| **New pickup request** | Centre Director, School Admin | In-app (web) | A parent adds a pickup person |
| **Pickup request result** | Parent who sent the request | Push + in-app | The request is approved or rejected |
| **Pickup person removed** | Centre Director, School Admin | In-app (web) | A parent removes a pickup person |
| **Pickup removal request** | The child's parents | Push + in-app | The Centre Director / School Admin deletes a pickup person on SMS web |
| **Pickup removal result** | Centre Director, School Admin | In-app (web) | A parent confirms or rejects the deletion request |

## 8.2 Status transitions

| From | Action | To |
|---|---|---|
| — | Parent sends a request | Pending |
| — | Centre Director / School Admin adds on SMS web | Approved |
| Pending | Centre Director / School Admin approves | Approved |
| Pending | Centre Director / School Admin rejects with a reason | Rejected |
| Pending, Approved | Parent removes | Removed |
| Pending, Approved | Centre Director / School Admin deletes on SMS web, parent confirms | Removed |
| Pending, Approved | Centre Director / School Admin deletes on SMS web, parent rejects or has not confirmed | Unchanged |
| Pending, Approved | Centre Director / School Admin edits on SMS web | Unchanged |
| Rejected, Removed | Parent resends | New Pending request |
