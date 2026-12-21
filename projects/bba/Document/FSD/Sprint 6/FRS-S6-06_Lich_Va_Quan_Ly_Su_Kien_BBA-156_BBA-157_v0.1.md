**[FRS-S6-06] Lịch và quản lý sự kiện**

Dự án: Busy Bees Asia CRM / SMS     ==Module: Visits, Open Days & Trials › Visit calendar; Administration › Danh mục sự kiện==
Tính năng: BBA-156 · 2.4.1.01 Calendar views (Day/Week/Month/Agenda); BBA-157 · 2.4.1.02 Calendar filters (centre, host, type)

Mã tài liệu: FRS-S6-06_BBA-156_BBA-157
Phiên bản: 0.1     Trạng thái: Chờ xác nhận     Ngày: 17/12/2026

Người soạn: Business Analysis     Người duyệt: Hai Nguyen     Xác nhận: BBA

# 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 17/12/2026 | Business Analysis | Tạo tài liệu. | Chờ xác nhận |

# 2. Mục tiêu và bối cảnh

Nhân viên tuyển sinh và nhân viên tại centre dùng chung một lịch để xem lượt tham quan, Open Day, Trial, sự kiện và ngày nghỉ lễ (BBA-156). Người dùng có thể lọc theo centre, người phụ trách (host) và loại mục (BBA-157). ==Sự kiện của centre, gồm Staff training và Learning journey, hiển thị trên lịch. Sự kiện được tạo, sửa, huỷ và xuất trong Danh mục sự kiện (Administration), không tạo trên lịch. Khi tạo sự kiện hoặc đổi ngày, giờ của sự kiện, hệ thống liệt kê các Slot visit còn trống bị ảnh hưởng để người tạo chọn giữ hoặc huỷ.==

# 3. Phạm vi

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Xem Visit, Slot còn trống, Open Day, Trial, sự kiện và ngày nghỉ lễ theo bốn chế độ Day, Week, Month và Agenda. Hỗ trợ điều hướng bằng Today, Prev và Next, đồng thời hiển thị khung hoạt động và các khoảng thời gian không thể đặt lịch (BBA-156). Hiển thị ngày nghỉ lễ từ danh mục Public holiday. ==Lọc lịch theo centre, host và loại (BBA-157). Xem, lọc Danh mục sự kiện; tạo, xem, sửa sự kiện của centre trong Danh mục sự kiện, gồm Staff training. Kiểm tra Slot visit còn trống bị ảnh hưởng khi tạo sự kiện hoặc đổi ngày, giờ; chọn giữ hoặc huỷ các Slot này khi lưu. Huỷ sự kiện có lý do. Xuất sự kiện theo khoảng thời gian đang lọc.== | Đặt, sửa, huỷ, dời lượt tham quan và ghi kết quả (BBA-158, BBA-160, BBA-161, BBA-162, BBA-164, BBA-165, BBA-168). Khả dụng và sức chứa Slot (BBA-159). Cấu hình Visit Slot Schedule và huỷ Slot (BBA-63, BBA-65). Tạo Open Day. Side panel Not confirmed / Needs reschedule / Waiting to book (2.4.1.03, Phase 2). Danh mục Public holiday (tài liệu riêng). Fire drill (chưa thuộc phase này). ==Tạo sự kiện trực tiếp trên Visit calendar. Nhập sự kiện từ Excel.== Parents App và các thông báo trên ứng dụng di động (phạm vi tài liệu này là web). |

## Các item liên quan

| Mã item / Tính năng | Tên yêu cầu | Liên quan tới BBA-156 / BBA-157 |
|---|---|---|
| BBA-63 · 2.8.2.01 | Slot schedules (Visit slot setting) – CRUD | Visit Slot Schedule xác định loại lượt tham quan, ngày lặp, khung giờ, host, ngày hiệu lực và tùy chọn Exclude public holidays theo centre. ==Hệ thống dùng cấu hình này để tạo các Slot hiển thị trên lịch. Slot còn trống có khung giờ nằm trong thời gian sự kiện là Slot bị ảnh hưởng.== |
| BBA-65 · 2.8.2.03 | Cancel a generated slot | ==Người dùng không thể đặt lịch vào Slot có trạng thái Pending approve hoặc Canceled. Slot ở hai trạng thái này không được xét là Slot bị ảnh hưởng.== |

