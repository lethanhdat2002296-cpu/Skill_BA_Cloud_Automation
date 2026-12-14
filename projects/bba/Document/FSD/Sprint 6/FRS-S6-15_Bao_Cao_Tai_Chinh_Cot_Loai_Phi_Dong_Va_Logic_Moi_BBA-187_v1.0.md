**[FRS-S6-15] Báo cáo tài chính với cột loại phí động và tùy chọn logic mới**

Dự án: Busy Bees Asia SMS     Module: Reporting & Dashboard › Finance reports
Tính năng: BBA-187 · 5.4.1.01 Finance report engine: dynamic fee-type columns & 'Apply New Logic' toggle

Mã tài liệu: FRS-S6-15_BBA-187_Bao_Cao_Tai_Chinh
Phiên bản: 1.0     Trạng thái: Chờ xác nhận     Ngày: 18/12/2026

Người soạn: Business Analysis     Người duyệt: Hai Nguyen     Xác nhận: BBA

# 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 1.0 | 18/12/2026 | Business Analysis | Tạo tài liệu. | Chờ xác nhận |

# 2. Mục tiêu và bối cảnh

Finance dùng nhiều báo cáo tài chính để đối soát và chốt sổ cuối tháng: Deposit balance, Trade debtors, Transactions, Payment mode, Advance payments, Credit notes và các danh sách vận hành. BBA-187 là bộ máy dùng chung phía sau các báo cáo này. ==Mỗi dòng báo cáo là một trẻ; báo cáo liên quan tới danh mục phí nào thì hiển thị các mục phí của danh mục đó.== Bộ máy cung cấp bộ lọc chung, tùy chọn Apply New Logic để đổi cơ sở tính ==(khai báo trên hệ thống)==, Print và Export Summary trên mọi báo cáo, và giới hạn dữ liệu theo centre / legal entity.

Tài liệu này xác định ý nghĩa và nguồn dữ liệu của ==thông tin chung trên báo cáo==, cách lọc và cách tính, để các báo cáo tài chính dùng lại. Theo kế hoạch Sprint 6, tài liệu dùng đặc tả nguồn và dữ liệu mẫu, không chờ dữ liệu thực tế, và không có thiết kế UI/UX riêng.

# 3. Phạm vi

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| ==Thông tin trẻ trên mỗi dòng báo cáo và cột mục phí theo danh mục phí (BBA-84).== Bộ lọc chung: ==IC==, ngày hoặc kỳ, Student type (Enrolled / Withdrawn / All), lớp, centre / Bill From. Phạm vi dữ liệu theo centre / legal entity của người dùng. Tùy chọn Apply New Logic đổi cơ sở tính ==và nơi khai báo trên hệ thống==. Print và Export Summary. | Bố cục, cột riêng và cách tính riêng của từng báo cáo cụ thể. Cấu hình mục phí và giá (BBA-84). Cấu hình legal entity và gán centre (BBA-83). Đóng sổ cuối tháng. Dashboard, biểu đồ và gửi báo cáo theo lịch. |

## Các item liên quan

| Mã item / Tính năng | Tên yêu cầu | Liên quan tới BBA-187 |
|---|---|---|
| BBA-84 · 3.6.8.01 | Payment item – create / edit | Cung cấp ==danh mục phí (Category) và các mục phí thuộc từng danh mục==. Cột mục phí trên báo cáo lấy từ đây. |
| BBA-83 · 3.6.7.04 | Billing company assignment | Cung cấp Legal Entity của centre và của trẻ. Bộ lọc Bill From và phạm vi legal entity dùng dữ liệu này. |

