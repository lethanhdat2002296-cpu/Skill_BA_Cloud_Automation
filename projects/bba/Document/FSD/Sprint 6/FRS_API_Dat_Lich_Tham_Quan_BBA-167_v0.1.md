**[FRS] API đặt lịch tham quan cho trang tự đặt lịch của phụ huynh**

Dự án: Busy Bees Asia CRM / SMS     Module: Visits, Open Days & Trials › Visit booking › Parent self-booking

Tính năng: BBA-167 · 2.4.2.10 Parent self-booking page (public): API EMS ↔ web khách hàng

Mã tài liệu: FRS_API_Self_Booking

Phiên bản: 0.1     Trạng thái: Chờ xác nhận     Ngày: 21/12/2026

Người soạn: Business Analysis     Người duyệt: Hai Nguyen     Xác nhận: BBA

# 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 21/12/2026 | Business Analysis | Tạo tài liệu. | Chờ xác nhận |

# 2. Mục tiêu và bối cảnh

Phụ huynh tự đặt lịch tham quan trên trang web công khai của BBA, không cần đăng nhập. Trang web không lưu lịch tham quan; dữ liệu nằm trên EMS. Tài liệu mô tả hai luồng API giữa EMS và web khách hàng:

- Luồng 1 — EMS → Web: khi phụ huynh chọn Country và Centre, EMS trả về các ngày, khung giờ tham quan và số chỗ còn trống của Centre.
- Luồng 2 — Web → EMS: khi phụ huynh chọn khung giờ, nhập thông tin và gửi, EMS kiểm tra trùng Contact, Lead, Enquiry, tạo hoặc dùng lại các bản ghi này, tạo Enquiry và giảm số chỗ còn trống của khung giờ. Ví dụ: khung 09:00–10:00 còn 2 chỗ; phụ huynh đặt 1 chỗ thì khung còn 1 chỗ.

Contact, Lead và Enquiry liên quan với nhau theo các tài liệu CRUD Contact, CRUD Lead và CRUD Enquiry: một Lead có thể có nhiều Enquiry; mỗi Enquiry thuộc một Lead và một Centre; Contact là phụ huynh, liên kết với Lead qua Relationship.

# 3. Phạm vi

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| API EMS trả danh sách khung giờ tham quan còn trống theo Country và Centre. API web gửi đặt lịch về EMS. Kiểm tra trùng Contact, Lead, Enquiry khi nhận đặt lịch; tạo hoặc dùng lại Contact, Lead, Enquiry. Tạo lượt tham quan trên khung giờ đã chọn và cập nhật số chỗ còn trống. Phản hồi kết quả cho web. | Giao diện trang web khách hàng. Cấu hình Visit Slot Schedule và sinh Slot (BBA-63). Huỷ, dời lượt tham quan. Đặt chỗ Open Day. Gửi email, SMS xác nhận cho phụ huynh. Xác thực và bảo mật kết nối API. |

## Các item liên quan

| Mã item / Tính năng | Tên yêu cầu | Liên quan tới BBA-167 |
|---|---|---|
| BBA-63 · 2.8.2.01 | Slot schedules (Visit slot setting) – CRUD | Slot được sinh từ Visit Slot Schedule; mỗi Slot có ngày, khung giờ, Centre và sức chứa. API trả về các Slot này. |
| BBA-65 · 2.8.2.03 | Cancel a generated slot | Slot Pending approve hoặc Canceled không được trả về và không nhận đặt lịch. |
| BBA-41, BBA-42 | Centre Sharing; kiểm tra trùng Lead, Enquiry | Quy tắc thêm Centre vào Centre Sharing và kiểm tra trùng Lead, Enquiry áp dụng khi nhận đặt lịch. |

# 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| Phụ huynh (web công khai) | Trang tự đặt lịch, không đăng nhập. | Chọn Country, Centre, khung giờ; nhập thông tin; gửi đặt lịch. |
| Web khách hàng | Hệ thống bên ngoài. | Gọi API lấy khung giờ còn trống; gửi đặt lịch về EMS; hiển thị kết quả cho phụ huynh. |
| EMS | Slot, Contact, Lead, Enquiry, Visit. | Trả khung giờ còn trống; kiểm tra trùng; tạo hoặc dùng lại bản ghi; tạo lượt tham quan; cập nhật số chỗ; ghi log. |

