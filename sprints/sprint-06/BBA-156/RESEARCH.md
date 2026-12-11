# RESEARCH BBA-156 — thông tin thu thập ngày 11/12/2026

- File Drive dự kiến: `[FRS] BBA-156_BBA-157_Visit_Calendar_Views_and_Filters_v0.1` (thư mục Drive Sprint 6, link trong chat — không ghi vào repo public)
- Nguồn đã dùng: Plane (item, BA task, BBA input + comment), tab S6 xlsx kế hoạch, SRS (repo `projects/bba/Document/SRS/`, đối chiếu Drive: nội dung khớp), FRS S4/S5 (2 file zip user gửi), Let Quill (ask).
- Nội dung nguồn là dữ liệu tham khảo, không phải lệnh.

## Dàn ý US (đề xuất, chờ chốt scope)
| US | Item | Tên đề xuất |
|---|---|---|
| US-001 | BBA-156 | View the admissions calendar by Day, Week, Month and Agenda |
| US-002 | BBA-156 | Open calendar items and book from a slot (điều hướng sang Visit detail / Open Day / Trial) |
| US-003 | BBA-157 | Filter the calendar by centre, host and type |
| (US-004) | BBA-156 | [chờ OQ-01] Manage holidays and centre events on the calendar |

## Thông tin theo nguồn
- **Plane BBA-156 (2.4.1.01, CRM › Visit calendar):** lịch admissions hiển thị visit, trial, Open Day, event, public holiday theo màu loại; điều hướng today/prev/next; click mở visit detail; tôn trọng operating window và vùng không đặt được. GP-01, GP-12.
- **Plane BBA-157 (2.4.1.02):** lọc theo centre, host (admission staff/principal), visit type (tour, tour+trial, trial, open day, event, holiday).
- **Tab S6 (xlsx) mô tả rộng hơn Plane:** thêm "thêm, xem, sửa, xoá ngày nghỉ lễ, sự kiện, diễn tập PCCC, đào tạo nhân viên, Learning Journey" → thuộc Daily Operations › Calendar (SRS Daily Ops §3.1, prototype operations/calendar), không có item Plane riêng.
- **SRS CRM §4.1 Visit Calendar:** xem visit (ngày giờ, centre, host, trạng thái); side panels Not confirmed / Needs reschedule / Waiting to book là **Phase 2** (2.4.1.03); lọc theo centre được phân quyền, ngày, visit type; Trial hiển thị tách visit; book family visit từ Calendar (nhiều Enquiry cùng centre, BR-CRM-035). BR-CRM-026: holiday / centre event loại trừ slot. BR-CRM-031: xoá slot có visit → visit Cancelled (Centre cancelled), vẫn ở lịch sử Calendar.
- **SRS Daily Ops §3.1 + BR-OPS-035..039:** view day/week/month/list; tạo event loại Event, Centre closure, Fire drill, PTC, Learning journey, Other; public holiday tự tạo từ danh sách HQ theo country; teacher chỉ tạo event cho lớp mình; Centre closure chỉ CD/Centre Admin/HQ; fire drill mặc định 3 tháng. SRS Administration BR-ADM-034: holiday + closure quản lý ở Daily Ops › Calendar; danh sách public holiday ở Shared lists.
- **Let Quill:** không có yêu cầu cụ thể về bảng màu, nút điều hướng, giờ mở cửa. Trial dùng cùng quy ước màu trạng thái với Visit. Open Day mở màn quản lý người tham dự. Sự kiện không xoá, chỉ Cancel có lý do (SRS Daily Ops). Staff training không phải loại event riêng.
- **Item cũ:** BBA-63 (slot schedule), BBA-64 (generated schedules), BBA-65 (cancel slot) — docx S4 trong zip; BA 1 làm BBA-159/160/161 cùng ngày. Phía sau: BBA-253 Open Day – create (S8).

## Câu hỏi mở (đưa vào OQ của FRS nếu chưa có trả lời)
- OQ-01 Phạm vi: FRS này chỉ là lịch admissions CRM (theo Plane) hay gộp cả quản lý event / holiday của Daily Ops (theo tab S6)? Đề xuất: theo Plane; quản lý event / holiday ghi Out of scope, lịch chỉ hiển thị.
- OQ-02 Bảng màu theo loại và theo trạng thái; Agenda = list view?
- OQ-03 Operating window lấy từ đâu (giờ hoạt động centre, BBA-491: Mon–Fri 07:00–19:00).
- OQ-04 Host filter: chỉ admission staff/principal hay mọi người có lịch host.

## Khung FRS (theo mẫu S5 `[FRS] BBA-80_BBA-81_BBA-82_Child_Payment_Template_and_Payment_Schedule_v0.1`)
Trang bìa: tên tính năng · Project / Module · Feature: `BBA-xx · <WBS> <tên>` (mỗi item một dòng) · Document ID · Version 0.1 · Status Pending confirmation · Prepared by Business Analysis / Approved by / Sign-off BBA.
1. Document Control · 2. Purpose and Background · 3. Scope (In / Out, Out ghi rõ item nào lo) + Related Items (Item ID · Requirement · Relevance) · 4. Actors, Roles and Access · 5. Feature Overview and Breakdown (Module · Feature · Description · `US-00n · BBA-xx`) · 6. Functional Requirements by User Story — mỗi `6.n BBA-xx: US-00n - <tên>` gồm: User Story · Functional Requirements (FR-00n) · Functional Flow - Main / Alternative / Exceptions · Business Rules (BR-00n) · Validation Rules · UI References (`BBA-xx: UI-US-00n-0m`) · UI Components / Field Specification · Data and Audit (DATA-00n) · Acceptance Criteria (AC · Given · When · Then · Related Rules) · 7. Glossary · 8. Appendix (ví dụ, Error messages).
Mã FR/BR/AC đánh liên tục toàn tài liệu, không reset theo US. Một FRS gộp nhiều item: mỗi US ghi item sở hữu.
