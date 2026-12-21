**[FRS] Quản lý sự kiện**

Dự án: Busy Bees Asia CRM / SMS     ==Module: Visits, Open Days & Trials › Danh mục sự kiện==

Tính năng: Sự kiện của centre: Create / Edit / View / Cancel / Export (thuộc BBA-156 · 2.4.1.01 Calendar views)

Mã tài liệu: FRS_Event

Phiên bản: 0.1     Trạng thái: Chờ xác nhận     Ngày: 17/12/2026

Người soạn: Business Analysis     Người duyệt: Hai Nguyen     Xác nhận: BBA

# 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 17/12/2026 | Business Analysis | Tạo tài liệu. | Chờ xác nhận |

# 2. Mục tiêu và bối cảnh

==Centre Director, Centre Admin và Teacher tạo, xem, sửa, huỷ và xuất sự kiện của centre (Event, PTC, Learning journey, Staff training, Other) trong Danh mục sự kiện, một màn riêng; không tạo sự kiện trên Visit calendar.== Sự kiện như Staff training và Learning journey có thể trùng khung giờ tham quan: khi tạo sự kiện hoặc đổi ngày, giờ của sự kiện, hệ thống liệt kê các Slot visit còn trống bị ảnh hưởng để người tạo chọn giữ hoặc huỷ. Sự kiện được tạo trùng thời gian với sự kiện khác và trùng ngày Public holiday. ==Sự kiện đã lưu hiển thị trên Visit calendar; việc hiển thị sự kiện trên lịch và bộ lọc lịch mô tả trong FRS-S6-06.==

# 3. Phạm vi

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| ==Xem, lọc Danh mục sự kiện. Tạo, xem, sửa sự kiện của centre trong Danh mục sự kiện, gồm Staff training.== Kiểm tra Slot visit còn trống bị ảnh hưởng khi tạo sự kiện hoặc đổi ngày, giờ; chọn giữ hoặc huỷ các Slot này khi lưu. Huỷ sự kiện có lý do. Xuất sự kiện theo khoảng thời gian đang lọc. | ==Xem lịch theo Day, Week, Month, Agenda và lọc lịch (FRS-S6-06). Tạo sự kiện trực tiếp trên Visit calendar.== Danh mục Public holiday (tài liệu riêng). Đặt, sửa, huỷ, dời lượt tham quan. Cấu hình Visit Slot Schedule và huỷ Slot thủ công (BBA-63, BBA-65). Nhập sự kiện từ Excel. Parents App và thông báo trên ứng dụng di động. |

## Các item liên quan

| Mã item / Tính năng | Tên yêu cầu | Liên quan tới Quản lý sự kiện |
|---|---|---|
| BBA-156 · 2.4.1.01 | Calendar views (Day/Week/Month/Agenda) | ==Sự kiện tạo trong Danh mục sự kiện và hiển thị trên Visit calendar với màu theo loại; lịch và bộ lọc mô tả trong FRS-S6-06.== |
| BBA-63 · 2.8.2.01 | Slot schedules (Visit slot setting) – CRUD | Slot visit được sinh từ Visit Slot Schedule. Slot còn trống có khung giờ nằm trong thời gian sự kiện là Slot bị ảnh hưởng. |
| BBA-65 · 2.8.2.03 | Cancel a generated slot | Slot ở trạng thái Pending approve hoặc Canceled không được xét là Slot bị ảnh hưởng. |

# 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| Centre Director, Centre Admin | Centre của mình. | Tạo mọi loại sự kiện, kể cả Staff training; xem, sửa, huỷ và xuất sự kiện. |
| Teacher | Centre của mình. | Tạo Event, Learning journey, Other. |
| HQ Admin | Toàn hệ thống. | Có mọi quyền trên sự kiện. |
| Hệ thống | Sự kiện, Slot visit. | Kiểm tra Slot bị ảnh hưởng khi tạo sự kiện hoặc đổi ngày, giờ; huỷ Slot khi người dùng chọn không giữ; ghi lịch sử thao tác. |