# 5. Tổng quan và phân rã tính năng

| **Module** | **Tính năng** | **Mô tả** | **User Story** |
|---|---|---|---|
| **Parent self-booking** | EMS → Web: khung giờ còn trống | Theo Country, Centre: trả ngày, khung giờ, số chỗ còn trống, Centre. | US-001 · BBA-167 |
| **Parent self-booking** | Web → EMS: nhận đặt lịch | Kiểm tra trùng Contact, Lead, Enquiry; tạo Enquiry; tạo lượt tham quan; giảm số chỗ còn trống. | US-002 · BBA-167 |

# 6. Yêu cầu chức năng theo User Story

## 6.1 BBA-167: US-001 - EMS trả khung giờ tham quan còn trống cho web

### User Story

Là phụ huynh, tôi muốn chọn Country và Centre trên trang web rồi thấy ngay các ngày, khung giờ tham quan còn chỗ, để chọn được lịch phù hợp.

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | EMS phải cung cấp API nhận Country và Centre, trả danh sách khung giờ tham quan còn trống của Centre. |
| FR-002 | Mỗi khung giờ trả về gồm Centre, ngày, giờ bắt đầu, giờ kết thúc, loại visit và số chỗ còn trống. |

### Functional Flow - Main

1. Phụ huynh chọn Country và Centre trên trang web. Web gọi API của EMS với Country và Centre (FR-001, BR-001).
2. EMS lấy các Slot của Centre còn trống theo BR-002 (FR-001, BR-002).
3. EMS trả danh sách khung giờ, sắp theo ngày và giờ bắt đầu (FR-002, BR-003).
4. Web hiển thị các ngày, khung giờ và số chỗ còn trống cho phụ huynh chọn (FR-002).

### Functional Flow - Alternative

1. Centre không có khung giờ còn trống. EMS trả danh sách rỗng; web hiển thị không còn lịch tham quan (FR-001).

### Functional Flow - Exceptions

1. Thiếu Centre, hoặc Centre không tồn tại, hoặc Centre không thuộc Country đã chọn. EMS trả lỗi, không trả danh sách (VAL-001).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-001 | Country trên trang web dùng để lọc danh sách Centre cho phụ huynh chọn; giá trị chỉ mang tính tham khảo, không phải dữ liệu chính thức và không được lưu vào Lead, Enquiry. Danh sách khung giờ xác định theo Centre. |
| BR-002 | Khung giờ còn trống là Slot của Centre đang hoạt động, chưa qua thời điểm gọi API và còn ít nhất 1 chỗ. Số chỗ còn trống bằng sức chứa của Slot trừ số lượt tham quan đã đặt trên Slot. Slot Pending approve, Canceled hoặc hết chỗ không được trả về. |
| BR-003 | Số chỗ còn trống trả về là giá trị tại thời điểm gọi API. Kết quả đặt lịch cuối cùng do EMS kiểm tra lại ở Luồng 2 (BR-005). |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | Thiếu Centre; Centre không tồn tại; Centre không thuộc Country đã chọn. | EMS trả lỗi kèm mã lỗi và nội dung "Centre không hợp lệ."; không trả danh sách. |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-167: API-US-001-01 - Lấy khung giờ còn trống |  |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Country (yêu cầu) | Mã country | Không | — | BR-001 | Dùng lọc Centre; không lưu. |
| Centre (yêu cầu) | Mã Centre | Có | — | VAL-001 | Centre cần lấy khung giờ. |
| Centre (phản hồi) | Mã, tên Centre | — | — | FR-002 | — |
| Ngày (phản hồi) | Ngày dd/mm/yyyy | — | — | FR-002 | — |
| Giờ bắt đầu / Giờ kết thúc (phản hồi) | Giờ hh:mm | — | — | FR-002 | Ví dụ 09:00–10:00. |
| Loại visit (phản hồi) | Văn bản | — | — | FR-002 | Theo Slot. |
| Số chỗ còn trống (phản hồi) | Số nguyên dương | — | — | BR-002 | — |
| Mã Slot (phản hồi) | Mã | — | — | FR-002 | Web gửi lại mã này ở Luồng 2. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-001 | API chỉ đọc Slot (mã, Centre, ngày, giờ, loại visit, sức chứa, trạng thái) và số lượt tham quan đã đặt trên Slot. Ghi log mỗi lần gọi: thời điểm, Country, Centre, kết quả. |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-001 | Centre C1 ngày 05/1 có Slot 09:00–10:00 sức chứa 2, chưa có lượt đặt, và Slot 10:00–11:00 sức chứa 2, đã có 2 lượt đặt. | Web gọi API với Country Singapore, Centre C1. | EMS trả Slot 09:00–10:00 với số chỗ còn trống 2; không trả Slot 10:00–11:00. | FR-001, FR-002, BR-002, DATA-001 |
| AC-002 | Centre C1 có Slot Canceled ngày 06/1 và Slot Pending approve ngày 07/1. | Web gọi API với Centre C1. | Hai Slot không có trong danh sách trả về. | BR-002 |
| AC-003 | Centre C1 thuộc Singapore. | Web gọi API với Country Malaysia, Centre C1. | EMS trả lỗi "Centre không hợp lệ."; không trả danh sách. | BR-001, VAL-001 |
| AC-004 | Centre C2 không còn Slot nào còn chỗ. | Web gọi API với Centre C2. | EMS trả danh sách rỗng. | FR-001, BR-003 |

