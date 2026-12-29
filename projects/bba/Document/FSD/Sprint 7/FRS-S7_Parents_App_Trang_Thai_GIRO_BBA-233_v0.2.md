**[FRS] Parents App: trạng thái GIRO và trích tiền thất bại (BBA-233)**

Dự án: Busy Bees Asia CRM / SMS     Module: Parents App › Fees

Tính năng: Xem trạng thái mandate GIRO và lần trích tiền tiếp theo; xem lý do trích tiền thất bại, lần thu lại; thanh toán bằng PayNow

Mã tài liệu: FRS-S7_BBA-233

==Phiên bản: 0.2     Trạng thái: Chờ xác nhận     Ngày: 29/12/2026==

Người soạn: Business Analysis     Người duyệt: Hai Nguyen     Xác nhận: BBA

# 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 23/12/2026 | Business Analysis | Tạo tài liệu cho BBA-233. | Chờ xác nhận |
| ==0.2== | ==29/12/2026== | ==Business Analysis== | ==Cập nhật theo tài liệu BBA-221/222/224 và BBA-183: khóa và thanh toán theo Payment; kết quả theo từng lệnh trích; banner chỉ hiện sau khi Finance gửi thông báo; cách hiển thị lý do; đợt thu lại (2nd DD). Bỏ: OQ-001, OQ-002 đã có câu trả lời.== | ==Chờ xác nhận== |

# 2. Mục tiêu và bối cảnh

==Phụ huynh trả phí bằng GIRO cần biết mandate đã dùng được chưa và lần trích tiền tiếp theo là ngày nào. Khi ngân hàng trích tiền không thành công và Finance đã gửi thông báo, phụ huynh thấy số tiền thất bại, lý do, biết có lần thu lại hay không và thanh toán được bằng PayNow.==

# 3. Phạm vi

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| **Parents App:** ==trạng thái mandate GIRO, CDA của trẻ; lần trích tiền tiếp theo; trạng thái đang trích trên Payment và hóa đơn; banner trích tiền thất bại kèm lý do; thông tin lần thu lại; nút Pay now mở PayNow.== | ==Đăng ký, sửa mandate (BBA-90, BBA-93).==<br>==Tạo đợt thu, nhập kết quả ngân hàng (BBA-218 đến BBA-222).==<br>==Finance xem lại và gửi thông báo trích tiền thất bại (BBA-224).==<br>==Khai báo chuyển khoản (BBA-183).==<br>==Màn hình và xử lý thanh toán PayNow (BBA-234).==<br>==Nhắc giữ đủ số dư trước ngày trích.== |

# 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| Phụ huynh | Trẻ được liên kết với mình. | Xem trạng thái GIRO, lần trích tiền, lý do thất bại; thanh toán bằng PayNow. |
| Hệ thống | ==Mandate, đợt thu, Payment, hóa đơn của trẻ.== | Hiển thị trạng thái mới nhất; hiển thị hoặc ẩn nút thanh toán. |

# 5. Tổng quan và phân rã tính năng

| **Module** | **Tính năng** | **Mô tả** | **User Story** |
|---|---|---|---|
| **Fees** | Trạng thái GIRO | ==Trạng thái mandate, lần trích tiền tiếp theo, trạng thái đang trích trên Payment và hóa đơn.== | US-001 |
| Fees | Trích tiền thất bại | Banner, lý do của ngân hàng, lần thu lại, nút Pay now. | US-002 |

# 6. Yêu cầu chức năng theo User Story

## 6.1 BBA-233: US-001 - Xem trạng thái GIRO và lần trích tiền tiếp theo

### User Story

Là phụ huynh, tôi muốn biết GIRO của con đã dùng được chưa và khi nào ngân hàng trích tiền, để chuẩn bị đủ số dư.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-001 | Xem các mandate GIRO, CDA của trẻ và trạng thái. |
| FR-002 | ==Xem lần trích tiền tiếp theo: ngày, loại tài khoản, số tiền, hóa đơn.== |
| FR-003 | ==Xem trạng thái đang trích trên Payment và từng hóa đơn.== |

### Functional Flow - Main

