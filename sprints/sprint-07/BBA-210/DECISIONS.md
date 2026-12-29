# Quyết định — BBA-210 (append-only)


- 23/12/2026 — User yêu cầu cập nhật FRS theo `docs/S7-BBA-210-207-208.md` (repo Prototype_Web, nhánh main): BBA-210 quản lý lớp, không phải danh mục khóa (đóng OQ-002). Có nhập danh sách trẻ.
- 23/12/2026 — Điểm chưa chốt giữ ở OQ; quy tắc lấy từ prototype mà chưa có xác nhận phải có OQ tương ứng.

- 24/12/2026 (user, góp ý v0.2) — Thứ tự nguồn: comment trong Doc > prototype của user > Lovable (chỉ tham khảo).
- 24/12/2026 — Public Holiday không có buổi (chờ sếp xác nhận, OQ-007). Bắt buộc học phí. Bỏ Programme, level, sửa khoản phí / số buổi mỗi tuần. Chỉ tính phí theo buổi.
- 24/12/2026 — Lớp đã có trẻ: chỉ khóa Brand, Centre, Term; chỉ HQ được sửa. HQ Enrichment team + HQ Admin toàn quyền điểm danh; giáo viên sửa tới hết giờ học, quên thì điểm danh lần đầu sau giờ được.
- 24/12/2026 — Import: nhập dòng đúng, bỏ dòng sai; tên lớp khác lớp đang mở là lỗi. Giờ theo nước của centre.
- 24/12/2026 — Năm trạng thái của trẻ theo BR-CLS-13; Withdrawn không hiện khi điểm danh; các trạng thái khác chờ sếp (OQ-020, 021).
- 24/12/2026 — Mã đã bỏ, không dùng lại: FR-010, 011; BR-010, 013, 014, 015, 019, 030; VAL-007; AC-017, 019, 025, 027, 028, 042; OQ-001..004, 006, 012, 015..018.

- 24/12/2026 — User yêu cầu xếp lại mã theo thứ tự. FR/BR/VAL/AC của v0.3 đánh số lại liên tục (mã OQ giữ nguyên vì user đang dùng để hỏi sếp). Các mã ghi ở mục trên là mã cũ. Bảng đổi (cũ→mới; 101–106 là AC mới thêm):
  - FR: 018→003, 019→004, 003→005, 020→006, 004→007, 021→008, 005→009, 006→010, 007→011, 022→012, 008→013, 009→014, 012→015, 013→016, 014→017, 015→018, 016→019, 017→020, 023→021
  - BR: 025→003, 024→004, 026→005, 004→006, 027→007, 028→008, 003→009, 005→010, 029→011, 006→012, 036→013, 016→014, 009→015, 008→016, 031→017, 032→018, 007→019, 033→020, 011→021, 012→022, 017→023, 018→024, 020→025, 021→026, 035→027, 023→028, 022→029, 034→030
  - VAL: 012→004, 014→005, 015→006, 016→007, 013→008, 017→009, 018→010, 019→011, 004→012, 005→013, 020→014, 021→015, 008→016, 022→017, 023→018, 024→019, 025→020, 006→021, 026→022, 011→023, 009→024, 010→025, 027→026
  - AC: 004→003, 101→004, 041→005, 043→006, 005→007, 040→008, 003→009, 006→010, 044→011, 047→012, 048→013, 074→014, 009→015, 012→016, 052→017, 010→018, 045→019, 007→020, 046→021, 055→022, 049→023, 050→024, 103→025, 053→026, 011→027, 075→028, 008→029, 102→030, 056→031, 057→032, 054→033, 058→034, 051→035, 013→036, 014→037, 063→038, 021→039, 022→040, 029→041, 068→042, 016→043, 026→044, 059→045, 060→046, 061→047, 062→048, 015→049, 024→050, 064→051, 067→052, 018→053, 069→054, 104→055, 020→056, 065→057, 105→058, 066→059, 023→060, 030→061, 032→062, 037→063, 076→064, 070→065, 035→066, 031→067, 078→068, 072→069, 034→070, 036→072, 106→074, 039→075, 033→076, 038→077, 077→078

- 24/12/2026 (user) — Phí Enrichment bám BBA-84, không theo SRS Learning: lớp chọn khoản phí (nhóm Enrichment, đơn vị Session), giá tự hiển thị, không nhập số tiền. Thay quyết định "nhập học phí ở lớp".
- 24/12/2026 — v0.4: BR-003 ghi rõ bảng Charges by child nằm ở tab Overview; BR-007 viết lại dễ hiểu. AC từ 022 trở đi dịch +2 so với v0.3 (AC-101→022, AC-102→023).

- 28/12/2026 (user) — Viết lại các US theo prototype mới (repo Prototype_Web, main d25f87e) và góp ý ghim trên prototype. v0.4 viết đè bản nháp 24/12, chỗ bôi vàng tính so với v0.3 trên Drive.
- 28/12/2026 (ghim của user) — Ngày bắt đầu / kết thúc trong cùng học kỳ; buổi trùng ngày lễ tự dời sang ngày học kế tiếp, vượt ngày kết thúc vẫn lưu; thêm cách tính theo tháng; thêm phòng học; BBA-210/207/208 không có phần tính phí (thuộc BBA-209, tài liệu và màn riêng).
- 28/12/2026 — Giữ quyết định 24/12 ở chỗ prototype chưa sửa: bỏ level, bỏ Programme, không sửa khoản phí / số buổi mỗi tuần của trẻ, import bỏ dòng sai, HQ Enrichment team được điểm danh, giáo viên chỉ sửa trong giờ học.

