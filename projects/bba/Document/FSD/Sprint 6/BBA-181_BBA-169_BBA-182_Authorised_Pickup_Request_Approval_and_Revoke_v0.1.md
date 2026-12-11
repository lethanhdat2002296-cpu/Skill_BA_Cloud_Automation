**Ủy quyền đón trẻ: tạo yêu cầu, duyệt và thu hồi**

Dự án: Busy Bees Asia SMS · Module: Parent App › Requests; Children & families › Guardians & pickup

Tính năng: BBA-181 · 4.1.4.01 Authorised pickup – create request; BBA-169 · 3.1.2.01 Authorised pickup – approve / reject parent request; BBA-182 · 4.1.4.02 Authorised pickup – revoke

Mã tài liệu: BBA-181_BBA-169_BBA-182_Authorised_Pickup_Request_Approval_and_Revoke

Phiên bản: 0.1 · Trạng thái: Chờ xác nhận · Ngày: 11/12/2026

Người soạn: Business Analysis · Người duyệt: HaiNguyen · Xác nhận: BBA

# 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 11/12/2026 | Business Analysis | Tạo tài liệu | Chờ xác nhận |

# 2. Mục tiêu và bối cảnh

Người đón trẻ là mục duy nhất trên hồ sơ trẻ cần centre duyệt (BBA-544). Phụ huynh thêm người đón trong Parents App (BBA-181). Centre Director hoặc School Admin duyệt hoặc từ chối trên SMS web (BBA-169). Chỉ người đã duyệt xuất hiện trong danh sách giáo viên dùng và danh sách chọn khi check-out (BR-ATT-005). Phụ huynh gỡ người đón bất cứ lúc nào, có hiệu lực ngay và centre được báo (BBA-182).

Ủy quyền không có ngày hiệu lực, kéo dài tới khi phụ huynh gỡ; không hỗ trợ người đón một lần (BR-PAR-026, BR-CHF-041).

# 3. Phạm vi

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Parents App: xem danh sách người đón và trạng thái, gửi yêu cầu thêm người đón, thêm lại người đã gỡ / bị từ chối, xem kết quả, gỡ người đón (BBA-181, BBA-182). SMS web: danh sách yêu cầu, tìm, lọc, sắp xếp, duyệt, từ chối có lý do, duyệt hàng loạt, danh sách người đón đã duyệt trên hồ sơ trẻ, lịch sử, xuất theo lớp; thông báo (BBA-169). | Xác minh người đón khi check-out (BBA-150). Ghi nhận bàn giao và ảnh bàn giao (BBA-73, BBA-149). Hộp duyệt trên Centre Director App (BBA-186, Phase 2). Người đón một lần, nhận diện khuôn mặt (ngoài Phase 1). Cấu hình luồng duyệt chung (BBA-53). Quan hệ phụ huynh – trẻ và quyền theo cặp (BBA-145). |

## Các item liên quan

| Mã item / Tính năng | Tên yêu cầu | Liên quan tới BBA-181 / BBA-169 / BBA-182 |
|---|---|---|
| BBA-150 · 4.4.1.04 | Authorised pickup verification | Khi check-out hiển thị người đón đã duyệt với tên, ảnh; dùng danh sách của tài liệu này. |
| BBA-73 · 3.2.1.01 | Handover recording | Người đón chỉ chọn từ danh sách người được ủy quyền; không có người lạ hay người đón một lần (BR-005 của BBA-73). |
| BBA-145 · 4.1.1.01 | Child switcher | Phụ huynh xem trẻ theo quyền cấp cho từng cặp phụ huynh – trẻ. |
| BBA-53 · 1.5.5.01 | BBA approval flows configuration | Kế hoạch S6 chuyển 3 giờ BA từ BBA-53 sang BBA-169 để tích hợp quy tắc duyệt. |
| BBA-186 · 4.3.1.04 | Approve / reject pickup, leave, medication (CD App) | Duyệt trên Centre Director App, cùng quy trình và dữ liệu với web. |
| BBA-544 | BBA input: Authorised pickup | Khách chưa trả lời: người mới chưa duyệt có được đón không; ai duyệt. |
| BBA-512 | Quy tắc NRIC / FIN / MyKad | Thu số đầy đủ; hiển thị che, còn 4 ký tự cuối. |

