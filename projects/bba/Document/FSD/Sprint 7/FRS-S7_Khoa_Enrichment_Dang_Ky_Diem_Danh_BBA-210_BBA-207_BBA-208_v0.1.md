**[FRS] Khóa Enrichment, đăng ký cho trẻ và điểm danh (BBA-210, BBA-207, BBA-208)**

Dự án: Busy Bees Asia CRM / SMS     Module: Learning › Enrichment

Tính năng: Danh mục khóa Enrichment; đăng ký trẻ vào khóa; sổ điểm danh Enrichment

Mã tài liệu: FRS-S7_BBA-210_BBA-207_BBA-208

Phiên bản: 0.1     Trạng thái: Chờ xác nhận     Ngày: 23/12/2026

Người soạn: Business Analysis     Người duyệt: Hai Nguyen     Xác nhận: BBA

# 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 23/12/2026 | Business Analysis | Tạo tài liệu cho BBA-210, BBA-207, BBA-208. | Chờ xác nhận |

# 2. Mục tiêu và bối cảnh

HQ Enrichment team quản lý danh mục khóa Enrichment dùng chung, đăng ký trẻ vào khóa và lớp Enrichment. Enrichment Trainer điểm danh trẻ theo từng buổi của lớp mình phụ trách. Điểm danh Enrichment lưu riêng, không tính vào điểm danh của centre. Hồ sơ trẻ hiển thị các khóa Enrichment trẻ đã và đang học.

# 3. Phạm vi

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| **Khóa Enrichment (BBA-210):** xem, tìm kiếm, lọc, tạo, sửa, xóa khóa; trạng thái khóa.<br>**Đăng ký trẻ (BBA-207):** thêm một trẻ vào khóa và lớp, sửa, kết thúc đăng ký; trạng thái đăng ký; hiển thị trong hồ sơ trẻ.<br>**Điểm danh (BBA-208):** danh sách buổi theo lớp và tháng, buổi tới, điểm danh Present / Absent, sửa điểm danh, lịch sử. | Tạo và quản lý lớp Enrichment (lịch, trainer, đóng lớp): FRS này dùng lớp đã có.<br>Học bù: đánh dấu, đếm số buổi cần bù, xếp buổi bù (Phase 2, chờ chốt ở OQ-001).<br>Tính phí và hóa đơn Enrichment (BBA-209).<br>Học thử, dời buổi, nhập và xuất danh sách, đăng ký từ Parents App. |

# 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| HQ Enrichment team | Khóa, lớp, đăng ký Enrichment. | Xem, tạo, sửa, xóa khóa; thêm, sửa, kết thúc đăng ký của trẻ; xem điểm danh. |
| HQ Admin | Khóa, lớp, đăng ký Enrichment. | Mọi quyền của HQ Enrichment team; điểm danh và sửa điểm danh. |
| Enrichment Trainer | Lớp Enrichment được giao. | Xem buổi, điểm danh và sửa điểm danh của lớp mình. |
| Hệ thống | Mọi lớp và đăng ký Enrichment. | Tạo danh sách buổi, cập nhật trạng thái đăng ký, ghi lịch sử. |

# 5. Tổng quan và phân rã tính năng

| **Module** | **Tính năng** | **Mô tả** | **User Story** |
|---|---|---|---|
| **Khóa Enrichment** | Xem danh mục khóa | Danh sách, tìm kiếm, lọc, chi tiết, lịch sử của khóa. | US-001 |
| Khóa Enrichment | Tạo, sửa, xóa khóa | Tên khóa, đơn vị cung cấp, cấp độ áp dụng, cách tính phí, mô tả, trạng thái. | US-002 |
| **Đăng ký Enrichment** | Đăng ký trẻ vào khóa | Thêm, sửa, kết thúc đăng ký của một trẻ; trạng thái đăng ký; hiển thị trong hồ sơ trẻ. | US-003 |
| **Điểm danh Enrichment** | Sổ điểm danh theo buổi | Danh sách buổi, buổi tới, điểm danh, sửa điểm danh, lịch sử. | US-004 |

# 6. Yêu cầu chức năng theo User Story

## 6.1 BBA-210: US-001 - Xem danh mục khóa Enrichment

### User Story

Là HQ Enrichment team, tôi muốn xem danh mục khóa Enrichment, để biết khóa nào đang dùng, do đơn vị nào cung cấp, dành cho cấp độ nào và tính phí theo cách nào.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-001 | Xem danh sách khóa Enrichment; tìm kiếm, lọc danh sách. |
| FR-002 | Xem chi tiết và lịch sử thay đổi của một khóa. |

### Functional Flow - Main

1\. Người dùng mở Learning › Enrichment › Courses. Hệ thống hiển thị danh sách khóa (FR-001, BR-001, BR-002).
2\. Người dùng tìm kiếm hoặc lọc danh sách (FR-001).
3\. Người dùng chọn một khóa. Hệ thống hiển thị chi tiết và lịch sử thay đổi của khóa (FR-002).

