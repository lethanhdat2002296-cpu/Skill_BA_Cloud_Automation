**[FRS] Parents App: GIRO status and failed deductions (BBA-233)**

Project: Busy Bees Asia CRM / SMS     Module: Parents App › Fees

Feature: View the GIRO mandate status and next deduction; view the reason for a failed deduction and the retry; pay by PayNow

Document ID: FRS-S7_BBA-233

Version: 0.1     Status: Pending confirmation     Date: 23/12/2026

Prepared by: Business Analysis     Approved by: Hai Nguyen     Sign-off: BBA

# 1. Document Control

| Version | Date | Author | Change Summary | Approval |
|---|---|---|---|---|
| 0.1 | 23/12/2026 | Business Analysis | Initial document for BBA-233. | Pending confirmation |

# 2. Purpose and Background

Parents who pay fees by GIRO need to know whether the mandate is ready to use and when the next deduction takes place. When a bank deduction fails and Finance has sent the notification, the parent sees the failed amount and the reason, knows whether there is a retry, and can pay by PayNow.

# 3. Scope

| In Scope | Out of Scope |
|---|---|
| **Parents App:** status of the child’s GIRO and CDA mandates; next deduction; collection status on the Payment and invoices; failed deduction banner with the reason; retry information; Pay now button that opens PayNow. | Registering and editing mandates (BBA-90, BBA-93).<br>Creating collection batches and importing bank results (BBA-218 to BBA-222).<br>Finance review and sending of failed deduction notifications (BBA-224).<br>Declaring a bank transfer (BBA-183).<br>PayNow payment screen and processing (BBA-234).<br>Reminders to keep sufficient funds before the deduction date. |

# 4. Actors, Roles and Access

| Actor | Scope | Permissions / Responsibilities |
|---|---|---|
| Parent | Children linked to the parent. | View GIRO status, deductions and failure reasons; pay by PayNow. |
| System | Mandates, collection batches, Payments and invoices of the child. | Show the latest status; show or hide the payment button. |

# 5. Feature Overview and Breakdown

| **Module** | **Feature** | **Description** | **User Story** |
|---|---|---|---|
| **Fees** | GIRO status | Mandate status, next deduction, collection status on the Payment and invoices. | US-001 |
| Fees | Failed deduction | Banner, bank reason, retry, Pay now button. | US-002 |

# 6. Functional Requirements by User Story

## 6.1 BBA-233: US-001 - View GIRO status and next deduction

### User Story

As a parent, I want to know whether my child’s GIRO is ready to use and when the bank will deduct money, so that I can keep enough funds in the account.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-001 | View the child’s GIRO and CDA mandates and their status. |
| FR-002 | View the next deduction: date, account type, amount, invoices. |
| FR-003 | View the collection status on the Payment and each invoice. |

### Functional Flow - Main

1\. The parent opens Fees for the selected child. The system shows the GIRO section with the mandate status (FR-001, BR-001, BR-002).
2\. The system shows the date, account type, amount and invoices of the next deduction (FR-002, BR-003).
3\. The parent opens a Payment that is being collected. The invoice shows “Being collected by GIRO”; the Payment has no payment button (FR-003, BR-004).

### Functional Flow - Alternative

1\. A parent with several children selects another child. The system shows the GIRO of that child (BR-001).
2\. The child has no mandate. The GIRO section shows Not set up (BR-002).

### Functional Flow - Exceptions

1\. No deduction is scheduled. The system shows a replacement line (VAL-001).
2\. The data cannot be loaded. The system shows an error and allows a retry (VAL-002).

### Business Rules

