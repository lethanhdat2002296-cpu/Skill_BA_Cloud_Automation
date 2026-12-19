**[FRS-S6-05] Ủy quyền đón trẻ**

Dự án: Busy Bees Asia SMS     Module: ==Parents App › Requests, hồ sơ trẻ; SMS web › Children & families › Pickup==
Tính năng: BBA-181 · 4.1.4.01 Authorised pickup – create request; BBA-169 · 3.1.2.01 Authorised pickup – approve / reject parent request; BBA-182 · 4.1.4.02 Authorised pickup – revoke

Mã tài liệu: FRS-S6-05_BBA-181_BBA-169_BBA-182
Phiên bản: 0.1     Trạng thái: Chờ xác nhận     Ngày: 14/12/2026

Người soạn: Business Analysis     Người duyệt: Hai Nguyen     Xác nhận: BBA

# 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 14/12/2026 | Business Analysis | Tạo tài liệu. | Chờ xác nhận |

# 2. Mục tiêu và bối cảnh

Người đón trẻ là mục duy nhất trên hồ sơ trẻ cần centre duyệt (BBA-544). ==Phụ huynh thêm người đón trong Parents App từ Requests hoặc từ hồ sơ trẻ, mỗi yêu cầu cho một trẻ (BBA-181).== Centre Director hoặc School Admin duyệt hoặc từ chối trên SMS web (BBA-169). Chỉ người đã duyệt xuất hiện trong danh sách giáo viên dùng và danh sách chọn khi check-out (BR-ATT-005). Phụ huynh gỡ người đón bất cứ lúc nào, có hiệu lực ngay và centre được báo (BBA-182).

==Khi phụ huynh không tự thêm được trên Parents App, phụ huynh gọi tới giáo viên hoặc centre. Centre Director hoặc School Admin thêm, sửa hoặc xoá người đón trên SMS web thay phụ huynh; mọi thao tác được ghi lịch sử.==

==Tài liệu chia hai phần: Parents App (mục 6.1 đến 6.3) và SMS web (mục 6.4 đến 6.6).==

Ủy quyền không có ngày hiệu lực, kéo dài tới khi phụ huynh gỡ; không hỗ trợ người đón một lần (BR-PAR-026, BR-CHF-041).

# 3. Phạm vi

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Parents App: xem danh sách người đón và trạng thái, gửi yêu cầu thêm người đón ==từ Requests hoặc hồ sơ trẻ==, thêm lại người đã gỡ / bị từ chối, xem kết quả, gỡ người đón (BBA-181, BBA-182). SMS web: danh sách yêu cầu, tìm, lọc, sắp xếp, duyệt, từ chối có lý do, duyệt hàng loạt, ==thêm, sửa, xoá người đón thay phụ huynh==, danh sách người đón đã duyệt trên hồ sơ trẻ, lịch sử, xuất theo lớp; thông báo (BBA-169). | Xác minh người đón khi check-out. Ghi nhận bàn giao và ảnh bàn giao. Hộp duyệt trên Centre Director App (Phase 2). Người đón một lần, nhận diện khuôn mặt (ngoài Phase 1). Cấu hình luồng duyệt chung. Quan hệ phụ huynh – trẻ và quyền theo cặp. |

## Các item liên quan

| Mã item / Tính năng | Tên yêu cầu | Liên quan tới BBA-181 / BBA-169 / BBA-182 |
|---|---|---|
| BBA-181 · 4.1.4.01 | Authorised pickup – create request | Cần có trước cho BBA-169 và BBA-182 (hoàn tất trước khi BA bắt đầu item phụ thuộc). |
| BBA-169 · 3.1.2.01 | Authorised pickup – approve / reject parent request | Cần có trước cho BBA-182. |

# 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| Parent (Parents App) | Trẻ được cấp quyền. | ==Xem danh sách người đón, gửi yêu cầu thêm từ Requests hoặc hồ sơ trẻ, gỡ người đón, xem kết quả.== |
| Centre Director, School Admin | Centre của mình. | ==Nhận thông báo, duyệt, từ chối, duyệt hàng loạt, thêm, sửa, xoá người đón thay phụ huynh, xem lịch sử, xuất danh sách.== |
| Teacher | Lớp của mình. | Xem người đón đã duyệt kèm ảnh trên hồ sơ trẻ và màn đón; xem danh sách theo lớp. Không duyệt (BR-TCH-005). |
| Hệ thống | Trẻ, người đón, yêu cầu. | Lưu trạng thái, gửi thông báo, cập nhật danh sách dùng khi check-out, ghi lịch sử. |

# 5. Tổng quan và phân rã tính năng