1\. Phụ huynh mở Fees của trẻ đang chọn. Hệ thống hiển thị khối GIRO với trạng thái mandate (FR-001, BR-001, BR-002).
2\. ==Hệ thống hiển thị ngày, loại tài khoản, số tiền và hóa đơn của lần trích tiền tiếp theo (FR-002, BR-003).==
3\. ==Phụ huynh mở một Payment đang được trích. Hóa đơn hiển thị “Being collected by GIRO”; Payment không có nút thanh toán (FR-003, BR-004).==

### Functional Flow - Alternative

1\. Phụ huynh có nhiều con chọn trẻ khác. Hệ thống hiển thị GIRO của trẻ đó (BR-001).
2\. Trẻ chưa có mandate. Khối GIRO hiển thị Not set up (BR-002).

### Functional Flow - Exceptions

1\. Chưa có lần trích tiền nào được lên lịch. Hệ thống hiển thị dòng thay thế (VAL-001).
2\. Không tải được dữ liệu. Hệ thống báo lỗi và cho tải lại (VAL-002).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-001 | Khối GIRO hiển thị cho trẻ của centre ở Singapore, theo trẻ đang chọn. Phụ huynh chỉ thấy trẻ được liên kết với mình. Số tài khoản chỉ hiển thị 4 số cuối. |
| BR-002 | Trạng thái mandate hiển thị cho phụ huynh theo bảng ở mục UI: Not set up, Pending with parent, Pending with bank, Active, Rejected, No longer active. Mandate Deactivated hoặc Terminated đã có mandate thay thế thì không hiển thị. |
| BR-003 | ==Lần trích tiền tiếp theo là ngày trích gần nhất trong các đợt thu đã gửi ngân hàng (Submitted) có hóa đơn của trẻ và chưa có kết quả. Mỗi lệnh trích là một dòng, gồm loại tài khoản, số tiền đã gửi ngân hàng và các hóa đơn của lệnh. Hóa đơn được trích từ cả CDA và GIRO thì có hai dòng.== |
| BR-004 | ==Payment bị khóa khi còn ít nhất một lệnh trích chưa có kết quả cuối của ngân hàng, kể cả khi Payment đã quá hạn. Trong lúc khóa, hóa đơn đang được trích hiển thị “Being collected by GIRO” và ngày trích; Payment không có nút thanh toán và hiển thị “Đang thu qua GIRO. Vui lòng chờ kết quả còn lại của ngân hàng trước khi thanh toán.” Payment mở khóa khi mọi lệnh trích của Payment có kết quả.== |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | Không có hóa đơn nào của trẻ trong đợt thu chờ kết quả. | Hiển thị: “Chưa có lần trích tiền nào được lên lịch.” |
| VAL-002 | Không tải được dữ liệu GIRO. | Hiển thị: “Chưa tải được thông tin GIRO. Thử lại.” và nút Retry. |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-233: UI-US-001-01 - Fees: khối GIRO |  |
| ==BBA-233: UI-US-001-02 - Chi tiết Payment và hóa đơn== |  |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Loại tài khoản | Text | — | GIRO hoặc CDA | FR-001 | Mỗi mandate một dòng. |
| Ngân hàng, số tài khoản | Text | — | •••• 4 số cuối | BR-001 | Chỉ xem. |
| Not set up | Nhãn trạng thái | — | Trẻ chưa có mandate | BR-002 | “Chưa đăng ký GIRO.” |
| Pending with parent | Nhãn trạng thái | — | Mandate Pending with Parent | BR-002 | “Chờ bạn hoàn tất đăng ký với ngân hàng.” |
| Pending with bank | Nhãn trạng thái | — | Mandate Pending with Bank | BR-002 | “Ngân hàng đang xử lý.” |
| Active | Nhãn trạng thái | — | Mandate Active | BR-002 | “Đang dùng để thu phí.” |
| Rejected | Nhãn trạng thái | — | Mandate Rejected | BR-002 | “Ngân hàng từ chối: {lý do}.” |
| No longer active | Nhãn trạng thái | — | Mandate Deactivated hoặc Terminated, chưa có mandate thay thế | BR-002 | “GIRO không còn hiệu lực. Liên hệ centre.” |
| Next deduction | Text | — | — | BR-003; VAL-001 | ==Ngày; mỗi lệnh trích một dòng gồm loại tài khoản, số tiền, các hóa đơn. Chọn hóa đơn để mở chi tiết.== |
| Trạng thái GIRO của hóa đơn | Text | — | Hiện khi hóa đơn đang được trích | BR-004 | “Being collected by GIRO” và ngày trích. |
| ==Thông báo khóa Payment== | ==Text== | — | ==Hiện khi Payment bị khóa== | BR-004 | ==“Đang thu qua GIRO. Vui lòng chờ kết quả còn lại của ngân hàng trước khi thanh toán.”== |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-001 | ==Đọc mandate (loại tài khoản, ngân hàng, 4 số cuối, trạng thái, lý do, mandate thay thế) và đợt thu và lệnh trích (ngày trích, trạng thái, loại tài khoản, Payment, hóa đơn, số tiền). Parents App không ghi dữ liệu này.== |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-001 | Emma có mandate GIRO DBS, số cuối 3391, Active. | Phụ huynh của Emma mở Fees. | Hiển thị GIRO, DBS, •••• 3391, Active; không có số tài khoản đầy đủ. | FR-001; BR-001; BR-002; DATA-001 |
| AC-002 | Ethan có mandate CDA Active; Mia chưa có mandate; cùng một phụ huynh. | Phụ huynh đổi từ Ethan sang Mia. | Ethan hiển thị CDA Active; Mia hiển thị Not set up. | BR-001; BR-002 |
| AC-003 | Mandate của Noah bị ngân hàng từ chối, lý do “Signature mismatch”. | Phụ huynh của Noah mở Fees. | Hiển thị Rejected và “Ngân hàng từ chối: Signature mismatch.” | BR-002 |
| AC-004 | Mandate cũ của Emma là Terminated, mandate thay thế là Active. | Phụ huynh của Emma mở Fees. | Chỉ hiển thị mandate Active. | BR-002 |
| AC-005 | ==Hóa đơn tháng 01/2027 của Emma, SGD 850, nằm trong một lệnh trích GIRO đã gửi ngân hàng, ngày trích 05/01/2027, chưa có kết quả.== | ==Phụ huynh của Emma mở Fees rồi mở Payment.== | ==Next deduction: 05/01/2027, GIRO, SGD 850; hóa đơn hiển thị “Being collected by GIRO”; Payment có thông báo khóa, không có nút thanh toán.== | FR-002; FR-003; BR-003; BR-004 |
| AC-006 | ==Hóa đơn SGD 560 của Ethan có hai lệnh trích ngày 05/01/2027: CDA SGD 460, GIRO SGD 100; chưa có kết quả.== | ==Phụ huynh của Ethan mở Fees.== | ==Next deduction có hai dòng: CDA SGD 460 và GIRO SGD 100, cùng hóa đơn.== | ==FR-002; BR-003== |
| AC-007 | ==Payment của Emma gồm 2 hóa đơn: một hóa đơn đang được trích, một hóa đơn đã quá hạn và không nằm trong đợt thu.== | ==Phụ huynh của Emma mở Payment.== | ==Payment có thông báo khóa, không có nút thanh toán cho cả hai hóa đơn.== | ==FR-003; BR-004== |
| AC-008 | ==Hóa đơn của Emma nằm trong đợt thu còn là Draft.== | ==Phụ huynh của Emma mở Fees.== | ==Hiển thị “Chưa có lần trích tiền nào được lên lịch.”== | ==BR-003; VAL-001== |
| AC-009 | ==Thiết bị mất kết nối.== | ==Phụ huynh mở Fees.== | ==Hiển thị “Chưa tải được thông tin GIRO. Thử lại.” và nút Retry.== | VAL-002 |

