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

Each BBA country and centre shares content with parents in its own way. BBA-180 lets the HQ Admin configure four separate settings on the web: allow photo download, allow post likes, link validity period and watermark on downloaded photos. Photo download, post likes and link validity period are set at Country or Centre level; Watermark is set at Country, Brand or Centre level. The more specific level takes priority: Centre, Brand (Watermark only), Country, Default. Setting an item that already has a setting again overwrites the old value with the new one. The photo download and post like settings apply to posts from the enable date; when off, the function is unavailable on all posts. When a centre no longer needs its own setting, Remove returns the centre to the next level up, and Restore to default returns the centre to the system default. Every change is recorded in the Change log.

In the Parents App, parents configure their own account: receive notifications via App, via Email or both, the notification types they want to receive and receive notifications during a time window.

# 3. Scope

| In Scope | Out of Scope |
|---|---|
| **Web:** four separate settings, set at Country or Centre level, with an additional Brand level for Watermark only: allow photo download, allow post likes (applied to posts from the enable date), link validity period in hours or days, watermark as a PNG image on downloaded photos; settings list with search and filters; view details; update the default value; preview the affected centres (See impact); remove a centre's own setting (Remove); restore the settings of one or more centres to default (Restore to default); change history of each row (Change log). Parents **App:** parents turn on / off receiving notifications via App, via Email or both; turn each notification type on / off; turn on / off receiving notifications during a time window with one or more custom time windows. | Who may post and post approval before publishing. Video and attachment limits. Announcement and inquiry categories. Operating hours, out-of-hours auto-reply. School Admin alerts. Posting class updates, Gallery, announcements, messages. Roles & permissions. Settings screen in the Centre Director App. Web settings at levels other than Country and Centre, except the Brand level of Watermark. |

# 4. Actors, Roles and Access

| Actor | Scope | Permissions / Responsibilities |
|---|---|---|
| HQ Admin | All countries and centres. | View, set, Remove and Restore to default all communication settings on the web; update the default value; view the change history. |
| Centre Director | Their own centre. | View the centre's settings; set again, Remove and Restore to default Centre-level settings when granted permission (BR-013). |
| Parent (Parents App) | Their own account. | Download photos and like posts according to the centre's settings; open shared links within the validity period; turn personal settings on / off in the Parents App. |
| Teacher | Their own class. | Opens shared links within the validity period. |
| System | All centres. | Applies the settings to each post and each link by centre, adds the watermark to downloaded photos, applies the parent's settings to the Parents App, records the history. |

# 5. Feature Overview and Breakdown

| Module | Feature | Description | User Story |
|---|---|---|---|
| **Communication settings** | Allow photo download | Turn photo download on / off at Country or Centre level; applies to posts from the enable date; Remove, Restore to default; change history. | US-001 · BBA-180 |
| **Communication settings** | Link validity period | Validity period in hours or days for every link the school shares, set at Country or Centre level; Remove, Restore to default; change history. | US-002 · BBA-180 |
| **Communication settings** | Watermark on downloaded photos | Turn on / off a PNG watermark on photos downloaded from posts and from shared download links, at Country, Brand or Centre level; upload the watermark image and preview; Remove, Restore to default; change history. | US-003 · BBA-180 |
| **Communication settings** | Allow post likes | Turn post likes on / off at Country or Centre level; applies to posts from the enable date; Remove, Restore to default; change history. | US-004 · BBA-180 |
| **Parents App** | Receive notifications | Parents turn receiving notifications via App and via Email on / off separately; one or both can be on. | US-005 · BBA-180 |
| **Parents App** | Notification types | Parents turn each notification type on / off: Routines, Fees, Messages, Announcements, Surveys & Consents, Approvals. | US-006 · BBA-180 |
| **Parents App** | Receive notifications during a time window | Parents add one or more custom time windows during which notifications are not shown on the phone screen. | US-007 · BBA-180 |

# 6. Functional Requirements by User Story

## 6.1 BBA-180: US-001 - Allow photo download setting

### User Story

As an HQ Admin, I want to turn on / off parents downloading photos from posts for a whole country or for individual centres, so that photos are downloaded according to each location's rules.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-001 | View the list of centres' Allow photo download settings; search and filter the list. |
| FR-002 | Set or set again the Allow photo download setting at Country or Centre level; preview the affected centres (See impact). |
| FR-003 | View the details of a centre's Allow photo download setting. |
| FR-004 | Update the default value of the Allow photo download setting. |
| FR-005 | View the change history of the Allow photo download setting for each row (Change log). |
| FR-006 | Restore the Allow photo download setting of one or more centres to the default value (Restore to default), or remove a centre's own setting so the centre follows the next level up (Remove). |

### Functional Flow - Main

1\. The HQ Admin opens Settings › Communication › Allow photo download. The system displays each centre's value and applicable level (Set at) (FR-001).
2\. The HQ Admin selects Set value, selects the applicable level (Country or Centre), selects one or more items of that level or turns on All. The HQ Admin turns the switch on / off. For the Country level, the HQ Admin can select See impact to preview the affected centres. The HQ Admin selects Save; the system shows the confirmation step; the HQ Admin selects Confirm (FR-002, BR-001, BR-005, BR-008).
3\. The system saves the value for the selected items, overwriting the old value if any. When a centre changes from Off to On, the enable date is the save date. The system records the history (FR-002, BR-002, BR-009, BR-004).
4\. The HQ Admin selects Change log on a row. The system displays the changes of that row, newest first (FR-005, BR-004).

### Functional Flow - Alternative

1\. The HQ Admin selects the Country level and a country. The system applies the value to every centre of that country, except centres with a Centre-level setting (FR-002, BR-001, BR-005).
2\. A parent opens a post dated on or after the enable date while the centre's setting is on. The Parents App shows the photo download function (BR-002).
3\. A parent opens a post dated before the enable date, or the centre's setting is off. The Parents App does not show the photo download function (BR-002).
4\. The HQ Admin selects Restore to default on one row, or selects several rows and then Restore to default. The system shows a confirmation dialog with the default value and the affected centres. The HQ Admin confirms; the selected centres use the default value, the rows remain in the list with level Default; the system records the Change log (FR-006, BR-003, BR-004).
5\. The HQ Admin selects Cancel in the confirmation dialog. The system closes the dialog and does not change the setting (FR-006).
6\. The HQ Admin searches and filters by country, centre, applicable level (FR-001, BR-006).
7\. The HQ Admin selects the centre name or View on a row. The system displays the centre's setting details (FR-003).
8\. The HQ Admin selects Update on the All other centres row, selects the new value and selects Save. The system shows the number of affected centres; the HQ Admin selects Confirm. The system saves the default value and records the history (FR-004, BR-007, BR-008).
9\. The HQ Admin sets again a country or centre that already has a setting. The system overwrites the old value, does not create another record, and records the old and new values in the Change log (FR-002, BR-009, BR-004).
10\. The HQ Admin selects Remove on a row with a Centre-level setting. The system shows a confirmation dialog; the HQ Admin confirms. The system removes the centre's own setting, the centre follows the next level up (Country or Default); the system records the Change log (FR-006, BR-011, BR-004).

### Functional Flow - Exceptions

1\. No applicable level selected, no item selected and All not turned on, or the user has no permission for the selected items. The system does not save and shows an error (VAL-001).
2\. The user has no permission to Remove or Restore to default the selected centre's setting. The system makes no change and shows an error (VAL-002).
3\. The setting is changed by someone else while being edited. The system does not save and shows an error (BR-010).
4\. The default value is updated but the value is unchanged. The system does not save and shows an error (VAL-003).

