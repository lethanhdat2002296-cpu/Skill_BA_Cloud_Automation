**[FRS] Lịch học của centre (School schedules)**

Dự án: Busy Bees Asia CRM / SMS     Module: Learning › School schedules

Tính năng: Lịch học của centre: Add / Edit / View / Remove / Restore to default / Update default / Change log

Mã tài liệu: FRS_School_Schedules

Phiên bản: 0.1     Trạng thái: Chờ xác nhận     Ngày: 23/12/2026

Người soạn: Business Analysis     Người duyệt: Hai Nguyen     Xác nhận: BBA

# 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 23/12/2026 | Business Analysis | Tạo tài liệu theo task nội bộ và prototype Sprint 6 tab School schedules. | Chờ xác nhận |

# 2. Mục tiêu và bối cảnh

Mỗi centre có ngày học và giờ học trong tuần riêng, tính theo giờ địa phương của centre. HQ Admin khai báo lịch học trên web ở cấp Country, Brand hoặc Centre. Một lịch học gồm một hoặc nhiều khung: ngày học trong tuần, giờ bắt đầu, giờ kết thúc. Centre dùng lịch của chính centre trước, rồi tới brand, country và lịch mặc định. Mọi thay đổi được ghi trong Change log.

# 3. Phạm vi

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| **Web:** danh sách lịch học của các centre có tìm kiếm, lọc; xem chi tiết; thêm lịch học ở cấp Country, Brand hoặc Centre cho một, nhiều hoặc All item; sửa lịch học; cập nhật lịch mặc định (All other centres); bỏ lịch riêng của centre (Remove); đưa một hoặc nhiều centre về lịch mặc định (Restore to default); lịch sử thay đổi của từng dòng (Change log). | Xuất danh sách. Ngày nghỉ lễ (danh mục Public holiday). Sự kiện, ngày nghỉ riêng của centre (FRS-S6-06). Lịch lớp, thời khoá biểu của lớp. Hiển thị lịch học trên Parents App. |

# 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| HQ Admin | Mọi country, brand, centre. | Xem, thêm, sửa, Remove, Restore to default lịch học; cập nhật lịch mặc định; xem Change log. |
| Hệ thống | Mọi centre. | Xác định lịch học đang áp cho từng centre, ghi Change log. |

# 5. Tổng quan và phân rã tính năng

| **Module** | **Tính năng** | **Mô tả** | **User Story** |
|---|---|---|---|
| **School schedules** | Xem lịch học | Danh sách lịch học của các centre, tìm kiếm, lọc, chi tiết, Change log. | US-001 |
| School schedules | Thêm lịch học | Chọn cấp áp dụng, item, ngày học, giờ bắt đầu, giờ kết thúc; thêm nhiều khung giờ. | US-002 |
| School schedules | Sửa lịch học | Sửa lịch học của một centre; cập nhật lịch mặc định. | US-003 |
| School schedules | Remove, Restore to default | Bỏ lịch riêng của centre; đưa một hoặc nhiều centre về lịch mặc định. | US-004 |

# 6. Yêu cầu chức năng theo User Story

## 6.1 School schedules: US-001 - Xem lịch học

### User Story

Là HQ Admin, tôi muốn xem lịch học đang áp cho từng centre, để biết centre học ngày nào, giờ nào và lịch đó đặt ở cấp nào.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-001 | Xem danh sách lịch học của các centre; tìm kiếm, lọc danh sách. |
| FR-002 | Xem chi tiết lịch học của một centre. |
| FR-003 | Xem lịch sử thay đổi lịch học theo từng dòng (Change log). |

### Functional Flow - Main

1\. HQ Admin mở Learning › School schedules. Hệ thống hiển thị dòng All other centres và lịch học đang áp cho từng centre (FR-001, BR-001, BR-002).
2\. HQ Admin tìm kiếm, lọc danh sách theo Country, Brand, Centre, ngày học hoặc cấp áp dụng (FR-001).
3\. HQ Admin chọn View ở một dòng. Hệ thống hiển thị chi tiết lịch học của centre (FR-002).