| **Module** | **Tính năng** | **Mô tả** | **User Story** |
|---|---|---|---|
| **Parents App** | Xem danh sách người đón | Người đã duyệt và đang chờ, trạng thái, kết quả. | US-001 · BBA-181 |
| **Parents App** | Gửi yêu cầu thêm người đón | ==Từ Requests hoặc hồ sơ trẻ; ảnh, họ tên, quan hệ, NRIC/FIN, điện thoại, đồng ý điều khoản.== | US-002 · BBA-181 |
| **Parents App** | Thu hồi người đón | Gỡ có xác nhận, hiệu lực ngay, báo centre. | ==US-003== · BBA-182 |
| **SMS web** | Duyệt / từ chối yêu cầu | Danh sách yêu cầu, duyệt, từ chối có lý do, duyệt hàng loạt. | ==US-004== · BBA-169 |
| **SMS web** | ==Thêm, sửa, xoá người đón thay phụ huynh== | ==Thêm người đón có trạng thái Approved, bổ sung ảnh sau, sửa, xoá; ghi lịch sử.== | ==US-005 · BBA-169== |
| **SMS web** | Danh sách người đón, lịch sử, xuất | Người đã duyệt trên hồ sơ trẻ; lịch sử; xuất theo lớp. | ==US-006== · BBA-169 |

# 6. Yêu cầu chức năng theo User Story

## 6.1 BBA-181: US-001 - ==Parents App: Xem danh sách người đón==

### User Story

Là phụ huynh, tôi muốn xem ai đang được đón con tôi và yêu cầu nào đang chờ, để biết người đón nào đã dùng được.

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Hệ thống phải hiển thị danh sách người đón đã duyệt và đang chờ của trẻ, kèm trạng thái. |
| FR-002 | Hệ thống phải hiển thị kết quả yêu cầu: Approved, hoặc Rejected kèm lý do. |
| FR-003 | Hệ thống phải hiển thị yêu cầu người đón trong danh sách yêu cầu của phụ huynh, lọc được theo loại Pickup. |

### Functional Flow - Main

1\. ==Phụ huynh mở hồ sơ trẻ › Authorised pickup.== Hệ thống hiển thị người đón Approved và Pending với ảnh, họ tên, quan hệ, trạng thái (FR-001, BR-001).

2\. Phụ huynh mở một yêu cầu. Hệ thống hiển thị trạng thái, người quyết định, thời điểm, lý do nếu bị từ chối (FR-002).

### Functional Flow - Alternative

1\. Từ danh sách yêu cầu. Phụ huynh mở Requests, lọc loại Pickup; hệ thống liệt kê yêu cầu người đón với trạng thái Pending, Approved, Rejected (FR-003).

### Functional Flow - Exceptions

1\. Trẻ chưa có người đón. Hệ thống hiển thị danh sách trống và chức năng thêm người đón (US-002).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-001 | Trạng thái người đón: Pending (chờ centre quyết định), Approved, Rejected, Removed. Parents App hiển thị Approved và Pending; người Rejected và Removed được gợi ý khi thêm lại (SRS Parents App 4.2). Phụ huynh chỉ thấy trẻ được cấp quyền. ==Danh sách gồm cả người đón do centre thêm trên SMS web (US-005).== |

### Validation Rules

Không có.

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-181: UI-US-001-01 - Authorised pickup (Parents App) | Prototype bba-parents.lovable.app/requests/new (SRS Parents App 4.2) |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Danh sách người đón | Danh sách thẻ | — | Approved và Pending | BR-001 | Ảnh, họ tên, quan hệ, trạng thái. |
| Chi tiết yêu cầu | Màn chi tiết | — | — | FR-002 | Trạng thái, người quyết định, thời điểm, lý do từ chối. |
| Lọc loại yêu cầu | Chọn | — | Tất cả | FR-003 | Leave, Pickup. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-001 | Đọc người đón của trẻ: ảnh, họ tên, quan hệ, số giấy tờ (đã che), điện thoại, trạng thái, người quyết định, thời điểm, lý do từ chối. |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-001 | Trẻ Emma có bà Lim Approved, ông Tan Pending, cô Ng Removed. | Phụ huynh mở Authorised pickup của Emma. | Danh sách có bà Lim (Approved) và ông Tan (Pending); không có cô Ng. | FR-001, BR-001, DATA-001 |
| AC-002 | Yêu cầu của ông Tan bị từ chối với lý do "Ảnh không rõ mặt". | Phụ huynh mở yêu cầu. | Trạng thái Rejected, lý do, người quyết định và thời điểm hiển thị. | FR-002 |
| AC-003 | Phụ huynh có một yêu cầu nghỉ phép và một yêu cầu người đón. | Lọc Requests theo Pickup. | Chỉ yêu cầu người đón hiển thị. | FR-003 |

## 6.2 BBA-181: US-002 - ==Parents App: Gửi yêu cầu thêm người đón==

### User Story

Là phụ huynh, tôi muốn thêm người được đón con tôi kèm ảnh và giấy tờ, để centre duyệt và người đó được đón trẻ.

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-004 | ==Hệ thống phải cho phụ huynh thêm người đón từ Requests và từ hồ sơ trẻ.== |
| FR-005 | Hệ thống phải cho phụ huynh nhập ảnh, họ tên, quan hệ, số giấy tờ, số điện thoại và tick đồng ý điều khoản, rồi gửi yêu cầu. |
| FR-006 | Hệ thống phải lưu yêu cầu ở trạng thái Pending và thông báo Centre Director, School Admin. |
| FR-007 | Hệ thống phải gợi ý người đã gỡ hoặc bị từ chối để gửi lại thành yêu cầu mới. |

### Functional Flow - Main