### Business Rules

| BR ID | Rule |
|---|---|
| BR-001 | Settings are saved by Apply To: one level (Country or Centre; Watermark also has Brand) and one, several or All items of that level. All applies to every item of that level, including items created after saving; within the same level, the setting of a specific item takes priority over the All setting. |
| BR-002 | When on, parents can download photos of posts dated from the enable date; when off, photos of all posts cannot be downloaded. The enable date is the date the value applied to the centre changes from Off to On; changing level while the value stays On keeps the enable date. This rule also applies to photos downloaded from download links (BR-016). |
| BR-003 | Restore To Default on one or more centre rows: the centre uses the default value (initially: photo download not allowed), Set at is Default; applies only to that centre. The system asks for confirmation first. |
| BR-004 | Every change to a centre's value or Set at, and every default update, is recorded in the Change log: When, Activity (Setting or Update), From, To (value with Set at), Note, By. Note is “Follows the level above” for Remove and “Restored to default” for Restore To Default. The Change log is view-only; it cannot be edited or deleted. |
| BR-005 | Each centre uses the value of the nearest level with a setting, checked in order: Centre → Brand (Watermark only) → Country → default. The centre's Set at is that level. |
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
|  |  |  |

### UI References

| Screen ID / Version | Reference / Link |
|---|---|
| BBA-180: UI-US-001-01 - Settings › Communication › Allow photo download |  |

### UI Components / Field Specification

| Field / Component | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Set value | Button on the list | — | — | FR-002; BR-001; BR-013 | Opens the set value form: Applicable level, All, Apply to and the setting's value. |
| Applicable level | Select | Yes | Empty | VAL-001; BR-001 | Country or Centre. Changing the level changes the Apply to list. |
| All | Switch | — | Off | BR-001 | When on, applies to every item of the selected level within the user's scope; Apply to cannot be selected. |
| Apply to | Multi-select with search and Select all | Yes when All is off | Empty | VAL-001; BR-001; BR-009 | List of countries or centres of the selected level, within the user's scope. Items that already have a setting can still be selected; saving overwrites. |
| See impact | Button in the Set value form | — | Shown when the applicable level is Country | BR-008 | Shows the number and list of centres whose value will change: Centre, From, To. Not saved. |
| Allow photo download | Switch | — | On | BR-002 | On applies to posts from the enable date; off applies to all posts. |
| Change log | Button on each row, including the All other centres row | — | — | FR-005; BR-004 | Opens the list of changes of the row, newest first: When, Activity, From, To, Note, By. |
| Restore to default | Item in the row menu; button when several rows are selected | — | Shown when the applicable level is not Default | FR-006; BR-003; VAL-002 | Opens a confirmation dialog with the default value, the number and list of affected centres, and the Cancel, Restore to default buttons. |
| Remove | Button on the row + confirmation dialog | — | Shown only when the applicable level is Centre | FR-006; BR-011; VAL-002 | Removes the centre's own setting; the centre follows the next level up. Cancel, Remove buttons. |
| Search, Country / Centre / Level filters | Search box; select | — | All countries; All centres; All levels | BR-006 | Filters the list. |
| All other centres | Default row, Update button | — | Default value | BR-007; VAL-003 | Update opens the dialog to update the default value. |
| View | Centre name; item in the row menu | — | — | BR-006 | Opens the details: Country, Centre, value, applicable level, set by, last updated. |
| Confirmation step | Confirmation dialog | — | — | BR-008 | Back, Confirm buttons. |

### Data and Audit

| ID | Requirement |
|---|---|
| DATA-001 | Saves the Allow photo download setting by applicable level and item (country, centre): value, changed by, time. Saves the enable date per centre (BR-002). Saves the Restored to default status of the centre (BR-003). On Remove, deletes the Centre-level record (BR-011). Records history per BR-004. Saves the default value: value, changed by, time; records history per BR-007. |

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

## 6.2 BBA-180: US-002 - Link validity period setting

### User Story

As an HQ Admin, I want to set a validity period for links the school shares, for a whole country or for individual centres, so that photo and post links can only be opened within the allowed time.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-007 | View the list of centres' link validity periods; search and filter the list. |
| FR-008 | Set or set again the link validity period at Country or Centre level; preview the affected centres (See impact). |
| FR-009 | View the details of a centre's link validity period. |
| FR-010 | Update the default value of the link validity period. |
| FR-011 | Share a link with a parent or teacher; view the shared links and their expiry times. |
| FR-012 | View the change history of the link validity period for each row (Change log). |
| FR-013 | Restore the link validity period of one or more centres to the default value (Restore to default), or remove a centre's own setting so the centre follows the next level up (Remove). |

### Functional Flow - Main

1\. The HQ Admin opens Settings › Communication › Link validity period. The system displays each centre's value and applicable level (Set at) (FR-007).
2\. The HQ Admin selects Set value, selects the applicable level (Country or Centre), selects one or more items of that level or turns on All. The HQ Admin enters a number and selects the unit Hours or Days. For the Country level, the HQ Admin can select See impact to preview the affected centres. The HQ Admin selects Save; the system shows the confirmation step; the HQ Admin selects Confirm (FR-008, BR-001, BR-005, BR-014, BR-008).
3\. The system saves the value for the selected items, overwriting the old value if any, and records the history (FR-008, BR-009, BR-004).
4\. Centre staff share a link with a parent or teacher. The system creates the link and records the expiry time as the share time plus the centre's current period (FR-011, BR-015).
5\. The recipient opens a link that has not expired. The system opens the link's content. For a download link, the recipient selects Download; the system checks the centre's Allow photo download at that moment and returns the photo with a watermark according to the centre's Watermark setting (FR-011, BR-015, BR-016, BR-020).

### Functional Flow - Alternative

1\. The recipient opens an expired link. The system shows “This link has expired.” (FR-011, BR-015).
2\. The centre turns Allow photo download off while a download link has not expired. The recipient can still open the link's content; the system hides the Download button and shows “The centre does not currently allow photo download.” The link's expiry time is unchanged (BR-016, BR-002).
3\. The HQ Admin changes the validity period. Links already shared keep their old expiry time; links shared after the save time use the new period (FR-008, BR-017).
4\. The HQ Admin selects Change log on a row. The system displays the changes of that row, newest first (FR-012, BR-004).
5\. The HQ Admin selects Restore to default on one row, or selects several rows and then Restore to default. The system shows a confirmation dialog with the default value and the affected centres. The HQ Admin confirms; the selected centres use the default value, the rows remain in the list with level Default; the system records the Change log; links already shared keep their recorded expiry time (FR-013, BR-019, BR-004, BR-017).
6\. The HQ Admin selects Cancel in the confirmation dialog. The system closes the dialog and does not change the setting (FR-013).
7\. The HQ Admin searches and filters by country, centre, applicable level (FR-007, BR-006).
8\. The HQ Admin selects the centre name or View on a row. The system displays the centre's setting details (FR-009).
9\. The HQ Admin selects Update on the All other centres row, selects the new value and selects Save. The system shows the number of affected centres; the HQ Admin selects Confirm. The system saves the default value and records the history (FR-010, BR-007, BR-008).
10\. The HQ Admin sets again a country or centre that already has a setting. The system overwrites the old value, does not create another record, and records the old and new values in the Change log (FR-008, BR-009, BR-004).
11\. The HQ Admin selects Remove on a row with a Centre-level setting. The system shows a confirmation dialog; the HQ Admin confirms. The system removes the centre's own setting, the centre follows the next level up (Country or Default); the system records the Change log (FR-013, BR-011, BR-004).

