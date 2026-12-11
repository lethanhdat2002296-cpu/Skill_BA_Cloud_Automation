**Bộ máy báo cáo tài chính dùng chung**

Dự án: Busy Bees Asia SMS · Module: Reporting & Dashboard › Finance reports

Tính năng: BBA-187 · 5.4.1.01 Finance report engine: dynamic fee-type columns & 'Apply New Logic' toggle

Mã tài liệu: BBA-187-5.4.1.01_Finance_Report_Engine

Phiên bản: 0.1 · Trạng thái: Chờ xác nhận · Ngày: 11/12/2026

Người soạn: Business Analysis · Người duyệt: HaiNguyen · Xác nhận: BBA

# 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 11/12/2026 | Business Analysis | Tạo tài liệu | Chờ xác nhận |

# 2. Mục tiêu và bối cảnh

Finance dùng nhiều báo cáo tài chính để đối soát và chốt sổ cuối tháng: Deposit balance, Trade debtors, Transactions, Payment mode, Advance payments, Credit notes và các danh sách vận hành (SRS Fees & Payments, mục 7 và 8.1). BBA-187 là bộ máy dùng chung phía sau các báo cáo này. Bộ máy sinh cột theo loại phí cấu hình trong danh mục mục phí, cung cấp bộ lọc chung, tuỳ chọn Apply New Logic để đổi cơ sở tính, Print và Export Summary trên mọi báo cáo, và giới hạn dữ liệu theo centre / legal entity.

Tài liệu này xác định ý nghĩa và nguồn dữ liệu của từng cột dùng chung, cách lọc và cách tính, để các báo cáo cụ thể ở Sprint 7–10 dùng lại. Theo kế hoạch Sprint 6, tài liệu dùng đặc tả nguồn và dữ liệu mẫu, không chờ dữ liệu thực tế, và không có thiết kế UI/UX riêng.

# 3. Phạm vi

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Sinh cột theo loại phí từ danh mục mục phí (BBA-84). Bộ lọc chung: tên / IC / mã trẻ, ngày hoặc kỳ, Student type (Enrolled / Withdrawn / All), lớp, centre / Bill From. Phạm vi dữ liệu theo centre / legal entity của người dùng. Tuỳ chọn Apply New Logic đổi cơ sở tính. Print và Export Summary. Danh mục cột dùng chung: ý nghĩa và nguồn dữ liệu (mục 9.1). | Bố cục, cột riêng và cách tính riêng của từng báo cáo (BBA-244, BBA-294, BBA-297, BBA-300, BBA-311, BBA-312, BBA-313, BBA-314, BBA-315, BBA-316, BBA-325, BBA-326, BBA-327). Nền tảng report engine (GP-10 BBA-31, GP-15 BBA-47). Cấu hình mục phí và giá (BBA-84). Cấu hình legal entity và gán centre (BBA-83). Đóng sổ cuối tháng (SRS Fees & Payments 8.2). Dashboard, biểu đồ và gửi báo cáo theo lịch. |

## Các item liên quan

| Mã item / Tính năng | Tên yêu cầu | Liên quan tới BBA-187 |
|---|---|---|
| BBA-84 · 3.6.8.01 | Payment item – create / edit | Cung cấp danh mục mục phí và Category. Cột theo loại phí sinh từ danh mục này. |
| BBA-83 · 3.6.7.04 | Billing company assignment | Cung cấp Legal Entity của centre và của trẻ. Bộ lọc Bill From và phạm vi legal entity dùng dữ liệu này. |
| BBA-31 · GP-10 | Report engine v1 | Nền tảng: semantic layer từ metadata module, query compiler tuân thủ ACL và team visibility, grouping, bộ lọc khi chạy, xuất Excel / CSV / PDF. |
| BBA-47 · GP-15 | Report engine v2 | Nền tảng: matrix report, chart, dashboard, report catalogue, gửi email theo lịch. Đang In Progress. |
| BBA-244, BBA-294, BBA-297, BBA-300, BBA-311 → BBA-316, BBA-325 → BBA-327 | Báo cáo tài chính Sprint 7–10 | Dùng bộ máy, bộ lọc chung và danh mục cột của tài liệu này (mục 9.2). |
| SRS Fees & Payments | Reports & month-end | Báo cáo chọn kỳ và centre / legal entity; mọi báo cáo xuất Excel; tháng đã đóng bị khoá. |
| BBA-512 | Quy tắc NRIC / FIN / MyKad | Chứng từ tài chính che số giấy tờ, chỉ hiện 4 ký tự cuối. |

