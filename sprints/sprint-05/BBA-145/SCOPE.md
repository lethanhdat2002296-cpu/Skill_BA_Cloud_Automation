# BBA-145 Child switcher — In scope / Out scope (2026-12-01)

Nguồn đã đọc: Plane BBA-145 (+ BBA-23, BBA-471, BBA-206 liên quan) · FRS BBA-145 v0.1 (Drive) · SRS Parents App v0.1 (§1.1, §1.2 My children, BR-PAR-001…007, 054, §10.1) · SRS Children & Families v0.1 (§1.2 Families & guardians, BR-CHF-006, 014, 018) · thông tin user (phân quyền theo từng trẻ).

## IN SCOPE
| # | Nội dung | Nguồn |
|---|---|---|
| I1 | Danh sách con của phụ huynh: mọi trẻ **có liên kết** với phụ huynh **và** phụ huynh **được nhà trường cấp quyền xem** trẻ đó; xuyên Centre / Brand / Country | Plane; SRS 1.2 "View linked children"; BR-PAR-002; user |
| I2 | Child card: ảnh, tên, Brand, Centre, lớp, Country; đánh dấu trẻ đang chọn | Plane "tap the child card"; SRS 1.2 "View child profile"; AC-PAR-001 |
| I3 | Chuyển trẻ: mọi màn theo trẻ tải lại theo trẻ được chọn, không còn dữ liệu trẻ trước | Plane; SRS 1.2 "Switch child"; BR-PAR-004 |
| I4 | Ghi nhớ trẻ xem gần nhất (mở lại app vào thẳng trẻ đó) | Plane |
| I5 | Mở thông báo / deep link của trẻ khác → app chuyển sang trẻ đó | Plane sub-task "Push notification / deep link"; SRS 10.1 "Open record"; BR-PAR-054 |
| I6 | Trường hợp biên phía app: chưa có trẻ, chỉ một trẻ, trẻ bị gỡ liên kết / thu hồi quyền (kể cả trẻ đang chọn / đang được ghi nhớ), lỗi tải | FRS v0.1; user |
| I7 | Chặn ở API: không trả dữ liệu trẻ không thoả I1 (không chỉ ẩn khỏi danh sách) | BR-PAR-003; BBA-23 "team-scope leak check" |

## OUT OF SCOPE
| # | Nội dung | Thuộc |
|---|---|---|
| O1 | Tạo / gỡ liên kết phụ huynh – trẻ; nhận diện cùng một phụ huynh giữa các Centre; migrate tài khoản Taidii | SMS Children & Families (BR-CHF-014); BBA-23; BBA-107 |
| O2 | Màn SMS để nhà trường cấp / thu hồi quyền xem theo từng trẻ | SMS Children & Families — **xem D1** |
| O3 | Tạo tài khoản, mời, kích hoạt, đăng nhập; ai được có tài khoản (người giám hộ không phải ba mẹ) | Account & sign-in; BBA-206; BR-PAR-001, BR-PAR-005 / BR-CHF-018; BBA-471 |
| O4 | Nội dung từng màn theo trẻ: Home, Attendance, Routines (BBA-146), Learning, Fees, Messages… | Task riêng từng màn |
| O5 | Đổi trạng thái trẻ (tạm nghỉ, nghỉ học, tốt nghiệp), chuyển Centre, phân lớp | Joining & leaving; BR-CHF-006 |
| O6 | Tạo và gửi thông báo | Notifications |

## CẦN CHỐT (ảnh hưởng ranh giới scope)
| # | Vấn đề | Đề xuất |
|---|---|---|
| D1 | Phân quyền xem **theo từng trẻ** (yêu cầu user) **không có** trong SRS baseline (SRS chỉ có liên kết + tài khoản). Không thấy task Plane nào làm màn cấp quyền trên SMS. | BBA-145 chỉ **đọc** quyền (I1). Hỏi PO: màn cấp quyền làm ở task nào (BBA-23 hay Children & Families)? Mặc định khi vừa liên kết: có quyền hay không? |
| D2 | Trẻ theo trạng thái nào hiện trong danh sách? SRS chỉ nói trẻ tạm nghỉ bị ẩn khỏi Attendance và lớp (BR-PAR-007), không nói Withdrawn / Graduated. | Enrolled + Temporary withdrawal hiện; Withdrawn / Graduated → hỏi PO |
| D3 | SRS 1.2 có "View child profile" và "View classes" nhưng Plane không có task 4.1.1.02 nào khác. | Child card (I2) thuộc BBA-145; màn hồ sơ chi tiết + danh sách lớp → hỏi PO có thuộc BBA-145 không |
| D4 | FRS v0.1 đang đưa child card, ghi nhớ trẻ, chuyển trẻ khi mở thông báo ra **ngoài** phạm vi | Đưa vào In scope (I2, I4, I5) — đây là yêu cầu chính của Plane |
