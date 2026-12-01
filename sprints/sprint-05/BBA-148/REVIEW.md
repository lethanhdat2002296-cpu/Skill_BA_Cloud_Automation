# Review BBA-148

Mức: Blocker (sai/thiếu scope) · Major (sai cấu trúc, mâu thuẫn) · Minor (văn phong, format)
Trạng thái: ⏳ mở · ✅ đã sửa · ❌ bỏ qua (ghi lý do)

## R1 — 2026-12-01
Tài liệu: `[FRS] BBA-148-4.2.1.04_Routines_Bulk_Record_V0.1_VI.docx` (Drive). Chuẩn đối chiếu: BBA-78 (web), BBA-146 (Parents App), Plane.

| # | Mức | Vị trí | Vấn đề | Đề xuất | TT |
|---|---|---|---|---|---|
| 1 | Blocker | US-003, FR-010, BR-015, DATA-005, AC-016/017, BR-004, mục 3 | Note from home phụ thuộc BBA-146 nhưng BBA-146 không có tính năng này; Plane BBA-148 cũng không yêu cầu | Bỏ Note from home khỏi BBA-148 (đổi US-003 thành "Sửa, xoá routine"); ghi Out of scope + OQ tách task | ⏳ |
| 2 | Major | Toàn tài liệu, BR-006, Phụ lục A | Tên loại/field lệch BBA-78 & BBA-146: Meal/Bottle/Nap/Nappy / toilet; Time, Meal items, Kind, Result | Đổi theo BBA-78: Meals / Milk / Sleep / Toileting & nappy changes / Mood; Time it happened, What was served, Toileting / nappy changes, Contents, Milk prepared/consumed (ml), Sleep start/end time, Sleep quality | ⏳ |
| 3 | Major | VAL-003, UI Components | Bắt buộc Meal type, Amount eaten, Kind, Result, Mood — BBA-78 không bắt buộc | Theo BBA-78: chỉ bắt buộc Milk consumed (Milk) và Sleep start time (Sleep); cùng VAL "chưa chọn trẻ/loại" | ⏳ |
| 4 | Major | BR-002, AC-002, FR-002 | Routine bắt buộc mặc định "Lunch, Nap, Nappy / toilet" (theo meal type) — BBA-78 bắt buộc theo **loại** và cấu hình level; "đủ" = đủ field bắt buộc | Viết lại BR-002 trỏ cấu hình BBA-78 US-004; "Missing: Sleep, Toileting & nappy changes"; sửa AC-002 | ⏳ |
| 5 | Major | FR-004, UI "Loại routine" | Luôn hiện 5 loại; chưa theo loại áp dụng theo level (Milk mặc định chỉ Infant) | Chỉ hiện loại applicable cho level của lớp (BBA-78 FR-012); thêm AC | ⏳ |
| 6 | Major | FR-007, BR-010, DATA-003, AC-011 | App cho mọi GV sửa giờ ngủ mặc định của lớp — BBA-78: sleep period nhập khi tạo lớp trên SMS | Bỏ chức năng đặt giờ ngủ trên app; Sleep start/end mặc định theo sleep period của lớp (SMS). Giữ Wake up | ⏳ |
| 7 | Major | Thiếu (US-002) | Không có notification; Plane có sub-task push/deep link; BBA-78 FR-007/BR-008 gửi khi tạo mới, không gửi khi sửa | Thêm FR/BR: tạo mới → thông báo phụ huynh **của từng trẻ** (1 trẻ/1 thông báo), mở Routines BBA-146 (deep link); sửa/xoá không gửi. OQ gộp thông báo | ⏳ |
| 8 | Major | DATA-002 | Thiếu record source; BBA-78 lọc theo SMS / Teacher app / CD app | Lưu record source = Teacher app; thêm Centre, ngày | ⏳ |
| 9 | Major | BR-008, UI Photo | Album: "album của trẻ trên Parents App" vs BBA-78 album riêng theo loại routine; không có xoá/thay ảnh khi sửa | Theo BBA-78: ảnh vào album theo loại routine của trẻ; Edit cho thêm/xoá ảnh; giữ chỉ ghi 1 trẻ mới có ảnh (ghi rõ lý do) | ⏳ |
| 10 | Major | BR-005, mục 2, AC-006 | "Mọi routine đều phụ huynh thấy" — bỏ qua cấu hình Visible to Parents (BBA-78 FR-013, BBA-146 AC-009) | Ghi: phụ huynh thấy theo cấu hình Visible to Parents theo level | ⏳ |
| 11 | Major | US-001 + US-002 | "All my classes" khi chọn Record for the class chưa xác định ghi cho lớp nào | Bắt chọn 1 lớp trước khi ghi (hoặc nhóm trẻ theo lớp); thêm AC | ⏳ |
| 12 | Major | US-002 Nap / check-out | Trẻ đang Sleeping (chưa End time) rồi check-out: không có quy tắc | Thêm BR + AC: nhắc Wake up / không cho check-out để trống, hoặc giữ Sleeping và hiện ở tổng quan (OQ) | ⏳ |
| 13 | Major | BR-012 vs Plane | Plane "edit/delete own entries"; FRD cho sửa routine GV khác ghi (khớp BBA-78 BR-011) | Giữ theo BBA-78; ghi OQ để PO xác nhận lệch Plane | ⏳ |
| 14 | Minor | BR-011 | "Không ghi tắm" là phạm vi, không phải BR | Chuyển sang mục 3 Out of scope | ⏳ |
| 15 | Minor | FR-007 | Gộp 2 yêu cầu (giờ ngủ + Wake up) | Sau #6 chỉ còn Wake up | ⏳ |
| 16 | Minor | BR-001 | "trẻ đang tạm nghỉ không hiển thị" thừa khi đã lọc theo check-in | Bỏ hoặc giữ làm ràng buộc dữ liệu | ⏳ |
| 17 | Minor | Thiếu | Múi giờ/định dạng: BBA-146 BR-005 dùng giờ Centre, DD/MM/YYYY, 24h | Thêm BR định dạng giống BBA-146 | ⏳ |
| 18 | Minor | VAL-005, Meal items/Note | Giới hạn 0–500 ml, 200/500 ký tự chỉ có ở 148 | Giữ, ghi OQ đồng bộ BBA-78 (API chung) | ⏳ |
| 19 | Minor | AC | Thiếu AC: VAL-005 (drunk > prepared), Cancel, Wake up chỉ trẻ Sleeping, trẻ Gone home không có trong bulk, lỗi tải tổng quan, ảnh | Bổ sung AC | ⏳ |
| 20 | Minor | US-003 | Sửa routine tạo từ bulk chỉ đổi trẻ đó (BBA-78 BR-003) chưa ghi | Thêm vào BR-012 | ⏳ |
| 21 | Minor | Header | Người duyệt "HaiNguyen" — BBA-146 ghi "BBA"; Mức sẵn sàng "đã đủ" khi còn OQ | Thống nhất header theo BBA-146 | ⏳ |
| 22 | Minor | UI Reference | 5 màn cùng 1 link `/routines` | Ghi đường dẫn/tên màn cụ thể nếu có | ⏳ |
| 23 | Minor | Thiếu | Sub-task "Device test shared iPad" — chưa nêu nhiều GV dùng chung thiết bị (Logged by = người đăng nhập) | Thêm 1 dòng giả định đăng nhập theo GV | ⏳ |

Câu hỏi mở đưa vào FRS (mục Assumptions & OQ):
- OQ-01 PO xác nhận sửa/xoá routine của GV khác (lệch Plane "own entries").
- OQ-02 Note from home thuộc task nào (Parents App gửi + Teacher App đọc)?
- OQ-03 Bulk N trẻ: mỗi phụ huynh 1 thông báo hay gộp theo thời gian?
- OQ-04 Trẻ check-out khi đang Sleeping.
- OQ-05 Đồng bộ giới hạn ml/ký tự và danh mục Mood sang BBA-78.
