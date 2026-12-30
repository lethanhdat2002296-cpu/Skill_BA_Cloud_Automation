**[FRS] Teacher App: Create Class Updates (BBA-235)**

Project: Busy Bees Asia CRM / SMS     Module: Teacher App › Class updates

Feature: Create a Class or Event update with several photos and videos; tag children; write shared content and a private note for each child; choose the audience and album; send for review or post; edit a sent-back update

Document ID: FRS-S7_BBA-235

Version: 0.1     Status: Pending confirmation     Date: 28/12/2026

Prepared by: Business Analysis     Approved by: Hai Nguyen     Sign-off: BBA

# 1. Document Control

| Version | Date | Author | Change Summary | Approval |
|---|---|---|---|---|
| 0.1 | 28/12/2026 | Business Analysis | Create the document for BBA-235. | HaiNguyen |

# 2. Purpose and Background

Teachers take or pick photos and videos once, tag children, write the content and send everything in one go on the Teacher App, for one class (Class) or for an event of several classes (Event). The update goes for review when the centre has photo review on, or is posted immediately when the centre has it off. A posted update shows in the feed and its photos go into the right albums.

# 3. Scope

| In Scope | Out of Scope |
|---|---|
| **Teacher App:** create a Class update for one class or an Event update for several classes with several photos and videos; tag children with media consent; learning domains and activities; shared content and a private note for each child; choose the audience; choose an album; review before sending; post or send for review; view the status; edit and resubmit a sent-back update. | Approve updates, remove photos, send updates back (BBA-211, BBA-236); turn photo review on or off (BBA-237).<br>Create, edit and delete updates on the web; the settings screen for file size limits.<br>Withdraw posted updates; parent comments.<br>Download photos, watermark, like updates (BBA-180). |

# 4. Actors, Roles and Access

| Actor | Scope | Permissions / Responsibilities |
|---|---|---|
| Teacher, Senior Teacher | Assigned classes. | Create updates, post or send for review, edit and resubmit own updates. |
| Parent | Own class and own child. | View posted updates on the Parents App. |
| System | All centres. | Check media consent, send updates for review or post them, put photos into albums when an update is posted. |

# 5. Feature Overview and Breakdown

| **Module** | **Feature** | **Description** | **User Story** |
|---|---|---|---|
| **Class updates** | Compose an update | Choose the update type, class, photos, videos, children, learning domains, activities, content, notes for children, audience and album. | US-001 |
| Class updates | Review, post or send for review | Review the update; post immediately or send for review according to the centre setting. | US-002 |
| Class updates | Track and edit sent-back updates | View update status and comments; edit and resubmit. | US-003 |

# 6. Functional Requirements by User Story

## 6.1 BBA-235: US-001 - Compose a Class Update

### User Story

As a Teacher, I want to take or pick several photos and videos at once, tag children and write the content, so that I can send class moments or events to parents in one go.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-001 | Choose the update type, Class or Event, and the class of the update. |
| FR-002 | Take photos and record videos in the app, or pick several photos and videos from the library; remove selected photos and videos. |
| FR-003 | Tag children for the whole update and for each photo. |
| FR-004 | Tag learning domains and activities for the whole update and for each photo. |
| FR-005 | Write the Caption, the shared Post content and a private note for each tagged child. |
| FR-006 | Choose the audience of the update. |
| FR-007 | Choose an existing album or create a new album for the class. |

### Functional Flow - Main

1\. The teacher is on the class to post for and selects Post a moment. The default update type is Class and the default class is the current class (FR-001, BR-001).
2\. The teacher takes photos, records videos or picks them from the library (FR-002, BR-002).
3\. The teacher writes the Caption and Post content (FR-005).
4\. The teacher tags children, learning domains and activities (FR-003, FR-004, BR-003, BR-004, BR-005).
5\. The teacher writes a note for each tagged child when needed (FR-005, BR-006).
6\. The teacher chooses the audience and album, then selects Next (FR-006, FR-007, BR-007, BR-008).

### Functional Flow - Alternative

