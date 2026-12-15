**[FRS-S6-06] Lịch và quản lý sự kiện**

Dự án: Busy Bees Asia CRM / SMS     Module: Visits, Open Days & Trials › Visit calendar
Tính năng: BBA-156 · 2.4.1.01 Calendar views (Day/Week/Month/Agenda); BBA-157 · 2.4.1.02 Calendar filters (centre, host, type)

Mã tài liệu: FRS-S6-06_BBA-156_BBA-157
Phiên bản: 0.1     Trạng thái: Chờ xác nhận     Ngày: 14/12/2026

Người soạn: Business Analysis     Người duyệt: Hai Nguyen     Xác nhận: BBA

# 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 14/12/2026 | Business Analysis | Tạo tài liệu. | Chờ xác nhận |
| 0.1 | ==15/12/2026== | ==Business Analysis== | ==Sửa theo góp ý: thêm loại Staff training trên lịch; FR-015, FR-016, FR-018 chỉ mô tả tính năng, quy tắc chuyển sang BR-015, BR-016, BR-018. Bỏ: FR-010, FR-012, FR-017, BR-012, AC-017, AC-019, loại Centre closure, trường Lớp, nội dung Parents App và thông báo di động.== | ==Chờ xác nhận== |

# 2. Mục tiêu và bối cảnh

Nhân viên tuyển sinh và nhân viên tại centre dùng chung một lịch để xem lượt tham quan, Open Day, Trial, sự kiện và ngày nghỉ lễ (BBA-156). Người dùng có thể lọc theo centre, người phụ trách (host) và loại mục (BBA-157). ==Các sự kiện như Staff training và Learning Journey có thể ảnh hưởng đến khung giờ tham quan.== Người dùng có thể thêm, xem, sửa và hủy các sự kiện này ngay trên lịch. Khi tạo sự kiện, hệ thống cho biết các Slot tham quan cùng ngày bị ảnh hưởng để người tạo chọn giữ hoặc hủy. Ngày nghỉ lễ được lấy từ danh mục Holiday theo Country, Brand, Centre, mô tả trong tài liệu riêng.

Lịch hiển thị các khung giờ tham quan (Slot) do Visit Slot Schedule tạo (BBA-63) và áp dụng quy tắc hủy Slot (BBA-65). Quy trình đặt, sửa và hủy lượt tham quan được mô tả trong FRS-S6-02 (BBA-158 và các yêu cầu liên quan).

# 3. Phạm vi

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Xem Visit, Slot còn trống, Open Day, Trial, sự kiện và ngày nghỉ lễ theo bốn chế độ Day, Week, Month và Agenda. Lịch phân biệt các loại mục bằng màu, hỗ trợ điều hướng bằng Today, Prev và Next, đồng thời hiển thị khung hoạt động và các khoảng thời gian không thể đặt lịch (BBA-156). ==Thêm, xem, sửa và hủy sự kiện của centre ngay trên lịch, bao gồm Staff training.== Kiểm tra các Slot tham quan bị ảnh hưởng khi tạo sự kiện. Hiển thị ngày nghỉ lễ từ danh mục Holiday. Xuất sự kiện theo khoảng thời gian (BBA-156). Lọc lịch theo centre, host và loại (BBA-157). | Đặt, sửa, huỷ, dời lượt tham quan và ghi kết quả (BBA-158, BBA-160, BBA-161, BBA-162, BBA-164, BBA-165, BBA-168). Khả dụng và sức chứa Slot (BBA-159). Cấu hình Visit Slot Schedule và huỷ Slot (BBA-63, BBA-65). Tạo Open Day. Side panel Not confirmed / Needs reschedule / Waiting to book (2.4.1.03, Phase 2). Danh mục Holiday theo Country, Brand, Centre (tài liệu riêng). Fire drill (chưa thuộc phase này). ==Nhập sự kiện từ Excel. Parents App và các thông báo trên ứng dụng di động (phạm vi tài liệu này là web).== |

## Các item liên quan