# 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| HQ Finance | Báo cáo tài chính trong phạm vi centre / legal entity được phân quyền. | Chạy báo cáo, lọc, bật / tắt Apply New Logic, Print, Export Summary. ==Khai báo Apply New Logic khi được cấp quyền cài đặt Fees (SRS Administration).== Phạm vi xem theo OQ-03. |
| Centre Director, Centre Admin | Báo cáo được giao cho vai trò (vd. Outstanding list, GSII reconciliation results theo SRS mục 7). | Chạy và xuất báo cáo được giao trong centre của mình. |
| Hệ thống | Dữ liệu hoá đơn, biên lai, credit note, tiền cọc, trẻ, centre, legal entity. | ==Hiển thị thông tin trẻ và cột mục phí==, áp bộ lọc và phạm vi, tính theo cơ sở đã khai báo, xuất file. |

# 5. Tổng quan và phân rã tính năng

| **Module** | **Tính năng** | **Mô tả** | **User Story** |
|---|---|---|---|
| **Finance reports** | ==Xem thông tin trẻ và cột mục phí theo danh mục== | ==Mỗi dòng là một trẻ; cột mục phí theo danh mục phí của báo cáo.== | US-001 · BBA-187 |
| **Finance reports** | Lọc báo cáo và áp phạm vi | Bộ lọc chung và giới hạn dữ liệu theo centre / legal entity. | US-002 · BBA-187 |
| **Finance reports** | ==Khai báo và dùng Apply New Logic== | ==Khai báo cơ sở ngày trên hệ thống; bật / tắt khi chạy báo cáo.== | US-003 · BBA-187 |
| **Finance reports** | Print và Export Summary | In và xuất báo cáo đang xem theo bộ lọc đang áp dụng. | US-004 · BBA-187 |

# 6. Yêu cầu chức năng theo User Story

## 6.1 BBA-187: US-001 - ==Xem thông tin trẻ và cột mục phí theo danh mục==

### User Story

==Là HQ Finance, tôi muốn mỗi dòng báo cáo cho biết trẻ nào, học ở đâu và đã phát sinh những mục phí nào của danh mục phí mà báo cáo đang xem, để đối soát số tiền theo từng mục phí của từng trẻ.==

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | ==Hệ thống phải hiển thị mỗi dòng báo cáo là một trẻ, với thông tin trẻ: Centre, Tên trẻ, Mã trẻ, Lớp.== |
| FR-002 | ==Hệ thống phải sinh một cột cho mỗi mục phí thuộc danh mục phí (Category) của báo cáo có phát sinh trong kỳ, và hiển thị trong ô số tiền của mục phí đó trên chứng từ của trẻ.== |
| FR-003 | ==Hệ thống phải hiển thị số tiền mục phí theo định nghĩa cột của báo cáo (BR-004); khoản giảm giá của trẻ thể hiện theo định nghĩa đó.== |

### Functional Flow - Main

==1\. HQ Finance mở một báo cáo tài chính. Báo cáo gắn với một hoặc nhiều danh mục phí (FR-002, BR-001).==

==2\. Hệ thống lấy các trẻ có chứng từ trong kỳ, trong phạm vi của người dùng, và hiển thị mỗi trẻ một dòng với Centre, Tên trẻ, Mã trẻ, Lớp (FR-001).==

==3\. Hệ thống sinh một cột cho mỗi mục phí thuộc danh mục của báo cáo có phát sinh trong kỳ (FR-002, BR-002).==

==4\. Với mỗi trẻ, hệ thống điền số tiền của từng mục phí trẻ đã phát sinh theo định nghĩa cột của báo cáo; mục phí trẻ không phát sinh để trống (FR-003, BR-004).==

### Functional Flow - Alternative

==1\. Danh mục phí có thêm mục phí mới. HQ thêm mục phí vào danh mục trong cấu hình (BBA-84). Lần chạy sau, nếu mục phí mới có phát sinh trong kỳ, báo cáo có thêm cột cho mục phí đó (BR-002).==

### Functional Flow - Exceptions

