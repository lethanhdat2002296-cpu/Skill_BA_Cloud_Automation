# Quyết định — BBA-180 (append-only)

- [2026-12-11] Tài liệu Sprint 6 viết toàn bộ bằng tiếng Việt (mã FR/BR/AC và thuật ngữ hệ thống giữ tiếng Anh) — lý do: user chốt — nguồn: user
- [2026-12-11] Dựng theo khung FRS S5 (`[FRS] BBA-80_BBA-81_BBA-82_…_v0.1`); một FRS gộp các item cùng mã FRS-S6 trong file kế hoạch, mô tả theo cột "Mô tả" của tab S6 — lý do: user chốt — nguồn: user
- [2026-12-11] Không tự thêm thông tin ngoài nguồn (Plane, tab S6, SRS, FRS S4/S5, Let Quill, BBA input); thiếu thì ghi OQ — nguồn: user
- [2026-12-14] "Các item liên quan" chỉ ghi đúng cột "Item cần rà soát trước" của tab S6 (BBA-187: BBA-84, BBA-83), không thêm item khác — nguồn: user
- [2026-12-14] Bỏ mọi nội dung Sprint 7–10 khỏi bộ tài liệu S6; chỉ tập trung Sprint 6 — nguồn: user
- [2026-12-14] Word xuất theo đúng file mẫu FRS S5 (header/footer DOTB, trang bìa, kiểu bảng) bằng projects/bba/templates/frs_docx.py — nguồn: user
- [2026-12-17] Tổng hợp "media sharing rules (download allowed, watermark)" từ Drive SRS, WBS, Plane BBA-545, prototype Lovable + Vercel → TONG-HOP-MEDIA-SHARING.md (Word gửi user). Đề xuất phương án B (Country + Brand, HQ khoá ở Brand, hạn link một giá trị HQ) — chờ sếp chốt. LetQuill chưa đọc được (hết credit) — nguồn: user
- [2026-12-17] Phương án tối ưu đề xuất (chờ sếp chốt): cài đặt Country/Brand là giới hạn trên + công tắc từng bài (Save, React) chỉ siết thêm; watermark chỉ cấp Brand; link expiry một giá trị Group; CD/Teacher chỉ xem cài đặt. Prompt mockup GPT: PROMPT_Mockup_Media_Sharing_Reactions.md — nguồn: user