### Functional Flow - Exceptions

1\. The period is empty or not a positive integer. The system does not save and shows an error (VAL-004).
2\. No applicable level selected, no item selected and All not turned on, or the user has no permission for the selected items. The system does not save and shows an error (VAL-001).
3\. The user has no permission to Remove or Restore to default the selected centre's setting. The system makes no change and shows an error (VAL-002).
4\. The setting is changed by someone else while being edited. The system does not save and shows an error (BR-010).
5\. The default value is updated but the value is unchanged. The system does not save and shows an error (VAL-003).

### Business Rules

| BR ID | Rule |
|---|---|
| BR-014 | The validity period is entered in hours or days and applies to every link the school shares: download links, post links, other links. |
| BR-015 | The expiry time equals the share time plus the validity period applied to the centre that owns the content. Each share creates a new link. From the expiry time, the link cannot be opened. |
| BR-016 | Each time the recipient selects Download, the system checks the centre's Allow photo download at that moment (BR-002). If not met: the content can still be opened, there is no Download button, and “The centre does not currently allow photo download.” is shown. Turning photo download on / off does not change the expiry time. |
| BR-017 | Changing the validity period, Remove or Restore To Default applies only to links shared afterwards; links already shared keep their recorded expiry time. |
| BR-018 | The link validity period is set at Country or Centre level; BR-001 and BR-004 to BR-013 apply. |
| BR-019 | Restore To Default on one or more centre rows: the centre uses the default value (initially: 7 days), Set at is Default; applies only to that centre. The system asks for confirmation first. |

### Validation Rules

| VAL ID | Condition | System Response |
|---|---|---|
| VAL-004 | The period is empty or not a positive integer. | Do not save. Show “Enter a number greater than 0.” |

### UI References

| Screen ID / Version | Reference / Link |
|---|---|
| BBA-180: UI-US-002-01 - Settings › Communication › Link validity period |  |

### UI Components / Field Specification

| Field / Component | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Set value | Button on the list | — | — | FR-008; BR-001; BR-013 | Opens the set value form: Applicable level, All, Apply to and the setting's value. |
| Applicable level | Select | Yes | Empty | VAL-001; BR-001 | Country or Centre. Changing the level changes the Apply to list. |
| All | Switch | — | Off | BR-001 | When on, applies to every item of the selected level within the user's scope; Apply to cannot be selected. |
| Apply to | Multi-select with search and Select all | Yes when All is off | Empty | VAL-001; BR-001; BR-009 | List of countries or centres of the selected level, within the user's scope. Items that already have a setting can still be selected; saving overwrites. |
| See impact | Button in the Set value form | — | Shown when the applicable level is Country | BR-008 | Shows the number and list of centres whose value will change: Centre, From, To. Not saved. |
| Validity period | Number input | Yes | 7 | VAL-004; BR-014 | — |
| Unit | Select | Yes | Days | BR-014 | Hours or Days. |
| Change log | Button on each row, including the All other centres row | — | — | FR-012; BR-004 | Opens the list of changes of the row, newest first: When, Activity, From, To, Note, By. |
| Restore to default | Item in the row menu; button when several rows are selected | — | Shown when the applicable level is not Default | FR-013; BR-019; VAL-002 | Opens a confirmation dialog with the default value, the number and list of affected centres, and the Cancel, Restore to default buttons. |
| Remove | Button on the row + confirmation dialog | — | Shown only when the applicable level is Centre | FR-013; BR-011; VAL-002 | Removes the centre's own setting; the centre follows the next level up. Cancel, Remove buttons. |
| Search, Country / Centre / Level filters | Search box; select | — | All countries; All centres; All levels | BR-006 | Filters the list. |
| All other centres | Default row, Update button | — | Default value | BR-007; VAL-003 | Update opens the dialog to update the default value. |
| View | Centre name; item in the row menu | — | — | BR-006 | Opens the details: Country, Centre, value, applicable level, set by, last updated. |
| Confirmation step | Confirmation dialog | — | — | BR-008 | Back, Confirm buttons. |

### Data and Audit

| ID | Requirement |
|---|---|
| DATA-002 | Saves the link validity period by applicable level and item (country, centre): value, unit, changed by, time; saves the Restored to default status of the centre (BR-019); on Remove, deletes the Centre-level record (BR-011); records history per BR-004. For each link: content, link type, centre, shared by, recipient, share time, expiry time. Saves the default value: value, changed by, time; records history per BR-007. |

### Acceptance Criteria

| AC ID | Given | When | Then | Related Rules |
|---|---|---|---|---|
| AC-022 | C1's period is 48 Hours. | C1 staff share a download link with a parent at 09:00 on 21/12/2026; the recipient opens the link at 08:00 on 23/12, then at 09:01 on 23/12. | At 08:00 the content opens; at 09:01 it shows “This link has expired.” | FR-011; BR-014; BR-015; DATA-002 |
| AC-023 | C1's period is 7 Days. C1 staff share link A at 10:00 on 01/01/2027. | The HQ Admin changes C1's period to 3 Days at 09:00 on 02/01/2027; staff share link B at 10:00 the same day. | Link A expires at 10:00 on 08/01/2027; link B expires at 10:00 on 05/01/2027. C1 shows 3 Days; the history has a row: old value 7 Days, new value 3 Days. | FR-007; FR-008; FR-012; BR-004; BR-015; BR-017 |
| AC-024 | The HQ Admin is editing C1's period. | Enters 0 and saves. | Not saved; shows “Enter a number greater than 0.” | VAL-004 |
| AC-025 | C1's validity period is 48 Hours at Centre level; the default value is 7 Days. A C1 staff member shares link A at 09:00 on 21/12/2026. | The HQ Admin selects Restore to default for C1 and confirms at 10:00 the same day; the staff member shares link B at 11:00. | The C1 row shows 7 Days, level Default; link A expires at 09:00 on 23/12/2026; link B expires at 11:00 on 28/12/2026. | FR-013; BR-019; BR-017; DATA-002 |
| AC-026 | C1 turned on Allow photo download on 20/12/2026; validity period 7 Days. A C1 staff member shares a download link for photos of a post dated 21/12, at 09:00 on 21/12/2026. | C1 turns Allow photo download off on 24/12; the recipient opens the link on 24/12 and on 28/12 at 10:00. | On 24/12: the content opens, no Download button, “The centre does not currently allow photo download.” is shown. On 28/12 at 10:00: “This link has expired.” is shown. | BR-016; BR-015; BR-002 |
| AC-027 | As in AC-026; C1 turns Allow photo download on again on 26/12/2026. A C1 staff member shares another download link for photos of a post dated 26/12. | The recipient opens both links on 27/12 and selects Download. | Link for the 26/12 post: the photos can be downloaded. Link for the 21/12 post: no Download button because the post is before the 26/12 enable date. | BR-016; BR-002 |
| AC-028 | Singapore is set at Country level to 3 Days; C1 is set at Centre level to 48 Hours. A C1 staff member shares link A at 09:00 on 21/12/2026. | The HQ Admin selects Remove on the C1 row and confirms at 10:00 the same day; the staff member shares link B at 11:00. | C1 shows 3 Days, level Country: Singapore; link A expires at 09:00 on 23/12/2026; link B expires at 11:00 on 24/12/2026. | FR-013; BR-011; BR-017; BR-018 |

