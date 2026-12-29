**[FRS] CRUD Chương trình ngoại khóa (Enrichment programmes)**

Dự án: Busy Bees Asia CRM / SMS     Module: Learning › Enrichment programmes

Tính năng: Xem, thêm, sửa, ngừng hoạt động, xóa chương trình ngoại khóa của centre

Mã tài liệu: FRS-S7_CRUD_Enrichment_Programme

Phiên bản: 0.1     Trạng thái: Chờ xác nhận     Ngày: 29/12/2026

Người soạn: Business Analysis     Người duyệt: Hai Nguyen     Xác nhận: BBA

# 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 29/12/2026 | Business Analysis | Tạo tài liệu CRUD Chương trình ngoại khóa. | Chờ xác nhận |

# 2. Mục tiêu và bối cảnh

HQ Enrichment team khai báo các chương trình ngoại khóa của từng centre, ví dụ Mandarin, Robotics, Swimming. Mỗi chương trình được dùng để mở nhiều lớp Enrichment. Level, trainer, lịch học và khoản phí không khai ở chương trình mà chọn khi tạo lớp.

# 3. Phạm vi

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Xem, tìm kiếm, lọc danh sách chương trình.<br>Xem chi tiết chương trình và các lớp của chương trình.<br>Thêm, sửa chương trình.<br>Ngừng hoạt động, mở hoạt động lại chương trình.<br>Xóa chương trình chưa từng dùng.<br>Lịch sử từng chương trình và lịch sử chung. | Tạo, sửa, đóng lớp Enrichment; chọn level, trainer, lịch học cho lớp (BBA-210).<br>Đăng ký trẻ và điểm danh (BBA-207, BBA-208).<br>Khoản phí và bảng giá (BBA-84).<br>Đơn vị cung cấp chương trình.<br>Sao chép chương trình giữa các centre; nhập, xuất danh sách. |

# 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| HQ Enrichment team | Mọi chương trình. | Xem, thêm, sửa, ngừng hoạt động, mở hoạt động lại, xóa chương trình. |
| HQ Admin | Mọi chương trình. | Mọi quyền của HQ Enrichment team. |
| Enrichment Trainer | Chương trình có lớp được giao cho mình. | Xem chương trình, các lớp của mình và lịch sử. |
| Người dùng chỉ có quyền xem | Mọi chương trình. | Xem chương trình, các lớp và lịch sử. |
| Hệ thống | Mọi chương trình. | Kiểm tra trùng tên, đếm số lớp, chặn xóa chương trình đã dùng, ghi lịch sử. |

# 5. Tổng quan và phân rã tính năng

| **Module** | **Tính năng** | **Mô tả** | **User Story** |
|---|---|---|---|
| **Chương trình ngoại khóa** | Xem chương trình | Danh sách, tìm kiếm, lọc, chi tiết, lịch sử. | US-001 |
| Chương trình ngoại khóa | Thêm, sửa chương trình | Tên, centre, mô tả, trạng thái. | US-002 |
| Chương trình ngoại khóa | Ngừng hoạt động, mở hoạt động lại | Đổi trạng thái Active / Inactive. | US-003 |
| Chương trình ngoại khóa | Xóa chương trình | Xóa chương trình chưa từng dùng. | US-004 |

# 6. Yêu cầu chức năng theo User Story

## 6.1 US-001 - Xem chương trình ngoại khóa

### User Story

Là HQ Enrichment team, tôi muốn xem các chương trình ngoại khóa của từng centre, để biết centre có những chương trình nào và mỗi chương trình đang mở bao nhiêu lớp.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-001 | Xem danh sách chương trình; tìm kiếm, lọc danh sách. |
| FR-002 | Xem chi tiết một chương trình và các lớp của chương trình. |
| FR-003 | Xem lịch sử của một chương trình và lịch sử chung. |

### Functional Flow - Main

1\. Người dùng mở Learning › Enrichment programmes. Hệ thống hiển thị danh sách chương trình (FR-001, BR-001, BR-002, BR-003).
2\. Người dùng tìm kiếm hoặc lọc danh sách (FR-001).
3\. Người dùng chọn một chương trình. Hệ thống mở chi tiết, tab Classes, với số liệu và danh sách lớp (FR-002, BR-004).

### Functional Flow - Alternative

1\. Người dùng chọn một lớp trong tab Classes. Hệ thống mở trang của lớp đó (FR-002).
2\. Người dùng mở tab History của một chương trình, hoặc tab History ở màn danh sách để xem lịch sử chung (FR-003, BR-005).

