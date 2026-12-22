**[FRS-S6-08] Communication and Media Sharing Settings**

Project: Busy Bees Asia SMS     Module: Parent communication › Communication settings & events
Feature: BBA-180 · 3.8.4.01 Communication settings (media sharing, centre & country)

Document ID: FRS-S6-08_BBA-180
Version: 0.1     Status: Pending confirmation     Date: 14/12/2026

Prepared by: Business Analysis     Approved by: Hai Nguyen     Sign-off: BBA

# 1. Document Control

| Version | Date | Author | Change Summary | Approval |
|---|---|---|---|---|
| 0.1 | 14/12/2026 | Business Analysis | Document created | Pending confirmation |

# 2. Purpose and Background

Each BBA country and centre shares content with parents in its own way. BBA-180 lets the HQ Admin configure three separate settings on the web: allow photo download, allow post likes and link validity period. Each setting is set for a whole country or for individual centres. The photo download and post like settings apply to posts from the enable date; when off, the function is unavailable on all posts. A centre's setting can be deleted when no longer needed; a centre whose setting is deleted uses the system default. Every change and deletion is recorded in the history.

In the Parents App, parents configure their own account: allow use of the child's images, receive notifications and receive notifications during a time window.

# 3. Scope

| In Scope | Out of Scope |
|---|---|
| Web: three separate settings, set for a whole country or individual centres: allow photo download, allow post likes (applied to posts from the enable date), link validity period in hours or days; delete the settings of one or more centres; change history. Parents App: parents turn on / off allow use of the child's images, receive notifications, receive notifications during a time window (Morning, Midday, Afternoon, Custom). | Who may post and post approval before publishing. Photo watermark. Video and attachment limits. Announcement and inquiry categories. Operating hours, out-of-hours auto-reply. School Admin alerts. Posting class updates, Gallery, announcements, messages. Roles & permissions. Settings screen in the Centre Director App. Web settings at levels other than country and centre. |

# 4. Actors, Roles and Access

| Actor | Scope | Permissions / Responsibilities |
|---|---|---|
| HQ Admin | All countries and centres. | View, edit and delete all communication settings on the web; view the change history. |
| Centre Director | Their own centre. | View the centre's settings; edit and delete centre-level settings when granted permission. |
| Parent (Parents App) | Their own account. | Download photos and like posts according to the centre's settings; open shared links within the validity period; turn personal settings on / off in the Parents App. |
| Teacher | Their own class. | Does not print or use the child's personal images when the parent turns off allow use of images; opens shared links within the validity period. |
| System | All centres. | Applies the settings to each post and each link by centre, applies the parent's settings to the Parents App, records the history. |

# 5. Feature Overview and Breakdown

| Module | Feature | Description | User Story |
|---|---|---|---|
| **Communication settings** | Allow photo download | Turn photo download on / off for a whole country or individual centres; applies to posts from the enable date; delete a centre's setting; change history. | US-001 · BBA-180 |
| **Communication settings** | Allow post likes | Turn post likes on / off for a whole country or individual centres; applies to posts from the enable date; delete a centre's setting; change history. | US-002 · BBA-180 |
| **Communication settings** | Link validity period | Validity period in hours or days for every link the school shares, set for a whole country or individual centres; delete a centre's setting; change history. | US-003 · BBA-180 |
| **Parents App** | Allow use of the child's images | Parents turn on / off the school's use of each child's personal images. | US-004 · BBA-180 |
| **Parents App** | Receive notifications | Parents turn on / off notifications on the phone screen. | US-005 · BBA-180 |
| **Parents App** | Receive notifications during a time window | Parents choose a time window in which notifications are not shown on the phone screen: Morning, Midday, Afternoon, Custom. | US-006 · BBA-180 |

# 6. Functional Requirements by User Story

## 6.1 BBA-180: US-001 - Allow photo download setting

### User Story

