**[FRS-S6-05] Ủy quyền đón trẻ**

Dự án: Busy Bees Asia SMS     Module: Parents App › Requests, hồ sơ trẻ; SMS web › My Approvals, hồ sơ trẻ › Relationship
Tính năng: BBA-181 · 4.1.4.01 Authorised pickup – create request; BBA-169 · 3.1.2.01 Authorised pickup – approve / reject parent request; BBA-182 · 4.1.4.02 Authorised pickup – revoke

Mã tài liệu: FRS-S6-05_BBA-181_BBA-169_BBA-182
Phiên bản: 0.1     Trạng thái: Chờ xác nhận     Ngày: 20/12/2026

Người soạn: Business Analysis     Người duyệt: Hai Nguyen     Xác nhận: BBA

# 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 20/12/2026 | Business Analysis | Tạo tài liệu. | Chờ xác nhận |

# 2. Mục tiêu và bối cảnh

Phụ huynh thêm người đón trên Parents App, từ Requests hoặc Profile của trẻ, mỗi yêu cầu cho một trẻ. Centre Director hoặc School Admin duyệt trên SMS web, trong My Approvals hoặc trên tab Relationship của hồ sơ trẻ; chỉ người đã duyệt được đón trẻ. Khi phụ huynh không tự thêm được, centre thêm, sửa, xóa người đón thay phụ huynh trên tab Relationship của hồ sơ trẻ, màn hình dùng chung cho mọi mối quan hệ của trẻ; xóa chỉ có hiệu lực khi phụ huynh xác nhận. SMS web không có màn hình danh sách người đón riêng. Phụ huynh gỡ người đón bất cứ lúc nào, có hiệu lực ngay. Ủy quyền không có ngày hiệu lực và không có người đón một lần.

Tài liệu chia hai phần: Parents App (mục 6.1 đến 6.3) và SMS web (mục 6.4 đến 6.6).

# 3. Phạm vi

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Parents App: xem danh sách người đón và trạng thái, gửi yêu cầu thêm người đón từ Requests hoặc hồ sơ trẻ, thêm lại người đã gỡ / bị từ chối, xem kết quả, gỡ người đón, xác nhận hoặc từ chối yêu cầu xóa người đón của centre (BBA-181, BBA-182). SMS web: tab Relationship của hồ sơ trẻ hiển thị các mối quan hệ của trẻ với vai trò và trạng thái duyệt; duyệt, từ chối có lý do, duyệt hàng loạt trong My Approvals và trên tab Relationship; thêm, sửa, xóa người đón thay phụ huynh trên tab Relationship (xóa cần phụ huynh xác nhận); thông báo (BBA-169). | Xác minh người đón khi check-out. Ghi nhận bàn giao và ảnh bàn giao. Hộp duyệt trên Centre Director App (Phase 2). Người đón một lần, nhận diện khuôn mặt (ngoài Phase 1). Cấu hình luồng duyệt chung. Quan hệ phụ huynh – trẻ và quyền theo cặp. Màn hình danh sách người đón riêng trên SMS web, lịch sử trên tab Relationship, xuất danh sách người đón theo lớp. |

## Các item liên quan

| Mã item / Tính năng | Tên yêu cầu | Liên quan tới BBA-181 / BBA-169 / BBA-182 |
|---|---|---|
| BBA-181 · 4.1.4.01 | Authorised pickup – create request | Cần có trước cho BBA-169 và BBA-182 (hoàn tất trước khi BA bắt đầu item phụ thuộc). |
| BBA-169 · 3.1.2.01 | Authorised pickup – approve / reject parent request | Cần có trước cho BBA-182. |
| CRUD Contact | ==Quản lý Contact== | ==Người đón là một Contact. Thêm người đón trên SMS web chọn Contact có sẵn hoặc tạo Contact mới; Contact mới được kiểm tra trùng theo tài liệu này.== |
| CRUD Relationship | ==Quản lý Relationship== | ==Người đón là Relationship loại Parent/guardian hoặc Authorised pickup giữa trẻ và Contact. Nguồn: tạo trên SMS web hoặc nhận yêu cầu từ phụ huynh trên Parents App.== |

# 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| Parent (Parents App) | Trẻ được cấp quyền. | Xem danh sách người đón, gửi yêu cầu thêm từ Requests hoặc hồ sơ trẻ, gỡ người đón, xem kết quả, xác nhận hoặc từ chối yêu cầu xóa người đón của centre. |
| Centre Director, School Admin | Centre của mình. | Nhận thông báo; duyệt, từ chối, duyệt hàng loạt trong My Approvals và tab Relationship; thêm, sửa, xóa người đón thay phụ huynh trên tab Relationship (xóa cần phụ huynh xác nhận). |
| Teacher | Lớp của mình. | Xem người đón đã duyệt kèm ảnh trên tab Relationship của hồ sơ trẻ và màn đón. Không duyệt. |
| Hệ thống | Trẻ, người đón, yêu cầu. | Lưu trạng thái, gửi thông báo, cập nhật danh sách dùng khi check-out, ghi lịch sử. |

# 5. Tổng quan và phân rã tính năng

| **Module** | **Tính năng** | **Mô tả** | **User Story** |
|---|---|---|---|
| **Parents App** | Xem danh sách người đón | Người đã duyệt và đang chờ, trạng thái, kết quả. | US-001 · BBA-181 |
| **Parents App** | Gửi yêu cầu thêm người đón | Từ Requests hoặc hồ sơ trẻ; ảnh, họ tên, quan hệ, NRIC/FIN, điện thoại, đồng ý điều khoản. | US-002 · BBA-181 |
| **Parents App** | Thu hồi người đón | Gỡ có xác nhận, hiệu lực ngay, báo centre. | US-003 · BBA-182 |
| **SMS web** | Duyệt / từ chối yêu cầu | Trong My Approvals và tab Relationship của hồ sơ trẻ: duyệt, từ chối có lý do, duyệt hàng loạt. | US-004 · BBA-169 |
| **SMS web** | Thêm, sửa, xóa người đón thay phụ huynh | Trên tab Relationship của hồ sơ trẻ: thêm người đón có trạng thái Approved, bổ sung ảnh sau, sửa, xóa khi phụ huynh xác nhận. | US-005 · BBA-169 |
| **SMS web** | Tab Relationship của hồ sơ trẻ | Danh sách các mối quan hệ của trẻ với vai trò và trạng thái duyệt; màn hình dùng chung cho mọi mối quan hệ, không có lịch sử. | US-006 · BBA-169 |