1\. The teacher chooses Event and selects several of their own classes (FR-001, BR-001).
2\. The teacher changes the update type or the class. The system resets the class-related selections for the teacher to choose again (FR-001, BR-009).
3\. The teacher opens a photo and changes the children, learning domains and activities of that photo only (FR-003, FR-004, BR-004).
4\. The teacher adds a new activity, or adds a new album for the class (FR-004, FR-007, BR-005, BR-008).
5\. The teacher removes a selected photo or video (FR-002).

### Functional Flow - Exceptions

1\. A child has no media consent. The child’s name is greyed out and cannot be selected, with the reason shown (VAL-001).
2\. A video is too long, a file is too large, or a file is not a photo or video. The system does not add the file (VAL-002).
3\. There is no photo or video; or the audience is tagged children but no child is tagged. The system does not continue (VAL-003, VAL-004).
4\. An Event update has no class selected, or the update has no album selected. The system does not continue (VAL-005).
5\. The app cannot open the camera. The system lets the teacher use the phone camera or pick from the library (FR-002, BR-002).

### Business Rules

| BR ID | Rule |
|---|---|
| BR-001 | Teachers can select only the classes they are in charge of, for both Class and Event updates. A Class update has one class; an Event update has one or more classes. |
| BR-002 | An update contains only photos and videos, taken or recorded in the app or picked from the library. A video is at most 2 minutes long; recording stops automatically at 2 minutes. The maximum file size is set by brand, with a proposed 200 MB for a video and 20 MB for a photo. |
| BR-003 | Only children of the selected classes with active media consent can be tagged. An Event update shows children by class. Tagging children is optional. |
| BR-004 | Children, learning domains and activities tagged for the whole update apply to every photo and video; teachers can change them for each photo or video. |
| BR-005 | Learning domains come from the domains (Domain) of the checklist in use for the level of the selected class (BBA-114); teachers cannot add new ones. Activities are selected or added by the teacher. |
| BR-006 | A private note is written for each tagged child and is optional. Only that child’s parents can read it. |
| BR-007 | The audience is one of two values. Whole class: all parents of the class; for an Event update this is All selected classes, all parents of the selected classes. Tagged children only: parents of the tagged children. The default is Whole class. |
| BR-008 | An album belongs to the class, not to the teacher. A new album created in an Event update belongs to all selected classes. Choosing an album is required. |
| BR-009 | Changing the update type or the class resets the selected children, notes, learning domains, activities and album for the teacher to choose again. Photos, videos, Caption and Post content are kept. |

### Validation Rules

| VAL ID | Condition | System Response |
|---|---|---|
| VAL-001 | A child without active media consent is selected. | The child cannot be selected. Show under the child’s name: “No media consent yet.” |
| VAL-002 | A video is longer than the limit; a photo or video exceeds the brand’s file size; the file is not a photo or video. | Do not add the file. Show: “Videos can be up to 2 minutes.”, “Photos can be up to {n} MB.”, “Videos can be up to {n} MB.” or “Only photos and videos can be added.” |
| VAL-003 | There is no photo or video. | Do not continue. Show: “Add at least one photo or video.” |
| VAL-004 | The audience is Tagged children only but no child is tagged. | Do not continue. Show: “Tag at least one child.” |
| VAL-005 | An Event update has no class selected, or the update has no album selected. | Do not continue. Show: “Select a class.” or “Select an album.” |

### UI References

| Screen ID / Version | Reference / Link |
|---|---|
| BBA-235: UI-US-001-01 - Post a moment | Class updates › Post a moment: https://prototypeweb-six.vercel.app/parents.html?doc=mobi-235 |
| BBA-235: UI-US-001-02 - Camera | Take photo or video button |
| BBA-235: UI-US-001-03 - Edit media | Edit button under a photo or video |

### UI Components / Field Specification