## 6.2 BBA-233: US-002 - Xử lý trích tiền thất bại

### User Story

==Là phụ huynh, tôi muốn biết vì sao trích tiền không thành công và trả ngay được, để không bị quá hạn.==

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-004 | Hiển thị banner trích tiền thất bại trên Home và Fees. |
| FR-005 | ==Hiển thị số tiền thất bại, lý do của ngân hàng và số tiền còn phải trả.== |
| FR-006 | Hiển thị thông tin lần thu lại. |
| FR-007 | ==Mở thanh toán PayNow của Payment từ banner hoặc trang Payment.== |

### Functional Flow - Main

1\. ==Ngân hàng từ chối lệnh trích. Finance xem lại và gửi thông báo (BBA-224). Hệ thống hiển thị banner trên Home và Fees của trẻ (FR-004, BR-005, BR-006).==
2\. ==Phụ huynh mở banner. Payment hiển thị ngày trích, loại tài khoản, các hóa đơn, số tiền thất bại, lý do, số tiền còn phải trả và lần thu lại (FR-005, FR-006, BR-007, BR-008).==
3\. ==Phụ huynh chọn Pay now. Hệ thống mở thanh toán PayNow với số tiền còn phải trả của Payment (FR-007, BR-009).==
4\. ==Các hóa đơn của lệnh trích được trả đủ. Banner không còn hiển thị (BR-010).==

