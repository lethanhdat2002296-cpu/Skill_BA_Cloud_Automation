**Lịch tham quan, sự kiện và bộ lọc lịch**

Dự án: Busy Bees Asia CRM / SMS · Module: Visits, Open Days & Trials › Visit calendar

Tính năng: BBA-156 · 2.4.1.01 Calendar views (Day/Week/Month/Agenda); BBA-157 · 2.4.1.02 Calendar filters (centre, host, type)

Mã tài liệu: BBA-156_BBA-157_Calendar_Views_Events_and_Filters

Phiên bản: 0.1 · Trạng thái: Chờ xác nhận · Ngày: 11/12/2026

Người soạn: Business Analysis · Người duyệt: HaiNguyen · Xác nhận: BBA

# 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 11/12/2026 | Business Analysis | Tạo tài liệu | Chờ xác nhận |

# 2. Mục tiêu và bối cảnh

Nhân viên tuyển sinh và centre cần một lịch chung để xem lượt tham quan, Open Day, trial, sự kiện và ngày nghỉ lễ của centre, mở nhanh chi tiết và đặt lịch vào khung giờ còn trống (BBA-156). Lịch được lọc theo centre, người phụ trách (host) và loại (BBA-157). Ngày nghỉ lễ và sự kiện của centre (sự kiện, đóng cửa, diễn tập phòng cháy, đào tạo nhân viên, Learning Journey) được thêm, xem, sửa và huỷ ngay trên lịch, vì chúng ảnh hưởng tới khung giờ tham quan.

Lịch dùng khung giờ (Slot) sinh từ Visit Slot Schedule (BBA-63), danh sách Slot đã sinh (BBA-64) và việc huỷ Slot (BBA-65). Việc đặt, sửa, huỷ lượt tham quan thuộc FRS-S6-02 (BBA-158 và các item liên quan).

# 3. Phạm vi

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Xem lịch theo Day / Week / Month / Agenda: Visit, Slot còn trống, Open Day, Trial, sự kiện, ngày nghỉ lễ, phân biệt theo màu loại; điều hướng Today / Prev / Next; tuân thủ khung hoạt động và vùng không đặt được (BBA-156). Mở chi tiết từ lịch và mở đặt lịch từ Slot (BBA-156). Thêm, xem, sửa, huỷ ngày nghỉ lễ và sự kiện của centre; nhập từ Excel; xuất theo kỳ (BBA-156). Lọc theo centre, host, loại (BBA-157). | Đặt, sửa, huỷ, dời lượt tham quan và ghi kết quả (BBA-158, BBA-160, BBA-161, BBA-162, BBA-164, BBA-165, BBA-168). Khả dụng và sức chứa Slot (BBA-159). Cấu hình Visit Slot Schedule và huỷ Slot (BBA-63, BBA-64, BBA-65). Tạo Open Day (BBA-253, Sprint 8). Side panel Not confirmed / Needs reschedule / Waiting to book (2.4.1.03, Phase 2). Danh sách ngày nghỉ lễ quốc gia trong Shared lists (SRS Administration). Hồ sơ diễn tập (thời gian sơ tán, sĩ số, đánh giá) lưu ngoài hệ thống ở Phase 1 (BR-OPS-040). |

## Các item liên quan

| Mã item / Tính năng | Tên yêu cầu | Liên quan tới BBA-156 / BBA-157 |
|---|---|---|
| BBA-63 · 2.8.2.01 | Slot schedules (Visit slot setting) – CRUD | Lịch tham quan theo centre: loại visit, ngày lặp, khung giờ, Host, ngày hiệu lực, tuỳ chọn Exclude public holidays. Nguồn sinh Slot hiển thị trên lịch. |
| BBA-64 · 2.8.2.02 | View generated schedules | Trạng thái Slot: Available, Unavailable, Booked, Pending approve, Canceled. |
| BBA-65 · 2.8.2.03 | Cancel a generated slot | Slot Pending approve hoặc Canceled không nhận đặt lịch. |
| BBA-158 / BBA-160 / BBA-161 / BBA-165 / BBA-168 | Đặt lịch, Slot một lần, nhiều host, xem / sửa visit, visit nhiều trẻ (FRS-S6-01, FRS-S6-02) | Lịch mở các màn này khi người dùng chọn Slot hoặc Visit. |
| BBA-159 · FRS-S6-01 | Khả dụng và sức chứa của khung giờ | Quyết định Slot còn chỗ hay đã đầy. |
| BBA-253 · 2.4.3.01 | Open Day – create | Open Day là một sự kiện trên lịch. Cần BBA-156 và BBA-157 trước. |
| SRS Daily Operations 3.1, 3.2 | Calendar, Drills | Loại sự kiện, quyền tạo, huỷ có lý do, ngày lễ tự tạo, nhập / xuất, hiển thị cho phụ huynh, diễn tập 3 tháng. |
| BBA-491 | Notification rules | Giờ hoạt động hiện tại Mon–Fri 07:00–19:00. |