As an HQ Admin, I want to turn on / off parents downloading photos from posts for a whole country or for individual centres, so that photos are downloaded according to each location's rules.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-001 | The system must display each centre's Allow photo download setting, including the current value, enable date, last changed by and time. |
| FR-002 | The system must allow Allow photo download to be turned on / off for a whole country or for individual centres of the country. |
| FR-003 | The system must display the change history of the Allow photo download setting. |
| FR-004 | The system must allow the settings of one or more centres to be deleted. |

### Functional Flow - Main

1\. The HQ Admin opens Settings › Communication › Allow photo download. The system displays each centre's value (FR-001).
2\. The HQ Admin selects a country, and also selects centres when configuring individual centres. The HQ Admin turns the switch on / off and saves (FR-002, BR-001).
3\. The system saves the value for the applicable centres; for the On value, it records the enable date as the save date. The system records the history (FR-002, BR-002, BR-004).
4\. The HQ Admin opens the history. The system displays the changes, newest first (FR-003, BR-004).

### Functional Flow - Alternative

1\. The HQ Admin selects only a country, no centre. The system applies the value to every centre of that country (FR-002, BR-001).
2\. A parent opens a post dated on or after the enable date while the centre's setting is on. The Parents App shows the photo download function (BR-002).
3\. A parent opens a post dated before the enable date, or the centre's setting is off. The Parents App does not show the photo download function (BR-002).
4\. The HQ Admin selects delete on one row, or selects several rows and then Delete. The system shows a confirmation dialog. The HQ Admin confirms; the system removes the selected centres' settings from the list, the centres follow the system default; the system records the history (FR-004, BR-003, BR-004).
5\. The HQ Admin selects Cancel in the confirmation dialog. The system closes the dialog and does not delete (FR-004).

### Functional Flow - Exceptions

1\. No country is selected, or the user has no permission for the selected country or centre. The system does not save and shows an error (VAL-001).
2\. The user has no permission to delete the selected centre's setting. The system does not delete and shows an error (VAL-002).

### Business Rules

| BR ID | Rule |
|---|---|
| BR-001 | Web settings are set only at country or centre level. Saving with only a country selected: the value applies to every centre of that country. Saving with centres selected: the value applies only to the selected centres. |
| BR-002 | When on, parents can download photos from posts dated on or after the enable date; posts before the enable date cannot be downloaded. When off, parents cannot download photos from any post. |
| BR-003 | When deleting, the system asks for confirmation first. After deletion, the setting disappears from the list and the centre follows the system default: photo download not allowed. The history records this deletion. |
| BR-004 | Every change to a web setting is recorded in the history with the setting, country / centre, old value, new value, changed by and time. The history is view-only; it cannot be edited or deleted. |
| BR-005 | Each country can only be set either for all centres together or for individual centres; duplicating an existing setting is not allowed. |

### Validation Rules

| VAL ID | Condition | System Response |
|---|---|---|
| VAL-001 | No country selected; the user has no permission for the selected country or centre. | Do not save. Show an error under the Country / Centre field. |
| VAL-002 | Deleting the setting of a centre the user has no permission for. | Do not delete. Show “You do not have permission to delete this centre's setting.” |

### UI References

| Screen ID / Version | Reference / Link |
|---|---|
| BBA-180: UI-US-001-01 - Settings › Communication › Allow photo download |  |

### UI Components / Field Specification

| Field / Component | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Country | Select | Yes | — | VAL-001; BR-001 | Only countries within the user's scope. |
| Centre | Multi-select | No | Empty | VAL-001; BR-001 | Centres of the selected country. Leave empty to apply to every centre of the country. |
| Allow photo download | Switch | — | On | BR-002 | On applies to posts from the enable date; off applies to all posts. |
| History | Button | — | — | FR-003; BR-004 | Opens the list of changes, newest first. |
| Delete | Row menu item; button when several rows are selected | — | — | FR-004; BR-003; VAL-002 | Opens the confirmation “Delete the settings of {number} centres? The centres will use the default value.” with Cancel and Delete buttons. |

