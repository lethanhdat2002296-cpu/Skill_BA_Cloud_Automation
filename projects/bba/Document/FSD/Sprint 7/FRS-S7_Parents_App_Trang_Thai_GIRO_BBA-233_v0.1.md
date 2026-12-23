**[FRS] Parents App: trạng thái GIRO và trích tiền thất bại (BBA-233)**

Dự án: Busy Bees Asia CRM / SMS     Module: Parents App › Fees

Tính năng: Xem trạng thái mandate GIRO và lần trích tiền tiếp theo; xem lý do trích tiền thất bại, lần thu lại; thanh toán bằng PayNow

Mã tài liệu: FRS-S7_BBA-233

Phiên bản: 0.1     Trạng thái: Chờ xác nhận     Ngày: 23/12/2026

Người soạn: Business Analysis     Người duyệt: Hai Nguyen     Xác nhận: BBA

# 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 23/12/2026 | Business Analysis | Tạo tài liệu cho BBA-233. | Chờ xác nhận |

# 2. Mục tiêu và bối cảnh

Phụ huynh trả phí bằng GIRO cần biết mandate đã dùng được chưa và lần trích tiền tiếp theo là ngày nào. Khi ngân hàng trích tiền không thành công, phụ huynh thấy lý do, biết có lần thu lại hay không và thanh toán ngay bằng PayNow.

# 3. Phạm vi

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| **Parents App:** trạng thái mandate GIRO, CDA của trẻ; lần trích tiền tiếp theo; thông tin trích tiền trên hóa đơn; banner trích tiền thất bại kèm lý do; thông tin lần thu lại; nút Pay now mở PayNow. | Đăng ký, sửa mandate (BBA-90, BBA-93).<br>Tạo đợt thu, nhập kết quả ngân hàng (BBA-218 đến BBA-222).<br>Gửi thông báo trích tiền thất bại (BBA-224).<br>Màn hình và xử lý thanh toán PayNow (BBA-234).<br>Nhắc giữ đủ số dư trước ngày trích. |

# 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| Phụ huynh | Trẻ được liên kết với mình. | Xem trạng thái GIRO, lần trích tiền, lý do thất bại; thanh toán bằng PayNow. |
| Hệ thống | Mandate, đợt thu, hóa đơn của trẻ. | Hiển thị trạng thái mới nhất; hiển thị hoặc ẩn nút thanh toán. |

# 5. Tổng quan và phân rã tính năng

| **Module** | **Tính năng** | **Mô tả** | **User Story** |
|---|---|---|---|
| **Fees** | Trạng thái GIRO | Trạng thái mandate, lần trích tiền tiếp theo, trạng thái trích tiền trên hóa đơn. | US-001 |
| Fees | Trích tiền thất bại | Banner, lý do của ngân hàng, lần thu lại, nút Pay now. | US-002 |

# 6. Yêu cầu chức năng theo User Story

## 6.1 BBA-233: US-001 - Xem trạng thái GIRO và lần trích tiền tiếp theo

### User Story

Là phụ huynh, tôi muốn biết GIRO của con đã dùng được chưa và khi nào ngân hàng trích tiền, để chuẩn bị đủ số dư.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-001 | Xem các mandate GIRO, CDA của trẻ và trạng thái. |
| FR-002 | Xem lần trích tiền tiếp theo: ngày, số tiền, hóa đơn. |
| FR-003 | Xem trạng thái trích tiền trên từng hóa đơn. |

### Functional Flow - Main