## 6.3 BBA-180: US-003 - Watermark on downloaded photos setting

### User Story

As an HQ Admin, I want to turn on / off a watermark on photos downloaded from posts and from shared download links, for a whole country, for individual brands or for individual centres, so that the school's photos always carry the school's logo when downloaded.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-014 | View the list of centres' Watermark settings; search and filter the list. |
| FR-015 | Set or set again the Watermark setting at Country, Brand or Centre level; preview the affected centres (See impact). |
| FR-016 | View the details of a centre's Watermark setting. |
| FR-017 | Update the default value of the Watermark setting. |
| FR-018 | Preview the photo with the watermark. |
| FR-019 | View the change history of the Watermark setting for each row (Change log). |
| FR-020 | Restore the Watermark setting of one or more centres to the default value (Restore to default), or remove a centre's own setting so the centre follows the next level up (Remove). |

### Functional Flow - Main

1\. The HQ Admin opens Settings › Communication › Watermark. The system displays each centre's status, watermark image file name and applicable level (Set at) (FR-014).
2\. The HQ Admin selects Set value, selects the applicable level (Country, Brand or Centre), selects one or more items of that level or turns on All. The HQ Admin turns the switch on and selects Upload PNG to upload the watermark image. The system shows the uploaded image and updates the preview (FR-015, FR-018, BR-001, BR-005, BR-021).
3\. For the Country or Brand level, the HQ Admin can select See impact to preview the affected centres. The HQ Admin selects Save. The system shows the confirmation step; the HQ Admin selects Confirm. The system saves the value for the selected items, overwriting the old value if any, and records the history (FR-015, BR-009, BR-004, BR-008).
4\. A parent downloads photos of a post at a centre with Watermark on. The system adds the watermark image to the downloaded photo; the photo in the post is unchanged (BR-020).
5\. The recipient opens an unexpired download link of a centre with Watermark on and selects Download. The system adds the watermark image to the downloaded photo; the photo shown on the link page is unchanged (BR-020, BR-015).

### Functional Flow - Alternative

1\. The HQ Admin selects the Country level and a country. The system applies the value to every centre of that country, except centres with a Brand-level or Centre-level setting (FR-015, BR-001, BR-005).
2\. The HQ Admin selects the Brand level and a brand. The system applies the value to every centre of that brand, including centres following the Country level, except centres with a Centre-level setting (FR-015, BR-024, BR-005).
3\. The centre's Allow photo download is off. Parents cannot download photos; the list shows the centre's Watermark as not applicable (BR-022).
4\. The HQ Admin selects Replace PNG to change the watermark image, or Remove PNG to remove the uploaded image and then uploads another. Photos downloaded after the save time use the new watermark image (FR-015, BR-020, BR-021).
5\. The HQ Admin selects Change log on a row. The system displays the changes of that row, newest first (FR-019, BR-004).
6\. The HQ Admin selects Restore to default on one row, or selects several rows and then Restore to default. The system shows a confirmation dialog with the default value and the affected centres. The HQ Admin confirms; the selected centres use the default value, the rows remain in the list with level Default; the system records the Change log (FR-020, BR-023, BR-004).
7\. The HQ Admin selects Cancel in the confirmation dialog. The system closes the dialog and does not change the setting (FR-020).
8\. The HQ Admin searches and filters by country, brand, centre, applicable level (FR-014, BR-006).
9\. The HQ Admin selects the centre name or View on a row. The system displays the centre's setting details (FR-016).
10\. The HQ Admin selects Update on the All other centres row, selects the new value and selects Save. The system shows the number of affected centres; the HQ Admin selects Confirm. The system saves the default value and records the history (FR-017, BR-007, BR-008).
11\. The HQ Admin sets again a country, brand or centre that already has a setting. The system overwrites the old value, does not create another record, and records the old and new values in the Change log (FR-015, BR-009, BR-004).
12\. The HQ Admin selects Remove on a row with a Centre-level setting. The system shows a confirmation dialog; the HQ Admin confirms. The system removes the centre's own setting, the centre follows the next level up (Brand, Country or Default); the system records the Change log (FR-020, BR-011, BR-004).

### Functional Flow - Exceptions

1\. Watermark is turned on but no image is uploaded, or the uploaded file is not a valid PNG or is larger than 2 MB. The system rejects the file or does not save, and shows an error (VAL-005).
2\. No applicable level selected, no item selected and All not turned on, or the user has no permission for the selected items. The system does not save and shows an error (VAL-001).
3\. The user has no permission to Remove or Restore to default the selected centre's setting. The system makes no change and shows an error (VAL-002).
4\. The setting is changed by someone else while being edited. The system does not save and shows an error (BR-010).
5\. The default value is updated but the value is unchanged. The system does not save and shows an error (VAL-003).

### Business Rules

| BR ID | Rule |
|---|---|
| BR-020 | The watermark is a PNG image in the bottom-right corner of the downloaded photo, 15% of the photo width, opacity 30%. It applies to photos downloaded from posts in the Parents App and from download links; photos shown in posts, Gallery and the link page have no watermark. The centre's setting at the time of download is used. |
| BR-021 | When Watermark is on, a PNG image is required, at most 2 MB; transparent background recommended, 500–1000 px wide. This also applies when the default value is updated to On. |
| BR-022 | Turning Watermark on does not turn on Allow photo download. When the centre has photo download off, Watermark is kept but not applied; the list shows “Not applicable”. |
| BR-023 | Restore To Default on one or more centre rows: the centre uses the default value (initially: Watermark off), Set at is Default; applies only to that centre. The system asks for confirmation first. |
| BR-024 | Watermark is set at Country, Brand or Centre level; BR-001 and BR-004 to BR-013 apply. A country has many brands; a brand can belong to several countries; a brand has many centres; a centre belongs to only one brand and one country. |

### Validation Rules

| VAL ID | Condition | System Response |
|---|---|---|
| VAL-005 | Watermark is on but no image is uploaded; the file is not a valid PNG; the file is larger than 2 MB. | Not saved. Shown under the Watermark image field: “Upload a PNG image.”; “Choose a valid PNG image.”; “The PNG image must be 2 MB or smaller.” |

### UI References

| Screen ID / Version | Reference / Link |
|---|---|
| BBA-180: UI-US-003-01 - Settings › Communication › Watermark | Prototype: Sprint 6 › Communication settings › Watermark |

### UI Components / Field Specification