| Field / Component | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Type | Single select | Yes | Class | BR-001; BR-009 | Class or Event. Changing the update type resets the selections according to BR-009. |
| Class / Classes | Select; multi-select for Event | Yes | Current class | BR-001; BR-009; VAL-005 | The list contains only the classes the teacher is in charge of. |
| Photos and videos | Multi-file select | Yes | Blank | VAL-002; VAL-003 | Take photo or video opens the in-app camera, which takes or records several times; Pick from library selects several files. Show the length and file size limits. Each file has Edit and Remove buttons. |
| Tag children | Multi-select | Yes when the audience is Tagged children only | Blank | VAL-001; VAL-004 | List of children in the selected classes, grouped by class for Event; children without media consent are greyed out. |
| Learning domain | Multi-select | No | Blank | BR-005 | Learning domains in the checklist of the level. |
| Activity | Multi-select, add new | No | Blank | BR-005 | Select from the list; an input box and an Add button to add a new one. |
| Caption | Text input | No | Blank | FR-005 | Title of the update. |
| Post content | Multiline text | No | Blank | FR-005 | Shared content of the update. |
| Note for each tagged child | Multiline text | No | Blank | BR-006 | One box for each tagged child. |
| Audience | Single select | Yes | Whole class | BR-007; VAL-004 | Two options according to BR-007, with a line stating which parents see the update. |
| Class album | Select or enter a new name | Yes | Blank | BR-008; VAL-005 | Albums of the selected classes; an input box and an Add button to add a new album. |
| Next | Button | — | — | VAL-003; VAL-004; VAL-005 | Open the review screen (US-002). |

### Data and Audit

| ID | Requirement |
|---|---|
| DATA-001 | Store the update: type, classes, photos, videos, children, learning domains and activities by photo, Caption, Post content, private notes by child, audience, album, created by, time. Store new albums by class. Read the file size limits by brand and the learning domains from the checklist (BBA-114). |

### Acceptance Criteria

| AC ID | Given | When | Then | Related Rules |
|---|---|---|---|---|
| AC-001 | Farah is in charge of Sunbeams and Daisies, not Honeycombs; the current class is Sunbeams. | Farah selects Post a moment. | Type is Class and Class is Sunbeams; the list has Sunbeams and Daisies, not Honeycombs. | FR-001; BR-001 |
| AC-002 | As in AC-001. | Farah sets Type to Event and selects Sunbeams and Daisies. | Both classes can be selected; the children list is grouped by Sunbeams and Daisies; the default audience is All selected classes. | FR-001; BR-001; BR-003; BR-007 |
| AC-003 | An Event update has Sunbeams and Daisies, 2 photos, a Caption, Ethan and Mia tagged, notes, learning domains, activities and an album. | Farah changes Type to Class, with class Sunbeams. | Children, notes, learning domains, activities and album are blank to choose again; the 2 photos and the Caption are kept. | BR-009 |
| AC-004 | Farah is composing an update for Sunbeams. | Farah takes 1 photo, records 1 video, picks 4 photos from the library, then removes 1 photo. | The update has 4 photos and 1 video. | FR-002; BR-002 |
| AC-005 | Mia has no media consent; Ethan has active media consent. | Farah opens Tag children. | Ethan can be selected; Mia is greyed out with “No media consent yet.” | FR-003; BR-003; VAL-001 |
| AC-006 | An update has 4 photos, with Ethan and Noah tagged for the whole update. | Farah removes Noah from photo 3. | Photo 3 has only Ethan tagged; the other 3 photos have Ethan and Noah tagged. | FR-003; BR-004 |
| AC-007 | The checklist of level N2 has Literacy and Numeracy; Sunbeams is an N2 class. | Farah composes an update for Sunbeams, opens Learning domain, selects the activity “Story time” and adds the activity “Water play”. | Learning domain has Literacy and Numeracy, and no new domain can be added; the update has two activities, “Story time” and “Water play”. | FR-004; BR-005 |
| AC-008 | An update has Ethan and Noah tagged; Farah writes a note for Ethan and leaves Noah’s note blank; the update is posted. | Ethan’s parents and Noah’s parents open the update. | Both can read the Caption and Post content; only Ethan’s parents can read Ethan’s note. | FR-005; BR-006; DATA-001 |
| AC-009 | A posted update has the audience Tagged children only, with Ethan tagged. | The parents of Noah, who is in the same class, open the feed. | The update is not shown. | FR-006; BR-007 |
| AC-010 | The audience is Tagged children only and no child is tagged. | Farah selects Next. | The system does not continue; “Tag at least one child.” is shown. | VAL-004 |
| AC-011 | The update has no photo or video. | Farah selects Next. | The system does not continue; “Add at least one photo or video.” is shown. | VAL-003 |
| AC-012 | The brand limit is 200 MB for videos and 20 MB for photos. | Farah picks a video of 2 minutes 30 seconds, a 250 MB video, a 25 MB photo and an audio file. | No file is added; the matching message in VAL-002 is shown. | BR-002; VAL-002 |
| AC-013 | Farah is recording a video in the app. | The video reaches 2 minutes. | Recording stops automatically and the video is added to the update. | FR-002; BR-002 |
| AC-014 | The first update has Type set to Event and no class selected; the second update is complete except that no album is selected. | Farah selects Next in each update. | The system does not continue; “Select a class.” and “Select an album.” are shown respectively. | BR-008; VAL-005 |
| AC-015 | Farah creates the album “Water Play Week” for class Sunbeams. | Another teacher of class Sunbeams opens the Album list. | “Water Play Week” is in the list. | FR-007; BR-008 |