1\. ==Phụ huynh chọn thêm người đón từ Requests và chọn một trẻ, hoặc từ hồ sơ trẻ (trẻ được chọn sẵn) (FR-004, BR-002).==

2\. Phụ huynh chụp hoặc chọn ảnh, nhập họ tên, quan hệ, số giấy tờ, số điện thoại và tick đồng ý điều khoản (FR-005, BR-003, BR-004).

3\. Phụ huynh gửi. Hệ thống kiểm tra dữ liệu, lưu yêu cầu Pending, hiển thị trong danh sách và gửi thông báo in-app (web) tới Centre Director và School Admin của centre (FR-006, BR-005, ==BR-007==, VAL-001).

### Functional Flow - Alternative

1\. Thêm lại người cũ. Phụ huynh chọn một người đã gỡ hoặc bị từ chối trong danh sách gợi ý; hệ thống điền sẵn thông tin; phụ huynh sửa nếu cần và gửi thành yêu cầu mới (FR-007, BR-006).

2\. ==Cùng người đón cho nhiều trẻ. Phụ huynh có hai trẻ muốn bà Lim đón cả hai. Phụ huynh gửi một yêu cầu cho trẻ thứ nhất, rồi gửi một yêu cầu khác cho trẻ thứ hai (BR-002).==

### Functional Flow - Exceptions

1\. ==Thiếu trường bắt buộc, chưa tick điều khoản, hoặc người này đã có trong danh sách người đón của trẻ. Hệ thống không gửi và báo lỗi tại trường (VAL-001).==

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-002 | ==Mỗi yêu cầu người đón gắn với một trẻ. Phụ huynh có nhiều trẻ dùng chung một người đón phải gửi yêu cầu riêng cho từng trẻ. Thêm từ hồ sơ trẻ thì trẻ đó được chọn sẵn; thêm từ Requests thì phụ huynh chọn một trẻ.== |
| BR-003 | Thông tin người đón: ảnh, họ tên, quan hệ, số NRIC/FIN (Singapore) hoặc MyKad (Malaysia), số điện thoại. Phụ huynh tick đồng ý điều khoản, không ký (SRS Parents App 4.2; Parent App To-Be). Số giấy tờ lưu đầy đủ, hiển thị che còn 4 ký tự cuối (BBA-512). |
| BR-004 | Không giới hạn số người đón. Ủy quyền không có ngày hiệu lực, kéo dài tới khi gỡ. Không có người đón một lần (BR-PAR-026, BR-CHF-041). |
| BR-005 | ==Mỗi người đón mới do phụ huynh gửi cần Centre Director hoặc School Admin duyệt (BR-PAR-027). Người Pending chưa xuất hiện trong danh sách giáo viên dùng và danh sách chọn khi check-out (BR-CHF-038).== |
| BR-006 | Người đã gỡ hoặc bị từ chối được thêm lại bằng một yêu cầu mới (BR-CHF-040). |
| BR-007 | ==Một trẻ không có hai người đón Pending hoặc Approved cùng số giấy tờ. Quy tắc áp dụng cho cả Parents App và SMS web.== |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | ==Chưa chọn trẻ; thiếu ảnh, họ tên, quan hệ, số giấy tờ hoặc số điện thoại; số giấy tờ hoặc số điện thoại sai định dạng; chưa tick điều khoản; số giấy tờ trùng người đón Pending hoặc Approved của trẻ (BR-007).== | ==Không gửi. Hiển thị lỗi dưới trường cần sửa; với số giấy tờ trùng, hiển thị "Người này đã có trong danh sách người đón của trẻ."== |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-181: UI-US-002-01 - Thêm người đón (Parents App) | Prototype bba-parents.lovable.app/requests/new; UI/UX UX 1, 9 giờ (kế hoạch S6). |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| ==Thêm người đón== | ==Nút trên Requests và trên hồ sơ trẻ › Authorised pickup== | — | — | ==FR-004== | ==Mở form thêm người đón.== |
| ==Trẻ== | ==Chọn một== | ==Có== | ==Trẻ đang xem khi mở từ hồ sơ trẻ; trống khi mở từ Requests== | ==BR-002, VAL-001== | ==Chỉ trẻ phụ huynh được cấp quyền.== |
| Ảnh | Chụp / chọn ảnh | Có | Trống | VAL-001 | Ảnh khuôn mặt người đón. |
| Họ tên | Văn bản | Có | Trống | VAL-001 | — |
| Quan hệ | Chọn | Có | — | VAL-001 | Danh sách quan hệ (Shared lists). |
| Số giấy tờ | Văn bản | Có | Trống | VAL-001, BR-003, ==BR-007== | NRIC/FIN (SG), MyKad (MY). |
| Số điện thoại | Điện thoại | Có | Trống | VAL-001 | — |
| Đồng ý điều khoản | Checkbox | Có | Chưa tick | VAL-001 | ==Hiển thị nội dung điều khoản; phụ huynh tick để đồng ý.== |
| Người đã gỡ / bị từ chối | Danh sách gợi ý | — | — | FR-007 | Chọn để điền sẵn. |
| Gửi | Nút | — | — | VAL-001 | Lưu Pending. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-002 | Lưu yêu cầu: trẻ, phụ huynh gửi, ảnh, họ tên, quan hệ, loại và số giấy tờ (đầy đủ), số điện thoại, đồng ý điều khoản, thời điểm gửi, trạng thái Pending, yêu cầu gốc nếu là thêm lại, ==nguồn tạo Parents App==. |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-004 | Phụ huynh của Emma, centre Singapore. | Nhập đủ ảnh, họ tên, quan hệ, NRIC, điện thoại, tick điều khoản và gửi. | Yêu cầu Pending hiển thị trong danh sách; Centre Director và School Admin nhận thông báo in-app trên web. | FR-005, FR-006, BR-003, DATA-002 |
| AC-005 | Như AC-004. | Gửi mà chưa tick điều khoản. | Không gửi; lỗi hiển thị dưới ô điều khoản. | VAL-001 |
| AC-006 | Emma đã có 5 người Approved. | Gửi người thứ 6. | Yêu cầu được nhận, không có giới hạn số người. | BR-004 |
| AC-007 | Ông Tan bị từ chối. | Chọn ông Tan trong danh sách gợi ý và gửi lại. | Một yêu cầu mới Pending được tạo; yêu cầu cũ giữ trạng thái Rejected. | FR-007, BR-006 |
| AC-008 | Ông Tan đang Pending. | Giáo viên mở danh sách người đón của Emma. | Ông Tan không có trong danh sách. | BR-005 |
| AC-009 | ==Phụ huynh đang xem hồ sơ của Emma.== | ==Chọn Thêm người đón.== | ==Form mở với Trẻ là Emma.== | ==FR-004, BR-002== |
| AC-010 | ==Phụ huynh có hai trẻ Emma và Liam.== | ==Từ Requests thêm bà Lim, chọn trẻ Emma và gửi.== | ==Chỉ Emma có yêu cầu bà Lim Pending; danh sách người đón của Liam không có bà Lim. Muốn bà Lim đón Liam, phụ huynh gửi thêm một yêu cầu cho Liam.== | ==FR-004, BR-002== |
| AC-011 | ==Bà Lim (NRIC S1234567A) đang Approved cho Emma.== | ==Phụ huynh gửi yêu cầu mới cho Emma với NRIC S1234567A.== | ==Không gửi; hiển thị "Người này đã có trong danh sách người đón của trẻ."== | ==BR-007, VAL-001== |

