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

==Each BBA country and centre shares content with parents differently. BBA-180 lets the HQ Admin configure four separate settings on the web: allow photo download, photo download period, "Watermark" on downloaded photos and allow post likes. Each setting is set at the Country, Brand or Centre level; the more specific level takes priority: Centre, Brand, Country, Default. Setting an item that already has a setting overwrites the old value. The photo download and post like settings apply to posts from the enable date; when off, the function is not available on any post. The photo download period is the number of hours or days a parent can still download a post's photos, counted from the time it is posted. When a specific setting is no longer needed, Remove returns the centre to the next higher level and Restore to default returns the centre to the system default value. Every change is recorded in the Change log.==

In the Parents App, parents configure their own account: receive notifications via App, via Email or both, the notification types they want to receive and receive notifications during a time window.

# 3. Scope

| In Scope | Out of Scope |
|---|---|
| ==**Web:** four separate settings, set at the Country, Brand or Centre level: allow photo download, allow post likes (apply to posts from the enable date), photo download period of a post in hours or days, "Watermark" as a PNG image on downloaded photos; settings list with search and filter; view details; update the default value; preview affected centres (See impact); remove a centre's specific setting (Remove); restore one or more centres to the default (Restore to default); change history per row (Change log). **Parents** **App:** the parent turns notifications via App, via Email (email taken from the Contact on EMS) or both on / off; turns each notification type on / off; turns receive notifications during a time window on / off with one or more self-chosen time windows.== | ==Who can post and approve posts before posting. Video and attachment limits. Announcement and inquiry categories. Operating hours, auto-reply outside hours. School Admin alerts. Posting class updates, Gallery, announcements, messages. Roles & permissions. Settings screen on the Centre Director App. Web settings at levels other than Country, Brand and Centre.== |

# 4. Actors, Roles and Access

| Actor | Scope | Permissions / Responsibilities |
|---|---|---|
| HQ Admin | All countries and centres. | View, set, Remove and Restore to default all communication settings on the web; update the default value; view the change history. |
| Centre Director | Their own centre. | View the centre's settings; set again, Remove and Restore to default Centre-level settings when granted permission (BR-013). |
| Parent (Parents App) | Their own account. | Download photos and like posts according to the centre's settings; turn personal settings on / off in the Parents App. |
| System | All centres. | ==Applies the settings to each post by centre, adds "Watermark" to downloaded photos, applies the parent's settings to the Parents App, records history.== |

# 5. Feature Overview and Breakdown

| Module | Feature | Description | User Story |
|---|---|---|---|
| **Communication settings** | Allow photo download | Turn photo download on / off at Country, Brand or Centre level; applies to posts from the enable date; Remove, Restore to default; change history. | US-001 · BBA-180 |
| **Communication settings** | Photo download period | Number of hours or days during which parents can still download the photos of a post, counted from the time it is posted; set at Country, Brand or Centre level; Remove, Restore to default; change history. | US-002 · BBA-180 |
| **Communication settings** | =="Watermark" on downloaded photos== | ==Turn "Watermark" on / off as a PNG image on photos downloaded from posts, at the Country, Brand or Centre level; upload the "Watermark" image and preview; Remove, Restore to default; change history.== | US-003 · BBA-180  |
| **Communication settings** | Allow post likes | Turn post likes on / off at Country, Brand or Centre level; applies to posts from the enable date; Remove, Restore to default; change history. | US-004 · BBA-180 |
| **Parents App** | Receive notifications | Parents turn receiving notifications via App and via Email on / off separately; one or both can be on. | US-005 · BBA-180 |
| **Parents App** | Notification types | Parents turn each notification type on / off: Routines, Fees, Messages, Announcements, Surveys & Consents, Approvals. | US-006 · BBA-180 |
| **Parents App** | Receive notifications during a time window | Parents add one or more custom time windows during which notifications are not shown on the phone screen. | US-007 · BBA-180 |

# 6. Functional Requirements by User Story

## 6.1 BBA-180: US-001 - Allow photo download setting

### User Story

As an HQ Admin, I want to turn on / off parents downloading photos from posts for a whole country, for individual brands or for individual centres, so that photos are downloaded according to each location's rules.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-001 | View the list of centres' Allow photo download settings; search and filter the list. |
| FR-002 | Set or set again the Allow photo download setting at Country, Brand or Centre level; preview the affected centres (See impact). |
| FR-003 | View the details of a centre's Allow photo download setting. |
| FR-004 | Update the default value of the Allow photo download setting. |
| FR-005 | View the change history of the Allow photo download setting for each row (Change log). |
| FR-006 | Restore the Allow photo download setting of one or more centres to the default value (Restore to default), or remove a centre's own setting so the centre follows the next level up (Remove). |

### Functional Flow - Main

1\. ==The HQ Admin opens Settings › Communication › Allow photo download. The system shows the value and the applied level (Set at) of each centre (FR-001).==
2\. ==The HQ Admin selects Set value, chooses the applied level (Country, Brand or Centre), selects one or more items or turns on All, turns the switch on / off and selects Save (FR-002, BR-001).==
3\. ==The system shows a confirmation step; the HQ Admin selects Confirm. The system saves the value, overwrites any old value, and writes the Change log (FR-002, BR-008, BR-009, BR-004).==

### Functional Flow - Alternative

1\. ==For the Country or Brand level, the HQ Admin selects See impact before saving. The system shows the centres whose value will change (FR-002, BR-008).==
2\. ==The HQ Admin selects Update on the All other centres row to change the default value (FR-004, BR-007).==
3\. ==The HQ Admin selects Remove on a row with a Centre-level setting, or Restore to default on one or more rows, then confirms. The system removes the specific setting or returns the centre to the default value and writes the Change log (FR-006, BR-011, BR-003, BR-004).==
4\. ==The HQ Admin searches and filters the list; selects View to see the details or Change log to see the history of a row (FR-001, FR-003, FR-005, BR-006, BR-004).==

### Functional Flow - Exceptions

1\. ==Level or item not selected, or the user has no permission for the selected item. The system does not save and shows an error (VAL-001, VAL-002).==
2\. The setting is changed by someone else while being edited. The system does not save and shows an error (BR-010).
3\. The default value is updated but the value is unchanged. The system does not save and shows an error (VAL-003).

### Business Rules