## 6.2 BBA-167: US-002 - Web gửi đặt lịch về EMS

### User Story

Là phụ huynh, tôi muốn chọn khung giờ, nhập thông tin của tôi và của con rồi gửi, để đặt được lịch tham quan mà không phải gọi điện cho centre.

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-003 | EMS phải cung cấp API nhận đặt lịch gồm mã Slot, thông tin phụ huynh, thông tin trẻ và nhu cầu học. |
| FR-004 | EMS phải kiểm tra trùng Contact, Lead và Enquiry trước khi tạo bản ghi mới. |
| FR-005 | EMS phải tạo Enquiry cho đặt lịch, tạo lượt tham quan trên Slot đã chọn và giảm số chỗ còn trống của Slot. |
| FR-006 | EMS phải trả kết quả đặt lịch cho web. |

### Functional Flow - Main

1. Phụ huynh chọn khung giờ, nhập thông tin phụ huynh, thông tin trẻ, nhu cầu học và gửi. Web gửi yêu cầu về EMS (FR-003).
2. EMS kiểm tra dữ liệu bắt buộc, định dạng và Slot còn chỗ (VAL-002, VAL-003, BR-005).
3. EMS kiểm tra trùng Lead. Không trùng thì tạo Lead mới; trùng thì dùng Lead hiện có (FR-004, BR-006).
4. EMS kiểm tra trùng Contact theo thông tin phụ huynh. Không trùng thì tạo Contact; trùng thì dùng Contact hiện có. EMS tạo Relationship giữa Contact và Lead nếu chưa có (FR-004, BR-007).
5. EMS kiểm tra trùng Enquiry của Lead tại Centre của Slot. Không trùng thì tạo Enquiry trạng thái New (FR-004, FR-005, BR-008).
6. EMS tạo lượt tham quan gắn Enquiry trên Slot đã chọn và giảm số chỗ còn trống của Slot đi 1 (FR-005, BR-009).
7. EMS trả kết quả thành công kèm mã Enquiry, ngày và khung giờ tham quan. Web hiển thị đặt lịch thành công (FR-006).

### Functional Flow - Alternative

