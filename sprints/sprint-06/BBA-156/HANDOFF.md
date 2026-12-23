# HANDOFF BBA-156 — FRS-S6-06 · 2.4.1.01 Calendar views + filters (156+157, BA 3)

- Cập nhật: 2026-12-23
- Sprint/Branch: sprint-06 / claude/inspiring-noether-t4tdm6 @ 8c9d558
- Plane: [BBA-156](https://plane.bba.dotb.vn/bba/browse/BBA-156/)
- Drive: thư mục Sprint 6 (VI) và EN (id trong projects/bba/_drive.json)

## Tài liệu của nhóm Lịch (projects/bba/Document/FSD/Sprint 6/)
| Tài liệu | File md | Số liệu | Drive |
|---|---|---|---|
| FRS-S6-06 Lịch (xem + lọc) | FRS-S6-06_Lich_Va_Quan_Ly_Su_Kien_BBA-156_BBA-157_v0.1.md (+ _EN) | 2 US · 6 FR · 6 BR · 1 VAL · 2 DATA · 9 AC | VI + EN 23/12 09:08 UTC (theo bản sếp sửa) |
| Danh mục Public holiday | FRS_Danh_Muc_Public_Holiday_v0.1.md (+ FRS_Public_Holiday_List_v0.1_EN.md) | 4 US · 10 FR · 14 BR · 7 VAL · 4 DATA · 31 AC | VI + EN 21/12 |
| Quản lý sự kiện | FRS_Quan_Ly_Su_Kien_v0.1.md | 4 US · 8 FR · 11 BR · 2 VAL · 4 DATA · 22 AC | VI 21/12 (chưa có EN) |
| API đặt lịch tham quan (BBA-167) | FRS_API_Dat_Lich_Tham_Quan_BBA-167_v0.1.md | 4 US · 14 FR · 20 BR · 4 VAL · 4 DATA · 27 AC | VI 22/12 (chưa có EN) |
Tất cả check_fsd PASS (BBA-167: 1 cảnh báo).

## Trạng thái
Chờ user / sếp duyệt trên Drive. S6-06: sếp Hải đã sửa bản EN (23/12), cột Duyệt ghi HaiNguyen; đã áp cho VI + EN.

## Quyết định quan trọng
- S6-06 chỉ còn xem và lọc lịch; tạo sự kiện ở FRS Quản lý sự kiện (Danh mục sự kiện, Administration).
- Public holiday chỉ cấp Country, một Public holiday áp nhiều country; ngày nghỉ riêng của centre là Event.
- Lưu Public holiday: chọn giữ hoặc huỷ Slot; không huỷ sự kiện.
- S6-06 do user định dạng Word: sửa trực tiếp trên Word của user, không build đè.
- BBA-167: 2 luồng EMS→Web và Web→EMS, chọn khoảng ngày.
- S6-06 theo bản sếp sửa: không còn bảng Các item liên quan (BBA-63, BBA-65); Ngoài phạm vi chỉ ghi Public holiday và Quản lý sự kiện là "core feature"; Trial (Phase 2); người tạo Event: Teacher, Centre Director, Centre Admin.

## Câu hỏi mở
- Panel visit chờ confirm / reschedule trên lịch: tạm Pending.

## Việc tiếp theo
1. Chờ góp ý; dịch EN cho Quản lý sự kiện và BBA-167 nếu user yêu cầu.

## Log
log/ của task · phần 21–22/12: sprint-07/_chung/log/2026-12-18_444bcd4f.md
