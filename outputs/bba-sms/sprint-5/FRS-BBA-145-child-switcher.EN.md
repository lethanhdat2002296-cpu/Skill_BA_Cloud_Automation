# Functional Requirements Specification — Child Switcher

Project: Busy Bees Asia SMS     Module: Parents App — Account & Home     Feature: BBA-145 Child switcher

Document code: FRS-4.1.1.01_Child_Switcher     Sprint: 5     Version: 0.2     Status: DRAFT PENDING CONFIRMATION     Date: 03 Dec 2026

Author: Business Analysis     Reviewer: HaiNguyen     Approver: BBA

## 1. Document control

| Version | Date | Author | Summary of changes | Approved by |
|---|---|---|---|---|
| 0.1 | 26 Nov 2026 | Business Analysis | Initial draft | HaiNguyen |

Readiness: Draft with user stories, functional requirements, business rules, validation rules, data requirements and acceptance criteria.

## 2. Purpose and background

On the Parents App, a parent taps a child's card to see that child's information, even when the children study at different Centres, Brands or countries. After each switch, every screen loads the latest information for the child just selected. The app remembers the last child selected and shows that child when the parent opens the app again (Scope BBA-145, SRS PAR 1.2).

The list only shows children who are linked to the parent's account on the SMS and who the account has been given permission to view (Scope BA).

## 3. Scope and phase boundaries

| In scope | Out of scope |
|---|---|
| View the list of eligible children. Tap a card to switch to another child and load that child's latest information on every screen. The app remembers the last-viewed child. When the parent returns to the app running in the background, the parent keeps seeing the same child on the same screen. | View a child's profile and classes (HISUINTERN-544). Manage viewing permission and parent–child relationships on the SMS (Children & Families). Login and account activation. The content of each screen (Home, Attendance, Routines and Fees). Automatically switching child when a notification for another child is opened. |

## 4. Actors, roles and access

| Actor | Scope | Permissions / Responsibilities |
|---|---|---|
| Parent (Guardian) | Children linked to the account and permitted to be viewed (BR-001). | View the list and tap the card of the child to view. |
| System | Child information, parent links and viewing permissions on the SMS. | Show eligible children, load the selected child's information and remember the last selection. |

## 5. Feature overview and breakdown

| Module | Feature | Description | User Story |
|---|---|---|---|
| Account & Home | List of children | Shows eligible children, including children at different Centres, Brands or countries. | BBA-145: US-001 |
| Account & Home | Switch to another child | When the parent selects another child, the screens load the latest information of the child just selected. | BBA-145: US-002 |
| Account & Home | Remember the last-viewed child | Shows the last-viewed child when the app is reopened. Keeps the current screen when returning to the app running in the background. | BBA-145: US-003 |

## 6. Functional requirements by user story

### 6.1 BBA-145: US-001 - View the list of children

#### User Story

As a parent with more than one child at Busy Bees, I want to see the list of my children so that I can choose which child to follow.

#### Functional Requirements

| FR ID | Functional requirement |
|---|---|
| FR-001 | The system shows each child who meets BR-001 on a separate card. The parent taps the card to see that child's information. |

#### Functional Flow - Main

1. The parent opens the list of children (FR-001).
2. The system shows a card for each eligible child, including children at different Centres, Brands or countries (FR-001, BR-001, BR-002).

#### Functional Flow - Exception

1. If the account has no eligible child, the system says there is no child to follow yet (BR-001).
2. If the list cannot be loaded, the system shows an error and lets the parent try again (FR-001).

#### Business Rules

| BR ID | Rule |
|---|---|
| BR-001 | The list only shows children who meet both conditions below.<br>1. The child is linked to the parent's account on the SMS (SRS PAR BR-PAR-002).<br>2. The parent has permission to view the child's information. Permission is given separately for each child (Scope BA). |
| BR-002 | With one account, the parent logs in once to see all eligible children under BR-001, even when the children study at different Centres, Brands or countries. The system does not show the name, photo or information of any child who is not the parent's child (SRS PAR BR-PAR-002, BR-PAR-003). |

#### UI Reference

*Note: The current UX/UI is for reference only and has not been finalised.*

| Screen code / Version | Reference / Link |
|---|---|
| BBA-145: UI-US-001 - List of children to switch between | https://bba-parents.lovable.app/children |

