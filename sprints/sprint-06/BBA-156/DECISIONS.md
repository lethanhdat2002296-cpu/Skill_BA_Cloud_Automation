# Quyết định — BBA-156 (append-only)

- [2026-12-11] Tài liệu Sprint 6 viết toàn bộ bằng tiếng Việt (mã FR/BR/AC và thuật ngữ hệ thống giữ tiếng Anh) — lý do: user chốt — nguồn: user
- [2026-12-11] Dựng theo khung FRS S5 (`[FRS] BBA-80_BBA-81_BBA-82_…_v0.1`); một FRS gộp các item cùng mã FRS-S6 trong file kế hoạch, mô tả theo cột "Mô tả" của tab S6 — lý do: user chốt — nguồn: user
- [2026-12-11] Không tự thêm thông tin ngoài nguồn (Plane, tab S6, SRS, FRS S4/S5, Let Quill, BBA input); thiếu thì ghi OQ — nguồn: user
- [2026-12-11] FRS-S6-06 gộp BBA-156 + BBA-157 và gồm cả thêm/xem/sửa/xoá ngày nghỉ lễ, sự kiện, diễn tập PCCC, đào tạo nhân viên, Learning Journey (theo mô tả tab S6) — nguồn: user
- [2026-12-14] "Các item liên quan" chỉ ghi đúng cột "Item cần rà soát trước" của tab S6 (BBA-187: BBA-84, BBA-83), không thêm item khác — nguồn: user
- [2026-12-14] Bỏ mọi nội dung Sprint 7–10 khỏi bộ tài liệu S6; chỉ tập trung Sprint 6 — nguồn: user
- [2026-12-14] Word xuất theo đúng file mẫu FRS S5 (header/footer DOTB, trang bìa, kiểu bảng) bằng projects/bba/templates/frs_docx.py — nguồn: user
- [2026-12-14] Bỏ US-002 (mở chi tiết / đặt lịch từ lịch): không thêm (đặt) trực tiếp trên Calendar, khác với thêm sự kiện — nguồn: user (sửa trên Drive)
- [2026-12-14] Bỏ toàn bộ mục Câu hỏi mở; bỏ BR-003 (Open Day / Trial); sửa BR-002 (Calendar không hiển thị Slot Pending approve / Canceled); FR-008 thêm brand — nguồn: user (sửa trên Drive)
- [2026-12-14] Tách BR-005: BR-005 ngày nghỉ lễ, BR-014 vùng ngoài khung hoạt động và vùng loại trừ (giữ mã cũ, không tái sử dụng mã đã xoá) — nguồn: comment user trên Drive
- [2026-12-14] US-003 giữ nguyên: phạm vi lấy từ mô tả tab S6 (Excel), nội dung theo SRS Daily Operations 3.1, 3.2, BR-OPS-035..039 — nguồn: user
- [2026-12-15] Tạo sự kiện thủ công: kiểm tra Slot visit cùng ngày, cùng centre; có Slot thì hiển thị danh sách; khi lưu hỏi "Bạn có muốn giữ các slot visit này lại không?" — Không: huỷ Slot, thông báo người tạo Slot visit và người tạo sự kiện; Có: giữ Slot, sự kiện và Slot cùng ngày — nguồn: user (trao đổi với sếp)
- [2026-12-15] Bỏ Fire drill (chưa thuộc phase này) và bỏ nhập sự kiện từ Excel — nguồn: user (trao đổi với sếp)
- [2026-12-15] Thêm loại sự kiện Đào tạo nội bộ, dành riêng cho nhân viên (đối tượng cố định Chỉ nhân viên) — nguồn: user
- [2026-12-15] Holiday có cấu hình riêng (danh mục theo Country, Brand, Centre; Import/Create/Edit/Delete/View), viết tài liệu riêng FRS_Danh_Muc_Holiday, không đưa vào FRS-S6-06 — nguồn: user (sếp)
- [2026-12-15] User đã viết lại câu chữ FRS-S6-06 trên Drive và đánh lại số US (sự kiện = US-002, lọc = US-003); bản cập nhật lấy bản Drive làm gốc — nguồn: user (sửa trên Drive)
- [2026-12-15] Slot bị ảnh hưởng = Slot đang hiển thị trên lịch (đã duyệt); Pending approve / Canceled không kiểm tra — nguồn: user
- [2026-12-15] Sửa ngày sự kiện cũng kiểm tra lại Slot bị ảnh hưởng như khi tạo — nguồn: user. Khôi phục Slot đã huỷ khi đổi ngày: chờ user chọn giải pháp
- [2026-12-15] Holiday cấp Centre cùng ý nghĩa Centre closure; quản lý cấp Centre theo quy tắc cũ (BR-OPS-036). Giới hạn 1.000 dòng / 100 / 500 ký tự: OK. Không lặp hằng năm. Mã tài liệu FRS_Holiday_Country_Brand_Centre: OK — nguồn: user
- [2026-12-15] Khôi phục Slot khi sự kiện / Holiday đổi ngày, đổi phạm vi, bị huỷ hoặc xoá: hướng C — hiển thị "Slot chờ khôi phục" (do chính sự kiện / Holiday đó huỷ, nay không còn trùng), người dùng chọn; Slot được chọn về Available, giữ mã Slot; kèm điều kiện (giờ chưa qua, schedule Active, không bị loại trừ khác, không trùng Slot) — nguồn: user chọn