### Functional Flow - Exceptions

1\. Không có dữ liệu khớp tìm kiếm, bộ lọc. Hệ thống hiển thị danh sách trống (VAL-001).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-001 | HQ Enrichment team và HQ Admin thêm, sửa, ngừng hoạt động, mở hoạt động lại, xóa chương trình. Enrichment Trainer chỉ thấy chương trình có lớp được giao cho mình, và chỉ thấy các lớp đó. Người dùng chỉ có quyền xem thấy mọi chương trình, không có thao tác thay đổi. |
| BR-002 | Mỗi chương trình thuộc một centre và mở được nhiều lớp. Các centre khác nhau có thể có chương trình cùng tên. Brand lấy theo centre. |
| BR-003 | Mỗi dòng của danh sách là một chương trình. Danh sách mặc định sắp xếp theo tên chương trình A–Z, cùng tên thì theo tên centre; chọn tiêu đề cột để sắp xếp theo cột đó. Phân trang 20 / 50 / 100 dòng. |
| BR-004 | Classes là tổng số lớp của chương trình, gồm cả lớp đã kết thúc và đã đóng. Open classes là số lớp Not started và In progress. Students là số trẻ đang giữ chỗ trong các lớp Open classes. Ví dụ: chương trình có 3 lớp, trong đó 1 lớp In progress có 5 trẻ và 2 lớp Ended thì Classes là 3, Open classes là 1, Students là 5. |
| BR-005 | Lịch sử gồm các lần thêm, sửa, đổi trạng thái, xóa chương trình. Lịch sử chung gồm mọi chương trình trong phạm vi xem và giữ đủ các dòng của chương trình đã xóa; Enrichment Trainer không thấy dòng của chương trình đã xóa. Dòng mới nhất hiển thị trước. |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | Không có dữ liệu khớp tìm kiếm, bộ lọc. | Hiển thị danh sách trống với thông báo “Không có kết quả phù hợp.” |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| UI-US-001-01 - Enrichment programmes | Learning › Enrichment programmes, tab Programmes: https://prototypeweb-six.vercel.app/index.html?sprint=7&tab=enrichment&list=programmes |
| UI-US-001-02 - Programme details | Chọn tên chương trình, hoặc ⋯ › View |
| UI-US-001-03 - Programme history | Tab History ở màn danh sách, hoặc tab History của chương trình |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| **Màn Enrichment programmes** |  |  |  |  |  |
| Tìm kiếm | Ô tìm kiếm | — | Trống | FR-001 | Tìm theo tên chương trình, centre, mô tả. |
| Bộ lọc Brand / Centre / Status | Chọn | — | All | FR-001 | Các bộ lọc áp dụng đồng thời. Chọn Brand thì danh sách Centre chỉ còn centre của brand đó. Status gồm Active, Inactive. |
| Bảng chương trình | Bảng | — | Theo BR-003 | BR-003; BR-004 | Cột: Programme name (kèm mô tả), Brand, Centre, Classes, Open classes, Status, Created by, Created on, Actions. |
| Total | Text | — | Số chương trình khớp bộ lọc | FR-001 | Tổng số chương trình trong danh sách. |
| Actions | Menu | — | Theo quyền và trạng thái | BR-001 | View, Edit, Make inactive hoặc Make active, Delete. Người dùng không có quyền thay đổi chỉ có View. |
| Add programme | Nút | — | Hiện khi có quyền | BR-001 | Mở form thêm chương trình ở US-002. |
| **Màn Programme details** |  |  |  |  |  |
| All programmes | Liên kết | — | — | FR-001 | Trở lại danh sách. |
| Tiêu đề | Text | — | — | FR-002 | Tên chương trình; centre; trạng thái Active / Inactive. |
| Edit / Make inactive / Make active | Nút | — | Theo quyền và trạng thái | BR-001 | Mở form sửa ở US-002 hoặc hộp xác nhận ở US-003. |
| Số liệu | Text | — | — | BR-004 | Classes, Open classes, Students. |
| Description | Text | — | Hiện khi có mô tả | FR-002 | Mô tả của chương trình. |
| Bảng lớp | Bảng | — | Tên lớp A–Z | FR-002 | Cột: Class name, Term, Level, Trainer, Weekdays, Time, Students (số trẻ / sĩ số tối đa), Status, Created by, Created on. Tìm theo tên lớp, trainer; lọc theo Status: Not started, In progress, Ended, Closed. |
| **Màn Programme history** |  |  |  |  |  |
| History | Bảng | — | Mới nhất trước | FR-003; BR-005 | Cột: When, Programme name, Centre, Action, Details, By; lịch sử của một chương trình không có cột Programme name, Centre. Tìm kiếm; lọc theo Action. Lịch sử chung có thêm bộ lọc Centre. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-001 | Đọc chương trình theo DATA-002; đọc các lớp có mã chương trình đó (BBA-210): tên, học kỳ, level, trainer, lịch học, số trẻ, sĩ số, trạng thái. |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-001 | Có ba chương trình: Mandarin ở Small Wonder Tampines, Mandarin ở Small Wonder Bukit Timah, Chess ở Small Wonder Tampines. | HQ Enrichment team mở Enrichment programmes. | Danh sách có 3 dòng theo thứ tự: Chess, Mandarin ở Small Wonder Bukit Timah, Mandarin ở Small Wonder Tampines; đủ các cột ở Bảng chương trình. | FR-001; BR-002; BR-003 |
| AC-002 | Chương trình Art Studio có mô tả “Watercolour and collage.”, trạng thái Inactive. | HQ Enrichment team tìm “collage”, sau đó lọc Status = Active. | Lần đầu có Art Studio. Sau khi lọc, không có Art Studio. | FR-001 |
| AC-003 | Mandarin có 3 lớp: 1 lớp In progress có 5 trẻ đang học, 2 lớp Ended. | HQ Enrichment team mở chi tiết Mandarin, sau đó chọn tên lớp In progress. | Classes là 3, Open classes là 1, Students là 5; bảng có 3 lớp theo tên A–Z. Khi chọn tên lớp, trang của lớp đó được mở. | FR-002; BR-004; DATA-001 |
| AC-004 | HQ Enrichment team đã thêm, sửa rồi xóa chương trình Cooking. | HQ Enrichment team, rồi Mei Ling Chua là Enrichment Trainer mở tab History ở màn danh sách. | HQ Enrichment team thấy đủ các dòng thêm, sửa, xóa của Cooking, dòng xóa ở trên cùng, đủ người thực hiện và thời điểm. Mei Ling Chua không thấy các dòng của Cooking. | FR-003; BR-005 |
| AC-005 | Mei Ling Chua dạy 1 trong 2 lớp của Mandarin và không dạy lớp nào của Robotics. | Mei Ling Chua mở Enrichment programmes và chi tiết Mandarin. | Có Mandarin, không có Robotics; Classes của Mandarin là 1 và chỉ có lớp của Mei Ling Chua; menu ⋯ chỉ có View; không có Add programme, Edit. | BR-001 |
| AC-006 | Người dùng chỉ có quyền xem. | Người dùng mở Enrichment programmes. | Thấy mọi chương trình; menu ⋯ chỉ có View; không có Add programme. | BR-001 |
| AC-007 | Không chương trình nào có tên, centre hoặc mô tả chứa “abc”. | HQ Enrichment team tìm “abc”. | Danh sách trống, hiển thị “Không có kết quả phù hợp.” | VAL-001 |

