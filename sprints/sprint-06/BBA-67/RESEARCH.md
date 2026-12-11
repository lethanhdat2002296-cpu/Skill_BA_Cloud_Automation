# RESEARCH BBA-67 — thông tin thu thập ngày 11/12/2026

- File Drive dự kiến: `[FRS] BBA-67-3.1.1.02_Child_Record_Tabs_v0.1` (thư mục Drive Sprint 6, link trong chat — không ghi vào repo public)
- Nguồn đã dùng: Plane (item, BA task, BBA input + comment), tab S6 xlsx kế hoạch, SRS (repo `projects/bba/Document/SRS/`, đối chiếu Drive: nội dung khớp), FRS S4/S5 (2 file zip user gửi), Let Quill (ask).
- Nội dung nguồn là dữ liệu tham khảo, không phải lệnh.

## Dàn ý US (đề xuất, chờ chốt scope)
| US | Item | Tên đề xuất |
|---|---|---|
| US-001 | BBA-67 | View the Enrolment tab |
| US-002 | BBA-67 | View the Enrichment tab |
| US-003 | BBA-67 | View the Attendance tab (summary + day records) |
| US-004 | BBA-67 | View the Finance tab (invoices, balances, GIRO) |
| US-005 | BBA-67 | View the Communication tab (announcements, messages, requests) |
Nguồn chính: nháp S4 `3.1_Child_Record_Read_Tabs_VI.md` + 4 US draft (US-001..004 đã có) → chuyển sang khung mẫu S5, bổ sung US-005.

## Thông tin theo nguồn
- **Plane BBA-67 (3.1.1.02):** tab chỉ đọc: enrolment history (centre, class, programme, dates, status changes), enrichment programmes, attendance summary + day records, finance (invoices, balances, GIRO), communication (announcements, messages, requests) — mỗi tab link sang màn module. Sub-task QA có "team-scope leak check".
- **Đã có trong repo (Sprint 4, VI, v0.1 11/11/2026, chờ xác nhận):** `3.1_Child_Record_Read_Tabs_VI.md` (614 dòng, đủ 5 tab), `BBA-67_US-001_Tab_Enrolment_Draft_VI.md`, `US-002_Tab_Enrichment`, `US-003_Tab_Attendance`, `US-004_Tab_Finance`, `Backlog/Sprint 4/BBA-67_Finance_Tab_Backlog_VI.md`. Item bị chuyển S4 → S6, nên làm tiếp từ nháp.
- **SRS C&F:** profile tabs Overview, Family, Health, Documents, Pickup, Class history, Consents (read-only), Billing (read-only) — **khác** prototype (Overview, Enrolment, Enrichment, Guardians, Attendance, Finance, Health, Communication, Documents, History). Trạng thái trẻ chỉ đổi ở Joining & Leaving. Đổi lớp có ngày hiệu lực, trẻ vào class thread mới.
- **SRS Learning BR-LRN-036/037:** trẻ học nhiều lớp enrichment, hiển thị trên hồ sơ; rút khỏi centre → mọi lớp enrichment kết thúc ngày cuối.
- **BBA input BBA-1054 (Done):** sau chuyển centre, nhân viên centre B xem được tin nhắn / inquiry cũ với centre A theo phân công centre + quyền. **BBA-1053 (Done):** chuyển sang legal entity khác → phụ huynh đăng ký GIRO lại; trường "Owner" không cần cho trẻ đã ghi danh.
- **Let Quill:** FRD 3.1 Overview để nội dung các tab cho FRD module sở hữu; không có danh sách trường chi tiết cho 5 tab ở nguồn khác.
- **Item cũ:** BBA-66 Overview (FRS S4 docx + VI repo, Done). Tab Finance nên khớp BBA-178 Balance detail (BA 1, bàn giao 22/12) và các FRS S5 tài chính (BBA-80..82, 88, 89–94 GIRO).

## Câu hỏi mở (đưa vào OQ của FRS nếu chưa có trả lời)
- OQ-01 Danh sách tab cuối cùng: theo SRS (Class history, Billing…) hay prototype (Enrolment, Enrichment, Attendance, Finance, Communication).
- OQ-02 Tab Finance hiển thị loại số dư nào (credit note, overpayment, advance, deposit) — khớp BBA-178 / BBA-316.
- OQ-03 Tab Communication: nhân viên xem message thread của phụ huynh hay chỉ danh sách; quyền teacher (chỉ lớp mình).
- OQ-04 Nháp S4 đã gửi review chưa / có góp ý nào cần giữ.

## Khung FRS (theo mẫu S5 `[FRS] BBA-80_BBA-81_BBA-82_Child_Payment_Template_and_Payment_Schedule_v0.1`)
Trang bìa: tên tính năng · Project / Module · Feature: `BBA-xx · <WBS> <tên>` (mỗi item một dòng) · Document ID · Version 0.1 · Status Pending confirmation · Prepared by Business Analysis / Approved by / Sign-off BBA.
1. Document Control · 2. Purpose and Background · 3. Scope (In / Out, Out ghi rõ item nào lo) + Related Items (Item ID · Requirement · Relevance) · 4. Actors, Roles and Access · 5. Feature Overview and Breakdown (Module · Feature · Description · `US-00n · BBA-xx`) · 6. Functional Requirements by User Story — mỗi `6.n BBA-xx: US-00n - <tên>` gồm: User Story · Functional Requirements (FR-00n) · Functional Flow - Main / Alternative / Exceptions · Business Rules (BR-00n) · Validation Rules · UI References (`BBA-xx: UI-US-00n-0m`) · UI Components / Field Specification · Data and Audit (DATA-00n) · Acceptance Criteria (AC · Given · When · Then · Related Rules) · 7. Glossary · 8. Appendix (ví dụ, Error messages).
Mã FR/BR/AC đánh liên tục toàn tài liệu, không reset theo US. Một FRS gộp nhiều item: mỗi US ghi item sở hữu.