## 6.3 BBA-182: US-003 - ==Parents App: Thu hồi người đón==

### User Story

Là phụ huynh, tôi muốn gỡ một người khỏi danh sách đón ngay lập tức, để người đó không còn đón được con tôi.

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-008 | Hệ thống phải cho phụ huynh gỡ người đón sau khi xác nhận. |
| FR-009 | Hệ thống phải gỡ người đó khỏi danh sách dùng khi check-out ngay, và thông báo Centre Director, School Admin. |

### Functional Flow - Main

1\. Phụ huynh mở Authorised pickup, chọn người đón và chọn gỡ (FR-008).

2\. Hệ thống hỏi xác nhận. Phụ huynh xác nhận (FR-008).

3\. Hệ thống chuyển người đón sang Removed, gỡ khỏi danh sách giáo viên và danh sách chọn khi check-out ngay, gửi thông báo in-app (web) tới Centre Director và School Admin (FR-009, BR-008).

### Functional Flow - Alternative

1\. Gỡ yêu cầu đang Pending. Phụ huynh gỡ một người đang Pending; hệ thống chuyển yêu cầu sang Removed và centre không còn thấy yêu cầu chờ duyệt (FR-008, BR-008).

### Functional Flow - Exceptions

1\. Phụ huynh huỷ ở bước xác nhận. Hệ thống không thay đổi gì.

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-008 | Phụ huynh gỡ người đón bất cứ lúc nào, không cần duyệt, hiệu lực ngay; centre được thông báo (BR-CHF-039, BR-PAR-028). Người đã gỡ được thêm lại bằng yêu cầu mới (BR-006). ==Phụ huynh gỡ được cả người đón do centre thêm trên SMS web.== |

### Validation Rules

Không có.

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-182: UI-US-003-01 - Gỡ người đón (Parents App) | Prototype bba-parents.lovable.app (SRS Parents App 4.2) |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Gỡ người đón | Nút | — | Hiện với Approved và Pending | FR-008 | Mở hộp xác nhận. |
| Hộp xác nhận | Hộp thoại | — | — | FR-008 | Xác nhận / Huỷ. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-003 | Lưu trạng thái Removed, phụ huynh gỡ, thời điểm; ghi lịch sử theo DATA-006. |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-012 | Bà Lim Approved cho Emma. | Phụ huynh gỡ bà Lim và xác nhận. | Bà Lim rời danh sách ngay; khi check-out không chọn được bà Lim; Centre Director và School Admin nhận thông báo. | FR-008, FR-009, BR-008, DATA-003 |
| AC-013 | Như AC-012. | Phụ huynh chọn Huỷ ở hộp xác nhận. | Bà Lim vẫn Approved. | FR-008 |
| AC-014 | Ông Tan Pending. | Phụ huynh gỡ ông Tan. | Yêu cầu chuyển Removed và không còn trong danh sách chờ duyệt của centre. | ==FR-008==, BR-008 |