# 5. Tổng quan và phân rã tính năng

| Module | Tính năng | Mô tả | User Story |
|---|---|---|---|
| **Sự kiện** | ==Xem Danh mục sự kiện== | ==Danh sách sự kiện của centre trong phạm vi; lọc, tìm; mở chi tiết.== | US-001 |
| **Sự kiện** | ==Tạo và sửa sự kiện== | ==Nhập thông tin sự kiện; kiểm tra Slot bị ảnh hưởng; chọn giữ hoặc huỷ Slot khi lưu; xem và sửa sự kiện.== | ==US-002== |
| **Sự kiện** | Huỷ sự kiện | Huỷ sự kiện có lý do; Slot đã huỷ do sự kiện không được khôi phục. | ==US-003== |
| **Sự kiện** | Xuất sự kiện | Xuất các sự kiện theo khoảng thời gian đang lọc. | ==US-004== |

# 6. Yêu cầu chức năng theo User Story

## 6.1 Sự kiện: US-001 - ==Xem Danh mục sự kiện==

### User Story

==Là Centre Director, tôi muốn xem danh sách sự kiện của centre trong một màn riêng, lọc và mở từng sự kiện, để quản lý sự kiện tách khỏi lịch tham quan.==

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | ==Hệ thống phải hiển thị Danh mục sự kiện gồm loại, tiêu đề, ngày giờ, centre, đối tượng, người phụ trách và trạng thái của từng sự kiện.== |
| FR-002 | ==Hệ thống phải cho lọc Danh mục sự kiện theo centre, loại, khoảng thời gian, trạng thái và tìm theo tiêu đề.== |

### Functional Flow - Main

1\. ==Người dùng mở Danh mục sự kiện. Hệ thống hiển thị sự kiện của các centre trong phạm vi người dùng, sắp theo ngày giờ bắt đầu (FR-001, BR-001).==
2\. ==Người dùng chọn bộ lọc hoặc nhập tiêu đề. Hệ thống tải lại danh sách theo bộ lọc (FR-002).==
3\. ==Người dùng chọn một sự kiện. Hệ thống mở chi tiết sự kiện (FR-001).==

### Functional Flow - Alternative

1\. ==Không có sự kiện khớp bộ lọc. Hệ thống hiển thị danh sách trống (FR-002).==

### Functional Flow - Exceptions

1\. ==Không có.==

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-001 | ==Danh mục chỉ hiển thị sự kiện của centre trong phạm vi người dùng, gồm cả sự kiện Đã hủy. Sự kiện chỉ được tạo, sửa, huỷ trong Danh mục sự kiện; Visit calendar chỉ hiển thị sự kiện, không có thao tác tạo sự kiện.== |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| Sự kiện: UI-US-001-01 - ==Danh mục sự kiện== |  |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| ==Danh sách sự kiện== | ==Bảng== | — | ==Sắp theo ngày giờ bắt đầu== | ==FR-001; BR-001== | ==Loại, tiêu đề, ngày giờ, centre, đối tượng, người phụ trách, trạng thái; chọn một dòng mở chi tiết.== |
| ==Bộ lọc== | ==Chọn / tìm kiếm== | ==Không== | ==Tất cả== | ==FR-002== | ==Centre, loại, khoảng thời gian, trạng thái; tìm theo tiêu đề.== |
| ==Tạo mới== | ==Nút== | — | — | ==BR-001== | ==Mở màn tạo sự kiện (US-002).== |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-001 | ==Danh mục chỉ đọc dữ liệu sự kiện: loại, tiêu đề, ngày giờ, centre, đối tượng, người phụ trách, trạng thái.== |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-001 | ==Centre A có 3 sự kiện tháng 1, trong đó 1 sự kiện Đã hủy. Người dùng có quyền centre A.== | ==Mở Danh mục sự kiện, lọc tháng 1.== | ==Danh sách hiển thị 3 sự kiện với loại, tiêu đề, ngày giờ, centre, đối tượng, người phụ trách và trạng thái.== | ==FR-001; FR-002; BR-001; DATA-001== |
| AC-002 | ==Người dùng có quyền tạo sự kiện.== | ==Mở Visit calendar.== | ==Lịch hiển thị sự kiện, không có thao tác tạo sự kiện; sự kiện chỉ tạo được từ Danh mục sự kiện.== | ==BR-001== |