## 6.2 BBA-235: US-002 - Review, Post or Send for Review

### User Story

As a Teacher, I want to review the update before sending it and know who will approve it, so that parents receive the right content.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-008 | Review the update before sending. |
| FR-009 | Post the update immediately when the centre has photo review off. |
| FR-010 | Send the update for review when the centre has photo review on. |
| FR-011 | Show the update in the feed and put its photos into albums when the update is posted. |

### Functional Flow - Main

1\. The system shows the review screen: update type, class, photos, videos, content, notes for children, audience, number of tagged children and the albums the photos will go into (FR-008, BR-012).
2\. The centre has photo review on: the teacher selects Send for review; the update waits for review (FR-010, BR-010).
3\. The update is approved: the system posts it to the feed and puts its photos into albums (FR-011, BR-011, BR-012).

### Functional Flow - Alternative

1\. The centre has photo review off: the teacher selects Post; the update is posted immediately (FR-009, BR-010).
2\. The teacher selects Back to edit the update (FR-008).

### Functional Flow - Exceptions

1\. Sending fails. The system keeps the update content and allows sending again (VAL-006).
2\. A tagged child loses media consent before the update is sent. The system does not send the update and identifies the child (VAL-007).

### Business Rules

| BR ID | Rule |
|---|---|
| BR-010 | The Teacher App has no option to turn photo review on or off; this centre setting is on the web (BBA-237) and the app only follows it. Photo review on: the button is Send for review, the update is Waiting for review and parents do not see it yet. Photo review off: the button is Post and the update is posted immediately. |
| BR-011 | A posted update has the status Posted and shows in the feed of the selected audience; parents in the audience receive an in-app notification. An Event update shows to parents according to their child’s class. |
| BR-012 | When an update is Posted, each photo and video goes into: the selected album; the class album; the album of each child tagged in the photo; the album of each tagged learning domain. Activities do not create albums. Example: for a Class update with 5 photos, 10 tagged children, 5 learning domains and 1 selected album, all 5 photos are in the selected album, the class album, each child’s album (10 albums) and each learning domain’s album (5 albums). Updates waiting for review or sent back are not in any album. For a Tagged children only update, photos show only to parents of the tagged children, in every album. |

### Validation Rules

| VAL ID | Condition | System Response |
|---|---|---|
| VAL-006 | The connection is lost or an error occurs while sending. | Do not send. Keep the update content. Show: “Not sent yet. Try again.” |
| VAL-007 | A tagged child no longer has media consent at the time of sending. | Do not send. Show: “{Child name} no longer has media consent. Remove the child from the update to send it.” |

### UI References