## 6.4 BBA-169: US-004 - ==SMS web: Duyệt hoặc từ chối yêu cầu người đón==

### User Story

Là Centre Director hoặc School Admin, tôi muốn xem các yêu cầu người đón và duyệt hoặc từ chối có lý do, để chỉ người đã kiểm tra mới được đón trẻ.

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-010 | ==Hệ thống phải hiển thị danh sách người đón theo trẻ với ảnh, họ tên, quan hệ, điện thoại, trạng thái, và cho tìm, lọc, sắp xếp, phân trang.== |
| FR-011 | Hệ thống phải cho duyệt một yêu cầu, từ chối có lý do bắt buộc, và duyệt hàng loạt nhiều yêu cầu Pending. |
| FR-012 | Hệ thống phải thông báo phụ huynh (push + in-app) khi yêu cầu được duyệt hoặc bị từ chối. |

### Functional Flow - Main

1\. Centre Director mở thông báo yêu cầu mới hoặc mở Children & families › Pickup, lọc trạng thái Pending (FR-010, BR-009).

2\. Centre Director mở yêu cầu, xem ảnh, họ tên, quan hệ, giấy tờ, điện thoại, trẻ và phụ huynh gửi (FR-010).

3\. Centre Director chọn Approve. Hệ thống chuyển người đón sang Approved, thêm vào danh sách dùng khi check-out và danh sách giáo viên, thông báo phụ huynh (FR-011, FR-012, BR-010).

### Functional Flow - Alternative

1\. Từ chối. Centre Director chọn Reject, nhập lý do. Hệ thống chuyển sang Rejected và thông báo phụ huynh kèm lý do (FR-011, FR-012, BR-011).

2\. Duyệt hàng loạt. Centre Director chọn nhiều yêu cầu Pending và Approve. Hệ thống duyệt từng yêu cầu và thông báo từng phụ huynh (FR-011, BR-010).

### Functional Flow - Exceptions

1\. Từ chối không có lý do, hoặc yêu cầu không còn Pending (phụ huynh đã gỡ, người khác đã quyết định). Hệ thống không lưu và báo lỗi (VAL-002).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-009 | Centre Director và School Admin của centre nhận thông báo in-app (web) khi phụ huynh thêm người đón. Danh sách chỉ gồm trẻ của centre trong phạm vi người dùng. ==Tìm theo tên người đón, tên trẻ, điện thoại; lọc theo centre và trạng thái; sắp xếp cũ nhất trước; phân trang 20 / 50 / 100 dòng.== |
| BR-010 | ==Centre Director hoặc School Admin của centre duyệt (BR-CHF-037). Duyệt xong, người đón có hiệu lực đón ngay.== |
| BR-011 | Từ chối bắt buộc có lý do. Phụ huynh thêm lại được bằng yêu cầu mới (BR-CHF-037, BR-CHF-040). |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-002 | Từ chối không nhập lý do; yêu cầu không còn Pending khi lưu; người dùng không có quyền duyệt ở centre của trẻ. | Không lưu. Hiển thị lỗi; với yêu cầu không còn Pending thì tải lại trạng thái hiện tại. |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-169: UI-US-004-01 - Pickup list và duyệt yêu cầu (SMS web) | Prototype bba-sms-crm.lovable.app/records/pickup (SRS Children & Families 1.5) |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Tìm kiếm | Ô tìm | Không | Trống | ==BR-009== | Tên người đón, tên trẻ, điện thoại. |
| Lọc | Centre, trạng thái | Không | Centre trong phạm vi; mọi trạng thái | ==BR-009== | Pending, Approved, Rejected, Removed. |
| Danh sách | Bảng | — | Cũ nhất trước; 20 dòng | FR-010, ==BR-009== | Trẻ, ảnh, họ tên, quan hệ, điện thoại, trạng thái; "1-20 of N". |
| Approve | Nút | — | Chỉ với Pending | BR-010 | Duyệt một yêu cầu. |
| Reject | Nút + lý do | Lý do bắt buộc | Chỉ với Pending | VAL-002, BR-011 | — |
| Bulk approve | Chọn nhiều + nút | — | Chỉ chọn được Pending | FR-011 | Duyệt nhiều yêu cầu. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-004 | Lưu quyết định: trạng thái mới, người quyết định, thời điểm, lý do từ chối. Ghi thông báo đã gửi. |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-015 | Bà Lim là yêu cầu Pending của Emma. | School Admin chọn Approve. | Bà Lim chuyển Approved; giáo viên thấy bà Lim kèm ảnh trên danh sách người đón; phụ huynh nhận push và in-app. | FR-011, FR-012, BR-010, DATA-004 |
| AC-016 | Ông Tan Pending. | Centre Director chọn Reject không nhập lý do. | Không lưu; lỗi yêu cầu nhập lý do. | VAL-002, BR-011 |
| AC-017 | Ông Tan Pending. | Centre Director Reject với lý do "Ảnh không rõ mặt". | Ông Tan chuyển Rejected; phụ huynh nhận thông báo kèm lý do. | FR-011, FR-012, BR-011 |
| AC-018 | Có 3 yêu cầu Pending ở centre A. | Chọn cả 3 và Bulk approve. | Cả 3 chuyển Approved; mỗi phụ huynh nhận thông báo. | FR-011 |
| AC-019 | Danh sách có yêu cầu gửi ngày 01/1, 03/1, 02/1. | Mở danh sách. | Thứ tự 01/1, 02/1, 03/1; tìm theo điện thoại trả đúng người. | FR-010, ==BR-009== |
| AC-020 | Phụ huynh gỡ yêu cầu ông Tan khi Centre Director đang mở. | Centre Director chọn Approve. | Không lưu; trạng thái hiện tại (Removed) hiển thị. | VAL-002 |
| AC-021 | Phụ huynh thêm người đón ở centre A. | Hệ thống xử lý yêu cầu. | Centre Director và School Admin centre A nhận thông báo in-app; người dùng centre B không thấy yêu cầu. | BR-009 |