## 6.2 Sự kiện: US-002 - Tạo và sửa sự kiện

### User Story

Là Centre Director, tôi muốn thêm, xem và sửa các sự kiện. Nhờ đó, nhân viên theo dõi được lịch của centre, đồng thời tôi biết các Slot tham quan trùng khung giờ của sự kiện.

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-003 | Hệ thống phải cho phép tạo sự kiện với các thông tin gồm loại, tiêu đề, ngày giờ, brand, centre, đối tượng tham dự, người phụ trách sự kiện và mô tả. |
| FR-004 | Hệ thống phải cho phép xem và sửa sự kiện. |
| FR-005 | Hệ thống phải hiển thị danh sách Slot còn trống bị ảnh hưởng khi người dùng tạo mới hoặc sửa ngày, giờ của sự kiện. |
| FR-006 | Hệ thống phải cho phép người dùng chọn giữ hoặc hủy các Slot còn trống bị ảnh hưởng khi lưu sự kiện. |

### Functional Flow - Main

1. ==Centre Director mở Danh mục sự kiện, chọn Tạo mới, chọn loại== (Event, PTC, Learning journey, Staff training, Other), nhập tiêu đề, ngày giờ, brand, centre, đối tượng và mô tả (FR-003, BR-002, BR-003).
2. Hệ thống kiểm tra các Slot visit còn trống của centre đã chọn có khung giờ nằm trong thời gian diễn ra sự kiện (từ ngày giờ bắt đầu tới ngày giờ kết thúc). Nếu có, hệ thống hiển thị danh sách Slot còn trống bị ảnh hưởng gồm ngày giờ, loại visit, host và trạng thái. Nếu không có, hệ thống không hiển thị danh sách (FR-005, BR-005).
3. Centre Director lưu sự kiện. Nếu có Slot còn trống bị ảnh hưởng, hệ thống hiển thị thông báo “Bạn có muốn giữ các slot visit này lại không?” (FR-006, BR-005).
4. ==Hệ thống lưu sự kiện, hiển thị sự kiện trong Danh mục sự kiện và trên Visit calendar (FR-003).==
5. Centre Director mở sự kiện để xem hoặc sửa trước ngày diễn ra (FR-004, BR-004).

### Functional Flow - Alternative

1. Centre Director chọn Không giữ Slot. Hệ thống hủy các Slot còn trống bị ảnh hưởng, lưu sự kiện (FR-006, BR-005).
2. Centre Director chọn Có giữ Slot. Hệ thống giữ nguyên các Slot còn trống và lưu sự kiện. Sự kiện và Slot visit cùng diễn ra trong khung giờ trùng nhau (FR-006, BR-005).
3. Centre Director chọn loại Staff training. Hệ thống tự đặt đối tượng là Chỉ nhân viên và không cho đổi (FR-003, BR-006).
4. Centre Director sửa ngày hoặc giờ của sự kiện, ví dụ kéo dài từ 09:00–11:00 thành 09:00–12:00, hoặc từ 01/01–03/01 thành 01/01–04/01. Hệ thống kiểm tra lại Slot bị ảnh hưởng trong khoảng thời gian mới và xử lý như bước 2, 3 của luồng chính. Slot đã hủy trước đó giữ Canceled (FR-005, FR-006, BR-005, BR-010).

### Functional Flow - Exceptions

