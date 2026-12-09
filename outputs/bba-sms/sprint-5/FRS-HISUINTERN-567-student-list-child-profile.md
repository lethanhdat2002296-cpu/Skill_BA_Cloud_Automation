# Functional Requirements Specification — Student List and Child Profile

**Dự án:** Busy Bees Asia SMS · **Phân hệ:** Teacher App — Children · **Tính năng:** HISUINTERN-567 Danh sách trẻ, hồ sơ trẻ và ghi chú của nhân viên  
**Mã tài liệu:** FRS-HISUINTERN-567_Student_List_Child_Profile · **Sprint:** 5 · **Phiên bản:** 0.1 · **Trạng thái:** BẢN NHÁP CHỜ XÁC NHẬN · **Ngày:** 01/12/2026  
**Người soạn:** Business Analysis · **Người review:** HaiNguyen · **Người duyệt:** BBA

## 1. Danh sách tính năng

| Module | Tính năng | Mô tả | User Story |
|---|---|---|---|
| Children | Danh sách trẻ | Tìm, lọc và sắp xếp trẻ thuộc các lớp được phân công. Xem biểu tượng y tế cạnh tên trẻ. | HISUINTERN-567: US-001 |
| Children | Hồ sơ trẻ và ghi chú của nhân viên | Xem thông tin của trẻ và phụ huynh, hồ sơ sức khỏe, ghi chú của nhân viên, routine trong ngày và các bài đăng có gắn thẻ trẻ. | HISUINTERN-567: US-002 |

## 2. Tính năng, quy tắc, luồng và giao diện

### 2.1 HISUINTERN-567: US-001 - Xem danh sách trẻ

#### Tính năng (Functional Requirements)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Danh sách chỉ hiển thị trẻ thuộc các lớp giáo viên được phân công. Mỗi dòng gồm ảnh, họ tên, lớp, ngày sinh và biểu tượng y tế nếu có. |
| FR-002 | Giáo viên có thể tìm trẻ theo tên, lọc theo lớp và sắp xếp theo tên hoặc ngày sinh. Mặc định, danh sách sắp xếp theo tên. |

#### Luồng chính (Main flow)

1. Giáo viên mở danh sách trẻ (FR-001; BR-001).
2. Hệ thống hiển thị trẻ của lớp đang chọn. Khi giáo viên chọn All my classes, hệ thống nhóm trẻ theo lớp (BR-002).
3. Giáo viên có thể tìm, lọc hoặc sắp xếp danh sách (FR-002), sau đó chọn một trẻ để mở hồ sơ (US-002).

#### Quy tắc nghiệp vụ (Business Rules)

| BR ID | Quy tắc |
|---|---|
| BR-001 | Giáo viên chỉ xem được trẻ thuộc các lớp được phân công. Khi giáo viên không còn được phân công một lớp, danh sách không hiển thị trẻ của lớp đó. |
| BR-002 | Khi chọn All my classes, giáo viên thấy danh sách trẻ được nhóm theo lớp. |
| BR-003 | Trên mọi danh sách trong Teacher App, hệ thống tự động hiển thị biểu tượng y tế cạnh tên trẻ có dị ứng hoặc bệnh lý đã ghi nhận trong hồ sơ sức khỏe. |

#### UI Components

| Field / Control | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Child row | List | — | Trẻ của lớp đang chọn | FR-001;BR-001;BR-003 | Ảnh, họ tên, lớp, ngày sinh, biểu tượng y tế. |
| Search | Text input | No | Trống | FR-002 | Tìm trẻ theo tên. |
| Class filter | Dropdown | No | Lớp đang chọn | FR-002;BR-002 | Chỉ chọn được lớp giáo viên được phân công. |
| Sort | Dropdown | No | Tên | FR-002 | Sắp xếp theo tên hoặc ngày sinh. |

#### Prototype

| Màn hình | Link prototype |
|---|---|
| HISUINTERN-567: UI-US-001 - Xem danh sách trẻ | https://bba-teacher.lovable.app/students |

### 2.2 HISUINTERN-567: US-002 - Xem hồ sơ trẻ và ghi chú của nhân viên