| Mã item / Tính năng | Tên yêu cầu | Liên quan tới BBA-156 / BBA-157 |
|---|---|---|
| BBA-63 · 2.8.2.01 | Slot schedules (Visit slot setting) – CRUD | Visit Slot Schedule xác định loại lượt tham quan, ngày lặp, khung giờ, host, ngày hiệu lực và tùy chọn Exclude public holidays theo centre. Hệ thống dùng cấu hình này để tạo các Slot hiển thị trên lịch. |
| BBA-65 · 2.8.2.03 | Cancel a generated slot | Người dùng không thể đặt lịch vào Slot có trạng thái Pending approve hoặc Canceled. |

# 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| Nhân viên tuyển sinh (CS / Enrolment), Principal / Centre Director | Centre được phân quyền. | Xem lịch, lọc lịch. |
| Centre Director, Centre Admin | Centre của mình. | ==Tạo mọi loại sự kiện, kể cả Staff training; sửa, hủy và xuất sự kiện.== |
| Teacher | ==Centre của mình.== | ==Xem lịch; tạo Event, Learning journey, Other (BR-OPS-035).== |
| HQ Admin | Toàn hệ thống. | ==Có mọi quyền trên lịch.== |
| Hệ thống | Lịch, Slot, sự kiện. | ==Tự động hiển thị ngày nghỉ lễ từ danh mục Holiday, sinh nhật và lượt tham quan trên lịch, loại trừ Slot theo quy tắc, kiểm tra Slot bị ảnh hưởng khi tạo sự kiện và gửi thông báo cho người tạo Slot visit và người tạo sự kiện.== |

# 5. Tổng quan và phân rã tính năng

| **Module** | **Tính năng** | **Mô tả** | **User Story** |
|---|---|---|---|
| **Visit calendar** | Xem lịch theo Day / Week / Month / Agenda | Dùng màu để phân biệt các loại mục, cho phép chuyển khoảng ngày và hiển thị khung hoạt động của centre. | US-001 · BBA-156 |
| **Visit calendar** | Quản lý sự kiện | ==Thêm, xem, sửa và hủy sự kiện. Kiểm tra Slot bị ảnh hưởng, khôi phục Slot và xuất dữ liệu.== | US-002 · BBA-156 |
| **Visit calendar** | Lọc lịch | Lọc theo centre, host, loại. | US-003 · BBA-157 |

# 6. Yêu cầu chức năng theo User Story

## 6.1 BBA-156: US-001 - Xem lịch theo Day, Week, Month và Agenda

### User Story

Là nhân viên tuyển sinh, tôi muốn xem lịch theo ngày, tuần, tháng hoặc danh sách và phân biệt các loại mục bằng màu để nhanh chóng biết khung giờ nào còn trống và có lịch gì trong ngày.

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Hệ thống phải hiển thị lịch theo bốn chế độ: Day, Week, Month, Agenda. |
| FR-002 | ==Hệ thống phải hiển thị Visit đã đặt, Slot còn trống, Open Day, Trial, sự kiện của centre, Staff training và ngày nghỉ lễ. Các loại mục được phân biệt bằng màu.== |
| FR-003 | Người dùng phải có thể dùng Today, Prev và Next để điều hướng theo chế độ xem hiện tại. |
| FR-004 | Hệ thống phải hiển thị khung hoạt động của centre và đánh dấu các khoảng thời gian không thể đặt lịch. |

### Functional Flow - Main

1\. Người dùng mở Visit calendar. Hệ thống mở chế độ mặc định ở ngày hiện tại cho các centre trong phạm vi người dùng (FR-001, BR-001).

2\. ==Hệ thống tải các mục trong khoảng đang xem: Visit (ngày giờ, centre, host, trạng thái), Slot còn trống, Open Day, Trial, sự kiện, Staff training, ngày nghỉ lễ (FR-002, BR-002).==

3\. Hệ thống dùng màu để phân biệt các loại mục. Lịch đánh dấu thời gian ngoài khung hoạt động và các khoảng thời gian bị loại trừ do ngày nghỉ lễ hoặc sự kiện (FR-002, FR-004, BR-004, BR-005, BR-014).

4\. Người dùng đổi chế độ Day / Week / Month / Agenda hoặc chọn Today / Prev / Next. Hệ thống tải lại khoảng ngày tương ứng (FR-001, FR-003).

### Functional Flow - Alternative

1\. Khi người dùng chọn Agenda, hệ thống nhóm các mục theo ngày và sắp xếp các mục trong mỗi ngày theo giờ bắt đầu, từ sớm đến muộn (FR-001).

