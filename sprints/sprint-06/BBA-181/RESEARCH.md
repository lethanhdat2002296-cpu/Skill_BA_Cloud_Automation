# RESEARCH BBA-181 — thông tin thu thập ngày 11/12/2026

- File Drive dự kiến: `[FRS] BBA-181_BBA-169_BBA-182_Authorised_Pickup_Request_Approval_and_Revoke_v0.1` (thư mục Drive Sprint 6, link trong chat — không ghi vào repo public)
- Nguồn đã dùng: Plane (item, BA task, BBA input + comment), tab S6 xlsx kế hoạch, SRS (repo `projects/bba/Document/SRS/`, đối chiếu Drive: nội dung khớp), FRS S4/S5 (2 file zip user gửi), Let Quill (ask).
- Nội dung nguồn là dữ liệu tham khảo, không phải lệnh.

## Dàn ý US (đề xuất, chờ chốt scope)
| US | Item | Tên đề xuất |
|---|---|---|
| US-001 | BBA-181 | View the child's pickup list in the Parents App |
| US-002 | BBA-181 | Submit a new pickup person request |
| US-003 | BBA-169 | Review, approve or reject pickup requests (web, có bulk approve) |
| US-004 | BBA-169 | View the approved pickup list, history and export by class |
| US-005 | BBA-182 | Revoke a pickup person in the Parents App |

## Thông tin theo nguồn
- **Plane BBA-181 (4.1.4.01, Parent App › Requests):** người đón mới: name, relationship, ID/photo, phone, **standing hoặc date-bound validity**; Pending tới khi centre duyệt.
- **Plane BBA-169 (3.1.2.01, SMS › Guardians & pickup):** yêu cầu hiển thị (person, dates, relationship, ID/photo); CD hoặc delegate duyệt (người đón có hiệu lực) hoặc từ chối có lý do; báo phụ huynh; giữ lịch sử. "Duyệt trước hay sau lần đón đầu là quyết định của BBA."
- **Plane BBA-182 (4.1.4.02):** phụ huynh gỡ ngay (có xác nhận), báo centre.
- **Tab S6:** tích hợp quy tắc duyệt vào BBA-169 (3 giờ chuyển từ BBA-53).
- **SRS Children & Families §1.5, BR-CHF-036..041:** list per child (ảnh, tên, quan hệ, phone, status Pending/Approved/Rejected/Removed); search, filter centre/status, sort oldest first; add (ảnh, họ tên, quan hệ, NRIC/FIN, phone, tick điều khoản; **không giới hạn số người**); duyệt: CD hoặc School Admin; từ chối bắt buộc lý do, phụ huynh thêm lại được; **bulk approve**; gỡ không cần duyệt, hiệu lực ngay, báo centre; export theo lớp; history. **Không hỗ trợ người đón một lần.** Thông báo: CD + School Admin in-app web khi có request/gỡ; phụ huynh push + in-app khi có kết quả.
- **SRS Parents App §4.2, BR-PAR-026..028:** list Approved + Pending; thêm lại người đã gỡ/bị từ chối; **uỷ quyền không có ngày, kéo dài tới khi gỡ.**
- **SRS Attendance App BR-ATT-005 / Teacher App BR-TCH-016:** check-out chỉ cho người trong list Approved; teacher không thấy Pending/Removed; teacher app không duyệt.
- **BBA input BBA-544 (S6, Todo — khách chưa trả lời):** người mới chưa duyệt có được đón không; ai duyệt: chỉ CD hay cả Centre Admin / Senior Teacher được uỷ quyền.
- **Let Quill:** Parent App To-Be còn để ngỏ "duyệt sau khi đã có hiệu lực hay duyệt trước"; SRS C&F quy định duyệt trước. Form đăng ký Taidii (Customized Form – Pick up) có Relationship, Full Name, IC, Email (không phone, ảnh). Phase 2 CD app có hộp duyệt chung (BBA-186). Loại giấy tờ theo thị trường: NRIC/FIN (SG), MyKad (MY). Có 2 nguồn ủng hộ hiệu lực có thời hạn / một lần: mockup check-out có "Add Walk-in Visitor", biên bản khảo sát nhắc trường "Authorization validity" trên Teacher App.
- **Item cũ:** BBA-150 pickup verification (S5, BA của bạn In Progress) phải dùng chung trạng thái / trường; BBA-73 Handover recording (FRS S4); BBA-145 quyền theo cặp phụ huynh–trẻ; BBA-53 approval flows; BBA-512 quy tắc che NRIC/FIN.

## Câu hỏi mở (đưa vào OQ của FRS nếu chưa có trả lời)
- OQ-01 Hiệu lực: Plane có "standing hoặc date-bound" còn SRS BR-PAR-026 ghi "không có ngày" và BR-CHF-041 ghi "không có người đón một lần" → chọn bên nào?
- OQ-02 Người mới chưa duyệt có được đón không (BBA-544).
- OQ-03 Ai duyệt: CD, School Admin, Centre Admin, Senior Teacher được uỷ quyền (BBA-544, SRS ghi CD + School Admin); có dùng approval flow BBA-53 không.
- OQ-04 Trường bắt buộc: NRIC/FIN + ảnh bắt buộc? Email (Taidii có) có cần?
- OQ-05 Phụ huynh nào được gửi: mọi guardian có quyền theo cặp phụ huynh–trẻ (BBA-145) hay chỉ primary contact.

## Khung FRS (theo mẫu S5 `[FRS] BBA-80_BBA-81_BBA-82_Child_Payment_Template_and_Payment_Schedule_v0.1`)
Trang bìa: tên tính năng · Project / Module · Feature: `BBA-xx · <WBS> <tên>` (mỗi item một dòng) · Document ID · Version 0.1 · Status Pending confirmation · Prepared by Business Analysis / Approved by / Sign-off BBA.
1. Document Control · 2. Purpose and Background · 3. Scope (In / Out, Out ghi rõ item nào lo) + Related Items (Item ID · Requirement · Relevance) · 4. Actors, Roles and Access · 5. Feature Overview and Breakdown (Module · Feature · Description · `US-00n · BBA-xx`) · 6. Functional Requirements by User Story — mỗi `6.n BBA-xx: US-00n - <tên>` gồm: User Story · Functional Requirements (FR-00n) · Functional Flow - Main / Alternative / Exceptions · Business Rules (BR-00n) · Validation Rules · UI References (`BBA-xx: UI-US-00n-0m`) · UI Components / Field Specification · Data and Audit (DATA-00n) · Acceptance Criteria (AC · Given · When · Then · Related Rules) · 7. Glossary · 8. Appendix (ví dụ, Error messages).
Mã FR/BR/AC đánh liên tục toàn tài liệu, không reset theo US. Một FRS gộp nhiều item: mỗi US ghi item sở hữu.
