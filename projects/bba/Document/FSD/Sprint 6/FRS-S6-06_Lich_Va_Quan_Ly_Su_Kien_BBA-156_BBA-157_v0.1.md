**[FRS-S6-06] Lịch và quản lý sự kiện**

Dự án: Busy Bees Asia CRM / SMS     Module: Visits, Open Days & Trials › Visit calendar
Tính năng: BBA-156 · 2.4.1.01 Calendar views (Day/Week/Month/Agenda); BBA-157 · 2.4.1.02 Calendar filters (centre, host, type)

Mã tài liệu: FRS-S6-06_BBA-156_BBA-157
Phiên bản: 0.1     Trạng thái: Chờ xác nhận     Ngày: 17/12/2026

Người soạn: Business Analysis     Người duyệt: Hai Nguyen     Xác nhận: BBA

# 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 17/12/2026 | Business Analysis | Tạo tài liệu. | Chờ xác nhận |

# 2. Mục tiêu và bối cảnh

Nhân viên tuyển sinh và nhân viên tại centre dùng chung một lịch để xem lượt tham quan, Open Day, Trial, sự kiện và ngày nghỉ lễ (BBA-156). Người dùng có thể lọc theo centre, người phụ trách (host) và loại mục (BBA-157). ==Sự kiện của centre, gồm Staff training và Learning journey, hiển thị trên lịch; việc tạo, sửa, huỷ và xuất sự kiện mô tả trong tài liệu Quản lý sự kiện.== Ngày nghỉ lễ được lấy từ danh mục Public holiday cấu hình theo country, mô tả trong tài liệu riêng.

# 3. Phạm vi

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Xem Visit, Slot còn trống, Open Day, Trial, sự kiện và ngày nghỉ lễ theo bốn chế độ Day, Week, Month và Agenda. Lịch phân biệt các loại mục bằng màu, hỗ trợ điều hướng bằng Today, Prev và Next, đồng thời hiển thị khung hoạt động và các khoảng thời gian không thể đặt lịch (BBA-156). Hiển thị ngày nghỉ lễ từ danh mục Public holiday. Lọc lịch theo centre, host và loại (BBA-157). | Đặt, sửa, huỷ, dời lượt tham quan và ghi kết quả (BBA-158, BBA-160, BBA-161, BBA-162, BBA-164, BBA-165, BBA-168). Khả dụng và sức chứa Slot (BBA-159). Cấu hình Visit Slot Schedule và huỷ Slot (BBA-63, BBA-65). Tạo Open Day. Side panel Not confirmed / Needs reschedule / Waiting to book (2.4.1.03, Phase 2). Danh mục Public holiday (tài liệu riêng). ==Fire drill (chưa thuộc phase này). Tạo, sửa, huỷ và xuất sự kiện của centre (tài liệu Quản lý sự kiện).== Parents App và các thông báo trên ứng dụng di động (phạm vi tài liệu này là web). |

## Các item liên quan

| Mã item / Tính năng | Tên yêu cầu | Liên quan tới BBA-156 / BBA-157 |
|---|---|---|
| BBA-63 · 2.8.2.01 | Slot schedules (Visit slot setting) – CRUD | Visit Slot Schedule xác định loại lượt tham quan, ngày lặp, khung giờ, host, ngày hiệu lực và tùy chọn Exclude public holidays theo centre. Hệ thống dùng cấu hình này để tạo các Slot hiển thị trên lịch. |
| BBA-65 · 2.8.2.03 | Cancel a generated slot | Người dùng không thể đặt lịch vào Slot có trạng thái Pending approve hoặc Canceled. |

# 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| Nhân viên tuyển sinh (CS / Enrolment), Principal / Centre Director | Centre được phân quyền. | Xem lịch, lọc lịch. |
| Centre Director, Centre Admin | Centre của mình. | ==Xem lịch, lọc lịch.== |
| Teacher | Centre của mình. | ==Xem lịch, lọc lịch.== |
| HQ Admin | Toàn hệ thống. | Có mọi quyền trên lịch. |
| Hệ thống | Lịch, Slot, sự kiện. | ==Tự động hiển thị ngày nghỉ lễ từ danh mục Public holiday, sinh nhật và lượt tham quan trên lịch, loại trừ Slot theo quy tắc.== |

