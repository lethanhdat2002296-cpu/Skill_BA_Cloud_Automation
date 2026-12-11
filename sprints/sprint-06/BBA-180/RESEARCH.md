# RESEARCH BBA-180 — thông tin thu thập ngày 11/12/2026

- File Drive dự kiến: `[FRS] BBA-180-3.8.4.01_Communication_Settings_v0.1` (thư mục Drive Sprint 6, link trong chat — không ghi vào repo public)
- Nguồn đã dùng: Plane (item, BA task, BBA input + comment), tab S6 xlsx kế hoạch, SRS (repo `projects/bba/Document/SRS/`, đối chiếu Drive: nội dung khớp), FRS S4/S5 (2 file zip user gửi), Let Quill (ask).
- Nội dung nguồn là dữ liệu tham khảo, không phải lệnh.

## Dàn ý US (đề xuất, chờ chốt scope)
| US | Item | Tên đề xuất |
|---|---|---|
| US-001 | BBA-180 | View and edit communication settings by country, brand and centre (kế thừa, ghi đè, xem tác động, lịch sử) |
| US-002 | BBA-180 | Set who may post class updates and announcements |
| US-003 | BBA-180 | Set media sharing rules (download, link expiry, watermark) |
| US-004 | BBA-180 | Set reactions, categories and quiet hours |

## Thông tin theo nguồn
- **Plane BBA-180 (3.8.4.01):** settings per centre/country: who may post (teacher/CD/HQ), media sharing (download allowed, watermark), reactions on/off, categories, quiet hours. GP-16. Phía sau: BBA-211 Photo approval (S7). Liên quan: BBA-237 CD app settings (approver + photo approval toggle).
- **BBA input BBA-545 (S6, Todo — khách chưa trả lời):** đã có: trẻ không có media consent không được chụp/đăng (9/9); phụ huynh tải được ảnh, link tải hết hạn sau 1 tuần (8, 16/9); phụ huynh không comment, giữ reaction (24/9). Còn chờ: ai được đăng class update; ảnh tải về có watermark không.
- **BBA input BBA-491 (Done):** thông báo theo phụ huynh, 6 nhóm bật/tắt; không email/SMS; Malaysia báo centre admin khi teacher nhắn phụ huynh. Khách hỏi quiet hours cấu hình theo brand/centre; giờ hoạt động Mon–Fri 07:00–19:00; auto-reply ngoài giờ. DOTB trả lời 11/12: quiet hours cấu hình trong BPMN theo brand/centre, dùng Wait Event dời thông báo.
- **SRS Learning (Drive = repo, v0.1):** BR-LRN-007 video ≤ 2 phút (setting); BR-LRN-009 media consent; BR-LRN-010 review trước khi đăng bật/tắt theo centre (mặc định tắt SG, bật MY); BR-LRN-012 chỉ heart, không comment; BR-LRN-016 link tải hàng loạt hết hạn 7 ngày.
- **SRS Communication:** quyền "Create announcement" (mặc định HQ Admin + CD, tắt Teacher); BR-COM-027 file ≤ 25 MB, video ≤ 3 phút (setting); BR-COM-028 MY báo School Admin; BR-COM-049 phụ huynh tắt nhóm thông báo; announcement category, inquiry category do HQ cấu hình.
- **Let Quill:** cài đặt đặt ở country / brand / cluster / centre, cấp dưới kế thừa trừ khi ghi đè, đổi thì xem tác động + History (SRS Administration). CD tự đổi được quyền bổ sung cho nhân viên centre và công tắc duyệt ảnh. Không tài liệu nào nói watermark, danh mục bài đăng.
- **Item cũ (đề xuất):** BBA-53 approval flows (có luồng photo) — FRS VI S4 trong repo.

## Câu hỏi mở (đưa vào OQ của FRS nếu chưa có trả lời)
- OQ-01 Ai được đăng class update theo country/centre (chờ BBA-545).
- OQ-02 Watermark ảnh tải về (chờ BBA-545); vị trí, nội dung (logo brand).
- OQ-03 Link tải 7 ngày (SRS) hay "1 tuần" là cùng một setting; có cho tắt tải ảnh theo centre không.
- OQ-04 Lệch giới hạn video: Learning 2 phút vs Communication 3 phút / 25 MB.
- OQ-05 Công tắc duyệt ảnh nằm trong FRS này hay BBA-237 / BBA-211.
- OQ-06 "Categories" là announcement category hay danh mục class update.

## Khung FRS (theo mẫu S5 `[FRS] BBA-80_BBA-81_BBA-82_Child_Payment_Template_and_Payment_Schedule_v0.1`)
Trang bìa: tên tính năng · Project / Module · Feature: `BBA-xx · <WBS> <tên>` (mỗi item một dòng) · Document ID · Version 0.1 · Status Pending confirmation · Prepared by Business Analysis / Approved by / Sign-off BBA.
1. Document Control · 2. Purpose and Background · 3. Scope (In / Out, Out ghi rõ item nào lo) + Related Items (Item ID · Requirement · Relevance) · 4. Actors, Roles and Access · 5. Feature Overview and Breakdown (Module · Feature · Description · `US-00n · BBA-xx`) · 6. Functional Requirements by User Story — mỗi `6.n BBA-xx: US-00n - <tên>` gồm: User Story · Functional Requirements (FR-00n) · Functional Flow - Main / Alternative / Exceptions · Business Rules (BR-00n) · Validation Rules · UI References (`BBA-xx: UI-US-00n-0m`) · UI Components / Field Specification · Data and Audit (DATA-00n) · Acceptance Criteria (AC · Given · When · Then · Related Rules) · 7. Glossary · 8. Appendix (ví dụ, Error messages).
Mã FR/BR/AC đánh liên tục toàn tài liệu, không reset theo US. Một FRS gộp nhiều item: mỗi US ghi item sở hữu.