### Data and Audit

| ID | Requirement |
|---|---|
| DATA-001 | Store the Allow photo download setting by centre: value, enable date, changed by, time. On deletion, remove the user-set value of the centre and use the default value (BR-003). Record history per BR-004. |

### Acceptance Criteria

| AC ID | Given | When | Then | Related Rules |
|---|---|---|---|---|
| AC-001 | Country Singapore has centres C1, C2, C3. | The HQ Admin selects Singapore, no centre, turns Allow photo download off and saves. | C1, C2, C3 show Off; the history has a change row for each centre. | FR-002; BR-001; BR-004; DATA-001 |
| AC-002 | C1, C2, C3 are Off. | The HQ Admin selects Singapore and centre C1, turns Allow photo download on and saves on 21/12/2026. | C1 shows On, enable date 21/12/2026; C2, C3 stay Off. | FR-001; FR-002; BR-001; BR-002 |
| AC-003 | C1 was turned on on 21/12/2026. C1 has posts dated 19/12, 20/12, 21/12, 22/12. | A parent of C1 opens each post on 22/12. | The 21/12 and 22/12 posts have the photo download function; the 19/12 and 20/12 posts do not. | BR-002 |
| AC-004 | As AC-003; C1 is turned off on 25/12/2026. | A parent of C1 opens the 21/12 and 22/12 posts on 26/12. | No post has the photo download function. | BR-002 |
| AC-005 | The HQ Admin has not selected a country. | Saves the setting. | Not saved; an error shows under the Country / Centre field. | VAL-001 |
| AC-006 | C1's setting has been changed twice. | Opens the history. | Shows 2 rows, newest first; no edit or delete buttons. | FR-003; BR-004 |
| AC-007 | C1 has Allow photo download = On set by the HQ Admin. | The HQ Admin selects delete on the C1 row and confirms. | The C1 row is no longer in the list; parents of C1 cannot download photos from any post; the history has a Delete row for C1. | FR-004; BR-003; BR-004; DATA-001 |
| AC-008 | C1 and C2 have settings set by the HQ Admin. | The HQ Admin selects the C1 and C2 rows, selects delete and then Cancel; then selects delete again and confirms. | On Cancel: nothing is deleted. On confirm: the C1 and C2 rows are no longer in the list. | FR-004; BR-003 |
| AC-009 | The Centre Director of C1 has not been granted centre-level settings permission. | Selects delete on the C1 row and confirms. | Not deleted; shows “You do not have permission to delete this centre's setting.” | VAL-002 |

## 6.2 BBA-180: US-002 - Allow post likes setting

### User Story

As an HQ Admin, I want to turn on / off parents liking posts for a whole country or for individual centres, so that communication with parents fits each location's practice.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-005 | The system must display each centre's Allow post likes setting, including the current value, enable date, last changed by and time. |
| FR-006 | The system must allow Allow post likes to be turned on / off for a whole country or for individual centres of the country. |
| FR-007 | The system must display the change history of the Allow post likes setting. |
| FR-008 | The system must allow the Allow post likes settings of one or more centres to be deleted. |

### Functional Flow - Main

1\. The HQ Admin opens Settings › Communication › Allow post likes. The system displays each centre's value (FR-005).
2\. The HQ Admin selects a country, and also selects centres when configuring individual centres. The HQ Admin turns the switch on / off and saves (FR-006, BR-001).
3\. The system saves the value for the applicable centres; for the On value, it records the enable date as the save date. The system records the history (FR-006, BR-004, BR-006).
4\. The HQ Admin opens the history. The system displays the changes, newest first (FR-007, BR-004).

### Functional Flow - Alternative