1. Thiếu trường bắt buộc hoặc người dùng không có quyền tạo loại đã chọn. Hệ thống không lưu và báo lỗi (VAL-001).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-002 | Loại sự kiện gồm Event, PTC, Learning journey, Staff training và Other. Teacher tạo được Event, Learning journey và Other. Centre Director và Centre Admin tạo được mọi loại sự kiện cho centre của mình. |
| BR-003 | Trước khi lưu sự kiện, người dùng phải chọn đối tượng gồm Chỉ nhân viên hoặc Nhân viên và phụ huynh. |
| BR-004 | Người dùng sửa được mọi trường của sự kiện tới ngày diễn ra. |
| BR-005 | Khi tạo sự kiện hoặc sửa ngày, giờ của sự kiện, Slot visit còn trống của centre có khung thời gian nằm trong thời gian sự kiện là Slot bị ảnh hưởng. Không xét Slot Pending approve, Canceled. Khi lưu, hệ thống hỏi “Bạn có muốn giữ các slot visit này lại không?”. Chọn Có thì giữ nguyên Slot, chọn Không thì Slot chuyển Canceled. |
| BR-006 | Staff training (đào tạo nội bộ) là loại sự kiện dành riêng cho nhân viên. Đối tượng luôn là Chỉ nhân viên và không đổi được. Teacher không tạo được loại này (BR-002). |
| BR-007 | Người dùng được tạo sự kiện vào ngày Public holiday và được tạo sự kiện trùng giờ với sự kiện khác. Khi HQ Admin lưu một Public holiday, sự kiện đã có trong ngày đó vẫn giữ nguyên, không bị huỷ và không bị dời; màn tạo, sửa Public holiday chỉ liệt kê các sự kiện này để HQ Admin biết (tài liệu danh mục Public holiday). Riêng Slot visit trong ngày đó được giữ hoặc huỷ theo lựa chọn của HQ Admin khi lưu Public holiday. |
| BR-008 | Khi tạo sự kiện, người tạo sự kiện đồng thời là người phụ trách sự kiện đó. Người tạo có quyền chọn nhân viên khác làm người phụ trách. |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | Thiếu loại, tiêu đề, ngày giờ, centre hoặc đối tượng tham gia, người phụ trách sự kiện. Ngày giờ kết thúc không sau ngày giờ bắt đầu. Người dùng thiếu quyền với loại sự kiện được chọn. | Không lưu. Hiển thị lỗi dưới trường cần sửa. |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| Sự kiện: UI-US-002-01 - Tạo / sửa sự kiện |  |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Loại | Chọn một | Có | — | BR-002; VAL-001 | Event, PTC, Learning journey, Staff training, Other; chỉ hiện loại người dùng được tạo. |
| Tiêu đề | Văn bản | Có | Trống | VAL-001 | — |
| Ngày giờ | Ngày, giờ bắt đầu / kết thúc | Có | — | VAL-001; BR-005 | Ngày giờ kết thúc sau ngày giờ bắt đầu. Đổi ngày hoặc giờ thì danh sách Slot bị ảnh hưởng được tính lại. |
| Brand | Chọn | — | — | FR-003 | Brand của sự kiện. |
| Centre | Chọn | Có | Centre đang xem | VAL-001 | Centre trong phạm vi người dùng. |
| Đối tượng | Chọn một | Có | — | BR-003; BR-006; VAL-001 | Chỉ nhân viên / Nhân viên và phụ huynh. Với loại Staff training, cố định Chỉ nhân viên. |
| Người phụ trách | Chọn | Có | Người tạo | BR-008; VAL-001 | Người tạo chọn được nhân viên khác. |
| Mô tả | Văn bản nhiều dòng | Không | Trống | — | — |
| Slot bị ảnh hưởng | Danh sách | — | Ẩn khi không có Slot | FR-005; BR-005 | Hiển thị ngày, khung giờ, loại visit, host và trạng thái của từng Slot; sắp theo thời gian. |
| Thông báo giữ Slot | Hộp thoại, nút Có / Không | — | — | FR-006; BR-005 | “Bạn có muốn giữ các slot visit này lại không?” Hiện khi lưu sự kiện có Slot bị ảnh hưởng. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-002 | Lưu loại, tiêu đề, ngày giờ, brand, centre, đối tượng tham gia, người phụ trách sự kiện, mô tả và trạng thái của sự kiện. Lưu người thực hiện và thời điểm của từng thao tác tạo, sửa. Ghi nhận lựa chọn giữ hoặc hủy Slot khi lưu sự kiện, danh sách Slot bị hủy, người chọn và thời điểm. Với mỗi Slot bị hủy do sự kiện, lưu sự kiện gây hủy. |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-003 | Centre Director centre A. | Tạo Event ngày 20/1 cho centre A, đối tượng Nhân viên và phụ huynh. | Sự kiện được lưu và hiển thị trên lịch centre A ngày 20/1. | FR-003; BR-002; BR-003; DATA-002 |
| AC-004 | Teacher centre A. | Mở danh sách loại khi tạo sự kiện. | Danh sách chỉ gồm Event, Learning journey và Other. | BR-002; VAL-001 |
| AC-005 | Sự kiện ngày 20/1 đã qua. | Mở sự kiện để sửa tiêu đề. | Không sửa được tiêu đề. | FR-004; BR-004 |
| AC-006 | Centre A không có Slot visit nào trùng khung giờ 09:00–11:00 ngày 20/1. | Tạo Event ngày 20/1 từ 09:00 đến 11:00 cho centre A và lưu. | Hệ thống không hiển thị danh sách Slot bị ảnh hưởng, không hỏi giữ Slot và lưu sự kiện. | FR-005; BR-005 |
| AC-007 | Centre A có 2 Slot visit Available ngày 20/1 lúc 09:30–10:00 và 10:30–11:30. | Tạo Event ngày 20/1 từ 09:00 đến 11:00 cho centre A. | Danh sách hiển thị 2 Slot bị ảnh hưởng. Khi lưu, hệ thống hiển thị “Bạn có muốn giữ các slot visit này lại không?”. | FR-005; FR-006; BR-005 |
| AC-008 | Centre A có Slot visit Available ngày 20/1 lúc 08:00–09:00, 11:00–11:30 và 14:00–14:30. | Tạo Event ngày 20/1 từ 09:00 đến 11:00 cho centre A. | Không Slot nào có trong danh sách Slot bị ảnh hưởng; hệ thống không hỏi giữ Slot. | FR-005; BR-005 |
| AC-009 | Như AC-007. | Chọn Không. | Sự kiện được lưu; 2 Slot chuyển sang Canceled. | FR-006; BR-005; DATA-002 |
| AC-010 | Như AC-007. | Chọn Có. | Sự kiện được lưu; 2 Slot giữ nguyên Available; lịch ngày 20/1 hiển thị cả sự kiện và 2 Slot. | FR-006; BR-005 |
| AC-011 | Centre Director centre A. | Tạo sự kiện loại Staff training ngày 22/1. | Đối tượng là Chỉ nhân viên và không đổi được; sự kiện hiển thị trên lịch với màu Staff training. | FR-003; BR-006 |
| AC-012 | Teacher centre A. | Mở danh sách loại khi tạo sự kiện. | Loại Staff training không có trong danh sách. | BR-002; BR-006 |
| AC-013 | Event ngày 20/1 từ 09:00 đến 11:00 của centre A; centre A có 1 Slot visit Available ngày 22/1 lúc 10:00–10:30. | Sửa ngày Event thành 22/1, giữ nguyên giờ, và lưu. | Danh sách hiển thị 1 Slot bị ảnh hưởng ngày 22/1; khi lưu, hệ thống hiển thị “Bạn có muốn giữ các slot visit này lại không?”. | FR-005; FR-006; BR-005 |
| AC-014 | Event ngày 20/1 từ 09:00 đến 10:00 của centre A; centre A có 1 Slot visit Available ngày 20/1 lúc 10:30–11:00. | Sửa giờ kết thúc Event thành 11:00 và lưu. | Danh sách hiển thị Slot 10:30–11:00; khi lưu, hệ thống hiển thị “Bạn có muốn giữ các slot visit này lại không?”. | FR-005; FR-006; BR-005 |
| AC-015 | Centre A có 1 Slot visit Pending approve ngày 20/1 lúc 09:30–10:00. | Tạo Event ngày 20/1 từ 09:00 đến 11:00 cho centre A. | Slot Pending approve không có trong danh sách Slot bị ảnh hưởng. | BR-005 |
| AC-016 | Sự kiện A từ 01/01 08:00 đến 03/01 17:00 của centre A đã làm hủy 1 Slot ngày 02/01 (chọn Không). Centre A có 1 Slot visit Available ngày 04/01 lúc 09:00–09:30. | Sửa A thành 01/01 08:00 đến 04/01 17:00 và lưu. | Danh sách Slot bị ảnh hưởng hiển thị Slot ngày 04/01; khi lưu, hệ thống hiển thị “Bạn có muốn giữ các slot visit này lại không?”. Slot ngày 02/01 giữ Canceled và không có trong danh sách. | FR-005; FR-006; BR-005; BR-010 |
| AC-017 | Centre A có Public holiday 25/12 và Event “Christmas party” ngày 25/12 từ 09:00 đến 11:00. | Tạo Event khác ngày 25/12 từ 10:00 đến 12:00 cho centre A và lưu. | Sự kiện được lưu; lịch ngày 25/12 hiển thị Public holiday và cả hai Event. | BR-007 |
| AC-018 | Centre A có Learning journey từ 19/12 đến 21/12. | HQ Admin tạo Public holiday 20/12 áp cho country của centre A và lưu. | Learning journey giữ nguyên từ 19/12 đến 21/12, không chuyển Đã hủy. | BR-007 |
| AC-019 | Centre Director tạo Event cho centre A. | Mở trường Người phụ trách, chọn nhân viên B và lưu. | Mặc định Người phụ trách là Centre Director; sau khi lưu, người phụ trách là nhân viên B. | BR-008; DATA-002 |