# 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| Nhân viên tuyển sinh (CS / Enrolment), Principal / Centre Director | Centre được phân quyền. | Xem lịch, lọc lịch. |
| Centre Director, Centre Admin | Centre của mình. | ==Xem lịch, lọc lịch. Tạo mọi loại sự kiện, kể cả Staff training; xem, sửa, huỷ và xuất sự kiện.== |
| Teacher | Centre của mình. | ==Xem lịch, lọc lịch. Tạo Event, Learning journey, Other.== |
| HQ Admin | Toàn hệ thống. | ==Có mọi quyền trên lịch và sự kiện.== |
| Hệ thống | Lịch, Slot, sự kiện. | Tự động hiển thị ngày nghỉ lễ từ danh mục Public holiday, sinh nhật và lượt tham quan trên lịch, ==loại trừ Slot theo quy tắc; kiểm tra Slot bị ảnh hưởng khi tạo sự kiện hoặc đổi ngày, giờ; huỷ Slot khi người dùng chọn không giữ; ghi lịch sử thao tác.== |

# 5. Tổng quan và phân rã tính năng

| **Module** | **Tính năng** | **Mô tả** | **User Story** |
|---|---|---|---|
| **Visit calendar** | Xem lịch theo Day / Week / Month / Agenda | Phân biệt các loại thông tin trên lịch, cho phép chuyển khoảng ngày và hiển thị khung hoạt động của centre. | US-001 · BBA-156 |
| **Visit calendar** | Lọc lịch | Lọc theo centre, host, loại. | US-002 · BBA-157 |
| **==Danh mục sự kiện==** | ==Xem Danh mục sự kiện== | ==Danh sách sự kiện của centre trong phạm vi; lọc, tìm; mở chi tiết.== | ==US-003 · BBA-156== |
| **==Danh mục sự kiện==** | ==Tạo và sửa sự kiện== | ==Nhập thông tin sự kiện; kiểm tra Slot bị ảnh hưởng; chọn giữ hoặc huỷ Slot khi lưu; xem và sửa sự kiện.== | ==US-004 · BBA-156== |
| **==Danh mục sự kiện==** | ==Huỷ sự kiện== | ==Huỷ sự kiện có lý do; Slot đã huỷ do sự kiện không được khôi phục.== | ==US-005 · BBA-156== |
| **==Danh mục sự kiện==** | ==Xuất sự kiện== | ==Xuất các sự kiện theo khoảng thời gian đang lọc.== | ==US-006 · BBA-156== |

# 6. Yêu cầu chức năng theo User Story

## 6.1 BBA-156: US-001 - Xem lịch theo Day, Week, Month và Agenda

### User Story

Là nhân viên, tôi muốn xem lịch theo ngày, tuần, tháng hoặc danh sách để nhanh chóng biết khung giờ nào còn trống và có lịch gì trong ngày.

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Hệ thống phải hiển thị lịch theo bốn chế độ: Day, Week, Month, Agenda. |
| FR-002 | Hệ thống phải hiển thị Visit đã đặt, Slot còn trống, các sự kiện của centre, Staff training và ngày nghỉ lễ. |
| FR-003 | Nhân viên dùng Today, Prev và Next để điều hướng theo chế độ xem hiện tại. |
| FR-004 | Hệ thống phải hiển thị khung hoạt động của centre và đánh dấu các khoảng thời gian không thể đặt lịch. |

### Functional Flow - Main

1. Người dùng mở Visit calendar. Hệ thống mở chế độ mặc định ở ngày hiện tại cho các centre trong phạm vi người dùng (FR-001, BR-001).
2. Hệ thống tải các mục trong khoảng đang xem: Visit (ngày giờ, centre, host, trạng thái), Slot còn trống, Open Day, Trial, sự kiện, Staff training, ngày nghỉ lễ (FR-002, BR-002).
3. Lịch đánh dấu thời gian ngoài khung hoạt động và các khoảng thời gian bị loại trừ do ngày nghỉ lễ hoặc sự kiện (FR-002, FR-004, BR-003, BR-004).
4. Người dùng đổi chế độ Day / Week / Month / Agenda hoặc chọn Today / Prev / Next. Hệ thống tải lại khoảng ngày tương ứng (FR-001, FR-003).

### Functional Flow - Alternative

1. Khi người dùng chọn Agenda, hệ thống nhóm các mục theo ngày và sắp xếp các mục trong mỗi ngày theo giờ bắt đầu, từ sớm đến muộn (FR-001).

### Functional Flow - Exceptions

