# HANDOFF BBA-180 — FRS-S6-08 · 3.8.4.01 Communication settings (BA 3)

- Cập nhật: 2026-12-23
- Sprint/Branch: sprint-06 / claude/inspiring-noether-t4tdm6 @ edfcc3b
- Plane: [BBA-180](https://plane.bba.dotb.vn/bba/browse/BBA-180/)
- Git VI: projects/bba/Document/FSD/Sprint 6/FRS-S6-08_Cai_Dat_Trao_Doi_Va_Chia_Se_Noi_Dung_Da_Phuong_Tien_BBA-180_v0.1.md
- Git EN: projects/bba/Document/FSD/Sprint 6/FRS-S6-08_Communication_And_Media_Sharing_Settings_BBA-180_v0.1_EN.md
- Drive: VI trong thư mục Sprint 6, EN trong thư mục con EN (id trong projects/bba/_drive.json)

## Trạng thái
v0.1 VI + EN đã lên Drive 23/12, chờ user / sếp Hải duyệt. 7 US · 32 FR · 38 BR · 7 VAL · 7 DATA · 59 AC; check_fsd PASS, 2 cảnh báo (BR-027 chưa có AC; FR-009, 010, 016, 017, 023, 024 chưa có AC trực tiếp). Bản VI còn 408 chỗ bôi vàng (so với bản user duyệt c29), user tự gỡ trên Drive khi đã review.

## Cấu trúc
- Web (HQ Admin): US-001 Cho phép tải ảnh · US-002 Thời hạn hiệu lực link · US-003 Watermark (PNG, có cấp Brand) · US-004 Cho phép thích bài đăng.
- Parents App: US-005 Nhận thông báo (App / Email) · US-006 Loại thông báo · US-007 Nhận thông báo trong khoảng thời gian.
- BR chung US-001: BR-001 Apply To · BR-005 ưu tiên · BR-009 ghi đè · BR-011 Remove · BR-012 lưu lại cấp Country/Brand · BR-004 Change log · BR-013 quyền.

## Quyết định quan trọng
- Brand chỉ cho Watermark; 3 cài đặt kia Country/Centre (bản track changes user gửi 23/12).
- Link tải về: hạn cố định; kiểm tra Cho phép tải ảnh lúc Tải xuống (cách C).
- Không có Export; BR viết theo mẫu FRS BBA-87 calculation order.
- Parents App không lưu lịch sử thay đổi; App và Email là 2 công tắc riêng.
- Upload Drive chỉ khi user duyệt; giữ tên file user đặt.

## Câu hỏi mở (đã nêu trong chat, chưa có trong FRS)
1. Có cho xoá cài đặt cấp Country / Brand không (prototype còn "Restore country to default")?
2. Người nhận mở link có phải đăng nhập không (prototype: không)?
3. Thời hạn link tối đa bao nhiêu ngày (VAL-004)?
4. "Độ mờ 30%" = opacity 0.3 (prototype) — đề xuất ghi rõ.
5. Brand thuộc nhiều country: cài đặt Brand áp mọi country hay một country (prototype tính brand theo từng country)?
6. BR-COM-051 SRS ghi Phase 1 không có email — mâu thuẫn với kênh Email.

## Việc tiếp theo
1. Chờ user / sếp góp ý trên Drive; trước khi sửa: get_file_metadata, tải bản Drive về, giữ sửa của user.
2. Chốt 6 câu hỏi mở rồi cập nhật BR/VAL tương ứng (VI + EN).

## Log
log/2026-11-23_a5dd2628.md · log/2026-12-11_444bcd4f.md · log/2026-12-18_444bcd4f.md · phần 21–23/12: sprint-07/_chung/log/2026-12-18_444bcd4f.md (hook ghi theo STATE sprint-07)