### Functional Flow - Alternative

1\. Không có.

### Functional Flow - Exceptions

1\. Không có khóa khớp tìm kiếm, bộ lọc. Hệ thống hiển thị danh sách trống (VAL-001).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-001 | Xem, tạo, sửa, xóa khóa là bốn quyền cấp theo vai trò. HQ Enrichment team và HQ Admin có cả bốn quyền. |
| BR-002 | Danh sách sắp xếp theo tên khóa A–Z, phân trang 20 / 50 / 100 dòng. |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | Không có dữ liệu khớp tìm kiếm, bộ lọc. | Hiển thị danh sách trống với thông báo “Không có kết quả phù hợp.” |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-210: UI-US-001-01 - Enrichment courses |  |
| BBA-210: UI-US-001-02 - Course details |  |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Tìm kiếm | Ô tìm kiếm | — | Trống | FR-001 | Tìm theo tên khóa, đơn vị cung cấp. |
| Bộ lọc Level / Price model / Status | Chọn | — | All | FR-001 | Lọc danh sách; các bộ lọc áp dụng đồng thời. |
| Bảng khóa | Bảng | — | Theo BR-002 | BR-002 | Cột: Course name, Provider, Levels, Price model, Status, Thao tác. |
| Create course / Edit / Delete | Nút | — | Hiện khi có quyền | BR-001 | Mở chức năng ở US-002. |
| Course details | Màn hình chi tiết | — | — | FR-002 | Course name, Provider, Levels, Price model, Description, Status; lịch sử thay đổi, mới nhất trước. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-001 | Đọc khóa Enrichment (tên khóa, đơn vị cung cấp, cấp độ áp dụng, cách tính phí, mô tả, trạng thái) và lịch sử thay đổi theo DATA-002. |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-001 | Danh mục có Speech & Drama, Mandarin Explorers, Art Studio. | HQ Enrichment team mở Courses. | Danh sách hiển thị theo thứ tự Art Studio, Mandarin Explorers, Speech & Drama, đủ các cột Course name, Provider, Levels, Price model, Status. | FR-001; BR-002 |
| AC-002 | Mandarin Explorers áp dụng cho K1, K2; Art Studio áp dụng cho Nursery. | HQ Enrichment team lọc Level = K1. | Danh sách chỉ còn Mandarin Explorers. | FR-001 |
| AC-003 | Không khóa nào có tên hoặc đơn vị cung cấp chứa “abc”. | HQ Enrichment team tìm “abc”. | Danh sách trống, hiển thị “Không có kết quả phù hợp.” | VAL-001 |
| AC-004 | Mô tả của Mandarin Explorers đã sửa một lần sau khi tạo. | HQ Enrichment team mở chi tiết Mandarin Explorers. | Chi tiết hiển thị đủ sáu trường của khóa và 2 dòng lịch sử (tạo, sửa), mới nhất trước. | FR-002; DATA-001 |
| AC-005 | Người dùng chỉ có quyền xem khóa. | Người dùng mở Courses. | Danh sách hiển thị; không có Create course, Edit, Delete. | BR-001 |

## 6.2 BBA-210: US-002 - Tạo, sửa, xóa khóa Enrichment

### User Story

Là HQ Enrichment team, tôi muốn tạo, sửa và xóa khóa Enrichment, để danh mục luôn đúng khi thiết lập lớp và đăng ký trẻ.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-003 | Tạo khóa Enrichment. |
| FR-004 | Sửa thông tin và trạng thái của khóa. |
| FR-005 | Xóa khóa chưa được sử dụng. |

### Functional Flow - Main

1\. Người dùng chọn Create course (FR-003, BR-001).
2\. Người dùng nhập tên khóa, đơn vị cung cấp, cấp độ áp dụng, cách tính phí, mô tả, trạng thái rồi chọn Save (BR-003, BR-004).
3\. Hệ thống lưu khóa, hiển thị khóa trong danh sách và ghi lịch sử (FR-003).

### Functional Flow - Alternative

1\. Người dùng chọn Edit, sửa thông tin hoặc trạng thái rồi chọn Save. Hệ thống lưu và ghi lịch sử (FR-004, BR-005).
2\. Người dùng chọn Delete và xác nhận. Hệ thống xóa khóa (FR-005, BR-006).
3\. Người dùng chọn Cancel. Hệ thống không thay đổi dữ liệu (FR-003, FR-004, FR-005).

### Functional Flow - Exceptions