| BR ID | Rule |
|---|---|
| BR-001 | ==Settings are saved by Apply To: one level (Country, Brand or Centre) and one, several or All items of that level. All applies to every item of that level, including items created after saving; within the same level, the setting of a specific item takes priority over the All setting.== |
| BR-002 | ==When on, parents can download photos of posts dated from the enable date, within the post's photo download period (BR-016); when off, photos of all posts cannot be downloaded. The enable date is the date the value applied to the centre changes from Off to On;== |
| BR-003 | Restore To Default on one or more centre rows: the centre uses the default value (initially: photo download not allowed), Set at is Default; applies only to that centre. The system asks for confirmation first. |
| BR-004 | Every change to a centre's value or Set at, and every default update, is recorded in the Change log: When, Activity (Setting or Update), From, To (value with Set at), Note, By. Note is “Follows the level above” for Remove and “Restored to default” for Restore To Default. The Change log is view-only; it cannot be edited or deleted. |
| BR-005 | Each centre uses the value of the nearest level with a setting, checked in order: Centre → Brand → Country → default. The centre's Set at is that level. |
| BR-006 | The list has one row for each centre, with the applied value and Set at. The All other centres row shows the default value. A row has Remove when Set at is Centre, and Restore To Default when Set at is not Default. |
| BR-007 | The system has a built-in default value, not linked to any country, brand or centre; only the HQ Admin can update it, and it cannot be deleted. Changing the default applies only to centres whose Set at is Default. |
| BR-008 | See impact (Country or Brand level) shows the centres whose value will change: Centre, From, To; no data is saved. Before saving, the system shows the confirmation step; Confirm saves, Back returns to editing. |
| BR-009 | Saving a setting for an item that already has a setting at the same level overwrites it, with no duplicate warning. |
| BR-010 | If the setting is changed by someone else while being edited, the system does not save, reloads the latest value and shows “This setting was just changed elsewhere. Review the latest value and try again.” |
| BR-011 | Remove on a Centre row: the centre drops its own setting and uses the next nearest level with a setting (Brand, Country, then default); applies only to that centre. The system asks for confirmation first. |
| BR-012 | Saving a setting for a Country or Brand (new or overwrite) makes every centre of that item use this setting according to BR-005, including centres that were previously Removed or Restored To Default; centres with their own setting do not change. |
| BR-013 | The HQ Admin acts at every level and updates the default value. A Centre Director with permission can only set again, Remove and Restore To Default Centre-level settings of their own centre. |

### Validation Rules

| VAL ID | Condition | System Response |
|---|---|---|
| VAL-001 | No applicable level selected; no item selected and All not turned on; the user has no permission for the selected items. | Not saved. Shown under the Applicable level / Apply to field: “Choose an applicable level.”; “Choose at least one item or turn on All.”; “You do not have permission for some of the selected items.” |
| VAL-002 | Remove or Restore to default the setting of a centre the user has no permission for. | Not deleted. Shows “You do not have permission to delete this centre's setting.” |
| VAL-003 | The default value is updated but the value is unchanged. | Not saved. Shows “Choose a different value to update the default.” |
| |  |  |

### UI References

| Screen ID / Version | Reference / Link |
|---|---|
| BBA-180: UI-US-001-01 - Settings › Communication › Allow photo download |  |

### UI Components / Field Specification

| Field / Component | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Set value | Button on the list | — | — | FR-002; BR-001; BR-013 | Opens the set value form: Applicable level, All, Apply to and the setting's value. |
| Applicable level | Select | Yes | Empty | VAL-001; BR-001 | Country, Brand or Centre. Changing the level changes the Apply to list. |
| All | Switch | — | Off | BR-001 | When on, applies to every item of the selected level within the user's scope; Apply to cannot be selected. |
| Apply to | Multi-select with search and Select all | Yes when All is off | Empty | VAL-001; BR-001; BR-009 | List of countries, brands or centres of the selected level, within the user's scope. Items that already have a setting can still be selected; saving overwrites. |
| See impact | Button in the Set value form | — | Shown when the applicable level is Country or Brand | BR-008 | Shows the number and list of centres whose value will change: Centre, From, To. Not saved. |
| Allow photo download | Switch | — | On | BR-002 | On applies to posts from the enable date; off applies to all posts. |
| Change log | Button on each row, including the All other centres row | — | — | FR-005; BR-004 | Opens the list of changes of the row, newest first: When, Activity, From, To, Note, By. |
| Restore to default | Item in the row menu; button when several rows are selected | — | Shown when the applicable level is not Default | FR-006; BR-003; VAL-002 | Opens a confirmation dialog with the default value, the number and list of affected centres, and the Cancel, Restore to default buttons. |
| Remove | Button on the row + confirmation dialog | — | Shown only when the applicable level is Centre | FR-006; BR-011; VAL-002 | Removes the centre's own setting; the centre follows the next level up. Cancel, Remove buttons. |
| Search, Country / Brand / Centre / Level filters | Search box; select | — | All countries; All brands; All centres; All levels | BR-006 | Filters the list. |
| All other centres | Default row, Update button | — | Default value | BR-007; VAL-003 | Update opens the dialog to update the default value. |
| View | Centre name; item in the row menu | — | — | BR-006 | Opens the details: Country, Brand, Centre, value, applicable level, set by, last updated. |
| Confirmation step | Confirmation dialog | — | — | BR-008 | Back, Confirm buttons. |

### Data and Audit

| ID | Requirement |
|---|---|
| DATA-001 | Saves the Allow photo download setting by applicable level and item (country, brand, centre): value, changed by, time. Saves the enable date per centre (BR-002). Saves the Restored to default status of the centre (BR-003). On Remove, deletes the Centre-level record (BR-011). Records history per BR-004. Saves the default value: value, changed by, time; records history per BR-007. |

### Acceptance Criteria