1\. The HQ Admin selects only a country, no centre. The system applies the value to every centre of that country (FR-006, BR-001).
2\. A parent opens a post dated on or after the enable date while the centre's setting is on. The Parents App shows the like button (BR-006).
3\. A parent opens a post dated before the enable date, or the centre's setting is off. The Parents App does not show the like button (BR-006).
4\. The HQ Admin selects delete on one row, or selects several rows and then Delete. The system shows a confirmation dialog. The HQ Admin confirms; the system removes the selected centres' settings from the list, the centres follow the system default; the system records the history (FR-008, BR-007, BR-004).
5\. The HQ Admin selects Cancel in the confirmation dialog. The system closes the dialog and does not delete (FR-008).

### Functional Flow - Exceptions

1\. No country is selected, or the user has no permission for the selected country or centre. The system does not save and shows an error (VAL-001).
2\. The user has no permission to delete the selected centre's setting. The system does not delete and shows an error (VAL-002).

### Business Rules

| BR ID | Rule |
|---|---|
| BR-006 | When on, parents can like posts dated on or after the enable date; posts before the enable date do not show the like button. When off, no post shows the like button. Turning on again after turning off: the enable date is the date it is turned on again. Scope applies per BR-001; history per BR-004. |
| BR-007 | When deleting, the system asks for confirmation first. After deletion, the setting disappears from the list and the centre follows the system default: post likes not allowed. The history records this deletion. |
| BR-008 | Each country can only be set either for all centres together or for individual centres; duplicating an existing setting is not allowed. |

### UI References

| Screen ID / Version | Reference / Link |
|---|---|
| BBA-180: UI-US-002-01 - Settings › Communication › Allow post likes |  |

### UI Components / Field Specification

| Field / Component | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Country | Select | Yes | — | VAL-001; BR-001 | Only countries within the user's scope. |
| Centre | Multi-select | No | Empty | VAL-001; BR-001 | Centres of the selected country. Leave empty to apply to every centre of the country. |
| Allow post likes | Switch | — | On | BR-006 | On applies to posts from the enable date; off applies to all posts. |
| History | Button | — | — | FR-007; BR-004 | Opens the list of changes, newest first. |
| Delete | Row menu item; button when several rows are selected | — | — | FR-008; BR-007; VAL-002 | Opens the confirmation “Delete the settings of {number} centres? The centres will use the default value.” with Cancel and Delete buttons. |

### Data and Audit

| ID | Requirement |
|---|---|
| DATA-002 | Store the Allow post likes setting by centre: value, enable date, changed by, time. Store likes: post, parent, time. On deletion, remove the user-set value of the centre and use the default value (BR-007). Record history per BR-004. |

### Acceptance Criteria

| AC ID | Given | When | Then | Related Rules |
|---|---|---|---|---|
| AC-010 | Country Singapore has centres C1, C2, C3. | The HQ Admin selects Singapore, no centre, turns Allow post likes on and saves. | C1, C2, C3 show On; the history has a change row for each centre. | FR-005; FR-006; FR-007; BR-001; BR-004; DATA-002 |
| AC-011 | C1 was turned on on 21/12/2026. C1 has posts dated 20/12 and 22/12. | A parent of C1 opens both posts on 22/12. | The 22/12 post has the like button; the 20/12 post does not. | FR-006; BR-006 |
| AC-012 | As AC-011; C1 is turned off on 25/12/2026. | A parent of C1 opens the 22/12 post on 26/12. | The 22/12 post has no like button. | BR-006 |
| AC-013 | C1 has Allow post likes = On set by the HQ Admin. | The HQ Admin selects delete on the C1 row and confirms. | The C1 row is no longer in the list; no post of C1 has the like button; the history has a Delete row for C1. | FR-008; BR-007; BR-004; DATA-002 |

## 6.3 BBA-180: US-003 - Link validity period setting

### User Story

As an HQ Admin, I want to set a validity period for links the school shares, for a whole country or for individual centres, so that photo and post links can only be opened within the allowed time.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-009 | The system must display each centre's link validity period, including the value, unit, last changed by and time. |
| FR-010 | The system must allow the link validity period to be entered in hours or days, for a whole country or for individual centres of the country. |
| FR-011 | The system must attach an expiry time to each link when the school shares it and block opening expired links. |
| FR-012 | The system must display the change history of the link validity period. |
| FR-013 | The system must allow the Link validity period settings of one or more centres to be deleted. |