| Screen ID / Version | Reference / Link |
|---|---|
| BBA-235: UI-US-002-01 - Review before posting | Next button in Post a moment |

### UI Components / Field Specification

| Field / Component | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Update review | Screen | — | — | FR-008 | Update type, class, Caption, Post content; photos and videos with children, learning domains and activities; notes for children; audience, number of tagged children, and the albums the photos will go into with the number of photos and videos in each album. |
| Reviewer | Text | — | Shown when the centre has photo review on | BR-010 | Centre Director or a user granted review permission. |
| Back | Button | — | — | FR-008 | Go back to edit, keeping the entered content. |
| Post / Send for review | Button | — | According to the centre setting | BR-010; VAL-006; VAL-007 | Post the update or send it for review. |

### Data and Audit

| ID | Requirement |
|---|---|
| DATA-002 | Store the update status, sent time, posted time, audience and the albums the photos went into. Record history: create, send for review, post. |

### Acceptance Criteria

| AC ID | Given | When | Then | Related Rules |
|---|---|---|---|---|
| AC-016 | An update has 4 photos, 2 tagged children and the audience Whole class. | Farah selects Next. | The review screen shows the 4 photos, content, notes for children, Whole class, 2 tagged children and the albums. | FR-008 |
| AC-017 | Small Wonder Tampines has photo review on. | Farah opens the review screen and sends the update. | The button is Send for review, with a line stating who reviews; the update is Waiting for review; parents do not see it yet. | FR-010; BR-010; DATA-002 |
| AC-018 | The centre has photo review off. | Farah selects Post. | The update is Posted; parents of the class see it and receive a notification. | FR-009; FR-011; BR-010; BR-011 |
| AC-019 | A Class update of Sunbeams has 5 photos, 10 children and 5 learning domains tagged for the whole update, and the album “Water Play Week” selected; the update is waiting for review. | The Centre Director approves the update. | Before approval, no album has the photos of the update. After approval, the 5 photos are in “Water Play Week”, the Sunbeams album, each child’s album and each learning domain’s album; there is no album by activity. | FR-011; BR-012 |
| AC-020 | A posted update has Ethan tagged in photo 1 and Noah tagged in photo 2. | Ethan’s album and Noah’s album are opened. | Ethan’s album has only photo 1; Noah’s album has only photo 2. | BR-004; BR-012 |
| AC-021 | An Event update of Sunbeams and Daisies is posted with the audience All selected classes. | Parents of Sunbeams, Daisies and Honeycombs open the feed. | Parents of Sunbeams and Daisies see the update; parents of Honeycombs do not. | FR-011; BR-007; BR-011 |
| AC-022 | A Tagged children only update is posted with Ethan tagged. | Noah’s parents open the class album. | The photos of the update are not shown. | BR-012 |
| AC-023 | The device is offline. | Farah selects Post. | “Not sent yet. Try again.” is shown; photos, content and tagged children are kept. | VAL-006 |
| AC-024 | Ethan’s parents withdraw media consent while Farah is composing the update. | Farah selects Post. | The update is not sent; “Ethan no longer has media consent. Remove the child from the update to send it.” is shown. | VAL-007 |

## 6.3 BBA-235: US-003 - Track and Edit Sent-Back Updates

### User Story

As a Teacher, I want to see which updates are sent back and why, so that I can edit and resubmit them right on my phone.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-012 | View the updates of the current class and their status; switch class and filter by status. |
| FR-013 | View the comment on a sent-back update. |
| FR-014 | Edit a sent-back update and resubmit it. |

### Functional Flow - Main

1\. The teacher opens Class updates and views the status of the updates; a notice for sent-back updates shows at the top of the list (FR-012, BR-013).
2\. The teacher opens a Sent back update and reads the comment, who sent it back and when (FR-013).
3\. The teacher selects Edit and resubmit, edits and reviews the update, then selects Resubmit. The update returns to Waiting for review (FR-014, BR-014).

### Functional Flow - Alternative

1\. The teacher switches class at the top of the screen or filters by status (FR-012).

### Functional Flow - Exceptions