1. Lead trùng đang Closed và chưa vượt ngưỡng loại trừ. EMS chuyển Lead từ Closed sang New, ghi Reference Log và dùng Lead này (BR-006).
2. Centre của Slot chưa có trong Centre Sharing của Lead hoặc Contact đang dùng lại. EMS thêm Centre vào Centre Sharing (BR-006, BR-007).
3. Enquiry trùng. EMS không tạo Enquiry mới; dùng Enquiry hiện có để tạo lượt tham quan theo bước 6 (BR-008).
4. Slot còn 1 chỗ và được đặt. Sau khi đặt, Slot hết chỗ và không còn được trả về ở Luồng 1 (BR-002, BR-009).

### Functional Flow - Exceptions

1. Thiếu trường bắt buộc hoặc sai định dạng. EMS không tạo bản ghi nào và trả lỗi kèm trường lỗi (VAL-002).
2. Slot hết chỗ, đã huỷ, Pending approve hoặc đã qua tại thời điểm EMS nhận yêu cầu. EMS không tạo bản ghi nào và trả lỗi "Khung giờ đã hết chỗ, vui lòng chọn khung giờ khác." (VAL-003, BR-005).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-004 | Yêu cầu đặt lịch gồm: mã Slot; phụ huynh: họ và tên, số điện thoại, email, mã định danh (NRIC / FIN / MyKad / Passport, không bắt buộc); trẻ: first name, last name, ngày sinh; nhu cầu: Preferred Level, Preferred Session, Preferred Start Date; ghi chú. Bắt buộc: mã Slot, họ và tên phụ huynh, số điện thoại phụ huynh, first name và last name của trẻ. |
| BR-005 | EMS kiểm tra lại Slot tại thời điểm nhận yêu cầu theo BR-002. Khi hai yêu cầu cùng đặt chỗ cuối cùng của một Slot, yêu cầu được EMS ghi nhận trước được đặt; yêu cầu sau nhận lỗi hết chỗ. |
| BR-006 | Lead trùng khi Họ và tên của trẻ cùng Email trùng, hoặc Họ và tên cùng Ngày sinh trùng, theo tài liệu CRUD Lead. Lead Inactive và Lead Closed quá ngưỡng loại trừ (hiện tại trên 3 năm) không thuộc tập đối chiếu. Lead mới có Centre là Centre của Slot. Lead trùng: không tạo Lead mới; Lead Closed chưa vượt ngưỡng chuyển sang New; ghi Reference Log với Source, Campaign, Centre của lần đặt; thêm Centre của Slot vào Centre Sharing nếu chưa có. |
| BR-007 | Contact trùng theo tài liệu CRUD Contact: cả hai bản ghi có mã định danh thì đối chiếu mã định danh; nếu không, đối chiếu đồng thời họ và tên, số điện thoại và email. Contact trùng: không tạo Contact mới, không cập nhật thông tin cá nhân của Contact; thêm Centre của Slot vào Centre Sharing nếu chưa có. Relationship giữa Contact và Lead tạo khi chưa có, loại Parent/guardian. |
| BR-008 | Enquiry trùng khi cùng Lead và khớp toàn bộ Brand, Centre, Preferred Level, Preferred Start Date và Preferred Session, theo tài liệu CRUD Enquiry; Enquiry Inactive và Closed không thuộc tập đối chiếu; giá trị trống được xem là khác nhau. Enquiry mới có Centre là Centre của Slot, trạng thái New, Source Website form, Channel Website; Owner phân bổ theo cấu hình. |
| BR-009 | Mỗi đặt lịch thành công tạo một lượt tham quan trên Slot và làm số chỗ còn trống giảm 1. Ví dụ: khung 09:00–10:00 sức chứa 2, chưa có lượt đặt; phụ huynh đặt 1 chỗ thì khung còn 1 chỗ. |
| BR-010 | Các bước kiểm tra và tạo bản ghi của một yêu cầu thực hiện trọn vẹn: nếu một bước lỗi, EMS không giữ lại Contact, Lead, Enquiry, lượt tham quan nào được tạo trong yêu cầu đó và không đổi số chỗ còn trống. |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-002 | Thiếu mã Slot, họ và tên phụ huynh, số điện thoại phụ huynh, first name hoặc last name của trẻ; email, số điện thoại sai định dạng; ngày sinh, Preferred Start Date không theo dd/mm/yyyy. | EMS trả lỗi kèm danh sách trường lỗi; không tạo bản ghi. |
| VAL-003 | Slot không tồn tại, hết chỗ, Canceled, Pending approve hoặc đã qua. | EMS trả lỗi "Khung giờ đã hết chỗ, vui lòng chọn khung giờ khác."; không tạo bản ghi. |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-167: API-US-002-01 - Gửi đặt lịch |  |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Mã Slot | Mã | Có | Từ Luồng 1 | VAL-002, VAL-003 | Xác định Centre, ngày, khung giờ. |
| Họ và tên phụ huynh | Văn bản | Có | — | VAL-002, BR-007 | Dùng kiểm tra trùng Contact. |
| Số điện thoại phụ huynh | Số điện thoại | Có | — | VAL-002, BR-007 | Dùng kiểm tra trùng Contact. |
| Email phụ huynh | Email | Không | — | VAL-002, BR-006, BR-007 | Dùng kiểm tra trùng Contact, Lead. |
| Mã định danh | Văn bản | Không | — | BR-007 | NRIC / FIN / MyKad / Passport. |
| First name / Last name của trẻ | Văn bản | Có | — | VAL-002, BR-006 | Dùng kiểm tra trùng Lead. |
| Ngày sinh của trẻ | Ngày dd/mm/yyyy | Không | — | VAL-002, BR-006 | Dùng kiểm tra trùng Lead. |
| Preferred Level | Chọn | Không | — | BR-008 | Infant Care, Playgroup, Pre-Nursery, Nursery, K1, K2. |
| Preferred Session | Chọn | Không | — | BR-008 | Full Day, Half Day (AM), Half Day (PM), Extended Full Day, Flexi Care 3, Emergency Care. |
| Preferred Start Date | Ngày dd/mm/yyyy | Không | — | VAL-002, BR-008 | — |
| Ghi chú | Văn bản | Không | — | — | Lưu vào Notes của Enquiry. |
| Kết quả (phản hồi) | Thành công / Lỗi | — | — | FR-006 | Thành công: mã Enquiry, ngày, khung giờ tham quan. Lỗi: mã lỗi, nội dung, trường lỗi. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-002 | Lưu Contact, Lead, Enquiry, Relationship, Reference Log theo các tài liệu CRUD tương ứng. Lưu lượt tham quan: Enquiry, Slot, ngày, khung giờ, nguồn đặt là trang tự đặt lịch, thời điểm. Cập nhật số lượt đã đặt của Slot. Ghi log mỗi yêu cầu: thời điểm, dữ liệu nhận, kết quả kiểm tra trùng Contact, Lead, Enquiry (tạo mới hoặc dùng lại), mã bản ghi, kết quả trả về. |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-005 | Slot S1 của centre C1 ngày 05/1 09:00–10:00, sức chứa 2, chưa có lượt đặt. Chưa có Contact, Lead nào khớp phụ huynh Anna Tan và trẻ Mia Tan. | Web gửi đặt lịch S1 cho Anna Tan, trẻ Mia Tan. | EMS tạo Contact Anna Tan, Lead Mia Tan, Relationship, Enquiry trạng thái New tại C1 và lượt tham quan trên S1; S1 còn 1 chỗ; web nhận mã Enquiry. | FR-003, FR-004, FR-005, FR-006, BR-006, BR-007, BR-008, BR-009, DATA-002 |
| AC-006 | Như AC-005 sau khi đặt. Phụ huynh khác đặt S1 cho trẻ Leo Lim. | Web gửi đặt lịch S1. | Đặt thành công; S1 hết chỗ; Luồng 1 không còn trả S1. | BR-002, BR-009 |
| AC-007 | S1 còn 1 chỗ. Hai yêu cầu đặt S1 đến EMS gần như cùng lúc. | EMS xử lý hai yêu cầu. | Yêu cầu ghi nhận trước được đặt; yêu cầu sau nhận lỗi "Khung giờ đã hết chỗ, vui lòng chọn khung giờ khác." và không tạo bản ghi nào. | BR-005, BR-010, VAL-003 |
| AC-008 | Đã có Lead Mia Tan, ngày sinh 10/03/2023, trạng thái In progress, Centre Sharing gồm C2. | Web gửi đặt lịch Slot của C1 cho Mia Tan, ngày sinh 10/03/2023. | EMS không tạo Lead mới; ghi Reference Log; thêm C1 vào Centre Sharing; trạng thái Lead giữ In progress. | FR-004, BR-006 |
| AC-009 | Đã có Lead Mia Tan trạng thái Closed 1 năm trước. | Web gửi đặt lịch cho Mia Tan khớp Lead. | EMS dùng Lead hiện có, chuyển Lead sang New và ghi Reference Log. | BR-006 |
| AC-010 | Đã có Contact Anna Tan cùng họ và tên, số điện thoại, email; chưa có mã định danh; Centre Sharing gồm C2. | Web gửi đặt lịch Slot của C1 với thông tin Anna Tan giống hệt. | EMS không tạo Contact mới, không đổi thông tin của Contact; thêm C1 vào Centre Sharing; tạo Relationship với Lead nếu chưa có. | FR-004, BR-007 |
| AC-011 | Lead Mia Tan đã có Enquiry New tại C1, Preferred Level K1, Preferred Start Date 01/02/2027, Preferred Session Full Day. | Web gửi đặt lịch Slot của C1 cho Mia Tan với cùng Level, Start Date, Session. | EMS không tạo Enquiry mới; tạo lượt tham quan gắn Enquiry hiện có; Slot giảm 1 chỗ. | FR-004, FR-005, BR-008, BR-009 |
| AC-012 | Như AC-011. | Web gửi đặt lịch với Preferred Session Half Day (AM). | EMS tạo Enquiry mới vì Session khác; Slot giảm 1 chỗ. | BR-008 |
| AC-013 | — | Web gửi đặt lịch thiếu số điện thoại phụ huynh. | EMS trả lỗi kèm trường số điện thoại; không tạo Contact, Lead, Enquiry, lượt tham quan; số chỗ của Slot không đổi. | VAL-002, BR-004, BR-010 |