1. Không có mục nào trong khoảng đang xem. Hệ thống hiển thị lịch trống và thông báo không có lịch (VAL-001).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-001 | Lịch chỉ hiển thị dữ liệu của centre trong phạm vi người dùng. |
| BR-002 | Lịch chỉ hiển thị một Slot là còn trống khi Slot đang hoạt động và còn chỗ. Slot ở trạng thái Pending approve hoặc Canceled không hiển thị trên lịch (BBA-65). |
| BR-003 | Ngày nghỉ lễ hiển thị trên lịch được lấy từ danh mục Public holiday (tài liệu riêng). Nếu Visit Slot Schedule bật Exclude public holidays, hệ thống loại trừ các Slot rơi vào ngày nghỉ lễ (BBA-63). |
| BR-004 | Lịch đánh dấu thời gian ngoài khung hoạt động của centre và thời gian bị loại trừ do ngày nghỉ lễ theo BR-003 là các khoảng không thể đặt lịch. |
| BR-005 | Sinh nhật của trẻ được hệ thống tự động hiển thị trên lịch. |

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
| Vùng không đặt được | Nền mờ | — | — | BR-004 | Ngoài khung hoạt động, ngày nghỉ lễ bị loại trừ. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-001 | Đọc Visit (ngày giờ, centre, host, loại, trạng thái, Enquiry liên kết), Slot (ngày giờ, centre, loại visit, host, trạng thái, sức chứa), Open Day, Trial session, sự kiện (loại, tiêu đề, thời gian, brand, centre, đối tượng), ngày nghỉ lễ từ danh mục Public holiday, khung hoạt động của centre. |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-001 | Centre A có Visit, Slot còn trống, Open Day và ngày nghỉ lễ trong tuần. Người dùng có quyền centre A. | Mở lịch chế độ Week. | Lịch hiển thị đủ các mục trong tuần | FR-001, FR-002, BR-001, BR-003, DATA-001 |
| AC-002 | Slot đã Booked, Slot Canceled và Slot còn chỗ cùng ngày. | Xem lịch ngày đó. | Chỉ Slot còn chỗ được hiển thị là còn trống. Slot Canceled không xuất hiện trên lịch. | BR-002 |
| AC-003 | Visit Slot Schedule bật Exclude public holidays và có ngày nghỉ lễ thứ Hai. | Xem tuần có ngày nghỉ lễ. | Ngày thứ Hai không có Slot còn trống và được đánh dấu không đặt được. | FR-004, BR-003, BR-004 |
| AC-004 | Đang xem Month tháng 12. | Chọn Next, rồi Today. | Lịch chuyển sang tháng 1, rồi về tháng chứa ngày hiện tại. | FR-003 |
| AC-005 | Tuần đang xem không có mục nào. | Mở lịch. | Lịch trống và hiển thị thông báo không có lịch. | VAL-001 |
| AC-006 | Trẻ X của centre A có sinh nhật ngày 15/1. | Mở lịch centre A tuần chứa ngày 15/1. | Lịch hiển thị sinh nhật của trẻ X ngày 15/1. | BR-005 |

## 6.2 BBA-157: US-002 - Lọc lịch theo centre, host và loại

### User Story

Là nhân viên tuyển sinh, tôi muốn lọc lịch theo centre, người phụ trách và loại, để chỉ thấy những mục tôi cần xử lý.

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-005 | Hệ thống phải cho phép lọc lịch theo các centre mà người dùng được phân quyền, theo host và theo loại mục (Tour, Tour + trial, Trial, Open day, Event, Public holiday). |
| FR-006 | Bộ lọc phải áp dụng cho mọi chế độ xem. |

### Functional Flow - Main

1. Người dùng chọn centre, host và loại trong bộ lọc (FR-005, BR-006).
2. Hệ thống chỉ hiển thị các mục khớp với bộ lọc và giữ nguyên chế độ xem cùng khoảng ngày hiện tại (FR-006).

### Functional Flow - Alternative

1. Khi người dùng xóa bộ lọc, hệ thống hiển thị lại tất cả các mục thuộc phạm vi người dùng được phân quyền (FR-005).

### Functional Flow - Exceptions

1. Không có mục khớp bộ lọc. Hệ thống hiển thị lịch trống theo VAL-001.

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-006 | Bộ lọc Centre chỉ liệt kê những centre mà người dùng được phân quyền. Host là nhân viên tuyển sinh hoặc Principal được phân công phụ trách Slot hoặc Visit. Bộ lọc Loại gồm Tour, Tour + trial, Trial, Open day, Event và Public holiday. Thao tác lọc chỉ thay đổi các mục hiển thị. |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-157: UI-US-002-01 - Bộ lọc lịch |  |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Centre | Chọn nhiều | Không | Mọi centre trong phạm vi | BR-006 | Chỉ centre được phân quyền. |
| Host | Chọn nhiều | Không | Tất cả | BR-006 | Nhân viên tuyển sinh hoặc Principal được phân công làm host. |
| Loại | Chọn nhiều | Không | Tất cả | BR-006 | Tour, Tour + trial, Trial, Open day, Event, Public holiday. |
| Xoá bộ lọc | Nút | — | — | FR-005 | Hiển thị lại mọi mục trong phạm vi người dùng được phân quyền. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-002 | Đọc danh sách centre được phân quyền, host được gán trên Slot hoặc Visit và loại của từng mục lịch. Thao tác lọc chỉ đọc dữ liệu. |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-007 | Lịch centre A có Visit của host H1 và H2. | Lọc Host = H1. | Lịch chỉ hiển thị Visit và Slot của H1. | FR-005, BR-006, DATA-002 |
| AC-008 | Lịch có Tour, Trial, Open day, Event, Public holiday. | Lọc Loại = Event, Public holiday. | Lịch chỉ hiển thị Event và Public holiday, đồng thời giữ nguyên chế độ xem và tuần hiện tại. | FR-005, FR-006 |
| AC-009 | Người dùng chỉ có quyền centre A. | Mở bộ lọc Centre. | Chỉ centre A có trong danh sách. | BR-006 |

