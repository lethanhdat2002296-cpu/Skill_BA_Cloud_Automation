# EDIT BRIEF — BBA-148 Routines – bulk record (FRS v0.1 → v0.2)

Đầu vào cho skill viết tài liệu. Tự đủ — không cần đọc log.

## Nguồn
- FRS cần sửa: Drive https://docs.google.com/document/d/1TSiOTBj_mNI9nLTZlbtvAaDGnAVB3Pke/edit — `[FRS] BBA-148-4.2.1.04_Routines_Bulk_Record_V0.1_VI.docx` (v0.1, 26/11/2026)
- Plane: https://plane.bba.dotb.vn/bba/projects/b3a74ce6-a01c-4d94-8287-7d03dd13e84e/issues/b373c42f-d713-4090-a5a1-eeff7101cc72 (bản thô: `PLANE.md`)
- **Chuẩn:** BBA-78 FRS Daily Routines View & Edit (SMS web) v0.1 — `ref/BBA-78_Daily_Routines_Web_v0.1.md`
- Phía đọc: BBA-146 FRS Routines (Parents App) v0.2 — `ref/BBA-146_Routines_Parents_v0.2.md`; Drive https://docs.google.com/document/d/1w5GTGQM9_Z1CKDVfecgeiQhhziND8C9k/edit
- Chi tiết finding: `REVIEW.md` (R1, #1–#23) · quyết định: `DECISIONS.md`

## Nguyên tắc
1. BBA-78 là chuẩn cho dữ liệu, thuật ngữ, field, cấu hình. App bám sát; chỉ giữ khác biệt có chủ ý (mục C) và ghi rõ là chủ ý.
2. Khớp BBA-146: field hiển thị, tên nhân viên tạo/sửa, routine đã xoá không hiện, loại theo Visible to Parents.
3. Giữ mẫu FRS hiện tại (tiếng Việt, field/thuật ngữ tiếng Anh). FR tổng quan; quy tắc ở BR/VAL/DATA. ID liên tục, đánh lại sau khi bỏ mục; tham chiếu chéo đúng.
4. Không mở rộng scope ngoài brief này. Thiếu thông tin → OQ.

## A. Thuật ngữ & field (theo BBA-78) — finding #2
| v0.1 | v0.2 |
|---|---|
| Meal | Meals |
| Bottle | Milk |
| Nap | Sleep |
| Nappy / toilet | Toileting & nappy changes |
| Time | Time it happened |
| Start time / End time (Nap) | Sleep start time / Sleep end time |
| Quality | Sleep quality (Slept well / Disrupted sleep) |
| Meal items | What was served |
| ml prepared / ml drunk | Milk prepared (ml) / Milk consumed (ml) |
| Kind (Diaper / Potty / Accident) | Toileting / nappy changes |
| Result (Wet / BM / Dry) | Contents |
| — | Sleep duration (hiển thị, hệ thống tính) |
Áp dụng cho toàn bộ FR, BR, VAL, UI, AC, Phụ lục A. Thứ tự loại: Meals, Milk, Sleep, Toileting & nappy changes, Mood.

## B. Sửa / thêm theo BBA-78
| # | Vị trí | Sửa thành |
|---|---|---|
| B1 (#3) | VAL-003, UI Components | Bắt buộc chỉ: Milk consumed (Milk), Sleep start time (Sleep); cộng "chưa chọn trẻ / loại" (VAL-002). Meal type, Amount eaten, Toileting / nappy changes, Contents, Mood → Không bắt buộc. |
| B2 (#4) | BR-002, FR-002, AC-002, UI "Missing" | Routine bắt buộc theo **loại**, cấu hình theo level tại SMS (BBA-78 US-004): mặc định mọi loại applicable bắt buộc với Infant, Playgroup; level khác không bắt buộc. Loại "đủ" khi đủ field bắt buộc. Nhãn ví dụ "Missing: Sleep, Toileting & nappy changes". Bỏ "Lunch". |
| B3 (#5) | FR-004, UI "Loại routine", thêm AC | Chỉ hiện loại applicable cho level của lớp (BBA-78 FR-012; mặc định Milk chỉ Infant). AC: lớp K1 không hiện Milk. |
| B4 (#6) | FR-007, BR-010, DATA-003, AC-011, mục 4 (quyền "đặt giờ ngủ") | **Bỏ** đặt giờ ngủ mặc định trên app. Sleep start/end mặc định theo sleep period của lớp nhập trên SMS (BBA-78 BR-007). FR-007 chỉ còn Wake up. AC-011 viết lại: mặc định theo sleep period của lớp. |
| B5 (#7) | Thêm FR/BR/AC ở US-002; Dependencies | Tạo mới thành công → gửi thông báo cho phụ huynh **của từng trẻ** (mỗi trẻ một thông báo), mở màn Routines của BBA-146 (deep link). Sửa, xoá không gửi (BBA-78 FR-007, BR-008). Thêm OQ-03. |
| B6 (#8) | DATA-002 | Thêm: Centre, ngày, record source = Teacher app. Giữ: trẻ, lớp, loại, field theo loại, Note, ảnh, người ghi, thời điểm ghi, mã lần lưu. |
| B7 (#9) | BR-008, UI Photo, US-003 Edit | Ảnh lưu vào album theo loại routine của trẻ (BBA-78 BR-009). Edit cho thêm / xoá ảnh. Thông điệp app sửa theo mô hình album. |
| B8 (#10) | Mục 2, BR-005, AC-006 | Phụ huynh chỉ thấy routine của con mình **và** thuộc loại Visible to Parents theo level (BBA-78 FR-013; BBA-146 AC-009). |
| B9 (#20) | BR-012 | Thêm: sửa routine tạo từ ghi cho cả lớp chỉ đổi bản ghi của trẻ đó (BBA-78 BR-003). |
| B10 (#13) | BR-012 | Giữ: mọi GV được phân công lớp sửa/xoá routine trong ngày, kể cả GV khác ghi (khớp BBA-78 BR-011). Thêm OQ-01 vì Plane ghi "own entries". |

## C. Giữ riêng cho app (khác BBA-78 có chủ ý — ghi rõ lý do trong BR)
- Bulk chỉ gồm trẻ đã check-in, chưa check-out (Plane "children present"); Time it happened không trước giờ check-in.
- Chỉ sửa/xoá routine ngày hiện tại; ngày trước sửa trên SMS (BBA-78).
- Sleep chưa có end time = "Sleeping"; Wake up hàng loạt.
- Ảnh chỉ khi ghi cho một trẻ (tránh ảnh nhóm vào album trẻ khác).
- Thời gian từ lần ghi gần nhất (Meals, Milk, Toileting & nappy changes).
- Lưu theo từng trẻ + Retry không tạo trùng.
- App hiện Logged by / Edited by; lịch sử đầy đủ xem trên SMS.

## D. Bỏ khỏi BBA-148
- D1 (#1, Blocker) Note from home: bỏ FR-010, BR-015, DATA-005, AC-016, AC-017; bỏ dấu Note chưa đọc ở BR-004, UI "Dòng trẻ", khối "From the family", mục 2, 3, 4, 5, Phụ lục A. US-003 đổi tên "Sửa, xoá routine". Ghi Note from home vào Out of scope + OQ-02.
- D2 (#6) Đặt giờ ngủ mặc định của lớp trên app (xem B4).
- Không thêm lên app: lọc record source, lịch sử đầy đủ, sửa ngày quá khứ, thiết lập routine theo level.

## E. Bổ sung còn thiếu
| # | Nội dung |
|---|---|
| E1 (#11) | "All my classes": Record for the class phải chọn 1 lớp trước (bước chọn lớp) — thêm BR + AC. |
| E2 (#12) | Trẻ check-out khi còn Sleeping: thêm BR tạm (giả định AS: hiện cảnh báo ở tổng quan, GV ghi Wake up / sửa end time trong ngày) + OQ-04. |
| E3 (#17) | BR định dạng: ngày giờ theo múi giờ Centre, DD/MM/YYYY, 24 giờ (như BBA-146 BR-005). |
| E4 (#19) | AC thêm: Milk consumed > prepared; Cancel không lưu; Wake up chỉ trẻ Sleeping; trẻ Gone home không có trong danh sách bulk; lỗi tải tổng quan + Try again; thêm/xoá ảnh khi ghi một trẻ; loại không applicable không hiện (B3); thông báo tạo mới / không gửi khi sửa (B5). |
| E5 (#23) | Giả định: shared iPad — mỗi GV đăng nhập tài khoản riêng; Logged by = người đăng nhập. |

## F. Minor format
- #14 BR-011 "không ghi tắm" → chuyển sang mục 3 Out of scope, bỏ BR.
- #15 FR-007 chỉ còn Wake up (sau B4).
- #16 BR-001 bỏ "trẻ đang tạm nghỉ không hiển thị" (đã lọc theo check-in).
- #18 Giữ giới hạn 0–500 ml, What was served 200, Note 500 ký tự; ghi OQ-05 đồng bộ BBA-78.
- #21 Header: Người duyệt "BBA" như BBA-146; Mức sẵn sàng ghi "còn OQ cần xác nhận".
- #22 UI Reference: tên/đường dẫn màn cụ thể nếu có, không lặp 1 link cho 5 màn.
- Kiểm soát tài liệu: thêm dòng v0.2 — "Bám BBA-78; bỏ Note from home, đặt giờ ngủ trên app; thêm notification, applicable theo level, Visible to Parents, record source".

## G. Mục mới "Giả định & Câu hỏi mở"
- OQ-01 PO xác nhận cho sửa/xoá routine của GV khác (Plane ghi "own entries").
- OQ-02 Note from home thuộc task nào (Parents App gửi + Teacher App đọc)?
- OQ-03 Ghi cho cả lớp N trẻ: mỗi phụ huynh 1 thông báo / lần, hay gộp theo khoảng thời gian?
- OQ-04 Xử lý trẻ check-out khi Sleep chưa có end time.
- OQ-05 Đồng bộ giới hạn ml, độ dài What was served/Note và danh mục Mood (Happy / Settled / Quiet / Tired / Unsettled / Upset) sang BBA-78.
- OQ-06 Thứ tự luồng: Plane "chọn trẻ → routine → chi tiết"; FRS "routine → chi tiết → chọn trẻ" (khớp BBA-78 và prototype) — PO xác nhận.
- AS-01 shared iPad (E5); AS-02 xử lý Sleeping khi check-out (E2).

## Định nghĩa xong
- Không còn tên loại/field cũ ở mục A.
- Không còn Note from home, đặt giờ ngủ trên app.
- Mọi finding #1–#23 trong REVIEW.md có chỗ xử lý hoặc OQ.
- ID FR/BR/VAL/DATA/AC liên tục, tham chiếu chéo đúng.