## 6.3 Sự kiện: US-003 - Huỷ sự kiện

### User Story

Là Centre Director, tôi muốn huỷ sự kiện không còn diễn ra và ghi lý do, để lịch của centre luôn đúng.

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-007 | Hệ thống phải cho phép hủy sự kiện kèm lý do. |

### Functional Flow - Main

1. Centre Director mở sự kiện và chọn huỷ sự kiện (FR-007).
2. Centre Director nhập lý do và xác nhận. Hệ thống chuyển trạng thái sang Đã hủy và lưu sự kiện trong lịch sử (FR-007, BR-009).

### Functional Flow - Alternative

1. Sự kiện đã làm huỷ Slot visit trước đó. Khi huỷ sự kiện, các Slot này giữ Canceled (FR-007, BR-010).

### Functional Flow - Exceptions

1. Người dùng huỷ sự kiện nhưng chưa nhập lý do. Hệ thống không lưu và báo lỗi (VAL-002).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-009 | Hủy sự kiện bắt buộc nhập lý do. Sự kiện bị hủy chuyển trạng thái Đã hủy và vẫn được lưu. |
| BR-010 | Slot visit đã chuyển Canceled do sự kiện không được khôi phục, kể cả khi sự kiện đổi ngày, đổi giờ hoặc bị hủy. |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-002 | Người dùng hủy sự kiện nhưng chưa nhập lý do. | Không lưu. Hiển thị lỗi dưới trường lý do. |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| Sự kiện: UI-US-003-01 - Huỷ sự kiện |  |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Huỷ sự kiện | Nút + lý do | Lý do bắt buộc | — | VAL-002 | Hủy sự kiện, chuyển trạng thái sang Đã hủy. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-003 | Lưu trạng thái Đã hủy, lý do hủy, người hủy và thời điểm hủy của sự kiện. |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-020 | Sự kiện ngày 20/1 của centre A. | Huỷ không nhập lý do, rồi huỷ có lý do. | Khi thiếu lý do, hệ thống báo lỗi và giữ nguyên trạng thái sự kiện. Khi có lý do, hệ thống chuyển sự kiện sang Đã hủy. | FR-007; BR-009; VAL-002; DATA-003 |
| AC-021 | Như AC-016, sự kiện A đã làm hủy Slot ngày 02/01. | Hủy sự kiện A có lý do. | Sự kiện chuyển Đã hủy; Slot ngày 02/01 giữ Canceled, hệ thống không hiển thị lựa chọn khôi phục. | FR-007; BR-010 |