| Field / Component | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Set value | Button on the list | — | — | FR-015; BR-001; BR-013 | Opens the set value form: Applicable level, All, Apply to and the setting's value. |
| Applicable level | Select | Yes | Empty | VAL-001; BR-001 | Country, Brand or Centre. Changing the level changes the Apply to list. |
| All | Switch | — | Off | BR-001 | When on, applies to every item of the selected level within the user's scope; Apply to cannot be selected. |
| Apply to | Multi-select with search and Select all | Yes when All is off | Empty | VAL-001; BR-001; BR-009 | List of countries, brands or centres of the selected level, within the user's scope. Items that already have a setting can still be selected; saving overwrites. |
| See impact | Button in the Set value form | — | Shown when the applicable level is Country or Brand | BR-008 | Shows the number and list of centres whose value will change: Centre, From, To. Not saved. |
| Watermark | Switch | — | Off | BR-021; BR-022 | When on, shows the Watermark image field and the preview. |
| Watermark image | File upload; Upload PNG / Replace PNG, Remove PNG buttons | Yes when on | Empty | VAL-005; BR-021 | Accepts only .png files. When an image is uploaded, shows the image and file name, the button changes to Replace PNG, and a Remove PNG button is added. Note: “PNG up to 2 MB. Transparent background recommended, 500–1000 px wide.” |
| Preview | Sample photo | — | — | FR-018; BR-020 | Shows a sample photo with the watermark image in the bottom-right corner; note “Bottom-right corner · 15% of photo width · opacity 30%”. |
| Change log | Button on each row, including the All other centres row | — | — | FR-019; BR-004 | Opens the list of changes of the row, newest first: When, Activity, From, To, Note, By. |
| Restore to default | Item in the row menu; button when several rows are selected | — | Shown when the applicable level is not Default | FR-020; BR-023; VAL-002 | Opens a confirmation dialog with the default value, the number and list of affected centres, and the Cancel, Restore to default buttons. |
| Remove | Button on the row + confirmation dialog | — | Shown only when the applicable level is Centre | FR-020; BR-011; VAL-002 | Removes the centre's own setting; the centre follows the next level up. Cancel, Remove buttons. |
| Search, Country / Brand / Centre / Level filters | Search box; select | — | All countries; All brands; All centres; All levels | BR-006 | Filters the list. |
| All other centres | Default row, Update button | — | Default value | BR-007; VAL-003 | Update opens the dialog to update the default value. |
| View | Centre name; item in the row menu | — | — | BR-006 | Opens the details: Country, Brand, Centre, value, applicable level, set by, last updated. |
| Confirmation step | Confirmation dialog | — | — | BR-008 | Back, Confirm buttons. |

### Data and Audit

| ID | Requirement |
|---|---|
| DATA-003 | Saves the Watermark setting by applicable level and item (country, brand, centre): on / off, watermark image (PNG file, file name), changed by, time. Saves the Restored to default status of the centre (BR-023). On Remove, deletes the Centre-level record (BR-011). Records history per BR-004; values in the history include the status and the watermark image file name. Saves the default value: on / off, watermark image (PNG file, file name) when on, changed by, time; records history per BR-007. |

### Acceptance Criteria

| AC ID | Given | When | Then | Related Rules |
|---|---|---|---|---|
| AC-029 | Country Singapore has centres C1, C2, C3, with no Brand-level or Centre-level setting; C1's Allow photo download is on. | The HQ Admin selects the Country level, selects Singapore, turns Watermark on, uploads “logo.png” and saves; a C1 parent downloads photos of a post. | C1, C2, C3 show On · PNG · logo.png, level Country: Singapore; the downloaded photo has the logo in the bottom-right corner; the photo in the post has no watermark; the history has a change row for each centre. | FR-014; FR-015; BR-001; BR-020; BR-004; DATA-003 |
| AC-030 | The HQ Admin has Watermark turned on. | Uploads “logo.png”. | The Watermark image field shows the image and the name logo.png, the Replace PNG and Remove PNG buttons; the preview shows the logo in the bottom-right corner. | FR-018; BR-020 |
| AC-031 | The HQ Admin turns Watermark on. | Saves without uploading an image; then uploads “logo.jpg”; then uploads “big.png” of 3 MB. | Attempt 1: not saved, shows “Upload a PNG image.” Attempt 2: file rejected, shows “Choose a valid PNG image.” Attempt 3: file rejected, shows “The PNG image must be 2 MB or smaller.” | VAL-005; BR-021 |
| AC-032 | C2 has Watermark on; C2's Allow photo download is off. | A C2 parent opens a post; the HQ Admin opens the Watermark list. | The post has no photo download function; the C2 row shows Watermark as not applicable, and the saved watermark image is kept. | BR-022 |
| AC-033 | C1 has Watermark “logo.png” on at Centre level. | The HQ Admin selects Replace PNG, uploads “logo-tampines.png” and saves; a C1 parent downloads the photo again. | The downloaded photo has the new logo; the history has a row: old value On · PNG · logo.png, new value On · PNG · logo-tampines.png. | FR-015; FR-019; BR-020; BR-004 |
| AC-034 | C1 has Watermark on at Centre level; the default value is Off. | The HQ Admin selects Restore to default on the C1 row and confirms; a C1 parent downloads photos. | The C1 row remains in the list, shows Off, level Default; the downloaded photo has no watermark; the Change log has an Update row, Note “Restored to default”. | FR-020; BR-023; BR-004; DATA-003 |
| AC-035 | C1 has Watermark “logo.png” on. A C1 staff member shares a download link at 09:00 on 21/12/2026, validity period 7 Days. | The recipient opens the link at 10:00 the same day and selects Download. | The link page shows the photo without a watermark; the downloaded photo has logo.png in the bottom-right corner. | BR-020; BR-014; BR-015 |
| AC-036 | As in AC-035. | The HQ Admin changes C1's watermark image to “logo-tampines.png” at 11:00; the recipient downloads the photo again from the link at 12:00. | The downloaded photo has logo-tampines.png. | BR-020 |
| AC-037 | Singapore is set at Country level to “logo-bba.png”; brand B1 is set at Brand level to “logo-b1.png”; C1 of B1 is set at Centre level to “logo-c1.png”; C2 of B1 has no Centre-level setting; C3 of brand B2, where neither B2 nor C3 has a setting. All three centres belong to Singapore and have Allow photo download on. | Parents of C1, C2, C3 download photos. | C1's photo has logo-c1.png (Centre level); C2's photo has logo-b1.png (Brand level); C3's photo has logo-bba.png (Country level). | BR-024; BR-005; BR-020 |
| AC-038 | As in AC-037. | The HQ Admin selects Remove on the C1 row and confirms; a C1 parent downloads the photo again. | C1 shows On · PNG · logo-b1.png, level Brand: B1; the downloaded photo has logo-b1.png; the Change log has an Update row, Note “Follows the level above”. | FR-020; BR-011; BR-024; BR-004 |
| AC-039 | As in AC-037. | The HQ Admin selects the Country level, selects Singapore, uploads “logo-new.png” and selects See impact. | See impact shows 1 centre: C3, from logo-bba.png to logo-new.png; C1, C2 are not in the list; not saved. | FR-015; BR-008; BR-024 |

## 6.4 BBA-180: US-004 - Allow post likes setting

### User Story

As an HQ Admin, I want to turn on / off parents liking posts for a whole country or for individual centres, so that communication with parents fits each location's practice.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-021 | View the list of centres' Allow post likes settings; search and filter the list. |
| FR-022 | Set or set again the Allow post likes setting at Country or Centre level; preview the affected centres (See impact). |
| FR-023 | View the details of a centre's Allow post likes setting. |
| FR-024 | Update the default value of the Allow post likes setting. |
| FR-025 | View the change history of the Allow post likes setting for each row (Change log). |
| FR-026 | Restore the Allow post likes setting of one or more centres to the default value (Restore to default), or remove a centre's own setting so the centre follows the next level up (Remove). |

### Functional Flow - Main