### Functional Flow - Alternative

1\. ==Finance chưa gửi thông báo. Hệ thống không hiển thị banner và lý do; phụ huynh vẫn thanh toán được khi Payment đã mở khóa (BR-005, BR-009).==
2\. ==Payment còn lệnh trích khác chưa có kết quả. Hệ thống hiển thị thông báo khóa, không có nút Pay now (BR-004, BR-009).==
3\. ==Hóa đơn đã vào đợt thu lại. Hệ thống hiển thị ngày thu lại, không có nút Pay now (BR-004, BR-008).==
4\. ==Phụ huynh không thanh toán ngay. Banner vẫn hiển thị (BR-010).==

### Functional Flow - Exceptions

1\. ==Payment không còn đủ điều kiện thanh toán khi chọn Pay now. Hệ thống không mở PayNow và tải lại Payment (VAL-003).==

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-005 | ==Trích tiền thất bại được xét theo từng lệnh trích. Lệnh trích hiển thị là thất bại khi ngân hàng từ chối (Bank Rejected), Finance đã gửi thông báo của lệnh đó và lệnh còn hóa đơn chưa trả đủ. Hóa đơn trích từ hai tài khoản thì mỗi lệnh có kết quả riêng; chỉ phần bị từ chối là thất bại.== |
| BR-006 | ==Home hiển thị tối đa một nhắc phí, theo thứ tự: trích tiền thất bại, hóa đơn quá hạn, hóa đơn sắp đến hạn. Có nhiều lệnh trích thất bại thì banner nêu số lần trích thất bại và mở Fees.== |
| BR-007 | ==Lý do lấy theo kết quả của ngân hàng và hiển thị đúng như thông báo Finance đã gửi. Ngân hàng chỉ trả mã thì hiển thị mã. Không có lý do thì hiển thị “Ngân hàng không nêu lý do.” Hệ thống không tự suy đoán lý do, không hiển thị số tài khoản đầy đủ, mã DDA và ghi chú nội bộ.== |
| BR-008 | ==Hệ thống không tự trích lại. Lần thu lại là đợt trích thứ hai (2nd DD) do Finance tạo ở BBA-218, gồm các hóa đơn còn nợ có hạn thanh toán không sau ngày trích. Đợt này đã gửi ngân hàng thì hiển thị ngày thu lại. Chưa có thì hiển thị “Chưa có lịch thu lại.”== |
| BR-009 | ==Có nút Pay now khi Payment còn số tiền phải trả, không bị khóa theo BR-004 và không có khai báo chuyển khoản đang chờ xác minh. Nút không phụ thuộc Finance đã gửi thông báo hay chưa. Số tiền PayNow là số tiền còn phải trả hiện tại của Payment.== |
| BR-010 | ==Banner của lệnh trích được gỡ khi mọi hóa đơn của lệnh đã trả đủ, bị hủy hoặc đã vào đợt thu lại đã gửi ngân hàng. Đợt thu lại cũng thất bại thì áp dụng lại BR-005 cho lệnh trích mới.== |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-003 | ==Payment đã trả đủ, bị hủy, đang bị khóa hoặc đang chờ xác minh chuyển khoản khi chọn Pay now.== | ==Không mở PayNow. Hiển thị: “Khoản thanh toán này vừa được cập nhật.” và trạng thái mới nhất.== |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-233: UI-US-002-01 - Home: banner |  |
| ==BBA-233: UI-US-002-02 - Payment trích thất bại== |  |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Banner trích tiền thất bại | Banner | — | ==Hiện theo BR-005, BR-010== | FR-004; BR-006 | ==“Trích tiền GIRO không thành công” hoặc “Trích tiền CDA không thành công”, số tiền thất bại, các hóa đơn, nút View, Pay now.== |
| ==Lệnh trích thất bại== | ==Danh sách== | — | — | ==FR-005; BR-005== | ==Mỗi lệnh một dòng: ngày trích, loại tài khoản, các hóa đơn, số tiền thất bại.== |
| Lý do | Text | — | — | ==FR-005; BR-007== | ==Lý do; “Mã lý do của ngân hàng: {mã}.”; hoặc “Ngân hàng không nêu lý do.”== |
| ==Số tiền còn phải trả== | ==Số tiền== | — | ==Hiện tại== | ==FR-005; BR-009== | ==Số tiền còn phải trả của Payment, tách khỏi số tiền thất bại.== |
| Lần thu lại | Text | — | “Chưa có lịch thu lại.” | ==FR-006; BR-008== | Ngày thu lại và số tiền. |
| Pay now | Nút | — | ==Hiện theo BR-009== | FR-007; VAL-003 | ==Mở PayNow của Payment (BBA-234).== |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-002 | ==Đọc lệnh trích bị từ chối: ngày trích, loại tài khoản, số tiền, Payment, hóa đơn, mã và lý do, thời điểm Finance gửi thông báo, đợt thu lại. Đọc số tiền còn phải trả, trạng thái khóa của Payment và khai báo chuyển khoản đang chờ xác minh.== |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-010 | ==Lệnh trích GIRO SGD 850 của Emma ngày 05/01/2027 bị ngân hàng từ chối, lý do “Insufficient funds”; Finance đã gửi thông báo.== | ==Phụ huynh của Emma mở Home rồi mở banner.== | ==Home có banner trích thất bại; Payment hiển thị 05/01/2027, GIRO, SGD 850, hóa đơn, “Insufficient funds” và nút Pay now.== | ==FR-004; FR-005; FR-007; BR-005; BR-009; DATA-002== |
| AC-011 | ==Lệnh trích GIRO SGD 850 của Emma ngày 05/01/2027 bị ngân hàng từ chối, lý do “Insufficient funds”; Finance chưa gửi thông báo; Payment đã mở khóa.== | ==Phụ huynh của Emma mở Home rồi mở Payment.== | ==Home không có banner trích thất bại; Payment hiển thị còn phải trả SGD 850 và nút Pay now, không có lý do.== | ==FR-004; BR-005; BR-009== |
| AC-012 | ==Hóa đơn SGD 560 của Ethan có lệnh CDA SGD 460 thành công và lệnh GIRO SGD 100 bị từ chối; Finance đã gửi thông báo.== | ==Phụ huynh của Ethan mở Payment.== | ==Lệnh trích thất bại là GIRO SGD 100; số tiền còn phải trả là SGD 100; lệnh CDA không hiển thị là thất bại.== | ==FR-005; BR-005== |
| AC-013 | ==Một lệnh trích GIRO của Emma gồm 2 hóa đơn bị từ chối; Finance đã gửi thông báo.== | ==Phụ huynh của Emma mở banner.== | ==Có một dòng trích thất bại, nêu cả 2 hóa đơn và số tiền của lệnh trích.== | ==FR-005; BR-005== |
| AC-014 | ==Emma có một lệnh trích thất bại đã được gửi thông báo và một hóa đơn quá hạn.== | ==Phụ huynh của Emma mở Home.== | ==Home chỉ hiển thị banner trích tiền thất bại.== | BR-006 |
| AC-015 | ==Emma có 2 lệnh trích thất bại đã được gửi thông báo.== | ==Phụ huynh của Emma mở Home.== | ==Có một banner, nêu 2 lần trích thất bại; chọn banner mở Fees.== | BR-006 |
| AC-016 | ==Ba lệnh trích bị từ chối đã được gửi thông báo: lệnh thứ nhất có lý do “Insufficient funds”, lệnh thứ hai chỉ có mã R05, lệnh thứ ba không có mã và lý do.== | ==Phụ huynh mở từng Payment.== | ==Lần lượt hiển thị “Insufficient funds”, “Mã lý do của ngân hàng: R05.”, “Ngân hàng không nêu lý do.”== | ==FR-005; BR-007== |
| AC-017 | ==Payment của Ethan có lệnh GIRO bị từ chối, đã được gửi thông báo; lệnh CDA chưa có kết quả.== | ==Phụ huynh của Ethan mở Payment; sau khi lệnh CDA có kết quả thành công thì mở lại.== | ==Lần đầu có lệnh GIRO thất bại, thông báo khóa, không có Pay now. Lần sau có nút Pay now với số tiền còn phải trả sau khi trừ phần CDA.== | ==BR-004; BR-009== |
| AC-018 | ==Hóa đơn của lệnh trích thất bại chưa vào đợt thu lại.== | ==Phụ huynh mở Payment.== | ==Hiển thị “Chưa có lịch thu lại.” và nút Pay now.== | ==FR-006; BR-008; BR-009== |
| AC-019 | ==Hóa đơn của lệnh trích thất bại đã vào đợt thu lại đã gửi ngân hàng, ngày 20/01/2027.== | ==Phụ huynh mở Home và Payment.== | ==Home không có banner của lệnh trích cũ; Payment hiển thị ngày thu lại 20/01/2027 và thông báo khóa, không có Pay now.== | ==FR-006; BR-004; BR-008; BR-010== |
| AC-020 | ==Đợt thu lại ngày 20/01/2027 cũng bị ngân hàng từ chối.== | ==Phụ huynh mở Home trước và sau khi Finance gửi thông báo của lần này.== | ==Trước khi gửi không có banner; sau khi gửi có banner với ngày trích 20/01/2027.== | ==BR-005; BR-010== |
| AC-021 | ==Payment SGD 850 có lệnh trích thất bại, đã trả một phần SGD 300.== | ==Phụ huynh chọn Pay now.== | ==PayNow mở với số tiền SGD 550.== | ==FR-007; BR-009== |
| AC-022 | ==Phụ huynh đã khai báo chuyển khoản cho Payment, đang chờ xác minh.== | ==Phụ huynh mở Payment.== | ==Không có nút Pay now.== | BR-009 |
| AC-023 | ==Các hóa đơn của lệnh trích thất bại vừa được trả đủ bằng PayNow.== | ==Phụ huynh mở lại Home.== | ==Không còn banner của lệnh trích.== | BR-010 |
| AC-024 | ==Phụ huynh đang mở Payment có lệnh trích thất bại; centre vừa ghi nhận thanh toán đủ.== | ==Phụ huynh chọn Pay now.== | ==Không mở PayNow; hiển thị “Khoản thanh toán này vừa được cập nhật.” và trạng thái đã thanh toán.== | VAL-003 |