# 6. Yêu cầu chức năng theo User Story

## 6.1 BBA-181: US-001 - Parents App: Xem danh sách người đón

### User Story

Là phụ huynh, tôi muốn xem ai đang được đón con tôi và yêu cầu nào đang chờ.

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Hệ thống phải hiển thị danh sách người đón đã duyệt và đang chờ của trẻ, kèm trạng thái, ở hai nơi: Requests và Profile của trẻ. |
| FR-002 | Hệ thống phải hiển thị kết quả yêu cầu: Approved, hoặc Rejected kèm lý do. |
| FR-003 | Hệ thống phải hiển thị yêu cầu người đón trong danh sách yêu cầu của phụ huynh, lọc được theo loại Pickup. |

### Functional Flow - Main

1\. Phụ huynh mở Profile của trẻ › Authorised pickup. Hệ thống hiển thị người đón Approved và Pending với ảnh, họ tên, quan hệ, trạng thái (FR-001, BR-001).
2\. Phụ huynh mở một yêu cầu. Hệ thống hiển thị trạng thái, người quyết định, thời điểm, lý do nếu bị từ chối (FR-002).

### Functional Flow - Alternative

1\. Từ Requests. Phụ huynh mở Requests, lọc loại Pickup; hệ thống liệt kê người đón và yêu cầu người đón với trạng thái Pending, Approved, Rejected (FR-001, FR-003).

### Functional Flow - Exceptions

1\. Trẻ chưa có người đón. Hệ thống hiển thị danh sách trống và chức năng thêm người đón (US-002).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-001 | Trạng thái người đón: Pending (chờ centre quyết định), Approved, Rejected, Removed. Parents App hiển thị Approved và Pending; người Rejected và Removed được gợi ý khi thêm lại. Phụ huynh chỉ thấy trẻ được cấp quyền. Danh sách gồm cả người đón do centre thêm trên SMS web (US-005). |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-181: UI-US-001-01 - Authorised pickup (Parents App) |  |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Danh sách người đón | Danh sách thẻ | — | Approved và Pending | FR-001, BR-001 | Hiển thị ở Requests và Profile của trẻ. Ảnh, họ tên, quan hệ, trạng thái. |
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

## 6.2 BBA-181: US-002 - Parents App: Gửi yêu cầu thêm người đón

### User Story

Là phụ huynh, tôi muốn thêm người được đón con tôi kèm ảnh và giấy tờ, để centre duyệt và người đó được đón trẻ.

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-004 | Hệ thống phải cho phụ huynh thêm người đón từ Requests và từ hồ sơ trẻ. |
| FR-005 | Hệ thống phải cho phụ huynh nhập ảnh, họ tên, quan hệ, số giấy tờ, số điện thoại và tick đồng ý điều khoản, rồi gửi yêu cầu. |
| FR-006 | Hệ thống phải lưu yêu cầu ở trạng thái Pending và thông báo Centre Director, School Admin. |
| FR-007 | Hệ thống phải gợi ý người đã gỡ hoặc bị từ chối để gửi lại thành yêu cầu mới. |

### Functional Flow - Main

1\. Phụ huynh chọn thêm người đón từ Requests và chọn một trẻ, hoặc từ hồ sơ trẻ (trẻ được chọn sẵn) (FR-004, BR-002).
2\. Phụ huynh chụp hoặc chọn ảnh, nhập họ tên, quan hệ, số giấy tờ, số điện thoại và tick đồng ý điều khoản (FR-005, BR-003, BR-005).
3\. Phụ huynh gửi. Hệ thống kiểm tra dữ liệu, lưu yêu cầu Pending, hiển thị trong danh sách và gửi thông báo in-app (web) tới Centre Director và School Admin của centre (FR-006, BR-006, BR-008, VAL-001).

### Functional Flow - Alternative

1\. Thêm lại người cũ. Phụ huynh chọn một người đã gỡ hoặc bị từ chối trong danh sách gợi ý; hệ thống điền sẵn thông tin; phụ huynh sửa nếu cần và gửi thành yêu cầu mới (FR-007, BR-007).
2\. Cùng người đón cho nhiều trẻ. Phụ huynh có hai trẻ muốn bà Lim đón cả hai. Phụ huynh gửi một yêu cầu cho trẻ thứ nhất, rồi gửi một yêu cầu khác cho trẻ thứ hai (BR-002).

### Functional Flow - Exceptions