1\. Phụ huynh mở Fees của trẻ đang chọn. Hệ thống hiển thị khối GIRO với trạng thái mandate (FR-001, BR-001, BR-002).
2\. Hệ thống hiển thị ngày, số tiền và hóa đơn của lần trích tiền tiếp theo (FR-002, BR-003).
3\. Phụ huynh mở một hóa đơn đang được trích. Hóa đơn hiển thị “Being collected by GIRO”, không có nút Pay (FR-003, BR-004).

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
| BR-003 | Lần trích tiền tiếp theo là ngày trích gần nhất của đợt thu đã gửi ngân hàng có hóa đơn của trẻ và chưa có kết quả. Số tiền là số tiền đã gửi ngân hàng. |
| BR-004 | Hóa đơn nằm trong đợt thu đã gửi ngân hàng và chưa có kết quả thì hiển thị “Being collected by GIRO” và ngày trích, không có nút Pay. |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | Không có hóa đơn nào của trẻ trong đợt thu chờ kết quả. | Hiển thị: “Chưa có lần trích tiền nào được lên lịch.” |
| VAL-002 | Không tải được dữ liệu GIRO. | Hiển thị: “Chưa tải được thông tin GIRO. Thử lại.” và nút Retry. |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-233: UI-US-001-01 - Fees: khối GIRO |  |
| BBA-233: UI-US-001-02 - Chi tiết hóa đơn |  |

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
| Next deduction | Text | — | — | BR-003; VAL-001 | Ngày, số tiền, danh sách hóa đơn; chọn hóa đơn để mở chi tiết. |
| Trạng thái GIRO của hóa đơn | Text | — | Hiện khi hóa đơn đang được trích | BR-004 | “Being collected by GIRO” và ngày trích. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-001 | Đọc mandate (loại tài khoản, ngân hàng, 4 số cuối, trạng thái, lý do, mandate thay thế) và đợt thu (ngày trích, trạng thái, hóa đơn, số tiền). Parents App không ghi dữ liệu này. |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-001 | Emma có mandate GIRO DBS, số cuối 3391, Active. | Phụ huynh của Emma mở Fees. | Hiển thị GIRO, DBS, •••• 3391, Active; không có số tài khoản đầy đủ. | FR-001; BR-001; BR-002; DATA-001 |
| AC-002 | Ethan có mandate CDA Active; Mia chưa có mandate; cùng một phụ huynh. | Phụ huynh đổi từ Ethan sang Mia. | Ethan hiển thị CDA Active; Mia hiển thị Not set up. | BR-001; BR-002 |
| AC-003 | Mandate của Noah bị ngân hàng từ chối, lý do “Signature mismatch”. | Phụ huynh của Noah mở Fees. | Hiển thị Rejected và “Ngân hàng từ chối: Signature mismatch.” | BR-002 |
| AC-004 | Mandate cũ của Emma là Terminated, mandate thay thế là Active. | Phụ huynh của Emma mở Fees. | Chỉ hiển thị mandate Active. | BR-002 |
| AC-005 | Hóa đơn tháng 01/2027 của Emma, SGD 850, nằm trong đợt thu đã gửi ngân hàng, ngày trích 05/01/2027, chưa có kết quả. | Phụ huynh của Emma mở Fees rồi mở hóa đơn. | Next deduction: 05/01/2027, SGD 850; hóa đơn hiển thị “Being collected by GIRO”, không có nút Pay. | FR-002; FR-003; BR-003; BR-004 |
| AC-006 | Hóa đơn của Emma nằm trong đợt thu còn là Draft. | Phụ huynh của Emma mở Fees. | Hiển thị “Chưa có lần trích tiền nào được lên lịch.” | BR-003; VAL-001 |
| AC-007 | Thiết bị mất kết nối. | Phụ huynh mở Fees. | Hiển thị “Chưa tải được thông tin GIRO. Thử lại.” và nút Retry. | VAL-002 |

## 6.2 BBA-233: US-002 - Xử lý trích tiền thất bại

### User Story

Là phụ huynh, tôi muốn biết vì sao trích tiền không thành công và trả ngay được, để hóa đơn không bị quá hạn.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-004 | Hiển thị banner trích tiền thất bại trên Home và Fees. |
| FR-005 | Hiển thị lý do của ngân hàng trên hóa đơn. |
| FR-006 | Hiển thị thông tin lần thu lại. |
| FR-007 | Mở thanh toán PayNow từ banner hoặc hóa đơn. |

### Functional Flow - Main