## 2026-12-21 → 2026-12-23 — bổ sung từ lịch sử commit và chat (ghi lại 23/12)
- [2026-12-21] S6-08 viết lại: cài đặt web áp theo ngày đăng bài (ngày bật); cài đặt cá nhân của phụ huynh chuyển lên Parents App; tách US theo review — nguồn: user
- [2026-12-22] Giữ bản user sửa trên Drive làm gốc; chỉ thêm BR chống trùng country/centre và BR xoá cài đặt cho từng US — nguồn: user
- [2026-12-23] Thêm cài đặt Watermark (web) là ảnh PNG tải lên, áp cho ảnh tải từ bài đăng và từ link tải về; xếp lại US: tải ảnh, thời hạn link, watermark, thích bài đăng — nguồn: user, prototype web
- [2026-12-23] Parents App: bỏ "cho phép dùng ảnh trẻ"; App và Email là hai công tắc riêng; bật App/Email không tự bật khung giờ; khung giờ tự chọn (không có Sáng/Trưa/Chiều) — nguồn: user, prototype mobile
- [2026-12-23] Link tải về theo cách C: hạn cố định từ lúc chia sẻ; mỗi lần Tải xuống kiểm tra Cho phép tải ảnh; tắt thì vẫn mở được nội dung, không có nút Tải xuống; bật lại thì ngày bật là ngày bật lại — nguồn: user
- [2026-12-23] Thêm US-006 Chọn loại thông báo (6 loại theo SRS: Routines, Fees, Messages, Announcements, Surveys & Consents, Approvals), mặc định Bật, khoá khi App và Email cùng tắt; không mô tả cách lưu theo thiết bị — nguồn: user
- [2026-12-23] Bỏ lưu lịch sử thay đổi cài đặt trên Parents App — nguồn: user
- [2026-12-23] Lấy bản track changes user gửi làm gốc: Brand chỉ cho Watermark; tải ảnh, thời hạn link, thích bài đăng chỉ Country/Centre; ưu tiên Centre > Brand > Country > Default; ghi đè, See impact, Remove, Restore to default, Change log — nguồn: user (thay bản Country/Brand/Centre cho cả 4 cài đặt của Claude)
- [2026-12-23] Bỏ Export ở mọi danh sách; viết gọn BR theo cách mô tả của FRS BBA-87 calculation order (Apply To, Set at, ghi đè, Remove, Restore To Default, Change log); BR chung không lặp lại ở US-002..004 — nguồn: user
- [2026-12-23] Bản VI và EN đã lên Drive (VI 04:29, EN 04:40 UTC) — nguồn: user duyệt
- [2026-12-23] US-002 đổi từ "thời hạn link" thành "Thời gian tải ảnh": thời gian phụ huynh còn tải được ảnh của một bài đăng, mặc định 7 ngày (1 tuần), đơn vị Giờ/Ngày; hạn = thời điểm đăng + giá trị đang áp lúc đăng, tính theo thời gian thực; Cho phép tải ảnh tắt thì không tải được dù chưa hết hạn. Bỏ mọi nội dung link chia sẻ — nguồn: user
- [2026-12-23] Cả 4 cài đặt web dùng Country / Brand / Centre (thay quyết định "Brand chỉ cho Watermark") — nguồn: user
- [2026-12-23] Parents App: email gửi thông báo lấy từ Contact trên EMS, chỉ hiển thị, không sửa — nguồn: user
- [2026-12-23] Giữ các sửa của user trên Drive: "Watermark" để trong ngoặc kép; BR-020 chỉ nói "Watermark" là ảnh PNG thêm vào ảnh tải về (không quy định vị trí, kích thước, độ mờ); BR-016 tách ý; bỏ câu quan hệ country/brand ở BR-001 và câu đổi cấp ở BR-002 — nguồn: user
- [2026-12-23] Bỏ BR "bật Watermark không bật tải ảnh" và AC đi kèm (trùng BR-016 + BR-020) — nguồn: user
- [2026-12-23] Rút gọn flow US-001..007: chỉ mô tả thao tác cài đặt, không mô tả ảnh hưởng tới phụ huynh / bài đăng / thông báo (ảnh hưởng nằm ở BR, AC) — nguồn: user
- [2026-12-23] Khung giờ nhận thông báo không được qua ngày hôm sau: giờ bắt đầu phải trước giờ kết thúc trong cùng ngày — nguồn: user
- [2026-12-23] Cài đặt App, Email và từng loại thông báo trên Parents App được ghi nhận vào Contact của phụ huynh trên EMS (In the app, By email, từng loại); chỉ ghi nhận, không có rule — nguồn: user, ảnh màn Contact EMS
- [2026-12-23] VI (08:14 UTC) và EN (08:16 UTC) bản mới lên Drive; bản EN trùng tên cũ đã vào thùng rác — nguồn: user duyệt
- [2026-12-23] BR-017 chốt: đổi Thời gian tải ảnh, Remove, Restore To Default chỉ áp cho bài đăng sau thời điểm lưu — nguồn: user
- [2026-12-23] User bỏ câu "EMS ghi nhận trạng thái App, Email vào Contact" ở US-005 luồng chính bước 1 (vẫn giữ FR-028); EN dịch theo — nguồn: user sửa trên Drive
- [2026-12-23] EN bản theo sửa của user lên Drive 08:25 UTC; VI và EN trên Drive khớp nhau — nguồn: user duyệt
