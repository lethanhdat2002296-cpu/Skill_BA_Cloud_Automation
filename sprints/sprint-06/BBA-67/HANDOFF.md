# HANDOFF BBA-67 — FRS-S6-12 · 3.1.1.02 Child record tabs (BA 3)

- Cập nhật: 2026-12-23
- Sprint/Branch: sprint-06 / claude/inspiring-noether-t4tdm6 @ ee9847e
- Plane: [BBA-67](https://plane.bba.dotb.vn/bba/browse/BBA-67/)
- Git VI (hiện hành): projects/bba/Document/FSD/Sprint 6/FRS-S6-12_Cac_Tab_Tra_Cuu_Trong_Ho_So_Tre_BBA-67_v0.2.md
- Git EN (hiện hành): projects/bba/Document/FSD/Sprint 6/FRS-S6-12_Child_Record_Lookup_Tabs_BBA-67_v0.2_EN.md
- Bản v0.1 (VI + EN) còn trong repo để đối chiếu, không phải bản hiện hành.
- Drive: VI trong thư mục Sprint 6, EN trong thư mục EN (id trong projects/bba/_drive.json)

## Trạng thái
v0.2 VI + EN đã lên Drive 22/12, chờ user / sếp duyệt. 4 US · 31 FR · 31 BR · 5 VAL · 4 DATA · 51 AC; check_fsd PASS, 1 cảnh báo (BR-026 chưa có AC).

## Cấu trúc
US-001 Enrolment (Lịch sử ghi danh, 5 trạng thái theo BR-CLS-13) · US-002 Enrichment · US-003 Attendance · US-004 Finance (chỉ xem, trừ Bill to).

## Quyết định quan trọng
- Các tab chỉ xem; thao tác thuộc module sở hữu.
- Trạng thái trẻ trong lớp theo FRS CRUD Class (BR-CLS-13): Not start, Inprocess, Temporary withdrawal, Withdrawn, Finished.
- Bỏ lịch sử, bỏ chi tiết payment; cảnh báo trợ cấp ở tab Finance.
- Khớp prototype Children (v0.2).

## Câu hỏi mở
- BR-026 chưa có AC (check_fsd cảnh báo).

## Việc tiếp theo
1. Chờ góp ý trên Drive; tải bản Drive về trước khi sửa, giữ sửa của user.

## Log
log/ của task · phần 21–22/12: sprint-07/_chung/log/2026-12-18_444bcd4f.md