1\. Thiếu trường bắt buộc, chưa tick điều khoản, hoặc người này đã có trong danh sách người đón của trẻ. Hệ thống không gửi và báo lỗi tại trường (VAL-001).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-002 | Mỗi yêu cầu người đón gắn với một trẻ. Phụ huynh có nhiều trẻ dùng chung một người đón phải gửi yêu cầu riêng cho từng trẻ. Thêm từ hồ sơ trẻ thì trẻ đó được chọn sẵn; thêm từ Requests thì phụ huynh chọn một trẻ. |
| BR-003 | Thông tin người đón: ảnh, họ tên, quan hệ, số NRIC/FIN (Singapore) hoặc MyKad (Malaysia), số điện thoại. Phụ huynh tick đồng ý điều khoản, không ký. Số giấy tờ lưu đầy đủ, hiển thị che còn 4 ký tự cuối. |
| BR-004 | Người đón do phụ huynh thêm trên Parents App luôn có loại quan hệ Authorised pickup; phụ huynh không chọn loại, chỉ chọn mối quan hệ trong danh mục của Authorised pickup: Grandparent, Sibling, Uncle, Aunt, Cousin, Helper, Others. |
| BR-005 | Không giới hạn số người đón. Ủy quyền không có ngày hiệu lực, kéo dài tới khi gỡ. Không có người đón một lần. |
| BR-006 | Mỗi người đón mới do phụ huynh gửi cần Centre Director hoặc School Admin duyệt. Người Pending chưa xuất hiện trong danh sách giáo viên dùng và danh sách chọn khi check-out. |
| BR-007 | Người đã gỡ hoặc bị từ chối được thêm lại bằng một yêu cầu mới. |
| BR-008 | Một trẻ không có hai người đón Pending hoặc Approved cùng số giấy tờ. Quy tắc áp dụng cho cả Parents App và SMS web. |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | Chưa chọn trẻ; thiếu ảnh, họ tên, quan hệ, số giấy tờ hoặc số điện thoại; số giấy tờ hoặc số điện thoại sai định dạng; chưa tick điều khoản; số giấy tờ trùng người đón Pending hoặc Approved của trẻ (BR-008). | Không gửi. Hiển thị lỗi dưới trường cần sửa; với số giấy tờ trùng, hiển thị "Người này đã có trong danh sách người đón của trẻ." |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-181: UI-US-002-01 - Thêm người đón (Parents App) |  |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Thêm người đón | Nút trên Requests và trên hồ sơ trẻ › Authorised pickup | — | — | FR-004 | Mở form thêm người đón. |
| Trẻ | Chọn một | Có | Trẻ đang xem khi mở từ hồ sơ trẻ; trống khi mở từ Requests | BR-002, VAL-001 | Chỉ trẻ phụ huynh được cấp quyền. |
| Ảnh | Chụp / chọn ảnh | Có | Trống | VAL-001 | Ảnh khuôn mặt người đón. |
| Họ tên | Văn bản | Có | Trống | VAL-001 | — |
| Mối quan hệ | Chọn | Có | — | VAL-001, BR-004 | Danh mục của Authorised pickup; loại quan hệ không hiển thị, hệ thống tự gán Authorised pickup. |
| Số giấy tờ | Văn bản | Có | Trống | VAL-001, BR-003, BR-008 | NRIC/FIN (SG), MyKad (MY). |
| Số điện thoại | Điện thoại | Có | Trống | VAL-001 | — |
| Đồng ý điều khoản | Checkbox | Có | Chưa tick | VAL-001 | Hiển thị nội dung điều khoản; phụ huynh tick để đồng ý. |
| Người đã gỡ / bị từ chối | Danh sách gợi ý | — | — | FR-007 | Chọn để điền sẵn. |
| Gửi | Nút | — | — | VAL-001 | Lưu Pending. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-002 | Lưu yêu cầu: trẻ, phụ huynh gửi, ảnh, họ tên, loại quan hệ Authorised pickup, mối quan hệ, loại và số giấy tờ (đầy đủ), số điện thoại, đồng ý điều khoản, thời điểm gửi, trạng thái Pending, yêu cầu gốc nếu là thêm lại, nguồn tạo Parents App. |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-004 | Phụ huynh của Emma, centre Singapore. | Nhập đủ ảnh, họ tên, quan hệ, NRIC, điện thoại, tick điều khoản và gửi. | Yêu cầu Pending hiển thị trong danh sách; Centre Director và School Admin nhận thông báo in-app trên web. | FR-005, FR-006, BR-003, DATA-002 |
| AC-005 | Phụ huynh của Emma mở form thêm người đón. | Chọn mối quan hệ và gửi yêu cầu. | Danh sách mối quan hệ chỉ gồm Grandparent, Sibling, Uncle, Aunt, Cousin, Helper, Others; yêu cầu lưu với loại quan hệ Authorised pickup. | BR-004, DATA-002 |
| AC-006 | Như AC-004. | Gửi mà chưa tick điều khoản. | Không gửi; lỗi hiển thị dưới ô điều khoản. | VAL-001 |
| AC-007 | Emma đã có 5 người Approved. | Gửi người thứ 6. | Yêu cầu được nhận, không có giới hạn số người. | BR-005 |
| AC-008 | Ông Tan bị từ chối. | Chọn ông Tan trong danh sách gợi ý và gửi lại. | Một yêu cầu mới Pending được tạo; yêu cầu cũ giữ trạng thái Rejected. | FR-007, BR-007 |
| AC-009 | Ông Tan đang Pending. | Giáo viên mở danh sách người đón của Emma. | Ông Tan không có trong danh sách. | BR-006 |
| AC-010 | Phụ huynh đang xem hồ sơ của Emma. | Chọn Thêm người đón. | Form mở với Trẻ là Emma. | FR-004, BR-002 |
| AC-011 | Phụ huynh có hai trẻ Emma và Liam. | Từ Requests thêm bà Lim, chọn trẻ Emma và gửi. | Chỉ Emma có yêu cầu bà Lim Pending; danh sách người đón của Liam không có bà Lim. Muốn bà Lim đón Liam, phụ huynh gửi thêm một yêu cầu cho Liam. | FR-004, BR-002 |
| AC-012 | Bà Lim (NRIC S1234567A) đang Approved cho Emma. | Phụ huynh gửi yêu cầu mới cho Emma với NRIC S1234567A. | Không gửi; hiển thị "Người này đã có trong danh sách người đón của trẻ." | BR-008, VAL-001 |

## 6.3 BBA-182: US-003 - Parents App: Thu hồi người đón

### User Story

Là phụ huynh, tôi muốn gỡ một người khỏi danh sách đón ngay lập tức.

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-008 | Hệ thống phải cho phụ huynh gỡ người đón sau khi xác nhận. |
| FR-009 | Hệ thống phải gỡ người đó khỏi danh sách dùng khi check-out ngay, và thông báo Centre Director, School Admin. |

