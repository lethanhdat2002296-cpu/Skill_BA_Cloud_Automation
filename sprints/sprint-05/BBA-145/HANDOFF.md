# HANDOFF BBA-145 — 4.1.1.01 Child switcher (Parents App)

- Cập nhật: 2026-12-01
- Sprint/Branch: sprint-05 / (Drive)
- Tài liệu: https://docs.google.com/document/d/1XlJosMglLoD4JxPAxiG2ituDUWRf82z3/edit (v0.1)

## Scope
In (đề xuất): danh sách con thoả liên kết + quyền theo trẻ; child card; chuyển trẻ qua Centre/Brand/Country; ghi nhớ trẻ gần nhất; mọi màn tải lại theo trẻ; deep link thông báo; mất quyền khi đang xem.
Out: cấp/thu hồi quyền, quan hệ phụ huynh–trẻ (SMS); đăng nhập; nội dung từng màn; gửi thông báo.

## Trạng thái
R1 xong: 2 Blocker, 11 Major, 9 Minor — ⏳. Chờ user xác nhận scope + R1.
Blocker: #1 mục 3 đẩy child card / ghi nhớ / deep link ra ngoài scope; #2 không có quy tắc ghi nhớ trẻ.
Major chính: thiếu mục OQ (#3), quyền mặc định (#4), quyền theo chức năng (#5), AC case ly hôn (#6), mất quyền khi đang xem (#7), kiểm quyền server (#8), deep link (#9), trạng thái trẻ (#10), child card (#11), loại quan hệ (#12), "thông tin cơ bản" (#13).

## Quyết định quan trọng
- Quyền xem cấp theo từng cặp phụ huynh–trẻ, do nhà trường cấp trên SMS (user)

## Việc tiếp theo
1. User xác nhận scope + R1, trả lời OQ-A…F
2. Tổng hợp EDIT_BRIEF nếu user giao skill khác viết (như BBA-148)

## Log
- log/ (hook tự xuất)
