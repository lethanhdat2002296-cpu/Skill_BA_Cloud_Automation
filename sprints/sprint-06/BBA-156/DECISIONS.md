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