## 6.3 BBA-156: US-003 - ==Xem Danh mục sự kiện==

### User Story

Là Centre Director, tôi muốn xem danh sách sự kiện của centre trong một màn riêng, lọc và mở từng sự kiện, để quản lý sự kiện tách khỏi lịch tham quan.

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-007 | Hệ thống phải hiển thị Danh mục sự kiện gồm loại, tiêu đề, ngày giờ, centre, đối tượng, người phụ trách và trạng thái của từng sự kiện. |
| FR-008 | Hệ thống phải cho lọc Danh mục sự kiện theo centre, loại, khoảng thời gian, trạng thái và tìm theo tiêu đề. |

### Functional Flow - Main

1. Người dùng mở Danh mục sự kiện. Hệ thống hiển thị sự kiện của các centre trong phạm vi người dùng, sắp theo ngày giờ bắt đầu (FR-007, BR-007).
2. Người dùng chọn bộ lọc hoặc nhập tiêu đề. Hệ thống tải lại danh sách theo bộ lọc (FR-008).
3. Người dùng chọn một sự kiện. Hệ thống mở chi tiết sự kiện (FR-007).

### Functional Flow - Alternative

1. Không có sự kiện khớp bộ lọc. Hệ thống hiển thị danh sách trống (FR-008).

### Functional Flow - Exceptions

1. Không có.

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-007 | Danh mục chỉ hiển thị sự kiện của centre trong phạm vi người dùng, gồm cả sự kiện Đã hủy. Sự kiện chỉ được tạo, sửa, huỷ trong Danh mục sự kiện; Visit calendar chỉ hiển thị sự kiện, không có thao tác tạo sự kiện. |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-156: UI-US-003-01 - Danh mục sự kiện |  |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Danh sách sự kiện | Bảng | — | Sắp theo ngày giờ bắt đầu | FR-007; BR-007 | Loại, tiêu đề, ngày giờ, centre, đối tượng, người phụ trách, trạng thái; chọn một dòng mở chi tiết. |
| Bộ lọc | Chọn / tìm kiếm | Không | Tất cả | FR-008 | Centre, loại, khoảng thời gian, trạng thái; tìm theo tiêu đề. |
| Tạo mới | Nút | — | — | BR-007 | Mở màn tạo sự kiện (US-004). |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-003 | Danh mục chỉ đọc dữ liệu sự kiện: loại, tiêu đề, ngày giờ, centre, đối tượng, người phụ trách, trạng thái. |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-010 | Centre A có 3 sự kiện tháng 1, trong đó 1 sự kiện Đã hủy. Người dùng có quyền centre A. | Mở Danh mục sự kiện, lọc tháng 1. | Danh sách hiển thị 3 sự kiện với loại, tiêu đề, ngày giờ, centre, đối tượng, người phụ trách và trạng thái. | FR-007; FR-008; BR-007; DATA-003 |
| AC-011 | Người dùng có quyền tạo sự kiện. | Mở Visit calendar. | Lịch hiển thị sự kiện, không có thao tác tạo sự kiện; sự kiện chỉ tạo được từ Danh mục sự kiện. | BR-007 |

## 6.4 BBA-156: US-004 - ==Tạo và sửa sự kiện==

### User Story

Là Centre Director, tôi muốn thêm, xem và sửa các sự kiện. Nhờ đó, nhân viên theo dõi được lịch của centre, đồng thời tôi biết các Slot tham quan trùng khung giờ của sự kiện.

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-009 | Hệ thống phải cho phép tạo sự kiện với các thông tin gồm loại, tiêu đề, ngày giờ, brand, centre, đối tượng tham dự, người phụ trách sự kiện và mô tả. |
| FR-010 | Hệ thống phải cho phép xem và sửa sự kiện. |
| FR-011 | Hệ thống phải hiển thị danh sách Slot còn trống bị ảnh hưởng khi người dùng tạo mới hoặc sửa ngày, giờ của sự kiện. |
| FR-012 | Hệ thống phải cho phép người dùng chọn giữ hoặc hủy các Slot còn trống bị ảnh hưởng khi lưu sự kiện. |

### Functional Flow - Main