### Functional Flow - Exceptions

1\. Không có mục nào trong khoảng đang xem. Hệ thống hiển thị lịch trống và thông báo không có lịch (VAL-001).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-001 | Lịch chỉ hiển thị dữ liệu của centre trong phạm vi người dùng. |
| BR-002 | Lịch chỉ hiển thị một Slot là còn trống khi Slot đang hoạt động, hợp lệ, còn chỗ và không bị loại trừ. Slot ở trạng thái Pending approve hoặc Canceled không hiển thị trên lịch (BBA-65). |
| BR-004 | ==Mỗi loại mục có một màu: Visit, Trial, Open Day, sự kiện, Staff training, ngày nghỉ lễ (Plane BBA-156).== Trial dùng cùng quy ước màu trạng thái với Visit. |
| BR-005 | Ngày nghỉ lễ lấy từ danh mục Holiday theo Country, Brand, Centre (tài liệu riêng). Sự kiện áp dụng cho một hoặc nhiều centre. Nếu Visit Slot Schedule bật Exclude public holidays, hệ thống loại trừ các Slot rơi vào ngày nghỉ lễ (BBA-63). |
| BR-014 | Lịch đánh dấu thời gian ngoài khung hoạt động của centre và thời gian bị loại trừ do ngày nghỉ lễ theo BR-005 là các khoảng không thể đặt lịch (Plane BBA-156). |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | Không có mục nào trong khoảng ngày và bộ lọc đang xem. | Hiển thị lịch trống với thông báo "Không có lịch trong khoảng thời gian này." |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-156: UI-US-001-01 - Visit calendar (Day / Week / Month / Agenda) | Prototype: Visit Calendar (SRS CRM 4.1); prototype operations/calendar (SRS Daily Operations 3.1) |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Chế độ xem | Nhóm nút | — | — | FR-001 | Day, Week, Month, Agenda. |
| Today / Prev / Next | Nút | — | Today = ngày hiện tại | FR-003 | Chuyển khoảng ngày theo chế độ đang xem. |
| Mục Visit | Thẻ trên lịch | — | — | BR-001 | Giờ, centre, host, trạng thái. |
| Slot còn trống | Ô trên lịch | — | — | BR-002 | Chỉ hiển thị Slot còn trống theo BR-002. |
| ==Open Day / Trial / Sự kiện / Staff training / Ngày nghỉ lễ== | Thẻ trên lịch | — | — | BR-004 | Màu theo loại. |
| Vùng không đặt được | Nền mờ | — | — | BR-014 | Ngoài khung hoạt động, ngày nghỉ lễ bị loại trừ. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-001 | Đọc Visit (ngày giờ, centre, host, loại, trạng thái, Enquiry liên kết), Slot (ngày giờ, centre, loại visit, host, trạng thái, sức chứa), Open Day, Trial session, ==sự kiện (loại, tiêu đề, thời gian, brand, centre, đối tượng)==, ngày nghỉ lễ từ danh mục Holiday, khung hoạt động của centre. |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-001 | Centre A có Visit, Slot còn trống, Open Day và ngày nghỉ lễ trong tuần. Người dùng có quyền centre A. | Mở lịch chế độ Week. | Lịch hiển thị đủ các mục trong tuần với màu theo loại. | FR-001, FR-002, BR-001, BR-004, DATA-001 |
| AC-002 | Slot đã Booked, Slot Canceled và Slot còn chỗ cùng ngày. | Xem lịch ngày đó. | Chỉ Slot còn chỗ được hiển thị là còn trống. Slot Canceled không xuất hiện trên lịch. | BR-002 |
| AC-003 | Visit Slot Schedule bật Exclude public holidays và có ngày nghỉ lễ thứ Hai. | Xem tuần có ngày nghỉ lễ. | Ngày thứ Hai không có Slot còn trống và được đánh dấu không đặt được. | FR-004, BR-005, BR-014 |
| AC-004 | Đang xem Month tháng 12. | Chọn Next, rồi Today. | Lịch chuyển sang tháng 1, rồi về tháng chứa ngày hiện tại. | FR-003 |
| AC-005 | Tuần đang xem không có mục nào. | Mở lịch. | Lịch trống và hiển thị thông báo không có lịch. | VAL-001 |