| AC ID | Given | When | Then | Related Rules |
|---|---|---|---|---|
| AC-001 | Country Singapore has centres C1, C2, C3; no centre has a Centre-level setting. | The HQ Admin selects the Country level, selects Singapore, turns Allow photo download off and saves. | C1, C2, C3 show Off, level Country: Singapore; the history has a change row for each centre. | FR-002; BR-001; BR-004; DATA-001 |
| AC-002 | C1, C2, C3 are Off by the Country-level setting of Singapore. | The HQ Admin selects the Centre level, selects C1, turns Allow photo download on and saves on 21/12/2026. | C1 shows On, level Centre, enable date 21/12/2026; C2, C3 stay Off, level Country. | FR-001; FR-002; BR-001; BR-002; BR-005 |
| AC-003 | C1 was turned on on 21/12/2026. C1 has posts dated 19/12, 20/12, 21/12, 22/12. | A parent of C1 opens each post on 22/12. | The 21/12 and 22/12 posts have the photo download function; the 19/12 and 20/12 posts do not. | BR-002 |
| AC-004 | As AC-003; C1 is turned off on 25/12/2026. | A parent of C1 opens the 21/12 and 22/12 posts on 26/12. | No post has the photo download function. | BR-002 |
| AC-005 | The HQ Admin has not selected an applicable level. | Saves the setting. | Not saved; an error is shown under the Applicable level field. | VAL-001 |
| AC-006 | C1's setting has been changed twice. | Opens C1's Change log. | 2 rows are shown, newest first; no edit or delete buttons. | FR-005; BR-004 |
| AC-007 | C1 has Allow photo download = On at Centre level; the default value is Off. | The HQ Admin selects Restore to default on the C1 row and confirms. | The C1 row remains in the list, shows Off, level Default; C1's parents cannot download photos of any post; the Change log has an Update row, Note “Restored to default”. | FR-006; BR-003; BR-004; DATA-001 |
| AC-008 | C1, C2 have settings set by the HQ Admin. | The HQ Admin selects the C1, C2 rows, selects Restore to default and then Cancel; then selects Restore to default again and confirms. | On Cancel: no change. On confirm: the C1, C2 rows show the default value, level Default. | FR-006; BR-003 |
| AC-009 | The Centre Director of C1 is not granted the centre-level setting permission. | Selects Restore to default on the C1 row and confirms. | Not deleted; shows “You do not have permission to delete this centre's setting.” | VAL-002 |
| AC-010 | C1 has a Centre-level setting; C2, C3 follow the Country-level setting of Singapore. | The HQ Admin filters Level = Centre. | Only the C1 row remains in the list. | FR-001; BR-006 |
| AC-011 | C1 turned on Allow photo download on 21/12/2026, set by the HQ Admin. | The HQ Admin selects the C1 name. | The details show Country Singapore, Centre C1, On, level Centre, enable date 21/12/2026, set by and last updated. | FR-003; BR-006 |
| AC-012 | C1 is Off. | The HQ Admin selects the Centre level, selects C1, turns the switch on and selects Save; selects Back; selects Save again and then Confirm. | The confirmation step shows Singapore, C1, old value Off, new value On; Back returns to the edit dialog; Confirm saves C1 as On. | FR-002; BR-008 |
| AC-013 | The default value is Off; C1 has a Centre-level setting; C2, C3 have no setting. | The HQ Admin selects Update on the All other centres row, selects On, selects Save and then Confirm. | The confirmation step shows 2 affected centres: C2, C3; after saving, C2, C3 show On, level Default; C1 is unchanged. | FR-004; BR-007; BR-008 |
| AC-014 | The default value is Off. | The HQ Admin updates the default value, keeps Off and selects Save. | Not saved; shows “Choose a different value to update the default.” | VAL-003 |
| AC-015 | The default value is Off. Singapore has a Country-level setting Off; C1 has a Centre-level setting On; C2 has been Restored to default; C3 follows the Country level. | The HQ Admin selects the Country level, selects Singapore, selects On, selects See impact; then selects Save and Confirm. | See impact shows 2 centres: C2, C3, from Off to On, not saved. After saving: C2, C3 On, level Country; C1 stays On, level Centre. | BR-005; BR-008; BR-003; BR-012 |
| AC-016 | Two HQ Admins open C1's setting for editing at the same time; the first one saves first. | The second one selects Confirm. | Not saved; shows “This setting was just changed elsewhere. Review the latest value and try again.” | BR-010 |
| AC-017 | C1 has a Centre-level setting On, set by the HQ Admin on 21/12/2026. | The HQ Admin selects the Centre level, selects C1, selects Off, selects Save and then Confirm on 23/12. | The list still has one C1 row, value Off, level Centre; the Change log has a Setting row, From On (Centre), To Off (Centre). | FR-002; BR-009; BR-004 |
| AC-018 | The default value is On; Singapore has a Country-level setting Off; C1 belongs to Singapore and has a Centre-level setting On. | The HQ Admin selects Remove on the C1 row and confirms. | C1 shows Off, level Country: Singapore, not the default value; the Change log has an Update row, Note “Follows the level above”. | FR-006; BR-011; BR-004 |
| AC-019 | Singapore has a Country-level setting Off, applied to C1, C2, C3. | The HQ Admin selects the Country level, selects Singapore, selects On, selects Save and then Confirm. | The confirmation step has three rows C1, C2, C3; after saving all three centres show the new value, level Country; the history has one row for each centre. | BR-009; BR-008; BR-004 |
| AC-020 | C1 has a Centre-level setting On, enable date 21/12/2026; C1 has a post dated 22/12. | The HQ Admin sets C1 again with the value On on 25/12/2026. | C1's enable date remains 21/12/2026; parents can still download photos of the 22/12 post. | BR-002; BR-009 |
| AC-021 | The Centre Director of C1 is granted the centre-level setting permission; Singapore has a Country-level setting. | The Centre Director opens the list. | No Set value button, no Update button on the All other centres row; the C1 row has only View and Change log. | BR-013; BR-006 |

## 6.2 BBA-180: US-002 - Photo download period setting

### User Story

As an HQ Admin, I want to set how long parents can still download the photos of a post, counted from the time it is posted, for a whole country, for individual brands or for individual centres, so that photos can only be downloaded within the allowed period.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-007 | View the list of centres' photo download periods; search and filter the list. |
| FR-008 | Set or set again the photo download period at Country, Brand or Centre level; preview the affected centres (See impact). |
| FR-009 | View the details of a centre's photo download period. |
| FR-010 | Update the default value of the photo download period. |
| FR-011 | View the change history of the photo download period for each row (Change log). |
| FR-012 | Restore the photo download period of one or more centres to the default value (Restore to default), or remove a centre's own setting so the centre follows the next level up (Remove). |

### Functional Flow - Main

1\. ==The HQ Admin opens Settings › Communication › Photo download period. The system shows the value and the applied level (Set at) of each centre (FR-007).==
2\. ==The HQ Admin selects Set value, chooses the applied level (Country, Brand or Centre), selects one or more items or turns on All, enters a number and chooses the unit Hours or Days and selects Save (FR-008, BR-001, BR-014).==
3\. ==The system shows a confirmation step; the HQ Admin selects Confirm. The system saves the value, overwrites any old value, and writes the Change log (FR-008, BR-008, BR-009, BR-004).==

### Functional Flow - Alternative

1\. ==For the Country or Brand level, the HQ Admin selects See impact before saving. The system shows the centres whose value will change (FR-008, BR-008).==
2\. ==The HQ Admin selects Update on the All other centres row to change the default value (FR-010, BR-007).==
3\. ==The HQ Admin selects Remove on a row with a Centre-level setting, or Restore to default on one or more rows, then confirms. The system removes the specific setting or returns the centre to the default value and writes the Change log (FR-012, BR-011, BR-019, BR-004).==
4\. ==The HQ Admin searches and filters the list; selects View to see the details or Change log to see the history of a row (FR-007, FR-009, FR-011, BR-006, BR-004).==

### Functional Flow - Exceptions

1\. The photo download period is empty or not a positive integer. The system does not save and shows an error (VAL-004).
2\. ==Level or item not selected, or the user has no permission for the selected item. The system does not save and shows an error (VAL-001, VAL-002).==
3\. The setting is changed by someone else while being edited. The system does not save and shows an error (BR-010).
4\. The default value is updated but the value is unchanged. The system does not save and shows an error (VAL-003).

### Business Rules

| BR ID | Rule |
|---|---|
| BR-014 | The photo download period is entered in hours or days and applies to the photos of every post in the Parents App. |
| BR-015 | ==A post's download deadline is the posting time plus the photo download period applied to the centre at the time of posting, in real time (e.g. posted at 14:00 on 23/12 with a period of 1 day: expires at 14:00 on 24/12). After the deadline, parents cannot download the post's photos; the photos can still be viewed.== |
| BR-016 | ==Parents can download a post's photos when all three conditions are met: - The centre's “Allow photo download” is on; the post is dated from the enable date (BR-002); - The download deadline has not been reached (BR-015). - When Allow photo download is off, photos cannot be downloaded, even for posts that have not reached the download deadline.== |
| BR-017 | Changing the photo download period, Remove or Restore To Default applies only to posts published after the save time; earlier posts keep their recorded download deadline. |
| BR-018 | The photo download period follows BR-001 and BR-004 to BR-013. |
| BR-019 | Restore To Default on one or more centre rows: the centre uses the default value (initially: 7 days, i.e. 1 week), Set at is Default; applies only to that centre. The system asks for confirmation first. |

### Validation Rules

| VAL ID | Condition | System Response |
|---|---|---|
| VAL-004 | The photo download period is empty or not a positive integer. | Not saved. Shows “Enter a number greater than 0.” |

### UI References

| Screen ID / Version | Reference / Link |
|---|---|
| BBA-180: UI-US-002-01 - Settings › Communication › Photo download period |  |

### UI Components / Field Specification