#### Tính năng (Functional Requirements)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-003 | Hồ sơ hiển thị hai nhóm thông tin. Thông tin trẻ gồm ảnh, họ tên, lớp, phòng và ngày sinh. Thông tin phụ huynh gồm họ tên, quan hệ với trẻ, số điện thoại và email. |
| FR-004 | Giáo viên chỉ xem hồ sơ sức khỏe. Hồ sơ hiển thị dị ứng, bệnh lý, tiền sử, ghi chú của gia đình, người cập nhật gần nhất, ngày cập nhật và trạng thái xác nhận khai báo của phụ huynh. |
| FR-005 | Giáo viên có thể thêm ghi chú của nhân viên. Chỉ người viết được sửa ghi chú của mình. Hệ thống lưu lịch sử mỗi lần sửa. |
| FR-006 | Hồ sơ hiển thị routine trong ngày theo loại, đường dẫn sang chức năng ghi routine và các bài đăng (Moment) có gắn thẻ trẻ. |

#### Luồng chính (Main flow)

1. Giáo viên mở hồ sơ trẻ từ danh sách (FR-003).
2. Hồ sơ hiển thị thông tin của trẻ và phụ huynh, hồ sơ sức khỏe, ghi chú của nhân viên, routine trong ngày và các bài đăng có gắn thẻ trẻ (FR-004, FR-006).
3. Giáo viên thêm ghi chú của nhân viên (FR-005; BR-005).

#### Luồng thay thế (Alternative flow)

1. Giáo viên có thể sửa ghi chú do mình viết. Hệ thống giữ nội dung cũ trong lịch sử (FR-005, BR-006).
2. Nếu nghi ngờ thông tin gia đình khai báo có sai sót, giáo viên báo Centre Director. Hồ sơ sức khỏe trên Teacher App ở chế độ chỉ xem (BR-004).

#### Quy tắc nghiệp vụ (Business Rules)

| BR ID | Quy tắc |
|---|---|
| BR-004 | Phụ huynh khai báo và cập nhật hồ sơ sức khỏe của con trên Parents App. Giáo viên xem hồ sơ trên Teacher App ở chế độ chỉ đọc. Nếu phát hiện sai sót, giáo viên báo Centre Director. |
| BR-005 | Hệ thống hiển thị ghi chú của nhân viên thành mục riêng cạnh thông tin gia đình khai báo, kèm tên người viết. Thông tin gia đình khai báo được giữ nguyên. Phụ huynh không thấy ghi chú của nhân viên. |
| BR-006 | Chỉ người viết được sửa ghi chú của mình. Hệ thống lưu lịch sử mỗi lần sửa. |
| BR-007 | Hệ thống phân biệt hai trường hợp: phụ huynh chưa khai báo và phụ huynh đã xác nhận trẻ không có dị ứng. |

#### Quy tắc kiểm tra (Validation Rules)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | Người dùng muốn sửa ghi chú do người khác viết. | Hệ thống chặn thao tác sửa. |

#### UI Components

| Field / Control | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Child information | Display | — | — | FR-003 | Ảnh, họ tên, lớp, phòng, ngày sinh. |
| Parents | Display | — | — | FR-003 | Họ tên, quan hệ với trẻ, số điện thoại và email. |
| Health record | Display | — | Chỉ xem | FR-004;BR-004;BR-007 | Dị ứng, bệnh lý, tiền sử, ghi chú của gia đình, người và ngày cập nhật gần nhất, trạng thái xác nhận khai báo. |
| Note from staff | Text input | No | Trống | FR-005;BR-005;BR-006;VAL-001 | Thêm ghi chú hoặc sửa ghi chú do mình viết. |
| Today's routines | Display | — | — | FR-006 | Hiển thị routine trong ngày theo loại, kèm đường dẫn sang chức năng ghi routine. |
| Tagged posts | List | — | — | FR-006 | Danh sách Moment có gắn thẻ trẻ đang xem. |

#### Prototype

| Màn hình | Link prototype |
|---|---|
| HISUINTERN-567: UI-US-002 - Xem hồ sơ trẻ và ghi chú của nhân viên | https://bba-teacher.lovable.app/students |