### Functional Flow - Alternative

1\. HQ Admin chọn Change log ở một dòng hoặc View history trong chi tiết. Hệ thống hiển thị các lần thay đổi của dòng đó (FR-003, BR-003).

### Functional Flow - Exceptions

1\. Không có lịch học khớp tìm kiếm, bộ lọc. Hệ thống hiển thị danh sách trống (VAL-001).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-001 | Centre dùng lịch học của cấp gần nhất có lịch, xét lần lượt: Centre → Brand → Country → lịch mặc định. Set at của centre là cấp đó. |
| BR-002 | Danh sách có một dòng cho mỗi khung của lịch học đang áp cho centre: Centre, Country, Brand, School days, Start time, End time, Set at, Set by. Dòng All other centres hiển thị lịch mặc định. |
| BR-003 | Mỗi lần thêm, sửa, Remove, Restore to default lịch học của một centre và mỗi lần cập nhật lịch mặc định được ghi Change log: When, Activity, From, To, Note, By. Change log chỉ xem, không sửa, xóa. |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | Không có lịch học khớp tìm kiếm, bộ lọc. | Hiển thị danh sách trống với thông báo “Không có lịch học phù hợp.” |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| School schedules: UI-US-001-01 - Centre schedules |  |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Tìm kiếm | Ô tìm kiếm | — | Trống | FR-001 | Tìm theo centre, giá trị, cấp áp dụng hoặc người đặt. |
| Bộ lọc Country / Brand / Centre / School days / Level | Chọn | — | All countries; All brands; All centres; All days; All levels | FR-001 | Lọc danh sách. School days: Mon … Sun. Level: Default, Country, Brand, Centre. |
| Bảng lịch học | Bảng | — | Dòng All other centres ở đầu | BR-002 | Cột: Chọn, Centre, Country, Brand, School days, Start time, End time, Set at, Set by, Thao tác. Tổng số dòng hiển thị ở đầu bảng. |
| All other centres | Dòng mặc định | — | Mon – Fri, 07:00 – 17:00, Set at Default, Set by System | BR-001 | Có nút Update (US-003) và Change log. |
| Menu dòng | Menu | — | — | FR-002 | View, Edit, Remove, Restore to default. |
| Schedule details | Hộp chi tiết | — | — | FR-002 | Country, Brand, Centre, School days và giờ của từng khung, Set at, Set by, Updated at; nút Close, View history, Edit. |
| Change log | Nút trên dòng; View history trong chi tiết | — | — | FR-003; BR-003 | Danh sách các lần thay đổi của dòng, mới nhất trước. Chưa có thay đổi thì hiển thị “Không có thay đổi.” |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-001 | Đọc lịch học theo cấp áp dụng và item (country, brand, centre) và lịch mặc định: các khung (ngày học, giờ bắt đầu, giờ kết thúc), người đặt, thời điểm cập nhật; Change log theo BR-003. |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-001 | Lịch mặc định Mon – Fri 07:00 – 17:00. Small Wonder Tampines có lịch cấp Centre Mon – Fri 08:00 – 17:00; Agape Little Uni không có lịch riêng. | HQ Admin mở School schedules. | Dòng All other centres hiển thị Mon – Fri, 07:00, 17:00, Default, System; Small Wonder Tampines hiển thị 08:00, 17:00, Centre, HQ Admin; Agape Little Uni hiển thị 07:00, 17:00, Default. | FR-001; BR-001; BR-002 |
| AC-002 | Small Wonder Bukit Timah có lịch cấp Centre gồm hai khung: Mon – Fri 07:30 – 18:30 và Sat 08:00 – 12:00. | HQ Admin mở School schedules. | Small Wonder Bukit Timah có hai dòng: Mon – Fri 07:30 – 18:30 và Sat 08:00 – 12:00. | BR-002 |
| AC-003 | Có lịch cấp Centre của Small Wonder Tampines và lịch cấp Country của Small Wonder Kuala Lumpur. | HQ Admin lọc Level = Centre. | Danh sách chỉ còn các dòng có Set at là Centre. | FR-001 |
| AC-004 | Small Wonder Tampines có lịch cấp Centre do HQ Admin đặt. | HQ Admin chọn View ở dòng Small Wonder Tampines. | Chi tiết hiển thị Singapore, Small Wonder, Small Wonder Tampines, Mon – Fri · 08:00 – 17:00, Set at Centre, Set by HQ Admin, Updated at; nút Close, View history, Edit. | FR-002 |
| AC-005 | Lịch học của Small Wonder Tampines đã đổi 2 lần. | HQ Admin chọn Change log ở dòng Small Wonder Tampines. | Hiển thị 2 dòng, mới nhất trước; không có nút sửa, xóa. | FR-003; BR-003 |
| AC-006 | Không centre nào có tên chứa “abc”. | HQ Admin tìm “abc”. | Danh sách trống, hiển thị “Không có lịch học phù hợp.” | VAL-001 |