# 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| HQ Finance | Báo cáo tài chính trong phạm vi centre / legal entity được phân quyền. | Chạy báo cáo, lọc, bật / tắt Apply New Logic, Print, Export Summary. Phạm vi xem theo OQ-03. |
| Centre Director, Centre Admin | Báo cáo được giao cho vai trò (vd. Outstanding list, GSII reconciliation results theo SRS mục 7). | Chạy và xuất báo cáo được giao trong centre của mình. |
| Hệ thống | Dữ liệu hoá đơn, biên lai, credit note, tiền cọc, trẻ, centre, legal entity. | Sinh cột theo loại phí, áp bộ lọc và phạm vi, tính theo cơ sở đã chọn, xuất file. |

# 5. Tổng quan và phân rã tính năng

| **Module** | **Tính năng** | **Mô tả** | **User Story** |
|---|---|---|---|
| **Finance reports** | Xem báo cáo với cột theo loại phí | Sinh cột theo Category của mục phí; dòng tổng và cột tổng. | US-001 · BBA-187 |
| **Finance reports** | Lọc báo cáo và áp phạm vi | Bộ lọc chung và giới hạn dữ liệu theo centre / legal entity. | US-002 · BBA-187 |
| **Finance reports** | Đổi cơ sở tính bằng Apply New Logic | Chọn ngày làm cơ sở gom số liệu vào kỳ báo cáo. | US-003 · BBA-187 |
| **Finance reports** | Print và Export Summary | In và xuất báo cáo đang xem theo bộ lọc đang áp dụng. | US-004 · BBA-187 |

# 6. Yêu cầu chức năng theo User Story

## 6.1 BBA-187: US-001 - Xem báo cáo tài chính với cột theo loại phí

### User Story

Là HQ Finance, tôi muốn báo cáo tài chính tự có một cột cho mỗi loại phí đang cấu hình, để thấy số liệu theo từng khoản thu mà không phải sửa báo cáo khi danh mục phí thay đổi.

### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Hệ thống phải sinh cột số tiền theo từng Category của mục phí (BBA-84) có phát sinh trong dữ liệu của báo cáo. |
| FR-002 | Hệ thống phải hiển thị dòng tổng theo nhóm và cột tổng cho các cột số tiền. |
| FR-003 | Hệ thống phải dùng tên, ý nghĩa và nguồn cột theo danh mục cột dùng chung (mục 9.1) cho mọi báo cáo dùng bộ máy. |

### Functional Flow - Main (Luồng chính)

1\. HQ Finance mở một báo cáo tài chính dùng bộ máy (FR-001).

2\. Hệ thống đọc danh sách Category của mục phí đang cấu hình và các dòng phí phát sinh trong kỳ, trong phạm vi của người dùng (BR-001, BR-002).

3\. Hệ thống sinh cột cố định của báo cáo (mục 9.1), sau đó sinh một cột số tiền cho mỗi Category có phát sinh, theo thứ tự cấu hình của danh mục (FR-001, BR-003).

4\. Hệ thống cộng số tiền vào cột theo Category của mục phí trên dòng phí, rồi tính dòng tổng và cột tổng (FR-002, BR-004).

### Functional Flow - Alternative (Luồng thay thế)

1\. Danh mục Category thay đổi. HQ thêm hoặc ngưng một Category trong cấu hình (BBA-84). Lần chạy sau, hệ thống sinh cột theo danh mục mới. Dữ liệu đã phát sinh theo Category cũ vẫn hiển thị ở cột Category cũ (BR-003).

### Functional Flow - Exceptions (Luồng ngoại lệ)

1\. Không có dữ liệu. Không có dòng nào khớp bộ lọc và phạm vi. Hệ thống hiển thị báo cáo không có dòng và thông báo không có dữ liệu (VAL-001).

### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-001 | Cột theo loại phí lấy theo Category của mục phí (BBA-84, Phụ lục 8.1: Tuition, Registration, Deposit, Resource, Book, Insurance, Enrichment, Trial, Late fee, Ad-hoc). Danh mục Category là cấu hình, thêm hoặc bớt được. Danh sách cột trên Plane (School Fees, Meal, Transport, Deposit, Merchandise, Commission, Others/Adhoc, mỗi enrichment programme một cột) là cách hiện tại của Taidii; việc đối chiếu hai danh sách theo OQ-02. |
| BR-002 | Báo cáo chỉ sinh cột cho Category có phát sinh trong dữ liệu sau khi áp bộ lọc và phạm vi. |
| BR-003 | Thứ tự cột theo loại phí theo thứ tự trong cấu hình Category. Dòng phí giữ Category của phiên bản mục phí tại thời điểm lập chứng từ. |
| BR-004 | Số tiền trong cột theo loại phí là số tiền của dòng phí trên chứng từ. Số tiền trước hay sau chiết khấu, trợ cấp, GST theo định nghĩa cột ở mục 9.1 của từng báo cáo. |

### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | Không có dòng dữ liệu khớp bộ lọc và phạm vi. | Hiển thị báo cáo không có dòng và thông báo "Không có dữ liệu phù hợp với bộ lọc." Print và Export Summary vẫn xuất được tiêu đề và bộ lọc. |

### UI References (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-187: UI-US-001-01 - Không có màn hình riêng | Theo kế hoạch Sprint 6, BBA-187 không cần UI/UX. Bố cục hiển thị theo từng báo cáo cụ thể. |

### UI Components / Field Specification (Thành phần giao diện)

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Cột cố định | Cột bảng | — | Theo từng báo cáo | FR-003 | Lấy từ danh mục cột dùng chung (mục 9.1). |
| Cột theo loại phí | Cột số tiền, sinh động | — | Một cột cho mỗi Category có phát sinh | BR-001, BR-002, BR-003 | Tiêu đề cột là tên Category. |
| Dòng tổng / Cột tổng | Dòng, cột số tiền | — | Hiển thị | FR-002 | Cộng các cột số tiền theo nhóm và toàn báo cáo. |

### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-001 | Đọc Category, mã và tên mục phí, phiên bản mục phí trên dòng phí; số tiền dòng phí, chiết khấu, trợ cấp, GST, số tiền thực thu; chứng từ (hoá đơn, biên lai, credit note, tiền cọc) và trạng thái chứng từ. |

### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-001 | Danh mục có Tuition, Deposit, Enrichment. Trong kỳ chỉ có dòng phí Tuition và Deposit. | Chạy báo cáo cho kỳ đó. | Báo cáo có cột Tuition và Deposit, không có cột Enrichment. Dòng tổng và cột tổng đúng bằng tổng các dòng. | FR-001, FR-002, BR-001, BR-002, DATA-001 |
| AC-002 | HQ thêm Category mới và một hoá đơn trong kỳ có dòng phí thuộc Category đó. | Chạy lại báo cáo. | Báo cáo có thêm cột Category mới theo thứ tự cấu hình, số tiền đúng bằng dòng phí. | FR-001, FR-003, BR-003 |
| AC-003 | Không có chứng từ nào khớp bộ lọc. | Chạy báo cáo. | Báo cáo không có dòng và hiển thị "Không có dữ liệu phù hợp với bộ lọc." | VAL-001 |
| AC-004 | Một dòng phí có số tiền, chiết khấu và GST. | Chạy báo cáo có cột theo loại phí. | Số tiền trong cột theo loại phí đúng theo định nghĩa cột của báo cáo ở mục 9.1. | BR-004 |

## 6.2 BBA-187: US-002 - Lọc báo cáo và áp phạm vi centre / legal entity

### User Story

Là HQ Finance, tôi muốn lọc báo cáo theo trẻ, kỳ, loại học sinh, lớp và centre / Bill From, và chỉ thấy dữ liệu trong phạm vi được phân quyền, để đối soát đúng từng pháp nhân và centre.

### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-004 | Hệ thống phải cung cấp bộ lọc chung: tên / IC / mã trẻ, ngày hoặc kỳ, Student type (Enrolled / Withdrawn / All), lớp, centre / Bill From. |
| FR-005 | Hệ thống phải giới hạn dữ liệu báo cáo theo phạm vi centre / legal entity của người dùng. |
| FR-006 | Hệ thống phải hiển thị bộ lọc đang áp dụng trên báo cáo. |

### Functional Flow - Main (Luồng chính)

1\. HQ Finance mở báo cáo. Hệ thống áp phạm vi centre / legal entity của người dùng trước mọi bộ lọc (FR-005, BR-005).

2\. HQ Finance chọn ngày hoặc kỳ, rồi chọn thêm Student type, lớp, centre / Bill From hoặc nhập tên / IC / mã trẻ (FR-004, BR-006, BR-007).

3\. HQ Finance chạy báo cáo. Hệ thống trả các dòng khớp bộ lọc và hiển thị bộ lọc đang áp dụng (FR-006).

### Functional Flow - Alternative (Luồng thay thế)

1\. Lọc theo Bill From. HQ Finance chọn một legal entity. Hệ thống trả dữ liệu của các centre gán cho legal entity đó (BBA-83), trong phạm vi của người dùng (BR-005, BR-008).

### Functional Flow - Exceptions (Luồng ngoại lệ)

1\. Thiếu kỳ hoặc khoảng ngày sai. Hệ thống không chạy báo cáo và báo lỗi tại trường kỳ / ngày (VAL-002).

### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-005 | Phạm vi dữ liệu theo centre / legal entity được phân quyền, áp dụng trước bộ lọc. Người dùng không thấy dữ liệu ngoài phạm vi, kể cả khi chọn bộ lọc rộng hơn (GP-10: query tuân thủ ACL và team visibility). |
| BR-006 | Student type: Enrolled là trẻ đang học; Withdrawn là trẻ đã rút; All là cả hai. Trạng thái trẻ lấy từ Joining & Leaving; báo cáo chỉ đọc. |
| BR-007 | Tìm theo IC so khớp trên số đầy đủ. Báo cáo hiển thị IC đã che, chỉ hiện 4 ký tự cuối (BBA-512). |
| BR-008 | Bill From là legal entity xuất chứng từ. Chứng từ đã phát hành giữ legal entity tại thời điểm phát hành (BR-FEE-009); báo cáo lọc theo legal entity ghi trên chứng từ. |

### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-002 | Thiếu ngày / kỳ, hoặc ngày kết thúc trước ngày bắt đầu. | Không chạy báo cáo. Hiển thị lỗi dưới trường: "Chọn kỳ báo cáo." hoặc "Ngày kết thúc phải bằng hoặc sau ngày bắt đầu." |

### UI References (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-187: UI-US-002-01 - Bộ lọc chung | Không cần UI/UX ở Sprint 6. Taidii hiện có bộ lọc Bill From trên danh sách hoá đơn. |

### UI Components / Field Specification (Thành phần giao diện)

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Tên / IC / mã trẻ | Ô tìm kiếm | Không | Trống | BR-007 | Tìm theo tên, IC hoặc mã trẻ. IC hiển thị đã che. |
| Ngày hoặc kỳ | Khoảng ngày / chọn kỳ | Có | Theo từng báo cáo | VAL-002 | Kỳ hoặc ngày gom số liệu; cơ sở ngày theo US-003. |
| Student type | Chọn một | Không | All | BR-006 | Enrolled / Withdrawn / All. |
| Lớp | Chọn nhiều | Không | Tất cả | — | Lớp trong các centre đã chọn. |
| Centre / Bill From | Chọn nhiều | Không | Mọi centre / legal entity trong phạm vi | BR-005, BR-008 | Chỉ liệt kê centre / legal entity trong phạm vi người dùng. |
| Bộ lọc đang áp dụng | Nhãn | — | Hiển thị | FR-006 | Liệt kê các giá trị lọc đang dùng. |

### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-002 | Đọc tên, mã, IC (đầy đủ để so khớp, đã che để hiển thị), trạng thái ghi danh của trẻ; lớp; centre; legal entity của centre (BBA-83) và legal entity ghi trên chứng từ; phạm vi phân quyền của người dùng. |

### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-005 | Người dùng được phân quyền centre A, không có centre B. | Chạy báo cáo với Centre / Bill From để mặc định. | Báo cáo chỉ có dữ liệu centre A. Danh sách chọn không có centre B. | FR-005, BR-005 |
| AC-006 | Có trẻ Enrolled và trẻ Withdrawn có chứng từ trong kỳ. | Chọn lần lượt Enrolled, Withdrawn, All. | Kết quả lần lượt là trẻ đang học, trẻ đã rút, cả hai. Bộ lọc đang áp dụng hiện đúng giá trị. | FR-004, FR-006, BR-006 |
| AC-007 | Trẻ có IC S1234567D. | Tìm theo IC đầy đủ. | Báo cáo trả đúng trẻ, cột IC hiện •••567D theo quy tắc che 4 ký tự cuối. | BR-007, DATA-002 |
| AC-008 | Centre A chuyển từ legal entity X sang Y. Hoá đơn tháng trước phát hành dưới X. | Lọc Bill From = X cho tháng trước. | Báo cáo có hoá đơn tháng trước của centre A. | BR-008 |
| AC-009 | Chưa chọn kỳ. | Chạy báo cáo. | Báo cáo không chạy và hiển thị "Chọn kỳ báo cáo." | VAL-002 |

## 6.3 BBA-187: US-003 - Đổi cơ sở tính bằng Apply New Logic

### User Story

Là HQ Finance, tôi muốn chọn cơ sở ngày để gom số liệu vào kỳ báo cáo, để đối chiếu báo cáo theo cách Finance đang dùng.

### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-007 | Hệ thống phải cung cấp tuỳ chọn Apply New Logic trên các báo cáo dùng bộ máy. |
| FR-008 | Hệ thống phải tính lại báo cáo theo cơ sở ngày tương ứng khi bật hoặc tắt Apply New Logic, và hiển thị cơ sở đang dùng. |

### Functional Flow - Main (Luồng chính)

1\. HQ Finance mở báo cáo. Apply New Logic ở trạng thái mặc định theo OQ-01 (FR-007).

2\. HQ Finance bật hoặc tắt Apply New Logic, rồi chạy báo cáo (FR-008).

3\. Hệ thống gom chứng từ vào kỳ theo cơ sở ngày tương ứng (BR-009), tính lại các cột số tiền và hiển thị cơ sở đang dùng cạnh bộ lọc (FR-008, BR-010).

### Functional Flow - Alternative (Luồng thay thế)

1\. Báo cáo không áp dụng Apply New Logic. Báo cáo cụ thể không dùng tuỳ chọn này thì không hiển thị tuỳ chọn (BR-010).

### Functional Flow - Exceptions (Luồng ngoại lệ)

Không có.

### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-009 | Apply New Logic đổi cơ sở tính. Plane nêu ví dụ: theo kỳ hoá đơn (invoice period) so với theo ngày hoá đơn / ngày thanh toán (invoice date / payment date). Danh sách hoá đơn Taidii hiện có ba cách lọc: Filter by Invoice for, Filter by Invoice Date, Filter by Payment Date. Quy tắc chính xác chờ BBA xác nhận (OQ-01). |
| BR-010 | Mỗi báo cáo cụ thể khai báo có dùng Apply New Logic hay không và cơ sở ngày khi bật / tắt. Báo cáo hiển thị và xuất kèm cơ sở đang dùng. |

### Validation Rules (Quy tắc kiểm tra)

Không có.

### UI References (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-187: UI-US-003-01 - Tuỳ chọn Apply New Logic | Không cần UI/UX ở Sprint 6. |

### UI Components / Field Specification (Thành phần giao diện)

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Apply New Logic | Công tắc | Không | Theo OQ-01 | BR-009, BR-010 | Đổi cơ sở ngày gom số liệu. Ẩn với báo cáo không dùng. |
| Cơ sở đang dùng | Nhãn | — | Hiển thị | FR-008 | Ghi cơ sở ngày đang áp dụng. |

### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-003 | Đọc kỳ hoá đơn (Invoice for), ngày hoá đơn, ngày thanh toán / ngày biên lai, ngày void của chứng từ để gom theo cơ sở đã chọn. |

### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-010 | Hoá đơn kỳ tháng 1 lập ngày 24/12, thanh toán ngày 05/01. Báo cáo dùng Apply New Logic. | Chạy báo cáo tháng 12 khi bật, rồi khi tắt Apply New Logic. | Hoá đơn nằm ở kỳ theo cơ sở ngày đã chốt ở OQ-01 cho từng trạng thái. Nhãn cơ sở đang dùng hiện đúng. | FR-007, FR-008, BR-009, DATA-003 |
| AC-011 | Báo cáo cụ thể khai báo không dùng Apply New Logic. | Mở báo cáo. | Báo cáo không hiển thị công tắc Apply New Logic. | BR-010 |

## 6.4 BBA-187: US-004 - Print và Export Summary

### User Story

Là HQ Finance, tôi muốn in và xuất báo cáo đang xem kèm bộ lọc, để lưu và gửi số liệu đối soát.

### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-009 | Hệ thống phải cung cấp Print và Export Summary trên mọi báo cáo dùng bộ máy. |
| FR-010 | Hệ thống phải xuất đúng dữ liệu, cột theo loại phí, dòng tổng, bộ lọc và cơ sở tính đang áp dụng. |

### Functional Flow - Main (Luồng chính)

1\. HQ Finance chạy báo cáo với bộ lọc mong muốn (FR-009).

2\. HQ Finance chọn Export Summary. Hệ thống xuất file Excel gồm tiêu đề báo cáo, bộ lọc, cơ sở tính, các cột và dòng tổng như trên màn hình (FR-010, BR-011, BR-012).

3\. HQ Finance chọn Print. Hệ thống tạo bản in của báo cáo đang xem với cùng nội dung (FR-010, BR-011).

### Functional Flow - Alternative (Luồng thay thế)

1\. Xuất CSV. Mọi danh sách trong module xuất được Excel hoặc CSV kèm bộ lọc đang áp dụng (SRS Fees & Payments mục 7). HQ Finance chọn CSV; hệ thống xuất dữ liệu dạng bảng không định dạng (BR-011).

2\. Báo cáo lớn. Báo cáo và file xuất lớn chạy nền; hệ thống báo người dùng khi file sẵn sàng (SRS General, Performance) (BR-011).

### Functional Flow - Exceptions (Luồng ngoại lệ)

1\. Báo cáo chưa chạy hoặc bộ lọc đã đổi sau lần chạy. Hệ thống chạy lại báo cáo với bộ lọc hiện tại trước khi xuất (VAL-003).

### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-011 | Nội dung xuất và in khớp với báo cáo theo bộ lọc, phạm vi và cơ sở tính đang áp dụng. Định dạng xuất theo nền tảng report engine (GP-10: Excel / CSV / PDF). |
| BR-012 | Print và Export Summary cần quyền Export của khu vực báo cáo (SRS General: quyền View, Create, Edit, Delete, Approve, Export, Configure theo khu vực). File xuất ghi tên báo cáo, bộ lọc và cơ sở tính; không chứa trường người dùng không được xem (BR-GEN-012); IC đã che theo BR-007. |

### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-003 | Bộ lọc đã thay đổi so với lần chạy gần nhất. | Chạy lại báo cáo với bộ lọc hiện tại, rồi mới xuất hoặc in. |

### UI References (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-187: UI-US-004-01 - Print / Export Summary | Không cần UI/UX ở Sprint 6. Taidii hiện có Export Summary và Export Invoice trên danh sách hoá đơn. |

### UI Components / Field Specification (Thành phần giao diện)

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Export Summary | Nút | — | Hiện với người có quyền Export; bật khi báo cáo có bộ lọc hợp lệ | VAL-003, BR-012 | Xuất Excel; chọn CSV theo BR-011. |
| Print | Nút | — | Hiện với người có quyền Export; bật khi báo cáo có bộ lọc hợp lệ | VAL-003, BR-012 | Tạo bản in báo cáo đang xem. |

### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-004 | Ghi log mỗi lần xuất / in: báo cáo, người dùng, thời điểm, bộ lọc, cơ sở tính, định dạng (SRS General: truy cập dữ liệu bảo vệ và việc xuất file được ghi log). |

### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-012 | Người dùng có quyền Export. Báo cáo đang lọc Bill From = X, Student type = Enrolled, bật Apply New Logic. | Chọn Export Summary. | File Excel có tiêu đề, bộ lọc, cơ sở tính, cột theo loại phí và dòng tổng khớp màn hình; IC đã che. | FR-009, FR-010, BR-011, BR-012 |
| AC-016 | Người dùng không có quyền Export của khu vực báo cáo. | Mở báo cáo. | Nút Print và Export Summary không hiển thị. | BR-012 |
| AC-013 | Báo cáo đã chạy. | Chọn Print. | Bản in có cùng nội dung và bộ lọc với màn hình. | FR-009, BR-011 |
| AC-014 | Người dùng đổi kỳ sau khi chạy báo cáo nhưng chưa chạy lại. | Chọn Export Summary. | Hệ thống chạy lại theo kỳ mới rồi xuất; file chứa dữ liệu kỳ mới. | VAL-003 |
| AC-015 | Người dùng vừa xuất một báo cáo. | Xem nhật ký xuất. | Có bản ghi báo cáo, người dùng, thời điểm, bộ lọc, cơ sở tính và định dạng. | DATA-004 |

# 7. Câu hỏi mở

| Mã câu hỏi | Cần quyết định |
|---|---|
| OQ-01 | Apply New Logic đổi cơ sở tính chính xác thế nào: theo kỳ hoá đơn (Invoice for), ngày hoá đơn hay ngày thanh toán? Áp cho báo cáo nào, mặc định bật hay tắt? Hiện tài liệu chỉ có ví dụ trên Plane và ba cách lọc trên danh sách hoá đơn Taidii; chưa có nguồn nào mô tả tuỳ chọn này. |
| OQ-02 | Cột theo loại phí lấy theo Category của mục phí (BBA-84: Tuition, Registration, Deposit, Resource, Book, Insurance, Enrichment, Trial, Late fee, Ad-hoc) hay theo danh sách trên Plane (School Fees, Meal, Transport, Deposit, Merchandise, Commission, Others/Adhoc)? "Mỗi enrichment programme một cột" có nghĩa là tách cột theo từng mục phí Enrichment? Hiện tài liệu dùng Category của BBA-84. |
| OQ-03 | Centre Director / Centre Admin xem được báo cáo tài chính nào? SRS mục 7 ghi HQ Finance cho phần lớn báo cáo, Centre Director cho Outstanding list, Centre Admin cho GSII reconciliation results. |
| OQ-04 | BBA cung cấp file mẫu hoặc ảnh màn hình các báo cáo Taidii đang dùng (Transaction report theo created / transaction / void date, Payment mode, Trade Debtor, Deposit balance, Credit note, Advance payment) để chốt cột ở mục 9.1. Biên bản khảo sát 13–14/7 cũng đề nghị BBA gửi Finance Report Catalogue hiện tại. |
| OQ-05 | Print và Export Summary dùng nền tảng GP-10 (Excel / CSV / PDF, đã xong) hay chờ GP-15 (BBA-47, đang làm)? Export Summary xuất Excel là mặc định? |

# 8. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRS này |
|---|---|
| Category | Nhóm phân loại mục phí, cấu hình được (BBA-84). Mỗi Category sinh một cột số tiền trong báo cáo. |
| Bill From | Legal entity xuất chứng từ và nhận tiền (BBA-83). |
| Legal entity | Pháp nhân xuất hoá đơn, thuộc một country, được gán cho một hoặc nhiều centre (BBA-83). |
| Student type | Lọc trẻ theo trạng thái ghi danh: Enrolled, Withdrawn, All. |
| Apply New Logic | Tuỳ chọn đổi cơ sở ngày gom số liệu vào kỳ báo cáo (OQ-01). |
| Export Summary | Xuất báo cáo đang xem kèm bộ lọc và dòng tổng. |
| CDA / non-CDA | Phân loại tiền cọc / khoản thu theo nguồn thanh toán CDA (Singapore) trong báo cáo Deposit balance. |

# 9. Phụ lục

## 9.1 Danh mục cột dùng chung

Các cột dưới đây xuất hiện trong mô tả các báo cáo trên Plane và SRS Fees & Payments. Báo cáo cụ thể chọn cột cần dùng. Cột chưa có nguồn xác định ghi theo OQ-04.