### Functional Flow - Main

1\. The HQ Admin opens Settings › Communication › Link validity period. The system displays each centre's value (FR-009).
2\. The HQ Admin selects a country, and also selects centres when configuring individual centres. The HQ Admin enters a number, selects the unit Hours or Days and saves (FR-010, BR-001, BR-009).
3\. The system saves the value for the applicable centres and records the history (FR-010, BR-004).
4\. Centre staff share a link with a parent or teacher. The system creates the link and records the expiry time as the share time plus the centre's current period (FR-011, BR-010).
5\. The recipient opens a valid link. The system opens the link's content (FR-011, BR-010).

### Functional Flow - Alternative

1\. The recipient opens an expired link. The system shows “This link has expired.” (FR-011, BR-010).
2\. The HQ Admin changes the period. Links already shared keep their old expiry time; links shared after the save time use the new period (FR-010, BR-011).
3\. The HQ Admin opens the history. The system displays the changes, newest first (FR-012, BR-004).
4\. The HQ Admin selects delete on one row, or selects several rows and then Delete. The system shows a confirmation dialog. The HQ Admin confirms; the system removes the selected centres' settings from the list, the centres follow the system default; the system records the history; links already shared keep their recorded expiry time (FR-013, BR-013, BR-004, BR-011).
5\. The HQ Admin selects Cancel in the confirmation dialog. The system closes the dialog and does not delete (FR-013).

### Functional Flow - Exceptions

1\. The period is empty or not a positive integer. The system does not save and shows an error (VAL-003).
2\. No country is selected, or the user has no permission for the selected country or centre. The system does not save and shows an error (VAL-001).
3\. The user has no permission to delete the selected centre's setting. The system does not delete and shows an error (VAL-002).

### Business Rules

| BR ID | Rule |
|---|---|
| BR-009 | The link validity period is entered as a number of hours or days; the configuring user selects the unit. The period applies to every link the school shares: download links, post links and other shared links. |
| BR-010 | The period starts when the school shares the link with a parent or teacher. The expiry time is the share time plus the period of the centre that owns the content at the share time. Each share creates a new link with its own expiry time. From the expiry time, the link cannot be opened. |
| BR-011 | A period change applies only to links shared after the save time; links already shared keep their recorded expiry time. |
| BR-012 | Each country can only be set either for all centres together or for individual centres; duplicating an existing setting is not allowed. |
| BR-013 | When deleting, the system asks for confirmation first. After deletion, the setting disappears from the list and the centre follows the system default: link validity period 7 days. The history records this deletion. |

### Validation Rules

| VAL ID | Condition | System Response |
|---|---|---|
| VAL-003 | The period is empty or not a positive integer. | Do not save. Show “Enter a number greater than 0.” |

### UI References

| Screen ID / Version | Reference / Link |
|---|---|
| BBA-180: UI-US-003-01 - Settings › Communication › Link validity period |  |

### UI Components / Field Specification

| Field / Component | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Country | Select | Yes | — | VAL-001; BR-001 | Only countries within the user's scope. |
| Centre | Multi-select | No | Empty | VAL-001; BR-001 | Centres of the selected country. Leave empty to apply to every centre of the country. |
| Validity period | Number input | Yes | 7 | VAL-003; BR-009 | — |
| Unit | Select | Yes | Days | BR-009 | Hours or Days. |
| History | Button | — | — | FR-012; BR-004 | Opens the list of changes, newest first. |
| Delete | Row menu item; button when several rows are selected | — | — | FR-013; BR-013; VAL-002 | Opens the confirmation “Delete the settings of {number} centres? The centres will use the default value.” with Cancel and Delete buttons. |

### Data and Audit