| Field / Component | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Set value | Button on the list | — | — | FR-008; BR-001; BR-013 | Opens the set value form: Applicable level, All, Apply to and the setting's value. |
| Applicable level | Select | Yes | Empty | VAL-001; BR-001 | Country, Brand or Centre. Changing the level changes the Apply to list. |
| All | Switch | — | Off | BR-001 | When on, applies to every item of the selected level within the user's scope; Apply to cannot be selected. |
| Apply to | Multi-select with search and Select all | Yes when All is off | Empty | VAL-001; BR-001; BR-009 | List of countries, brands or centres of the selected level, within the user's scope. Items that already have a setting can still be selected; saving overwrites. |
| See impact | Button in the Set value form | — | Shown when the applicable level is Country or Brand | BR-008 | Shows the number and list of centres whose value will change: Centre, From, To. Not saved. |
| Photo download period | Number input | Yes | 7 | VAL-004; BR-014 | — |
| Unit | Select | Yes | Days | BR-014 | Hours or Days. |
| Change log | Button on each row, including the All other centres row | — | — | FR-011; BR-004 | Opens the list of changes of the row, newest first: When, Activity, From, To, Note, By. |
| Restore to default | Item in the row menu; button when several rows are selected | — | Shown when the applicable level is not Default | FR-012; BR-019; VAL-002 | Opens a confirmation dialog with the default value, the number and list of affected centres, and the Cancel, Restore to default buttons. |
| Remove | Button on the row + confirmation dialog | — | Shown only when the applicable level is Centre | FR-012; BR-011; VAL-002 | Removes the centre's own setting; the centre follows the next level up. Cancel, Remove buttons. |
| Search, Country / Brand / Centre / Level filters | Search box; select | — | All countries; All brands; All centres; All levels | BR-006 | Filters the list. |
| All other centres | Default row, Update button | — | Default value | BR-007; VAL-003 | Update opens the dialog to update the default value. |
| View | Centre name; item in the row menu | — | — | BR-006 | Opens the details: Country, Brand, Centre, value, applicable level, set by, last updated. |
| Confirmation step | Confirmation dialog | — | — | BR-008 | Back, Confirm buttons. |

### Data and Audit

| ID | Requirement |
|---|---|
| DATA-002 | Saves the photo download period by applicable level and item (country, brand, centre): value, unit, changed by, time; saves the Restored to default status of the centre (BR-019); on Remove, deletes the Centre-level record (BR-011); records history per BR-004. For each post: posting time, download deadline (BR-015). Saves the default value: value, changed by, time; records history per BR-007. |

### Acceptance Criteria

| AC ID | Given | When | Then | Related Rules |
|---|---|---|---|---|
| AC-022 | C1's photo download period is 1 Day; C1's Allow photo download is on. C1 publishes a post at 14:00 on 23/12/2026. | A parent opens the post at 13:59 and at 14:00 on 24/12/2026. | At 13:59: the photos can be downloaded. At 14:00: no photo download function; the photos can still be viewed. | BR-014; BR-015; BR-016; DATA-002 |
| AC-023 | C1's photo download period is 7 Days. C1 publishes post A at 10:00 on 01/01/2027. | The HQ Admin changes C1's photo download period to 3 Days at 09:00 on 02/01/2027; C1 publishes post B at 10:00 the same day. | Post A's download deadline is 10:00 on 08/01/2027; post B's deadline is 10:00 on 05/01/2027. C1 shows 3 Days; the history has a row: old value 7 Days, new value 3 Days. | FR-007; FR-008; FR-011; BR-004; BR-015; BR-017 |
| AC-024 | The HQ Admin is editing C1's photo download period. | Enters 0 and saves. | Not saved; shows “Enter a number greater than 0.” | VAL-004 |
| AC-025 | C1's photo download period is 48 Hours at Centre level; the default value is 7 Days. C1 publishes post A at 09:00 on 21/12/2026. | The HQ Admin selects Restore to default for C1 and confirms at 10:00 the same day; C1 publishes post B at 11:00. | The C1 row shows 7 Days, level Default; post A's download deadline is 09:00 on 23/12/2026; post B's deadline is 11:00 on 28/12/2026. | FR-012; BR-019; BR-017; DATA-002 |
| AC-026 | C1 turned on Allow photo download on 20/12/2026; photo download period 7 Days. C1 publishes a post at 09:00 on 21/12/2026. | C1 turns Allow photo download off on 22/12; a parent opens the post on 22/12. | No photo download function, even though the post has not reached its download deadline (09:00 on 28/12/2026). | BR-016; BR-002 |
| AC-027 | As in AC-026; C1 turns Allow photo download on again on 24/12/2026 and publishes a new post at 10:00 on 24/12. | A parent opens both posts on 25/12. | Post of 24/12: the photos can be downloaded. Post of 21/12: no photo download function because it was posted before the 24/12 enable date. | BR-016; BR-002 |
| AC-028 | Singapore is set at Country level to 3 Days; C1 is set at Centre level to 48 Hours. C1 publishes post A at 09:00 on 21/12/2026. | The HQ Admin selects Remove on the C1 row and confirms at 10:00 the same day; C1 publishes post B at 11:00. | C1 shows 3 Days, level Country: Singapore; post A's download deadline is 09:00 on 23/12/2026; post B's deadline is 11:00 on 24/12/2026. | FR-012; BR-011; BR-017; BR-018 |

## 6.3 BBA-180: US-003 - Watermark on downloaded photos setting

### User Story

==As an HQ Admin, I want to turn "Watermark" on / off on photos downloaded from posts, for a whole country, for each brand or for each centre, so that the school's photos always carry the school's "Watermark" when downloaded.==

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-013 | ==View the list of "Watermark" settings of the centres; search and filter the list.== |
| FR-014 | ==Set and reset the "Watermark" setting at the Country, Brand or Centre level; preview the affected centres (See impact).== |
| FR-015 | ==View the details of a centre's "Watermark" setting.== |
| FR-016 | ==Update the default value of the "Watermark" setting.== |
| FR-017 | ==Preview a photo with "Watermark".== |
| FR-018 | ==View the change history of the "Watermark" setting per row (Change log).== |
| FR-019 | ==Restore the "Watermark" setting of one or more centres to the default value (Restore to default), or remove a centre's specific setting so the centre follows the next higher level (Remove).== |

### Functional Flow - Main

1\. ==The HQ Admin opens Settings › Communication › "Watermark". The system shows the value and the applied level (Set at) of each centre (FR-013).==
2\. ==The HQ Admin selects Set value, chooses the applied level (Country, Brand or Centre), selects one or more items or turns on All, turns the switch on, selects Upload PNG to upload the "Watermark" image and views the preview (FR-017) and selects Save (FR-014, BR-001, BR-021).==
3\. ==The system shows a confirmation step; the HQ Admin selects Confirm. The system saves the value, overwrites any old value, and writes the Change log (FR-014, BR-008, BR-009, BR-004).==

### Functional Flow - Alternative

1\. ==For the Country or Brand level, the HQ Admin selects See impact before saving. The system shows the centres whose value will change (FR-014, BR-008).==
2\. ==The HQ Admin selects Replace PNG or Remove PNG to change the "Watermark" image (FR-014, BR-021).==
3\. ==The HQ Admin selects Update on the All other centres row to change the default value (FR-016, BR-007).==
4\. ==The HQ Admin selects Remove on a row with a Centre-level setting, or Restore to default on one or more rows, then confirms. The system removes the specific setting or returns the centre to the default value and writes the Change log (FR-019, BR-011, BR-022, BR-004).==
5\. ==The HQ Admin searches and filters the list; selects View to see the details or Change log to see the history of a row (FR-013, FR-015, FR-018, BR-006, BR-004).==

### Functional Flow - Exceptions