1\. Không có dữ liệu. Không có dòng nào khớp bộ lọc và phạm vi. Hệ thống hiển thị báo cáo không có dòng và thông báo không có dữ liệu (VAL-001).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-001 | ==Danh mục phí (Category) phân loại mục phí; danh sách danh mục là cấu hình, thêm hoặc bớt được (BBA-84). Mỗi mục phí thuộc một danh mục. Báo cáo liên quan tới danh mục nào thì chỉ hiển thị mục phí của danh mục đó.== |
| BR-002 | ==Báo cáo chỉ sinh cột cho mục phí có phát sinh trong dữ liệu sau khi áp bộ lọc và phạm vi. Ví dụ: danh mục A có mục phí a, b, c, d, e; trong kỳ trẻ chỉ phát sinh a, b, c, d thì báo cáo có cột a, b, c, d.== |
| BR-003 | ==Khi mục phí đã có dữ liệu liên kết thì không đổi được danh mục (BBA-84, BR-004). Chứng từ đã lập luôn hiển thị dưới danh mục ban đầu của mục phí.== |
| BR-004 | Số tiền trong cột ==mục phí== là số tiền của dòng phí trên chứng từ. Số tiền trước hay sau chiết khấu, trợ cấp, GST theo định nghĩa cột của từng báo cáo. |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | Không có dòng dữ liệu khớp bộ lọc và phạm vi. | Hiển thị báo cáo không có dòng và thông báo "Không có dữ liệu phù hợp với bộ lọc." Print và Export Summary vẫn xuất được tiêu đề và bộ lọc. |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-187: UI-US-001-01 - Không có màn hình riêng | Theo kế hoạch Sprint 6, BBA-187 không cần UI/UX. Bố cục hiển thị theo từng báo cáo cụ thể. |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| ==Thông tin trẻ== | ==Cột bảng== | — | ==Centre, Tên trẻ, Mã trẻ, Lớp== | ==FR-001== | ==Lấy từ hồ sơ trẻ. Cùng nhóm cột có trên báo cáo mẫu Taidii (mục 9.1).== |
| ==Cột mục phí== | ==Cột số tiền, sinh động== | — | ==Một cột cho mỗi mục phí có phát sinh== | ==BR-001, BR-002== | ==Tiêu đề cột là tên mục phí; ô là số tiền của trẻ theo BR-004.== |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-001 | ==Đọc thông tin trẻ (Centre, Tên trẻ, Mã trẻ, Lớp); danh mục phí, mã và tên mục phí trên dòng phí; số tiền dòng phí, chiết khấu, trợ cấp, GST, số tiền thực thu; chứng từ (hoá đơn, biên lai, credit note, tiền cọc) và trạng thái chứng từ.== |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-001 | ==Ethan học Centre A, lớp K1, phát sinh mục phí a và b thuộc danh mục A trong kỳ.== | ==Chạy báo cáo danh mục A cho kỳ đó.== | ==Dòng của Ethan có Centre A, Tên, Mã trẻ, Lớp K1 và số tiền ở cột a, cột b.== | ==FR-001, FR-002, DATA-001== |
| AC-002 | ==Danh mục A có mục phí a, b, c, d, e; trong kỳ chỉ phát sinh a, b, c, d. Danh mục B có mục phí f, g.== | ==Chạy báo cáo danh mục A.== | ==Báo cáo có cột a, b, c, d; không có cột e, f, g.== | ==BR-001, BR-002== |
| AC-003 | Không có chứng từ nào khớp bộ lọc. | Chạy báo cáo. | Báo cáo không có dòng và hiển thị "Không có dữ liệu phù hợp với bộ lọc." | VAL-001 |
| AC-004 | ==Mục phí a giá 1,000; Ethan được giảm 100. Báo cáo định nghĩa cột mục phí là số tiền sau chiết khấu.== | ==Chạy báo cáo.== | ==Ô cột a của Ethan là 900.== | ==FR-003, BR-004== |
| AC-019 | ==Mục phí a đã có trên hoá đơn tháng trước.== | ==HQ thử đổi danh mục của mục phí a.== | ==Không đổi được danh mục; báo cáo tháng trước vẫn hiển thị a dưới danh mục A.== | ==BR-003== |

## 6.2 BBA-187: US-002 - Lọc báo cáo và áp phạm vi centre / legal entity