## 6.2 US-002 - Thêm, sửa chương trình ngoại khóa

### User Story

Là HQ Enrichment team, tôi muốn thêm và sửa chương trình ngoại khóa của centre, để khi tạo lớp chỉ cần chọn chương trình có sẵn.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-004 | Thêm chương trình cho một centre. |
| FR-005 | Sửa thông tin của chương trình. |

### Functional Flow - Main

1\. Người dùng chọn Add programme (FR-004, BR-001).
2\. Người dùng nhập tên chương trình, chọn centre, nhập mô tả, chọn trạng thái (BR-006, BR-007).
3\. Người dùng chọn Save. Hệ thống kiểm tra trùng tên, lưu chương trình, hiển thị trong danh sách và ghi lịch sử (FR-004, BR-006).

### Functional Flow - Alternative

1\. Người dùng chọn Edit, sửa thông tin rồi chọn Save. Hệ thống lưu, cập nhật tên và mô tả ở các lớp của chương trình và ghi lịch sử (FR-005, BR-008, BR-009).
2\. Người dùng chọn Cancel. Hệ thống không thay đổi dữ liệu (FR-004, FR-005).

### Functional Flow - Exceptions

1\. Thiếu trường bắt buộc. Hệ thống không lưu và báo lỗi tại trường (VAL-002).
2\. Trùng tên trong cùng centre. Hệ thống không lưu và báo lỗi (VAL-003).
3\. Người dùng chọn Save nhưng không sửa gì. Hệ thống không lưu và hiển thị thông báo (VAL-004).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-006 | Tên chương trình không trùng trong cùng centre, không phân biệt chữ hoa, chữ thường, dấu và khoảng trắng thừa. Ví dụ: centre đã có “Mandarin Explorers” thì “mandarin  EXPLORERS” bị báo trùng; tên này vẫn dùng được ở centre khác. |
| BR-007 | Chương trình chỉ gồm tên, centre, mô tả và trạng thái. Chương trình mới có trạng thái mặc định là Active. |
| BR-008 | Chương trình đã được dùng để mở lớp thì không đổi được centre; tên, mô tả, trạng thái vẫn sửa được. |
| BR-009 | Đổi tên hoặc mô tả thì các lớp của chương trình hiển thị theo tên, mô tả mới. Liên kết giữa lớp và chương trình không đổi. |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-002 | Thiếu Programme name hoặc Centre. | Không lưu. Hiển thị dưới trường: “Trường này là bắt buộc.” |
| VAL-003 | Tên chương trình trùng theo BR-006. Khi sửa, không so với chính chương trình đang sửa. | Không lưu. Hiển thị dưới Programme name: “Cơ sở này đã có chương trình ngoại khóa cùng tên.” |
| VAL-004 | Save khi sửa chương trình mà không có giá trị nào thay đổi. | Đóng form, không lưu, không ghi lịch sử. Hiển thị: “Không có thay đổi để lưu.” |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| UI-US-002-01 - Add / Edit enrichment programme | Nút Add programme; ⋯ › Edit; nút Edit ở chi tiết chương trình |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| **Form Add / Edit enrichment programme** |  |  |  |  |  |
| Programme name | Văn bản | Có | Trống | BR-006; VAL-002; VAL-003 | Tối đa 150 ký tự; bỏ khoảng trắng thừa. |
| Centre | Chọn | Có | Trống | BR-008; VAL-002 | Danh sách centre. Chỉ đọc khi chương trình đã được dùng, kèm ghi chú “Không đổi được cơ sở vì đã có lớp dùng chương trình này.” |
| Description | Văn bản nhiều dòng | Không | Trống | BR-009 | Tối đa 500 ký tự. Hiển thị ở danh sách chương trình và Overview của lớp. |
| Status | Chọn | Có | Active | BR-007; BR-010 | Active, Inactive. Dưới ô có ghi chú “Chương trình ngừng hoạt động thì không mở được lớp mới.” |
| Cancel / Save | Nút | — | — | FR-004; FR-005 | Cancel đóng form, không lưu; Save lưu chương trình. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-002 | Lưu chương trình: mã chương trình, Programme name, Centre, Description, Status, người tạo, ngày tạo. Mã chương trình không đổi khi sửa tên. Lớp lưu mã chương trình. Ghi lịch sử mỗi lần thêm, sửa, đổi trạng thái, xóa: người thực hiện, thời điểm, giá trị cũ, giá trị mới. |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-008 | Small Wonder Tampines chưa có chương trình Cooking. | HQ Enrichment team chọn Add programme, nhập Programme name “Cooking”, chọn Small Wonder Tampines, giữ Status và Save; sau đó mở form tạo lớp ở centre này. | Danh sách có Cooking với Classes 0, Open classes 0, Status Active, Created by và Created on đúng người, đúng ngày; lịch sử có dòng thêm; form tạo lớp có Cooking trong danh sách chương trình. | FR-004; BR-007; DATA-002 |
| AC-009 | Small Wonder Tampines đã có Mandarin Explorers. | HQ Enrichment team thêm chương trình “mandarin  EXPLORERS” ở Small Wonder Tampines; sau đó đổi Centre thành Small Wonder Mountbatten là centre chưa có chương trình này. | Lần đầu không lưu, hiển thị “Cơ sở này đã có chương trình ngoại khóa cùng tên.” Sau khi đổi Centre thì lưu được. | BR-006; VAL-003 |
| AC-010 | Mandarin đã được dùng để mở lớp Mandarin Explorers · A. | HQ Enrichment team mở Edit của Mandarin, đổi tên thành “Mandarin Culture”, đổi mô tả và Save; sau đó mở Overview của lớp. | Centre chỉ đọc. Lớp hiển thị Programme name là Mandarin Culture và mô tả mới; lịch sử của chương trình có tên cũ, tên mới. | FR-005; BR-008; BR-009 |
| AC-011 | Cooking chưa được dùng để mở lớp, thuộc Small Wonder Tampines. | HQ Enrichment team mở Edit, đổi Centre thành Small Wonder Bukit Timah và Save. | Cooking thuộc Small Wonder Bukit Timah; lịch sử có centre cũ, centre mới. | FR-005; BR-008 |
| AC-012 | Form Add programme đang mở. | HQ Enrichment team để trống Programme name, Centre và Save. | Không lưu; “Trường này là bắt buộc.” hiển thị dưới hai trường. | VAL-002 |
| AC-013 | Form Edit của Cooking đang mở, chưa sửa gì. | HQ Enrichment team chọn Save. | Form đóng, hiển thị “Không có thay đổi để lưu.”; lịch sử không có dòng mới. | VAL-004 |
| AC-014 | Form Edit của Cooking đang mở, đã sửa mô tả. | HQ Enrichment team chọn Cancel. | Mô tả của Cooking không đổi; lịch sử không có dòng mới. | FR-005 |