- 28/12/2026 (user, 4 comment trên v0.4) — Bỏ điền sẵn ngày theo học kỳ và gợi ý số buổi: người dùng tự nhập. Không hiển thị ngày tra giá. Bỏ quy tắc "mỗi trẻ giữ khoản phí riêng" vì chỉ có ở prototype; WBS 3.3.1.01 có nêu khoản phí khi gán trẻ nhưng không có quy tắc này → OQ-024.
- 28/12/2026 — Chưa làm, chờ user: ghim trên prototype "Bổ sung thêm Level, bảng giá lấy theo level" ngược với chốt 24/12 (không có level).

- 28/12/2026 (user) — Mỗi lớp chỉ có một level (thay chốt 24/12 "không có level"). Đã đưa vào v0.5: giá theo level của lớp. Chỉ thêm trẻ cùng level là suy ra của BA, chờ chốt ở OQ-027.

- 28/12/2026 (user) — Chặn trẻ khác level với lớp. Danh sách level theo CRUD Class: Infant Care, Playgroup, Pre-Nursery, Nursery, K1, K2; chỉ hiện level centre cung cấp.

- 28/12/2026 (user) — Lớp áp dụng cho mọi level thì không chặn trẻ khác level: Level có thêm lựa chọn All levels. Giá của lớp All levels lấy theo level của từng trẻ là suy ra của BA, chờ user xác nhận.

- 28/12/2026 — v0.6: chặn trùng phòng học, cột Classroom + Sessions, khóa Fee item (bỏ OQ-024), chỉ Per session / Per month (bỏ OQ-025). Prototype còn 4 cách tính phí, chưa sửa.

- 28/12/2026 — v0.7 (user viết): bỏ Price model, khoản phí mọi đơn vị, lớp đã dùng giữ khoản phí. v0.8: theo prototype ca8b69d; điểm danh Not Marked / Present / Absent / On leave, bỏ Trial, Make-up; chỉ Present tính tổng buổi.
- Chờ user chốt: trẻ tạm nghỉ có bắt buộc điểm danh; trainer sửa được kết quả trẻ khác khi buổi mở lại do thêm trẻ muộn; ghim #16 (giáo viên điểm danh từng trẻ).

- 28/12/2026 (user) — Trẻ tạm nghỉ: hiện tên, không bắt buộc điểm danh. Hết giờ học, giáo viên chỉ điểm danh trẻ còn thiếu, mỗi trẻ một lần; trẻ đã có kết quả bị khóa. HQ sửa được, phải có lý do. Điểm danh hàng loạt và từng trẻ. → v0.9. Prototype ef1b161 đã có, trừ phần trẻ tạm nghỉ.

- 28/12/2026 (user) — Không có nhãn Taken / Not taken và số trẻ đã điểm danh ở tab Attendance; tài liệu v0.9.1 đã bỏ, prototype còn nhãn.

- 28/12/2026 (user) — Bản trên Drive luôn ghi version 0.1, ngày 23/12/2026, bảng lịch sử một dòng (Duyệt: HaiNguyen), không bôi vàng, tên file _v0.1. Nội dung = v0.9.1 trên git; git vẫn đánh số nội bộ.

- 28/12/2026 — Bản tiếng Anh v0.1 dịch từ bản VI đang ở Drive (nội dung v0.9.1), đã đẩy vào thư mục EN trong Sprint 7. Sửa bản VI thì phải sửa cả bản EN.

- 29/12/2026 — v0.10 viết theo file HTML user gửi (= prototype caf41bd). Lớp gắn chương trình; nhiều level; gợi ý ngày, số buổi; giờ riêng từng buổi; chặn trùng trainer; 4 trạng thái lớp; đóng lớp có lý do; không xóa lớp; điểm danh trong bảng, mọi vai trò xem được lớp, luôn có lý do (ghim #33 của user, thay quyết định 28/12 về khóa sau giờ học).
- 29/12/2026 — Tài liệu mới: CRUD Chương trình ngoại khóa (v0.1). Chờ user chốt: vai trò chỉ xem có được điểm danh không; lý do kết thúc đăng ký có bắt buộc không. Bản EN trên Drive đang cũ, chờ VI được duyệt.

- 29/12/2026 (user, comment Word) — Đường dẫn Learning › Enrichment, tab Enrichment classes (theo lovable). Không dùng từ Course: Course là chương trình; nút tạo là Create Enrichment. Điểm danh chỉ có Present, Absent, bỏ On leave (thay quyết định 28/12). → v0.11. Prototype còn Course và On leave.

- 29/12/2026 (user) — Người dùng chỉ có quyền xem KHÔNG điểm danh. Điểm danh: HQ Enrichment team, HQ Admin, trainer của lớp. Prototype đang cho vai trò Read only điểm danh, cần sửa.

- 29/12/2026 — Drive: đã thay bản VI (Sprint 7) và bản EN (thư mục EN) bằng nội dung v0.11, nhãn 0.1; thêm CRUD Chương trình ngoại khóa (user: không cần dịch). Prototype còn trỏ link Drive cũ.

- 29/12/2026 (user) — v0.12: viết rõ tab Overview, giữ trong US-001: thêm BR-004 (mã BR cũ từ 004 tăng 1), 2 AC. Drive còn nội dung v0.11, chờ user đồng ý thay VI + EN.

- 29/12/2026 — Drive: đã thay VI + EN bằng nội dung v0.12 (nhãn 0.1).
