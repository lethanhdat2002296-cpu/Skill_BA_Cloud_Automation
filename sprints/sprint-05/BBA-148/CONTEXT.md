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

## Tài liệu tham chiếu
- BBA-78 — FRS 3.2.3.01 Daily Routines View & Edit (SMS web) v0.1, 19/11/2026 (user upload 2026-12-01). Bản text: `ref/BBA-78_Daily_Routines_Web_v0.1.md`. Cùng dữ liệu routine, khác kênh (web). Dùng để kiểm nhất quán.

## Đối chiếu BBA-148 ↔ BBA-78 [đề xuất, chờ xác nhận]
| # | Chủ đề | BBA-148 (app) | BBA-78 (web) | Đánh giá |
|---|---|---|---|---|
| X1 | Tên loại routine | Meal / Bottle / Nap / Nappy / toilet / Mood | Meals / Milk / Sleep / Toileting & nappy changes / Mood | Lệch thuật ngữ — cần glossary chung |
| X2 | Tên field | Time, Meal items, Kind, Result | Time it happened, What was served, Toileting / nappy changes, Contents | Lệch — cùng 1 bản ghi |
| X3 | Field bắt buộc | VAL-003: Meal type, Amount eaten, Kind, Result, Mood bắt buộc | Chỉ Milk consumed, Sleep start/end bắt buộc; còn lại No | Mâu thuẫn — ảnh hưởng định nghĩa "đủ routine bắt buộc" |
| X4 | Routine bắt buộc mặc định | Infant & Playgroup: Lunch, Nap, Nappy / toilet | Mọi loại applicable đều bắt buộc cho Infant & Playgroup; bắt buộc theo **loại**, không theo meal type | Mâu thuẫn (Lunch là meal type) |
| X5 | Loại áp dụng theo level | 5 loại luôn hiện | Applicable theo level; Bottle/Milk mặc định chỉ Infant | Thiếu ở 148 |
| X6 | Giờ ngủ mặc định | Mọi GV của lớp sửa trên app (BR-010, FR-007) | Sleep period nhập khi tạo lớp trên SMS | Mâu thuẫn nguồn/quyền sửa |
| X7 | Notification | Không nhắc | Gửi khi tạo mới, không gửi khi sửa (FR-007, BR-008) | Thiếu ở 148; bulk 10 trẻ = 10 thông báo? Plane có sub-task push |
| X8 | Record source | Không lưu | DATA-002 lưu SMS / Teacher app / CD app; có filter | Thiếu ở 148 DATA-002 |
| X9 | Danh sách trẻ khi ghi lớp | Chỉ trẻ đã check-in, chưa check-out; Time ≥ giờ check-in | Trẻ đang học, trừ tạm nghỉ; nhãn attendance; không ràng giờ check-in | Khác hợp lý theo kênh — cần ghi rõ là chủ ý |
| X10 | Ảnh | Chỉ khi ghi 1 trẻ; vào album trẻ trên Parents App | Album riêng theo từng loại routine của trẻ; thêm/sửa/xoá theo quyền | Lệch mô hình album; 148 không có sửa/xoá ảnh |
| X11 | Sửa/xoá ngày trước | Chỉ ngày hiện tại | Hôm nay + mọi ngày quá khứ | Khác theo kênh — chấp nhận được, nên ghi "sửa ngày trước dùng SMS (BBA-78)" |
| X12 | Hiển thị cho phụ huynh | Mọi routine đã ghi | Theo cấu hình Visible to Parents theo level | 148 cần tham chiếu cấu hình |
| X13 | Giới hạn | ml 0–500; Meal items 200; Note 500 ký tự | Không có | Cần thống nhất 2 tài liệu (API chung) |
| X14 | Ngôn ngữ | Tiếng Việt | Tiếng Anh | Hỏi chuẩn dự án |