## 6.2 BBA-156: US-002 - Quản lý sự kiện của centre

### User Story

==Là Centre Director, tôi muốn thêm, xem, sửa và hủy các sự kiện ngay trên lịch, bao gồm Staff training và Learning Journey. Nhờ đó, nhân viên theo dõi được lịch của centre, đồng thời tôi biết các Slot tham quan cùng ngày bị ảnh hưởng.==

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-008 | ==Hệ thống phải cho phép tạo sự kiện với các thông tin gồm loại, tiêu đề, ngày giờ, brand, centre, đối tượng và mô tả.== |
| FR-009 | ==Hệ thống phải cho phép xem, sửa và hủy sự kiện.== |
| FR-011 | Hệ thống phải cho phép xuất các sự kiện thuộc khoảng thời gian đang lọc. |
| FR-015 | ==Hệ thống phải hiển thị danh sách Slot bị ảnh hưởng khi người dùng tạo hoặc sửa ngày sự kiện.== |
| FR-016 | ==Hệ thống phải cho phép người dùng chọn giữ hoặc hủy các Slot bị ảnh hưởng khi lưu sự kiện.== |
| FR-018 | ==Hệ thống phải cho phép người dùng chọn và khôi phục các Slot đã bị hủy do sự kiện.== |

### Functional Flow - Main

1\. ==Centre Director chọn thêm sự kiện trên lịch, chọn loại (Event, PTC, Learning journey, Staff training, Other), nhập tiêu đề, ngày giờ, brand, centre, đối tượng và mô tả (FR-008, BR-008, BR-009).==

2\. Hệ thống kiểm tra các Slot visit của centre đã chọn trong ngày diễn ra sự kiện. Nếu có, hệ thống hiển thị danh sách Slot bị ảnh hưởng gồm ngày giờ, loại visit, host và trạng thái. Nếu không có, hệ thống không hiển thị danh sách (FR-015, BR-015).

3\. Centre Director lưu sự kiện. Nếu có Slot bị ảnh hưởng, hệ thống hiển thị thông báo "Bạn có muốn giữ các slot visit này lại không?" (FR-016, BR-016).

4\. ==Hệ thống lưu sự kiện và hiển thị sự kiện trên lịch (FR-008).==

5\. Centre Director mở sự kiện để xem hoặc sửa trước ngày diễn ra (FR-009, BR-010).

### Functional Flow - Alternative

1\. Centre Director chọn Không giữ Slot. Hệ thống hủy các Slot bị ảnh hưởng, lưu sự kiện và gửi thông báo cho người tạo Slot visit và người tạo sự kiện (FR-016, BR-016).

2\. Centre Director chọn Có giữ Slot. Hệ thống giữ nguyên các Slot và lưu sự kiện. Sự kiện và Slot visit cùng diễn ra trong ngày (FR-016, BR-016).

3\. ==Centre Director chọn hủy sự kiện và nhập lý do. Hệ thống chuyển trạng thái sang Đã hủy và lưu sự kiện trong lịch sử (FR-009, BR-010).==

4\. ==Centre Director chọn loại Staff training. Hệ thống tự đặt đối tượng là Chỉ nhân viên và không cho đổi (FR-008, BR-017).==

5\. Centre Director sửa ngày của sự kiện. Hệ thống kiểm tra lại Slot bị ảnh hưởng trong khoảng ngày mới và xử lý như bước 2, 3 của luồng chính (FR-015, FR-016, BR-015).

6\. Khôi phục Slot khi sửa ngày. Nếu sự kiện trước đó đã làm hủy Slot và các Slot này không còn nằm trong khoảng ngày mới, khi lưu hệ thống hiển thị danh sách Slot chờ khôi phục. Centre Director chọn Slot cần khôi phục; hệ thống chuyển các Slot đã chọn về Available và gửi thông báo cho người tạo Slot visit (FR-018, BR-018, BR-019).

7\. Khôi phục Slot khi hủy sự kiện. Khi Centre Director hủy sự kiện đã làm hủy Slot, ==hộp thoại hủy hiển thị danh sách Slot chờ khôi phục và xử lý như bước 6 (FR-018, BR-018, BR-019).==