#### UI Components / Field Specification

| Field / Control | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Child card | List | — | Only children who meet BR-001 are shown | FR-001;BR-001;BR-002 | Shows the child's name, Brand, Centre, class and country. Example: Emma Tan, Small Wonder Preschool, Tampines Centre, Nursery 2 class, Singapore. |
| Viewing label | Label | — | On the card of the child being viewed | FR-001 | Marks the child being viewed. When the parent selects another child, the label moves to the card of the child just selected. |

#### Data and Audit

| ID | Requirement |
|---|---|
| DATA-001 | The system gets child information, parent links and viewing permissions from the SMS. Viewing the list does not update any data on the SMS. |

#### Acceptance Criteria

| AC ID | Given | When (Khi) | Then | Linked Rule |
|---|---|---|---|---|
| AC-001 | Emma studies at Small Wonder Tampines (Singapore) and Sophia studies at Brighton Montessori Mont Kiara (Malaysia). Both children meet BR-001 for Sarah's account. | Sarah opens the list of children. | The list shows the cards of Emma and Sophia, with name, Brand, Centre, class and country. | FR-001;BR-002;DATA-001 |
| AC-002 | Sarah's account is linked to Emma and Sophia. Sarah has permission to view Sophia only. | Sarah opens the list of children. | The list shows Sophia only. | BR-001 |
| AC-003 | Noah is not linked to Sarah. | Sarah opens the list of children. | The list does not show Noah. | BR-001;BR-002 |
| AC-004 | Sarah's account has no child who meets BR-001. | Sarah opens the list of children. | The system says there is no child to follow yet. | BR-001 |

#### Dependencies

Parent–child relationship and viewing permission (Children & Families on the SMS).

### 6.2 BBA-145: US-002 - Switch to another child

#### User Story

As a parent, I want to tap another child's card to switch to the latest information of that child.

#### Functional Requirements

| FR ID | Functional requirement |
|---|---|
| FR-002 | The parent can tap a card in the list to switch to the child on that card (Scope BBA-145, SRS PAR 1.2). |
| FR-003 | When the parent selects another child, every screen reloads the latest information of the child just selected (Scope BBA-145, SRS PAR BR-PAR-004, Scope BA). |

#### Functional Flow - Main

1. While viewing child A, the parent opens the list and taps child B's card (FR-002).
2. The system moves the Viewing label to child B's card and loads child B's latest information (FR-003, BR-003).
3. Every screen, such as Home, Attendance, Routines and Fees, shows child B's information (FR-003, BR-003).

#### Functional Flow - Alternative

1. If the parent taps the card of the child already being viewed, the app keeps the same child and the current screen (FR-002).
2. If the list has only one child, the app shows that child's information (FR-002).

#### Functional Flow - Exception

1. If child B's information cannot be loaded, the app shows an error and lets the parent try again. Child A's information must not be shown under child B's name (BR-003).
2. If the parent opens the information of a child who does not meet BR-001, the app follows VAL-001.

#### Business Rules

| BR ID | Rule |
|---|---|
| BR-003 | From the moment the parent selects a new child, the screens no longer show the previous child's information, even while loading (SRS PAR BR-PAR-004). |

#### Validation Rules

| VAL ID | Condition | System response |
|---|---|---|
| VAL-001 | The parent opens the information of a child who does not meet BR-001. | The app hides the child's information, shows “This information is not available.” and takes the parent back to the list of children. |

#### UI Reference

*Note: The current UX/UI is for reference only and has not been finalised.*

| Screen code / Version | Reference / Link |
|---|---|
| BBA-145: UI-US-002 - Switch to another child | https://bba-parents.lovable.app/children |

#### UI Components / Field Specification

| Field / Control | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Child card | Action | — | — | FR-002 | Tap to see the information of the child on the card. |
| Loading state | Display | — | Hidden | FR-003;BR-003 | Shown while the information of the child just selected is loading. The previous child's information does not appear while loading. |
| Try again | Action | — | Hidden | FR-003 | Shown when the selected child's information cannot be loaded. |

#### Acceptance Criteria