### Functional Flow - Main

1\. Phụ huynh mở Authorised pickup, chọn người đón và chọn gỡ (FR-008).
2\. Hệ thống hỏi xác nhận. Phụ huynh xác nhận (FR-008).
3\. Hệ thống chuyển người đón sang Removed, gỡ khỏi danh sách giáo viên và danh sách chọn khi check-out ngay, gửi thông báo in-app (web) tới Centre Director và School Admin (FR-009, BR-009).

### Functional Flow - Alternative

1\. Gỡ yêu cầu đang Pending. Phụ huynh gỡ một người đang Pending; hệ thống chuyển yêu cầu sang Removed và centre không còn thấy yêu cầu chờ duyệt (FR-008, BR-009).

### Functional Flow - Exceptions

1\. Phụ huynh huỷ ở bước xác nhận. Hệ thống không thay đổi gì.

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-009 | Phụ huynh gỡ người đón bất cứ lúc nào, không cần duyệt, hiệu lực ngay; centre được thông báo. Người đã gỡ được thêm lại bằng yêu cầu mới (BR-007). Phụ huynh gỡ được cả người đón do centre thêm trên SMS web. |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-182: UI-US-003-01 - Gỡ người đón (Parents App) |  |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Gỡ người đón | Nút | — | Hiện với Approved và Pending | FR-008 | Mở hộp xác nhận. |
| Hộp xác nhận | Hộp thoại | — | — | FR-008 | Xác nhận / Huỷ. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-003 | Lưu trạng thái Removed, phụ huynh gỡ, thời điểm. Ghi lịch sử theo DATA-006. |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-013 | Bà Lim Approved cho Emma. | Phụ huynh gỡ bà Lim và xác nhận. | Bà Lim rời danh sách ngay; khi check-out không chọn được bà Lim; Centre Director và School Admin nhận thông báo. | FR-008, FR-009, BR-009, DATA-003 |
| AC-014 | Như AC-013. | Phụ huynh chọn Huỷ ở hộp xác nhận. | Bà Lim vẫn Approved. | FR-008 |
| AC-015 | Ông Tan Pending. | Phụ huynh gỡ ông Tan. | Yêu cầu chuyển Removed và không còn trong danh sách chờ duyệt của centre. | FR-008, BR-009 |

## 6.4 BBA-169: US-004 - SMS web: Duyệt hoặc từ chối yêu cầu người đón

### User Story

Là Centre Director hoặc School Admin, tôi muốn xem các yêu cầu người đón trong My Approvals hoặc theo từng trẻ và duyệt hoặc từ chối có lý do, để chỉ người đã kiểm tra mới được đón trẻ.

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-010 | Hệ thống phải hiển thị yêu cầu người đón Pending trong My Approvals và trên tab Relationship của hồ sơ trẻ, với ảnh, họ tên, quan hệ, giấy tờ, điện thoại, trẻ và phụ huynh gửi. |
| FR-011 | Hệ thống phải cho duyệt một yêu cầu, từ chối có lý do bắt buộc, và duyệt hàng loạt nhiều yêu cầu Pending. |
| FR-012 | Hệ thống phải thông báo phụ huynh (push + in-app) khi yêu cầu được duyệt hoặc bị từ chối. |

### Functional Flow - Main

1\. Centre Director mở thông báo yêu cầu mới hoặc mở My Approvals. Hệ thống liệt kê yêu cầu người đón Pending của trẻ thuộc centre trong phạm vi người dùng (FR-010, BR-010).
2\. Centre Director mở yêu cầu, xem ảnh, họ tên, quan hệ, giấy tờ, điện thoại, trẻ và phụ huynh gửi (FR-010).
3\. Centre Director chọn Approve. Hệ thống chuyển người đón sang Approved, thêm vào danh sách dùng khi check-out và danh sách giáo viên, thông báo phụ huynh (FR-011, FR-012, BR-011).

### Functional Flow - Alternative

1\. Duyệt theo trẻ. Centre Director mở hồ sơ trẻ › Relationship. Tab hiển thị các mối quan hệ của trẻ, gồm người đón và yêu cầu Pending; Centre Director duyệt hoặc từ chối yêu cầu tại đây như trong My Approvals (FR-010, FR-011, BR-013).
2\. Từ chối. Centre Director chọn Reject, nhập lý do. Hệ thống chuyển sang Rejected và thông báo phụ huynh kèm lý do (FR-011, FR-012, BR-012).
3\. Duyệt hàng loạt. Centre Director chọn nhiều yêu cầu Pending và Approve. Hệ thống duyệt từng yêu cầu và thông báo từng phụ huynh (FR-011, BR-011).

### Functional Flow - Exceptions