# 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| Nhân viên tuyển sinh (CS / Enrolment), Principal / Centre Director | Centre được phân quyền. | Xem lịch, lọc, mở chi tiết, đặt lịch từ Slot theo quyền Book Visit. |
| Centre Director, Centre Admin | Centre của mình. | Tạo mọi loại sự kiện, kể cả Centre closure; sửa, huỷ, nhập, xuất sự kiện. |
| Teacher | Lớp của mình. | Xem lịch; tạo Event, Learning journey, Other cho lớp của mình (BR-OPS-035). |
| HQ Admin | Toàn hệ thống. | Quản lý danh sách ngày nghỉ lễ theo country; mọi quyền trên lịch. |
| Hệ thống | Lịch, Slot, sự kiện. | Tự tạo ngày nghỉ lễ, sinh nhật, lượt tham quan trên lịch; áp loại trừ Slot; gửi thông báo. |

# 5. Tổng quan và phân rã tính năng

| **Module** | **Tính năng** | **Mô tả** | **User Story** |
|---|---|---|---|
| **Visit calendar** | Xem lịch theo Day / Week / Month / Agenda | Hiển thị các loại mục theo màu, điều hướng ngày, khung hoạt động. | US-001 · BBA-156 |
| **Visit calendar** | Mở chi tiết và đặt lịch từ lịch | Mở Visit, Open Day, Trial, sự kiện; mở đặt lịch từ Slot. | US-002 · BBA-156 |
| **Visit calendar** | Quản lý ngày nghỉ lễ và sự kiện | Thêm, xem, sửa, huỷ; nhập Excel; xuất; hiển thị cho phụ huynh. | US-003 · BBA-156 |
| **Visit calendar** | Lọc lịch | Lọc theo centre, host, loại. | US-004 · BBA-157 |

# 6. Yêu cầu chức năng theo User Story

## 6.1 BBA-156: US-001 - Xem lịch theo Day, Week, Month và Agenda

### User Story

Là nhân viên tuyển sinh, tôi muốn xem lịch theo ngày, tuần, tháng hoặc danh sách với các loại mục phân biệt theo màu, để biết khung giờ nào còn trống và hôm nay có những gì.

### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Hệ thống phải hiển thị lịch theo bốn chế độ: Day, Week, Month, Agenda. |
| FR-002 | Hệ thống phải hiển thị trên lịch: Visit đã đặt, Slot còn trống, Open Day, Trial, sự kiện của centre và ngày nghỉ lễ, phân biệt theo màu loại. |
| FR-003 | Hệ thống phải cho điều hướng Today, Prev, Next theo chế độ đang xem. |
| FR-004 | Hệ thống phải thể hiện khung hoạt động của centre và các vùng không đặt được. |

### Functional Flow - Main (Luồng chính)

1\. Người dùng mở Visit calendar. Hệ thống mở chế độ mặc định ở ngày hiện tại cho các centre trong phạm vi người dùng (FR-001, BR-001).

2\. Hệ thống tải các mục trong khoảng đang xem: Visit (ngày giờ, centre, host, trạng thái), Slot còn trống, Open Day, Trial, sự kiện, ngày nghỉ lễ (FR-002, BR-002, BR-003).

3\. Hệ thống tô màu theo loại mục và đánh dấu vùng ngoài khung hoạt động, vùng nghỉ lễ / sự kiện loại trừ Slot (FR-002, FR-004, BR-004, BR-005).