# 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| Parent (Parents App) | Trẻ được cấp quyền. | Xem danh sách người đón, gửi yêu cầu thêm, gỡ người đón, xem kết quả. |
| Centre Director, School Admin | Centre của mình. | Nhận thông báo, duyệt, từ chối, duyệt hàng loạt, xem lịch sử, xuất danh sách. Người duyệt cuối theo OQ-02. |
| Teacher | Lớp của mình. | Xem người đón đã duyệt kèm ảnh trên hồ sơ trẻ và màn đón; xem danh sách theo lớp. Không duyệt (BR-TCH-005). |
| Hệ thống | Trẻ, người đón, yêu cầu. | Lưu trạng thái, gửi thông báo, cập nhật danh sách dùng khi check-out, ghi lịch sử. |

# 5. Tổng quan và phân rã tính năng

| **Module** | **Tính năng** | **Mô tả** | **User Story** |
|---|---|---|---|
| **Parent App › Requests** | Xem danh sách người đón | Người đã duyệt và đang chờ, trạng thái, kết quả. | US-001 · BBA-181 |
| **Parent App › Requests** | Gửi yêu cầu thêm người đón | Ảnh, họ tên, quan hệ, NRIC/FIN, điện thoại, đồng ý điều khoản. | US-002 · BBA-181 |
| **Children & families › Pickup** | Duyệt / từ chối yêu cầu | Danh sách yêu cầu, duyệt, từ chối có lý do, duyệt hàng loạt. | US-003 · BBA-169 |
| **Children & families › Pickup** | Danh sách người đón, lịch sử, xuất | Người đã duyệt trên hồ sơ trẻ; lịch sử; xuất theo lớp. | US-004 · BBA-169 |
| **Parent App › Requests** | Thu hồi người đón | Gỡ có xác nhận, hiệu lực ngay, báo centre. | US-005 · BBA-182 |

# 6. Yêu cầu chức năng theo User Story

## 6.1 BBA-181: US-001 - Xem danh sách người đón trên Parents App

### User Story

Là phụ huynh, tôi muốn xem ai đang được đón con tôi và yêu cầu nào đang chờ, để biết người đón nào đã dùng được.

### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Hệ thống phải hiển thị danh sách người đón đã duyệt và đang chờ của trẻ, kèm trạng thái. |
| FR-002 | Hệ thống phải hiển thị kết quả yêu cầu: Approved, hoặc Rejected kèm lý do. |
| FR-003 | Hệ thống phải hiển thị yêu cầu người đón trong danh sách yêu cầu của phụ huynh, lọc được theo loại Pickup. |

### Functional Flow - Main (Luồng chính)

1\. Phụ huynh chọn trẻ và mở Authorised pickup. Hệ thống hiển thị người đón Approved và Pending với ảnh, họ tên, quan hệ, trạng thái (FR-001, BR-001).

2\. Phụ huynh mở một yêu cầu. Hệ thống hiển thị trạng thái, người quyết định, thời điểm, lý do nếu bị từ chối (FR-002).

### Functional Flow - Alternative (Luồng thay thế)

1\. Từ danh sách yêu cầu. Phụ huynh mở Requests, lọc loại Pickup; hệ thống liệt kê yêu cầu người đón với trạng thái Pending, Approved, Rejected (FR-003).

### Functional Flow - Exceptions (Luồng ngoại lệ)

1\. Trẻ chưa có người đón. Hệ thống hiển thị danh sách trống và chức năng thêm người đón (US-002).

### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-001 | Trạng thái người đón: Pending (chờ centre quyết định), Approved, Rejected, Removed. Parents App hiển thị Approved và Pending; người Rejected và Removed được gợi ý khi thêm lại (SRS Parents App 4.2). Phụ huynh chỉ thấy trẻ được cấp quyền (BBA-145). |

### Validation Rules (Quy tắc kiểm tra)

Không có.

### UI References (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-181: UI-US-001-01 - Authorised pickup (Parents App) | Prototype bba-parents.lovable.app/requests/new (SRS Parents App 4.2) |

### UI Components / Field Specification (Thành phần giao diện)

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Danh sách người đón | Danh sách thẻ | — | Approved và Pending | BR-001 | Ảnh, họ tên, quan hệ, trạng thái. |
| Chi tiết yêu cầu | Màn chi tiết | — | — | FR-002 | Trạng thái, người quyết định, thời điểm, lý do từ chối. |
| Lọc loại yêu cầu | Chọn | — | Tất cả | FR-003 | Leave, Pickup. |

### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-001 | Đọc người đón của trẻ: ảnh, họ tên, quan hệ, số giấy tờ (đã che), điện thoại, trạng thái, người quyết định, thời điểm, lý do từ chối. |

### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-001 | Trẻ Emma có bà Lim Approved, ông Tan Pending, cô Ng Removed. | Phụ huynh mở Authorised pickup của Emma. | Danh sách có bà Lim (Approved) và ông Tan (Pending); không có cô Ng. | FR-001, BR-001, DATA-001 |
| AC-002 | Yêu cầu của ông Tan bị từ chối với lý do "Ảnh không rõ mặt". | Phụ huynh mở yêu cầu. | Trạng thái Rejected, lý do, người quyết định và thời điểm hiển thị. | FR-002 |
| AC-003 | Phụ huynh có một yêu cầu nghỉ phép và một yêu cầu người đón. | Lọc Requests theo Pickup. | Chỉ yêu cầu người đón hiển thị. | FR-003 |

## 6.2 BBA-181: US-002 - Gửi yêu cầu thêm người đón

### User Story

Là phụ huynh, tôi muốn thêm người được đón con tôi kèm ảnh và giấy tờ, để centre duyệt và người đó được đón trẻ.

### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-004 | Hệ thống phải cho phụ huynh nhập ảnh, họ tên, quan hệ, số giấy tờ, số điện thoại và tick đồng ý điều khoản, rồi gửi yêu cầu. |
| FR-005 | Hệ thống phải lưu yêu cầu ở trạng thái Pending và thông báo Centre Director, School Admin. |
| FR-006 | Hệ thống phải gợi ý người đã gỡ hoặc bị từ chối để gửi lại thành yêu cầu mới. |

### Functional Flow - Main (Luồng chính)

1\. Phụ huynh chọn thêm người đón (FR-004).

2\. Phụ huynh chụp hoặc chọn ảnh, nhập họ tên, quan hệ, số giấy tờ, số điện thoại và tick đồng ý điều khoản (FR-004, BR-002, BR-003).

3\. Phụ huynh gửi. Hệ thống kiểm tra dữ liệu, lưu yêu cầu Pending, hiển thị trong danh sách và gửi thông báo in-app (web) tới Centre Director và School Admin của centre (FR-005, BR-004, VAL-001).

### Functional Flow - Alternative (Luồng thay thế)

1\. Thêm lại người cũ. Phụ huynh chọn một người đã gỡ hoặc bị từ chối trong danh sách gợi ý; hệ thống điền sẵn thông tin; phụ huynh sửa nếu cần và gửi thành yêu cầu mới (FR-006, BR-005).

### Functional Flow - Exceptions (Luồng ngoại lệ)

1\. Thiếu trường bắt buộc hoặc chưa tick điều khoản. Hệ thống không gửi và báo lỗi tại trường (VAL-001).

### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-002 | Thông tin người đón: ảnh, họ tên, quan hệ, số NRIC/FIN (Singapore) hoặc MyKad (Malaysia), số điện thoại. Phụ huynh tick đồng ý điều khoản, không ký (SRS Parents App 4.2; Parent App To-Be). Số giấy tờ lưu đầy đủ, hiển thị che còn 4 ký tự cuối (BBA-512). |
| BR-003 | Không giới hạn số người đón. Ủy quyền không có ngày hiệu lực, kéo dài tới khi gỡ. Không có người đón một lần (BR-PAR-026, BR-CHF-041). |
| BR-004 | Mỗi người đón mới cần Centre Director hoặc School Admin duyệt (BR-PAR-027). Người Pending chưa xuất hiện trong danh sách giáo viên dùng và danh sách chọn khi check-out (BR-CHF-038). Việc người Pending có được đón trước khi duyệt theo OQ-01. |
| BR-005 | Người đã gỡ hoặc bị từ chối được thêm lại bằng một yêu cầu mới (BR-CHF-040). |

### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | Thiếu ảnh, họ tên, quan hệ, số giấy tờ hoặc số điện thoại; số giấy tờ hoặc số điện thoại sai định dạng; chưa tick điều khoản. | Không gửi. Hiển thị lỗi dưới trường cần sửa. |

### UI References (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-181: UI-US-002-01 - Thêm người đón (Parents App) | Prototype bba-parents.lovable.app/requests/new; UI/UX UX 1, 9 giờ (kế hoạch S6). |

### UI Components / Field Specification (Thành phần giao diện)

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Ảnh | Chụp / chọn ảnh | Có | Trống | VAL-001 | Ảnh khuôn mặt người đón. |
| Họ tên | Văn bản | Có | Trống | VAL-001 | — |
| Quan hệ | Chọn | Có | — | VAL-001 | Danh sách quan hệ (Shared lists). |
| Số giấy tờ | Văn bản | Có | Trống | VAL-001, BR-002 | NRIC/FIN (SG), MyKad (MY). |
| Số điện thoại | Điện thoại | Có | Trống | VAL-001 | — |
| Đồng ý điều khoản | Checkbox | Có | Chưa tick | VAL-001 | Nội dung điều khoản theo OQ-04. |
| Người đã gỡ / bị từ chối | Danh sách gợi ý | — | — | FR-006 | Chọn để điền sẵn. |
| Gửi | Nút | — | — | VAL-001 | Lưu Pending. |

### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-002 | Lưu yêu cầu: trẻ, phụ huynh gửi, ảnh, họ tên, quan hệ, loại và số giấy tờ (đầy đủ), số điện thoại, đồng ý điều khoản, thời điểm gửi, trạng thái Pending, yêu cầu gốc nếu là thêm lại. |

### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-004 | Phụ huynh của Emma, centre Singapore. | Nhập đủ ảnh, họ tên, quan hệ, NRIC, điện thoại, tick điều khoản và gửi. | Yêu cầu Pending hiển thị trong danh sách; Centre Director và School Admin nhận thông báo in-app trên web. | FR-004, FR-005, BR-002, DATA-002 |
| AC-005 | Như AC-004. | Gửi mà chưa tick điều khoản. | Không gửi; lỗi hiển thị dưới ô điều khoản. | VAL-001 |
| AC-006 | Emma đã có 5 người Approved. | Gửi người thứ 6. | Yêu cầu được nhận, không có giới hạn số người. | BR-003 |
| AC-007 | Ông Tan bị từ chối. | Chọn ông Tan trong danh sách gợi ý và gửi lại. | Một yêu cầu mới Pending được tạo; yêu cầu cũ giữ trạng thái Rejected. | FR-006, BR-005 |
| AC-008 | Ông Tan đang Pending. | Giáo viên mở danh sách người đón của Emma. | Ông Tan không có trong danh sách. | BR-004 |

## 6.3 BBA-169: US-003 - Duyệt hoặc từ chối yêu cầu người đón

### User Story