1\. =="Watermark" is turned on but no image is uploaded, or the file is not a valid PNG or is larger than 2 MB. The system rejects the file or does not save and shows an error (VAL-005).==
2\. ==Level or item not selected, or the user has no permission for the selected item. The system does not save and shows an error (VAL-001, VAL-002).==
3\. The setting is changed by someone else while being edited. The system does not save and shows an error (BR-010).
4\. The default value is updated but the value is unchanged. The system does not save and shows an error (VAL-003).

### Business Rules

| BR ID | Rule |
|---|---|
| BR-020 | =="Watermark" is a PNG image added to the copy of the photo a parent downloads from a post in the Parents App.== |
| BR-021 | ==Turning "Watermark" on requires a PNG image, up to 2 MB; transparent background and a width of 500–1000 px are recommended. Also applies when updating the default value to On.== |
| BR-022 | ==Restore To Default on one or more centre rows: the centre uses the default value (initially: "Watermark" off), Set at is Default; applies to that centre only. The system asks for confirmation first.== |
| BR-023 | =="Watermark" follows BR-001, BR-004 to BR-013. Each brand or centre uses its own "Watermark" image when it has a setting at that level.== |

### Validation Rules

| VAL ID | Condition | System Response |
|---|---|---|
| VAL-005 | =="Watermark" is on but no image is uploaded; the file is not a valid PNG; the file is larger than 2 MB.== | ==Not saved. Shown under the "Watermark" image field: “Upload a PNG image.”; “Choose a valid PNG image.”; “The PNG image must be 2 MB or smaller.”== |

### UI References

| Screen ID / Version | Reference / Link |
|---|---|
| ==BBA-180: UI-US-003-01 - Settings › Communication › "Watermark"== | ==Prototype: Sprint 6 › Communication settings › "Watermark"== |

### UI Components / Field Specification

| Field / Component | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Set value | Button on the list | — | — | FR-014; BR-001; BR-013 | Opens the set value form: Applicable level, All, Apply to and the setting's value. |
| Applicable level | Select | Yes | Empty | VAL-001; BR-001 | Country, Brand or Centre. Changing the level changes the Apply to list. |
| All | Switch | — | Off | BR-001 | When on, applies to every item of the selected level within the user's scope; Apply to cannot be selected. |
| Apply to | Multi-select with search and Select all | Yes when All is off | Empty | VAL-001; BR-001; BR-009 | List of countries, brands or centres of the selected level, within the user's scope. Items that already have a setting can still be selected; saving overwrites. |
| See impact | Button in the Set value form | — | Shown when the applicable level is Country or Brand | BR-008 | Shows the number and list of centres whose value will change: Centre, From, To. Not saved. |
| =="Watermark"== | Switch | — | Off | BR-021 | ==When on, shows the "Watermark" image field and the preview.== |
| =="Watermark" image== | File upload; Upload PNG / Replace PNG, Remove PNG buttons | Yes when on | Empty | VAL-005; BR-021 | ==Accepts only .png files. When an image is uploaded, shows the image and file name, the button changes to Replace PNG, and a Remove PNG button is added. Note: “PNG up to 2 MB. Transparent background recommended, width 500–1000 px.”== |
| Preview | Sample photo | — | — | FR-017; BR-020 | ==Shows a sample photo with the "Watermark" image in the bottom-right corner; note “Bottom-right corner · 15% of photo width · opacity 30%”.== |
| Change log | Button on each row, including the All other centres row | — | — | FR-018; BR-004 | Opens the list of changes of the row, newest first: When, Activity, From, To, Note, By. |
| Restore to default | Item in the row menu; button when several rows are selected | — | Shown when the applicable level is not Default | FR-019; BR-022; VAL-002 | Opens a confirmation dialog with the default value, the number and list of affected centres, and the Cancel, Restore to default buttons. |
| Remove | Button on the row + confirmation dialog | — | Shown only when the applicable level is Centre | FR-019; BR-011; VAL-002 | Removes the centre's own setting; the centre follows the next level up. Cancel, Remove buttons. |
| Search, Country / Brand / Centre / Level filters | Search box; select | — | All countries; All brands; All centres; All levels | BR-006 | Filters the list. |
| All other centres | Default row, Update button | — | Default value | BR-007; VAL-003 | Update opens the dialog to update the default value. |
| View | Centre name; item in the row menu | — | — | BR-006 | Opens the details: Country, Brand, Centre, value, applicable level, set by, last updated. |
| Confirmation step | Confirmation dialog | — | — | BR-008 | Back, Confirm buttons. |

### Data and Audit

| ID | Requirement |
|---|---|
| DATA-003 | ==Stores the "Watermark" setting by applied level and item (country, brand, centre): on / off, "Watermark" image (PNG file, file name), changed by, changed at. Stores the centre's Restored to default status (BR-022). On Remove, deletes the Centre-level record (BR-011). Records history per BR-004; history values include the status and the "Watermark" image file name. Stores the default value: on / off, "Watermark" image (PNG file, file name) when on, changed by, changed at; records history per BR-007.== |

### Acceptance Criteria

| AC ID | Given | When | Then | Related Rules |
|---|---|---|---|---|
| AC-029 | ==Country Singapore has centres C1, C2, C3, with no Brand- or Centre-level setting; Allow photo download of C1 is on.== | ==The HQ Admin chooses the Country level, selects Singapore, turns "Watermark" on, uploads “logo.png” and saves; a C1 parent downloads a photo from a post.== | ==C1, C2, C3 show On · PNG · logo.png, level Country: Singapore; the downloaded photo has logo.png; the photo in the post has no "Watermark"; the history has a change row for each centre.== | FR-013; FR-014; BR-001; BR-020; BR-004; DATA-003  |
| AC-030 | ==The HQ Admin is turning "Watermark" on.== | Uploads “logo.png”. | ==The "Watermark" image field shows the image and the name logo.png, Replace PNG and Remove PNG buttons; the preview shows logo.png.== | FR-017; BR-020  |
| AC-031 | ==The HQ Admin turns "Watermark" on.== | Saves without uploading an image; then uploads “logo.jpg”; then uploads “big.png” of 3 MB. | Attempt 1: not saved, shows “Upload a PNG image.” Attempt 2: file rejected, shows “Choose a valid PNG image.” Attempt 3: file rejected, shows “The PNG image must be 2 MB or smaller.” | VAL-005; BR-021  |
| AC-032 | ==C1 has "Watermark" “logo.png” on at the Centre level.== | The HQ Admin selects Replace PNG, uploads “logo-tampines.png” and saves; a C1 parent downloads the photo again. | The downloaded photo has the new logo; the history has a row: old value On · PNG · logo.png, new value On · PNG · logo-tampines.png. | FR-014; FR-018; BR-020; BR-004  |
| AC-033 | ==C1 has "Watermark" on at the Centre level; the default value is Off.== | ==The HQ Admin selects Restore to default on the C1 row and confirms; a C1 parent downloads a photo.== | ==The C1 row stays in the list, shows Off, level Default; the downloaded photo has no "Watermark"; the Change log has an Update row with Note “Restored to default”.== | FR-019; BR-022; BR-004; DATA-003  |
| AC-034 | Singapore is set at Country level to “logo-bba.png”; brand B1 is set at Brand level to “logo-b1.png”; C1 of B1 is set at Centre level to “logo-c1.png”; C2 of B1 has no Centre-level setting; C3 of brand B2, where neither B2 nor C3 has a setting. All three centres belong to Singapore and have Allow photo download on. | Parents of C1, C2, C3 download photos. | C1's photo has logo-c1.png (Centre level); C2's photo has logo-b1.png (Brand level); C3's photo has logo-bba.png (Country level). | BR-023; BR-005; BR-020 |
| AC-035 | As in AC-034. | The HQ Admin selects Remove on the C1 row and confirms; a C1 parent downloads the photo again. | C1 shows On · PNG · logo-b1.png, level Brand: B1; the downloaded photo has logo-b1.png; the Change log has an Update row, Note “Follows the level above”. | FR-019; BR-011; BR-023; BR-004 |
| AC-036 | As in AC-034. | The HQ Admin selects the Country level, selects Singapore, uploads “logo-new.png” and selects See impact. | See impact shows 1 centre: C3, from logo-bba.png to logo-new.png; C1, C2 are not in the list; not saved. | FR-014; BR-008; BR-023 |