1. Centre Director mở Danh mục sự kiện, chọn Tạo mới, chọn loại (Event, PTC, Learning journey, Staff training, Other), nhập tiêu đề, ngày giờ, brand, centre, đối tượng và mô tả (FR-009, BR-008, BR-009).
2. Hệ thống kiểm tra các Slot visit còn trống của centre đã chọn có khung giờ nằm trong thời gian diễn ra sự kiện (từ ngày giờ bắt đầu tới ngày giờ kết thúc). Nếu có, hệ thống hiển thị danh sách Slot còn trống bị ảnh hưởng gồm ngày giờ, loại visit, host và trạng thái. Nếu không có, hệ thống không hiển thị danh sách (FR-011, BR-011).
3. Centre Director lưu sự kiện. Nếu có Slot còn trống bị ảnh hưởng, hệ thống hiển thị thông báo “Bạn có muốn giữ các slot visit này lại không?” (FR-012, BR-011).
4. Hệ thống lưu sự kiện, hiển thị sự kiện trong Danh mục sự kiện và trên Visit calendar (FR-009).
5. Centre Director mở sự kiện để xem hoặc sửa trước ngày diễn ra (FR-010, BR-010).

### Functional Flow - Alternative

1. Centre Director chọn Không giữ Slot. Hệ thống hủy các Slot còn trống bị ảnh hưởng, lưu sự kiện (FR-012, BR-011).
2. Centre Director chọn Có giữ Slot. Hệ thống giữ nguyên các Slot còn trống và lưu sự kiện. Sự kiện và Slot visit cùng diễn ra trong khung giờ trùng nhau (FR-012, BR-011).
3. Centre Director chọn loại Staff training. Hệ thống tự đặt đối tượng là Chỉ nhân viên và không cho đổi (FR-009, BR-012).
4. Centre Director sửa ngày hoặc giờ của sự kiện, ví dụ kéo dài từ 09:00–11:00 thành 09:00–12:00, hoặc từ 01/01–03/01 thành 01/01–04/01. Hệ thống kiểm tra lại Slot bị ảnh hưởng trong khoảng thời gian mới và xử lý như bước 2, 3 của luồng chính. Slot đã hủy trước đó giữ Canceled (FR-011, FR-012, BR-011, BR-016).

### Functional Flow - Exceptions