Là Centre Director hoặc School Admin, tôi muốn xem các yêu cầu người đón và duyệt hoặc từ chối có lý do, để chỉ người đã kiểm tra mới được đón trẻ.

### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-007 | Hệ thống phải hiển thị danh sách người đón theo trẻ với ảnh, họ tên, quan hệ, điện thoại, trạng thái; tìm theo tên người đón, tên trẻ, điện thoại; lọc theo centre và trạng thái; sắp xếp cũ nhất trước; phân trang 20 / 50 / 100. |
| FR-008 | Hệ thống phải cho duyệt một yêu cầu, từ chối có lý do bắt buộc, và duyệt hàng loạt nhiều yêu cầu Pending. |
| FR-009 | Hệ thống phải thông báo phụ huynh (push + in-app) khi yêu cầu được duyệt hoặc bị từ chối. |

### Functional Flow - Main (Luồng chính)

1\. Centre Director mở thông báo yêu cầu mới hoặc mở Children & families › Pickup, lọc trạng thái Pending (FR-007, BR-006).

2\. Centre Director mở yêu cầu, xem ảnh, họ tên, quan hệ, giấy tờ, điện thoại, trẻ và phụ huynh gửi (FR-007).

3\. Centre Director chọn Approve. Hệ thống chuyển người đón sang Approved, thêm vào danh sách dùng khi check-out và danh sách giáo viên, thông báo phụ huynh (FR-008, FR-009, BR-007).

### Functional Flow - Alternative (Luồng thay thế)

1\. Từ chối. Centre Director chọn Reject, nhập lý do. Hệ thống chuyển sang Rejected và thông báo phụ huynh kèm lý do (FR-008, FR-009, BR-008).

2\. Duyệt hàng loạt. Centre Director chọn nhiều yêu cầu Pending và Approve. Hệ thống duyệt từng yêu cầu và thông báo từng phụ huynh (FR-008, BR-007).

### Functional Flow - Exceptions (Luồng ngoại lệ)

1\. Từ chối không có lý do, hoặc yêu cầu không còn Pending (phụ huynh đã gỡ, người khác đã quyết định). Hệ thống không lưu và báo lỗi (VAL-002).

### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-006 | Centre Director và School Admin của centre nhận thông báo in-app (web) khi phụ huynh thêm người đón. Danh sách chỉ gồm trẻ của centre trong phạm vi người dùng. |
| BR-007 | Centre Director hoặc School Admin duyệt (BR-CHF-037); Plane ghi "CD or delegate". Duyệt xong, người đón có hiệu lực đón ngay. Người duyệt cuối và việc dùng luồng duyệt BBA-53 theo OQ-02. |
| BR-008 | Từ chối bắt buộc có lý do. Phụ huynh thêm lại được bằng yêu cầu mới (BR-CHF-037, BR-CHF-040). |

### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-002 | Từ chối không nhập lý do; yêu cầu không còn Pending khi lưu; người dùng không có quyền duyệt ở centre của trẻ. | Không lưu. Hiển thị lỗi; với yêu cầu không còn Pending thì tải lại trạng thái hiện tại. |

### UI References (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-169: UI-US-003-01 - Pickup list và duyệt yêu cầu (SMS web) | Prototype bba-sms-crm.lovable.app/records/pickup (SRS Children & Families 1.5) |

### UI Components / Field Specification (Thành phần giao diện)

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Tìm kiếm | Ô tìm | Không | Trống | FR-007 | Tên người đón, tên trẻ, điện thoại. |
| Lọc | Centre, trạng thái | Không | Centre trong phạm vi; mọi trạng thái | FR-007 | Pending, Approved, Rejected, Removed. |
| Danh sách | Bảng | — | Cũ nhất trước; 20 dòng | FR-007 | Trẻ, ảnh, họ tên, quan hệ, điện thoại, trạng thái; "1-20 of N". |
| Approve | Nút | — | Chỉ với Pending | BR-007 | Duyệt một yêu cầu. |
| Reject | Nút + lý do | Lý do bắt buộc | Chỉ với Pending | VAL-002, BR-008 | — |
| Bulk approve | Chọn nhiều + nút | — | Chỉ chọn được Pending | FR-008 | Duyệt nhiều yêu cầu. |

### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-003 | Lưu quyết định: trạng thái mới, người quyết định, thời điểm, lý do từ chối. Ghi thông báo đã gửi. |

### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-009 | Bà Lim là yêu cầu Pending của Emma. | School Admin chọn Approve. | Bà Lim chuyển Approved; giáo viên thấy bà Lim kèm ảnh trên danh sách người đón; phụ huynh nhận push và in-app. | FR-008, FR-009, BR-007, DATA-003 |
| AC-010 | Ông Tan Pending. | Centre Director chọn Reject không nhập lý do. | Không lưu; lỗi yêu cầu nhập lý do. | VAL-002, BR-008 |
| AC-011 | Ông Tan Pending. | Centre Director Reject với lý do "Ảnh không rõ mặt". | Ông Tan chuyển Rejected; phụ huynh nhận thông báo kèm lý do. | FR-008, FR-009, BR-008 |
| AC-012 | Có 3 yêu cầu Pending ở centre A. | Chọn cả 3 và Bulk approve. | Cả 3 chuyển Approved; mỗi phụ huynh nhận thông báo. | FR-008 |
| AC-013 | Danh sách có yêu cầu gửi ngày 01/1, 03/1, 02/1. | Mở danh sách. | Thứ tự 01/1, 02/1, 03/1; tìm theo điện thoại trả đúng người. | FR-007 |
| AC-014 | Phụ huynh gỡ yêu cầu ông Tan khi Centre Director đang mở. | Centre Director chọn Approve. | Không lưu; trạng thái hiện tại (Removed) hiển thị. | VAL-002 |
| AC-015 | Phụ huynh thêm người đón ở centre A. | Hệ thống xử lý yêu cầu. | Centre Director và School Admin centre A nhận thông báo in-app; người dùng centre B không thấy yêu cầu. | BR-006 |

## 6.4 BBA-169: US-004 - Danh sách người đón đã duyệt, lịch sử và xuất theo lớp

### User Story

Là Centre Director, tôi muốn xem người đón đã duyệt trên hồ sơ trẻ, lịch sử thêm / duyệt / từ chối / gỡ, và xuất danh sách theo lớp, để giáo viên dùng khi trả trẻ và centre có bằng chứng khi cần.

### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-010 | Hệ thống phải hiển thị người đón đã duyệt kèm ảnh trên tab Pickup của hồ sơ trẻ và trên màn đón của giáo viên. |
| FR-011 | Hệ thống phải hiển thị lịch sử: ai thêm, duyệt, từ chối, gỡ và khi nào. |
| FR-012 | Hệ thống phải xuất danh sách người đón đã duyệt theo lớp. |

### Functional Flow - Main (Luồng chính)

1\. Người dùng mở hồ sơ trẻ › Pickup. Hệ thống hiển thị người đón Approved với ảnh, họ tên, quan hệ, điện thoại (FR-010, BR-009).

2\. Người dùng mở lịch sử. Hệ thống liệt kê thao tác thêm, duyệt, từ chối, gỡ với người thực hiện và thời điểm (FR-011).

### Functional Flow - Alternative (Luồng thay thế)

1\. Xuất theo lớp. Người dùng chọn lớp và xuất; hệ thống tạo danh sách người đón Approved của từng trẻ trong lớp (FR-012, BR-010).

### Functional Flow - Exceptions (Luồng ngoại lệ)

1\. Trẻ chưa có người đón Approved. Tab Pickup hiển thị danh sách trống (FR-010).

### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-009 | Chỉ người Approved xuất hiện trong danh sách giáo viên dùng; Pending và Removed không bao giờ hiển thị cho giáo viên (BR-CHF-038, BR-TCH-016). Check-out chỉ chọn người trong danh sách Approved (BR-ATT-005). |
| BR-010 | Xuất danh sách theo lớp dùng cho Teacher và School Admin (SRS Children & Families 7). Số giấy tờ trong file xuất đã che; file không chứa trường người dùng không được xem (BR-GEN-012). |

### Validation Rules (Quy tắc kiểm tra)

Không có.

### UI References (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-169: UI-US-004-01 - Hồ sơ trẻ › Pickup | Tab Pickup trên hồ sơ trẻ (SRS Children & Families 1.1) |

### UI Components / Field Specification (Thành phần giao diện)

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Người đón đã duyệt | Danh sách thẻ | — | Approved | BR-009 | Ảnh, họ tên, quan hệ, điện thoại. |
| Lịch sử | Bảng | — | Mới nhất trước | FR-011 | Thao tác, người thực hiện, thời điểm, lý do. |
| Xuất theo lớp | Nút | — | — | BR-010 | Danh sách Approved của từng trẻ trong lớp. |

### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-004 | Ghi lịch sử mỗi thao tác: thêm, duyệt, từ chối, gỡ; người thực hiện, thời điểm, lý do. Ghi log việc xuất file (SRS General). |

### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-016 | Emma có bà Lim Approved, ông Tan Pending. | Giáo viên mở hồ sơ Emma › Pickup. | Chỉ bà Lim hiển thị kèm ảnh. | FR-010, BR-009 |
| AC-017 | Bà Lim được thêm, duyệt, sau đó bị gỡ. | Mở lịch sử. | Ba dòng thêm, duyệt, gỡ với người thực hiện và thời điểm. | FR-011, DATA-004 |
| AC-018 | Lớp K1 có 10 trẻ. | School Admin xuất danh sách người đón lớp K1. | File có người đón Approved của từng trẻ, số giấy tờ đã che. | FR-012, BR-010 |

## 6.5 BBA-182: US-005 - Thu hồi người đón

### User Story

Là phụ huynh, tôi muốn gỡ một người khỏi danh sách đón ngay lập tức, để người đó không còn đón được con tôi.

### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-013 | Hệ thống phải cho phụ huynh gỡ người đón sau khi xác nhận. |
| FR-014 | Hệ thống phải gỡ người đó khỏi danh sách dùng khi check-out ngay, và thông báo Centre Director, School Admin. |

### Functional Flow - Main (Luồng chính)

1\. Phụ huynh mở Authorised pickup, chọn người đón và chọn gỡ (FR-013).

2\. Hệ thống hỏi xác nhận. Phụ huynh xác nhận (FR-013).

3\. Hệ thống chuyển người đón sang Removed, gỡ khỏi danh sách giáo viên và danh sách chọn khi check-out ngay, gửi thông báo in-app (web) tới Centre Director và School Admin (FR-014, BR-011).

### Functional Flow - Alternative (Luồng thay thế)

1\. Gỡ yêu cầu đang Pending. Phụ huynh gỡ một người đang Pending; hệ thống chuyển yêu cầu sang Removed và centre không còn thấy yêu cầu chờ duyệt (FR-013, BR-011).

### Functional Flow - Exceptions (Luồng ngoại lệ)

1\. Phụ huynh huỷ ở bước xác nhận. Hệ thống không thay đổi gì.

### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-011 | Phụ huynh gỡ người đón bất cứ lúc nào, không cần duyệt, hiệu lực ngay; centre được thông báo (BR-CHF-039, BR-PAR-028). Người đã gỡ được thêm lại bằng yêu cầu mới (BR-005). |

### Validation Rules (Quy tắc kiểm tra)

Không có.

### UI References (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-182: UI-US-005-01 - Gỡ người đón (Parents App) | Prototype bba-parents.lovable.app (SRS Parents App 4.2) |