| ID | Requirement |
|---|---|
| DATA-003 | Store the link validity period by centre: value, unit, changed by, time; on deletion, remove the user-set value of the centre and use the default value (BR-013); record history per BR-004. For each link: content, link type, centre, shared by, recipient, share time, expiry time. |

### Acceptance Criteria

| AC ID | Given | When | Then | Related Rules |
|---|---|---|---|---|
| AC-014 | C1's period is 48 Hours. | C1 staff share a download link with a parent at 09:00 on 21/12/2026; the recipient opens the link at 08:00 on 23/12, then at 09:01 on 23/12. | At 08:00 the content opens; at 09:01 it shows “This link has expired.” | FR-011; BR-009; BR-010; DATA-003 |
| AC-015 | C1's period is 7 Days. C1 staff share link A at 10:00 on 01/01/2027. | The HQ Admin changes C1's period to 3 Days at 09:00 on 02/01/2027; staff share link B at 10:00 the same day. | Link A expires at 10:00 on 08/01/2027; link B expires at 10:00 on 05/01/2027. C1 shows 3 Days; the history has a row: old value 7 Days, new value 3 Days. | FR-009; FR-010; FR-012; BR-004; BR-010; BR-011 |
| AC-016 | The HQ Admin is editing C1's period. | Enters 0 and saves. | Not saved; shows “Enter a number greater than 0.” | VAL-003 |
| AC-017 | C1's period is 48 Hours set by the HQ Admin. C1 staff share link A at 09:00 on 21/12/2026. | The HQ Admin deletes C1's setting at 10:00 the same day; staff share link B at 11:00. | The C1 row is no longer in the list; link A expires at 09:00 on 23/12/2026; link B expires at 11:00 on 28/12/2026. | FR-013; BR-013; BR-011; DATA-003 |

## 6.4 BBA-180: US-004 - Allow use of the child's images

### User Story

As a parent, I want to turn on / off the school's use of my child's images, so that I control my child's personal images.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-014 | The Parents App must let parents turn Allow use of images on / off for each child. |

### Functional Flow - Main

1\. The parent opens Settings in the Parents App and selects a child. The system displays the current value (FR-014).
2\. The parent turns Allow use of images on / off and saves. The system applies the new value from the save time and records the history (FR-014, BR-014, BR-015).

### Functional Flow - Alternative

1\. The parent turns it off. The system does not show the child's avatar and shows a default image; the school cannot print or use the child's personal images (BR-014).
2\. The parent turns it on again. The system shows the avatar again; the school can print and use the child's personal images (BR-014).

### Business Rules

| BR ID | Rule |
|---|---|
| BR-014 | Allow use of images is set per child, default On. When off: the child's avatar is not shown and is replaced by a default image; the school cannot print or use the child's personal images. When on: the child's avatar and personal images are used as normal. |
| BR-015 | Every change a parent makes to a setting in the Parents App is recorded in the history with the parent, child (for the image setting), setting, old value, new value and time. |

### UI References

| Screen ID / Version | Reference / Link |
|---|---|
| BBA-180: UI-US-004-01 - Parents App › Settings |  |

### UI Components / Field Specification

| Field / Component | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Allow use of the child's images | Switch per child | — | On | BR-014 | — |

### Data and Audit

| ID | Requirement |
|---|---|
| DATA-004 | Store Allow use of images by child: value, parent who changed it, time. Record history per BR-015. |

### Acceptance Criteria

| AC ID | Given | When | Then | Related Rules |
|---|---|---|---|---|
| AC-018 | Mia's parent turns off Allow use of images for Mia at 10:00 on 22/12/2026. | Centre staff open Mia's profile and choose to print Mia's photo at 11:00. | The profile shows the default image; Mia's photo cannot be printed; the history records the parent's change. | FR-014; BR-014; BR-015; DATA-004 |
| AC-019 | As AC-018. | The parent turns Allow use of images for Mia on again. | The profile shows Mia's avatar again; staff can print Mia's photo. | FR-014; BR-014 |