## 6.2 School schedules: US-002 - Thêm lịch học

### User Story

Là HQ Admin, tôi muốn thêm lịch học cho cả country, cho từng brand hoặc cho từng centre, để mỗi centre có đúng ngày học và giờ học.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-004 | Thêm lịch học ở cấp Country, Brand hoặc Centre cho một, nhiều hoặc All item của cấp đó. |
| FR-005 | Thêm, bỏ khung giờ trong một lịch học. |
| FR-006 | Xem trước các centre bị ảnh hưởng (See impact) khi thêm lịch ở cấp Country hoặc Brand. |

### Functional Flow - Main

1\. HQ Admin chọn Add schedule (FR-004).
2\. HQ Admin chọn cấp áp dụng (Country, Brand hoặc Centre), chọn một hoặc nhiều item hoặc bật All (FR-004, BR-004).
3\. HQ Admin chọn ngày học, giờ bắt đầu, giờ kết thúc rồi chọn Save. Hệ thống lưu lịch học và ghi Change log (FR-004, BR-005, BR-003).

### Functional Flow - Alternative

1\. HQ Admin chọn Add hours để thêm khung giờ, hoặc Remove hours để bỏ một khung giờ (FR-005).
2\. Với cấp Country hoặc Brand, HQ Admin chọn See impact trước khi lưu. Hệ thống hiển thị các centre sẽ đổi lịch học (FR-006).

### Functional Flow - Exceptions