1. Thiếu trường bắt buộc hoặc người dùng không có quyền tạo loại đã chọn. Hệ thống không lưu và báo lỗi (VAL-002).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-008 | Loại sự kiện gồm Event, PTC, Learning journey, Staff training và Other. Teacher tạo được Event, Learning journey và Other. Centre Director và Centre Admin tạo được mọi loại sự kiện cho centre của mình. |
| BR-009 | Trước khi lưu sự kiện, người dùng phải chọn đối tượng gồm “Chỉ nhân viên” hoặc “Nhân viên và phụ huynh”. |
| BR-010 | Người dùng sửa được mọi trường của sự kiện tới ngày diễn ra. |
| BR-011 | Khi tạo sự kiện hoặc sửa ngày, giờ của sự kiện, Slot visit còn trống của centre có khung thời gian nằm trong thời gian sự kiện là Slot bị ảnh hưởng. Không xét Slot Pending approve, Canceled. Khi lưu, hệ thống hỏi “Bạn có muốn giữ các slot visit này lại không?”. Chọn Có thì giữ nguyên Slot, chọn Không thì Slot chuyển Canceled. |
| BR-012 | Staff training (đào tạo nội bộ) là loại sự kiện dành riêng cho nhân viên. Đối tượng luôn là Chỉ nhân viên và không đổi được. Teacher không tạo được loại này (BR-008). |
| BR-013 | Người dùng được tạo sự kiện vào ngày Public holiday và được tạo sự kiện trùng giờ với sự kiện khác. Khi HQ Admin lưu một Public holiday, sự kiện đã có trong ngày đó vẫn giữ nguyên, không bị huỷ và không bị dời; màn tạo, sửa Public holiday chỉ liệt kê các sự kiện này để HQ Admin biết (tài liệu danh mục Public holiday). Riêng Slot visit trong ngày đó được giữ hoặc huỷ theo lựa chọn của HQ Admin khi lưu Public holiday. |
| BR-014 | Khi tạo sự kiện, người tạo sự kiện đồng thời là người phụ trách sự kiện đó. Người tạo có quyền chọn nhân viên khác làm người phụ trách. |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-002 | Thiếu loại, tiêu đề, ngày giờ, centre hoặc đối tượng tham gia, người phụ trách sự kiện. Ngày giờ kết thúc không sau ngày giờ bắt đầu. Người dùng thiếu quyền với loại sự kiện được chọn. | Không lưu. Hiển thị lỗi dưới trường cần sửa. |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-156: UI-US-004-01 - Tạo / sửa sự kiện |  |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Loại | Chọn một | Có | — | BR-008; VAL-002 | Event, PTC, Learning journey, Staff training, Other; chỉ hiện loại người dùng được tạo. |
| Tiêu đề | Văn bản | Có | Trống | VAL-002 | — |
| Ngày giờ | Ngày, giờ bắt đầu / kết thúc | Có | — | VAL-002; BR-011 | Ngày giờ kết thúc sau ngày giờ bắt đầu. Đổi ngày hoặc giờ thì danh sách Slot bị ảnh hưởng được tính lại. |
| Brand | Chọn | — | — | FR-009 | Brand của sự kiện. |
| Centre | Chọn | Có | Centre đang xem | VAL-002 | Centre trong phạm vi người dùng. |
| Đối tượng | Chọn một | Có | — | BR-009; BR-012; VAL-002 | Chỉ nhân viên / Nhân viên và phụ huynh. Với loại Staff training, cố định Chỉ nhân viên. |
| Người phụ trách | Chọn | Có | Người tạo | BR-014; VAL-002 | Người tạo chọn được nhân viên khác. |
| Mô tả | Văn bản nhiều dòng | Không | Trống | — | — |
| Slot bị ảnh hưởng | Danh sách | — | Ẩn khi không có Slot | FR-011; BR-011 | Hiển thị ngày, khung giờ, loại visit, host và trạng thái của từng Slot; sắp theo thời gian. |
| Thông báo giữ Slot | Hộp thoại, nút Có / Không | — | — | FR-012; BR-011 | “Bạn có muốn giữ các slot visit này lại không?” Hiện khi lưu sự kiện có Slot bị ảnh hưởng. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-004 | Lưu loại, tiêu đề, ngày giờ, brand, centre, đối tượng tham gia, người phụ trách sự kiện, mô tả và trạng thái của sự kiện. Lưu người thực hiện và thời điểm của từng thao tác tạo, sửa. Ghi nhận lựa chọn giữ hoặc hủy Slot khi lưu sự kiện, danh sách Slot bị hủy, người chọn và thời điểm. Với mỗi Slot bị hủy do sự kiện, lưu sự kiện gây hủy. |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-012 | Centre Director centre A. | Tạo Event ngày 20/1 cho centre A, đối tượng Nhân viên và phụ huynh. | Sự kiện được lưu và hiển thị trên lịch centre A ngày 20/1. | FR-009; BR-008; BR-009; DATA-004 |
| AC-013 | Teacher centre A. | Mở danh sách loại khi tạo sự kiện. | Danh sách chỉ gồm Event, Learning journey và Other. | BR-008; VAL-002 |
| AC-014 | Sự kiện ngày 20/1 đã qua. | Mở sự kiện để sửa tiêu đề. | Không sửa được tiêu đề. | FR-010; BR-010 |
| AC-015 | Centre A không có Slot visit nào trùng khung giờ 09:00–11:00 ngày 20/1. | Tạo Event ngày 20/1 từ 09:00 đến 11:00 cho centre A và lưu. | Hệ thống không hiển thị danh sách Slot bị ảnh hưởng, không hỏi giữ Slot và lưu sự kiện. | FR-011; BR-011 |
| AC-016 | Centre A có 2 Slot visit Available ngày 20/1 lúc 09:30–10:00 và 10:30–11:30. | Tạo Event ngày 20/1 từ 09:00 đến 11:00 cho centre A. | Danh sách hiển thị 2 Slot bị ảnh hưởng. Khi lưu, hệ thống hiển thị “Bạn có muốn giữ các slot visit này lại không?”. | FR-011; FR-012; BR-011 |
| AC-017 | Centre A có Slot visit Available ngày 20/1 lúc 08:00–09:00, 11:00–11:30 và 14:00–14:30. | Tạo Event ngày 20/1 từ 09:00 đến 11:00 cho centre A. | Không Slot nào có trong danh sách Slot bị ảnh hưởng; hệ thống không hỏi giữ Slot. | FR-011; BR-011 |
| AC-018 | Như AC-016. | Chọn Không. | Sự kiện được lưu; 2 Slot chuyển sang Canceled. | FR-012; BR-011; DATA-004 |
| AC-019 | Như AC-016. | Chọn Có. | Sự kiện được lưu; 2 Slot giữ nguyên Available; lịch ngày 20/1 hiển thị cả sự kiện và 2 Slot. | FR-012; BR-011 |
| AC-020 | Centre Director centre A. | Tạo sự kiện loại Staff training ngày 22/1. | Đối tượng là Chỉ nhân viên và không đổi được; sự kiện hiển thị trên lịch với màu Staff training. | FR-009; BR-012 |
| AC-021 | Teacher centre A. | Mở danh sách loại khi tạo sự kiện. | Loại Staff training không có trong danh sách. | BR-008; BR-012 |
| AC-022 | Event ngày 20/1 từ 09:00 đến 11:00 của centre A; centre A có 1 Slot visit Available ngày 22/1 lúc 10:00–10:30. | Sửa ngày Event thành 22/1, giữ nguyên giờ, và lưu. | Danh sách hiển thị 1 Slot bị ảnh hưởng ngày 22/1; khi lưu, hệ thống hiển thị “Bạn có muốn giữ các slot visit này lại không?”. | FR-011; FR-012; BR-011 |
| AC-023 | Event ngày 20/1 từ 09:00 đến 10:00 của centre A; centre A có 1 Slot visit Available ngày 20/1 lúc 10:30–11:00. | Sửa giờ kết thúc Event thành 11:00 và lưu. | Danh sách hiển thị Slot 10:30–11:00; khi lưu, hệ thống hiển thị “Bạn có muốn giữ các slot visit này lại không?”. | FR-011; FR-012; BR-011 |
| AC-024 | Centre A có 1 Slot visit Pending approve ngày 20/1 lúc 09:30–10:00. | Tạo Event ngày 20/1 từ 09:00 đến 11:00 cho centre A. | Slot Pending approve không có trong danh sách Slot bị ảnh hưởng. | BR-011 |
| AC-025 | Sự kiện A từ 01/01 08:00 đến 03/01 17:00 của centre A đã làm hủy 1 Slot ngày 02/01 (chọn Không). Centre A có 1 Slot visit Available ngày 04/01 lúc 09:00–09:30. | Sửa A thành 01/01 08:00 đến 04/01 17:00 và lưu. | Danh sách Slot bị ảnh hưởng hiển thị Slot ngày 04/01; khi lưu, hệ thống hiển thị “Bạn có muốn giữ các slot visit này lại không?”. Slot ngày 02/01 giữ Canceled và không có trong danh sách. | FR-011; FR-012; BR-011; BR-016 |
| AC-026 | Centre A có Public holiday 25/12 và Event “Christmas party” ngày 25/12 từ 09:00 đến 11:00. | Tạo Event khác ngày 25/12 từ 10:00 đến 12:00 cho centre A và lưu. | Sự kiện được lưu; lịch ngày 25/12 hiển thị Public holiday và cả hai Event. | BR-013 |
| AC-027 | Centre A có Learning journey từ 19/12 đến 21/12. | HQ Admin tạo Public holiday 20/12 áp cho country của centre A và lưu. | Learning journey giữ nguyên từ 19/12 đến 21/12, không chuyển Đã hủy. | BR-013 |
| AC-028 | Centre Director tạo Event cho centre A. | Mở trường Người phụ trách, chọn nhân viên B và lưu. | Mặc định Người phụ trách là Centre Director; sau khi lưu, người phụ trách là nhân viên B. | BR-014; DATA-004 |