## 6.3 US-003 - Ngừng hoạt động, mở hoạt động lại chương trình

### User Story

Là HQ Enrichment team, tôi muốn ngừng một chương trình không dùng nữa, để không mở thêm lớp mới mà các lớp đang học vẫn tiếp tục.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-006 | Ngừng hoạt động chương trình Active. |
| FR-007 | Mở hoạt động lại chương trình Inactive. |

### Functional Flow - Main

1\. Người dùng chọn Make inactive ở một chương trình Active. Hệ thống hiển thị hộp xác nhận với số lớp đang mở (FR-006, BR-001).
2\. Người dùng xác nhận. Hệ thống đổi trạng thái thành Inactive và ghi lịch sử (FR-006, BR-010).

### Functional Flow - Alternative

1\. Người dùng chọn Make active ở một chương trình Inactive và xác nhận. Hệ thống đổi trạng thái thành Active và ghi lịch sử (FR-007, BR-011).
2\. Người dùng đổi Status trong form Edit ở US-002. Kết quả giống như dùng Make inactive, Make active (FR-006, FR-007).
3\. Người dùng chọn Cancel ở hộp xác nhận. Trạng thái không đổi (FR-006, FR-007).

### Functional Flow - Exceptions

1\. Không có: hộp xác nhận không có dữ liệu nhập.

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-010 | Chương trình Inactive không có trong danh sách chọn khi tạo lớp. Các lớp đã mở, đăng ký và điểm danh vẫn tiếp tục như bình thường; khi sửa lớp, chương trình của lớp vẫn giữ được. |
| BR-011 | Chương trình Inactive mở hoạt động lại được. Khi Active trở lại, chương trình có trong danh sách chọn khi tạo lớp. |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| — | Không có. | — |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| UI-US-003-01 - Make programme inactive / active | ⋯ › Make inactive hoặc Make active; nút cùng tên ở chi tiết chương trình |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Make programme inactive | Hộp xác nhận | — | Hiện ở chương trình Active | FR-006; BR-010 | Programme name, Centre, Open classes; ghi chú “Không mở thêm lớp mới từ chương trình này. Các lớp, đăng ký và điểm danh hiện có vẫn tiếp tục.”; nút Cancel, Make inactive. |
| Make programme active | Hộp xác nhận | — | Hiện ở chương trình Inactive | FR-007; BR-011 | Programme name, Centre; ghi chú “Có thể mở lớp mới từ chương trình này trở lại.”; nút Cancel, Make active. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-003 | Đổi trạng thái chỉ cập nhật Status của chương trình và ghi lịch sử giá trị cũ, giá trị mới; không thay đổi dữ liệu của lớp, đăng ký và điểm danh. |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-015 | Mandarin là Active, có lớp Mandarin Explorers · A đang In progress với 5 trẻ. | HQ Enrichment team chọn Make inactive và xác nhận; sau đó mở form tạo lớp ở cùng centre. | Hộp xác nhận có Open classes là 1. Mandarin là Inactive; form tạo lớp không có Mandarin; lớp Mandarin Explorers · A vẫn In progress, còn 5 trẻ, vẫn điểm danh được. | FR-006; BR-010; DATA-003 |
| AC-016 | Mandarin là Inactive, có lớp Mandarin Explorers · A đang In progress. | HQ Enrichment team mở Edit của lớp, đổi Trainer và Save. | Lớp vẫn thuộc Mandarin; Trainer mới được lưu. | BR-010 |
| AC-017 | Mandarin là Inactive. | HQ Enrichment team chọn Make active và xác nhận; sau đó mở form tạo lớp ở cùng centre. | Mandarin là Active; form tạo lớp có Mandarin; lịch sử có dòng Inactive → Active. | FR-007; BR-011; DATA-003 |
| AC-018 | Mandarin là Active. | HQ Enrichment team chọn Make inactive rồi chọn Cancel. | Mandarin vẫn là Active; lịch sử không có dòng mới. | FR-006 |