1\. The edited update is not ready to send. The system shows the same errors as when creating an update (VAL-001 to VAL-007).
2\. The update is no longer Sent back when resubmitted. The system does not save and shows an error (VAL-008).

### Business Rules

| BR ID | Rule |
|---|---|
| BR-013 | An update has one of three statuses: Waiting for review, Sent back, Posted. Teachers see the updates of the classes they are in charge of, including updates by other teachers. An Event update shows in all of its classes. |
| BR-014 | Only the author can edit a Sent back update. On the Teacher App, Waiting for review and Posted updates are view-only. |

### Validation Rules

| VAL ID | Condition | System Response |
|---|---|---|
| VAL-008 | An update that is no longer Sent back is resubmitted. | Do not save. Show: “This update has already been processed.” and the latest status. |

### UI References

| Screen ID / Version | Reference / Link |
|---|---|
| BBA-235: UI-US-003-01 - Class updates | Class updates in the bottom bar |
| BBA-235: UI-US-003-02 - Sent-back update | View update on a Sent back update |

### UI Components / Field Specification

| Field / Component | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Switch class | Select | — | The teacher’s first class | FR-012; BR-001 | At the top of the screen, shown when the teacher has several classes; the list and new updates follow the selected class. |
| Status filter | Select | — | All statuses | FR-012 | Waiting for review, Sent back, Posted. |
| Sent-back notice | Information block | — | Shown when the teacher has a Sent back update | FR-013 | States the update and the comment; the View button opens the update. |
| Update list | List | — | Newest first | BR-013 | Photos, update type for Event, Caption, Post content, class, author, time, status. |
| Reviewer comment | Information block | — | Shown when the update is Sent back | FR-013 | Comment, who sent it back, time. |
| Edit and resubmit / Resubmit | Button | — | Shown to the author when the update is Sent back | FR-014; BR-014; VAL-008 | Open the form with the submitted content; Resubmit sends it for review again. |
| History | List | — | Newest first | FR-013 | Create, send, send back, resubmit and post entries; user, time, changed content. |

### Data and Audit

| ID | Requirement |
|---|---|
| DATA-003 | Record history for each edit and resubmission: user, time, content before and after. |

### Acceptance Criteria

| AC ID | Given | When | Then | Related Rules |
|---|---|---|---|---|
| AC-025 | Farah is in charge of Sunbeams and Daisies. Sunbeams has 1 Sent back update and 1 Waiting for review update; Daisies has 2 Posted updates. | Farah opens Class updates in Sunbeams and filters Status = Sent back; then switches to Daisies and clears the filter. | The first time, there is 1 update and the sent-back notice at the top of the list. The second time, there are 2 Posted updates of Daisies. | FR-012; BR-013 |
| AC-026 | Farah’s update is sent back with the comment “Photo 2 shows a child’s name tag”. | Farah opens the update. | The comment, who sent it back and the time are shown. | FR-013 |
| AC-027 | Farah’s update is Sent back. | Farah replaces photo 2 and selects Resubmit. | The update is Waiting for review; the history has the resubmission. | FR-014; BR-014; DATA-003 |
| AC-028 | Farah’s update is Waiting for review. | Farah opens the update. | The update is view-only; there is no edit button or Resubmit. | BR-014 |
| AC-029 | Farah’s update is Sent back and open on two devices; Farah has resubmitted it on the first device. | Farah selects Resubmit on the second device. | The update is not saved; “This update has already been processed.” and the status Waiting for review are shown. | VAL-008 |

# 7. Glossary

| Term | Definition in This FRS |
|---|---|
| Update (Class / Event) | A photo and video post sent to parents: Class for one class, Event for an event of one or more classes. Created on the Teacher App with Post a moment. |
| Media consent | A parent’s active consent to the use of the child’s photos. |
| Private note | Content written for one tagged child, readable only by that child’s parents. |
| Audience | The group of parents who see the update: Whole class (All selected classes for an Event update) or Tagged children only. |
| Feed | The list of posted updates on the Parents App and Teacher App. |