## 6.5 BBA-156: US-005 - ==Huỷ sự kiện==

### User Story

Là Centre Director, tôi muốn huỷ sự kiện không còn diễn ra và ghi lý do, để lịch của centre luôn đúng.

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-013 | Hệ thống phải cho phép hủy sự kiện kèm lý do. |

### Functional Flow - Main

1. Centre Director mở sự kiện và chọn huỷ sự kiện (FR-013).
2. Centre Director nhập lý do và xác nhận. Hệ thống chuyển trạng thái sang Đã hủy và lưu sự kiện trong lịch sử (FR-013, BR-015).

### Functional Flow - Alternative

1. Sự kiện đã làm huỷ Slot visit trước đó. Khi huỷ sự kiện, các Slot này giữ Canceled (FR-013, BR-016).

### Functional Flow - Exceptions

1. Người dùng huỷ sự kiện nhưng chưa nhập lý do. Hệ thống không lưu và báo lỗi (VAL-003).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-015 | Hủy sự kiện bắt buộc nhập lý do. Sự kiện bị hủy chuyển trạng thái Đã hủy và vẫn được lưu. |
| BR-016 | Slot visit đã chuyển Canceled do sự kiện không được khôi phục, kể cả khi sự kiện đổi ngày, đổi giờ hoặc bị hủy. |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-003 | Người dùng hủy sự kiện nhưng chưa nhập lý do. | Không lưu. Hiển thị lỗi dưới trường lý do. |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-156: UI-US-005-01 - Huỷ sự kiện |  |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Huỷ sự kiện | Nút + lý do | Lý do bắt buộc | — | VAL-003 | Hủy sự kiện, chuyển trạng thái sang Đã hủy. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-005 | Lưu trạng thái Đã hủy, lý do hủy, người hủy và thời điểm hủy của sự kiện. |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-029 | Sự kiện ngày 20/1 của centre A. | Huỷ không nhập lý do, rồi huỷ có lý do. | Khi thiếu lý do, hệ thống báo lỗi và giữ nguyên trạng thái sự kiện. Khi có lý do, hệ thống chuyển sự kiện sang Đã hủy. | FR-013; BR-015; VAL-003; DATA-005 |
| AC-030 | Như AC-025, sự kiện A đã làm hủy Slot ngày 02/01. | Hủy sự kiện A có lý do. | Sự kiện chuyển Đã hủy; Slot ngày 02/01 giữ Canceled, hệ thống không hiển thị lựa chọn khôi phục. | FR-013; BR-016 |