| BR ID | Rule |
|---|---|
| BR-001 | The GIRO section is shown for children of centres in Singapore, for the selected child. Parents only see children linked to them. Only the last 4 digits of the account number are shown. |
| BR-002 | The mandate status shown to parents follows the table in the UI section: Not set up, Pending with parent, Pending with bank, Active, Rejected, No longer active. A Deactivated or Terminated mandate that has a replacement mandate is not shown. |
| BR-003 | The next deduction is the nearest deduction date among the collection batches submitted to the bank (Submitted) that include the child’s invoices and have no result yet. Each instruction is one row with the account type, the amount submitted to the bank and the invoices in the instruction. An invoice collected from both CDA and GIRO has two rows. |
| BR-004 | A Payment is locked while at least one of its instructions has no final bank result, even if the Payment is overdue. While locked, the invoice being collected shows “Being collected by GIRO” and the deduction date; the Payment has no payment button and shows “GIRO in progress. Please wait for the remaining bank results before paying.” The Payment is unlocked when all its instructions have a result. |

### Validation Rules

| VAL ID | Condition | System Response |
|---|---|---|
| VAL-001 | The child has no invoice in a collection batch awaiting results. | Show: “No deduction is scheduled.” |
| VAL-002 | GIRO data cannot be loaded. | Show: “GIRO information could not be loaded. Try again.” and the Retry button. |

### UI References

| Screen ID / Version | Reference / Link |
|---|---|
| BBA-233: UI-US-001-01 - Fees: GIRO section |  |
| BBA-233: UI-US-001-02 - Payment and invoice details |  |

### UI Components / Field Specification

| Field / Component | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Account type | Text | — | GIRO or CDA | FR-001 | One row per mandate. |
| Bank, account number | Text | — | •••• last 4 digits | BR-001 | View only. |
| Not set up | Status label | — | The child has no mandate | BR-002 | “GIRO is not set up.” |
| Pending with parent | Status label | — | Mandate Pending with Parent | BR-002 | “Waiting for you to complete the setup with your bank.” |
| Pending with bank | Status label | — | Mandate Pending with Bank | BR-002 | “The bank is processing your application.” |
| Active | Status label | — | Mandate Active | BR-002 | “In use for fee collection.” |
| Rejected | Status label | — | Mandate Rejected | BR-002 | “Rejected by the bank: {reason}.” |
| No longer active | Status label | — | Mandate Deactivated or Terminated, with no replacement mandate | BR-002 | “GIRO is no longer active. Please contact the centre.” |
| Next deduction | Text | — | — | BR-003; VAL-001 | Date; one row per instruction with account type, amount and invoices. Select an invoice to open its details. |
| GIRO status of the invoice | Text | — | Shown when the invoice is being collected | BR-004 | “Being collected by GIRO” and the deduction date. |
| Payment lock message | Text | — | Shown when the Payment is locked | BR-004 | “GIRO in progress. Please wait for the remaining bank results before paying.” |

### Data and Audit

| ID | Requirement |
|---|---|
| DATA-001 | Read mandates (account type, bank, last 4 digits, status, reason, replacement mandate), collection batches and instructions (deduction date, status, account type, Payment, invoices, amount). The Parents App does not write this data. |

### Acceptance Criteria

