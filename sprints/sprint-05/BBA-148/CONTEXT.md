# BBA-148 — 4.2.1.04 Routines – bulk record

- Sprint: sprint-05 · Branch: (chưa có — tài liệu nằm trên Drive) · Mở: 2026-12-01
- Plane: https://plane.bba.dotb.vn/bba/projects/b3a74ce6-a01c-4d94-8287-7d03dd13e84e/issues/b373c42f-d713-4090-a5a1-eeff7101cc72 — chi tiết thô ở `PLANE.md`
- Drive: https://docs.google.com/document/d/1TSiOTBj_mNI9nLTZlbtvAaDGnAVB3Pke/edit — `[FRS] BBA-148-4.2.1.04_Routines_Bulk_Record_V0.1_VI.docx` (v0.1, 26/11/2026, reviewer/duyệt: HaiNguyen)
- Git: — 
- UI tham chiếu: https://bba-teacher.lovable.app/routines

## Yêu cầu từ Plane (ý chính)
- Vị trí: 4. Mobile Apps › 4.2 Teacher App › Teaching day · Stream Mobile · Sprint S5 · Role MOB · Priority Must.
- Platform dependency: GP-12, GP-13.
- Effort: Build 3.0 (Dev 2 + QA 1.0) · BA 0.5 · Total 3.5 MD. Start 2026-12-07, Due 2026-12-18.
- Sub-task BA: rules, edge cases & AC với BBA PO + sample users. Có sub-task Dev "Push notification / deep link where relevant".

## Acceptance Criteria (nguyên văn Plane — Plane không có AC riêng, dùng mô tả)
- "Record meals, naps, nappies, toileting for all children present in a few taps (select children --> routine --> details); edit/delete own entries."

## Scope
**In:** [đề xuất]
- Ghi bulk: Meal, Nap, Nappy / toilet (gồm toileting) cho trẻ có mặt (đã check-in, chưa check-out); chọn trẻ → routine → chi tiết; điều chỉnh từng trẻ; mỗi trẻ một bản ghi.
- Sửa / xoá routine đã ghi trong ngày.
- Phần tổng quan danh sách trẻ có mặt làm điểm vào của luồng ghi (US-001) — ở mức cần để chọn trẻ.
- Rule, edge case, validation, AC (đúng sub-task BA).

**Out:** [đề xuất]
- Điểm danh/nhiệt độ (Attendance), hiển thị phía phụ huynh (BBA-146), cấu hình routine bắt buộc & danh mục món (SMS), báo cáo, ghi tắm, sửa ngày trước.

**Câu hỏi mở:** [đề xuất]
- Q1. Plane: "edit/delete **own** entries" — FRD BR-012 cho mọi giáo viên của lớp sửa/xoá routine của người khác. Theo Plane hay giữ FRD?
- Q2. Bottle, Mood, giờ ngủ mặc định của lớp + Wake up hàng loạt, ảnh, Note from home (US-003), offline Retry — vượt phạm vi mô tả Plane. Tính in-scope BBA-148 hay tách task khác? (Effort Dev 2 MD.)
- Q3. Thứ tự luồng: Plane "select children → routine → details"; FRD "routine → details → children". Chấp nhận đổi?
- Q4. Sub-task push notification / deep link và dependency GP-12, GP-13 chưa xuất hiện trong FRD — cần nêu hay ghi "không áp dụng"?