## 2026-12-15 — FRS-S6-06 sửa theo comment trên Drive (9 comment)
- Thêm loại Staff training trên lịch (màu riêng); coi Staff training = Đào tạo nội bộ (chờ user xác nhận).
- FR chỉ mô tả tính năng; điều kiện/ràng buộc nằm ở BR/VAL (FR-009, FR-015, FR-016, FR-018 viết lại; BR-010, BR-015, BR-016, BR-018 bổ sung).
- Bỏ FR-010 (trùng hiển thị Holiday ở US-001), FR-017 (Staff training chỉ là Create thường), FR-012/BR-012/AC-019 (Parents App — scope web).
- Bỏ Centre closure khỏi loại sự kiện (Holiday cấp Centre thay thế); bỏ trường Lớp (user bỏ ở FR-008).
- BR-009: "tự động hiển thị" thay "tự tạo"; bỏ ngày nghỉ lễ khỏi BR-009.

## 2026-12-15 — Sếp xác nhận: sửa ngày kiểm tra lại, KHÔNG khôi phục Slot
- Sửa ngày sự kiện (vd. 01/01–03/01 → 01/01–04/01) → kiểm tra lại Slot bị ảnh hưởng trong khoảng mới, hỏi giữ/huỷ như khi tạo.
- Slot đã huỷ do sự kiện giữ Canceled, không khôi phục (kể cả thu hẹp ngày hoặc huỷ sự kiện) — BR-020, AC-036, AC-037. Bỏ hướng C (Slot chờ khôi phục).
- Áp dụng đồng nhất cho danh mục Holiday (BR-015 mới, BR-009 xoá Holiday không khôi phục; AC-017, AC-027 viết lại).
- User xoá dòng lịch sử phiên bản trên Drive → không thêm dòng lịch sử cho các lần sửa trong v0.1.

## 2026-12-16 — FRS-S6-06 đánh số lại theo yêu cầu user
- Lấy bản user sửa trên Drive làm gốc: gộp BR-015/016 (bỏ thông báo khi chọn Không), tách BR đối tượng khỏi BR sinh nhật, chỉ xét Slot còn trống.
- User yêu cầu đánh số lại liên tục (ngoại lệ quy tắc "không tái sử dụng mã"): 11 FR · 13 BR · 2 VAL · 3 DATA · 23 AC.
- AC kiểm tra Pending approve chuyển lên ngay sau AC sửa ngày.

## 2026-12-16 — Holiday: sự kiện bị ảnh hưởng (Giữ/Dời/Hủy) + Holiday hằng năm
- Người tạo/sửa Holiday (HQ Admin) quyết định Giữ / Dời / Hủy cho từng sự kiện trùng; có "Áp dụng cho tất cả"; phải chọn đủ mới lưu.
- Dời: nhập ngày mới nếu biết; để trống → sự kiện "Chờ dời", CD/CA chọn ngày sau trên lịch. Tab "Sự kiện bị ảnh hưởng" trong chi tiết Holiday để theo dõi.
- Không gửi thông báo trong phase này (bỏ thông báo Slot ở Holiday cho đồng nhất S6-06).
- Import Holiday: tạm chưa xử lý sự kiện bị ảnh hưởng; Holiday nhập là Một lần.
- S6-06: chặn tạo/đổi ngày sự kiện vào ngày Holiday (BR-013, VAL-003); trạng thái Chờ dời (BR-014).
- Holiday lặp: Một lần / Hằng năm (cùng ngày-tháng, không năm kết thúc, cấm 29/02, âm lịch tạo từng năm); sửa/xoá áp từ lần lặp chưa bắt đầu kế tiếp.
- Cả hai tài liệu đánh số lại liên tục. Sửa frs_docx: bảng > 6 cột không còn mất cột.

