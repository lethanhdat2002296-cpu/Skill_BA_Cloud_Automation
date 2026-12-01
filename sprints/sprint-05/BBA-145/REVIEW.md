# Review BBA-145

Mức: Blocker (sai/thiếu scope) · Major (sai cấu trúc, mâu thuẫn) · Minor (văn phong, format)
Trạng thái: ⏳ mở · ✅ đã sửa · ❌ bỏ qua (ghi lý do)

## R1 — 2026-12-01 (NHÁP — user chưa dùng; scope chốt theo SCOPE.md)
Tài liệu: `[FRS] BBA-145-4.1.1.01_Child_Switcher_V0.1_VI.docx` v0.1. Đối chiếu: Plane, bối cảnh phân quyền user cung cấp, BBA-146.

| # | Mức | Vị trí | Vấn đề | Đề xuất | TT |
|---|---|---|---|---|---|
| 1 | Blocker | Mục 3 (Ngoài phạm vi, câu cuối) | Đẩy ra ngoài đúng 3 yêu cầu cốt lõi của Plane: child card, ghi nhớ trẻ xem gần nhất, chuyển trẻ khi mở thông báo ("hành vi mặc định của app") | Đưa vào In scope; viết FR/BR/AC cho cả 3 | ⏳ |
| 2 | Blocker | FR, BR | Không có quy tắc ghi nhớ trẻ xem gần nhất: lưu theo tài khoản hay thiết bị, lần đăng nhập đầu chọn trẻ nào, trẻ nhớ bị mất quyền thì sao | BR: nhớ theo tài khoản phụ huynh (shared iPad: theo tài khoản đăng nhập); lần đầu/không còn hợp lệ → trẻ đầu tiên theo thứ tự danh sách | ⏳ |
| 3 | Major | Thiếu mục Assumptions & OQ | Tài liệu trỏ OQ-01, OQ-02, OQ-04 nhưng không có mục câu hỏi mở | Thêm mục "Giả định & Câu hỏi mở" | ⏳ |
| 4 | Major | BR-001, mục 2 | Chưa nêu quyền mặc định khi phụ huynh được liên kết với trẻ (cấp sẵn hay phải cấp tay) — quyết định trực tiếp case ly hôn | Thêm BR + OQ: mặc định; ai cấp (vai trò SMS); quyền theo **cặp phụ huynh–trẻ** | ⏳ |
| 5 | Major | BR-001 | Chưa rõ quyền là tất cả/không hay theo từng chức năng (vd xem Routines nhưng không xem Fees) | Ghi phạm vi phase: một quyền "xem thông tin trẻ" cho mọi chức năng theo trẻ; theo chức năng → OQ | ⏳ |
| 6 | Major | AC | Chưa có AC cho đúng case nghiệp vụ: cùng một trẻ, mẹ được cấp quyền, bố không | Thêm AC: Emma có mẹ Sarah (có quyền) và bố Tom (không quyền) → Tom không thấy Emma, Sarah thấy; Tom vẫn thấy trẻ khác mình có quyền | ⏳ |
| 7 | Major | Luồng ngoại lệ, AC-012 | Mất quyền / gỡ liên kết **khi đang xem trẻ đó** hoặc trẻ là trẻ được ghi nhớ: chỉ xử lý "mở lại danh sách" | BR: mỗi lần mở màn theo trẻ hệ thống kiểm lại BR-001; mất quyền → "This information is not available." và chuyển sang trẻ hợp lệ khác / màn chưa có trẻ | ⏳ |
| 8 | Major | DATA / BR | Chưa nêu BR-001 kiểm ở server (API) cho mọi chức năng theo trẻ, không chỉ ẩn khỏi danh sách | Thêm BR/DATA: mọi API theo trẻ kiểm liên kết + quyền; deep link/URL trẻ khác bị từ chối | ⏳ |
| 9 | Major | Thiếu | Thông báo/deep link (sub-task Plane): mở thông báo của trẻ không phải trẻ đang chọn → chuyển trẻ; trẻ đã mất quyền → không mở | Thêm FR/BR/AC | ⏳ |
| 10 | Major | BR-001, OQ-01/02 | Trẻ trạng thái nào được hiện: đang học, chờ nhập học, tạm nghỉ, đã nghỉ/tốt nghiệp — chưa có quy tắc | Giả định AS + OQ; nêu thứ tự hiện | ⏳ |
| 11 | Major | UI "Tên trẻ", OQ-04 | Child card chỉ có tên; Plane đòi chuyển qua Centre/Brand/Country — không phân biệt được trẻ trùng tên, không rõ đang ở Centre nào | Child card: ảnh, tên, Centre (Brand), lớp; trẻ đang chọn được đánh dấu | ⏳ |
| 12 | Major | Mục 4, Phụ lục A | "Phụ huynh (Guardian)" chưa nêu loại quan hệ nào được có tài khoản (ba, mẹ, người giám hộ, người đưa đón/liên hệ khẩn cấp?) | Liệt kê loại quan hệ đủ điều kiện theo Children & Families; còn lại → OQ | ⏳ |
| 13 | Major | FR-002, mục 2 vs mục 3 | "Xem thông tin cơ bản của trẻ" không định nghĩa và mâu thuẫn với Out of scope "nội dung Child profile" | Đổi: chọn trẻ đặt **trẻ đang chọn** cho mọi màn theo trẻ; không đặc tả nội dung | ⏳ |
| 14 | Minor | BR-003 | "như (Attendance, Enrolment, v…v…)" — từ mơ hồ, không khớp tên màn (Home, Routines, Learning, Fees…) | Liệt kê đủ hoặc định nghĩa "chức năng theo trẻ" ở Phụ lục A | ⏳ |
| 15 | Minor | Luồng | Chuyển trẻ khi đang ở màn sâu / có dữ liệu chưa gửi chưa quy định | BR: ở lại cùng màn, tải lại theo trẻ mới; về màn gốc nếu màn không áp dụng cho trẻ đó | ⏳ |
| 16 | Minor | AC-003, UI | Chỉ một con: switcher ẩn hay hiện không thao tác — chưa nêu | Ghi rõ trạng thái UI | ⏳ |
| 17 | Minor | Thiếu | Trẻ khác quốc gia: ngày giờ hiển thị theo múi giờ Centre của trẻ (như BBA-146 BR-005) | Thêm BR | ⏳ |
| 18 | Minor | Dependencies | Thiếu GP-05, GP-12; thiếu chức năng SMS cấp quyền | Bổ sung | ⏳ |
| 19 | Minor | User Story | Thiếu vế "để …" | Thêm "để không nhầm thông tin giữa các con" | ⏳ |
| 20 | Minor | Validation Rules | Bảng mất header (dòng đầu trống), đặt sau UI Reference khác thứ tự mẫu | Sửa bảng; đưa VAL trước UI Reference | ⏳ |
| 21 | Minor | Mục 1 | "Mức sẵn sàng: đã đặc tả đủ…;" khi còn OQ; dấu ";" thừa | Ghi "còn OQ chờ xác nhận" | ⏳ |
| 22 | Minor | DATA-001 | Chưa ghi audit truy cập dữ liệu trẻ (BBA-78 DATA-001 có) | Thêm: ghi log truy cập theo chuẩn audit SMS | ⏳ |

Câu hỏi mở đề xuất:
- OQ-A Quyền mặc định khi liên kết phụ huynh–trẻ: cấp sẵn hay phải cấp tay? Vai trò nào trên SMS cấp/thu hồi?
- OQ-B Quyền xem theo từng trẻ là một quyền chung, hay theo từng chức năng (Routines, Fees, Learning…)?
- OQ-C Trạng thái trẻ nào hiện trong danh sách (đang học / chờ nhập học / tạm nghỉ / đã nghỉ)? Trẻ đã nghỉ còn xem lịch sử không?
- OQ-D Loại quan hệ nào được có tài khoản Parents App?
- OQ-E Child card gồm những thông tin gì (ảnh, Centre, Brand, lớp)? Thứ tự danh sách?
- OQ-F Ghi nhớ trẻ gần nhất theo tài khoản hay theo thiết bị (shared iPad)?