1\. Từ chối không có lý do, hoặc yêu cầu không còn Pending (phụ huynh đã gỡ, người khác đã quyết định). Hệ thống không lưu và báo lỗi (VAL-002).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-010 | Centre Director và School Admin của centre nhận thông báo in-app (web) khi phụ huynh thêm người đón. My Approvals chỉ gồm yêu cầu của trẻ thuộc centre trong phạm vi người dùng, sắp xếp cũ nhất trước. |
| BR-011 | Centre Director hoặc School Admin của centre duyệt. Duyệt xong, người đón có hiệu lực đón ngay. |
| BR-012 | Từ chối bắt buộc có lý do. Phụ huynh thêm lại được bằng yêu cầu mới. |
| BR-013 | Duyệt và từ chối thực hiện trong My Approvals hoặc trên tab Relationship của hồ sơ trẻ; quyết định ở một nơi cập nhật ngay ở nơi còn lại. SMS web không có màn hình danh sách người đón riêng. |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-002 | Từ chối không nhập lý do; yêu cầu không còn Pending khi lưu; người dùng không có quyền duyệt ở centre của trẻ. | Không lưu. Hiển thị lỗi; với yêu cầu không còn Pending thì tải lại trạng thái hiện tại. |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-169: UI-US-004-01 - My Approvals – yêu cầu người đón (SMS web) | Chưa có prototype. |
| BBA-169: UI-US-004-02 - Hồ sơ trẻ › Relationship – duyệt yêu cầu người đón (SMS web) | Chưa có prototype. |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Yêu cầu người đón | Danh sách trong My Approvals và trên tab Relationship | — | Pending; cũ nhất trước | FR-010, BR-010 | Trẻ, ảnh, họ tên, quan hệ, điện thoại, phụ huynh gửi, thời điểm gửi. |
| Approve | Nút | — | Chỉ với Pending | BR-011 | Duyệt một yêu cầu. |
| Reject | Nút + lý do | Lý do bắt buộc | Chỉ với Pending | VAL-002, BR-012 | — |
| Bulk approve | Chọn nhiều + nút | — | Chỉ chọn được Pending | FR-011 | Duyệt nhiều yêu cầu. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-004 | Lưu quyết định: trạng thái mới, người quyết định, thời điểm, lý do từ chối. Ghi thông báo đã gửi. |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-016 | Bà Lim là yêu cầu Pending của Emma. | School Admin chọn Approve. | Bà Lim chuyển Approved; giáo viên thấy bà Lim kèm ảnh trên danh sách người đón; phụ huynh nhận push và in-app. | FR-011, FR-012, BR-011, DATA-004 |
| AC-017 | Ông Tan Pending. | Centre Director chọn Reject không nhập lý do. | Không lưu; lỗi yêu cầu nhập lý do. | VAL-002, BR-012 |
| AC-018 | Ông Tan Pending. | Centre Director Reject với lý do "Ảnh không rõ mặt". | Ông Tan chuyển Rejected; phụ huynh nhận thông báo kèm lý do. | FR-011, FR-012, BR-012 |
| AC-019 | Có 3 yêu cầu Pending ở centre A. | Chọn cả 3 và Bulk approve. | Cả 3 chuyển Approved; mỗi phụ huynh nhận thông báo. | FR-011 |
| AC-020 | Danh sách có yêu cầu gửi ngày 01/1, 03/1, 02/1. | Mở My Approvals. | Thứ tự 01/1, 02/1, 03/1. | FR-010, BR-010 |
| AC-021 | Phụ huynh gỡ yêu cầu ông Tan khi Centre Director đang mở. | Centre Director chọn Approve. | Không lưu; trạng thái hiện tại (Removed) hiển thị. | VAL-002 |
| AC-022 | Phụ huynh thêm người đón ở centre A. | Hệ thống xử lý yêu cầu. | Centre Director và School Admin centre A nhận thông báo in-app; người dùng centre B không thấy yêu cầu. | BR-010 |
| AC-023 | Emma có yêu cầu ông Tan Pending. | Centre Director mở hồ sơ Emma › Relationship và chọn Approve ở ông Tan. | Ông Tan chuyển Approved; yêu cầu không còn trong My Approvals; phụ huynh nhận thông báo. | FR-010, FR-011, BR-013 |

## 6.5 BBA-169: US-005 - SMS web: Thêm, sửa, xóa người đón thay phụ huynh trên tab Relationship

### User Story

Là Centre Director hoặc School Admin, tôi muốn thêm, sửa và xóa người đón trên tab Relationship của hồ sơ trẻ thay phụ huynh khi phụ huynh không tự làm được trên Parents App và gọi tới centre, để danh sách người đón của trẻ luôn đúng.

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-013 | Hệ thống phải cho thêm, sửa, xóa người đón trên tab Relationship của hồ sơ trẻ. |
| FR-014 | ==Hệ thống phải cho thêm người đón cho một trẻ: chọn Contact có sẵn trong danh sách Contact hoặc tạo Contact mới (họ tên, số giấy tờ, số điện thoại, ảnh), rồi chọn loại quan hệ và mối quan hệ.== |
| FR-015 | Hệ thống phải cho sửa thông tin người đón, gồm bổ sung ảnh. |
| FR-016 | Hệ thống phải gửi yêu cầu xóa người đón tới phụ huynh trên Parents App, cho phụ huynh xác nhận hoặc từ chối, và chỉ xóa khi phụ huynh xác nhận. |

### Functional Flow - Main

1\. Centre Director mở hồ sơ trẻ › Relationship và chọn Thêm người đón (FR-014, FR-013).
2\. Trẻ đang xem được chọn sẵn; ==Centre Director chọn Contact có sẵn trong danh sách Contact hoặc tạo Contact mới (nhập họ tên, số giấy tờ, số điện thoại; tải ảnh nếu có), rồi chọn loại quan hệ và mối quan hệ (FR-014, BR-014, BR-016, BR-017, BR-019).==
3\. Centre Director lưu. Hệ thống kiểm tra dữ liệu, lưu người đón ở trạng thái Approved, thêm vào danh sách giáo viên dùng và danh sách chọn khi check-out, ghi lịch sử với nguồn SMS web (FR-014, BR-014, BR-015, BR-008, VAL-003).

### Functional Flow - Alternative

1\. Bổ sung ảnh sau. Centre Director mở người đón chưa có ảnh, chọn Sửa, tải ảnh và lưu. Hệ thống lưu ảnh và ghi lịch sử (FR-015, BR-016, BR-018).
2\. Sửa thông tin. Centre Director chọn Sửa ở người đón Pending hoặc Approved, đổi thông tin và lưu. Trạng thái giữ nguyên; lịch sử ghi giá trị cũ và mới (FR-015, BR-014, BR-018).
3\. Xóa. Centre Director chọn Xóa ở người đón Pending hoặc Approved và xác nhận. Hệ thống ghi yêu cầu xóa, gửi thông báo tới phụ huynh và hiển thị nhãn chờ phụ huynh xác nhận; người đón giữ trạng thái hiện tại tới khi phụ huynh quyết định. Phụ huynh xác nhận thì người đón chuyển Removed và rời danh sách giáo viên và danh sách chọn khi check-out ngay; phụ huynh từ chối thì người đón giữ nguyên (FR-016, BR-014, BR-020).