## 6.5 BBA-169: US-005 - ==SMS web: Thêm, sửa, xoá người đón thay phụ huynh==

### User Story

==Là Centre Director hoặc School Admin, tôi muốn thêm, sửa và xoá người đón trên SMS web thay phụ huynh khi phụ huynh không tự làm được trên Parents App và gọi tới centre, để danh sách người đón của trẻ luôn đúng.==

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-013 | ==Hệ thống phải cho thêm người đón cho một trẻ với họ tên, quan hệ, số giấy tờ, số điện thoại và ảnh.== |
| FR-014 | ==Hệ thống phải cho sửa thông tin người đón, gồm bổ sung ảnh.== |
| FR-015 | ==Hệ thống phải cho xoá người đón sau khi xác nhận.== |

### Functional Flow - Main

1\. ==Centre Director mở Children & families › Pickup và chọn Thêm người đón (FR-013).==

2\. ==Centre Director chọn trẻ, nhập họ tên, quan hệ, số giấy tờ, số điện thoại; tải ảnh nếu có (FR-013, BR-012, BR-014).==

3\. ==Centre Director lưu. Hệ thống kiểm tra dữ liệu, lưu người đón ở trạng thái Approved, thêm vào danh sách giáo viên dùng và danh sách chọn khi check-out, ghi lịch sử với nguồn SMS web (FR-013, BR-012, BR-013, BR-007, VAL-003).==

### Functional Flow - Alternative

1\. ==Bổ sung ảnh sau. Centre Director mở người đón chưa có ảnh, chọn Sửa, tải ảnh và lưu. Hệ thống lưu ảnh và ghi lịch sử (FR-014, BR-014, BR-015).==

2\. ==Sửa thông tin. Centre Director chọn Sửa ở người đón Pending hoặc Approved, đổi thông tin và lưu. Trạng thái giữ nguyên; lịch sử ghi giá trị cũ và mới (FR-014, BR-012, BR-015).==

3\. ==Xoá. Centre Director chọn Xoá ở người đón Pending hoặc Approved và xác nhận. Hệ thống chuyển người đón sang Removed, gỡ khỏi danh sách giáo viên và danh sách chọn khi check-out ngay, ghi lịch sử (FR-015, BR-012, BR-015).==

### Functional Flow - Exceptions

1\. ==Thiếu trường bắt buộc, sai định dạng, số giấy tờ trùng người đón của trẻ, hoặc người dùng không có quyền ở centre của trẻ. Hệ thống không lưu và báo lỗi tại trường (VAL-003).==