1\. Thiếu trường bắt buộc. Hệ thống không lưu và báo lỗi tại trường (VAL-002).
2\. Trùng tên khóa và đơn vị cung cấp. Hệ thống không lưu và báo lỗi (VAL-003).
3\. Khóa đã được sử dụng. Hệ thống không xóa và báo lỗi (VAL-004).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-003 | Khóa có trạng thái Active hoặc Inactive, mặc định Active. Chỉ khóa Active được chọn khi thiết lập lớp và đăng ký trẻ. |
| BR-004 | Cách tính phí (Price model) là một trong ba giá trị: Per session, Per term, Per package. Khóa không lưu số tiền; số tiền lấy từ khoản phí của đăng ký. |
| BR-005 | Sửa khóa hoặc chuyển khóa sang Inactive không làm thay đổi các đăng ký đã có của khóa. |
| BR-006 | Chỉ xóa được khóa chưa có lớp và chưa có đăng ký nào. Khóa đã được sử dụng thì chuyển sang Inactive. |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-002 | Thiếu Course name, Levels, Price model hoặc Status. | Không lưu. Hiển thị dưới trường: “Trường này là bắt buộc.” |
| VAL-003 | Đã có khóa cùng tên và cùng đơn vị cung cấp. | Không lưu. Hiển thị: “Khóa này đã có trong danh mục.” |
| VAL-004 | Xóa khóa đã có lớp hoặc đăng ký. | Không xóa. Hiển thị: “Khóa đã được sử dụng, không xóa được. Chuyển trạng thái sang Inactive để ngừng dùng.” |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-210: UI-US-002-01 - Create / Edit course |  |
| BBA-210: UI-US-002-02 - Delete course |  |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Course name | Văn bản | Có | Trống | VAL-002; VAL-003 | Tên khóa. |
| Provider | Văn bản | Không | Trống | VAL-003 | Đơn vị cung cấp khóa. |
| Levels | Chọn nhiều | Có | Trống | VAL-002 | Danh sách level của hệ thống: Infant Care, Playgroup, Pre-Nursery, Nursery, K1, K2. |
| Price model | Chọn | Có | Trống | VAL-002; BR-004 | Per session, Per term, Per package. |
| Description | Văn bản nhiều dòng | Không | Trống | — | Mô tả khóa. |
| Status | Chọn | Có | Active | VAL-002; BR-003 | Active hoặc Inactive. |
| Delete course | Hộp xác nhận | — | — | BR-006; VAL-004 | Hiển thị “Xóa khóa này khỏi danh mục?” và tên khóa; nút Cancel, Delete. |
| Cancel / Save | Nút | — | — | FR-003; FR-004 | Cancel đóng form, không lưu; Save lưu khóa. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-002 | Lưu khóa với các trường ở UI Components. Ghi lịch sử mỗi lần tạo, sửa, xóa: người thực hiện, thời điểm, giá trị cũ, giá trị mới. |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-006 | Chưa có khóa Swimming. | HQ Enrichment team tạo khóa Swimming, Provider “Partner pool”, Levels K1, K2, Price model Per session và Save. | Swimming có trong danh sách với Status Active; lịch sử có dòng tạo khóa với người tạo và thời điểm. | FR-003; BR-003; BR-004; DATA-002 |
| AC-007 | Form Create course đang mở. | HQ Enrichment team để trống Course name, Levels, Price model và chọn Save. | Không lưu; “Trường này là bắt buộc.” hiển thị dưới ba trường. | VAL-002 |
| AC-008 | Đã có Swimming của Partner pool. | HQ Enrichment team tạo thêm Swimming, Provider “Partner pool” và Save. | Không lưu; hiển thị “Khóa này đã có trong danh mục.” | VAL-003 |
| AC-009 | Art Studio có 3 trẻ đang học. | HQ Enrichment team chuyển Art Studio sang Inactive. | Art Studio không có trong danh sách khóa khi thêm đăng ký; 3 đăng ký hiện có giữ nguyên trạng thái. | FR-004; BR-003; BR-005 |
| AC-010 | Swimming chưa có lớp và chưa có đăng ký. | HQ Enrichment team chọn Delete và xác nhận. | Swimming không còn trong danh mục. | FR-005; BR-006 |
| AC-011 | Mandarin Explorers có một đăng ký đã kết thúc. | HQ Enrichment team chọn Delete và xác nhận. | Khóa không bị xóa; hiển thị thông báo ở VAL-004. | BR-006; VAL-004 |
| AC-012 | Form Edit của Swimming đang mở, Description đã sửa. | HQ Enrichment team chọn Cancel. | Description của Swimming không đổi; lịch sử không có dòng mới. | FR-004; DATA-002 |

## 6.3 BBA-207: US-003 - Đăng ký trẻ vào khóa Enrichment

### User Story