1\. Ngân hàng trả kết quả thất bại. Hệ thống hiển thị banner trên Home và Fees của trẻ (FR-004, BR-005, BR-006).
2\. Phụ huynh mở banner. Hóa đơn hiển thị ngày trích, số tiền, lý do của ngân hàng và lần thu lại (FR-005, FR-006, BR-007).
3\. Phụ huynh chọn Pay now. Hệ thống mở thanh toán PayNow với số tiền còn phải trả của hóa đơn (FR-007, BR-008).
4\. Hóa đơn được thanh toán. Banner không còn hiển thị (BR-009).

### Functional Flow - Alternative

1\. Hóa đơn đã vào đợt thu lại. Hệ thống hiển thị ngày thu lại, không có nút Pay now (BR-004, BR-007).
2\. Phụ huynh không thanh toán ngay. Banner vẫn hiển thị (BR-009).

### Functional Flow - Exceptions

1\. Hóa đơn không còn đủ điều kiện thanh toán khi chọn Pay now. Hệ thống không mở PayNow và tải lại hóa đơn (VAL-003).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-005 | Hóa đơn là trích tiền thất bại khi kết quả gần nhất của ngân hàng là không thành công và hóa đơn còn số tiền phải trả. |
| BR-006 | Home hiển thị tối đa một nhắc phí, theo thứ tự: trích tiền thất bại, hóa đơn quá hạn, hóa đơn sắp đến hạn. Có nhiều hóa đơn trích thất bại thì banner nêu số hóa đơn và mở Fees. |
| BR-007 | Hóa đơn đã nằm trong đợt thu lại đã gửi ngân hàng thì hiển thị ngày thu lại. Chưa có đợt thu lại thì hiển thị “Chưa có lịch thu lại.” |
| BR-008 | Có nút Pay now khi hóa đơn trích thất bại, còn số tiền phải trả, không nằm trong đợt thu chờ kết quả và không có khai báo chuyển khoản đang chờ xác minh. |
| BR-009 | Banner của hóa đơn được gỡ khi hóa đơn đã trả đủ, bị hủy hoặc đã vào đợt thu lại. |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-003 | Hóa đơn đã trả đủ, bị hủy, đang được trích lại hoặc đang chờ xác minh chuyển khoản khi chọn Pay now. | Không mở PayNow. Hiển thị: “Hóa đơn này vừa được cập nhật.” và trạng thái mới nhất. |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-233: UI-US-002-01 - Home: banner |  |
| BBA-233: UI-US-002-02 - Hóa đơn trích thất bại |  |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Banner trích tiền thất bại | Banner | — | Hiện theo BR-005, BR-009 | FR-004; BR-006 | “Trích tiền GIRO không thành công”, tên hóa đơn, số tiền, nút View, Pay now. |
| Lý do | Text | — | — | FR-005 | Lý do của ngân hàng. Không có lý do thì hiển thị “Ngân hàng không nêu lý do.” |
| Lần thu lại | Text | — | “Chưa có lịch thu lại.” | FR-006; BR-007 | Ngày thu lại và số tiền. |
| Pay now | Nút | — | Hiện theo BR-008 | FR-007; VAL-003 | Mở PayNow của hóa đơn (BBA-234). |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-002 | Đọc kết quả ngân hàng theo hóa đơn: ngày trích, số tiền, kết quả, lý do, đợt thu lại; số tiền còn phải trả; khai báo chuyển khoản đang chờ xác minh. |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-008 | Hóa đơn SGD 850 của Emma trích ngày 05/01/2027 thất bại, lý do “Insufficient funds”. | Phụ huynh của Emma mở Home rồi mở banner. | Home có banner trích thất bại; hóa đơn hiển thị 05/01/2027, SGD 850, “Insufficient funds” và nút Pay now. | FR-004; FR-005; BR-005; BR-008; DATA-002 |
| AC-009 | Emma có một hóa đơn trích thất bại và một hóa đơn quá hạn. | Phụ huynh của Emma mở Home. | Home chỉ hiển thị banner trích tiền thất bại. | BR-006 |
| AC-010 | Emma có 2 hóa đơn trích thất bại. | Phụ huynh của Emma mở Home. | Có một banner, nêu 2 hóa đơn; chọn banner mở Fees. | BR-006 |
| AC-011 | Hóa đơn trích thất bại chưa vào đợt thu lại. | Phụ huynh mở hóa đơn. | Hiển thị “Chưa có lịch thu lại.” và nút Pay now. | FR-006; BR-007; BR-008 |
| AC-012 | Hóa đơn trích thất bại đã vào đợt thu lại đã gửi ngân hàng, ngày 20/01/2027. | Phụ huynh mở Home và hóa đơn. | Home không có banner của hóa đơn; hóa đơn hiển thị ngày thu lại 20/01/2027, không có nút Pay now. | BR-004; BR-007; BR-009 |
| AC-013 | Hóa đơn trích thất bại SGD 850 đã trả một phần SGD 300. | Phụ huynh chọn Pay now. | PayNow mở với số tiền SGD 550. | FR-007; BR-008 |
| AC-014 | Phụ huynh đã khai báo chuyển khoản cho hóa đơn, đang chờ xác minh. | Phụ huynh mở hóa đơn. | Không có nút Pay now. | BR-008 |
| AC-015 | Hóa đơn trích thất bại vừa được trả đủ bằng PayNow. | Phụ huynh mở lại Home. | Không còn banner của hóa đơn. | BR-009 |
| AC-016 | Phụ huynh đang mở hóa đơn trích thất bại; centre vừa ghi nhận thanh toán đủ. | Phụ huynh chọn Pay now. | Không mở PayNow; hiển thị “Hóa đơn này vừa được cập nhật.” và trạng thái đã thanh toán. | VAL-003 |