2\. ==Centre Director huỷ ở hộp xác nhận xoá. Hệ thống không thay đổi gì.==

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-012 | ==Centre Director và School Admin của centre thêm, sửa, xoá người đón thay phụ huynh khi phụ huynh không tự thực hiện được trên Parents App. Mọi thao tác được ghi lịch sử: thao tác, người thực hiện, thời điểm, nguồn SMS web; thao tác sửa ghi thêm giá trị cũ và mới.== |
| BR-013 | ==Người đón do Centre Director hoặc School Admin thêm có trạng thái Approved ngay, không qua bước duyệt, và xuất hiện trong danh sách giáo viên dùng và danh sách chọn khi check-out (BR-016). Không yêu cầu tick đồng ý điều khoản.== |
| BR-014 | ==Thêm trên SMS web bắt buộc trẻ, họ tên, quan hệ, số giấy tờ và số điện thoại. Ảnh không bắt buộc; người dùng bổ sung ảnh sau bằng chức năng sửa. Người đón chưa có ảnh hiển thị nhãn "Chưa có ảnh" trên danh sách người đón và màn đón của giáo viên.== |
| BR-015 | ==Sửa không đổi trạng thái người đón. Xoá chuyển người đón sang Removed, có hiệu lực ngay như khi phụ huynh gỡ (BR-008). Người đã xoá được thêm lại bằng thao tác thêm mới.== |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-003 | ==Thiếu trẻ, họ tên, quan hệ, số giấy tờ hoặc số điện thoại; số giấy tờ hoặc số điện thoại sai định dạng; số giấy tờ trùng người đón Pending hoặc Approved của trẻ (BR-007); người dùng không có quyền ở centre của trẻ.== | ==Không lưu. Hiển thị lỗi dưới trường cần sửa; với số giấy tờ trùng, hiển thị "Người này đã có trong danh sách người đón của trẻ."== |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| ==BBA-169: UI-US-005-01 - Thêm / sửa / xoá người đón (SMS web)== | ==Chưa có prototype.== |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| ==Thêm người đón== | ==Nút== | — | — | ==FR-013== | ==Mở form thêm người đón.== |
| ==Trẻ== | ==Chọn một== | ==Có== | ==Trống== | ==VAL-003== | ==Trẻ thuộc centre trong phạm vi người dùng.== |
| ==Ảnh== | ==Tải ảnh== | ==Không== | ==Trống== | ==BR-014== | ==Ảnh khuôn mặt người đón; để trống thì hiển thị nhãn "Chưa có ảnh".== |
| ==Họ tên== | ==Văn bản== | ==Có== | ==Trống== | ==VAL-003== | — |
| ==Quan hệ== | ==Chọn== | ==Có== | — | ==VAL-003== | ==Danh sách quan hệ (Shared lists).== |
| ==Số giấy tờ== | ==Văn bản== | ==Có== | ==Trống== | ==VAL-003, BR-003, BR-007== | ==NRIC/FIN (SG), MyKad (MY).== |
| ==Số điện thoại== | ==Điện thoại== | ==Có== | ==Trống== | ==VAL-003== | — |
| ==Lưu== | ==Nút== | — | — | ==BR-013, VAL-003== | ==Thêm mới: lưu Approved. Sửa: giữ trạng thái.== |
| ==Sửa== | ==Nút== | — | ==Hiện với Pending và Approved== | ==FR-014== | ==Mở form với thông tin hiện tại.== |
| ==Xoá== | ==Nút + hộp xác nhận== | — | ==Hiện với Pending và Approved== | ==FR-015, BR-015== | =="Bạn có chắc muốn xoá người đón <tên>?" Xoá / Huỷ.== |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-005 | ==Lưu người đón thêm trên SMS web: trẻ, ảnh nếu có, họ tên, quan hệ, loại và số giấy tờ (đầy đủ), số điện thoại, trạng thái Approved, nguồn tạo SMS web, người tạo, thời điểm. Ghi lịch sử mỗi lần thêm, sửa (giá trị cũ và mới), xoá theo DATA-006.== |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-022 | ==Phụ huynh của Emma gọi tới centre nhờ thêm bà Lim.== | ==Centre Director thêm bà Lim cho Emma với đủ ảnh, họ tên, quan hệ, NRIC, điện thoại và lưu.== | ==Bà Lim có trạng thái Approved; giáo viên thấy bà Lim trên danh sách người đón; phụ huynh thấy bà Lim Approved trong Parents App; lịch sử ghi thao tác thêm, nguồn SMS web, người thực hiện, thời điểm.== | ==FR-013, BR-012, BR-013, DATA-005== |
| AC-023 | ==Như AC-022 nhưng chưa có ảnh của bà Lim.== | ==Centre Director để trống Ảnh và lưu; hôm sau mở Sửa, tải ảnh và lưu.== | ==Lần đầu: bà Lim được lưu Approved với nhãn "Chưa có ảnh". Lần sau: ảnh hiển thị, nhãn mất; lịch sử ghi thao tác sửa.== | ==FR-014, BR-014, BR-015== |
| AC-024 | ==Centre Director đang thêm người đón cho Emma.== | ==Để trống Số điện thoại và lưu.== | ==Không lưu; lỗi hiển thị dưới Số điện thoại.== | ==VAL-003== |
| AC-025 | ==Bà Lim Approved, số điện thoại 91234567.== | ==School Admin sửa số điện thoại thành 98765432 và lưu.== | ==Bà Lim giữ Approved với số mới; lịch sử ghi 91234567 → 98765432, người sửa, thời điểm.== | ==FR-014, BR-012, BR-015== |
| AC-026 | ==Bà Lim Approved cho Emma.== | ==Centre Director chọn Xoá bà Lim và xác nhận.== | ==Bà Lim chuyển Removed; khi check-out không chọn được bà Lim; lịch sử ghi thao tác xoá.== | ==FR-015, BR-015, DATA-005== |
| AC-027 | ==Bà Lim (NRIC S1234567A) đang Approved cho Emma.== | ==Centre Director thêm người đón mới cho Emma với NRIC S1234567A.== | ==Không lưu; hiển thị "Người này đã có trong danh sách người đón của trẻ."== | ==BR-007, VAL-003== |

## 6.6 BBA-169: US-006 - ==SMS web: Danh sách người đón đã duyệt, lịch sử và xuất theo lớp==

### User Story

Là Centre Director, tôi muốn xem người đón đã duyệt trên hồ sơ trẻ, lịch sử thêm / duyệt / từ chối / gỡ, và xuất danh sách theo lớp, để giáo viên dùng khi trả trẻ và centre có bằng chứng khi cần.

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-016 | Hệ thống phải hiển thị người đón đã duyệt kèm ảnh trên tab Pickup của hồ sơ trẻ và trên màn đón của giáo viên. |
| FR-017 | ==Hệ thống phải hiển thị lịch sử: ai thêm, sửa, duyệt, từ chối, gỡ, xoá, khi nào và từ nguồn nào.== |
| FR-018 | Hệ thống phải xuất danh sách người đón đã duyệt theo lớp. |