### User Story

Là HQ Finance, tôi muốn lọc báo cáo theo ==IC==, kỳ, loại học sinh, lớp và centre / Bill From, và chỉ thấy dữ liệu trong phạm vi được phân quyền, để đối soát đúng từng pháp nhân và centre.

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-004 | Hệ thống phải cung cấp bộ lọc chung: ==IC==, ngày hoặc kỳ, Student type (Enrolled / Withdrawn / All), lớp, centre / Bill From. |
| FR-005 | Hệ thống phải giới hạn dữ liệu báo cáo theo phạm vi centre / legal entity của người dùng. |
| FR-006 | Hệ thống phải hiển thị bộ lọc đang áp dụng trên báo cáo. |

### Functional Flow - Main

1\. HQ Finance mở báo cáo. Hệ thống áp phạm vi centre / legal entity của người dùng trước mọi bộ lọc (FR-005, BR-005).

2\. HQ Finance chọn ngày hoặc kỳ, rồi chọn thêm Student type, lớp, centre / Bill From hoặc nhập ==IC== (FR-004, BR-006, ==BR-007==).

3\. HQ Finance chạy báo cáo. Hệ thống trả các dòng khớp bộ lọc và hiển thị bộ lọc đang áp dụng (FR-006).

### Functional Flow - Alternative

1\. Lọc theo Bill From. HQ Finance chọn một legal entity. Hệ thống trả ==chứng từ có legal entity đó, trong phạm vi của người dùng (BR-005, BR-007, BR-008).==

### Functional Flow - Exceptions

1\. Thiếu kỳ hoặc khoảng ngày sai. Hệ thống không chạy báo cáo và báo lỗi tại trường kỳ / ngày (VAL-002).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-005 | Phạm vi dữ liệu theo centre / legal entity được phân quyền, áp dụng trước bộ lọc. Người dùng không thấy dữ liệu ngoài phạm vi, kể cả khi chọn bộ lọc rộng hơn. |
| BR-006 | Student type: Enrolled là trẻ đang học; Withdrawn là trẻ đã rút; All là cả hai. Trạng thái trẻ lấy từ Joining & Leaving; báo cáo chỉ đọc. |
| BR-007 | ==Legal entity là pháp nhân xuất hoá đơn và được ủy quyền nhận tiền. Thông tin lấy từ danh sách Legal entity (BBA-83): tên, quốc gia, số đăng ký (UEN), mã thuế, mã NetSuite. Mỗi legal entity thuộc một quốc gia và được gán cho một hoặc nhiều centre; mỗi centre có một legal entity hiện hành; legal entity của trẻ lấy theo centre xuất hoá đơn (BBA-83).== |
| BR-008 | ==Bill From là legal entity ghi trên chứng từ. Hoá đơn đã phát hành giữ thông tin legal entity tại thời điểm phát hành; đổi legal entity của centre chỉ áp cho chứng từ tạo sau đó (BBA-83). Lọc Bill From theo legal entity ghi trên chứng từ, không theo legal entity hiện hành của centre.== |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-002 | Thiếu ngày / kỳ, hoặc ngày kết thúc trước ngày bắt đầu. | Không chạy báo cáo. Hiển thị lỗi dưới trường: "Chọn kỳ báo cáo." hoặc "Ngày kết thúc phải bằng hoặc sau ngày bắt đầu." |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-002 | ==Đọc IC, trạng thái ghi danh của trẻ; lớp; centre; legal entity hiện hành của centre và legal entity ghi trên chứng từ (BBA-83); phạm vi phân quyền của người dùng.== |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-005 | Người dùng được phân quyền centre A, không có centre B. | Chạy báo cáo với Centre / Bill From để mặc định. | Báo cáo chỉ có dữ liệu centre A. Danh sách chọn không có centre B. | FR-005, BR-005 |
| AC-006 | Có trẻ Enrolled và trẻ Withdrawn có chứng từ trong kỳ. | Chọn lần lượt Enrolled, Withdrawn, All. | Kết quả lần lượt là trẻ đang học, trẻ đã rút, cả hai. Bộ lọc đang áp dụng hiện đúng giá trị. | FR-004, FR-006, BR-006 |
| AC-007 | ==Legal entity X được gán cho centre A và B.== | ==Lọc Bill From = X.== | ==Báo cáo có chứng từ của centre A và B ghi legal entity X, trong phạm vi người dùng.== | ==FR-004, BR-007, DATA-002== |
| AC-008 | Centre A chuyển từ legal entity X sang Y. Hoá đơn tháng trước phát hành dưới X. | Lọc Bill From = X cho tháng trước. | Báo cáo có hoá đơn tháng trước của centre A. | BR-008 |
| AC-009 | Chưa chọn kỳ. | Chạy báo cáo. | Báo cáo không chạy và hiển thị "Chọn kỳ báo cáo." | VAL-002 |