Là HQ Enrichment team, tôi muốn thêm trẻ vào khóa Enrichment và kết thúc khi trẻ thôi học khóa, để biết trẻ học khóa nào, từ ngày nào, bao nhiêu buổi mỗi tuần và theo khoản phí nào.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-006 | Xem danh sách đăng ký Enrichment; tìm kiếm, lọc danh sách. |
| FR-007 | Thêm đăng ký: trẻ, khóa, lớp, ngày bắt đầu, khoản phí, số buổi mỗi tuần. |
| FR-008 | Sửa ngày bắt đầu, ngày kết thúc, khoản phí, số buổi mỗi tuần của đăng ký. |
| FR-009 | Kết thúc đăng ký của trẻ. |
| FR-010 | Tự động cập nhật trạng thái đăng ký theo ngày, theo lớp và theo tình trạng của trẻ ở centre. |
| FR-011 | Hiển thị các đăng ký của trẻ trong tab Enrichment của hồ sơ trẻ. |
| FR-012 | Xem lịch sử của đăng ký. |

### Functional Flow - Main

1\. Người dùng mở Learning › Enrichment › Students. Hệ thống hiển thị danh sách đăng ký (FR-006).
2\. Người dùng chọn Add child, chọn trẻ, khóa và lớp (FR-007, BR-007, BR-008, BR-009).
3\. Người dùng nhập ngày bắt đầu, khoản phí, số buổi mỗi tuần rồi chọn Save (FR-007, BR-010).
4\. Hệ thống lưu đăng ký, đặt trạng thái và ghi lịch sử (FR-010, FR-012, BR-011).
5\. Đăng ký hiển thị trong tab Enrichment của hồ sơ trẻ (FR-011, BR-016).

### Functional Flow - Alternative

1\. Người dùng chọn Edit, sửa đăng ký rồi chọn Save. Hệ thống lưu và ghi lịch sử (FR-008, FR-012).
2\. Người dùng chọn End enrolment, nhập ngày kết thúc và xác nhận. Hệ thống kết thúc đăng ký (FR-009, BR-012).
3\. Trẻ thôi học hoặc tạm nghỉ ở centre, hoặc lớp bị đóng. Hệ thống cập nhật đăng ký (FR-010, BR-013, BR-014, BR-015).

### Functional Flow - Exceptions