### Functional Flow - Exceptions

1\. Thiếu trường bắt buộc hoặc người dùng không có quyền tạo loại đã chọn. Hệ thống không lưu và báo lỗi (VAL-003).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-008 | ==Loại sự kiện gồm Event, PTC, Learning journey, Staff training và Other. Teacher tạo được Event, Learning journey và Other. Centre Director và Centre Admin tạo được mọi loại sự kiện cho centre của mình (BR-OPS-035).== |
| BR-009 | ==Sinh nhật và lượt tham quan được hệ thống tự động hiển thị trên lịch, người dùng không nhập tay (BR-OPS-037).== Trước khi lưu sự kiện, người dùng phải chọn đối tượng gồm Chỉ nhân viên hoặc Nhân viên và phụ huynh. |
| BR-010 | ==Người dùng sửa được mọi trường của sự kiện tới ngày diễn ra. Hủy sự kiện bắt buộc nhập lý do.== Sự kiện không bị xóa; "xóa" được thực hiện bằng hủy có lý do (SRS Daily Operations 3.1). |
| BR-015 | Slot bị ảnh hưởng là Slot visit đang hiển thị trên lịch (BR-002) của centre có sự kiện, có ngày nằm trong khoảng ngày của sự kiện. Slot Pending approve hoặc Canceled không hiển thị trên lịch nên không được kiểm tra. Hệ thống kiểm tra khi người dùng tạo sự kiện thủ công và khi sửa ngày của sự kiện. ==Nếu không có Slot bị ảnh hưởng, hệ thống không hiển thị danh sách và không hỏi giữ Slot.== |
| BR-016 | ==Khi người dùng lưu sự kiện có Slot bị ảnh hưởng, hệ thống hiển thị thông báo "Bạn có muốn giữ các slot visit này lại không?" với hai lựa chọn Có / Không.== Nếu người dùng chọn Không, các Slot bị ảnh hưởng chuyển sang Canceled và hệ thống gửi thông báo cho người tạo Slot visit và người tạo sự kiện. Nếu người dùng chọn Có, các Slot giữ nguyên trạng thái và lịch hiển thị cả sự kiện lẫn Slot trong cùng ngày. |
| BR-017 | ==Staff training (đào tạo nội bộ) là loại sự kiện dành riêng cho nhân viên. Đối tượng luôn là Chỉ nhân viên và không đổi được. Teacher không tạo được loại này (BR-008).== |
| BR-018 | Slot chờ khôi phục là Slot đã chuyển Canceled do chính sự kiện này (không gồm Slot hủy thủ công theo BBA-65) và nay không còn nằm trong khoảng ngày của sự kiện. Slot chỉ được khôi phục khi: giờ của Slot chưa qua; Visit Slot Schedule sinh ra Slot vẫn Active; ngày của Slot không bị Holiday hoặc sự kiện khác loại trừ; không có Slot khác trùng giờ (BBA-63). Slot không đủ điều kiện vẫn hiển thị trong danh sách, bị khóa và kèm lý do. ==Danh sách Slot chờ khôi phục hiển thị khi người dùng lưu sự kiện đã sửa ngày hoặc khi hủy sự kiện; không có Slot chờ khôi phục thì không hiển thị.== |
| BR-019 | Khôi phục là chuyển Slot từ Canceled về Available, giữ nguyên mã Slot, ngày giờ, host và loại visit; không tạo Slot mới. Danh sách mặc định không chọn Slot nào; chỉ Slot người dùng chọn được khôi phục. Người tạo Slot visit nhận thông báo; lịch sử Slot ghi lần khôi phục và sự kiện liên quan. |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-003 | Thiếu loại, tiêu đề, ngày giờ, centre hoặc đối tượng. Ngày kết thúc trước ngày bắt đầu. ==Người dùng thiếu quyền với loại sự kiện được chọn.== Người dùng hủy sự kiện nhưng chưa nhập lý do. | Không lưu. Hiển thị lỗi dưới trường cần sửa. |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-156: UI-US-002-01 - Tạo / sửa / huỷ sự kiện | Prototype operations/calendar (SRS Daily Operations 3.1) |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Loại | Chọn một | Có | — | BR-008, VAL-003 | ==Event, PTC, Learning journey, Staff training, Other; chỉ hiện loại người dùng được tạo.== |
| Tiêu đề | Văn bản | Có | Trống | VAL-003 | — |
| Ngày giờ | Ngày, giờ bắt đầu / kết thúc | Có | — | VAL-003 | — |
| Brand | Chọn | — | — | FR-008 | Brand của sự kiện. |
| Centre | Chọn | Có | Centre đang xem | VAL-003 | Centre trong phạm vi người dùng. |
| Đối tượng | Chọn một | Có | — | BR-009, BR-017, VAL-003 | Chỉ nhân viên / Nhân viên và phụ huynh. ==Với loại Staff training, cố định Chỉ nhân viên.== |
| Mô tả | Văn bản nhiều dòng | Không | Trống | — | — |
| Huỷ sự kiện | Nút + lý do | Lý do bắt buộc | — | VAL-003 | ==Hủy sự kiện, chuyển trạng thái sang Đã hủy.== |
| Xuất | Nút | — | — | FR-011 | Xuất các sự kiện trong khoảng thời gian đang lọc. |
| Slot bị ảnh hưởng | Danh sách | — | Ẩn khi không có Slot | FR-015, BR-015 | Hiển thị ngày giờ, loại visit, host và trạng thái của từng Slot. |
| Slot chờ khôi phục | Danh sách có ô chọn | — | Ẩn khi không có Slot; mặc định không chọn | FR-018, BR-018 | Hiển thị ngày giờ, loại visit, host; Slot không đủ điều kiện bị khóa kèm lý do. Hiện khi lưu sự kiện đã sửa ngày hoặc khi hủy sự kiện. |
| Thông báo giữ Slot | Hộp thoại, nút Có / Không | — | — | FR-016, BR-016 | "Bạn có muốn giữ các slot visit này lại không?" Hiện khi lưu sự kiện có Slot bị ảnh hưởng. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-003 | ==Lưu loại, tiêu đề, ngày giờ, brand, centre, đối tượng, mô tả, trạng thái và lý do hủy của sự kiện.== Lưu người thực hiện và thời điểm của từng thao tác tạo, sửa hoặc hủy. Ghi nhận lựa chọn giữ hoặc hủy Slot khi lưu sự kiện, danh sách Slot bị hủy, người chọn và thời điểm. Với mỗi Slot bị hủy do sự kiện, lưu sự kiện gây hủy. Ghi nhận lần khôi phục Slot: Slot, sự kiện liên quan, người chọn, thời điểm. |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-012 | Centre Director centre A. | ==Tạo Event ngày 20/1 cho centre A, đối tượng Nhân viên và phụ huynh.== | ==Sự kiện được lưu và hiển thị trên lịch centre A ngày 20/1.== | ==FR-008, BR-008, BR-009, DATA-003== |
| AC-013 | ==Teacher centre A.== | ==Mở danh sách loại khi tạo sự kiện.== | ==Danh sách chỉ gồm Event, Learning journey và Other.== | BR-008, VAL-003 |
| AC-014 | ==Sự kiện ngày 20/1 của centre A.== | Huỷ không nhập lý do, rồi huỷ có lý do. | ==Khi thiếu lý do, hệ thống báo lỗi và giữ nguyên trạng thái sự kiện. Khi có lý do, hệ thống chuyển sự kiện sang Đã hủy.== | FR-009, BR-010, VAL-003 |
| AC-015 | Sự kiện ngày 20/1 đã qua. | Mở sự kiện để sửa tiêu đề. | Không sửa được tiêu đề. | FR-009, BR-010 |
| AC-023 | Centre A không có Slot visit ngày 20/1. | Tạo Event ngày 20/1 cho centre A và lưu. | Hệ thống không hiển thị danh sách Slot bị ảnh hưởng, không hỏi giữ Slot và lưu sự kiện. | FR-015, BR-015 |
| AC-024 | Centre A có 2 Slot visit Available ngày 20/1. | Tạo Event ngày 20/1 cho centre A. | Danh sách hiển thị 2 Slot bị ảnh hưởng. Khi lưu, hệ thống hiển thị "Bạn có muốn giữ các slot visit này lại không?". | FR-015, FR-016, BR-015 |
| AC-025 | Như AC-024. | Chọn Không. | Sự kiện được lưu; 2 Slot chuyển sang Canceled; người tạo Slot visit và người tạo sự kiện nhận thông báo. | FR-016, BR-016, DATA-003 |
| AC-026 | Như AC-024. | Chọn Có. | Sự kiện được lưu; 2 Slot giữ nguyên Available; lịch ngày 20/1 hiển thị cả sự kiện và 2 Slot. | FR-016, BR-016 |
| AC-027 | Centre Director centre A. | ==Tạo sự kiện loại Staff training ngày 22/1.== | ==Đối tượng là Chỉ nhân viên và không đổi được; sự kiện hiển thị trên lịch với màu Staff training.== | ==FR-008, BR-004, BR-017== |
| AC-028 | ==Teacher centre A.== | Mở danh sách loại khi tạo sự kiện. | ==Loại Staff training không có trong danh sách.== | BR-008, BR-017 |
| AC-029 | Lịch centre A đang lọc tháng 1, có 3 sự kiện. | Chọn Xuất. | File xuất gồm đúng 3 sự kiện tháng 1 của centre A. | FR-011 |
| AC-030 | Event ngày 20/1 của centre A; centre A có 1 Slot visit Available ngày 22/1. | Sửa ngày Event thành 22/1 và lưu. | Danh sách hiển thị 1 Slot bị ảnh hưởng ngày 22/1; khi lưu, hệ thống hiển thị "Bạn có muốn giữ các slot visit này lại không?". | FR-015, FR-016, BR-015 |
| AC-031 | Centre A có 1 Slot visit Pending approve ngày 20/1. | Tạo Event ngày 20/1 cho centre A. | Slot Pending approve không có trong danh sách Slot bị ảnh hưởng. | BR-015, BR-002 |
| AC-032 | Sự kiện A từ 15/12 đến 17/12 đã làm hủy 3 Slot (ngày 15, 16, 17), các Slot còn đủ điều kiện. | Sửa A thành 17/12 đến 18/12 và lưu. | Danh sách Slot chờ khôi phục hiển thị Slot ngày 15 và 16, chưa chọn; Slot ngày 17 không có trong danh sách. Chọn cả hai: 2 Slot chuyển về Available, giữ nguyên mã Slot; người tạo Slot visit nhận thông báo. | FR-018, BR-018, BR-019, DATA-003 |
| AC-033 | Như AC-032, nhưng giờ của Slot ngày 15 đã qua. | Sửa ngày A và lưu. | Slot ngày 15 hiển thị bị khóa với lý do "Giờ của Slot đã qua"; chỉ chọn được Slot ngày 16. | BR-018 |
| AC-034 | Sự kiện B ngày 20/1 đã làm hủy 2 Slot; centre A có thêm 1 Slot ngày 20/1 bị hủy thủ công theo BBA-65. | Hủy sự kiện B. | Hộp thoại hủy chỉ hiển thị 2 Slot do sự kiện B làm hủy; Slot hủy thủ công không có trong danh sách. | FR-018, BR-018 |
| AC-035 | Như AC-032. | Không chọn Slot nào và lưu. | Sự kiện được lưu; Slot ngày 15 và 16 giữ Canceled. | BR-019 |