## 6.3 BBA-187: US-003 - ==Khai báo và dùng Apply New Logic==

### User Story

==Là HQ Finance, tôi muốn khai báo trên hệ thống báo cáo nào dùng Apply New Logic và mỗi trạng thái bật / tắt tính theo ngày nào, rồi bật / tắt khi chạy báo cáo, để đổi cơ sở tính mà không phải nhờ đội phát triển.==

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-007 | ==Hệ thống phải cho người có quyền khai báo Apply New Logic trong Administration › Settings (nhóm Fees): báo cáo áp dụng, cơ sở ngày khi tắt, cơ sở ngày khi bật, trạng thái mặc định.== |
| FR-008 | ==Hệ thống phải hiển thị công tắc Apply New Logic trên báo cáo đã khai báo, tính lại báo cáo theo cơ sở ngày đã khai báo khi bật / tắt và hiển thị cơ sở đang dùng.== |

### Functional Flow - Main

==Khai báo trên hệ thống==

==1\. HQ Finance được cấp quyền cài đặt Fees mở Administration › Settings › Fees › Apply New Logic (FR-007, BR-010).==

==2\. HQ Finance chọn báo cáo, chọn cơ sở ngày khi tắt, cơ sở ngày khi bật và trạng thái mặc định (FR-007, BR-009).==

==3\. Hệ thống kiểm tra giá trị, hiển thị tác động và lưu; thay đổi ghi lịch sử (BR-010, VAL-004).==

==Dùng khi chạy báo cáo==

==4\. HQ Finance mở báo cáo đã khai báo. Công tắc Apply New Logic hiển thị theo trạng thái mặc định (FR-008).==

==5\. HQ Finance bật hoặc tắt rồi chạy báo cáo. Hệ thống gom chứng từ vào kỳ theo cơ sở ngày đã khai báo và hiển thị cơ sở đang dùng cạnh bộ lọc (FR-008, BR-009).==

### Functional Flow - Alternative

==1\. Báo cáo chưa khai báo. Báo cáo không hiển thị công tắc Apply New Logic (BR-010).==

==2\. Phương án tham khảo: không khai báo trên hệ thống. Nếu BBA không dùng màn khai báo, khách gửi yêu cầu đổi cơ sở tính cho DOTB; đội phát triển cập nhật định nghĩa báo cáo; người dùng chỉ bật / tắt trên báo cáo. Chọn phương án theo OQ-01.==

### Functional Flow - Exceptions