1\. Thiếu cấp áp dụng, item, ngày học, giờ bắt đầu hoặc giờ kết thúc, hoặc giờ kết thúc không sau giờ bắt đầu. Hệ thống không lưu và báo lỗi (VAL-002, VAL-003).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-004 | Lịch học lưu theo Apply To: một cấp (Country, Brand hoặc Centre) và một, nhiều hoặc All item của cấp đó. All áp cho mọi item của cấp đó, kể cả item tạo sau khi lưu. |
| BR-005 | Thêm lịch học cho item đã có lịch ở cùng cấp thì lịch mới thay lịch cũ. |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-002 | Chưa chọn cấp áp dụng; chưa chọn item và chưa bật All. | Không lưu. Hiển thị dưới trường: “Chọn cấp áp dụng.”; “Chọn ít nhất một mục.” |
| VAL-003 | Một khung giờ chưa chọn ngày học, thiếu giờ bắt đầu, giờ kết thúc, hoặc giờ kết thúc không sau giờ bắt đầu. | Không lưu. Hiển thị dưới khung giờ: “Chọn ít nhất một ngày học.”; “Nhập giờ bắt đầu và giờ kết thúc.”; “Giờ kết thúc phải sau giờ bắt đầu.” |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| School schedules: UI-US-002-01 - Add schedule |  |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Apply To – level | Chọn | Có | Trống | VAL-002; BR-004 | Country, Brand hoặc Centre. Đổi cấp thì danh sách item đổi theo. |
| All | Công tắc | — | Tắt | BR-004 | Bật thì áp cho mọi item của cấp đã chọn; không chọn được item. |
| Apply To – items | Chọn nhiều, có tìm kiếm | Có khi chưa bật All | Trống | VAL-002; BR-005 | Danh sách country, brand hoặc centre theo cấp đã chọn. |
| School days | Nút chọn nhiều: Mon, Tue, Wed, Thu, Fri, Sat, Sun | Có | Mon – Fri | VAL-003 | Chọn ngày học của khung. |
| Start time / End time | Chọn giờ | Có | 07:00 / 17:00 | VAL-003 | Giờ địa phương của centre. |
| Add hours / Remove hours | Nút | — | — | FR-005 | Add hours thêm một khung (School days, Start time, End time); Remove hours bỏ khung đó. |
| Ghi chú | Văn bản | — | — | BR-001 | “Centre dùng lịch của chính centre trước, rồi tới brand, country và lịch mặc định.” |
| See impact | Nút | — | Hiện khi cấp là Country hoặc Brand | FR-006 | Hiển thị các centre sẽ đổi lịch học; chưa lưu. |
| Cancel / Save | Nút | — | — | FR-004 | Cancel đóng hộp, không lưu; Save lưu lịch học. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-002 | Lưu lịch học theo cấp áp dụng và item (country, brand, centre) hoặc All: các khung (ngày học, giờ bắt đầu, giờ kết thúc), người đặt, thời điểm. Ghi Change log theo BR-003. |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-007 | Country Malaysia có centre Small Wonder Kuala Lumpur, không có lịch cấp Brand hoặc Centre. | HQ Admin chọn Add schedule, cấp Country, chọn Malaysia, chọn Mon – Fri, 07:30 – 18:00 và Save. | Small Wonder Kuala Lumpur hiển thị Mon – Fri, 07:30, 18:00, Set at Country; Change log của centre có dòng thay đổi. | FR-004; BR-001; BR-004; BR-003 |
| AC-008 | Small Wonder Bukit Timah không có lịch cấp Centre. | HQ Admin thêm lịch cấp Centre cho Small Wonder Bukit Timah: khung Mon – Fri 07:30 – 18:30, chọn Add hours, khung Sat 08:00 – 12:00 và Save. | Small Wonder Bukit Timah có hai dòng Mon – Fri 07:30 – 18:30 và Sat 08:00 – 12:00, Set at Centre. | FR-004; FR-005; BR-002 |
| AC-009 | Small Wonder Tampines có lịch cấp Centre Mon – Fri 08:00 – 17:00. | HQ Admin thêm lịch cấp Centre cho Small Wonder Tampines Mon – Fri 07:00 – 18:00 và Save. | Small Wonder Tampines còn một dòng Mon – Fri 07:00 – 18:00, Set at Centre. | BR-005 |
| AC-010 | Country Singapore có 9 centre, trong đó Small Wonder Tampines có lịch cấp Centre. | HQ Admin chọn cấp Country, chọn Singapore, nhập lịch rồi chọn See impact. | Hiển thị 8 centre sẽ đổi lịch học, không có Small Wonder Tampines; chưa lưu. | FR-006; BR-001 |
| AC-011 | HQ Admin mở Add schedule. | Bỏ chọn mọi ngày học và chọn Save. | Không lưu; hiển thị “Chọn cấp áp dụng.”, “Chọn ít nhất một mục.”, “Chọn ít nhất một ngày học.” | VAL-002; VAL-003 |
| AC-012 | HQ Admin đã chọn cấp và item. | Nhập giờ bắt đầu 18:00, giờ kết thúc 08:00 và Save. | Không lưu; hiển thị “Giờ kết thúc phải sau giờ bắt đầu.” | VAL-003 |

## 6.3 School schedules: US-003 - Sửa lịch học

### User Story

Là HQ Admin, tôi muốn sửa lịch học của một centre và lịch mặc định, để lịch học luôn đúng với thực tế.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-007 | Sửa ngày học, giờ học của lịch học đang áp cho một centre. |
| FR-008 | Cập nhật lịch mặc định (All other centres). |

### Functional Flow - Main