### Functional Flow - Exceptions

1\. Thiếu trường bắt buộc, sai định dạng, số giấy tờ trùng người đón của trẻ, hoặc người dùng không có quyền ở centre của trẻ. Hệ thống không lưu và báo lỗi tại trường (VAL-003).
2\. Centre Director huỷ ở hộp xác nhận xóa. Hệ thống không thay đổi gì.

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-014 | Centre Director và School Admin của centre thêm, sửa, xóa người đón thay phụ huynh khi phụ huynh không tự thực hiện được trên Parents App. Mọi thao tác được ghi lịch sử: thao tác, người thực hiện, thời điểm, nguồn SMS web; thao tác sửa ghi thêm giá trị cũ và mới. |
| BR-015 | Người đón do Centre Director hoặc School Admin thêm có trạng thái Approved ngay, không qua bước duyệt, và xuất hiện trong danh sách giáo viên dùng và danh sách chọn khi check-out (BR-021). Không yêu cầu tick đồng ý điều khoản. |
| BR-016 | Thêm trên SMS web bắt buộc trẻ, loại quan hệ, mối quan hệ, họ tên, số giấy tờ và số điện thoại. Ảnh không bắt buộc; người dùng bổ sung ảnh sau bằng chức năng sửa. Người đón chưa có ảnh hiển thị nhãn "Chưa có ảnh" trên danh sách người đón và màn đón của giáo viên. |
| BR-017 | Loại quan hệ khi thêm trên SMS web là Parent/guardian hoặc Authorised pickup. Mối quan hệ chọn theo loại: - Parent/guardian gồm Mother, Father, Legal Guardian, MSF Foster Parent, Head, Children Home, Any Other Caregiver; - Authorised pickup gồm Grandparent, Sibling, Uncle, Aunt, Cousin, Helper, Others. Loại Parent/guardian có thêm nhóm Vai trò (Primary contact, Emergency contact, Billing contact, Pickup), chọn được nhiều vai trò, mặc định chọn Emergency contact và Pickup; Parent/guardian được đón trẻ khi có vai trò Pickup. Loại Authorised pickup không có Vai trò. |
| BR-018 | Sửa không đổi trạng thái người đón. Người đã xóa được thêm lại bằng thao tác thêm mới. |
| BR-019 | ==Người đón là một Contact, nối với trẻ bằng Relationship loại Parent/guardian hoặc Authorised pickup. Khi thêm trên SMS web, người dùng chọn Contact có sẵn trong danh sách Contact hoặc tạo Contact mới; Contact mới được kiểm tra trùng theo CRUD Contact.== |
| BR-020 | Xóa người đón trên SMS web do Centre Director hoặc School Admin thực hiện cần phụ huynh xác nhận trên Parents App. Khi chưa có xác nhận, người đón giữ trạng thái hiện tại; người đang Approved vẫn được chọn khi check-out. Phụ huynh xác nhận thì người đón chuyển Removed; phụ huynh từ chối thì người đón giữ nguyên. Centre Director và School Admin được thông báo kết quả. |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-003 | Thiếu loại quan hệ, mối quan hệ, họ tên, số giấy tờ hoặc số điện thoại; số giấy tờ hoặc số điện thoại sai định dạng; số giấy tờ trùng người đón Pending hoặc Approved của trẻ (BR-008); người dùng không có quyền ở centre của trẻ. | Không lưu. Hiển thị lỗi dưới trường cần sửa; với số giấy tờ trùng, hiển thị "Người này đã có trong danh sách người đón của trẻ." |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-169: UI-US-005-02 - Hồ sơ trẻ › Relationship – thêm / sửa / xóa người đón (SMS web) |  |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Thêm người đón | Nút | — | — | FR-014 | Mở form thêm người đón. |
| Trẻ | Hiển thị | Có | Trẻ đang xem | — | Trẻ của hồ sơ đang mở. |
| Contact | ==Chọn / Tạo mới== | ==Có== | ==Trống== | ==BR-019== | ==Chọn Contact có sẵn trong danh sách Contact, hoặc chọn Tạo Contact mới để nhập ảnh, họ tên, số giấy tờ, số điện thoại.== |
| Loại quan hệ | Chọn | Có | Trống | VAL-003, BR-017 | Parent/guardian hoặc Authorised pickup; đổi loại thì danh mục Mối quan hệ đổi theo. |
| Ảnh | Tải ảnh | Không | Trống | BR-016 | Ảnh khuôn mặt người đón; để trống thì hiển thị nhãn "Chưa có ảnh". |
| Họ tên | Văn bản | Có | Trống | VAL-003 | — |
| Mối quan hệ | Chọn | Có | — | VAL-003, BR-017 | Danh mục theo loại quan hệ đã chọn. |
| Vai trò | Nhóm checkbox | Không | Emergency contact, Pickup | BR-017 | Chỉ hiện khi loại quan hệ là Parent/guardian: Primary contact, Emergency contact, Billing contact, Pickup. |
| Số giấy tờ | Văn bản | Có | Trống | VAL-003, BR-003, BR-008 | NRIC/FIN (SG), MyKad (MY). |
| Số điện thoại | Điện thoại | Có | Trống | VAL-003 | — |
| Lưu | Nút | — | — | BR-015, VAL-003 | Thêm mới: lưu Approved. Sửa: giữ trạng thái. |
| Sửa | Nút | — | Hiện với Pending và Approved | FR-015 | Mở form với thông tin hiện tại. |
| Xóa | Nút + hộp xác nhận | — | Hiện với Pending và Approved chưa có yêu cầu xóa đang chờ | FR-016, BR-020 | "Bạn có chắc muốn xóa người đón <tên>? Người đón chỉ bị xóa khi phụ huynh xác nhận." Xóa / Huỷ. |
| Yêu cầu xóa từ centre (Parents App) | Nhãn + nút Xác nhận / Từ chối | — | Hiện khi centre có yêu cầu xóa người đón đang chờ | FR-016, BR-020 | Xác nhận: người đón sang Removed. Từ chối: giữ nguyên. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-005 | Lưu người đón thêm trên SMS web: trẻ, ==Contact (có sẵn hoặc tạo mới)==, ảnh nếu có, loại quan hệ, mối quan hệ, vai trò (với Parent/guardian), họ tên, loại và số giấy tờ (đầy đủ), số điện thoại, trạng thái Approved, nguồn tạo SMS web, người tạo, thời điểm. Ghi lịch sử mỗi lần thêm, sửa (giá trị cũ và mới), gửi yêu cầu xóa và kết quả xác nhận của phụ huynh theo DATA-006. |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-024 | Phụ huynh của Emma gọi tới centre nhờ thêm bà Lim. | Centre Director thêm bà Lim cho Emma với loại quan hệ Authorised pickup, mối quan hệ Grandparent, đủ ảnh, họ tên, NRIC, điện thoại và lưu. | Bà Lim có trạng thái Approved; giáo viên thấy bà Lim trên danh sách người đón; phụ huynh thấy bà Lim Approved trong Parents App; lịch sử ghi thao tác thêm, nguồn SMS web, người thực hiện, thời điểm. | FR-014, BR-014, BR-015, DATA-005 |
| AC-025 | Như AC-024 nhưng chưa có ảnh của bà Lim. | Centre Director để trống Ảnh và lưu; hôm sau mở Sửa, tải ảnh và lưu. | Lần đầu: bà Lim được lưu Approved với nhãn "Chưa có ảnh". Lần sau: ảnh hiển thị, nhãn mất; lịch sử ghi thao tác sửa. | FR-015, BR-016, BR-018 |
| AC-026 | Centre Director đang thêm người đón cho Emma. | Để trống Số điện thoại và lưu. | Không lưu; lỗi hiển thị dưới Số điện thoại. | VAL-003 |
| AC-027 | Centre Director đang thêm người đón cho Emma. | Chọn loại quan hệ Parent/guardian, rồi đổi sang Authorised pickup. | Với Parent/guardian: danh mục Mối quan hệ gồm Mother, Father, Legal Guardian, MSF Foster Parent, Head, Children Home, Any Other Caregiver; nhóm Vai trò hiện, Emergency contact và Pickup được chọn sẵn. Với Authorised pickup: danh mục gồm Grandparent, Sibling, Uncle, Aunt, Cousin, Helper, Others; không có nhóm Vai trò. | FR-014, BR-017 |
| AC-028 | Bà Lim Approved, số điện thoại 91234567. | School Admin sửa số điện thoại thành 98765432 và lưu. | Bà Lim giữ Approved với số mới; hệ thống lưu giá trị cũ 91234567, giá trị mới 98765432, người sửa, thời điểm. | FR-015, BR-014, BR-018 |
| AC-029 | Bà Lim Approved cho Emma. | Centre Director chọn xóa bà Lim và xác nhận. | Bà Lim vẫn Approved với nhãn chờ phụ huynh xác nhận xóa và vẫn được chọn khi check-out; phụ huynh nhận thông báo yêu cầu xóa; lịch sử ghi yêu cầu xóa. | FR-016, BR-020, DATA-005 |
| AC-030 | Bà Lim (NRIC S1234567A) đang Approved cho Emma. | Centre Director thêm người đón mới cho Emma với NRIC S1234567A. | Không lưu; hiển thị "Người này đã có trong danh sách người đón của trẻ." | BR-008, VAL-003 |
| AC-031 | Centre Director mở hồ sơ Emma › Relationship. | Chọn Thêm người đón, nhập đủ thông tin và lưu. | Trẻ là Emma được chọn sẵn; người đón lưu Approved và hiển thị trên tab Relationship của Emma. | FR-013, BR-015 |
| AC-032 | Centre Director gửi yêu cầu xóa bà Lim (Approved) của Emma. | Phụ huynh mở thông báo và chọn Xác nhận. | Bà Lim chuyển Removed; khi check-out không chọn được bà Lim; Centre Director và School Admin nhận thông báo. | FR-016, BR-020, DATA-005 |
| AC-033 | ==Anh Wong đã có Contact trong hệ thống.== | ==Centre Director thêm người đón cho Emma, chọn Contact anh Wong trong danh sách Contact, chọn loại quan hệ Authorised pickup, mối quan hệ Uncle và lưu.== | ==Anh Wong là người đón Approved của Emma; hệ thống không tạo Contact mới.== | ==FR-014, BR-019== |
| AC-034 | Như AC-032. | Phụ huynh chọn Từ chối. | Bà Lim giữ Approved và vẫn được chọn khi check-out; Centre Director và School Admin nhận thông báo phụ huynh từ chối. | FR-016, BR-020 |

