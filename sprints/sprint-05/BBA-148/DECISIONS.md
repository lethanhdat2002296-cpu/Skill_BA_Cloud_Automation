# Quyết định — BBA-148 (append-only)

- [2026-12-01] BBA-78 (SMS web) là chuẩn cho dữ liệu, thuật ngữ, field, cấu hình routine; Mobile App bám sát BBA-78, chỉ giữ khác biệt có lý do theo kênh — lý do: cùng một bản ghi routine, web có gì app gần tương tự — nguồn: user
- [2026-12-01] BBA-146 (Parents App) là phía đọc; BBA-148 phải khớp BBA-146 về field hiển thị, tên tạo/sửa, xoá ẩn — lý do: phụ huynh xem đúng dữ liệu app ghi — nguồn: user
- [2026-12-01] Ngôn ngữ FRS: tiếng Việt, thuật ngữ/field giữ tiếng Anh theo BBA-78 — lý do: BBA-146 cùng mẫu cũng viết tiếng Việt (X14 đóng) — nguồn: đề xuất Claude, chờ user xác nhận
- [2026-12-01] Chọn lọc khi bám BBA-78 (user giao Claude cân nhắc) — [đề xuất]:
  - LẤY: tên loại/field (X1–X2); field bắt buộc (X3); bắt buộc theo loại + cấu hình level (X4); loại áp dụng theo level (X5); giờ ngủ mặc định lấy từ lớp trên SMS (X6); notification khi tạo mới, không gửi khi sửa (X7); record source = Teacher app (X8); album ảnh theo loại routine (X10); Visible to Parents (X12); sửa routine người khác ghi, không giới hạn theo người tạo (Q1); ghi cho cả lớp → mỗi trẻ một bản ghi, sửa một trẻ không ảnh hưởng trẻ khác.
  - GIỮ RIÊNG APP (khác có chủ ý): chỉ trẻ đã check-in/chưa check-out trong bulk (X9, khớp Plane "children present"); chỉ sửa/xoá trong ngày, ngày trước sửa trên SMS (X11); Sleep chưa có end = "Sleeping" + Wake up hàng loạt; ảnh chỉ khi ghi 1 trẻ (tránh ảnh nhóm vào album trẻ khác); thời gian từ lần ghi gần nhất; Retry không trùng.
  - KHÔNG LẤY lên app: lọc record source, xem lịch sử đầy đủ (app chỉ Logged by/Edited by), sửa ngày quá khứ, thiết lập routine theo level (US-004).
  - BỎ khỏi BBA-148: sửa giờ ngủ mặc định của lớp trên app (FR-007 phần 1, BR-010, DATA-003); Note from home (FR-010, BR-015, DATA-005, AC-016/017) — vì BBA-146 không có Note from home và Plane không yêu cầu → OQ tách task.
- [2026-12-01] Kết thúc review ở R1; tổng hợp EDIT_BRIEF.md để skill khác viết FRS v0.2 — lý do: user chỉ định — nguồn: user
- [2026-12-01] BBA-148 đã được sửa bởi skill khác; user tự review trước, chỉ review R2 khi user yêu cầu — nguồn: user