## 6.5 BBA-180: US-005 - Receive notifications

### User Story

As a parent, I want to turn on / off notifications on my phone screen, so that I am not disturbed but can still see notifications in the Parents App.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-015 | The Parents App must let parents turn Receive notifications on / off. |
| FR-016 | The Parents App must show the number of received unread notifications when the parent opens the app. |

### Functional Flow - Main

1\. The parent opens Settings in the Parents App, turns Receive notifications on / off and saves (FR-015, BR-015, BR-016).
2\. A new notification arrives while Receive notifications is off. The system does not show it on the phone screen; it is in the Parents App notification list (BR-016).
3\. The parent opens the Parents App. The system shows the number of received unread notifications (FR-016, BR-016).

### Functional Flow - Alternative

1\. The parent turns off Receive notifications while Receive notifications during a time window is on. The system also turns off Receive notifications during a time window and keeps the saved time window (BR-017).
2\. The parent turns Receive notifications on again. The system returns Receive notifications during a time window to its state and time window before it was turned off (BR-017).

### Business Rules

| BR ID | Rule |
|---|---|
| BR-016 | Receive notifications is On by default. When off, notifications are not shown on the phone screen; they remain in the Parents App notification list and count towards the unread number. |
| BR-017 | When the parent turns off Receive notifications, Receive notifications during a time window is also turned off and cannot be edited; the system keeps the saved time window and times. When the parent turns Receive notifications on again, Receive notifications during a time window returns to exactly its state, time window and times before it was turned off. |

### UI References

| Screen ID / Version | Reference / Link |
|---|---|
| BBA-180: UI-US-004-01 - Parents App › Settings |  |

### UI Components / Field Specification

| Field / Component | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Receive notifications | Switch | — | On | BR-016; BR-017 | When off, Receive notifications during a time window is also turned off and cannot be edited. |
| Unread notifications | Number badge | — | — | FR-016; BR-016 | Shown when the parent opens the Parents App. |

### Data and Audit

| ID | Requirement |
|---|---|
| DATA-005 | Store Receive notifications by parent: value, change time. Record history per BR-015. |

### Acceptance Criteria

| AC ID | Given | When | Then | Related Rules |
|---|---|---|---|---|
| AC-020 | The parent has turned off Receive notifications; the Parents App has 2 unread notifications. | The centre sends an announcement; the parent opens the Parents App. | The announcement is not shown on the phone screen; it is in the notification list; the unread number is 3. | FR-015; FR-016; BR-016; DATA-005 |
| AC-021 | Receive notifications during a time window is on, Morning window 06:00–09:00. | The parent turns Receive notifications off, then on again. | When off: Receive notifications during a time window is off and cannot be edited. When on again: Receive notifications during a time window is on, Morning window 06:00–09:00. | BR-017; BR-018 |

## 6.6 BBA-180: US-006 - Receive notifications during a time window

### User Story

As a parent, I want to choose a time window in which notifications are not shown on my phone screen, so that I am not disturbed at that time.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-017 | The Parents App must let parents turn Receive notifications during a time window on / off while Receive notifications is on. |
| FR-018 | The Parents App must let parents choose the Morning, Midday, Afternoon or Custom time window and edit the start and end times. |

### Functional Flow - Main

1\. The parent turns on Receive notifications during a time window (FR-017, BR-018).
2\. The parent selects Morning, Midday or Afternoon. The system fills in the default times of the selected window; the parent edits the times if needed and saves (FR-018, BR-019, BR-015).
3\. A notification arrives within the selected window. The system does not show it on the phone screen; it is in the Parents App notification list (BR-020).

### Functional Flow - Alternative

1\. The parent selects Custom, enters any start and end times and saves (FR-018, BR-019).
2\. Receive notifications is off. Receive notifications during a time window is off and cannot be edited (FR-017, BR-017, BR-018).

### Functional Flow - Exceptions