1\. Thiếu trường bắt buộc hoặc giá trị không hợp lệ. Hệ thống không lưu và báo lỗi tại trường (VAL-005, VAL-006, VAL-007).
2\. Trẻ đang có đăng ký trong lớp đã chọn. Hệ thống không lưu và báo lỗi (VAL-008).
3\. Không có đăng ký khớp tìm kiếm, bộ lọc. Hệ thống hiển thị danh sách trống (VAL-001).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-007 | Một đăng ký gắn một trẻ với một lớp của một khóa. Một trẻ học được nhiều khóa cùng lúc. Trẻ học lại lớp cũ thì tạo đăng ký mới; đăng ký cũ giữ nguyên. |
| BR-008 | Chỉ chọn được trẻ chưa thôi học ở centre. |
| BR-009 | Chỉ chọn được khóa Active có cấp độ áp dụng gồm level của trẻ, và lớp Active của khóa đó. |
| BR-010 | Khoản phí chọn từ danh sách khoản phí Active thuộc nhóm Enrichment. |
| BR-011 | Trạng thái đăng ký: Not start (chưa tới ngày bắt đầu); Inprocess (đang học); Temporary withdrawal (trẻ đang tạm nghỉ ở centre); Withdrawn (đã kết thúc đăng ký hoặc trẻ thôi học ở centre); Finished (lớp bị đóng). |
| BR-012 | Kết thúc đăng ký phải có ngày kết thúc. Ngày kết thúc là ngày học cuối; sau ngày này đăng ký có trạng thái Withdrawn, lý do “Removed from the class”. Điểm danh đã ghi được giữ nguyên. |
| BR-013 | Trẻ thôi học ở centre thì mọi đăng ký chưa kết thúc của trẻ có ngày kết thúc là ngày học cuối ở centre; sau ngày này trạng thái là Withdrawn, lý do “Left the school”. |
| BR-014 | Trong thời gian trẻ tạm nghỉ ở centre, đăng ký đang học có trạng thái Temporary withdrawal; trẻ đi học lại thì về Inprocess. |
| BR-015 | Lớp bị đóng thì đăng ký chưa kết thúc của lớp có ngày kết thúc là ngày đóng lớp, trạng thái Finished, lý do “Class closed”. |
| BR-016 | Chỉ HQ Enrichment team và HQ Admin thêm, sửa, kết thúc đăng ký, tại Learning › Enrichment. Hồ sơ trẻ chỉ hiển thị. |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-005 | Thiếu Child, Course, Class, Start date, Fee item hoặc Sessions per week; thiếu End date khi kết thúc đăng ký. | Không lưu. Hiển thị dưới trường: “Trường này là bắt buộc.” |
| VAL-006 | Ngày kết thúc trước ngày bắt đầu. | Không lưu. Hiển thị: “Ngày kết thúc không được trước ngày bắt đầu.” |
| VAL-007 | Số buổi mỗi tuần không phải số nguyên từ 1 trở lên. | Không lưu. Hiển thị: “Nhập số nguyên từ 1 trở lên.” |
| VAL-008 | Trẻ đang có đăng ký chưa kết thúc trong lớp đã chọn. | Không lưu. Hiển thị: “Trẻ đã có trong lớp này.” |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-207: UI-US-003-01 - Enrichment students |  |
| BBA-207: UI-US-003-02 - Add child / Edit enrolment |  |
| BBA-207: UI-US-003-03 - End enrolment |  |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Tìm kiếm | Ô tìm kiếm | — | Trống | FR-006 | Tìm theo tên trẻ. |
| Bộ lọc Centre / Course / Class / Status | Chọn | — | All | FR-006 | Lọc danh sách; các bộ lọc áp dụng đồng thời. |
| Bảng đăng ký | Bảng | — | Tên trẻ A–Z | FR-006; BR-011 | Cột: Child name, Home centre, Course, Class, Sessions per week, Fee item, Start date, End date, Status, Thao tác. Trạng thái Withdrawn, Finished hiển thị kèm lý do. |
| Child | Chọn, có tìm kiếm | Có | Trống | VAL-005; BR-008 | Chỉ đọc khi sửa. |
| Course | Chọn | Có | Trống | VAL-005; BR-009 | Danh sách theo level của trẻ. Chỉ đọc khi sửa. |
| Class | Chọn | Có | Trống | VAL-005; VAL-008; BR-009 | Danh sách lớp của khóa đã chọn, kèm ngày, giờ học. Chỉ đọc khi sửa. |
| Start date | Ngày | Có | Trống | VAL-005; VAL-006 | Ngày bắt đầu học. |
| End date | Ngày | Có khi kết thúc đăng ký | Trống | VAL-005; VAL-006; BR-012 | Ngày học cuối. |
| Fee item | Chọn | Có | Trống | VAL-005; BR-010 | Khoản phí áp cho đăng ký. |
| Sessions per week | Số | Có | Trống | VAL-005; VAL-007 | Số buổi mỗi tuần của trẻ. |
| End enrolment | Hộp xác nhận | — | Hiện khi đăng ký chưa kết thúc | FR-009; BR-012 | Tên trẻ, khóa, lớp, End date; nút Cancel, Confirm. |
| History | Danh sách | — | Mới nhất trước | FR-012 | Thêm, sửa, kết thúc, người thực hiện, thời điểm. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-003 | Lưu đăng ký: trẻ, khóa, lớp, ngày bắt đầu, ngày kết thúc, khoản phí, số buổi mỗi tuần, trạng thái, lý do rời lớp. Ghi lịch sử mỗi lần thêm, sửa, kết thúc, kể cả thay đổi do hệ thống: người thực hiện, thời điểm, giá trị cũ, giá trị mới. |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-013 | Ethan học K1. Mandarin Explorers áp dụng cho K1, có lớp thứ Ba 15:30–16:15 Active. Hôm nay là 04/01/2027. | HQ Enrichment team thêm Ethan vào lớp này, Start date 05/01/2027, chọn khoản phí, Sessions per week 1 và Save. | Danh sách có đăng ký của Ethan với Status Not start; tab Enrichment trong hồ sơ của Ethan có Mandarin Explorers; lịch sử có dòng thêm đăng ký. | FR-006; FR-007; FR-011; FR-012; BR-011; DATA-003 |
| AC-014 | Đăng ký của Ethan có Start date 05/01/2027, Status Not start. | Tới ngày 05/01/2027. | Status là Inprocess. | FR-010; BR-011 |
| AC-015 | Ethan đang học Mandarin Explorers. | HQ Enrichment team thêm Ethan vào lớp Speech & Drama. | Ethan có hai đăng ký, cả hai hiển thị trong hồ sơ trẻ. | BR-007; FR-011 |
| AC-016 | Ethan học K1; Art Studio chỉ áp dụng cho Nursery; Swimming là khóa Inactive. | HQ Enrichment team chọn Ethan và mở danh sách Course. | Danh sách không có Art Studio, Swimming. | BR-009 |
| AC-017 | Hệ thống có khoản phí nhóm Enrichment Active, khoản phí nhóm Enrichment Inactive và khoản phí nhóm Tuition. | HQ Enrichment team mở danh sách Fee item. | Danh sách chỉ có khoản phí nhóm Enrichment Active. | BR-010 |
| AC-018 | Form Add child đang mở, đã chọn trẻ, khóa, lớp. | HQ Enrichment team để trống Start date và chọn Save. | Không lưu; “Trường này là bắt buộc.” hiển thị dưới Start date. | VAL-005 |
| AC-019 | Form Add child đang mở. | HQ Enrichment team nhập Sessions per week là 0 và chọn Save. | Không lưu; hiển thị “Nhập số nguyên từ 1 trở lên.” | VAL-007 |
| AC-020 | Ethan có đăng ký Inprocess trong lớp Mandarin Explorers thứ Ba. | HQ Enrichment team thêm Ethan vào cùng lớp. | Không lưu; hiển thị “Trẻ đã có trong lớp này.” | VAL-008 |
| AC-021 | Đăng ký của Ethan có Sessions per week 1. | HQ Enrichment team sửa thành 2 và Save. | Danh sách hiển thị 2; lịch sử có dòng sửa với giá trị cũ 1, giá trị mới 2. | FR-008; FR-012 |
| AC-022 | Đăng ký của Ethan bắt đầu 05/01/2027 và đã có điểm danh. | HQ Enrichment team chọn End enrolment, End date 26/01/2027 và xác nhận. | Tới hết 26/01/2027 Status là Inprocess; từ 27/01/2027 là Withdrawn, lý do “Removed from the class”; điểm danh đã ghi còn nguyên. | FR-009; BR-012 |
| AC-023 | Đăng ký của Ethan bắt đầu 05/01/2027. | HQ Enrichment team kết thúc đăng ký với End date 04/01/2027. | Không lưu; hiển thị “Ngày kết thúc không được trước ngày bắt đầu.” | VAL-006 |
| AC-024 | Ethan đã rời lớp Mandarin Explorers ngày 26/01/2027. | HQ Enrichment team thêm Ethan vào lại lớp này, Start date 02/03/2027. | Có đăng ký mới; đăng ký cũ giữ End date 26/01/2027. | BR-007 |
| AC-025 | Noah học hai lớp Enrichment; ngày học cuối ở centre là 29/01/2027. | Qua ngày 29/01/2027. | Cả hai đăng ký có End date 29/01/2027, Status Withdrawn, lý do “Left the school”. | FR-010; BR-013 |
| AC-026 | Noah đã thôi học ở centre. | HQ Enrichment team tìm Noah trong Add child. | Không có Noah trong danh sách chọn. | BR-008 |
| AC-027 | Rayyan đang học Swimming và tạm nghỉ ở centre từ 08/02/2027 tới 19/02/2027. | Xem đăng ký của Rayyan ngày 10/02/2027 và ngày 22/02/2027. | Ngày 10/02/2027 Status là Temporary withdrawal; ngày 22/02/2027 là Inprocess. | BR-014 |
| AC-028 | Lớp Art Studio có 3 trẻ đang học, bị đóng ngày 26/02/2027. | Xem đăng ký của 3 trẻ sau khi lớp đóng. | Cả 3 đăng ký có End date 26/02/2027, Status Finished, lý do “Class closed”. | BR-015 |
| AC-029 | Teacher mở tab Enrichment trong hồ sơ của Ethan. | Teacher xem các khóa của Ethan. | Tab chỉ hiển thị; không có Add child, Edit, End enrolment. | BR-016 |