| AC ID | Given | When | Then | Related Rules |
|---|---|---|---|---|
| AC-001 | Emma has a DBS GIRO mandate ending in 3391, Active. | Emma’s parent opens Fees. | GIRO, DBS, •••• 3391, Active are shown; the full account number is not shown. | FR-001; BR-001; BR-002; DATA-001 |
| AC-002 | Ethan has an Active CDA mandate; Mia has no mandate; both have the same parent. | The parent switches from Ethan to Mia. | Ethan shows CDA Active; Mia shows Not set up. | BR-001; BR-002 |
| AC-003 | Noah’s mandate was rejected by the bank with the reason “Signature mismatch”. | Noah’s parent opens Fees. | Rejected and “Rejected by the bank: Signature mismatch.” are shown. | BR-002 |
| AC-004 | Emma’s old mandate is Terminated and the replacement mandate is Active. | Emma’s parent opens Fees. | Only the Active mandate is shown. | BR-002 |
| AC-005 | Emma’s 01/2027 invoice, SGD 850, is in a GIRO instruction submitted to the bank, deduction date 05/01/2027, with no result yet. | Emma’s parent opens Fees, then opens the Payment. | Next deduction: 05/01/2027, GIRO, SGD 850; the invoice shows “Being collected by GIRO”; the Payment shows the lock message and has no payment button. | FR-002; FR-003; BR-003; BR-004 |
| AC-006 | Ethan’s SGD 560 invoice has two instructions on 05/01/2027: CDA SGD 460 and GIRO SGD 100; neither has a result yet. | Ethan’s parent opens Fees. | Next deduction has two rows: CDA SGD 460 and GIRO SGD 100, for the same invoice. | FR-002; BR-003 |
| AC-007 | Emma’s Payment has 2 invoices: one is being collected, the other is overdue and not in a collection batch. | Emma’s parent opens the Payment. | The Payment shows the lock message and has no payment button for either invoice. | FR-003; BR-004 |
| AC-008 | Emma’s invoice is in a collection batch that is still Draft. | Emma’s parent opens Fees. | “No deduction is scheduled.” is shown. | BR-003; VAL-001 |
| AC-009 | The device is offline. | The parent opens Fees. | “GIRO information could not be loaded. Try again.” and the Retry button are shown. | VAL-002 |

## 6.2 BBA-233: US-002 - Handle failed deductions

### User Story

As a parent, I want to know why a deduction failed and to pay right away, so that the payment does not become overdue.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-004 | Show the failed deduction banner on Home and Fees. |
| FR-005 | Show the failed amount, the bank reason and the outstanding amount. |
| FR-006 | Show retry information. |
| FR-007 | Open PayNow for the Payment from the banner or the Payment page. |

### Functional Flow - Main

1\. The bank rejects the instruction. Finance reviews it and sends the notification (BBA-224). The system shows the banner on the child’s Home and Fees (FR-004, BR-005, BR-006).
2\. The parent opens the banner. The Payment shows the deduction date, account type, invoices, failed amount, reason, outstanding amount and retry (FR-005, FR-006, BR-007, BR-008).
3\. The parent selects Pay now. The system opens PayNow with the outstanding amount of the Payment (FR-007, BR-009).
4\. The invoices in the instruction are fully paid. The banner is no longer shown (BR-010).

### Functional Flow - Alternative

1\. Finance has not sent the notification. The system does not show the banner or the reason; the parent can still pay once the Payment is unlocked (BR-005, BR-009).
2\. Another instruction of the Payment has no result yet. The system shows the lock message without the Pay now button (BR-004, BR-009).
3\. The invoice is in a retry batch. The system shows the retry date without the Pay now button (BR-004, BR-008).
4\. The parent does not pay right away. The banner stays (BR-010).

### Functional Flow - Exceptions

1\. The Payment is no longer eligible when the parent selects Pay now. The system does not open PayNow and reloads the Payment (VAL-003).

### Business Rules

| BR ID | Rule |
|---|---|
| BR-005 | A failed deduction is determined per instruction. An instruction is shown as failed when the bank has rejected it (Bank Rejected), Finance has sent the notification for that instruction, and the instruction still has invoices that are not fully paid. When an invoice is collected from two accounts, each instruction has its own result; only the rejected part is failed. |
| BR-006 | Home shows at most one fee reminder, in this order: failed deduction, overdue invoice, upcoming invoice. When several instructions have failed, the banner states the number of failed deductions and opens Fees. |
| BR-007 | The reason comes from the bank result and is shown exactly as in the notification sent by Finance. If the bank returns only a code, the code is shown. If there is no reason, “The bank did not provide a reason.” is shown. The system never infers a reason and does not show the full account number, DDA reference or internal notes. |
| BR-008 | The system does not retry automatically. The retry is the second deduction (2nd DD) created by Finance in BBA-218 for outstanding invoices with a due date on or before the deduction date. Once this batch is submitted to the bank, the retry date is shown. If there is none, “No retry is scheduled.” is shown. |
| BR-009 | The Pay now button is shown when the Payment has an outstanding amount, is not locked under BR-004 and has no bank transfer declaration pending verification. The button does not depend on whether Finance has sent the notification. The PayNow amount is the current outstanding amount of the Payment. |
| BR-010 | The banner of an instruction is removed when all its invoices are fully paid, cancelled or in a retry batch submitted to the bank. If the retry also fails, BR-005 applies again to the new instruction. |