## 6.6 BBA-156: US-006 - ==Xuất sự kiện==

### User Story

Là Centre Director, tôi muốn xuất các sự kiện trong khoảng thời gian đang lọc, để gửi lịch sự kiện cho nhân viên.

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-014 | Hệ thống phải cho phép export các sự kiện theo bộ lọc đang lọc. |

### Functional Flow - Main

1. Centre Director lọc Danh mục sự kiện theo centre và khoảng thời gian, rồi chọn Xuất (FR-014).
2. Hệ thống xuất file gồm các sự kiện khớp bộ lọc đang lọc (FR-014, BR-017).

### Functional Flow - Alternative

1. Không có sự kiện khớp bộ lọc. Hệ thống xuất file không có dòng dữ liệu (FR-014).

### Functional Flow - Exceptions

1. Không có.

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-017 | File xuất chỉ gồm sự kiện của centre trong phạm vi người dùng và khớp bộ lọc đang lọc trên Danh mục sự kiện. |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-156: UI-US-006-01 - Xuất sự kiện |  |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Xuất | Nút | — | — | FR-014 | Xuất các sự kiện trong khoảng thời gian đang lọc. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-006 | Xuất chỉ đọc dữ liệu sự kiện: loại, tiêu đề, ngày giờ, brand, centre, đối tượng, người phụ trách, mô tả, trạng thái. |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-031 | Danh mục sự kiện của centre A đang lọc tháng 1, có 3 sự kiện. | Chọn Xuất. | File xuất gồm đúng 3 sự kiện tháng 1 của centre A. | FR-014; BR-017; DATA-006 |

# 7. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRS này |
|---|---|
| Slot | Khung giờ tham quan do hệ thống tạo từ Visit Slot Schedule (BBA-63). |
| Host | Người phụ trách lượt tham quan, được gán trên Slot và Visit. |
| Open Day | Ngày hội tham quan của centre. |
| Agenda | Chế độ xem dạng danh sách theo ngày. |
| Khung hoạt động | Khoảng thời gian centre nhận đặt lịch. Người dùng chỉ có thể đặt lịch trong khoảng thời gian này. |
| Staff training | ==Đào tạo nội bộ; loại sự kiện dành riêng cho nhân viên, đối tượng luôn là Chỉ nhân viên (BR-012).== |
| ==Slot bị ảnh hưởng== | ==Slot visit còn trống, cùng centre, có khung giờ giao với thời gian của sự kiện đang tạo hoặc sửa ngày, giờ (BR-011).== |
| ==Danh mục sự kiện== | ==Màn riêng trong Administration để xem, tạo, sửa, huỷ và xuất sự kiện của centre; Visit calendar chỉ hiển thị sự kiện.== |
| Danh mục Public holiday | Danh sách ngày nghỉ lễ quốc gia, cấu hình theo country, mô tả trong tài liệu riêng. |

# 8. Phụ lục

## 8.1 Loại mục trên lịch

| Loại | Nguồn | Tạo bởi |
|---|---|---|
| Visit (tour, tour + trial) | Đặt lịch tham quan (BBA-158) | Người có quyền Book Visit |
| Trial | Trial session (Phase 2 theo SRS CRM) | Từ Enquiry |
| Open Day | Tạo Open Day (ngoài phạm vi tài liệu) | Người có quyền |
| Event, PTC, Learning journey, Other | ==Danh mục sự kiện (US-003 đến US-006)== | Teacher (Event, Learning journey, Other), Centre Director, Centre Admin |
| Staff training | ==Danh mục sự kiện (US-003 đến US-006)== | Centre Director, Centre Admin |
| Public holiday | Danh mục Public holiday (tài liệu riêng) | Theo danh mục Public holiday |
| Birthday | Ngày sinh của trẻ | Hệ thống tự động hiển thị |

## 8.2 ==Loại sự kiện==

| Loại | Đối tượng | Tạo bởi |
|---|---|---|
| ==Event, Learning journey, Other== | ==Chỉ nhân viên hoặc Nhân viên và phụ huynh== | ==Teacher, Centre Director, Centre Admin== |
| ==PTC== | ==Chỉ nhân viên hoặc Nhân viên và phụ huynh== | ==Centre Director, Centre Admin== |
| ==Staff training== | ==Chỉ nhân viên== | ==Centre Director, Centre Admin== |