4\. Người dùng đổi chế độ Day / Week / Month / Agenda hoặc chọn Today / Prev / Next. Hệ thống tải lại khoảng ngày tương ứng (FR-001, FR-003).

### Functional Flow - Alternative (Luồng thay thế)

1\. Agenda. Người dùng chọn Agenda. Hệ thống liệt kê các mục theo ngày, theo giờ bắt đầu tăng dần (FR-001).

### Functional Flow - Exceptions (Luồng ngoại lệ)

1\. Không có mục nào trong khoảng đang xem. Hệ thống hiển thị lịch trống và thông báo không có lịch (VAL-001).

### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-001 | Lịch chỉ hiển thị dữ liệu của centre trong phạm vi người dùng. |
| BR-002 | Slot chỉ hiển thị là còn trống khi Slot đang active, hợp lệ, không bị loại trừ và còn sức chứa (SRS CRM 4.1). Slot Pending approve hoặc Canceled không nhận đặt lịch (BBA-65). |
| BR-003 | Open Day hiển thị như một sự kiện; mỗi người tham dự có kết quả riêng, không coi là một Visit chung (SRS CRM 4.1, BR-CRM-033). Trial hiển thị tách khỏi Visit thường và giữ liên kết Trial; SRS CRM xếp Trial session vào Phase 2 (OQ-03). |
| BR-004 | Mỗi loại mục có một màu: Visit, Trial, Open Day, sự kiện, ngày nghỉ lễ (Plane BBA-156). Trial dùng cùng quy ước màu trạng thái với Visit. Bảng màu cụ thể theo OQ-02. |
| BR-005 | Ngày nghỉ lễ áp theo country; sự kiện áp theo một hoặc nhiều centre (SRS CRM). Ngày nghỉ lễ loại trừ Slot khi Visit Slot Schedule bật Exclude public holidays (BBA-63). Lịch thể hiện vùng ngoài khung hoạt động và vùng bị loại trừ là không đặt được. |

### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | Không có mục nào trong khoảng ngày và bộ lọc đang xem. | Hiển thị lịch trống với thông báo "Không có lịch trong khoảng thời gian này." |

### UI References (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-156: UI-US-001-01 - Visit calendar (Day / Week / Month / Agenda) | Prototype: Visit Calendar (SRS CRM 4.1); prototype operations/calendar (SRS Daily Operations 3.1) |

### UI Components / Field Specification (Thành phần giao diện)

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Chế độ xem | Nhóm nút | — | Theo OQ-04 | FR-001 | Day, Week, Month, Agenda. |
| Today / Prev / Next | Nút | — | Today = ngày hiện tại | FR-003 | Chuyển khoảng ngày theo chế độ đang xem. |
| Mục Visit | Thẻ trên lịch | — | — | BR-001 | Giờ, centre, host, trạng thái. Chọn để mở chi tiết (US-002). |
| Slot còn trống | Ô trên lịch | — | — | BR-002 | Chọn để mở đặt lịch (US-002). |
| Open Day / Trial / Sự kiện / Ngày nghỉ lễ | Thẻ trên lịch | — | — | BR-003, BR-004 | Màu theo loại. |
| Vùng không đặt được | Nền mờ | — | — | BR-005 | Ngoài khung hoạt động, ngày nghỉ lễ, sự kiện loại trừ. |

### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-001 | Đọc Visit (ngày giờ, centre, host, loại, trạng thái, Enquiry liên kết), Slot (ngày giờ, centre, loại visit, host, trạng thái, sức chứa), Open Day, Trial session, sự kiện (loại, tiêu đề, thời gian, centre, lớp, đối tượng), ngày nghỉ lễ theo country, khung hoạt động của centre. |

### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-001 | Centre A có Visit, Slot còn trống, Open Day và ngày nghỉ lễ trong tuần. Người dùng có quyền centre A. | Mở lịch chế độ Week. | Lịch hiển thị đủ các mục trong tuần với màu theo loại. | FR-001, FR-002, BR-001, BR-004, DATA-001 |
| AC-002 | Slot đã Booked, Slot Canceled và Slot còn chỗ cùng ngày. | Xem lịch ngày đó. | Chỉ Slot còn chỗ hiển thị là còn trống. | BR-002 |
| AC-003 | Visit Slot Schedule bật Exclude public holidays và có ngày nghỉ lễ thứ Hai. | Xem tuần có ngày nghỉ lễ. | Ngày thứ Hai không có Slot còn trống và được đánh dấu không đặt được. | FR-004, BR-005 |
| AC-004 | Đang xem Month tháng 12. | Chọn Next, rồi Today. | Lịch chuyển sang tháng 1, rồi về tháng chứa ngày hiện tại. | FR-003 |
| AC-005 | Tuần đang xem không có mục nào. | Mở lịch. | Lịch trống và hiển thị thông báo không có lịch. | VAL-001 |
| AC-006 | Có Open Day 3 người tham dự. | Xem lịch ngày Open Day. | Open Day hiển thị là một sự kiện, không hiển thị như một Visit. | BR-003 |

## 6.2 BBA-156: US-002 - Mở chi tiết và đặt lịch từ lịch

### User Story

Là nhân viên tuyển sinh, tôi muốn chọn một mục trên lịch để mở chi tiết, hoặc chọn một Slot còn trống để đặt lịch, để xử lý ngay trên lịch.

### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-005 | Hệ thống phải mở Visit Detail khi người dùng chọn một Visit trên lịch. |
| FR-006 | Hệ thống phải mở màn quản lý người tham dự khi chọn Open Day, mở session khi chọn Trial, mở chi tiết khi chọn sự kiện. |
| FR-007 | Hệ thống phải mở Book Visit với Slot đã chọn khi người dùng chọn Slot còn trống. |

### Functional Flow - Main (Luồng chính)

1\. Người dùng chọn một Visit trên lịch. Hệ thống mở Visit Detail; từ đó người dùng ghi kết quả hoặc dời lịch theo FRS-S6-02 (FR-005).

2\. Người dùng chọn một Slot còn trống. Hệ thống mở Book Visit với centre, ngày giờ, loại visit và host lấy từ Slot (FR-007, BR-006, BR-007).

### Functional Flow - Alternative (Luồng thay thế)

1\. Chọn Open Day. Hệ thống mở màn quản lý người tham dự (FR-006, BR-003).

2\. Chọn Trial. Hệ thống mở session đó với ngày giờ, lớp, host và Enquiry (FR-006).

3\. Chọn sự kiện hoặc ngày nghỉ lễ. Hệ thống mở chi tiết sự kiện theo US-003 (FR-006).

### Functional Flow - Exceptions (Luồng ngoại lệ)

1\. Slot không còn trống khi mở. Hệ thống báo Slot đã hết chỗ hoặc không còn nhận đặt lịch và tải lại lịch (VAL-002).

### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-006 | Visit mới thừa hưởng host của Slot; người đặt đổi hoặc thêm host được (BR-CRM-025). |
| BR-007 | Khi đặt từ lịch, ô chọn phụ huynh hiển thị số Lead và Enquiry liên kết. Một Visit gia đình liên kết nhiều Enquiry chỉ khi tất cả thuộc cùng centre (BR-CRM-035). |

### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-002 | Slot đã Booked, hết sức chứa, Pending approve hoặc Canceled tại thời điểm người dùng chọn. | Không mở Book Visit. Hiển thị "Khung giờ này không còn nhận đặt lịch." và tải lại lịch. |

### UI References (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-156: UI-US-002-01 - Mở Visit Detail / Book Visit từ lịch | Prototype: Visit Calendar, Visit Booking, Visit Detail (SRS CRM 4.1–4.3) |

### UI Components / Field Specification (Thành phần giao diện)

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Visit trên lịch | Thẻ, chọn được | — | — | FR-005 | Mở Visit Detail. |
| Slot còn trống | Ô, chọn được | — | — | FR-007, VAL-002 | Mở Book Visit với Slot đã chọn. |
| Open Day / Trial / Sự kiện | Thẻ, chọn được | — | — | FR-006 | Mở màn tương ứng. |

### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-002 | Truyền sang Book Visit: Slot ID, centre, ngày giờ, loại visit, host. Truyền sang Visit Detail: Visit ID. |

### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-007 | Lịch có Visit của Enquiry E1. | Chọn Visit. | Visit Detail của Visit đó mở ra. | FR-005, DATA-002 |
| AC-008 | Slot 10:00 centre A, host H còn chỗ. | Chọn Slot. | Book Visit mở với centre A, 10:00, loại visit của Slot và host H. | FR-007, BR-006, DATA-002 |
| AC-009 | Phụ huynh có hai Enquiry cùng centre A. | Đặt Visit gia đình từ Slot của centre A. | Hai Enquiry chọn được cho cùng một Visit; ô phụ huynh hiển thị số Lead và Enquiry liên kết. | BR-007 |
| AC-010 | Slot vừa được người khác đặt hết chỗ. | Chọn Slot đó. | Book Visit không mở; hiển thị "Khung giờ này không còn nhận đặt lịch." và lịch tải lại. | VAL-002 |
| AC-011 | Lịch có Open Day và Trial. | Chọn từng mục. | Open Day mở màn quản lý người tham dự; Trial mở session với ngày giờ, lớp, host, Enquiry. | FR-006 |

## 6.3 BBA-156: US-003 - Quản lý ngày nghỉ lễ và sự kiện của centre

### User Story

Là Centre Director, tôi muốn thêm, xem, sửa và huỷ ngày nghỉ, sự kiện, diễn tập phòng cháy, đào tạo nhân viên và hoạt động Learning Journey trên lịch, để nhân viên và phụ huynh nắm lịch centre và khung giờ tham quan không rơi vào ngày centre bận.

### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-008 | Hệ thống phải cho tạo sự kiện với loại, tiêu đề, ngày giờ, centre, lớp, đối tượng và mô tả. |
| FR-009 | Hệ thống phải cho sửa mọi trường của sự kiện tới ngày diễn ra, và huỷ sự kiện có lý do. |
| FR-010 | Hệ thống phải tự tạo ngày nghỉ lễ từ danh sách HQ Admin đặt theo country. |
| FR-011 | Hệ thống phải cho tải mẫu Excel, nhập sự kiện có báo lỗi từng dòng, và xuất sự kiện trong kỳ đang lọc. |
| FR-012 | Hệ thống phải hiển thị sự kiện có đối tượng phụ huynh trong Parents App và thông báo phụ huynh khi sự kiện được đăng, sửa hoặc huỷ. |

### Functional Flow - Main (Luồng chính)

1\. Centre Director chọn thêm sự kiện trên lịch, chọn loại (Event, Centre closure, Fire drill, PTC, Learning journey, Other), nhập tiêu đề, ngày giờ, centre, lớp, đối tượng và mô tả (FR-008, BR-008, BR-009).

2\. Centre Director lưu. Hệ thống hiển thị sự kiện trên lịch; sự kiện có đối tượng phụ huynh hiển thị trong Parents App và phụ huynh trong đối tượng nhận thông báo (FR-012, BR-012).

3\. Centre Director mở sự kiện để xem hoặc sửa trước ngày diễn ra (FR-009, BR-010).

### Functional Flow - Alternative (Luồng thay thế)

1\. Huỷ sự kiện. Centre Director chọn huỷ, nhập lý do. Hệ thống chuyển sự kiện sang đã huỷ, giữ trên lịch sử và thông báo phụ huynh từng thấy sự kiện (FR-009, BR-010, BR-012).

2\. Diễn tập phòng cháy. Centre Director tạo sự kiện loại Fire drill; chỉ sửa ngày giờ. Sau ngày diễn tập, hệ thống gợi ý lần kế tiếp sau khoảng cài đặt (mặc định 3 tháng). Centre quá khoảng cài đặt không có diễn tập bị gắn cờ và Centre Director nhận thông báo (BR-011).

3\. Nhập từ Excel. Người dùng tải mẫu, tải file lên, xem lỗi từng dòng, xác nhận để lưu các dòng hợp lệ (FR-011, VAL-004).

4\. Ngày nghỉ lễ. Hệ thống tự tạo ngày nghỉ lễ trên lịch từ danh sách HQ Admin đặt cho country của centre (FR-010, BR-008).

