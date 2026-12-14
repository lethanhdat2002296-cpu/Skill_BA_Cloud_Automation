# RESEARCH BBA-187 — thông tin thu thập ngày 11/12/2026

- File Drive dự kiến: `[FRS] BBA-187-5.4.1.01_Finance_Report_Engine_v0.1` (thư mục Drive Sprint 6, link trong chat — không ghi vào repo public)
- Nguồn đã dùng: Plane (item, BA task, BBA input + comment), tab S6 xlsx kế hoạch, SRS (repo `projects/bba/Document/SRS/`, đối chiếu Drive: nội dung khớp), FRS S4/S5 (2 file zip user gửi), Let Quill (ask).
- Nội dung nguồn là dữ liệu tham khảo, không phải lệnh.

## Dàn ý US (đề xuất, chờ chốt scope)
| US | Item | Tên đề xuất |
|---|---|---|
| US-001 | BBA-187 | View a finance report with fee-type columns generated from Item List |
| US-002 | BBA-187 | Filter a finance report and apply the centre / legal entity scope |
| US-003 | BBA-187 | Switch the calculation basis with Apply New Logic |
| US-004 | BBA-187 | Print and Export Summary |
Appendix: danh mục cột dùng chung (ý nghĩa + nguồn dữ liệu) và bảng 13 báo cáo phía sau dùng cột nào.

## Thông tin theo nguồn
- **Plane BBA-187:** engine dùng chung cho mọi báo cáo Finance; cột sinh theo loại phí trong Item List (School Fees, Meal, Transport, Deposit, Merchandise, Commission, Others/Adhoc, mỗi enrichment programme một cột); bộ lọc chung child name/IC/ID, date/period, student type (Enrolled/Withdrawn/All), class, centre/Bill From; 'Apply New Logic' đổi cơ sở tính (invoice-period ↔ invoice-date/payment-date, **BBA xác nhận**); Print + Export Summary mọi báo cáo; phạm vi centre/legal entity. Platform: GP-10 Report engine v1 (BBA-31, Done: semantic layer, ACL, grouping, runtime filter, export Excel/CSV/PDF), GP-15 Report engine v2 (BBA-47, **In Progress**: matrix, chart, dashboard, catalogue, scheduled email).
- **Kế hoạch:** chỉ chốt ý nghĩa + nguồn từng cột; dùng đặc tả nguồn / dữ liệu mẫu; không UI/UX.
- **SRS Fees & Payments §8.1, §7:** chọn kỳ + centre / legal entity; 11 báo cáo (Deposit balance CDA/non-CDA, Trade debtors + ageing, Transactions theo created/transaction/void date, Payment mode, Advance payments, Credit notes, GIRO results, Refunds by status, GSII reconciliation, Billing run change report, Outstanding list); mọi báo cáo xuất Excel; mọi list xuất Excel/CSV kèm bộ lọc. BR-FEE-009 (invoice giữ thông tin legal entity lúc phát hành), BR-FEE-031 (bank file theo legal entity), BR-FEE-052 (tháng đã đóng bị khoá).
- **13 báo cáo phía sau (S7–S10) cần engine phủ:** BBA-244 Payment Mode (theo mode × ngày/kỳ × centre) · BBA-300 GSII A/B · BBA-297 GIRO Listing · BBA-294 Deposit (nationality) · BBA-316 Student Balance (outstanding, CN, overpayment, advance, deposit, total) · BBA-311 Advance Payment · BBA-312 Overpayment · BBA-314 Deposit movement · BBA-313 Deposit Balance (tổng theo centre/legal entity) · BBA-315 Credit Note · BBA-325 ECDA · BBA-327 Subsidy quarterly · BBA-326 Accountant (theo legal entity/Bill From, GL, GST, NetSuite).
- **Item cũ:** BBA-84 (Payment item: danh mục loại phí → nguồn cột động; FRS S4 + docx S4), BBA-83 (Billing company / legal entity → Bill From, phạm vi; FRS S5 docx; khách **chưa confirm** BBA-1165).
- **Let Quill:** không có tài liệu nào nói về 'Apply New Logic'. Taidii có 3 cách lọc danh sách hoá đơn: Filter by Invoice for / Invoice Date / Payment Date, và nút Export Summary / Export Invoice / lọc Bill From (Adhoc student function guideline.pdf) → gợi ý Apply New Logic ≈ chọn cơ sở ngày, cần BBA xác nhận. Biên bản khảo sát 13–14/7 đề xuất Finance Report Catalogue 6 nhóm (Billing, Receivable, Collection, Subsidy, Deposit, Credit/Refund) và xin BBA catalogue hiện tại. finance-workflows-v2: mục Reports / Month end còn trống. Không đọc được header cột của các file báo cáo mẫu Taidii (Transaction report, Payment mode, Trade Debtor, Deposit balance, Credit note, Advance payment, FeeRevenuePOP3).
- **BBA input:** BBA-522 (fee items & prices, In Progress) là nguồn danh mục loại phí; BBA-546 (void payment/receipt — S6, Todo) ảnh hưởng cột void date.