1\. The HQ Admin opens Settings › Communication › Allow post likes. The system displays each centre's value and applicable level (Set at) (FR-021).
2\. The HQ Admin selects Set value, selects the applicable level (Country or Centre), selects one or more items of that level or turns on All. The HQ Admin turns the switch on / off. For the Country level, the HQ Admin can select See impact to preview the affected centres. The HQ Admin selects Save; the system shows the confirmation step; the HQ Admin selects Confirm (FR-022, BR-001, BR-005, BR-008).
3\. The system saves the value for the selected items, overwriting the old value if any. When a centre changes from Off to On, the enable date is the save date. The system records the history (FR-022, BR-009, BR-004, BR-025).
4\. The HQ Admin selects Change log on a row. The system displays the changes of that row, newest first (FR-025, BR-004).

### Functional Flow - Alternative

1\. The HQ Admin selects the Country level and a country. The system applies the value to every centre of that country, except centres with a Centre-level setting (FR-022, BR-001, BR-005).
2\. A parent opens a post dated on or after the enable date while the centre's setting is on. The Parents App shows the like button (BR-025).
3\. A parent opens a post dated before the enable date, or the centre's setting is off. The Parents App does not show the like button (BR-025).
4\. The HQ Admin selects Restore to default on one row, or selects several rows and then Restore to default. The system shows a confirmation dialog with the default value and the affected centres. The HQ Admin confirms; the selected centres use the default value, the rows remain in the list with level Default; the system records the Change log (FR-026, BR-026, BR-004).
5\. The HQ Admin selects Cancel in the confirmation dialog. The system closes the dialog and does not change the setting (FR-026).
6\. The HQ Admin searches and filters by country, centre, applicable level (FR-021, BR-006).
7\. The HQ Admin selects the centre name or View on a row. The system displays the centre's setting details (FR-023).
8\. The HQ Admin selects Update on the All other centres row, selects the new value and selects Save. The system shows the number of affected centres; the HQ Admin selects Confirm. The system saves the default value and records the history (FR-024, BR-007, BR-008).
9\. The HQ Admin sets again a country or centre that already has a setting. The system overwrites the old value, does not create another record, and records the old and new values in the Change log (FR-022, BR-009, BR-004).
10\. The HQ Admin selects Remove on a row with a Centre-level setting. The system shows a confirmation dialog; the HQ Admin confirms. The system removes the centre's own setting, the centre follows the next level up (Country or Default); the system records the Change log (FR-026, BR-011, BR-004).

### Functional Flow - Exceptions

1\. No applicable level selected, no item selected and All not turned on, or the user has no permission for the selected items. The system does not save and shows an error (VAL-001).
2\. The user has no permission to Remove or Restore to default the selected centre's setting. The system makes no change and shows an error (VAL-002).
3\. The setting is changed by someone else while being edited. The system does not save and shows an error (BR-010).
4\. The default value is updated but the value is unchanged. The system does not save and shows an error (VAL-003).

### Business Rules

| BR ID | Rule |
|---|---|
| BR-025 | When on, parents can like posts dated from the enable date; when off, no post has the like button. The enable date is determined per BR-002. |
| BR-026 | Restore To Default on one or more centre rows: the centre uses the default value (initially: post likes not allowed), Set at is Default; applies only to that centre. The system asks for confirmation first. |
| BR-027 | Allow post likes is set at Country or Centre level; BR-001 and BR-004 to BR-013 apply. |

### UI References

| Screen ID / Version | Reference / Link |
|---|---|
| BBA-180: UI-US-004-01 - Settings › Communication › Allow post likes |  |

### UI Components / Field Specification

| Field / Component | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Set value | Button on the list | — | — | FR-022; BR-001; BR-013 | Opens the set value form: Applicable level, All, Apply to and the setting's value. |
| Applicable level | Select | Yes | Empty | VAL-001; BR-001 | Country or Centre. Changing the level changes the Apply to list. |
| All | Switch | — | Off | BR-001 | When on, applies to every item of the selected level within the user's scope; Apply to cannot be selected. |
| Apply to | Multi-select with search and Select all | Yes when All is off | Empty | VAL-001; BR-001; BR-009 | List of countries or centres of the selected level, within the user's scope. Items that already have a setting can still be selected; saving overwrites. |
| See impact | Button in the Set value form | — | Shown when the applicable level is Country | BR-008 | Shows the number and list of centres whose value will change: Centre, From, To. Not saved. |
| Allow post likes | Switch | — | On | BR-025 | On applies to posts from the enable date; off applies to all posts. |
| Change log | Button on each row, including the All other centres row | — | — | FR-025; BR-004 | Opens the list of changes of the row, newest first: When, Activity, From, To, Note, By. |
| Restore to default | Item in the row menu; button when several rows are selected | — | Shown when the applicable level is not Default | FR-026; BR-026; VAL-002 | Opens a confirmation dialog with the default value, the number and list of affected centres, and the Cancel, Restore to default buttons. |
| Remove | Button on the row + confirmation dialog | — | Shown only when the applicable level is Centre | FR-026; BR-011; VAL-002 | Removes the centre's own setting; the centre follows the next level up. Cancel, Remove buttons. |
| Search, Country / Centre / Level filters | Search box; select | — | All countries; All centres; All levels | BR-006 | Filters the list. |
| All other centres | Default row, Update button | — | Default value | BR-007; VAL-003 | Update opens the dialog to update the default value. |
| View | Centre name; item in the row menu | — | — | BR-006 | Opens the details: Country, Centre, value, applicable level, set by, last updated. |
| Confirmation step | Confirmation dialog | — | — | BR-008 | Back, Confirm buttons. |

### Data and Audit

| ID | Requirement |
|---|---|
| DATA-004 | Saves the Allow post likes setting by applicable level and item (country, centre): value, changed by, time. Saves the enable date per centre (BR-025). Saves likes: post, parent, time. Saves the Restored to default status of the centre (BR-026). On Remove, deletes the Centre-level record (BR-011). Records history per BR-004. Saves the default value: value, changed by, time; records history per BR-007. |

### Acceptance Criteria

| AC ID | Given | When | Then | Related Rules |
|---|---|---|---|---|
| AC-040 | Country Singapore has centres C1, C2, C3; no centre has a Centre-level setting. | The HQ Admin selects the Country level, selects Singapore, turns Allow post likes on and saves. | C1, C2, C3 show On, level Country: Singapore; the history has a change row for each centre. | FR-021; FR-022; FR-025; BR-001; BR-004; DATA-004 |
| AC-041 | C1 was turned on on 21/12/2026. C1 has posts dated 20/12 and 22/12. | A parent of C1 opens both posts on 22/12. | The 22/12 post has the like button; the 20/12 post does not. | FR-022; BR-025 |
| AC-042 | As AC-041; C1 is turned off on 25/12/2026. | A parent of C1 opens the 22/12 post on 26/12. | The 22/12 post has no like button. | BR-025 |
| AC-043 | C1 has Allow post likes = On at Centre level; the default value is Off. | The HQ Admin selects Restore to default on the C1 row and confirms. | The C1 row remains in the list, shows Off, level Default; no C1 post has the like button; the Change log has an Update row, Note “Restored to default”. | FR-026; BR-026; BR-004; DATA-004 |

## 6.5 BBA-180: US-005 - Receive notifications (Push notifications)

### User Story

As a parent, I want to receive notifications via App, via Email or both, so that I receive notifications in the way that suits me.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-027 | Turn receiving notifications via App on / off. |
| FR-028 | Turn receiving notifications via Email on / off. |
| FR-029 | View the number of unread notifications. |