## 6.4 US-004 - Xóa chương trình ngoại khóa

### User Story

Là HQ Enrichment team, tôi muốn xóa chương trình tạo nhầm, để danh sách chỉ còn các chương trình đúng.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-008 | Xóa chương trình chưa từng được dùng để mở lớp. |

### Functional Flow - Main

1\. Người dùng chọn Delete ở một chương trình chưa từng dùng. Hệ thống hiển thị hộp xác nhận (FR-008, BR-001, BR-012).
2\. Người dùng xác nhận. Hệ thống xóa chương trình và ghi lịch sử (FR-008, BR-005).

### Functional Flow - Alternative

1\. Người dùng chọn Cancel. Chương trình giữ nguyên (FR-008).

### Functional Flow - Exceptions

1\. Chương trình đã được dùng. Hệ thống không cho xóa, giải thích lý do và cho chọn Make inactive (BR-012, VAL-005).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-012 | Chỉ xóa được chương trình chưa từng có lớp nào dùng. Chương trình đã có lớp dùng thì không xóa được, kể cả khi lớp đã đóng, đã kết thúc hoặc đã chuyển sang chương trình khác. |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-005 | Xóa chương trình đã được dùng để mở lớp. | Không xóa. Hiển thị: “Chương trình đã được dùng để mở lớp nên không xóa được.” kèm nút Make inactive khi chương trình đang Active. |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| UI-US-004-01 - Delete programme | ⋯ › Delete ở màn danh sách |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Delete programme, chưa từng dùng | Hộp xác nhận | — | — | FR-008; BR-012 | Programme name, Centre; “Xóa chương trình này?”; nút Cancel, Delete. |
| Delete programme, đã được dùng | Hộp thông báo | — | — | BR-012; VAL-005 | Programme name, Centre; thông báo ở VAL-005; nút Cancel, Make inactive. Chương trình đã Inactive thì chỉ có nút Close. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-004 | Khi xóa, bỏ chương trình khỏi danh sách và giữ toàn bộ lịch sử của chương trình, thêm dòng xóa: người thực hiện, thời điểm. |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-019 | Cooking chưa từng được dùng để mở lớp. | HQ Enrichment team chọn Delete và xác nhận. | Cooking không còn trong danh sách; lịch sử chung có dòng xóa. | FR-008; BR-012; DATA-004 |
| AC-020 | Chess là Active, có một lớp đã Closed. | HQ Enrichment team chọn Delete ở Chess, sau đó chọn Make inactive. | Chess không bị xóa; hiển thị thông báo ở VAL-005. Sau khi chọn Make inactive, Chess là Inactive. | BR-012; VAL-005 |
| AC-021 | Robotics từng có một lớp, lớp này đã được đổi sang chương trình Coding. | HQ Enrichment team chọn Delete ở Robotics. | Robotics không bị xóa; hiển thị thông báo ở VAL-005. | BR-012; VAL-005 |
| AC-022 | Cooking chưa từng được dùng để mở lớp. | HQ Enrichment team chọn Delete rồi chọn Cancel. | Cooking vẫn còn trong danh sách. | FR-008 |

# 7. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRS này |
|---|---|
| Chương trình ngoại khóa (Enrichment programme) | Nội dung ngoại khóa của một centre, dùng để mở nhiều lớp. |
| Lớp Enrichment (Course / Class) | Lớp được mở từ một chương trình trong một học kỳ, có level, trainer, lịch học, sĩ số và khoản phí riêng. |
| Active / Inactive | Chương trình đang dùng để mở lớp / đã ngừng, không mở được lớp mới. |
| Open classes | Các lớp chưa bắt đầu hoặc đang học. |
| Chương trình đã được dùng | Chương trình đã có ít nhất một lớp từng chọn. |