## 6.4 BBA-208: US-004 - Sổ điểm danh Enrichment theo buổi

### User Story

Là Enrichment Trainer, tôi muốn điểm danh trẻ theo từng buổi của lớp mình và biết buổi tới là ngày nào, để theo dõi trẻ có mặt hay vắng ở lớp Enrichment.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-013 | Xem các buổi của lớp trong tháng và buổi tới của lớp; lọc theo centre, lớp, tháng. |
| FR-014 | Điểm danh Present hoặc Absent cho từng trẻ của buổi. |
| FR-015 | Đánh dấu cả lớp Present (Mark all present). |
| FR-016 | Sửa điểm danh đã lưu. |
| FR-017 | Xem lịch sử điểm danh của buổi. |

### Functional Flow - Main

1\. Enrichment Trainer mở Learning › Enrichment › Attendance, chọn lớp và tháng. Hệ thống hiển thị các buổi trong tháng và buổi tới của lớp (FR-013, BR-017, BR-018, BR-019).
2\. Enrichment Trainer chọn một buổi. Hệ thống hiển thị danh sách trẻ của buổi (BR-020).
3\. Enrichment Trainer chọn Mark all present, đổi từng trẻ vắng thành Absent rồi chọn Save (FR-014, FR-015, BR-021).
4\. Hệ thống lưu điểm danh vào luồng Enrichment và ghi lịch sử (FR-017, BR-022).

### Functional Flow - Alternative

1\. Enrichment Trainer chọn Present hoặc Absent cho từng trẻ, không dùng Mark all present (FR-014).
2\. Enrichment Trainer mở buổi đã điểm danh, chọn Edit, sửa, nhập lý do rồi chọn Save (FR-016, BR-023).

### Functional Flow - Exceptions

