# Quyết định — BBA-187 (append-only)

- [2026-12-11] Tài liệu Sprint 6 viết toàn bộ bằng tiếng Việt (mã FR/BR/AC và thuật ngữ hệ thống giữ tiếng Anh) — lý do: user chốt — nguồn: user
- [2026-12-11] Dựng theo khung FRS S5 (`[FRS] BBA-80_BBA-81_BBA-82_…_v0.1`); một FRS gộp các item cùng mã FRS-S6 trong file kế hoạch, mô tả theo cột "Mô tả" của tab S6 — lý do: user chốt — nguồn: user
- [2026-12-11] Không tự thêm thông tin ngoài nguồn (Plane, tab S6, SRS, FRS S4/S5, Let Quill, BBA input); thiếu thì ghi OQ — nguồn: user
- [2026-12-11] Tên tài liệu Sprint 6 theo mã FRS-S6 của file kế hoạch: `[FRS-S6-xx] <tên FRS / tên item trong tab S6> - <mã item>_v0.1.docx` — nguồn: user
- [2026-12-14] "Các item liên quan" chỉ ghi đúng cột "Item cần rà soát trước" của tab S6 (BBA-187: BBA-84, BBA-83), không thêm item khác — nguồn: user
- [2026-12-14] Bỏ mọi nội dung Sprint 7–10 khỏi bộ tài liệu S6; chỉ tập trung Sprint 6 — nguồn: user
- [2026-12-14] Word xuất theo đúng file mẫu FRS S5 (header/footer DOTB, trang bìa, kiểu bảng) bằng projects/bba/templates/frs_docx.py — nguồn: user
- [2026-12-14] Đã nhận comment US-003 (Apply New Logic): không nguồn nào ngoài 1 câu Plane; BR-010 là suy luận — chờ user chốt cách sửa
- [2026-12-14] Danh sách cột trên Plane (School Fees, Meal, Transport…) chỉ để tham khảo, không làm căn cứ — nguồn: user
- [2026-12-14] Báo cáo: mỗi dòng là một trẻ (thông tin trẻ) + cột các mục phí thuộc danh mục phí của báo cáo (danh mục A có a..e → báo cáo danh mục A hiển thị mục phí A trẻ phát sinh) — nguồn: user (comment BR-001)
- [2026-12-14] Bộ lọc chỉ còn IC (bỏ tên, mã trẻ) — nguồn: user
- [2026-12-14] Bỏ quy tắc che IC (BR-007 cũ) khỏi báo cáo. LƯU THAM KHẢO: BBA-512 (Plane, khách trả lời 04/11) — thu số đầy đủ, chứng từ tài chính hiển thị che còn 4 ký tự cuối; người được xem đầy đủ: Teacher, Admin, CD, Finance — nguồn: user
- [2026-12-14] Dòng tổng / cột tổng không bắt buộc → OQ-05 — nguồn: user (comment FR-002 cũ)
- [2026-12-14] Apply New Logic: khai báo trên hệ thống (Settings › Fees), phương án liên hệ DOTB để tham khảo — nguồn: user
- [2026-12-14] FR-005 (phạm vi centre / legal entity) user duyệt; BR-004 user OK; US-004 giữ nguyên (chỉ sửa chỗ nhắc IC che / dòng tổng cho đồng nhất)
- [2026-12-14] Phiên bản mặc định 1.0, ngày = ngày BA bắt đầu trên Excel (FRS-S6-15: 18/12/2026) — nguồn: user

## 2026-12-16 — Bỏ FRS-S6-15
- User: tài liệu không dùng đến và không phải BA 3 làm → xoá.
- Đã chuyển 2 file Drive vào thùng rác (bản v1.0 user đã xoá trước; bản "[FRS-S6-15] .docx" xoá 16/12), gỡ md khỏi repo, gỡ mục khỏi _drive.json.