1\. HQ Admin chọn Edit trong menu của dòng hoặc trong chi tiết (FR-007).
2\. HQ Admin sửa ngày học, giờ bắt đầu, giờ kết thúc, thêm hoặc bỏ khung giờ rồi chọn Save. Hệ thống lưu lịch học của centre ở cấp Centre và ghi Change log (FR-007, BR-006, BR-003).

### Functional Flow - Alternative

1\. HQ Admin chọn Update ở dòng All other centres, sửa ngày học, giờ học rồi chọn Save. Hệ thống lưu lịch mặc định và ghi Change log (FR-008, BR-007, BR-003).

### Functional Flow - Exceptions

1\. Một khung giờ chưa chọn ngày học, thiếu giờ, hoặc giờ kết thúc không sau giờ bắt đầu. Hệ thống không lưu và báo lỗi (VAL-003).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-006 | Edit trên dòng centre lưu lịch của riêng centre đó ở cấp Centre; lịch cấp Country, Brand không đổi. |
| BR-007 | Lịch mặc định áp cho centre không có lịch ở cấp Country, Brand, Centre. Lịch mặc định không xóa được. |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| — | Dùng VAL-003 (US-002). | — |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| School schedules: UI-US-003-01 - Edit schedule |  |
| School schedules: UI-US-003-02 - Update default schedule |  |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Edit schedule | Hộp sửa | — | Lịch đang áp cho centre | FR-007; BR-006 | Tiêu đề là tên centre, dòng phụ Country · Brand; School days, Start time, End time, Add hours, Cancel, Save. |
| Update default schedule | Hộp sửa | — | Lịch mặc định | FR-008; BR-007 | Tiêu đề All other centres; ghi chú “Chỉ centre không có lịch cấp Country, Brand hoặc Centre dùng ngày và giờ này.”; School days, Start time, End time, Add hours, Cancel, Save. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-003 | Lưu lịch đã sửa của centre ở cấp Centre và lịch mặc định: các khung, người đổi, thời điểm. Ghi Change log theo BR-003. |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-013 | Small Wonder Tampines có lịch cấp Centre Mon – Fri 08:00 – 17:00. | HQ Admin chọn Edit, đổi giờ kết thúc thành 18:00 và Save. | Small Wonder Tampines hiển thị 08:00 – 18:00, Set at Centre; Change log có dòng From Mon – Fri 08:00 – 17:00, To Mon – Fri 08:00 – 18:00. | FR-007; BR-003 |
| AC-014 | Small Wonder Kuala Lumpur theo lịch cấp Country Malaysia. | HQ Admin chọn Edit ở dòng Small Wonder Kuala Lumpur, đổi giờ bắt đầu thành 08:00 và Save. | Small Wonder Kuala Lumpur hiển thị 08:00, Set at Centre; các centre khác của Malaysia không đổi. | FR-007; BR-006 |
| AC-015 | Lịch mặc định Mon – Fri 07:00 – 17:00; Small Wonder Tampines có lịch cấp Centre; Agape Little Uni không có lịch riêng. | HQ Admin chọn Update ở dòng All other centres, đổi giờ kết thúc thành 17:30 và Save. | All other centres và Agape Little Uni hiển thị 17:30; Small Wonder Tampines giữ nguyên. | FR-008; BR-007 |

## 6.4 School schedules: US-004 - Remove và Restore to default

### User Story

Là HQ Admin, tôi muốn bỏ lịch riêng của centre hoặc đưa centre về lịch mặc định, để centre dùng lại lịch chung.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-009 | Bỏ lịch riêng của centre để centre theo cấp trên kế tiếp (Remove). |
| FR-010 | Đưa một hoặc nhiều centre về lịch mặc định (Restore to default). |

### Functional Flow - Main

1\. HQ Admin chọn Remove trong menu của dòng có Set at là Centre và xác nhận. Hệ thống bỏ lịch cấp Centre của centre và ghi Change log (FR-009, BR-008, BR-003).

### Functional Flow - Alternative