## 6.3 BBA-157: US-003 - Lọc lịch theo centre, host và loại

### User Story

Là nhân viên tuyển sinh, tôi muốn lọc lịch theo centre, người phụ trách và loại, để chỉ thấy những mục tôi cần xử lý.

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-013 | Hệ thống phải cho phép lọc lịch theo các centre mà người dùng được phân quyền, theo host và theo loại mục (Tour, Tour + trial, Trial, Open day, Event, Holiday). |
| FR-014 | ==Bộ lọc phải áp dụng cho mọi chế độ xem.== |

### Functional Flow - Main

1\. Người dùng chọn centre, host và loại trong bộ lọc (FR-013, BR-013).

2\. Hệ thống chỉ hiển thị các mục khớp với bộ lọc và giữ nguyên chế độ xem cùng khoảng ngày hiện tại (FR-014).

### Functional Flow - Alternative

1\. Khi người dùng xóa bộ lọc, hệ thống hiển thị lại tất cả các mục thuộc phạm vi người dùng được phân quyền (FR-013).

### Functional Flow - Exceptions

1\. Không có mục khớp bộ lọc. Hệ thống hiển thị lịch trống theo VAL-001.

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-013 | Bộ lọc Centre chỉ liệt kê những centre mà người dùng được phân quyền. Host là nhân viên tuyển sinh hoặc Principal được phân công phụ trách Slot hoặc Visit. Bộ lọc Loại gồm Tour, Tour + trial, Trial, Open day, Event và Holiday (Plane BBA-157). Thao tác lọc chỉ thay đổi các mục hiển thị (SRS CRM 4.1). |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-157: UI-US-003-01 - Bộ lọc lịch | UI/UX làm chung prototype BBA-156 (kế hoạch S6). |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Centre | Chọn nhiều | Không | Mọi centre trong phạm vi | BR-013 | Chỉ centre được phân quyền. |
| Host | Chọn nhiều | Không | Tất cả | BR-013 | Nhân viên tuyển sinh hoặc Principal được phân công làm host. |
| Loại | Chọn nhiều | Không | Tất cả | BR-013 | Tour, Tour + trial, Trial, Open day, Event, Holiday. |
| Xoá bộ lọc | Nút | — | — | FR-013 | Hiển thị lại mọi mục trong phạm vi người dùng được phân quyền. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-004 | Đọc danh sách centre được phân quyền, host được gán trên Slot hoặc Visit và loại của từng mục lịch. Thao tác lọc chỉ đọc dữ liệu. |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-020 | Lịch centre A có Visit của host H1 và H2. | Lọc Host = H1. | Lịch chỉ hiển thị Visit và Slot của H1. | FR-013, BR-013, DATA-004 |
| AC-021 | Lịch có Tour, Trial, Open day, Event, Holiday. | Lọc Loại = Event, Holiday. | Lịch chỉ hiển thị Event và Holiday, đồng thời giữ nguyên chế độ xem và tuần hiện tại. | FR-013, FR-014 |
| AC-022 | Người dùng chỉ có quyền centre A. | Mở bộ lọc Centre. | Chỉ centre A có trong danh sách. | BR-013 |