### Functional Flow - Main

1\. Người dùng mở hồ sơ trẻ › Pickup. Hệ thống hiển thị người đón Approved với ảnh, họ tên, quan hệ, điện thoại (FR-016, BR-016).

2\. ==Người dùng mở lịch sử. Hệ thống liệt kê thao tác thêm, sửa, duyệt, từ chối, gỡ, xoá với người thực hiện, thời điểm và nguồn (Parents App hoặc SMS web) (FR-017).==

### Functional Flow - Alternative

1\. Xuất theo lớp. Người dùng chọn lớp và xuất; hệ thống tạo danh sách người đón Approved của từng trẻ trong lớp (FR-018, BR-017).

### Functional Flow - Exceptions

1\. Trẻ chưa có người đón Approved. Tab Pickup hiển thị danh sách trống (FR-016).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-016 | Chỉ người Approved xuất hiện trong danh sách giáo viên dùng; Pending và Removed không bao giờ hiển thị cho giáo viên (BR-CHF-038, BR-TCH-016). Check-out chỉ chọn người trong danh sách Approved (BR-ATT-005). |
| BR-017 | Xuất danh sách theo lớp dùng cho Teacher và School Admin (SRS Children & Families 7). Số giấy tờ trong file xuất đã che; file không chứa trường người dùng không được xem (BR-GEN-012). |

### Validation Rules

Không có.

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-169: UI-US-006-01 - Hồ sơ trẻ › Pickup | Tab Pickup trên hồ sơ trẻ (SRS Children & Families 1.1) |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Người đón đã duyệt | Danh sách thẻ | — | Approved | BR-016 | Ảnh, họ tên, quan hệ, điện thoại. |
| Lịch sử | Bảng | — | Mới nhất trước | FR-017 | ==Thao tác, người thực hiện, thời điểm, nguồn, lý do, giá trị cũ và mới khi sửa.== |
| Xuất theo lớp | Nút | — | — | BR-017 | Danh sách Approved của từng trẻ trong lớp. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-006 | ==Ghi lịch sử mỗi thao tác: thêm, sửa, duyệt, từ chối, gỡ, xoá; người thực hiện, thời điểm, nguồn (Parents App hoặc SMS web), lý do; giá trị cũ và mới khi sửa.== Ghi log việc xuất file (SRS General). |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-028 | Emma có bà Lim Approved, ông Tan Pending. | Giáo viên mở hồ sơ Emma › Pickup. | Chỉ bà Lim hiển thị kèm ảnh. | FR-016, BR-016 |
| AC-029 | Bà Lim được thêm, duyệt, sau đó bị gỡ. | Mở lịch sử. | Ba dòng thêm, duyệt, gỡ với người thực hiện và thời điểm. | FR-017, DATA-006 |
| AC-030 | Lớp K1 có 10 trẻ. | School Admin xuất danh sách người đón lớp K1. | File có người đón Approved của từng trẻ, số giấy tờ đã che. | FR-018, BR-017 |

# 7. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRS này |
|---|---|
| Người đón (Authorised pickup person) | Người được phụ huynh ủy quyền đón trẻ và được centre duyệt. |
| Pending / Approved / Rejected / Removed | Chờ duyệt / Đã duyệt / Bị từ chối / Đã gỡ. |
| Duyệt hàng loạt | Duyệt nhiều yêu cầu Pending trong một thao tác. |
| NRIC/FIN, MyKad | Giấy tờ tuỳ thân Singapore, Malaysia; hiển thị che còn 4 ký tự cuối. |
| ==Thêm thay phụ huynh== | ==Centre Director hoặc School Admin thêm, sửa, xoá người đón trên SMS web khi phụ huynh không tự làm được trên Parents App (BR-012).== |
| ==Nguồn tạo== | ==Nơi tạo người đón: Parents App hoặc SMS web; ghi trong lịch sử.== |

# 8. Phụ lục

## 8.1 Thông báo

| **Thông báo** | **Người nhận** | **Kênh** | **Khi** |
|---|---|---|---|
| **New pickup request** | Centre Director, School Admin | In-app (web) | Phụ huynh thêm người đón |
| **Pickup request result** | Phụ huynh gửi yêu cầu | Push + in-app | Yêu cầu được duyệt hoặc bị từ chối |
| **Pickup person removed** | Centre Director, School Admin | In-app (web) | Phụ huynh gỡ người đón |

## 8.2 Chuyển trạng thái

| Từ | Thao tác | Sang |
|---|---|---|
| — | Phụ huynh gửi yêu cầu | Pending |
| ==—== | ==Centre Director / School Admin thêm trên SMS web== | ==Approved== |
| Pending | Centre Director / School Admin duyệt | Approved |
| Pending | Centre Director / School Admin từ chối có lý do | Rejected |
| Pending, Approved | Phụ huynh gỡ | Removed |
| ==Pending, Approved== | ==Centre Director / School Admin xoá trên SMS web== | ==Removed== |
| ==Pending, Approved== | ==Centre Director / School Admin sửa trên SMS web== | ==Giữ nguyên== |
| Rejected, Removed | Phụ huynh gửi lại | Yêu cầu mới Pending |