1\. Còn trẻ chưa được điểm danh. Hệ thống không lưu và báo lỗi (VAL-009).
2\. Thiếu lý do khi sửa điểm danh. Hệ thống không lưu và báo lỗi (VAL-010).
3\. Buổi chưa tới ngày học. Hệ thống không cho điểm danh (VAL-011).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-017 | Enrichment Trainer chỉ thấy lớp được giao cho mình. HQ Enrichment team, HQ Admin thấy mọi lớp. Enrichment Trainer của lớp và HQ Admin điểm danh, sửa điểm danh. |
| BR-018 | Buổi của lớp được tạo theo các thứ trong tuần và giờ học của lớp. |
| BR-019 | Buổi tới là buổi gần nhất của lớp có giờ bắt đầu sau thời điểm xem. |
| BR-020 | Danh sách trẻ của buổi gồm trẻ có ngày bắt đầu không sau ngày học, chưa qua ngày kết thúc và không tạm nghỉ ở centre vào ngày học. |
| BR-021 | Mỗi trẻ trong buổi có một trạng thái Present hoặc Absent. Buổi đã lưu có trạng thái Taken; buổi chưa lưu là Not taken. |
| BR-022 | Điểm danh Enrichment lưu trong luồng Enrichment riêng, không tính vào điểm danh của centre. |
| BR-023 | Sửa điểm danh đã lưu phải có lý do. |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-009 | Còn trẻ chưa có Present hoặc Absent. | Không lưu. Hiển thị: “Còn {n} trẻ chưa điểm danh.” |
| VAL-010 | Sửa điểm danh nhưng chưa nhập lý do. | Không lưu. Hiển thị: “Nhập lý do sửa điểm danh.” |
| VAL-011 | Buổi có ngày học sau hôm nay. | Không mở điểm danh. Hiển thị: “Chưa tới ngày học của buổi này.” |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-208: UI-US-004-01 - Enrichment sessions |  |
| BBA-208: UI-US-004-02 - Session register |  |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Bộ lọc Centre / Class / Month | Chọn | — | Tháng hiện tại | FR-013; BR-017 | Lọc danh sách buổi. |
| Next session | Text | — | “—” khi không có buổi tới | BR-019 | Ngày, giờ của buổi tới của lớp đang chọn. |
| Bảng buổi | Bảng | — | Ngày tăng dần | BR-018; BR-021 | Cột: Date, Time, Class, Trainer, Present, Absent, Status (Not taken / Taken). |
| Danh sách trẻ | Danh sách | — | Tên trẻ A–Z | BR-020 | Tên trẻ và lựa chọn Present / Absent. |
| Present / Absent | Chọn một | Có | Chưa chọn | VAL-009; BR-021 | Trạng thái của trẻ trong buổi. |
| Mark all present | Nút | — | — | FR-015 | Đặt Present cho mọi trẻ; đổi lại được từng trẻ trước khi lưu. |
| Reason | Văn bản | Có khi sửa | Trống | VAL-010; BR-023 | Lý do sửa điểm danh. |
| Edit / Cancel / Save | Nút | — | Edit hiện khi buổi Taken | FR-014; FR-016 | Cancel không lưu; Save lưu điểm danh. |
| History | Danh sách | — | Mới nhất trước | FR-017 | Người điểm danh, người sửa, thời điểm, giá trị cũ, giá trị mới, lý do. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-004 | Lưu điểm danh theo lớp, buổi và trẻ trong luồng Enrichment: Present / Absent, người điểm danh, thời điểm. Ghi lịch sử mỗi lần sửa: người sửa, thời điểm, giá trị cũ, giá trị mới, lý do. |
| DATA-005 | Đọc từ lớp Enrichment: khóa, centre, các thứ trong tuần, giờ bắt đầu, giờ kết thúc, trainer, trạng thái Active / Closed, ngày đóng lớp. |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-030 | Lớp Mandarin Explorers học thứ Ba 15:30–16:15, trainer Mei Ling Chua. Thời điểm xem là 13/01/2027 09:00. | Mei Ling Chua chọn lớp và tháng 01/2027. | Danh sách có 4 buổi: 05/01, 12/01, 19/01, 26/01/2027, giờ 15:30–16:15; Next session là 19/01/2027 15:30. | FR-013; BR-018; BR-019; DATA-005 |
| AC-031 | Mei Ling Chua được giao Mandarin Explorers, không được giao Speech & Drama. | Mei Ling Chua mở bộ lọc Class. | Có Mandarin Explorers; không có Speech & Drama. | BR-017 |
| AC-032 | Buổi 12/01/2027 có 4 trẻ. | Mei Ling Chua chọn Mark all present, đổi Noah thành Absent và Save. | Buổi có Status Taken, Present 3, Absent 1; lịch sử có người điểm danh và thời điểm. | FR-014; FR-015; FR-017; BR-021; DATA-004 |
| AC-033 | Buổi 19/01/2027 có 4 trẻ; hôm nay là 19/01/2027. | Mei Ling Chua điểm danh 3 trẻ rồi chọn Save. | Không lưu; hiển thị “Còn 1 trẻ chưa điểm danh.” | VAL-009 |
| AC-034 | Ethan có End date 26/01/2027; Amira có Start date 26/01/2027; Zara có Start date 02/02/2027. | Mở buổi 26/01/2027. | Danh sách có Ethan, Amira; không có Zara. | BR-020 |
| AC-035 | Rayyan học Swimming thứ Tư và tạm nghỉ ở centre từ 08/02/2027 tới 19/02/2027. | Mở buổi 10/02/2027 và buổi 24/02/2027. | Buổi 10/02/2027 không có Rayyan; buổi 24/02/2027 có Rayyan. | BR-020 |
| AC-036 | Ethan có mặt ở centre ngày 12/01/2027 và Absent ở buổi Mandarin Explorers cùng ngày. | Xem điểm danh của centre ngày 12/01/2027. | Ethan có mặt; dữ liệu điểm danh của centre không đổi. | BR-022 |
| AC-037 | Buổi 12/01/2027 đã lưu, Noah là Absent. | Mei Ling Chua đổi Noah thành Present, nhập lý do “Ghi nhầm” và Save. | Noah là Present; lịch sử có người sửa, thời điểm, Absent → Present, “Ghi nhầm”. | FR-016; FR-017; BR-023; DATA-004 |
| AC-038 | Buổi 12/01/2027 đã lưu. | Mei Ling Chua đổi Noah thành Present, để trống lý do và Save. | Không lưu; hiển thị “Nhập lý do sửa điểm danh.” | VAL-010 |
| AC-039 | Hôm nay là 13/01/2027. | Mei Ling Chua chọn buổi 19/01/2027. | Không điểm danh được; hiển thị “Chưa tới ngày học của buổi này.” | VAL-011 |

