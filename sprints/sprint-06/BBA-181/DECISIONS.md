# Quyết định — BBA-181 (append-only)

- [2026-12-11] Tài liệu Sprint 6 viết toàn bộ bằng tiếng Việt (mã FR/BR/AC và thuật ngữ hệ thống giữ tiếng Anh) — lý do: user chốt — nguồn: user
- [2026-12-11] Dựng theo khung FRS S5 (`[FRS] BBA-80_BBA-81_BBA-82_…_v0.1`); một FRS gộp các item cùng mã FRS-S6 trong file kế hoạch, mô tả theo cột "Mô tả" của tab S6 — lý do: user chốt — nguồn: user
- [2026-12-11] Không tự thêm thông tin ngoài nguồn (Plane, tab S6, SRS, FRS S4/S5, Let Quill, BBA input); thiếu thì ghi OQ — nguồn: user
- [2026-12-11] Hiệu lực người đón theo SRS (không có ngày, kéo dài tới khi gỡ; không có người đón một lần); câu duyệt trước/sau lần đón đầu ghi OQ chờ BBA-544 — nguồn: user
- [2026-12-14] "Các item liên quan" chỉ ghi đúng cột "Item cần rà soát trước" của tab S6 (BBA-187: BBA-84, BBA-83), không thêm item khác — nguồn: user
- [2026-12-14] Bỏ mọi nội dung Sprint 7–10 khỏi bộ tài liệu S6; chỉ tập trung Sprint 6 — nguồn: user
- [2026-12-14] Word xuất theo đúng file mẫu FRS S5 (header/footer DOTB, trang bìa, kiểu bảng) bằng projects/bba/templates/frs_docx.py — nguồn: user
- [2026-12-19] FRS-S6-05 chia Parents App (6.1–6.3) và SMS web (6.4–6.6); web: CD/School Admin thêm/sửa/xoá người đón thay phụ huynh, có log; thêm trên web bắt buộc thông tin cần thiết, ảnh bổ sung sau vẫn lưu được; app: tạo từ Requests và hồ sơ trẻ, mỗi yêu cầu một trẻ (2 trẻ thì khai 2 lần); bỏ mục OQ — nguồn: user
- [2026-12-19] Lưu ý nội bộ (KHÔNG ghi vào tài liệu): việc tạo người đón trên web chỉ làm ở tab Pickup, không tạo ở nơi khác — nguồn: user
- [2026-12-19] Mặc định BA chờ user xác nhận: người đón do web thêm Approved ngay; CD + School Admin được thêm/sửa/xoá; xoá = Removed; không gửi thông báo cho phụ huynh khi centre thêm/sửa/xoá; chặn trùng số giấy tờ cùng trẻ; nhãn Chưa có ảnh — nguồn: BA đề xuất
- [2026-12-19] User duyệt cả 6 mặc định BA của FRS-S6-05 (web thêm → Approved ngay; CD + School Admin; xoá = Removed, sửa giữ trạng thái; nhãn Chưa có ảnh; không báo phụ huynh khi centre thêm/sửa/xoá; thao tác ở Children & families › Pickup) — nguồn: user
- [2026-12-21] Màn Authorised pickup (Children & families › Pickup) chỉ thêm/sửa/xoá; duyệt ở My Approvals — nguồn: user
- [2026-12-21] Hồ sơ trẻ › tab Relationship: duyệt và thêm/sửa/xoá người đón (bổ sung, màn Pickup vẫn giữ); chưa có ticket riêng, gắn BBA-169 — nguồn: user
- [2026-12-21] Xoá người đón trên EMS (nhân viên) cần phụ huynh xác nhận mới xoá; phụ huynh gỡ trên mobile giữ nguyên (hiệu lực ngay) — nguồn: user

## 2026-12-21 04:30 — FRS-S6-05 (user)
- US-001: danh sách người đón hiển thị ở hai nơi trên Parents App: Requests và Profile của trẻ.
- Xác nhận / từ chối yêu cầu xóa của centre thuộc phần web: bỏ FR khỏi US-003, gộp vào FR xóa của US-005; AC chuyển về US-005; đánh lại số FR/AC.
- Bỏ mọi tham chiếu tài liệu tham khảo (SRS, BR-CHF/ATT/TCH/GEN, BBA-544, BBA-512, link prototype) — áp dụng cho các lần sửa sau.

## 2026-12-21 06:50 — FRS-S6-05 (sếp Hải, qua user)
- Không có module Pickup: chỉ có Children, Contact, Relationship. Bỏ màn Children & families › Pickup (danh sách, tìm, lọc, xuất theo lớp).
- Tab Relationship của hồ sơ trẻ là màn hình dùng chung cho mọi quan hệ: danh sách quan hệ với vai trò và trạng thái duyệt nếu có; dòng chờ duyệt thì duyệt được; không có lịch sử trong tab.
- Trên web chỉ còn tab Relationship và My Approvals.
- [2026-12-21] Giữ thêm, sửa, xóa người đón thay phụ huynh trên tab Relationship (user xác nhận).

## 2026-12-21 → 2026-12-22 — bổ sung (ghi lại 23/12)
- [2026-12-21] Về lại bản trước khi gộp US-006 theo bản user khôi phục trên Drive — nguồn: user
- [2026-12-21] Tạo người đón trên web chọn loại quan hệ; trên mobile cố định Authorised pickup — nguồn: user
- [2026-12-21] EN theo bản VI user sửa trên Drive (bỏ bôi vàng, tách BR-017) — nguồn: user
- [2026-12-22] Thêm người đón: chọn Contact có sẵn hoặc tạo mới (VI + EN), đã lên Drive 07:15 UTC — nguồn: user
