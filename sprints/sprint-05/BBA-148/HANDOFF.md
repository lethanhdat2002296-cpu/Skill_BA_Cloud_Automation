# HANDOFF BBA-148 — 4.2.1.04 Routines – bulk record

- Cập nhật: 2026-12-01
- Sprint/Branch: sprint-05 / (tài liệu trên Drive, chưa có branch)
- Tài liệu: Drive https://docs.google.com/document/d/1TSiOTBj_mNI9nLTZlbtvAaDGnAVB3Pke/edit (v0.1)
- Tham chiếu: ref/BBA-78 (SMS web — CHUẨN), ref/BBA-146 (Parents App — phía đọc)

## Scope
In: ghi bulk Meals/Milk/Sleep/Toileting & nappy changes/Mood cho trẻ có mặt, chỉnh từng trẻ; tổng quan lớp; sửa/xoá trong ngày; notification tạo mới.
Out: Note from home (đề xuất bỏ), sửa giờ ngủ lớp trên app, cấu hình level, ngày trước, lịch sử đầy đủ, ghi tắm.
Trạng thái scope: user giao "bám BBA-78, tự cân nhắc"; đã chuyển sang skill viết tài liệu.

## Trạng thái
Vòng R1 xong, đã tổng hợp EDIT_BRIEF.md (REVIEW.md): 1 Blocker, 12 Major, 10 Minor — tất cả ⏳.
Blocker #1 Note from home (BBA-146 không có). Major chính: thuật ngữ/field theo BBA-78 (#2), field bắt buộc (#3), bắt buộc theo loại/level (#4,#5), bỏ sửa giờ ngủ trên app (#6), thiếu notification (#7), record source (#8), album ảnh (#9), Visible to Parents (#10), All my classes (#11), Sleeping khi check-out (#12), own entries (#13).

## Quyết định quan trọng
- BBA-78 là chuẩn; app bám sát, chỉ giữ khác biệt có chủ ý (user)
- BBA-146 là phía đọc, phải khớp (user)
- Danh sách LẤY / GIỮ RIÊNG APP / KHÔNG LẤY / BỎ trong DECISIONS.md (đề xuất Claude)

## Việc tiếp theo
1. Skill viết tài liệu: áp dụng EDIT_BRIEF.md → FRS v0.2 (prompt handoff trong FINAL.md)
2. Sau khi có v0.2: review lại R2 theo REVIEW.md, cập nhật cột TT
3. Gửi PO các OQ-01…OQ-06

## Log
- log/ (hook tự xuất)