==1\. Khai báo không hợp lệ. Cơ sở ngày khi bật trùng cơ sở ngày khi tắt, hoặc thiếu trường bắt buộc. Hệ thống không lưu và báo lỗi (VAL-004).==

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-009 | Apply New Logic đổi cơ sở tính ==(Plane BBA-187). Cơ sở ngày chọn trong các ngày có trên chứng từ: kỳ hoá đơn (Invoice for), ngày hoá đơn (Invoice date), ngày thanh toán (Date of Payment). Các ngày này có trên danh sách hoá đơn và báo cáo Payment mode của Taidii (mục 9.1).== |
| BR-010 | ==Khai báo Apply New Logic là một cài đặt, lưu tại Settings, nơi duy nhất lưu cấu hình (BR-ADM-035). Mỗi thay đổi được kiểm tra, hiển thị tác động trước khi lưu và ghi lịch sử giá trị cũ, giá trị mới, người dùng, thời điểm (BR-ADM-037). HQ Finance sửa cài đặt Fees khi được cấp quyền (SRS Administration).== |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-004 | ==Thiếu báo cáo, cơ sở ngày khi tắt, cơ sở ngày khi bật hoặc trạng thái mặc định; cơ sở ngày khi bật trùng khi tắt.== | ==Không lưu. Hiển thị lỗi dưới trường cần sửa.== |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-187: UI-US-003-01 - ==Settings › Fees › Apply New Logic== | Không cần UI/UX ở Sprint 6. |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| ==Báo cáo== | ==Chọn một== | ==Có== | — | ==VAL-004== | ==Báo cáo tài chính áp dụng Apply New Logic.== |
| ==Cơ sở ngày khi tắt== | ==Chọn một== | ==Có== | — | ==VAL-004, BR-009== | ==Invoice for, Invoice date, Date of Payment.== |
| ==Cơ sở ngày khi bật== | ==Chọn một== | ==Có== | — | ==VAL-004, BR-009== | ==Như trên; khác cơ sở khi tắt.== |
| ==Trạng thái mặc định== | ==Bật / Tắt== | ==Có== | — | ==VAL-004== | ==Trạng thái công tắc khi mở báo cáo.== |
| Apply New Logic | Công tắc | Không | ==Theo khai báo== | ==BR-010== | ==Trên báo cáo đã khai báo; ẩn với báo cáo chưa khai báo.== |
| Cơ sở đang dùng | Nhãn | — | Hiển thị | FR-008 | Ghi cơ sở ngày đang áp dụng. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-003 | ==Lưu khai báo: báo cáo, cơ sở ngày khi tắt, cơ sở ngày khi bật, trạng thái mặc định, lịch sử thay đổi. Đọc kỳ hoá đơn, ngày hoá đơn, ngày thanh toán của chứng từ để gom theo cơ sở đã chọn.== |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-010 | ==Báo cáo X khai báo: tắt = Invoice date, bật = Invoice for. Hoá đơn kỳ tháng 1 lập ngày 24/12.== | ==Chạy báo cáo tháng 12 khi tắt, rồi khi bật Apply New Logic.== | ==Khi tắt, hoá đơn nằm trong báo cáo tháng 12; khi bật, hoá đơn không nằm trong báo cáo tháng 12. Nhãn cơ sở đang dùng hiện đúng.== | ==FR-008, BR-009, DATA-003== |
| AC-011 | ==Báo cáo Y chưa khai báo Apply New Logic.== | Mở báo cáo. | Báo cáo không hiển thị công tắc Apply New Logic. | ==BR-010== |
| AC-017 | ==HQ Finance có quyền cài đặt Fees.== | ==Khai báo báo cáo X với cơ sở khi bật trùng cơ sở khi tắt rồi lưu.== | ==Không lưu và hiển thị lỗi.== | ==FR-007, VAL-004== |
| AC-018 | ==Báo cáo X đã khai báo.== | ==HQ Finance đổi cơ sở ngày khi bật và lưu.== | ==Hệ thống hiển thị tác động trước khi lưu; lịch sử ghi giá trị cũ, giá trị mới, người dùng, thời điểm.== | ==BR-010, DATA-003== |

## 6.4 BBA-187: US-004 - Print và Export Summary

### User Story

Là HQ Finance, tôi muốn in và xuất báo cáo đang xem kèm bộ lọc, để lưu và gửi số liệu đối soát.