# 7. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRS này |
|---|---|
| Slot | Khung giờ tham quan do hệ thống tạo từ Visit Slot Schedule (BBA-63). |
| Host | Người phụ trách lượt tham quan, được gán trên Slot và Visit. |
| Open Day | Ngày hội tham quan của centre. |
| Agenda | Chế độ xem dạng danh sách theo ngày. |
| Khung hoạt động | Khoảng thời gian centre nhận đặt lịch. Người dùng chỉ có thể đặt lịch trong khoảng thời gian này. |
| ==Staff training== | ==Đào tạo nội bộ; loại sự kiện dành riêng cho nhân viên, đối tượng luôn là Chỉ nhân viên (BR-017).== |
| Slot bị ảnh hưởng | Slot visit đang hiển thị trên lịch, cùng centre, cùng ngày với sự kiện đang tạo hoặc sửa ngày (BR-015). |
| Slot chờ khôi phục | Slot đã bị hủy do sự kiện, nay không còn trùng ngày sau khi sự kiện đổi ngày hoặc bị hủy (BR-018). |
| Danh mục Holiday | Danh sách ngày nghỉ lễ theo Country, Brand, Centre, mô tả trong tài liệu riêng. |

# 8. Phụ lục

## 8.1 Loại mục trên lịch

| Loại | Nguồn | Tạo bởi |
|---|---|---|
| Visit (tour, tour + trial) | Đặt lịch tham quan (BBA-158) | Người có quyền Book Visit |
| Trial | Trial session (Phase 2 theo SRS CRM) | Từ Enquiry |
| Open Day | Tạo Open Day (ngoài phạm vi tài liệu) | Người có quyền |
| Event, PTC, Learning journey, Other | US-002 | ==Teacher (Event, Learning journey, Other), Centre Director, Centre Admin== |
| ==Staff training== | US-002 | Centre Director, Centre Admin |
| Public holiday | Danh mục Holiday (tài liệu riêng) | Theo danh mục Holiday |
| Birthday | Ngày sinh của trẻ | ==Hệ thống tự động hiển thị== |