1\. The start or end time is missing, or the start time equals the end time. The system does not save and shows an error (VAL-004).

### Business Rules

| BR ID | Rule |
|---|---|
| BR-018 | Receive notifications during a time window is Off by default; it can be edited only when Receive notifications is on. |
| BR-019 | Default time windows: Morning 00:00–10:59; Midday 11:00–13:59; Afternoon 14:00–23:59. Parents can edit the start and end times of the selected window. Custom: parents enter any window; a start time later than the end time runs into the next day (for example 21:00–07:00). |
| BR-020 | When on, notifications arriving within the selected window are not shown on the phone screen; they remain in the Parents App notification list and count towards the unread number. Outside the selected window, notifications are shown according to Receive notifications. |

### Validation Rules

| VAL ID | Condition | System Response |
|---|---|---|
| VAL-004 | Receive notifications during a time window is on but the start or end time is missing, or the start time equals the end time. | Do not save. Show an error under the time fields. |

### UI References

| Screen ID / Version | Reference / Link |
|---|---|
| BBA-180: UI-US-004-01 - Parents App › Settings |  |

### UI Components / Field Specification

| Field / Component | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Receive notifications during a time window | Switch | — | Off | BR-017; BR-018 | Cannot be edited when Receive notifications is off. |
| Time window | Single select | Yes when on | — | BR-019 | Morning, Midday, Afternoon, Custom. Selecting Morning, Midday or Afternoon fills in the default times. |
| Start time / End time | Time picker | Yes when on | Per the selected window | VAL-004; BR-019 | — |

### Data and Audit

| ID | Requirement |
|---|---|
| DATA-006 | Store Receive notifications during a time window by parent: on / off, selected window, start time, end time, change time. Keep the saved window and times while Receive notifications is off (BR-017). Record history per BR-015. |

### Acceptance Criteria

| AC ID | Given | When | Then | Related Rules |
|---|---|---|---|---|
| AC-022 | Receive notifications is on. | The parent turns on Receive notifications during a time window and selects Morning, Midday, Afternoon in turn. | The times are filled in as 00:00–10:59, 11:00–13:59, 14:00–23:59 in turn. | FR-018; BR-019 |
| AC-023 | The parent selects Morning, edits it to 06:00–09:00 and saves. | Notifications arrive at 07:30 and at 09:30. | The 07:30 notification is not shown on the phone screen and is in the notification list; the 09:30 notification is shown on the phone screen. | FR-017; FR-018; BR-020; DATA-006 |
| AC-024 | The parent selects Custom 21:00–07:00 and saves. | A notification arrives at 22:30. | The notification is not shown on the phone screen and is in the notification list. | BR-019; BR-020 |
| AC-025 | The parent selects Custom. | Enters start time 21:00, end time 21:00 and saves. | Not saved; an error shows under the time fields. | VAL-004 |

# 7. Glossary

| Term | Definition in this FRS |
|---|---|
| Post | A class update, Gallery photo or announcement sent to parents in the Parents App. |
| Enable date | The date the centre's Allow photo download or Allow post likes setting was most recently turned on. |
| Shared link | A link the school sends to a parent or teacher: download link, post link or other link. |
| Share time | The time the system creates the link for the school to send to a parent or teacher; the link validity period counts from this time. |
| Receive notifications during a time window | The time window a parent chooses in which notifications are not shown on the phone screen; notifications remain in the Parents App. |

# 8. Appendix

## 8.1 Settings list

| Setting | Where set | Type | Default |
|---|---|---|---|
| Allow photo download | Web, by country / centre | Switch | Not allowed |
| Allow post likes | Web, by country / centre | Switch | Not allowed |
| Link validity period | Web, by country / centre | Number input + unit Hours / Days | 7 Days |
| Allow use of the child's images | Parents App, by child | Switch | On |
| Receive notifications | Parents App, by parent | Switch | On |
| Receive notifications during a time window | Parents App, by parent | Switch + time window + start / end time | Off |