### UI Components / Field Specification (Thành phần giao diện)

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Gỡ người đón | Nút | — | Hiện với Approved và Pending | FR-013 | Mở hộp xác nhận. |
| Hộp xác nhận | Hộp thoại | — | — | FR-013 | Xác nhận / Huỷ. |

### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-005 | Lưu trạng thái Removed, phụ huynh gỡ, thời điểm; ghi lịch sử theo DATA-004. |

### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-019 | Bà Lim Approved cho Emma. | Phụ huynh gỡ bà Lim và xác nhận. | Bà Lim rời danh sách ngay; khi check-out không chọn được bà Lim; Centre Director và School Admin nhận thông báo. | FR-013, FR-014, BR-011, DATA-005 |
| AC-020 | Như AC-019. | Phụ huynh chọn Huỷ ở hộp xác nhận. | Bà Lim vẫn Approved. | FR-013 |
| AC-021 | Ông Tan Pending. | Phụ huynh gỡ ông Tan. | Yêu cầu chuyển Removed và không còn trong danh sách chờ duyệt của centre. | FR-014, BR-011 |

# 7. Câu hỏi mở

| Mã câu hỏi | Cần quyết định |
|---|---|
| OQ-01 | Người đón mới khi còn Pending có được đón trẻ không, hay phải duyệt trước lần đón đầu (BBA-544; Plane BBA-169 ghi là quyết định của BBA)? SRS Children & Families quy định duyệt trước; Parent App To-Be còn để ngỏ. Tài liệu đang theo SRS. |
| OQ-02 | Ai duyệt: chỉ Centre Director, hay cả School Admin / Centre Admin / Senior Teacher được uỷ quyền (BBA-544)? SRS ghi Centre Director hoặc School Admin; Plane ghi "CD or delegate". Yêu cầu có đi qua luồng duyệt cấu hình ở BBA-53 không? |
| OQ-03 | Plane BBA-181 ghi hiệu lực "standing hoặc date-bound"; SRS không có ngày hiệu lực. Tài liệu theo SRS (user chốt 11/12/2026). BBA xác nhận lại khi trả lời BBA-544. |
| OQ-04 | Nội dung điều khoản phụ huynh tick khi thêm người đón. |
| OQ-05 | Phụ huynh nào được gửi / gỡ người đón: mọi người giám hộ có quyền với trẻ (BBA-145) hay chỉ liên hệ chính? Form Taidii hiện có Email cho người đón; có cần thêm trường Email không? |

# 8. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRS này |
|---|---|
| Người đón (Authorised pickup person) | Người được phụ huynh ủy quyền đón trẻ và được centre duyệt. |
| Pending / Approved / Rejected / Removed | Chờ duyệt / Đã duyệt / Bị từ chối / Đã gỡ. |
| Duyệt hàng loạt | Duyệt nhiều yêu cầu Pending trong một thao tác. |
| NRIC/FIN, MyKad | Giấy tờ tuỳ thân Singapore, Malaysia; hiển thị che còn 4 ký tự cuối. |

# 9. Phụ lục

## 9.1 Thông báo

| Thông báo | Người nhận | Kênh | Khi |
|---|---|---|---|
| New pickup request | Centre Director, School Admin | In-app (web) | Phụ huynh thêm người đón |
| Pickup request result | Phụ huynh gửi yêu cầu | Push + in-app | Yêu cầu được duyệt hoặc bị từ chối |
| Pickup person removed | Centre Director, School Admin | In-app (web) | Phụ huynh gỡ người đón |

## 9.2 Chuyển trạng thái

| Từ | Thao tác | Sang |
|---|---|---|
| — | Phụ huynh gửi yêu cầu | Pending |
| Pending | Centre Director / School Admin duyệt | Approved |
| Pending | Centre Director / School Admin từ chối có lý do | Rejected |
| Pending, Approved | Phụ huynh gỡ | Removed |
| Rejected, Removed | Phụ huynh gửi lại | Yêu cầu mới Pending |