# 7. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRS này |
|---|---|
| EMS | Hệ thống CRM / SMS của BBA, nơi lưu Slot, Contact, Lead, Enquiry, lượt tham quan. |
| Web khách hàng | Trang web công khai của BBA cho phụ huynh tự đặt lịch tham quan. |
| Slot / Khung giờ | Khung giờ tham quan do hệ thống sinh từ Visit Slot Schedule (BBA-63), có sức chứa. |
| Số chỗ còn trống | Sức chứa của Slot trừ số lượt tham quan đã đặt trên Slot. |
| Centre Sharing | Danh sách Centre được chia sẻ một Lead hoặc Contact. |
| Reference Log | Bản ghi một lần tiếp nhận gắn với Lead hiện có khi phát hiện Lead trùng. |

# 8. Phụ lục

## 8.1 Thứ tự xử lý khi nhận đặt lịch

| Bước | Đối tượng | Không trùng | Trùng |
|---|---|---|---|
| 1 | Slot | Còn chỗ: tiếp tục. | Hết chỗ / không hợp lệ: trả lỗi, dừng. |
| 2 | Lead | Tạo Lead mới, Centre của Slot. | Dùng Lead hiện có; Closed chưa quá ngưỡng → New; ghi Reference Log; thêm Centre nếu chưa có. |
| 3 | Contact | Tạo Contact, Centre của Slot. | Dùng Contact hiện có, không cập nhật thông tin; thêm Centre nếu chưa có. |
| 4 | Relationship | Tạo Relationship Contact – Lead. | Đã có: giữ nguyên. |
| 5 | Enquiry | Tạo Enquiry New tại Centre của Slot. | Dùng Enquiry hiện có. |
| 6 | Lượt tham quan | Tạo lượt tham quan trên Slot; Slot giảm 1 chỗ. | — |