### Functional Flow - Main

1\. The parent opens Settings in the Parents App and turns App on / off (FR-027, BR-028).
2\. The parent turns Email on / off; when Email is on, the parent checks or edits the email. The system saves each change immediately and shows “Settings saved.” (FR-028, BR-030, BR-031).
3\. A new notification arrives while App is off. The system does not show the notification on the phone screen; the notification is in the Parents App notification list (BR-028).
4\. The parent opens the Parents App. The system shows the number of received unread notifications (FR-029, BR-028).

### Functional Flow - Alternative

1\. The parent turns off both App and Email while Receive notifications during a time window is on. The system also turns off Receive notifications during a time window and keeps the saved time windows (BR-029).
2\. The parent turns App or Email on again. Receive notifications during a time window stays off; the parent turns it on when needed (BR-029, BR-036).
3\. The parent turns Email on. New notifications are sent to the email the parent entered (FR-028, BR-030).
4\. The parent turns on both App and Email. New notifications are shown on the phone screen and sent to the email (FR-027, FR-028, BR-028, BR-030).

### Functional Flow - Exceptions

1\. The parent turns Email on but leaves the email empty or enters an invalid email. The system does not save and shows an error (VAL-006).

### Business Rules

| BR ID | Rule |
|---|---|
| BR-028 | “App” is On by default. App on: notifications are shown on the phone screen. App off: notifications are not shown on the phone screen. Whether App and Email are on or off, notifications are still in the Parents App notification list and counted in the number of unread notifications. |
| BR-029 | When the parent turns off both “App” and “Email”, “Receive notifications during a time window” is also turned off and cannot be changed; the system keeps the saved time windows. When the parent turns App or Email on again, “Receive notifications during a time window” stays Off and does not turn on automatically; when the parent turns it on again, the saved time windows are used. |
| BR-030 | “Email” is Off by default. The parent turns App and Email on / off separately; one or both can be on. Email on: notifications are sent to the email the parent entered; the email is required and defaults to the email in the parent's contact. The email must be in a valid format: it contains @ and a domain (for example name@example.com). Without a valid email, the system does not send email. |
| BR-031 | Each change on the settings screen is saved as soon as the parent makes it; there is no save button. After saving, the system shows “Settings saved.” Invalid values are not saved. |

### Validation Rules

| VAL ID | Condition | System Response |
|---|---|---|
| VAL-006 | Email is on but the email is empty or in an invalid format. | Not saved. Empty email: shows “Enter an email to receive notifications by email.” under the Email address field. Invalid email: shows “Enter a valid email.” |

### UI References

| Screen ID / Version | Reference / Link |
|---|---|
| BBA-180: UI-US-005-01 - Parents App › Settings |  |

### UI Components / Field Specification

| Field / Component | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| App | Switch | — | On | BR-028; BR-029 | When both App and Email are off, Receive notifications during a time window is also turned off and cannot be changed. |
| Email | Switch | — | Off | BR-029; BR-030 | When on, shows the Email address field. |
| Email address | Email input | Yes when Email is on | Email in the parent's contact | VAL-006; BR-030 | Saved when leaving the field and the email is valid. |
| Unread notifications | Number badge | — | — | FR-029; BR-028 | Shown when the parent opens the Parents App. |

### Data and Audit

| ID | Requirement |
|---|---|
| DATA-005 | Saves the notification settings per parent: App on / off, Email on / off, email, time of change. |

### Acceptance Criteria

| AC ID | Given | When | Then | Related Rules |
|---|---|---|---|---|
| AC-044 | The parent turns off App and Email; the Parents App has 2 unread notifications. | The centre sends an announcement; the parent opens the Parents App. | The announcement is not shown on the phone screen; the announcement is in the notification list; the number of unread notifications is 3. | FR-027; FR-029; BR-028; DATA-005 |
| AC-045 | Receive notifications during a time window is on, time window 06:00–09:00; App on, Email off. | The parent turns App off, then turns App on again. | When off: Receive notifications during a time window is off and cannot be changed. When App is on again: Receive notifications during a time window stays Off; when the parent turns it on, the 06:00–09:00 time window is still there. | BR-029; BR-036 |
| AC-046 | App on, Email off. | The parent turns Email on and enters an email; the centre sends an announcement. | The announcement is shown on the phone screen and sent to the entered email. | FR-027; FR-028; BR-030; DATA-005 |
| AC-047 | The parent turns Email on. | Leaves the email empty. | Not saved; shows “Enter an email to receive notifications by email.” under the Email address field. | VAL-006 |
| AC-048 | The parent turns Email on. | Enters “name@example” and leaves the field. | Not saved; shows “Enter a valid email.” under the Email address field. | VAL-006; BR-030 |

## 6.6 BBA-180: US-006 - Choose notification types

### User Story

As a parent, I want to turn each notification type on / off, so that I only receive notifications of the types I care about.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-030 | Turn each notification type on / off. |

### Functional Flow - Main

1\. The parent opens Settings in the Parents App. The system shows the notification types and the on / off status of each type (FR-030, BR-032).
2\. The parent turns a type on / off. The system saves immediately and shows “Settings saved.” (FR-030, BR-031).
3\. A new notification of a type that is off arrives. The system does not show the notification on the phone screen and does not send email; the notification is in the Parents App notification list (BR-033).

### Functional Flow - Alternative

1\. A new notification of a type that is on arrives. The system shows and sends the notification according to the App, Email and Receive notifications during a time window settings (BR-034).

### Functional Flow - Exceptions

1\. App and Email are both off. The notification type switches cannot be changed; the system keeps the saved status of each type (BR-035).

### Business Rules

| BR ID | Rule |
|---|---|
| BR-032 | There are six notification types: Routines, Fees, Messages, Announcements, Surveys & Consents, Approvals. Each type is On by default. |
| BR-033 | When the parent turns a type off, notifications of that type are not shown on the phone screen and are not sent by email; the notifications are still in the Parents App notification list and counted in the number of unread notifications. |
| BR-034 | Notifications of a type that is on are shown and sent according to the App, Email and Receive notifications during a time window settings. |
| BR-035 | Notification type switches can only be changed when App or Email is on. When App and Email are both off, the system keeps the saved status of each type; when App or Email is turned on again, each type keeps its previous status. |

### UI References

| Screen ID / Version | Reference / Link |
|---|---|
| BBA-180: UI-US-005-01 - Parents App › Settings |  |

### UI Components / Field Specification

| Field / Component | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Notification types | Switch group, one switch per type: Routines, Fees, Messages, Announcements, Surveys & Consents, Approvals | — | On | BR-032; BR-035 | Cannot be changed when App and Email are both off. |

### Data and Audit

| ID | Requirement |
|---|---|
| DATA-006 | Saves the on / off status of each notification type per parent, time of change. |

### Acceptance Criteria