# 5. Tổng quan và phân rã tính năng

| **Module** | **Tính năng** | **Mô tả** | **User Story** |
|---|---|---|---|
| **Visit calendar** | Xem lịch theo Day / Week / Month / Agenda | Dùng màu để phân biệt các loại mục, cho phép chuyển khoảng ngày và hiển thị khung hoạt động của centre. | US-001 · BBA-156 |
| **Visit calendar** | Lọc lịch | Lọc theo centre, host, loại. | ==US-002 · BBA-157== |

# 6. Yêu cầu chức năng theo User Story

## 6.1 BBA-156: US-001 - Xem lịch theo Day, Week, Month và Agenda

### User Story

Là nhân viên, tôi muốn xem lịch theo ngày, tuần, tháng hoặc danh sách và phân biệt các loại mục bằng màu để nhanh chóng biết khung giờ nào còn trống và có lịch gì trong ngày.

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Hệ thống phải hiển thị lịch theo bốn chế độ: Day, Week, Month, Agenda. |
| FR-002 | Hệ thống phải hiển thị Visit đã đặt, Slot còn trống, các sự kiện của centre, Staff training và ngày nghỉ lễ. Các loại mục được phân biệt bằng màu. |
| FR-003 | Nhân viên dùng Today, Prev và Next để điều hướng theo chế độ xem hiện tại. |
| FR-004 | Hệ thống phải hiển thị khung hoạt động của centre và đánh dấu các khoảng thời gian không thể đặt lịch. |

### Functional Flow - Main

1\. Người dùng mở Visit calendar. Hệ thống mở chế độ mặc định ở ngày hiện tại cho các centre trong phạm vi người dùng (FR-001, BR-001).

2\. Hệ thống tải các mục trong khoảng đang xem: Visit (ngày giờ, centre, host, trạng thái), Slot còn trống, Open Day, Trial, sự kiện, Staff training, ngày nghỉ lễ (FR-002, BR-002).

3\. Hệ thống dùng màu để phân biệt các loại mục. Lịch đánh dấu thời gian ngoài khung hoạt động và các khoảng thời gian bị loại trừ do ngày nghỉ lễ hoặc sự kiện (FR-002, FR-004, BR-003, BR-004, BR-005).

4\. Người dùng đổi chế độ Day / Week / Month / Agenda hoặc chọn Today / Prev / Next. Hệ thống tải lại khoảng ngày tương ứng (FR-001, FR-003).

### Functional Flow - Alternative

1\. Khi người dùng chọn Agenda, hệ thống nhóm các mục theo ngày và sắp xếp các mục trong mỗi ngày theo giờ bắt đầu, từ sớm đến muộn (FR-001).

### Functional Flow - Exceptions