## 2026-12-16 — Holiday là ngày nghỉ (big update)
- User/sếp: Holiday là ngày nghỉ, không tổ chức sự kiện nào. Slot và sự kiện bị ảnh hưởng vẫn hiển thị, không có lựa chọn, mặc định huỷ khi lưu.
- Sự kiện nhiều ngày trùng một phần: huỷ cả sự kiện, không dời.
- Slot Booked cũng huỷ (thường Holiday set trước nên ít gặp). Không xét Pending approve, Canceled.
- Bỏ tab Sự kiện bị ảnh hưởng, bỏ Dời / Chờ dời (S6-06 bỏ BR Chờ dời, luồng đổi ngày Chờ dời, AC).
- Giữ công tắc Exclude public holidays của BBA-63 (không đổi BR sinh Slot).
- Năm sau: theo hướng B — Sao chép sang năm sau (US-003 Holiday), bỏ kiểu lặp Hằng năm. Mặc định của BA (chưa xác nhận): năm đích = năm kế tiếp; ngày 29/02 để trống, dòng lỗi tới khi nhập.
- Nhập Excel: huỷ Slot và sự kiện như tạo thủ công (suy ra từ "không có sự kiện nào trong ngày Holiday").
- S6-06: bỏ câu "gửi thông báo" ở tác nhân Hệ thống cho khớp BR không gửi thông báo.
- Đánh số lại cả hai tài liệu. Holiday: 5 US · 13 FR · 18 BR · 12 VAL · 5 DATA · 37 AC. S6-06: 3 US · 11 FR · 14 BR · 3 VAL · 3 DATA · 25 AC.
- [2026-12-18] BR-010: Slot bị ảnh hưởng tính theo khung giờ sự kiện (khoảng liên tục từ ngày giờ bắt đầu tới ngày giờ kết thúc; giao khi Slot bắt đầu trước giờ kết thúc sự kiện và kết thúc sau giờ bắt đầu; chạm biên không tính). Sửa giờ cũng kiểm tra lại. Cập nhật FR-008, luồng, BR-012, VAL-002, UI, thuật ngữ; thêm 2 AC (ngoài khung giờ/chạm biên, sửa giờ) — nguồn: user
- [2026-12-18] S6-06: giữ sửa của user trên Drive (US-001 'nhân viên', FR-005 thêm người phụ trách sự kiện, BR-014 mới, BR-010 'nằm trong', bỏ 'lượt tham quan' ở BR-007); BR lọc đổi BR-015; thêm AC-010; dịch bản EN (_EN.md) — nguồn: user
- [2026-12-18] Khi user đã chỉnh format Word trên Drive: KHÔNG build lại Word từ md đè lên. Báo danh sách thay đổi (vị trí → chữ mới) để user tự chép, hoặc sửa thẳng vào chính file docx của user để giữ format — nguồn: user
- [2026-12-18] S6-06: Git lấy đúng bản user 07:49 trên Drive (bỏ trường UI người phụ trách, bỏ AC người phụ trách, AC-011 giữ 10:30–11:30, thuật ngữ 'giao với', mục 4 giữ 'lượt tham quan'); bản EN đồng bộ theo — nguồn: user
- [2026-12-18] FRS Holiday: Exclude bật → không sinh Slot ngày Holiday, tắt → sinh bình thường; lưu Holiday luôn huỷ Slot trong khoảng; bỏ Parents App; chỉ HQ Admin quản lý Holiday; Visit trên Slot Booked bị huỷ → Cancelled; VAL-004 áp cả khi sửa; sao chép sang năm kế tiếp của nguồn; 29/02 báo lỗi; bỏ chức năng Import — nguồn: user
- [2026-12-21] Holiday đổi tên Public holiday, chỉ cấu hình cấp Country, một Public holiday áp cho nhiều country; ngày nghỉ riêng của centre (vd 20/11) là Event — nguồn: user (theo comment sếp Hải)
- [2026-12-21] Cho tạo sự kiện trùng nhau và trùng ngày Public holiday; lưu Public holiday vẫn huỷ Slot visit, không huỷ sự kiện (sự kiện trùng ngày chỉ hiển thị trong FRS Public holiday) — nguồn: user
- [2026-12-21] Panel visit chờ confirm / reschedule trên lịch: tạm Pending — nguồn: user
- [2026-12-21] S6-06 do user định dạng: sửa trực tiếp trên Word của user, không build lại từ md — nguồn: user

## 2026-12-21 → 2026-12-22 — bổ sung (ghi lại 23/12)
- [2026-12-21] Tách tạo sự kiện ra tài liệu riêng FRS_Quan_Ly_Su_Kien (tạo trong Danh mục sự kiện, Administration) — nguồn: user
- [2026-12-21] Public holiday: khi lưu chọn giữ hoặc huỷ Slot (VI + EN) — nguồn: user
- [2026-12-22] BBA-167 (API đặt lịch tham quan): viết lại 2 luồng EMS→Web và Web→EMS (4 US) theo CRUD và Slot; US-001 chọn Từ ngày – Đến ngày, rút gọn BR theo comment — nguồn: user
- [2026-12-22] FRS-S6-06 bỏ phần tạo / quản lý sự kiện, chỉ còn xem và lọc lịch (VI + EN), đã lên Drive 10:18 UTC — nguồn: user
- [2026-12-23] Sếp Hải sửa bản EN S6-06 (sửa thẳng, không track changes): Duyệt = HaiNguyen; bỏ câu "lịch chỉ để xem và lọc"; Ngoài phạm vi gộp thành "Public holiday list (core feature)", "Event Management (core feature)" (bỏ ý nhập Excel, Parents App / thông báo mobile); bỏ bảng Related Items (BBA-63, BBA-65); phụ lục: Trial (Phase 2), nguồn sự kiện / Public holiday = core feature, người tạo Event = Teacher, Centre Director, Centre Admin. Áp cho VI + EN, giữ sửa của user trên Drive; lên Drive 09:08 UTC — nguồn: sếp, user duyệt