### Validation Rules

| VAL ID | Condition | System Response |
|---|---|---|
| VAL-003 | The Payment is fully paid, cancelled, locked or pending bank transfer verification when the parent selects Pay now. | Do not open PayNow. Show: “This payment has just been updated.” and the latest status. |

### UI References

| Screen ID / Version | Reference / Link |
|---|---|
| BBA-233: UI-US-002-01 - Home: banner |  |
| BBA-233: UI-US-002-02 - Payment with a failed deduction |  |

### UI Components / Field Specification

| Field / Component | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Failed deduction banner | Banner | — | Shown under BR-005, BR-010 | FR-004; BR-006 | “GIRO deduction failed” or “CDA deduction failed”, failed amount, invoices, View and Pay now buttons. |
| Failed instructions | List | — | — | FR-005; BR-005 | One row per instruction: deduction date, account type, invoices, failed amount. |
| Reason | Text | — | — | FR-005; BR-007 | The reason; “Bank reason code: {code}.”; or “The bank did not provide a reason.” |
| Outstanding amount | Amount | — | Current | FR-005; BR-009 | Outstanding amount of the Payment, shown separately from the failed amount. |
| Retry | Text | — | “No retry is scheduled.” | FR-006; BR-008 | Retry date and amount. |
| Pay now | Button | — | Shown under BR-009 | FR-007; VAL-003 | Opens PayNow for the Payment (BBA-234). |

### Data and Audit

| ID | Requirement |
|---|---|
| DATA-002 | Read rejected instructions: deduction date, account type, amount, Payment, invoices, code and reason, time Finance sent the notification, retry batch. Read the outstanding amount and lock status of the Payment and any bank transfer declaration pending verification. |

### Acceptance Criteria