| Cột | Ý nghĩa | Nguồn dữ liệu | Dùng ở |
|---|---|---|---|
| Child name, Child ID | Tên và mã trẻ | Hồ sơ trẻ | Mọi báo cáo theo trẻ |
| IC | Số giấy tờ của trẻ, đã che 4 ký tự cuối | Hồ sơ trẻ (BBA-512) | BBA-297, BBA-325 |
| Centre, Class | Centre và lớp của trẻ | Hồ sơ trẻ / ghi danh | Mọi báo cáo theo trẻ |
| Bill From (Legal entity) | Pháp nhân trên chứng từ | Chứng từ (BBA-83, BR-FEE-009) | BBA-313, BBA-326 |
| Enrolment status | Trạng thái ghi danh | Joining & Leaving | BBA-294, BBA-313, BBA-316 |
| Nationality / Citizenship | Quốc tịch / quyền công dân | Hồ sơ trẻ | BBA-294, BBA-325 |
| Invoice no, Invoice date, Invoice for | Số, ngày và kỳ hoá đơn | Hoá đơn | Transactions, BBA-311 |
| Receipt no, Payment date, Payment mode | Số biên lai, ngày và phương thức thanh toán | Biên lai | BBA-244, BBA-294 |
| Void date | Ngày void chứng từ | Chứng từ | Transactions, BBA-311 |
| Fee-type columns | Số tiền theo Category | Dòng phí (US-001) | Báo cáo có cột theo loại phí |
| Amount, GST, Total | Số tiền, thuế GST, tổng | Chứng từ | BBA-311, BBA-315 |
| CN no, Type, Balance, Status | Số, loại, số dư, trạng thái credit note | Credit note | BBA-315 |
| AP no, Remaining balance | Số advance payment, số dư còn lại | Advance payment | BBA-311 |
| Deposit no, Offsets, Refunds, Remaining balance | Tiền cọc và biến động | Tiền cọc | BBA-313, BBA-314 |
| Outstanding, Credit-note balance, Overpayment, Advance payment, Deposit, Total balance | Vị thế số dư của trẻ tại ngày | Sổ số dư (BBA-178) | BBA-316 |

## 9.2 Báo cáo dùng bộ máy (Sprint 7–10)

| Item | Báo cáo | Nội dung theo Plane |
|---|---|---|
| BBA-244 | Payment Mode | Thu theo phương thức (Cash, Cheque, GIRO Non-CDA, GIRO CDA, PayNow, Card/gateway, Bank transfer, Others): số biên lai và số tiền theo ngày / kỳ và centre. |
| BBA-294 | Deposit report (nationality) | Tiền cọc thu trong kỳ kèm quốc tịch, số tiền, biên lai, trạng thái ghi danh. |
| BBA-297 | Giro Listing | Trẻ dùng GIRO / CDA với thông tin mandate và số tiền khấu trừ của tháng batch. |
| BBA-300 | GSIIA/B Report | Đối chiếu file GSII A / B với trợ cấp trong hệ thống theo trẻ và tháng. |
| BBA-311 | Advance Payment Report | Advance payment theo trẻ: số, ngày, loại, số tiền, GST, áp vào hoá đơn, số dư, trạng thái, ngày void. |
| BBA-312 | Overpayment Balance | Trẻ có tiền trả thừa: biên lai nguồn, số tiền, sử dụng, hoàn tiền, số dư. |
| BBA-313 | Deposit Balance | Tiền cọc giữ theo trẻ tại ngày, tổng theo centre / legal entity. |
| BBA-314 | Deposit | Biến động tiền cọc trong kỳ: thu, bù trừ, hoàn, void. |
| BBA-315 | Credit Note | Credit note phát hành trong kỳ, tổng theo loại và centre. |
| BBA-316 | Student Balance Report | Vị thế số dư theo trẻ tại ngày, khớp màn Balance Detail. |
| BBA-325 | ECDA | Danh sách claim trợ cấp ECDA hằng tháng theo mẫu ECDA / CMS. |
| BBA-326 | Accountant | Tổng hợp cuối tháng theo legal entity (Bill From) để hạch toán NetSuite. |
| BBA-327 | Subsidy quarterly report | Trợ cấp theo quý theo mẫu cơ quan quản lý. |
