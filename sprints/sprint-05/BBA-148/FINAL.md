# FINAL BBA-148 — 4.2.1.04 Routines – bulk record

- Chốt: 2026-12-01 · Vòng: R1 (review xong, chưa sửa tài liệu — chuyển skill viết tài liệu)
- Tài liệu: Drive v0.1 (chưa đổi, không có commit tài liệu)
- Đầu ra review: `EDIT_BRIEF.md` (danh sách sửa) · `REVIEW.md` (#1–#23) · `DECISIONS.md`
- Quyết định chính: BBA-78 là chuẩn; khớp BBA-146; bỏ Note from home + đặt giờ ngủ trên app; thêm notification, applicable theo level, Visible to Parents, record source.
- Câu hỏi còn mở: OQ-01…OQ-06 (xem EDIT_BRIEF mục G).

## Prompt handoff
```
# Task: BBA-148 — 4.2.1.04 Routines – bulk record
## Bối cảnh
Dự án Busy Bees Asia SMS, sprint-05, Teacher App › Teaching day. Sửa FRS v0.1 → v0.2 sau review R1:
bám chuẩn BBA-78 (SMS web), khớp BBA-146 (Parents App).
## Nguồn
- Plane: https://plane.bba.dotb.vn/bba/projects/b3a74ce6-a01c-4d94-8287-7d03dd13e84e/issues/b373c42f-d713-4090-a5a1-eeff7101cc72
- Drive: https://docs.google.com/document/d/1TSiOTBj_mNI9nLTZlbtvAaDGnAVB3Pke/edit (v0.1)
- Git: branch `harness` › sprints/sprint-05/BBA-148/EDIT_BRIEF.md (+ ref/BBA-78…, ref/BBA-146…)
## Scope đã chốt
In: ghi cho cả lớp Meals/Milk/Sleep/Toileting & nappy changes/Mood cho trẻ có mặt, chỉnh từng trẻ; tổng quan lớp; sửa/xoá trong ngày; thông báo khi tạo mới.
Out: Note from home; đặt giờ ngủ lớp trên app; cấu hình level; sửa ngày trước; lịch sử đầy đủ; ghi tắm; phía phụ huynh (BBA-146).
## Việc cần làm
1. Áp dụng EDIT_BRIEF mục A → F vào FRS, đánh lại ID liên tục.
2. Thêm mục Giả định & Câu hỏi mở (mục G).
3. Cập nhật Kiểm soát tài liệu v0.2.
## Ràng buộc
- FR tổng quan; quy tắc → BR/VR/Data/Audit
- Không đụng: phạm vi ngoài EDIT_BRIEF; tài liệu BBA-78, BBA-146
## Định nghĩa xong
- Theo mục "Định nghĩa xong" của EDIT_BRIEF.md
## Harness
Đọc .harness/sprints/sprint-05/BBA-148/HANDOFF.md và DECISIONS.md trước khi làm.
```