# 7. Câu hỏi mở

| OQ | Người chốt | Câu hỏi | Bản nháp đang viết theo |
|---|---|---|---|
| OQ-001 | Hai Nguyen | 2nd DD là lần thu lại của dòng thất bại, hay là đợt thu các hóa đơn khác ngoài học phí? Hai tài liệu đầu vào khác nhau; phần này do BBA-218, BBA-224 mô tả. | Hiển thị ngày thu lại khi hóa đơn có trong đợt thu mới, không phụ thuộc loại đợt thu. |
| OQ-002 | Hai Nguyen | Phụ huynh trả theo từng hóa đơn hay theo Payment gộp nhiều hóa đơn? Các tài liệu Sprint 6 dùng Payment. | Theo từng hóa đơn. |
| OQ-003 | BBA | Có hiển thị nguyên văn lý do của ngân hàng, hay dùng câu dễ hiểu hơn cho từng mã lỗi? | Nguyên văn lý do của ngân hàng. |
| OQ-004 | BBA | Phụ huynh ở Malaysia có thấy khối GIRO không? | Khối GIRO chỉ hiển thị cho trẻ của centre ở Singapore. |
| OQ-005 | BBA | Phụ huynh nào của trẻ được xem GIRO: mọi người được liên kết hay chỉ người trả phí? | Mọi phụ huynh được liên kết với trẻ. |
| OQ-006 | Hai Nguyen | Xác nhận: phụ huynh chỉ thấy lần trích tiền khi đợt thu đã gửi ngân hàng, không thấy đợt thu Draft. | Như BR-003. |

# 8. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRS này |
|---|---|
| GIRO | Hình thức ngân hàng tự trích tiền từ tài khoản của phụ huynh để trả phí. |
| Mandate | Ủy quyền trích tiền giữa phụ huynh, ngân hàng và đơn vị thu phí. |
| CDA | Tài khoản Child Development Account ở Singapore, dùng để trả các khoản được phép. |
| Đợt thu (Collection batch) | Danh sách hóa đơn gửi ngân hàng để trích tiền vào một ngày. |
| Lần thu lại | Lần trích tiền sau khi lần trước thất bại. |
| PayNow | Thanh toán bằng mã QR tại Singapore. |