1\. HQ Admin chọn Restore to default trong menu của dòng, hoặc chọn nhiều dòng rồi chọn Restore to default, và xác nhận. Hệ thống đưa các centre đã chọn về lịch mặc định và ghi Change log (FR-010, BR-009, BR-003).
2\. HQ Admin chọn Cancel trong hộp xác nhận. Hệ thống không thay đổi (FR-009, FR-010).

### Functional Flow - Exceptions

1\. Không có.

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-008 | Remove chỉ có ở dòng có Set at là Centre: centre bỏ lịch riêng, dùng cấp gần nhất tiếp theo có lịch (Brand, Country, rồi lịch mặc định). |
| BR-009 | Restore to default chỉ có ở dòng có Set at khác Default: centre dùng lịch mặc định, Set at là Default; chỉ áp cho centre đã chọn. |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| — | Không có. | — |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| School schedules: UI-US-004-01 - Remove |  |
| School schedules: UI-US-004-02 - Restore to default |  |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Remove | Mục trong menu của dòng + hộp xác nhận | — | Chỉ hiện khi Set at là Centre | FR-009; BR-008 | Hộp xác nhận: “Bỏ lịch riêng của centre và dùng cấp áp dụng kế tiếp?”, số centre bị ảnh hưởng, tên centre và lịch; nút Cancel, Remove. |
| Restore to default | Mục trong menu của dòng; nút khi chọn nhiều dòng + hộp xác nhận | — | Hiện khi Set at khác Default | FR-010; BR-009 | Hộp xác nhận: “Dùng lịch mặc định hiện tại cho các centre đã chọn?”, số centre bị ảnh hưởng, danh sách centre và lịch; nút Cancel, Restore to default. |
| Chọn dòng | Checkbox | — | Chỉ có ở dòng có Set at khác Default | FR-010 | Chọn nhiều dòng thì hiển thị số dòng đã chọn và nút Restore to default. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-004 | Remove: bỏ bản ghi lịch cấp Centre của centre. Restore to default: lưu trạng thái đã Restore to default của centre, người đổi, thời điểm. Ghi Change log theo BR-003. |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-016 | Malaysia có lịch cấp Country Mon – Fri 07:30 – 18:00; Small Wonder Kuala Lumpur có lịch cấp Centre Mon – Fri 08:00 – 18:00. | HQ Admin chọn Remove ở dòng Small Wonder Kuala Lumpur và xác nhận. | Small Wonder Kuala Lumpur hiển thị Mon – Fri 07:30 – 18:00, Set at Country; Change log có dòng thay đổi. | FR-009; BR-008; BR-003 |
| AC-017 | Small Wonder Tampines có lịch cấp Centre; Agape Little Uni theo lịch cấp Brand. | HQ Admin chọn hai dòng, chọn Restore to default và xác nhận. | Cả hai centre hiển thị lịch mặc định, Set at Default. | FR-010; BR-009 |
| AC-018 | Small Wonder Tampines có lịch cấp Centre. | HQ Admin chọn Remove ở dòng Small Wonder Tampines rồi chọn Cancel. | Lịch học của Small Wonder Tampines không đổi. | FR-009 |
| AC-019 | Agape Little Uni có Set at là Brand; Odyssey Orchard có Set at là Default. | HQ Admin mở menu của hai dòng. | Agape Little Uni có Restore to default, không có Remove; Odyssey Orchard không có Remove, Restore to default. | BR-008; BR-009 |

# 7. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRS này |
|---|---|
| Lịch học (School schedule) | Ngày học và giờ học trong tuần của centre, theo giờ địa phương của centre; gồm một hoặc nhiều khung. |
| Khung giờ | Một nhóm ngày học trong tuần với một giờ bắt đầu và một giờ kết thúc (ví dụ Mon – Fri 07:30 – 18:30). |
| Apply To | Cấp áp dụng (Country, Brand hoặc Centre) và item của cấp đó khi thêm lịch học. |
| Set at | Cấp của lịch học đang áp cho centre: Centre, Brand, Country hoặc Default. |
| Lịch mặc định | Lịch của dòng All other centres, áp cho centre không có lịch ở cấp nào. |