## 6.4 BBA-180: US-004 - Allow post likes setting

### User Story

As an HQ Admin, I want to turn on / off parents liking posts for a whole country, for individual brands or for individual centres, so that communication with parents follows each location's habits.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-020 | View the list of centres' Allow post likes settings; search and filter the list. |
| FR-021 | Set or set again the Allow post likes setting at Country, Brand or Centre level; preview the affected centres (See impact). |
| FR-022 | View the details of a centre's Allow post likes setting. |
| FR-023 | Update the default value of the Allow post likes setting. |
| FR-024 | View the change history of the Allow post likes setting for each row (Change log). |
| FR-025 | Restore the Allow post likes setting of one or more centres to the default value (Restore to default), or remove a centre's own setting so the centre follows the next level up (Remove). |

### Functional Flow - Main

1\. ==The HQ Admin opens Settings › Communication › Allow post likes. The system shows the value and the applied level (Set at) of each centre (FR-020).==
2\. ==The HQ Admin selects Set value, chooses the applied level (Country, Brand or Centre), selects one or more items or turns on All, turns the switch on / off and selects Save (FR-021, BR-001).==
3\. ==The system shows a confirmation step; the HQ Admin selects Confirm. The system saves the value, overwrites any old value, and writes the Change log (FR-021, BR-008, BR-009, BR-004).==

### Functional Flow - Alternative

1\. ==For the Country or Brand level, the HQ Admin selects See impact before saving. The system shows the centres whose value will change (FR-021, BR-008).==
2\. ==The HQ Admin selects Update on the All other centres row to change the default value (FR-023, BR-007).==
3\. ==The HQ Admin selects Remove on a row with a Centre-level setting, or Restore to default on one or more rows, then confirms. The system removes the specific setting or returns the centre to the default value and writes the Change log (FR-025, BR-011, BR-025, BR-004).==
4\. ==The HQ Admin searches and filters the list; selects View to see the details or Change log to see the history of a row (FR-020, FR-022, FR-024, BR-006, BR-004).==

### Functional Flow - Exceptions

1\. ==Level or item not selected, or the user has no permission for the selected item. The system does not save and shows an error (VAL-001, VAL-002).==
2\. The setting is changed by someone else while being edited. The system does not save and shows an error (BR-010).
3\. The default value is updated but the value is unchanged. The system does not save and shows an error (VAL-003).

### Business Rules

| BR ID | Rule |
|---|---|
| BR-024 | When on, parents can like posts dated from the enable date; when off, no post has the like button. The enable date is determined per BR-002. |
| BR-025 | Restore To Default on one or more centre rows: the centre uses the default value (initially: post likes not allowed), Set at is Default; applies only to that centre. The system asks for confirmation first. |
| BR-026 | Allow post likes follows BR-001 and BR-004 to BR-013. |

### UI References

| Screen ID / Version | Reference / Link |
|---|---|
| BBA-180: UI-US-004-01 - Settings › Communication › Allow post likes |  |

### UI Components / Field Specification

| Field / Component | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Set value | Button on the list | — | — | FR-021; BR-001; BR-013 | Opens the set value form: Applicable level, All, Apply to and the setting's value. |
| Applicable level | Select | Yes | Empty | VAL-001; BR-001 | Country, Brand or Centre. Changing the level changes the Apply to list. |
| All | Switch | — | Off | BR-001 | When on, applies to every item of the selected level within the user's scope; Apply to cannot be selected. |
| Apply to | Multi-select with search and Select all | Yes when All is off | Empty | VAL-001; BR-001; BR-009 | List of countries, brands or centres of the selected level, within the user's scope. Items that already have a setting can still be selected; saving overwrites. |
| See impact | Button in the Set value form | — | Shown when the applicable level is Country or Brand | BR-008 | Shows the number and list of centres whose value will change: Centre, From, To. Not saved. |
| Allow post likes | Switch | — | On | BR-024 | On applies to posts from the enable date; off applies to all posts. |
| Change log | Button on each row, including the All other centres row | — | — | FR-024; BR-004 | Opens the list of changes of the row, newest first: When, Activity, From, To, Note, By. |
| Restore to default | Item in the row menu; button when several rows are selected | — | Shown when the applicable level is not Default | FR-025; BR-025; VAL-002 | Opens a confirmation dialog with the default value, the number and list of affected centres, and the Cancel, Restore to default buttons. |
| Remove | Button on the row + confirmation dialog | — | Shown only when the applicable level is Centre | FR-025; BR-011; VAL-002 | Removes the centre's own setting; the centre follows the next level up. Cancel, Remove buttons. |
| Search, Country / Brand / Centre / Level filters | Search box; select | — | All countries; All brands; All centres; All levels | BR-006 | Filters the list. |
| All other centres | Default row, Update button | — | Default value | BR-007; VAL-003 | Update opens the dialog to update the default value. |
| View | Centre name; item in the row menu | — | — | BR-006 | Opens the details: Country, Brand, Centre, value, applicable level, set by, last updated. |
| Confirmation step | Confirmation dialog | — | — | BR-008 | Back, Confirm buttons. |

### Data and Audit

| ID | Requirement |
|---|---|
| DATA-004 | Saves the Allow post likes setting by applicable level and item (country, brand, centre): value, changed by, time. Saves the enable date per centre (BR-024). Saves likes: post, parent, time. Saves the Restored to default status of the centre (BR-025). On Remove, deletes the Centre-level record (BR-011). Records history per BR-004. Saves the default value: value, changed by, time; records history per BR-007. |

### Acceptance Criteria

| AC ID | Given | When | Then | Related Rules |
|---|---|---|---|---|
| AC-037 | Country Singapore has centres C1, C2, C3; no centre has a Centre-level setting. | The HQ Admin selects the Country level, selects Singapore, turns Allow post likes on and saves. | C1, C2, C3 show On, level Country: Singapore; the history has a change row for each centre. | FR-020; FR-021; FR-024; BR-001; BR-004; DATA-004 |
| AC-038 | C1 was turned on on 21/12/2026. C1 has posts dated 20/12 and 22/12. | A parent of C1 opens both posts on 22/12. | The 22/12 post has the like button; the 20/12 post does not. | FR-021; BR-024 |
| AC-039 | As AC-038; C1 is turned off on 25/12/2026. | A parent of C1 opens the 22/12 post on 26/12. | The 22/12 post has no like button. | BR-024 |
| AC-040 | C1 has Allow post likes = On at Centre level; the default value is Off. | The HQ Admin selects Restore to default on the C1 row and confirms. | The C1 row remains in the list, shows Off, level Default; no C1 post has the like button; the Change log has an Update row, Note “Restored to default”. | FR-025; BR-025; BR-004; DATA-004 |