1\. Không có mục nào trong khoảng đang xem. Hệ thống hiển thị lịch trống và thông báo không có lịch (VAL-001).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-001 | Lịch chỉ hiển thị dữ liệu của centre trong phạm vi người dùng. |
| BR-002 | Lịch chỉ hiển thị một Slot là còn trống khi Slot đang hoạt động và còn chỗ. Slot ở trạng thái Pending approve hoặc Canceled không hiển thị trên lịch (BBA-65). |
| BR-003 | Mỗi loại type có một màu: Public holiday, Trial, Event, Slot visit, Staff Training, Open Day. |
| BR-004 | Ngày nghỉ lễ hiển thị trên lịch được lấy từ danh mục Public holiday (tài liệu riêng). Nếu Visit Slot Schedule bật Exclude public holidays, hệ thống loại trừ các Slot rơi vào ngày nghỉ lễ (BBA-63). |
| BR-005 | Lịch đánh dấu thời gian ngoài khung hoạt động của centre và thời gian bị loại trừ do ngày nghỉ lễ theo BR-004 là các khoảng không thể đặt lịch. |
| BR-006 | ==Sinh nhật của trẻ được hệ thống tự động hiển thị trên lịch.== |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | Không có mục nào trong khoảng ngày và bộ lọc đang xem. | Hiển thị lịch trống với thông báo "Không có lịch trong khoảng thời gian này." |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-156: UI-US-001-01 - Visit calendar (Day / Week / Month / Agenda) |  |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Chế độ xem | Nhóm nút | — | — | FR-001 | Day, Week, Month, Agenda. |
| Today / Prev / Next | Nút | — | Today = ngày hiện tại | FR-003 | Chuyển khoảng ngày theo chế độ đang xem. |
| Mục Visit | Thẻ trên lịch | — | — | BR-001 | Giờ, centre, host, trạng thái. |
| Slot còn trống | Ô trên lịch | — | — | BR-002 | Chỉ hiển thị Slot còn trống theo BR-002. |
| Open Day / Trial / Sự kiện / Staff training / Ngày nghỉ lễ | Thẻ trên lịch | — | — | BR-003 | Màu theo loại. |
| Vùng không đặt được | Nền mờ | — | — | BR-005 | Ngoài khung hoạt động, ngày nghỉ lễ bị loại trừ. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-001 | Đọc Visit (ngày giờ, centre, host, loại, trạng thái, Enquiry liên kết), Slot (ngày giờ, centre, loại visit, host, trạng thái, sức chứa), Open Day, Trial session, sự kiện (loại, tiêu đề, thời gian, brand, centre, đối tượng), ngày nghỉ lễ từ danh mục Public holiday, khung hoạt động của centre. |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-001 | Centre A có Visit, Slot còn trống, Open Day và ngày nghỉ lễ trong tuần. Người dùng có quyền centre A. | Mở lịch chế độ Week. | Lịch hiển thị đủ các mục trong tuần với màu theo loại. | FR-001, FR-002, BR-001, BR-003, DATA-001 |
| AC-002 | Slot đã Booked, Slot Canceled và Slot còn chỗ cùng ngày. | Xem lịch ngày đó. | Chỉ Slot còn chỗ được hiển thị là còn trống. Slot Canceled không xuất hiện trên lịch. | BR-002 |
| AC-003 | Visit Slot Schedule bật Exclude public holidays và có ngày nghỉ lễ thứ Hai. | Xem tuần có ngày nghỉ lễ. | Ngày thứ Hai không có Slot còn trống và được đánh dấu không đặt được. | FR-004, BR-004, BR-005 |
| AC-004 | Đang xem Month tháng 12. | Chọn Next, rồi Today. | Lịch chuyển sang tháng 1, rồi về tháng chứa ngày hiện tại. | FR-003 |
| AC-005 | Tuần đang xem không có mục nào. | Mở lịch. | Lịch trống và hiển thị thông báo không có lịch. | VAL-001 |
| AC-006 | ==Trẻ X của centre A có sinh nhật ngày 15/1.== | ==Mở lịch centre A tuần chứa ngày 15/1.== | ==Lịch hiển thị sinh nhật của trẻ X ngày 15/1.== | ==BR-006== |

## 6.2 BBA-157: US-002 - Lọc lịch theo centre, host và loại

### User Story

Là nhân viên tuyển sinh, tôi muốn lọc lịch theo centre, người phụ trách và loại, để chỉ thấy những mục tôi cần xử lý.

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-005 | Hệ thống phải cho phép lọc lịch theo các centre mà người dùng được phân quyền, theo host và theo loại mục (Tour, Tour + trial, Trial, Open day, Event, Public holiday). |
| FR-006 | Bộ lọc phải áp dụng cho mọi chế độ xem. |

### Functional Flow - Main

1\. Người dùng chọn centre, host và loại trong bộ lọc (FR-005, BR-007).

2\. Hệ thống chỉ hiển thị các mục khớp với bộ lọc và giữ nguyên chế độ xem cùng khoảng ngày hiện tại (FR-006).