## 6.6 BBA-169: US-006 - SMS web: Tab Relationship của hồ sơ trẻ

### User Story

Là Centre Director, tôi muốn xem trên tab Relationship của hồ sơ trẻ mọi mối quan hệ của trẻ với vai trò và trạng thái duyệt, để biết ai được đón trẻ và duyệt ngay yêu cầu đang chờ.

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-017 | Hệ thống phải hiển thị trên tab Relationship của hồ sơ trẻ danh sách các mối quan hệ của trẻ, mỗi mối quan hệ một dòng: họ tên, vai trò (quan hệ với trẻ), trạng thái duyệt nếu có (Pending, Approved); người đón có ảnh. Dòng Pending có Approve / Reject (US-004). |
| FR-018 | Hệ thống phải hiển thị người đón đã duyệt kèm ảnh trên màn đón của giáo viên. |

### Functional Flow - Main

1\. Người dùng mở hồ sơ trẻ › Relationship. Hệ thống hiển thị các mối quan hệ của trẻ với họ tên, vai trò, trạng thái duyệt; người đón có ảnh (FR-017, BR-022).


### Functional Flow - Alternative

1\. Có yêu cầu người đón Pending. Centre Director hoặc School Admin chọn Approve hoặc Reject trên dòng đó (FR-017; US-004).