## 6.5 BBA-180: US-005 - Receive notifications (Push notifications)

### User Story

As a parent, I want to receive notifications via App, via Email or both, so that I receive notifications in the way that suits me.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-026 | Turn receiving notifications via App on / off. |
| FR-027 | Turn receiving notifications via Email on / off. |
| FR-028 | ==Record the App and Email settings the parent chooses in the Parents App in the parent's Contact on EMS.== |
| FR-029 | View the number of unread notifications. |

### Functional Flow - Main

1\. ==The parent opens Settings in the Parents App and turns App and Email on / off. EMS records the App and Email status in the parent's Contact (FR-026, FR-027, FR-028, BR-027, BR-029).==
2\. ==When Email is on, the Parents App shows the email in the parent's Contact on EMS, which cannot be edited. The system saves each change immediately and shows “Settings saved.” (FR-027, BR-029, BR-030).==

### Functional Flow - Alternative

1\. ==The parent turns both App and Email off. Receive notifications during a time window is turned off and cannot be changed; when App or Email is turned on again, it stays Off (BR-028, BR-035).==

### Functional Flow - Exceptions

1\. ==The parent's Contact has no email. The system does not send email (BR-029).==

### Business Rules

| BR ID | Rule |
|---|---|
| BR-027 | “App” is On by default. App on: notifications are shown on the phone screen. App off: notifications are not shown on the phone screen. Whether App and Email are on or off, notifications are still in the Parents App notification list and counted in the number of unread notifications. |
| BR-028 | When the parent turns off both “App” and “Email”, “Receive notifications during a time window” is also turned off and cannot be changed; the system keeps the saved time windows. When the parent turns App or Email on again, “Receive notifications during a time window” stays Off and does not turn on automatically; when the parent turns it on again, the saved time windows are used. |
| BR-029 | “Email” is Off by default. The parent turns App and Email on / off separately; one or both can be on. Email on: notifications are sent to the email in the parent's Contact in EMS; the Parents App only displays the email, which cannot be edited. When the Contact has no email, the system does not send email. |
| BR-030 | Each change on the settings screen is saved as soon as the parent makes it; there is no save button. After saving, the system shows “Settings saved.” Invalid values are not saved. |

### Validation Rules

| VAL ID | Condition | System Response |
|---|---|---|

### UI References

| Screen ID / Version | Reference / Link |
|---|---|
| BBA-180: UI-US-005-01 - Parents App › Settings |  |

### UI Components / Field Specification

| Field / Component | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| App | Switch | — | On | BR-027; BR-028 | When both App and Email are off, Receive notifications during a time window is also turned off and cannot be changed. |
| Email | Switch | — | Off | BR-028; BR-029 | When on, shows the Email address field. |
| Email address | Display only | — | Email in the parent's Contact in EMS | BR-029 | Cannot be edited in the Parents App. |
| Unread notifications | Number badge | — | — | FR-029; BR-027 | Shown when the parent opens the Parents App. |

### Data and Audit

| ID | Requirement |
|---|---|
| DATA-005 | ==Stores the notification settings in the parent's Contact: App on / off (In the app), Email on / off (By email), changed at. The email used for notifications is read from the parent's Contact, not stored separately.== |

### Acceptance Criteria

| AC ID | Given | When | Then | Related Rules |
|---|---|---|---|---|
| AC-041 | The parent turns off App and Email; the Parents App has 2 unread notifications. | The centre sends an announcement; the parent opens the Parents App. | The announcement is not shown on the phone screen; the announcement is in the notification list; the number of unread notifications is 3. | FR-026; FR-029; BR-027; DATA-005 |
| AC-042 | Receive notifications during a time window is on, time window 06:00–09:00; App on, Email off. | The parent turns App off, then turns App on again. | When off: Receive notifications during a time window is off and cannot be changed. When App is on again: Receive notifications during a time window stays Off; when the parent turns it on, the 06:00–09:00 time window is still there. | BR-028; BR-035 |
| AC-043 | App on, Email off; the parent's Contact has the email rachel.tan@example.com. | The parent turns Email on; the centre sends an announcement. | The Email address field shows rachel.tan@example.com and cannot be edited; the announcement is shown on the phone screen and sent to rachel.tan@example.com. | FR-026; FR-027; BR-029; DATA-005 |
| AC-044 | The parent's Contact has no email. | The parent turns Email on; the centre sends an announcement. | No email is sent; the announcement is in the Parents App notification list. | BR-029 |
| AC-045 | ==App on, Email off.== | ==The parent turns App off and Email on in the Parents App; the HQ Admin opens the parent's Contact on EMS.== | ==The Contact shows In the app Off, By email On.== | FR-028; DATA-005  |

## 6.6 BBA-180: US-006 - Choose notification types

### User Story

As a parent, I want to turn each notification type on / off, so that I only receive notifications of the types I care about.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-030 | Turn each notification type on / off. |
| FR-031 | ==Record the on / off status of each notification type the parent chooses in the Parents App in the parent's Contact on EMS.== |

### Functional Flow - Main

1\. The parent opens Settings in the Parents App. The system shows the notification types and the on / off status of each type (FR-030, BR-031).
2\. ==The parent turns a type on / off. The system saves immediately and shows “Settings saved.”; EMS records the status of that type in the parent's Contact (FR-030, FR-031, BR-030).==

### Functional Flow - Alternative

1\. App and Email are both off. The notification type switches cannot be changed; the system keeps the saved status of each type (BR-034).

### Functional Flow - Exceptions

==None.==

### Business Rules

| BR ID | Rule |
|---|---|
| BR-031 | There are six notification types: Routines, Fees, Messages, Announcements, Surveys & Consents, Approvals. Each type is On by default. |
| BR-032 | When the parent turns a type off, notifications of that type are not shown on the phone screen and are not sent by email; the notifications are still in the Parents App notification list and counted in the number of unread notifications. |
| BR-033 | Notifications of a type that is on are shown and sent according to the App, Email and Receive notifications during a time window settings. |
| BR-034 | Notification type switches can only be changed when App or Email is on. When App and Email are both off, the system keeps the saved status of each type; when App or Email is turned on again, each type keeps its previous status. |

### UI References

| Screen ID / Version | Reference / Link |
|---|---|
| BBA-180: UI-US-005-01 - Parents App › Settings |  |

### UI Components / Field Specification

| Field / Component | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Notification types | Switch group, one switch per type: Routines, Fees, Messages, Announcements, Surveys & Consents, Approvals | — | On | BR-031; BR-034 | Cannot be changed when App and Email are both off. |

### Data and Audit

| ID | Requirement |
|---|---|
| DATA-006 | ==Stores the on / off status of each notification type in the parent's Contact, changed at.== |

### Acceptance Criteria