### Functional Requirements
| FR ID | Yêu cầu chức năng |
|---|---|
| FR-009 | Hệ thống phải cung cấp Print và Export Summary trên mọi báo cáo dùng bộ máy. |
| FR-010 | Hệ thống phải xuất đúng dữ liệu, ==cột mục phí, dòng tổng (nếu báo cáo có)==, bộ lọc và cơ sở tính đang áp dụng. |

### Functional Flow - Main
1\. HQ Finance chạy báo cáo với bộ lọc mong muốn (FR-009).

2\. HQ Finance chọn Export Summary. Hệ thống xuất file Excel gồm tiêu đề báo cáo, bộ lọc, cơ sở tính, các cột và dòng tổng như trên màn hình (FR-010, BR-011, BR-012).

3\. HQ Finance chọn Print. Hệ thống tạo bản in của báo cáo đang xem với cùng nội dung (FR-010, BR-011).

### Functional Flow - Alternative
1\. Xuất CSV. Mọi danh sách trong module xuất được Excel hoặc CSV kèm bộ lọc đang áp dụng (SRS Fees & Payments mục 7). HQ Finance chọn CSV; hệ thống xuất dữ liệu dạng bảng không định dạng (BR-011).

2\. Báo cáo lớn. Báo cáo và file xuất lớn chạy nền; hệ thống báo người dùng khi file sẵn sàng (SRS General, Performance) (BR-011).

### Functional Flow - Exceptions
1\. Báo cáo chưa chạy hoặc bộ lọc đã đổi sau lần chạy. Hệ thống chạy lại báo cáo với bộ lọc hiện tại trước khi xuất (VAL-003).

### Business Rules
| BR ID | Quy tắc |
|---|---|
| BR-011 | Nội dung xuất và in khớp với báo cáo theo bộ lọc, phạm vi và cơ sở tính đang áp dụng. Định dạng xuất Excel hoặc CSV (SRS Fees & Payments mục 7). |
| BR-012 | Print và Export Summary cần quyền Export của khu vực báo cáo (SRS General: quyền View, Create, Edit, Delete, Approve, Export, Configure theo khu vực). File xuất ghi tên báo cáo, bộ lọc và cơ sở tính; ==không chứa trường người dùng không được xem (BR-GEN-012).== |

### Validation Rules
| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-003 | Bộ lọc đã thay đổi so với lần chạy gần nhất. | Chạy lại báo cáo với bộ lọc hiện tại, rồi mới xuất hoặc in. |

### UI References
| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-187: UI-US-004-01 - Print / Export Summary | Không cần UI/UX ở Sprint 6. Taidii hiện có Export Summary và Export Invoice trên danh sách hoá đơn. |

### UI Components / Field Specification
| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Export Summary | Nút | — | Hiện với người có quyền Export; bật khi báo cáo có bộ lọc hợp lệ | VAL-003, BR-012 | Xuất Excel; chọn CSV theo BR-011. |
| Print | Nút | — | Hiện với người có quyền Export; bật khi báo cáo có bộ lọc hợp lệ | VAL-003, BR-012 | Tạo bản in báo cáo đang xem. |

### Data and Audit
| ID | Yêu cầu |
|---|---|
| DATA-004 | Ghi log mỗi lần xuất / in: báo cáo, người dùng, thời điểm, bộ lọc, cơ sở tính, định dạng (SRS General: truy cập dữ liệu bảo vệ và việc xuất file được ghi log). |

### Acceptance Criteria
| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-012 | Người dùng có quyền Export. Báo cáo đang lọc Bill From = X, Student type = Enrolled, bật Apply New Logic. | Chọn Export Summary. | ==File Excel có tiêu đề, bộ lọc, cơ sở tính, cột mục phí và dòng tổng (nếu có) khớp màn hình.== | FR-009, FR-010, BR-011, BR-012 |
| AC-016 | Người dùng không có quyền Export của khu vực báo cáo. | Mở báo cáo. | Nút Print và Export Summary không hiển thị. | BR-012 |
| AC-013 | Báo cáo đã chạy. | Chọn Print. | Bản in có cùng nội dung và bộ lọc với màn hình. | FR-009, BR-011 |
| AC-014 | Người dùng đổi kỳ sau khi chạy báo cáo nhưng chưa chạy lại. | Chọn Export Summary. | Hệ thống chạy lại theo kỳ mới rồi xuất; file chứa dữ liệu kỳ mới. | VAL-003 |
| AC-015 | Người dùng vừa xuất một báo cáo. | Xem nhật ký xuất. | Có bản ghi báo cáo, người dùng, thời điểm, bộ lọc, cơ sở tính và định dạng. | DATA-004 |