## 6.4 Sự kiện: US-004 - Xuất sự kiện

### User Story

Là Centre Director, tôi muốn xuất các sự kiện trong khoảng thời gian đang lọc, để gửi lịch sự kiện cho nhân viên.

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-008 | Hệ thống phải cho phép export các sự kiện theo bộ lọc đang lọc. |

### Functional Flow - Main

1. ==Centre Director lọc Danh mục sự kiện theo centre và khoảng thời gian, rồi chọn Xuất (FR-008).==
2. Hệ thống xuất file gồm các sự kiện khớp bộ lọc đang lọc (FR-008, BR-011).

### Functional Flow - Alternative

1. Không có sự kiện khớp bộ lọc. Hệ thống xuất file không có dòng dữ liệu (FR-008).

### Functional Flow - Exceptions

1. Không có.

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-011 | File xuất chỉ gồm sự kiện của centre trong phạm vi người dùng và ==khớp bộ lọc đang lọc trên Danh mục sự kiện.== |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| Sự kiện: UI-US-004-01 - Xuất sự kiện |  |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Xuất | Nút | — | — | FR-008 | Xuất các sự kiện trong khoảng thời gian đang lọc. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-004 | Xuất chỉ đọc dữ liệu sự kiện: loại, tiêu đề, ngày giờ, brand, centre, đối tượng, người phụ trách, mô tả, trạng thái. |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-022 | ==Danh mục sự kiện của centre A đang lọc tháng 1, có 3 sự kiện.== | Chọn Xuất. | File xuất gồm đúng 3 sự kiện tháng 1 của centre A. | FR-008; BR-011; DATA-004 |

# 7. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRS này |
|---|---|
| Slot | Khung giờ tham quan do hệ thống tạo từ Visit Slot Schedule (BBA-63). |
| Staff training | Đào tạo nội bộ; loại sự kiện dành riêng cho nhân viên, đối tượng luôn là Chỉ nhân viên (BR-006). |
| Slot bị ảnh hưởng | Slot visit còn trống, cùng centre, có khung giờ giao với thời gian của sự kiện đang tạo hoặc sửa ngày, giờ (BR-005). |
| ==Danh mục sự kiện== | ==Màn riêng để xem, tạo, sửa, huỷ và xuất sự kiện của centre; Visit calendar chỉ hiển thị sự kiện.== |

# 8. Phụ lục

## 8.1 Loại sự kiện

| Loại | Đối tượng | Tạo bởi |
|---|---|---|
| Event, Learning journey, Other | Chỉ nhân viên hoặc Nhân viên và phụ huynh | Teacher, Centre Director, Centre Admin |
| PTC | Chỉ nhân viên hoặc Nhân viên và phụ huynh | Centre Director, Centre Admin |
| Staff training | Chỉ nhân viên | Centre Director, Centre Admin |