### Functional Flow - Exceptions (Luồng ngoại lệ)

1\. Thiếu trường bắt buộc hoặc người dùng không có quyền tạo loại đã chọn. Hệ thống không lưu và báo lỗi (VAL-003).

### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-008 | Teacher tạo Event, Learning journey, Other cho lớp của mình. Centre Director và Centre Admin tạo mọi loại cho centre của mình. HQ Admin quản lý ngày nghỉ lễ (BR-OPS-035). Chỉ Centre Director, Centre Admin và HQ Admin tạo Centre closure (BR-OPS-036). |
| BR-009 | Sinh nhật, ngày nghỉ lễ và lượt tham quan được tạo tự động, không nhập tay (BR-OPS-037). Mỗi sự kiện chọn đối tượng trước khi lưu: chỉ nhân viên, hoặc nhân viên và phụ huynh. Đào tạo nhân viên không có loại riêng trong SRS (OQ-01). |
| BR-010 | Sửa được mọi trường tới ngày diễn ra; Fire drill chỉ sửa ngày giờ. Sự kiện không bị xoá; "xoá" thực hiện bằng huỷ có lý do (SRS Daily Operations 3.1, 3.2). |
| BR-011 | Fire drill là sự kiện loại Fire drill. Khoảng diễn tập là cài đặt, mặc định 3 tháng; centre quá khoảng bị gắn cờ và Centre Director được thông báo (BR-OPS-039). |
| BR-012 | Sự kiện có đối tượng phụ huynh hiển thị trong Parents App. Phụ huynh trong đối tượng nhận thông báo in-app khi sự kiện hoặc ngày đóng cửa được đăng, sửa, huỷ. Sự kiện sinh nhật và sự kiện có đồ ăn hiển thị dị ứng của trẻ trong lớp (BR-OPS-038). |

### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-003 | Thiếu loại, tiêu đề, ngày giờ, centre hoặc đối tượng; ngày kết thúc trước ngày bắt đầu; người dùng không có quyền với loại hoặc lớp đã chọn; huỷ mà không có lý do. | Không lưu. Hiển thị lỗi dưới trường cần sửa. |
| VAL-004 | Dòng trong file nhập thiếu trường bắt buộc hoặc sai giá trị. | Liệt kê lỗi theo dòng; chỉ lưu sau khi người dùng xác nhận. |

### UI References (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-156: UI-US-003-01 - Tạo / sửa / huỷ sự kiện | Prototype operations/calendar (SRS Daily Operations 3.1) |
| BBA-156: UI-US-003-02 - Nhập sự kiện từ Excel | Mẫu Excel nhập sự kiện (SRS Daily Operations 6) |

### UI Components / Field Specification (Thành phần giao diện)

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Loại | Chọn một | Có | — | BR-008, VAL-003 | Event, Centre closure, Fire drill, PTC, Learning journey, Other; chỉ hiện loại người dùng được tạo. |
| Tiêu đề | Văn bản | Có | Trống | VAL-003 | — |
| Ngày giờ | Ngày, giờ bắt đầu / kết thúc | Có | — | VAL-003 | — |
| Centre | Chọn | Có | Centre đang xem | VAL-003 | Centre trong phạm vi người dùng. |
| Lớp | Chọn nhiều | Không | — | BR-008 | Teacher chỉ chọn lớp của mình. |
| Đối tượng | Chọn một | Có | — | BR-009, VAL-003 | Chỉ nhân viên / Nhân viên và phụ huynh. |
| Mô tả | Văn bản nhiều dòng | Không | Trống | — | — |
| Huỷ sự kiện | Nút + lý do | Lý do bắt buộc | — | VAL-003 | Huỷ và thông báo phụ huynh từng thấy sự kiện. |
| Tải mẫu / Nhập / Xuất | Nút | — | — | VAL-004 | Mẫu Excel; nhập có báo lỗi từng dòng; xuất sự kiện trong kỳ đang lọc. |

### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-003 | Lưu sự kiện: loại, tiêu đề, ngày giờ, centre, lớp, đối tượng, mô tả, trạng thái, lý do huỷ, người tạo / sửa / huỷ và thời điểm. Lưu ngày diễn tập gần nhất và kế tiếp theo centre. |

### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-012 | Centre Director centre A. | Tạo Event ngày 20/1 cho lớp K1, đối tượng Nhân viên và phụ huynh. | Sự kiện hiển thị trên lịch và trong Parents App của phụ huynh lớp K1; phụ huynh K1 nhận thông báo. | FR-008, FR-012, BR-008, BR-012, DATA-003 |
| AC-013 | Teacher lớp K1. | Tạo Centre closure. | Loại Centre closure không có trong danh sách chọn của Teacher. | BR-008, VAL-003 |
| AC-014 | Sự kiện ngày 20/1 có đối tượng phụ huynh. | Huỷ không nhập lý do, rồi huỷ có lý do. | Lần đầu không lưu và báo thiếu lý do; lần sau sự kiện chuyển đã huỷ, phụ huynh nhận thông báo. | FR-009, BR-010, VAL-003 |
| AC-015 | Sự kiện ngày 20/1 đã qua. | Mở sự kiện để sửa tiêu đề. | Không sửa được tiêu đề. | FR-009, BR-010 |
| AC-016 | Fire drill ngày 05/1 đã qua; chu kỳ diễn tập cài đặt 3 tháng. | Ngày 06/1 mở lịch. | Hệ thống gợi ý Fire drill kế tiếp ngày 05/4. Quá 05/4 chưa có diễn tập thì centre bị gắn cờ và Centre Director nhận thông báo. | BR-011 |
| AC-017 | HQ Admin có ngày nghỉ lễ 01/1 cho Singapore. | Mở lịch centre Singapore tháng 1. | Ngày 01/1 hiển thị ngày nghỉ lễ, không ai nhập tay. | FR-010, BR-009 |
| AC-018 | File nhập có 1 dòng thiếu ngày. | Tải file lên. | Dòng lỗi được liệt kê; không lưu dòng nào tới khi người dùng xác nhận. | FR-011, VAL-004 |
| AC-019 | Sự kiện sinh nhật lớp K1 có trẻ dị ứng sữa. | Mở sự kiện. | Sự kiện hiển thị dị ứng của trẻ trong lớp. | BR-012 |

## 6.4 BBA-157: US-004 - Lọc lịch theo centre, host và loại

### User Story

Là nhân viên tuyển sinh, tôi muốn lọc lịch theo centre, người phụ trách và loại, để chỉ thấy những mục tôi cần xử lý.

### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-013 | Hệ thống phải lọc lịch theo centre được phân quyền, host và loại (tour, tour + trial, trial, open day, event, holiday). |
| FR-014 | Hệ thống phải giữ nguyên dữ liệu đặt lịch khi lọc và áp bộ lọc cho mọi chế độ xem. |

### Functional Flow - Main (Luồng chính)

1\. Người dùng chọn centre, host và loại trong bộ lọc (FR-013, BR-013).

2\. Hệ thống tải lại lịch chỉ với các mục khớp bộ lọc, giữ chế độ xem và khoảng ngày (FR-014).

### Functional Flow - Alternative (Luồng thay thế)

1\. Xoá bộ lọc. Người dùng xoá bộ lọc; hệ thống hiển thị mọi mục trong phạm vi (FR-013).

### Functional Flow - Exceptions (Luồng ngoại lệ)

1\. Không có mục khớp bộ lọc. Hệ thống hiển thị lịch trống theo VAL-001.

### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-013 | Danh sách centre chỉ gồm centre trong phạm vi người dùng. Host là nhân viên tuyển sinh hoặc principal được gán host trên Slot / Visit. Loại gồm tour, tour + trial, trial, open day, event, holiday (Plane BBA-157). Lọc không thay đổi dữ liệu đặt lịch (SRS CRM 4.1). |

### Validation Rules (Quy tắc kiểm tra)

Không có.

### UI References (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-157: UI-US-004-01 - Bộ lọc lịch | UI/UX làm chung prototype BBA-156 (kế hoạch S6). |