| AC ID | Given | When | Then | Related Rules |
|---|---|---|---|---|
| AC-010 | Emma’s GIRO instruction of SGD 850 on 05/01/2027 was rejected by the bank with the reason “Insufficient funds”; Finance has sent the notification. | Emma’s parent opens Home, then opens the banner. | Home shows the failed deduction banner; the Payment shows 05/01/2027, GIRO, SGD 850, the invoice, “Insufficient funds” and the Pay now button. | FR-004; FR-005; FR-007; BR-005; BR-009; DATA-002 |
| AC-011 | Emma’s GIRO instruction of SGD 850 on 05/01/2027 was rejected by the bank with the reason “Insufficient funds”; Finance has not sent the notification; the Payment is unlocked. | Emma’s parent opens Home, then opens the Payment. | Home has no failed deduction banner; the Payment shows SGD 850 outstanding and the Pay now button, without a reason. | FR-004; BR-005; BR-009 |
| AC-012 | Ethan’s SGD 560 invoice has a successful CDA instruction of SGD 460 and a rejected GIRO instruction of SGD 100; Finance has sent the notification. | Ethan’s parent opens the Payment. | The failed instruction is GIRO SGD 100; the outstanding amount is SGD 100; the CDA instruction is not shown as failed. | FR-005; BR-005 |
| AC-013 | One GIRO instruction for Emma covering 2 invoices was rejected; Finance has sent the notification. | Emma’s parent opens the banner. | There is one failed deduction row, listing the 2 invoices and the amount of the instruction. | FR-005; BR-005 |
| AC-014 | Emma has one failed instruction with the notification sent and one overdue invoice. | Emma’s parent opens Home. | Home only shows the failed deduction banner. | BR-006 |
| AC-015 | Emma has 2 failed instructions with notifications sent. | Emma’s parent opens Home. | There is one banner stating 2 failed deductions; selecting the banner opens Fees. | BR-006 |
| AC-016 | Three rejected instructions have notifications sent: the first has the reason “Insufficient funds”, the second has only the code R05, the third has no code or reason. | The parent opens each Payment. | “Insufficient funds”, “Bank reason code: R05.” and “The bank did not provide a reason.” are shown in turn. | FR-005; BR-007 |
| AC-017 | Ethan’s Payment has a rejected GIRO instruction with the notification sent; the CDA instruction has no result yet. | Ethan’s parent opens the Payment, then opens it again after the CDA instruction succeeds. | The first time, the failed GIRO instruction and the lock message are shown without Pay now. The second time, Pay now is shown with the outstanding amount after the CDA portion is deducted. | BR-004; BR-009 |
| AC-018 | The invoice in the failed instruction is not yet in a retry batch. | The parent opens the Payment. | “No retry is scheduled.” and the Pay now button are shown. | FR-006; BR-008; BR-009 |
| AC-019 | The invoice in the failed instruction is in a retry batch submitted to the bank, dated 20/01/2027. | The parent opens Home and the Payment. | Home has no banner for the old instruction; the Payment shows the retry date 20/01/2027 and the lock message, without Pay now. | FR-006; BR-004; BR-008; BR-010 |
| AC-020 | The retry on 20/01/2027 was also rejected by the bank. | The parent opens Home before and after Finance sends the notification for this retry. | Before it is sent there is no banner; after it is sent there is a banner with the deduction date 20/01/2027. | BR-005; BR-010 |
| AC-021 | A Payment of SGD 850 has a failed instruction and SGD 300 has been paid. | The parent selects Pay now. | PayNow opens with the amount SGD 550. | FR-007; BR-009 |
| AC-022 | The parent has declared a bank transfer for the Payment, pending verification. | The parent opens the Payment. | There is no Pay now button. | BR-009 |
| AC-023 | The invoices in the failed instruction have just been fully paid by PayNow. | The parent opens Home again. | The banner of the instruction is no longer shown. | BR-010 |
| AC-024 | The parent has a Payment with a failed instruction open; the centre has just recorded full payment. | The parent selects Pay now. | PayNow does not open; “This payment has just been updated.” and the paid status are shown. | VAL-003 |

# 7. Open Questions

| OQ | Decision owner | Question | Current draft assumption |
|---|---|---|---|
| OQ-003 | BBA | BBA-224 uses a “parent-facing bank reason”. Who writes this text for each bank code? | Show the reason returned by the bank as is; if there is only a code, show the code. |
| OQ-004 | BBA | Do parents in Malaysia see the GIRO section? | The GIRO section is only shown for children of centres in Singapore. |
| OQ-005 | BBA | Which of the child’s parents can view GIRO and the failed deduction banner: everyone linked to the child or only the billing contact? The notification in BBA-224 is sent only to the billing contact. | All parents linked to the child. |
| OQ-006 | Hai Nguyen | Please confirm: parents only see a deduction once the collection batch has been submitted to the bank, and do not see Draft batches. | As in BR-003. |

# 8. Glossary

| Term | Definition in This FRS |
|---|---|
| GIRO | A payment method where the bank automatically deducts money from the parent’s account to pay fees. |
| Mandate | Direct debit authorisation between the parent, the bank and the billing organisation. |
| CDA | Child Development Account in Singapore, used to pay approved items. |
| Payment | A payment request for the child, covering one or more invoices. |
| Collection batch | A list of instructions submitted to the bank for deduction on one date. |
| Instruction | A request to deduct an amount from one GIRO or CDA account, for one or more invoices. |
| Retry (2nd DD) | The second deduction for outstanding invoices that are due, including amounts that failed in the first deduction. |
| PayNow | Payment by QR code in Singapore. |