### Functional Flow - Alternative

1\. Khi người dùng xóa bộ lọc, hệ thống hiển thị lại tất cả các mục thuộc phạm vi người dùng được phân quyền (FR-005).

### Functional Flow - Exceptions

1\. Không có mục khớp bộ lọc. Hệ thống hiển thị lịch trống theo VAL-001.

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-007 | Bộ lọc Centre chỉ liệt kê những centre mà người dùng được phân quyền. Host là nhân viên tuyển sinh hoặc Principal được phân công phụ trách Slot hoặc Visit. Bộ lọc Loại gồm Tour, Tour + trial, Trial, Open day, Event và Public holiday. Thao tác lọc chỉ thay đổi các mục hiển thị. |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-157: UI-US-002-01 - Bộ lọc lịch |  |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Centre | Chọn nhiều | Không | Mọi centre trong phạm vi | BR-007 | Chỉ centre được phân quyền. |
| Host | Chọn nhiều | Không | Tất cả | BR-007 | Nhân viên tuyển sinh hoặc Principal được phân công làm host. |
| Loại | Chọn nhiều | Không | Tất cả | BR-007 | Tour, Tour + trial, Trial, Open day, Event, Public holiday. |
| Xoá bộ lọc | Nút | — | — | FR-005 | Hiển thị lại mọi mục trong phạm vi người dùng được phân quyền. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-002 | Đọc danh sách centre được phân quyền, host được gán trên Slot hoặc Visit và loại của từng mục lịch. Thao tác lọc chỉ đọc dữ liệu. |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-007 | Lịch centre A có Visit của host H1 và H2. | Lọc Host = H1. | Lịch chỉ hiển thị Visit và Slot của H1. | FR-005, BR-007, DATA-002 |
| AC-008 | Lịch có Tour, Trial, Open day, Event, Public holiday. | Lọc Loại = Event, Public holiday. | Lịch chỉ hiển thị Event và Public holiday, đồng thời giữ nguyên chế độ xem và tuần hiện tại. | FR-005, FR-006 |
| AC-009 | Người dùng chỉ có quyền centre A. | Mở bộ lọc Centre. | Chỉ centre A có trong danh sách. | BR-007 |

# 7. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRS này |
|---|---|
| Slot | Khung giờ tham quan do hệ thống tạo từ Visit Slot Schedule (BBA-63). |
| Host | Người phụ trách lượt tham quan, được gán trên Slot và Visit. |
| Open Day | Ngày hội tham quan của centre. |
| Agenda | Chế độ xem dạng danh sách theo ngày. |
| Khung hoạt động | Khoảng thời gian centre nhận đặt lịch. Người dùng chỉ có thể đặt lịch trong khoảng thời gian này. |
| Staff training | ==Đào tạo nội bộ; loại sự kiện dành riêng cho nhân viên, đối tượng luôn là Chỉ nhân viên (tài liệu Quản lý sự kiện).== |
| Danh mục Public holiday | Danh sách ngày nghỉ lễ quốc gia, cấu hình theo country, mô tả trong tài liệu riêng. |

# 8. Phụ lục

## 8.1 Loại mục trên lịch

| Loại | Nguồn | Tạo bởi |
|---|---|---|
| Visit (tour, tour + trial) | Đặt lịch tham quan (BBA-158) | Người có quyền Book Visit |
| Trial | Trial session (Phase 2 theo SRS CRM) | Từ Enquiry |
| Open Day | Tạo Open Day (ngoài phạm vi tài liệu) | Người có quyền |
| Event, PTC, Learning journey, Other | ==Tài liệu Quản lý sự kiện== | Teacher (Event, Learning journey, Other), Centre Director, Centre Admin |
| Staff training | ==Tài liệu Quản lý sự kiện== | Centre Director, Centre Admin |
| Public holiday | Danh mục Public holiday (tài liệu riêng) | Theo danh mục Public holiday |
| Birthday | Ngày sinh của trẻ | Hệ thống tự động hiển thị |
