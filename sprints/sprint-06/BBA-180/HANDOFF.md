# HANDOFF BBA-180 — FRS-S6-08 · 3.8.4.01 Communication settings (BA 3)

- Cập nhật: 2026-12-23
- Sprint/Branch: sprint-06 / claude/inspiring-noether-t4tdm6 @ 00f8b49
- Plane: [BBA-180](https://plane.bba.dotb.vn/bba/browse/BBA-180/)
- Git VI: projects/bba/Document/FSD/Sprint 6/FRS-S6-08_Cai_Dat_Trao_Doi_Va_Chia_Se_Noi_Dung_Da_Phuong_Tien_BBA-180_v0.1.md
- Git EN: projects/bba/Document/FSD/Sprint 6/FRS-S6-08_Communication_And_Media_Sharing_Settings_BBA-180_v0.1_EN.md
- Drive: VI trong thư mục Sprint 6, EN trong thư mục con EN (id trong projects/bba/_drive.json)

## Trạng thái
v0.1 VI + EN bản mới lên Drive 23/12 (08:14, 08:16 UTC), chờ user / sếp Hải duyệt. 7 US · 33 FR · 37 BR · 6 VAL · 7 DATA · 57 AC; check_fsd PASS, 2 cảnh báo (một BR chưa có AC; vài FR chưa có AC trực tiếp). Bôi vàng: VI 25 chỗ, EN 111 chỗ (so với bản user duyệt trước); user tự gỡ trên Drive khi đã review.

## Cấu trúc
- Web (HQ Admin), cả 4 cài đặt theo Country / Brand / Centre: US-001 Cho phép tải ảnh · US-002 Thời gian tải ảnh · US-003 "Watermark" (PNG) · US-004 Cho phép thích bài đăng.
- Parents App: US-005 Nhận thông báo (App / Email; email từ Contact, không sửa) · US-006 Loại thông báo · US-007 Nhận thông báo trong khoảng thời gian (khung giờ trong ngày).
- Cài đặt App, Email, loại thông báo được ghi nhận vào Contact của phụ huynh trên EMS (FR-028, FR-031; DATA-005, DATA-006).
- BR chung ở US-001 (Apply To, ưu tiên Centre > Brand > Country > Default, ghi đè, Remove, Restore to default, Change log, quyền); US-002..004 không lặp lại.

## Quyết định quan trọng
- Thời gian tải ảnh: mặc định 7 ngày; hạn = thời điểm đăng + giá trị lúc đăng, thời gian thực; Cho phép tải ảnh tắt thì không tải được. Không còn link chia sẻ.
- Flow chỉ mô tả thao tác cài đặt; ảnh hưởng nằm ở BR / AC.
- Không có Export; BR viết gọn theo mẫu FRS BBA-87 calculation order.
- Parents App không lưu lịch sử thay đổi; App và Email là 2 công tắc riêng; khung giờ không qua ngày hôm sau.
- Upload Drive chỉ khi user duyệt; giữ tên file user đặt; trước khi sửa luôn tải bản Drive về, giữ sửa của user.

## Câu hỏi mở (đã nêu trong chat, chưa có trong FRS)
1. Đổi Thời gian tải ảnh chỉ áp cho bài đăng sau thời điểm đổi (BR-017, giả định) — cần user xác nhận.
2. Có cho xoá cài đặt cấp Country / Brand không (prototype còn "Restore country to default")?
3. Brand thuộc nhiều country: cài đặt Brand áp mọi country hay một country?
4. BR-COM-051 SRS ghi Phase 1 không có email — mâu thuẫn với kênh Email.
5. Khung giờ nhận thông báo có cần ghi nhận vào Contact trên EMS không (hiện chỉ App, Email, loại thông báo).

## Việc tiếp theo
1. Chờ user / sếp góp ý trên Drive; trước khi sửa: get_file_metadata, tải bản Drive về, giữ sửa của user; sửa VI trước, user duyệt rồi mới dịch EN.
2. Chốt câu hỏi mở rồi cập nhật BR/VAL tương ứng (VI + EN).

## Log
log/2026-11-23_a5dd2628.md · log/2026-12-11_444bcd4f.md · log/2026-12-18_444bcd4f.md · phần 21–23/12: sprint-07/_chung/log/2026-12-18_444bcd4f.md (hook ghi theo STATE sprint-07)