| AC ID | Given | When | Then | Related Rules |
|---|---|---|---|---|
| AC-049 | The parent has not changed any notification type. | The parent opens Settings in the Parents App. | Six types are shown: Routines, Fees, Messages, Announcements, Surveys & Consents, Approvals; all On. | FR-030; BR-032 |
| AC-050 | App on, Email on; Fees off, Messages on; the Parents App has 0 unread notifications. | The centre issues an invoice and sends a message to the parent. | The invoice notification is not shown on the phone screen, is not sent by email, and is in the notification list; the message notification is shown on the phone screen and sent to the email; the number of unread notifications is 2. | FR-030; BR-033; BR-034 |
| AC-051 | Messages on; Receive notifications during a time window on with time window 21:00–07:00. | The centre sends a message at 22:00. | The notification is not shown on the phone screen and is in the notification list. | BR-034; BR-038 |
| AC-052 | App on, Email off; Fees off, the other types on. | The parent turns App off, then turns App on again. | When off: the notification type switches cannot be changed. When on again: Fees Off, the other types On. | BR-035 |
| AC-053 | Routines is on. | The parent turns Routines off. | “Settings saved.” is shown; Routines shows Off. | FR-030; BR-031; DATA-006 |

## 6.7 BBA-180: US-007 - Receive notifications during a time window

### User Story

As a parent, I want to choose time windows during which notifications are not shown on the phone screen, so that I am not disturbed at those times.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-031 | Turn Receive notifications during a time window on / off. |
| FR-032 | Add or delete time windows during which notifications are not shown. |

### Functional Flow - Main

1\. The parent turns on Receive notifications during a time window (FR-031, BR-036).
2\. The parent enters the start time and end time of the time window. The system saves immediately (FR-032, BR-037, BR-031).
3\. A notification arises within a saved time window. The system does not show the notification on the phone screen and does not send email; the notification is in the Parents App notification list (BR-038).

### Functional Flow - Alternative

1\. The parent selects add time window and enters the start time and end time of the new time window (FR-032, BR-037).
2\. The parent deletes a time window. That time window no longer applies; it cannot be deleted when only one time window remains (FR-032, BR-037).
3\. App and Email are both off. Receive notifications during a time window is off and cannot be changed (FR-031, BR-029, BR-036).

### Functional Flow - Exceptions

1\. A time window is missing its start time or end time, the start time equals the end time, or time windows overlap. The system does not save and shows an error (VAL-007).

### Business Rules

| BR ID | Rule |
|---|---|
| BR-036 | Receive notifications during a time window is Off by default; it can only be changed when App or Email is on. Turning App or Email on does not turn Receive notifications during a time window on automatically. |
| BR-037 | The parent enters the start time and end time of each time window; there is no default time window. A start time later than the end time means the window runs into the next day (for example 21:00–07:00); that time window shows the note “Ends the next day”. Time windows must not overlap. There is always at least one time window: when only one remains, it cannot be deleted. |
| BR-038 | When on, notifications arising within a saved time window are not shown on the phone screen and are not sent by email; the notifications are still in the Parents App notification list and counted in the number of unread notifications. Outside the saved time windows, notifications are shown and sent according to the App and Email settings. |

### Validation Rules

| VAL ID | Condition | System Response |
|---|---|---|
| VAL-007 | Receive notifications during a time window is on but a time window is missing its start time or end time; the start time equals the end time; or time windows overlap. | Not saved. Shown under the time window list: “Enter a start time and an end time.”; “The start time and end time must be different.”; “The time windows overlap. Edit or delete a time window.” |

### UI References

| Screen ID / Version | Reference / Link |
|---|---|
| BBA-180: UI-US-005-01 - Parents App › Settings |  |

### UI Components / Field Specification

| Field / Component | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Receive notifications during a time window | Switch | — | Off | BR-029; BR-036 | Cannot be changed when App and Email are both off. Turning App or Email on does not turn this switch on automatically. |
| Time windows | List | Yes when on | One empty time window | BR-037 | Each row has Start time, End time and a delete time window button; the delete button is hidden when only one time window remains. A time window running into the next day shows “Ends the next day”. |
| Start time / End time | Time picker | Yes when on | Empty | VAL-007; BR-037 | — |
| Add time window | Button | — | — | FR-032 | Adds a new time window row. |

### Data and Audit

| ID | Requirement |
|---|---|
| DATA-007 | Saves Receive notifications during a time window per parent: on / off, the time windows (start time, end time), time of change. Keeps the saved time windows when App and Email are both off (BR-029). |

### Acceptance Criteria

| AC ID | Given | When | Then | Related Rules |
|---|---|---|---|---|
| AC-054 | App is on. | The parent turns on Receive notifications during a time window, enters the time window 12:00–13:30, selects Add time window and enters 21:00–07:00. | The two time windows 12:00–13:30 and 21:00–07:00 are saved; there are no Morning, Midday, Afternoon time windows. | FR-032; BR-037 |
| AC-055 | The parent adds the time window 06:00–09:00 and saves. | Notifications arrive at 07:30 and at 09:30. | The 07:30 notification is not shown on the phone screen and is in the notification list; the 09:30 notification is shown on the phone screen. | FR-031; FR-032; BR-038; DATA-007 |
| AC-056 | The parent adds the time window 21:00–07:00 and saves. | A notification arrives at 22:30. | The notification is not shown on the phone screen and is in the notification list. | BR-037; BR-038 |
| AC-057 | The parent adds a time window. | Enters start time 21:00, end time 21:00. | Not saved; shows “The start time and end time must be different.” | VAL-007 |
| AC-058 | The parent has the time window 12:00–14:00. | Adds the time window 13:00–15:00. | Not saved; shows “The time windows overlap. Edit or delete a time window.” | VAL-007; BR-037 |
| AC-059 | The parent has one time window 21:00–07:00; Email is on. | Opens the time window list; a notification arrives at 22:30. | The time window shows “Ends the next day” and has no delete button; no email is sent for the 22:30 notification. | BR-037; BR-038 |

# 7. Glossary

| Term | Definition in this FRS |
|---|---|
| Post | A class update, Gallery photo or announcement sent to parents in the Parents App. |
| Enable date | The date the centre's Allow photo download or Allow post likes setting most recently changed from Off to On (BR-002). |
| Applicable level (Set at) | The level of the setting applied to the centre: Centre, Brand (Watermark only), Country or Default. |
| Remove | Removes the Centre-level setting; the centre follows the next level up that has a setting (BR-011). |
| Restore to default | Returns the centre to the default value, ignoring the current Country and Brand settings, until that level is set again. |
| See impact | The list of centres whose value will change if the setting is saved; preview only, nothing is saved (BR-008). |
| Change log | The change history of each row in the settings list (BR-004). |
| Shared link | A link the school sends to a parent or teacher: download link, post link or other link. |
| Share time | The time the system creates the link for the school to send to a parent or teacher; the link validity period counts from this time. |
| Receive notifications during a time window | The time windows the parent chooses during which notifications are not shown on the phone screen; notifications remain in the Parents App. |
| Notification types | Groups of notifications by content: Routines, Fees, Messages, Announcements, Surveys & Consents, Approvals. The parent turns each type on / off. |
| Watermark | A PNG image (usually a logo) added to photos downloaded from posts or from download links; the photos in posts and on the link page do not change. |

# 8. Appendix

## 8.1 Settings list

| Setting | Where set | Type | Default |
|---|---|---|---|
| Allow photo download | Web, by country / centre | Switch | Not allowed |
| Link validity period | Web, by country / centre | Number input + unit Hours / Days | 7 Days |
| Watermark | Web, by country / brand / centre | Switch + watermark image (PNG) | Off |
| Allow post likes | Web, by country / centre | Switch | Not allowed |
| Receive notifications | Parents App, by parent | App switch + Email switch + email | App On, Email Off |
| Notification types | Parents App, by parent | Six switches, one per type | On |
| Receive notifications during a time window | Parents App, by parent | Switch + time window list (start / end time) | Off |