# 7. Câu hỏi mở

| OQ | Người chốt | Câu hỏi | Bản nháp đang viết theo |
|---|---|---|---|
| OQ-001 | BBA / Hai Nguyen | Sprint 7 có làm học bù (đánh dấu buổi bù, đếm số buổi cần bù) không? Mô tả BBA-208 có, tài liệu yêu cầu Phase 1 để ngoài phạm vi. | Không làm học bù. |
| OQ-002 | Hai Nguyen | Lớp Enrichment (lịch, trainer, đóng lớp) tạo ở đâu? Sổ điểm danh cần lớp, nhưng chưa có task nào trong Sprint 7 mô tả phần này. | Lớp đã có sẵn, với dữ liệu ở DATA-005. |
| OQ-003 | BBA | Lớp học 2 buổi mỗi tuần, trẻ chỉ đăng ký 1 buổi: trẻ có trong danh sách của buổi nào? | Trẻ có trong danh sách của mọi buổi; Sessions per week chỉ để ghi nhận. |
| OQ-004 | BBA | Cấp độ áp dụng chặn hẳn hay chỉ cảnh báo khi trẻ khác level? | Chặn: chỉ hiển thị khóa đúng level của trẻ. |
| OQ-005 | BBA | Trẻ của centre khác có được học lớp Enrichment của centre này không? | Được; danh sách hiển thị Home centre của trẻ. |
| OQ-006 | BBA | Trẻ còn được học vào đúng ngày kết thúc không? | Còn: ngày kết thúc là ngày học cuối. |
| OQ-007 | BBA | Buổi trùng Public holiday: có hiện trong sổ và có tính là buổi tới không? | Buổi vẫn được tạo theo thứ trong tuần của lớp. |
| OQ-008 | BBA | Trẻ chuyển sang Graduated thì đăng ký Enrichment kết thúc ngày nào? | Chưa có quy tắc. |
| OQ-009 | Hai Nguyen | Xác nhận các quy tắc do BA đề xuất: khóa có trạng thái Active / Inactive; Provider không bắt buộc; chặn trùng tên và đơn vị cung cấp; chỉ xóa khóa chưa sử dụng; không điểm danh trước ngày học. | Như BR-003, BR-006, VAL-002, VAL-003, VAL-011. |

# 8. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRS này |
|---|---|
| Khóa Enrichment (Course) | Chương trình ngoại khóa trong danh mục dùng chung; hiển thị là Programme trong hồ sơ trẻ. |
| Lớp Enrichment (Class) | Lớp của một khóa tại một centre, có thứ trong tuần, giờ học và trainer. |
| Đăng ký (Enrolment) | Việc một trẻ học một lớp Enrichment từ ngày bắt đầu tới ngày kết thúc. |
| Buổi (Session) | Một lần học của lớp vào một ngày cụ thể. |
| Khoản phí (Fee item) | Khoản phí trong danh mục của Fees & Payments, dùng để tính phí cho đăng ký. |
| Luồng Enrichment | Dữ liệu điểm danh Enrichment, tách khỏi điểm danh của centre. |
