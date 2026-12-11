# BBA-187 — FRS-S6-15 · 5.4.1.01 Finance report engine (BA 3)

- Sprint: sprint-06 · Branch: (chưa tạo) · Mở: 2026-12-11
- Plane: [BBA-187](https://plane.bba.dotb.vn/bba/browse/BBA-187/) · BA task [BBA-799](https://plane.bba.dotb.vn/bba/browse/BBA-799/) (Backlog, chưa gán) — chi tiết thô ở `PLANE.md`
- Kế hoạch (xlsx tab S6): 12 giờ BA · BA 18/12 → 18/12 · bàn giao 18/12 · Phức tạp · không cần UI/UX
- Drive: (chưa có) · Git: (chưa có)

## Yêu cầu từ Plane (ý chính)
- Bộ máy báo cáo Finance dùng chung: cột sinh theo loại phí trong Item List (School Fees, Meal, Transport, Deposit, Merchandise, Commission, Others/Adhoc, mỗi enrichment programme một cột).
- Bộ lọc chung: tên/IC/ID trẻ, ngày hoặc kỳ, loại học sinh (Enrolled/Withdrawn/All), lớp, centre/Bill From.
- 'Apply New Logic' đổi cơ sở tính (invoice-period ↔ invoice-date/payment-date) — quy tắc chính xác cần BBA xác nhận.
- Print và Export Summary trên mọi báo cáo; phạm vi theo centre/legal entity. Platform dependency: GP-10, GP-15.

## Acceptance Criteria
- Plane chưa có AC riêng (chỉ có sub-task [BA]/[Dev]/[QA]). Lập AC khi viết FRS.

## Item cũ cần rà soát trước khi viết
| Item | Trạng thái Plane (11/12) | Tài liệu | Lý do |
|---|---|---|---|
| BBA-84 Payment item – create/edit | BA [BBA-627](https://plane.bba.dotb.vn/bba/browse/BBA-627/) Done · confirm BBA-1076 Done · item In Progress (S4) | `projects/bba/Document/FSD/Sprint 4/BBA-84_Payment_Item_Create_Edit_VI.md` | Nguồn danh sách loại phí → cột động |
| BBA-83 Billing company assignment | BA [BBA-625](https://plane.bba.dotb.vn/bba/browse/BBA-625/) Delivered · confirm [BBA-1165](https://plane.bba.dotb.vn/bba/browse/BBA-1165/) **In Review (khách chưa chốt)** | `projects/bba/Document/FSD/Sprint 4/BBA-83_Billing_Company_Assignment_VI.md` | Legal entity / Bill From → phạm vi báo cáo |

**Phụ thuộc phía sau:** BBA-187 là đầu vào cho 13 báo cáo: BBA-244 (S7); BBA-300, 297, 294 (S8); BBA-316, 311, 312, 314, 313, 315 (S9); BBA-325, 327, 326 (S10). Đọc tên/cột của các báo cáo này để engine phủ đủ.

## Scope
**In:** [đề xuất] theo mô tả Plane + tab S6 ở trên.
**Out:** (chốt khi review)
**Câu hỏi mở:**
- Kế hoạch: chỉ chốt ý nghĩa + nguồn từng cột; dùng đặc tả nguồn/dữ liệu mẫu, không chờ dữ liệu thật.