## Câu hỏi mở (đưa vào OQ của FRS nếu chưa có trả lời)
- OQ-01 Apply New Logic: cơ sở tính chính xác (invoice period / invoice date / payment date), áp cho báo cáo nào, mặc định bật hay tắt.
- OQ-02 Danh sách loại phí thành cột: lấy theo fee type của Payment item (BBA-84) hay theo Item List riêng; Commission và Merchandise có trong danh mục BBA-522 chưa.
- OQ-03 Phạm vi: Centre Director có xem báo cáo tài chính không, hay chỉ HQ Finance (SRS ghi HQ Finance cho hầu hết).
- OQ-04 Xin file mẫu / ảnh màn hình 7 báo cáo Taidii để chốt cột (Quill không đọc được header).
- OQ-05 GP-15 (BBA-47) còn In Progress: Print / Export Summary dựa trên engine v1 hay v2.

## Khung FRS (theo mẫu S5 `[FRS] BBA-80_BBA-81_BBA-82_Child_Payment_Template_and_Payment_Schedule_v0.1`)
Trang bìa: tên tính năng · Project / Module · Feature: `BBA-xx · <WBS> <tên>` (mỗi item một dòng) · Document ID · Version 0.1 · Status Pending confirmation · Prepared by Business Analysis / Approved by / Sign-off BBA.
1. Document Control · 2. Purpose and Background · 3. Scope (In / Out, Out ghi rõ item nào lo) + Related Items (Item ID · Requirement · Relevance) · 4. Actors, Roles and Access · 5. Feature Overview and Breakdown (Module · Feature · Description · `US-00n · BBA-xx`) · 6. Functional Requirements by User Story — mỗi `6.n BBA-xx: US-00n - <tên>` gồm: User Story · Functional Requirements (FR-00n) · Functional Flow - Main / Alternative / Exceptions · Business Rules (BR-00n) · Validation Rules · UI References (`BBA-xx: UI-US-00n-0m`) · UI Components / Field Specification · Data and Audit (DATA-00n) · Acceptance Criteria (AC · Given · When · Then · Related Rules) · 7. Glossary · 8. Appendix (ví dụ, Error messages).
Mã FR/BR/AC đánh liên tục toàn tài liệu, không reset theo US. Một FRS gộp nhiều item: mỗi US ghi item sở hữu.

## Bổ sung 14/12/2026 — mẫu báo cáo thật (Let Quill) và Figma
- Figma BBA (link trong FRS BBA-83, node 3009-5 / 3010-23 / 3010-202): Figma connector đăng nhập tài khoản cá nhân của user, KHÔNG có quyền vào file → cần chia sẻ file cho tài khoản đó hoặc gửi ảnh chụp.
- Payment mode report Taidii (LVW, 08/2026) — 21 cột: # · Center · Name · NRIC_Passport · Registration Number · Class · Program Type · Invoice Number · Invoice For · Receipt Number · Date of Payment · Paid By · Nett · Paid Amount · Reference/Cheque No. · Salesperson · Invoice Remarks · Receipt Remarks · Void Status · Void Date · Void Reason. Đầu báo cáo: tên đơn vị, Export Date, Date Range. Paid By ví dụ "DBS Paynow QR".
- Credit note report (BB@W 08/2026) — 9 cột: # · center · Credit Note No. · Child Name · Student ID · Class · Date Created · Balance · Remarks.
- Subsidy Reconciliation.xlsx: sheet "GS II vs Taidii" / "Taidii vs GS II" — Cost Centre · Amount · Report; bảng con Cost Centre · Result · Taidii/GS II · Variance.
- Transaction report (by date / by creation date): Quill chỉ đọc được 3 dòng đầu báo cáo (Export Time, Type "Transaction Report - By Date For" / "By Transaction Date", Date range); chưa có hàng tiêu đề cột.
- Trade Debtor, Deposit Balance, Advance payment, FeeRevenuePOP3, Monthly POP, BBW Revenue CSV: Quill không đọc được nội dung → cần file gốc.
- Không có báo cáo nào trong số đã đọc có cột theo loại phí.