| AC ID | Given | When (Khi) | Then | Linked Rule |
|---|---|---|---|---|
| AC-005 | Sarah is viewing Emma on the Attendance screen. | Sarah taps Sophia's card. | The Viewing label moves from Emma's card to Sophia's card. Attendance and the other screens show Sophia's latest information. Emma's information does not appear on those screens after the switch. | FR-002;FR-003;BR-003 |
| AC-006 | Sarah is viewing Emma. | Sarah taps Sophia's card, but the app cannot load Sophia's information. | The app shows an error and lets Sarah try again. Emma's information does not appear under Sophia's name. | FR-003;BR-003 |
| AC-007 | Sarah is viewing Emma. | Sarah taps Emma's card again. | The app keeps Emma and the current screen. | FR-002 |
| AC-008 | David has only one child, Lucas. | David opens the app. | The app shows Lucas's information as soon as David opens the app. | FR-002 |
| AC-009 | Sarah's permission to view Emma has been withdrawn. | Sarah opens Emma's information. | The app says “This information is not available.” and takes Sarah back to the list of children. | VAL-001;BR-001 |

#### Dependencies

US-001 and the screens that show information for each child on the Parents App.

### 6.3 BBA-145: US-003 - Remember the last-viewed child

#### User Story

As a parent, I want the app to remember the child I selected and keep the screen I was on when I come back from another app.

#### Functional Requirements

| FR ID | Functional requirement |
|---|---|
| FR-004 | The app remembers the last-viewed child and shows that child when the parent reopens the app. |
| FR-005 | When the parent returns to the Parents App running in the background, the app keeps the same child and the screen being viewed, and loads the latest information for that screen. |

#### Functional Flow - Main

1. The parent is viewing child B's Routines and switches to another app (FR-005).
2. The parent comes back to the Parents App (FR-005).
3. The app keeps child B's Routines screen and loads the latest information on that screen (FR-005, BR-004).

#### Functional Flow - Alternative

1. If the parent fully closes and reopens the app, the app shows the last-viewed child (FR-004, BR-004).
2. When the parent logs in for the first time, the app selects the first child in the list (BR-005).

#### Functional Flow - Exception

1. If the last-viewed child no longer meets BR-001, the app shows the first remaining child in the list and hides the previous child's information (BR-005).

#### Business Rules

| BR ID | Rule |
|---|---|
| BR-004 | The last-viewed child is the child the parent selected most recently. The app updates this each time the parent switches to another child (Scope BBA-145). |
| BR-005 | If there is no last-viewed child, or that child no longer meets BR-001, the app selects the first child in the list (Scope BA). |

#### UI Reference

*Note: The current UX/UI is for reference only and has not been finalised.*

| Screen code / Version | Reference / Link |
|---|---|
| BBA-145: UI-US-003 - Remember the last-viewed child | https://bba-parents.lovable.app/children |

#### Data and Audit

| ID | Requirement |
|---|---|
| DATA-002 | The app saves the parent's most recent selection. This does not update the child's profile on the SMS. |

#### Acceptance Criteria

| AC ID | Given | When (Khi) | Then | Linked Rule |
|---|---|---|---|---|
| AC-010 | Sarah is viewing Sophia's Routines. | Sarah switches to another app for 30 minutes, then returns to the Parents App. | The app is still on Sophia's Routines screen and shows the latest information. | FR-005;BR-004 |
| AC-011 | Sarah last viewed Sophia, then fully closes the app. | Sarah reopens the app. | The app shows Sophia's information. | FR-004;BR-004;DATA-002 |
| AC-012 | Sarah logs in for the first time. In the list, Emma comes before Sophia. | Sarah enters the app. | The app shows Emma's information. | BR-005 |
| AC-013 | Sarah last viewed Sophia, then her permission to view Sophia is withdrawn. | Sarah reopens the app. | The app shows Emma and hides Sophia's information. | BR-005;BR-001 |

#### Dependencies

US-001 and US-002.

## 7. Appendix

### Appendix A. Glossary

| Term | Definition in this FRS |
|---|---|
| Child card | Each card shows the child's name, Brand, Centre, class and country. The parent taps the card to see that child's information (Prototype). |
| Child being viewed | The child marked with the Viewing label. The screens show this child's information. |
| Last-viewed child | The child the parent selected most recently. The app uses this selection when it reopens. |