# 7. Câu hỏi mở

| OQ | Người chốt | Câu hỏi | Bản nháp đang viết theo |
|---|---|---|---|
| OQ-003 | BBA | ==Tài liệu BBA-224 dùng “lý do dành cho phụ huynh”. Ai viết câu này cho từng mã của ngân hàng?== | ==Hiển thị đúng lý do ngân hàng trả về; chỉ có mã thì hiển thị mã.== |
| OQ-004 | BBA | Phụ huynh ở Malaysia có thấy khối GIRO không? | Khối GIRO chỉ hiển thị cho trẻ của centre ở Singapore. |
| OQ-005 | BBA | ==Phụ huynh nào của trẻ được xem GIRO và banner trích thất bại: mọi người được liên kết hay chỉ người trả phí? Thông báo ở BBA-224 chỉ gửi cho người trả phí (billing contact).== | Mọi phụ huynh được liên kết với trẻ. |
| OQ-006 | Hai Nguyen | Xác nhận: phụ huynh chỉ thấy lần trích tiền khi đợt thu đã gửi ngân hàng, không thấy đợt thu Draft. | Như BR-003. |

# 8. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRS này |
|---|---|
| GIRO | Hình thức ngân hàng tự trích tiền từ tài khoản của phụ huynh để trả phí. |
| Mandate | Ủy quyền trích tiền giữa phụ huynh, ngân hàng và đơn vị thu phí. |
| CDA | Tài khoản Child Development Account ở Singapore, dùng để trả các khoản được phép. |
| ==Payment== | ==Yêu cầu thanh toán của trẻ, gồm một hoặc nhiều hóa đơn.== |
| Đợt thu (Collection batch) | ==Danh sách lệnh trích gửi ngân hàng để trích tiền vào một ngày.== |
| ==Lệnh trích (Instruction)== | ==Yêu cầu trích một số tiền từ một tài khoản GIRO hoặc CDA, cho một hoặc nhiều hóa đơn.== |
| ==Lần thu lại (2nd DD)== | ==Đợt trích thứ hai cho các hóa đơn còn nợ đã đến hạn, gồm cả khoản trích lần đầu thất bại.== |
| PayNow | Thanh toán bằng mã QR tại Singapore. |