### UI Components / Field Specification (Thành phần giao diện)

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Centre | Chọn nhiều | Không | Mọi centre trong phạm vi | BR-013 | Chỉ centre được phân quyền. |
| Host | Chọn nhiều | Không | Tất cả | BR-013 | Nhân viên tuyển sinh / principal làm host. |
| Loại | Chọn nhiều | Không | Tất cả | BR-013 | Tour, Tour + trial, Trial, Open day, Event, Holiday. |
| Xoá bộ lọc | Nút | — | — | FR-013 | Trả về mọi mục trong phạm vi. |

### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-004 | Đọc danh sách centre trong phạm vi, host trên Slot / Visit, loại của từng mục lịch. Bộ lọc không ghi dữ liệu. |

### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-020 | Lịch centre A có Visit của host H1 và H2. | Lọc Host = H1. | Lịch chỉ hiển thị Visit và Slot của H1. | FR-013, BR-013, DATA-004 |
| AC-021 | Lịch có Tour, Trial, Open day, Event, Holiday. | Lọc Loại = Event, Holiday. | Lịch chỉ hiển thị Event và Holiday; chế độ xem và tuần đang xem giữ nguyên. | FR-013, FR-014 |
| AC-022 | Người dùng chỉ có quyền centre A. | Mở bộ lọc Centre. | Chỉ centre A có trong danh sách. | BR-013 |

# 7. Câu hỏi mở

| Mã câu hỏi | Cần quyết định |
|---|---|
| OQ-01 | Đào tạo nhân viên dùng loại nào? SRS Daily Operations chỉ có Event, Centre closure, Fire drill, PTC, Learning journey, Other. Hiện tài liệu xếp vào Other với đối tượng chỉ nhân viên, chờ BBA xác nhận hay thêm loại riêng. |
| OQ-02 | Bảng màu theo loại mục và theo trạng thái Visit. Nguồn hiện có chỉ nêu phân biệt màu theo loại (Plane) và Trial dùng màu trạng thái như Visit. |
| OQ-03 | Trial session trên lịch: SRS CRM xếp Phase 2, Plane BBA-156 liệt kê Trial trong Phase 1. Trial có hiển thị trên lịch Phase 1 không (Singapore không có luồng Trial trước ghi danh, BR-CRM-034)? |
| OQ-04 | Chế độ xem mặc định khi mở lịch (Day, Week hay Month) và khung hoạt động lấy từ đâu (giờ hoạt động centre, BBA-491: Mon–Fri 07:00–19:00). |
| OQ-05 | Sự kiện centre (Centre closure, Event) có loại trừ Slot tham quan không? BBA-63 v0.2 đã bỏ tuỳ chọn Exclude Event; BR-CRM-026 vẫn ghi ngày nghỉ lễ và sự kiện centre loại trừ Slot. |

# 8. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRS này |
|---|---|
| Slot | Khung giờ tham quan sinh từ Visit Slot Schedule (BBA-63). |
| Host | Người phụ trách lượt tham quan, gán trên Slot và Visit. |
| Open Day | Ngày hội tham quan của centre; mỗi người tham dự có kết quả riêng. |
| Agenda | Chế độ xem dạng danh sách theo ngày. |
| Centre closure | Ngày đóng cửa trên lịch, khác với đóng centre vĩnh viễn (SRS Administration). |
| Khung hoạt động | Khoảng giờ centre nhận lịch; ngoài khoảng này không đặt được. |

# 9. Phụ lục

## 9.1 Loại mục trên lịch

| Loại | Nguồn | Tạo bởi |
|---|---|---|
| Visit (tour, tour + trial) | Đặt lịch tham quan (BBA-158) | Người có quyền Book Visit |
| Trial | Trial session (Phase 2 theo SRS CRM, OQ-03) | Từ Enquiry |
| Open Day | BBA-253 | Người có quyền |
| Event, PTC, Learning journey, Other | US-003 | Teacher (lớp mình), Centre Director, Centre Admin |
| Centre closure | US-003 | Centre Director, Centre Admin, HQ Admin |
| Fire drill | US-003 | Centre Director |
| Public holiday | Danh sách HQ Admin theo country | Tự tạo |
| Birthday | Ngày sinh của trẻ | Tự tạo |