# 7. Câu hỏi mở

| Mã câu hỏi | Cần quyết định |
|---|---|
| OQ-01 | ==Apply New Logic khai báo trên hệ thống (US-003, luồng chính) hay khách gửi yêu cầu cho DOTB cập nhật (luồng thay thế 2)? Trên Taidii, báo cáo nào có tùy chọn này, bật / tắt tính theo ngày nào, mặc định bật hay tắt? Hiện chỉ có một câu mô tả trên Plane.== |
| OQ-02 | ==Mỗi báo cáo tài chính liên quan tới danh mục phí nào? Plane nêu ví dụ cột của Taidii (chỉ để tham khảo).== |
| OQ-03 | Centre Director / Centre Admin xem được báo cáo tài chính nào? SRS mục 7 ghi HQ Finance cho phần lớn báo cáo, Centre Director cho Outstanding list, Centre Admin cho GSII reconciliation results. |
| OQ-04 | BBA cung cấp file mẫu hoặc ảnh màn hình các báo cáo Taidii đang dùng (Transaction report theo created / transaction / void date, Payment mode, Trade Debtor, Deposit balance, Credit note, Advance payment) để chốt cột ở mục 9.1. Biên bản khảo sát 13–14/7 cũng đề nghị BBA gửi Finance Report Catalogue hiện tại. |
| OQ-05 | ==Báo cáo có cần dòng tổng / cột tổng không? Chưa có nguồn nào yêu cầu; tài liệu để theo từng báo cáo.== |

# 8. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRS này |
|---|---|
| ==Danh mục phí (Category)== | ==Nhóm phân loại mục phí, cấu hình được (BBA-84). Mỗi mục phí thuộc một danh mục.== |
| ==Mục phí== | ==Từng khoản thu (BBA-84). Mỗi mục phí có phát sinh là một cột số tiền trên báo cáo.== |
| Bill From | ==Legal entity ghi trên chứng từ.== |
| Legal entity | ==Pháp nhân xuất hoá đơn và được ủy quyền nhận tiền, thuộc một quốc gia, được gán cho một hoặc nhiều centre (BBA-83).== |
| Student type | Lọc trẻ theo trạng thái ghi danh: Enrolled, Withdrawn, All. |
| Apply New Logic | ==Tùy chọn đổi cơ sở ngày gom số liệu vào kỳ báo cáo, khai báo trong Settings (US-003).== |
| Export Summary | Xuất báo cáo đang xem kèm bộ lọc. |
| CDA / non-CDA | Phân loại tiền cọc / khoản thu theo nguồn thanh toán CDA (Singapore) trong báo cáo Deposit balance. |

# 9. Phụ lục

## 9.1 Cột trong báo cáo mẫu Taidii

Báo cáo BBA xuất từ Taidii tháng 8/2026, đọc qua Let Quill. Transactions, Trade Debtor, Deposit Balance, Advance payment chưa đọc được tiêu đề cột (OQ-04).

| Báo cáo | Cột |
|---|---|
| Payment mode | #, Center, Name, NRIC_Passport, Registration Number, Class, Program Type, Invoice Number, Invoice For, Receipt Number, Date of Payment, Paid By, Nett, Paid Amount, Reference/Cheque No., Salesperson, Invoice Remarks, Receipt Remarks, Void Status, Void Date, Void Reason |
| Credit note | #, center, Credit Note No., Child Name, Student ID, Class, Date Created, Balance, Remarks |