| AC ID | Given | When | Then | Related Rules |
|---|---|---|---|---|
| AC-046 | The parent has not changed any notification type. | The parent opens Settings in the Parents App. | Six types are shown: Routines, Fees, Messages, Announcements, Surveys & Consents, Approvals; all On. | FR-030; BR-031 |
| AC-047 | App on, Email on; Fees off, Messages on; the Parents App has 0 unread notifications. | The centre issues an invoice and sends a message to the parent. | The invoice notification is not shown on the phone screen, is not sent by email, and is in the notification list; the message notification is shown on the phone screen and sent to the email; the number of unread notifications is 2. | FR-030; BR-032; BR-033 |
| AC-048 | ==Messages on; Receive notifications during a time window on with time window 21:00–23:00.== | The centre sends a message at 22:00. | ==The notification does not appear on the phone screen and is in the notification list.== | BR-033; BR-037  |
| AC-049 | App on, Email off; Fees off, the other types on. | The parent turns App off, then turns App on again. | When off: the notification type switches cannot be changed. When on again: Fees Off, the other types On. | BR-034 |
| AC-050 | Routines is on. | The parent turns Routines off. | “Settings saved.” is shown; Routines shows Off. | FR-030; BR-030; DATA-006 |
| AC-051 | ==All notification types are On.== | ==The parent turns Fees off in the Parents App; the HQ Admin opens the parent's Contact on EMS.== | ==The Contact shows Fees Off, the other types On.== | FR-031; DATA-006  |

## 6.7 BBA-180: US-007 - Receive notifications during a time window

### User Story

As a parent, I want to choose time windows during which notifications are not shown on the phone screen, so that I am not disturbed at those times.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-032 | Turn Receive notifications during a time window on / off. |
| FR-033 | Add or delete time windows during which notifications are not shown. |

### Functional Flow - Main

1\. The parent turns on Receive notifications during a time window (FR-032, BR-035).
2\. The parent enters the start time and end time of the time window. The system saves immediately (FR-033, BR-036, BR-030).

### Functional Flow - Alternative

1\. ==The parent selects Add time window and enters the times of the new time window, or deletes a time window; a time window cannot be deleted when only one remains (FR-033, BR-036).==
2\. App and Email are both off. Receive notifications during a time window is off and cannot be changed (FR-032, BR-028, BR-035).

### Functional Flow - Exceptions

1\. ==A time window is missing a start time or end time, the start time is not before the end time, or the time windows overlap. The system does not save and shows an error (VAL-006).==

### Business Rules

| BR ID | Rule |
|---|---|
| BR-035 | Receive notifications during a time window is Off by default; it can only be changed when App or Email is on. Turning App or Email on does not turn Receive notifications during a time window on automatically. |
| BR-036 | ==The parent enters the start time and end time of each time window; there is no default time window. The start time must be before the end time on the same day; a time window cannot run into the next day. Time windows must not overlap. There is always at least one time window: when only one remains, it cannot be deleted.== |
| BR-037 | When on, notifications arising within a saved time window are not shown on the phone screen and are not sent by email; the notifications are still in the Parents App notification list and counted in the number of unread notifications. Outside the saved time windows, notifications are shown and sent according to the App and Email settings. |

### Validation Rules

| VAL ID | Condition | System Response |
|---|---|---|
| VAL-006 | ==Receive notifications during a time window is on but a time window is missing a start time or end time; the start time is not before the end time; or the time windows overlap.== | ==Not saved. Shown under the time window list: “Enter a start time and an end time.”; “The start time must be before the end time.”; “The time windows overlap. Edit or delete a time window.”== |

### UI References

| Screen ID / Version | Reference / Link |
|---|---|
| BBA-180: UI-US-005-01 - Parents App › Settings |  |

### UI Components / Field Specification

| Field / Component | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Receive notifications during a time window | Switch | — | Off | BR-028; BR-035 | Cannot be changed when App and Email are both off. Turning App or Email on does not turn this switch on automatically. |
| Time windows | List | Yes when on | One empty time window | BR-036 | ==Each row has Start time, End time and a delete time window button; the delete button is hidden when only one time window remains.== |
| Start time / End time | Time picker | Yes when on | Empty | VAL-006; BR-036 | — |
| Add time window | Button | — | — | FR-033 | Adds a new time window row. |

### Data and Audit

| ID | Requirement |
|---|---|
| DATA-007 | Saves Receive notifications during a time window per parent: on / off, the time windows (start time, end time), time of change. Keeps the saved time windows when App and Email are both off (BR-028). |

### Acceptance Criteria

| AC ID | Given | When | Then | Related Rules |
|---|---|---|---|---|
| AC-052 | App is on. | ==The parent turns Receive notifications during a time window on, enters time window 12:00–13:30, selects Add time window, enters 21:00–23:00.== | ==Two time windows 12:00–13:30 and 21:00–23:00 are saved; there are no Morning, Noon, Afternoon time windows.== | FR-033; BR-036  |
| AC-053 | The parent adds the time window 06:00–09:00 and saves. | Notifications arrive at 07:30 and at 09:30. | The 07:30 notification is not shown on the phone screen and is in the notification list; the 09:30 notification is shown on the phone screen. | FR-032; FR-033; BR-037; DATA-007 |
| AC-054 | ==The parent adds time window 21:00–23:00 and saves.== | A notification arrives at 22:30. | ==The notification does not appear on the phone screen and is in the notification list.== | BR-036; BR-037  |
| AC-055 | The parent adds a time window. | ==Enters start time 21:00, end time 07:00.== | ==Not saved; shows “The start time must be before the end time.”== | VAL-006; BR-036  |
| AC-056 | The parent has the time window 12:00–14:00. | Adds the time window 13:00–15:00. | Not saved; shows “The time windows overlap. Edit or delete a time window.” | VAL-006; BR-036 |
| AC-057 | ==The parent has one time window 21:00–23:00; Email on.== | Opens the time window list; a notification arrives at 22:30. | ==The time window has no delete button; no notification email is sent at 22:30.== | BR-036; BR-037  |

# 7. Glossary

| Term | Definition in this FRS |
|---|---|
| Post | A class update, Gallery photo or announcement sent to parents in the Parents App. |
| Enable date | The date the centre's Allow photo download or Allow post likes setting most recently changed from Off to On (BR-002). |
| Applicable level (Set at) | The level of the setting applied to the centre: Centre, Brand, Country or Default. |
| Remove | Removes the Centre-level setting; the centre follows the next level up that has a setting (BR-011). |
| Restore to default | Returns the centre to the default value, ignoring the current Country and Brand settings, until that level is set again. |
| See impact | The list of centres whose value will change if the setting is saved; preview only, nothing is saved (BR-008). |
| Change log | The change history of each row in the settings list (BR-004). |
| Photo download period | The number of hours or days during which parents can still download the photos of a post, counted from the posting time (BR-015). |
| Receive notifications during a time window | The time windows the parent chooses during which notifications are not shown on the phone screen; notifications remain in the Parents App. |
| Notification types | Groups of notifications by content: Routines, Fees, Messages, Announcements, Surveys & Consents, Approvals. The parent turns each type on / off. |
| =="Watermark"== | A PNG image (usually a logo) added to photos parents download from posts; the photos in posts do not change.  |

# 8. Appendix

## 8.1 Settings list

| Setting | Where set | Type | Default |
|---|---|---|---|
| Allow photo download | Web, by country / brand / centre | Switch | Not allowed |
| Photo download period | Web, by country / brand / centre | Number input + unit Hours / Days | 7 Days |
| =="Watermark"== | Web, by country / brand / centre | ==Switch + "Watermark" image (PNG)== | Off  |
| Allow post likes | Web, by country / brand / centre | Switch | Not allowed |
| Receive notifications | Parents App, by parent | App switch + Email switch; email taken from the Contact | App On, Email Off |
| Notification types | Parents App, by parent | Six switches, one per type | On |
| Receive notifications during a time window | Parents App, by parent | Switch + time window list (start / end time) | Off |