### Functional Flow - Exceptions

1\. Trẻ chưa có người đón. Tab Relationship không có dòng người đón; các mối quan hệ khác vẫn hiển thị (FR-017).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-021 | Chỉ người Approved xuất hiện trong danh sách giáo viên dùng; Pending và Removed không bao giờ hiển thị cho giáo viên. Check-out chỉ chọn người trong danh sách Approved. |
| BR-022 | Tab Relationship là màn hình dùng chung cho mọi mối quan hệ của trẻ; người đón là một loại quan hệ. Tab chỉ hiển thị vai trò và trạng thái duyệt nếu có, không có lịch sử thay đổi; lịch sử vẫn được hệ thống lưu (DATA-006). |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-169: UI-US-006-01 - Hồ sơ trẻ › Relationship | Tab Relationship trên hồ sơ trẻ. Chưa có prototype. |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Danh sách mối quan hệ | Bảng | — | Mọi mối quan hệ của trẻ | FR-017, BR-022 | Họ tên, vai trò, trạng thái duyệt nếu có, ảnh người đón, nhãn chờ phụ huynh xác nhận xóa; dòng Pending có Approve / Reject. Teacher chỉ thấy người đón Approved (BR-021). |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-006 | Ghi lịch sử mỗi thao tác: thêm, sửa, duyệt, từ chối, gỡ, yêu cầu xóa, xác nhận hoặc từ chối xóa; người thực hiện, thời điểm, nguồn (Parents App hoặc SMS web), lý do; giá trị cũ và mới khi sửa. |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-035 | Emma có bà Lim Approved, ông Tan Pending. | Giáo viên mở hồ sơ Emma › Relationship. | Chỉ bà Lim hiển thị kèm ảnh. | FR-017, BR-021 |
| AC-036 | Emma có bố (phụ huynh), bà Lim (người đón, Approved), ông Tan (người đón, Pending). | Centre Director mở hồ sơ Emma › Relationship. | 3 dòng với vai trò và trạng thái duyệt; dòng ông Tan có Approve / Reject; tab không có lịch sử thay đổi. | FR-017, BR-022 |
| AC-037 | Emma có bà Lim Approved, ông Tan Pending. | Giáo viên mở màn đón của Emma khi check-out. | Chỉ bà Lim hiển thị kèm ảnh và được chọn. | FR-018, BR-021 |

# 7. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRS này |
|---|---|
| Người đón (Authorised pickup person) | Người được phụ huynh ủy quyền đón trẻ và được centre duyệt. |
| Pending / Approved / Rejected / Removed | Chờ duyệt / Đã duyệt / Bị từ chối / Đã gỡ. |
| Duyệt hàng loạt | Duyệt nhiều yêu cầu Pending trong một thao tác. |
| NRIC/FIN, MyKad | Giấy tờ tuỳ thân Singapore, Malaysia; hiển thị che còn 4 ký tự cuối. |
| Contact | ==Người liên hệ trong hệ thống, lưu thông tin cá nhân dùng chung; người đón là một Contact nối với trẻ bằng Relationship.== |
| Thêm thay phụ huynh | Centre Director hoặc School Admin thêm, sửa, xóa người đón trên SMS web khi phụ huynh không tự làm được trên Parents App (BR-014). |
| Nguồn tạo | Nơi tạo người đón: Parents App hoặc SMS web; ghi trong lịch sử. |
| My Approvals | Màn hình duyệt trên SMS web; yêu cầu người đón Pending được duyệt hoặc từ chối tại đây. |
| Tab Relationship | Tab trên hồ sơ trẻ, dùng chung cho mọi mối quan hệ của trẻ (gồm người đón): hiển thị vai trò và trạng thái duyệt; cho duyệt yêu cầu và thêm, sửa, xóa người đón; không có lịch sử. |
| Yêu cầu xóa | Yêu cầu Centre Director hoặc School Admin tạo khi xóa người đón trên SMS web; chỉ có hiệu lực khi phụ huynh xác nhận (BR-020). |

# 8. Phụ lục

## 8.1 Thông báo

| **Thông báo** | **Người nhận** | **Kênh** | **Khi** |
|---|---|---|---|
| **New pickup request** | Centre Director, School Admin | In-app (web) | Phụ huynh thêm người đón |
| **Pickup request result** | Phụ huynh gửi yêu cầu | Push + in-app | Yêu cầu được duyệt hoặc bị từ chối |
| **Pickup person removed** | Centre Director, School Admin | In-app (web) | Phụ huynh gỡ người đón |
| **Pickup removal request** | Phụ huynh của trẻ | Push + in-app | Centre Director / School Admin xóa người đón trên SMS web |
| **Pickup removal result** | Centre Director, School Admin | In-app (web) | Phụ huynh xác nhận hoặc từ chối yêu cầu xóa |

## 8.2 Chuyển trạng thái

| Từ | Thao tác | Sang |
|---|---|---|
| — | Phụ huynh gửi yêu cầu | Pending |
| — | Centre Director / School Admin thêm trên SMS web | Approved |
| Pending | Centre Director / School Admin duyệt | Approved |
| Pending | Centre Director / School Admin từ chối có lý do | Rejected |
| Pending, Approved | Phụ huynh gỡ | Removed |
| Pending, Approved | Centre Director / School Admin xóa trên SMS web, phụ huynh xác nhận | Removed |
| Pending, Approved | Centre Director / School Admin xóa trên SMS web, phụ huynh từ chối hoặc chưa xác nhận | Giữ nguyên |
| Pending, Approved | Centre Director / School Admin sửa trên SMS web | Giữ nguyên |
| Rejected, Removed | Phụ huynh gửi lại | Yêu cầu mới Pending |
