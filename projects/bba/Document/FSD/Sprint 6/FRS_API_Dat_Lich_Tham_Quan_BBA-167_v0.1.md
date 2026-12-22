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

Phụ huynh tự đặt lịch tham quan trên trang web công khai của BBA, không cần đăng nhập. Trang web không lưu lịch tham quan; dữ liệu nằm trên EMS. Tài liệu mô tả hai luồng giữa EMS và web khách hàng: EMS trả các khung giờ tham quan còn trống của Centre cho web hiển thị (US-001); web gửi thông tin đặt lịch về EMS, EMS kiểm tra trùng, tạo mới hoặc dùng lại hồ sơ, rồi đặt lịch tham quan trên Enquiry (US-002 đến US-004).

Contact, Lead, Relationship và Enquiry liên quan với nhau theo các tài liệu CRUD Contact, CRUD Lead, CRUD Relationship và CRUD Enquiry: Lead là hồ sơ của trẻ; Contact là phụ huynh, nối với Lead bằng Relationship loại Parent/guardian; một Lead có nhiều Enquiry, mỗi Enquiry thuộc một Lead và một Centre. Lịch tham quan (Visit) gắn với Enquiry và giữ một Slot do Visit Slot Schedule sinh ra (BBA-63); mỗi Slot thuộc một Host.

# 3. Phạm vi

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| EMS trả các khung giờ tham quan còn trống theo Centre. Web gửi thông tin đặt lịch về EMS. Kiểm tra trùng Lead, Contact, Relationship, Enquiry; tạo mới hoặc dùng lại các bản ghi này. Đặt lịch tham quan trên Enquiry, gán Host ngẫu nhiên và cập nhật Slot. Trả kết quả cho web. | Giao diện trang web khách hàng. Cách gọi API, định dạng dữ liệu truyền, xác thực và bảo mật kết nối. Cấu hình Visit Slot Schedule và sinh Slot (BBA-63). Huỷ Slot (BBA-65). Huỷ, dời lịch tham quan. Đặt chỗ Open Day. Gửi email, SMS xác nhận cho phụ huynh. |

## Các item liên quan

| Mã item / Tính năng | Tên yêu cầu | Liên quan tới BBA-167 |
|---|---|---|
| BBA-63 · 2.8.2.01 | Slot schedules (Visit slot setting) – CRUD | Slot được sinh từ Visit Slot Schedule; mỗi Slot có Centre, ngày, giờ, Visit type, Host và trạng thái; Slot mới sinh có trạng thái Available; mỗi Slot chỉ có một lượt đặt giữ. |
| BBA-64 · 2.8.2.02 | View generated schedules | Trạng thái Slot: Available, Unavailable, Booked, Pending approve, Canceled. |
| BBA-65 · 2.8.2.03 | Cancel a generated slot | Slot Pending approve hoặc Canceled không nhận đặt lịch. |
| BBA-41; BBA-42 | Centre Sharing; kiểm tra trùng Lead, Enquiry | Quy tắc thêm Centre vào Centre Sharing và kiểm tra trùng Lead, Enquiry áp dụng khi nhận đặt lịch. |
| CRUD Lead, CRUD Contact, CRUD Relationship, CRUD Enquiry | Quản lý Lead, Contact, Relationship, Enquiry | Quy tắc kiểm tra trùng, thứ tự xử lý và giá trị mặc định khi tạo tự động. |

# 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| Phụ huynh (web công khai) | Trang tự đặt lịch, không đăng nhập. | Chọn Country, Centre, khung giờ; nhập thông tin; gửi đặt lịch. |
| Web khách hàng | Hệ thống bên ngoài. | Hiển thị khung giờ còn trống do EMS trả; gửi thông tin đặt lịch về EMS; hiển thị kết quả cho phụ huynh. |
| EMS | Slot, Lead, Contact, Relationship, Enquiry, Visit. | Trả khung giờ còn trống; kiểm tra trùng; tạo mới hoặc dùng lại bản ghi; đặt lịch tham quan; gán Host; cập nhật Slot; ghi log. |

# 5. Tổng quan và phân rã tính năng

| Module | Tính năng | Mô tả | User Story |
|---|---|---|---|
| **Parent self-booking** |  | ==Theo Centre và khoảng ngày đã chọn: ngày, giờ bắt đầu, giờ kết thúc, Visit type, số chỗ còn trống; chỉ khung giờ chưa qua.== | US-001 · BBA-167  |
| **Parent self-booking** |  | Kiểm tra dữ liệu, khung giờ còn trống, trùng Lead, Contact, Relationship, Enquiry. | US-002 · BBA-167 |
| **Parent self-booking** |  |  | US-003 · BBA-167 |
| **Parent self-booking** | Web → EMS: đặt lịch tham quan | Tạo lịch tham quan trên Enquiry, chọn Slot với Host ngẫu nhiên, Slot sang Booked, trả kết quả. | US-004 · BBA-167 |

# 6. Yêu cầu chức năng theo User Story

## 6.1 BBA-167: US-001 - EMS trả khung giờ tham quan còn trống cho web

### User Story

Là phụ huynh, tôi muốn chọn Centre trên trang web rồi thấy ngay các ngày, khung giờ tham quan còn trống, để chọn được lịch phù hợp.

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Khi phụ huynh chọn Centre trên trang web, EMS trả các khung giờ tham quan còn trống của Centre đó. |
| FR-002 | ==Phụ huynh chọn khoảng ngày Từ ngày – Đến ngày; EMS chỉ trả các khung giờ có ngày nằm trong khoảng đã chọn.== |
| FR-003 | Mỗi khung giờ gồm: Centre, ngày, giờ bắt đầu, giờ kết thúc, Visit type (School tour hoặc School tour + trial) và số chỗ còn trống.  |
| FR-004 | Các khung giờ sắp theo ngày, rồi theo giờ bắt đầu, sớm nhất trước.  |
| FR-005 | ==Centre không còn khung giờ trống trong khoảng ngày đã chọn: EMS trả danh sách rỗng; web hiển thị "Không có lịch tham quan trống trong khoảng ngày đã chọn. Vui lòng chọn khoảng ngày hoặc Centre khác."== |

### Functional Flow - Main

1\. ==Phụ huynh chọn Country, Centre và khoảng ngày Từ ngày – Đến ngày trên trang web (BR-001, FR-002, BR-006).==
2\. ==EMS lấy các Slot Available của Centre trong khoảng ngày đã chọn, có giờ bắt đầu sau thời điểm hiện tại (FR-001, FR-002, BR-002, BR-003).==
3\. ==EMS gộp các Slot cùng ngày, cùng giờ, cùng Visit type thành một khung giờ và tính số chỗ còn trống (FR-003, BR-004).==
4\. ==EMS trả các khung giờ đã sắp xếp; web hiển thị ngày, khung giờ, Visit type và số chỗ còn trống cho phụ huynh chọn (FR-003, FR-004, BR-005).==

### Functional Flow - Alternative

1\. ==Centre không còn Slot Available nào chưa qua giờ bắt đầu trong khoảng ngày đã chọn. EMS trả danh sách rỗng; web hiển thị thông báo theo FR-005.==
2\. Phụ huynh xem trang vào giữa ngày. Các khung giờ đã qua của ngày hôm đó không hiển thị; các khung giờ còn lại trong ngày và các ngày sau vẫn hiển thị (BR-003).

### Functional Flow - Exceptions

1\. Thiếu Centre, Centre không tồn tại hoặc Centre không thuộc Country đã chọn. EMS không trả danh sách; web hiển thị "Centre không hợp lệ." (VAL-001).
2\. ==Khoảng ngày không hợp lệ theo BR-006. EMS không trả danh sách; web hiển thị lỗi tại trường ngày (VAL-002).==

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-001 | ==Phụ huynh chọn Country để lọc danh sách Centre. Khung giờ lấy theo Centre. Country không lưu vào Lead, Enquiry vì Centre đã xác định Country.== |
| BR-002 | ==Chỉ lấy Slot có trạng thái Available; Slot Booked, Unavailable, Pending approve, Canceled không được lấy.== |
| BR-003 | Khung giờ hiển thị theo thời gian thực: chỉ lấy Slot có giờ bắt đầu sau thời điểm phụ huynh xem, theo giờ của Centre. Ví dụ: hiện tại là 14:30 ngày 05/01/2027 thì các Slot 10:00 và 13:00 ngày 05/01/2027 không hiển thị; Slot 15:00 ngày 05/01/2027 và các Slot của những ngày sau vẫn hiển thị. |
| BR-004 | Mỗi Slot thuộc một Host và chỉ nhận một lượt đặt. Các Slot Available cùng Centre, cùng ngày, cùng giờ bắt đầu, giờ kết thúc và Visit type được gộp thành một khung giờ; số chỗ còn trống của khung giờ bằng số Slot Available trong khung đó. Web không hiển thị Host. |
| BR-005 | ==Số chỗ còn trống là giá trị tại thời điểm phụ huynh xem. EMS kiểm tra lại khi nhận thông tin đặt lịch (BR-008).== |
| BR-006 | ==Chọn ngày: Từ ngày mặc định là hôm nay, Đến ngày mặc định là Từ ngày cộng 6 ngày. Từ ngày không trước hôm nay; Đến ngày không trước Từ ngày; khoảng ngày tối đa 30 ngày. Ngày theo giờ của Centre.== |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | Thiếu Centre; Centre không tồn tại; Centre không thuộc Country đã chọn. | EMS không trả danh sách khung giờ; web hiển thị "Centre không hợp lệ." |
| VAL-002 | ==Thiếu Từ ngày hoặc Đến ngày; Từ ngày trước hôm nay; Đến ngày trước Từ ngày; khoảng ngày quá 30 ngày.== | ==EMS không trả danh sách khung giờ; web hiển thị "Khoảng ngày không hợp lệ." tại trường ngày.== |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-167: API-US-001-01 - Khung giờ còn trống |  |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Country (phụ huynh chọn) | Chọn | Không | — | BR-001 | Lọc danh sách Centre; không lưu. |
| Centre (phụ huynh chọn) | Chọn | Có | — | VAL-001 | Centre cần xem khung giờ. |
| ==Từ ngày (phụ huynh chọn)== | Ngày dd/mm/yyyy | Có | ==Hôm nay== | ==BR-006, VAL-002== | ==Ngày đầu của khoảng ngày.== |
| ==Đến ngày (phụ huynh chọn)== | Ngày dd/mm/yyyy | Có | ==Từ ngày cộng 6 ngày== | ==BR-006, VAL-002== | ==Ngày cuối của khoảng ngày; tối đa 30 ngày tính từ Từ ngày.== |
| Centre (EMS trả) | Tên Centre | — | — | FR-003 | —  |
| Ngày (EMS trả) | Ngày dd/mm/yyyy | — | — | FR-003, BR-003 | —  |
| Giờ bắt đầu / Giờ kết thúc (EMS trả) | Giờ hh:mm | — | — | FR-003, BR-003 | Ví dụ 09:00–09:45.  |
| Visit type (EMS trả) | Văn bản | — | — | FR-003 | School tour hoặc School tour + trial.  |
| Số chỗ còn trống (EMS trả) | Số nguyên dương | — | — | BR-004 | Số Slot Available của khung giờ. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-001 | ==EMS chỉ đọc Slot (Centre, ngày, giờ bắt đầu, giờ kết thúc, Visit type, Host, trạng thái); không thay đổi dữ liệu. Ghi log mỗi lần lấy khung giờ: thời điểm, Country, Centre, Từ ngày, Đến ngày, số khung giờ trả về.== |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-001 | Centre C1 ngày 05/01/2027 có ba Slot 09:00–09:45 School tour: Host A Available, Host B Available, Host C Booked. | Phụ huynh chọn Centre C1 ngày 04/01/2027. | Web hiển thị một khung giờ 05/01/2027 09:00–09:45 School tour, còn 2 chỗ; không hiển thị Host. | ==FR-001, FR-003, BR-002, BR-004, DATA-001== |
| AC-002 | Hiện tại là 14:30 ngày 05/01/2027. Centre C1 có Slot Available 10:00, 13:00, 15:00 ngày 05/01/2027 và 09:00 ngày 06/01/2027. | Phụ huynh chọn Centre C1. | Web chỉ hiển thị 15:00 ngày 05/01/2027 và 09:00 ngày 06/01/2027, theo thứ tự này. | ==FR-004, BR-003== |
| AC-003 | Centre C1 có Slot Unavailable ngày 06/01/2027, Slot Pending approve ngày 07/01/2027 và Slot Canceled ngày 08/01/2027. | Phụ huynh chọn Centre C1. | Ba Slot không có trong các khung giờ hiển thị. | BR-002 |
| AC-004 | ==Centre C2 không còn Slot Available nào chưa qua giờ bắt đầu từ 04/01/2027 đến 10/01/2027.== | ==Phụ huynh chọn Centre C2, Từ ngày 04/01/2027, Đến ngày 10/01/2027.== | ==Web hiển thị "Không có lịch tham quan trống trong khoảng ngày đã chọn. Vui lòng chọn khoảng ngày hoặc Centre khác."== | FR-005  |
| AC-005 | Centre C1 thuộc Singapore. | Web gửi Country Malaysia, Centre C1. | EMS không trả danh sách; web hiển thị "Centre không hợp lệ." | BR-001, VAL-001 |
| AC-006 | ==Hôm nay là 04/01/2027. Centre C1 có Slot Available ngày 05/01/2027, 12/01/2027 và 20/01/2027.== | ==Phụ huynh mở trang, chọn Centre C1, giữ khoảng ngày mặc định.== | ==Từ ngày là 04/01/2027, Đến ngày là 10/01/2027; web chỉ hiển thị khung giờ ngày 05/01/2027.== | ==FR-002, BR-006== |
| AC-007 | ==Hôm nay là 04/01/2027.== | ==Phụ huynh chọn Từ ngày 03/01/2027; hoặc Từ ngày 10/01/2027, Đến ngày 08/01/2027; hoặc Từ ngày 04/01/2027, Đến ngày 10/02/2027.== | ==Mỗi trường hợp: EMS không trả danh sách; web hiển thị "Khoảng ngày không hợp lệ."== | ==BR-006, VAL-002== |

## 6.2 BBA-167: US-002 - EMS kiểm tra thông tin đặt lịch và kiểm tra trùng

### User Story

Là nhân viên Centre, tôi muốn mỗi lượt phụ huynh tự đặt lịch được EMS đối chiếu với Lead, Contact, Relationship và Enquiry đã có, để không phát sinh hồ sơ trùng.

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-006 | Phụ huynh chọn khung giờ, nhập thông tin phụ huynh, thông tin trẻ, nhu cầu học, ghi chú và gửi; web gửi các thông tin này về EMS.  |
| FR-007 | EMS kiểm tra dữ liệu bắt buộc, định dạng và khung giờ còn trống trước khi kiểm tra trùng.  |
| FR-008 | EMS kiểm tra trùng lần lượt Lead, Contact, Relationship, Enquiry; mỗi bản ghi có kết quả "đã có" (dùng lại) hoặc "chưa có" (tạo mới ở US-003).  |

### Functional Flow - Main

1\. ==Phụ huynh chọn khung giờ, nhập thông tin và gửi. Web gửi thông tin về EMS (FR-006, BR-007).==
2\. ==EMS kiểm tra dữ liệu bắt buộc, định dạng và khung giờ còn ít nhất 1 Slot Available (FR-007, BR-008, VAL-003, VAL-004).==
3\. ==EMS kiểm tra trùng Lead theo thông tin trẻ (FR-008, BR-009).==
4\. ==EMS kiểm tra trùng Contact theo thông tin phụ huynh (FR-008, BR-010).==
5\. ==Lead và Contact đều đã có: EMS kiểm tra Relationship Parent/guardian giữa hai bản ghi (FR-008, BR-011).==
6\. ==Lead đã có: EMS kiểm tra trùng Enquiry của Lead tại Centre của khung giờ (FR-008, BR-012).==
7\. EMS chuyển kết quả kiểm tra sang bước tạo mới hoặc dùng lại hồ sơ (US-003).

### Functional Flow - Alternative

1\. ==Lead chưa có. EMS bỏ qua kiểm tra Relationship và Enquiry; cả hai có kết quả "chưa có" (BR-011, BR-012).==
2\. ==Contact chưa có. EMS bỏ qua kiểm tra Relationship; Relationship có kết quả "chưa có" (BR-011).==

### Functional Flow - Exceptions

1\. ==Thiếu trường bắt buộc hoặc sai định dạng. EMS không kiểm tra trùng, không tạo bản ghi nào; web hiển thị lỗi tại trường (VAL-003).==
2\. ==Khung giờ không còn Slot Available hoặc đã qua giờ bắt đầu tại thời điểm EMS nhận. EMS không tạo bản ghi nào; web hiển thị "Khung giờ đã hết chỗ, vui lòng chọn khung giờ khác." (VAL-004, BR-008).==

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-007 | Thông tin đặt lịch gồm: khung giờ (Centre, ngày, giờ bắt đầu, giờ kết thúc, Visit type); phụ huynh: họ và tên, số điện thoại, email, mã định danh (NRIC / FIN / MyKad / Passport number), mối quan hệ với trẻ; trẻ: first name, last name, ngày sinh; nhu cầu: Preferred Level, Preferred Session, Preferred Start Date; ghi chú. Bắt buộc: khung giờ, họ và tên phụ huynh, số điện thoại phụ huynh, first name và last name của trẻ.  |
| BR-008 | EMS kiểm tra lại khung giờ tại thời điểm nhận theo BR-002, BR-003: khung giờ còn ít nhất 1 Slot Available và chưa qua giờ bắt đầu. Khi hai lượt đặt cùng cần Slot Available cuối cùng của một khung giờ, lượt EMS nhận trước được đặt; lượt sau nhận lỗi hết chỗ.  |
| BR-009 | Lead trùng khi Họ và tên của trẻ cùng Email trùng, hoặc Họ và tên cùng Ngày sinh trùng, theo CRUD Lead. Họ và tên của trẻ ghép từ first name và last name; so sánh không phân biệt hoa thường, bỏ dấu và khoảng trắng đầu cuối; giá trị trống được xem là khác nhau. Lead Inactive và Lead Closed quá ngưỡng loại trừ (hiện tại trên 3 năm) không thuộc tập đối chiếu.  |
| BR-010 | Contact trùng theo CRUD Contact, đối chiếu trên toàn hệ thống: cả hai bản ghi có mã định danh thì đối chiếu mã định danh; nếu một hoặc cả hai bản ghi chưa có mã định danh, đối chiếu đồng thời họ và tên, số điện thoại và email, cả ba phải khớp.  |
| BR-011 | Relationship trùng khi cùng Contact, cùng Lead và cùng loại Parent/guardian, không phân biệt thứ tự hai phía, theo CRUD Relationship. Chỉ kiểm tra khi Lead và Contact đều đã có.  |
| BR-012 | Enquiry trùng khi cùng Lead và khớp toàn bộ Brand, Centre, Preferred Level, Preferred Start Date và Preferred Session, theo CRUD Enquiry. Centre là Centre của khung giờ; Brand xác định từ Centre. Enquiry Inactive và Closed không thuộc tập đối chiếu; giá trị trống được xem là khác nhau. Chỉ kiểm tra khi Lead đã có.  |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-003 | Thiếu khung giờ, họ và tên phụ huynh, số điện thoại phụ huynh, first name hoặc last name của trẻ; email, số điện thoại sai định dạng; ngày sinh, Preferred Start Date không theo dd/mm/yyyy. | EMS không tạo bản ghi; web hiển thị lỗi tại từng trường.  |
| VAL-004 | Khung giờ không còn Slot Available hoặc đã qua giờ bắt đầu. | EMS không tạo bản ghi; web hiển thị "Khung giờ đã hết chỗ, vui lòng chọn khung giờ khác."  |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-167: API-US-002-01 - Thông tin đặt lịch |  |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Khung giờ | Centre, ngày, giờ, Visit type | Có | Từ US-001 | ==VAL-003, VAL-004== | Khung giờ phụ huynh chọn.  |
| Họ và tên phụ huynh | Văn bản | Có | — | ==VAL-003, BR-010== | Dùng kiểm tra trùng Contact.  |
| Số điện thoại phụ huynh | Số điện thoại | Có | — | ==VAL-003, BR-010== | Dùng kiểm tra trùng Contact.  |
| Email phụ huynh | Email | Không | — | ==VAL-003, BR-009, BR-010== | Dùng kiểm tra trùng Lead, Contact.  |
| Mã định danh | Văn bản | Không | — | BR-010 | NRIC / FIN / MyKad / Passport number.  |
| Mối quan hệ với trẻ | Chọn | Không | — | BR-015 | Mother, Father, Legal Guardian, MSF Foster Parent, Head, Children Home, Any Other Caregiver.  |
| First name / Last name của trẻ | Văn bản | Có | — | ==VAL-003, BR-009== | Dùng kiểm tra trùng Lead.  |
| Ngày sinh của trẻ | Ngày dd/mm/yyyy | Không | — | ==VAL-003, BR-009== | Dùng kiểm tra trùng Lead.  |
| Preferred Level | Chọn | Không | — | BR-012 | Infant Care, Playgroup, Pre-Nursery, Nursery, K1, K2.  |
| Preferred Session | Chọn | Không | — | BR-012 | Full Day, Half Day (AM), Half Day (PM), Extended Full Day, Flexi Care 3, Emergency Care.  |
| Preferred Start Date | Ngày dd/mm/yyyy | Không | — | ==VAL-003, BR-012== | —  |
| Ghi chú | Văn bản | Không | — | — | Lưu vào Notes của Lead và Enquiry khi tạo mới. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-002 | Ghi log mỗi lượt đặt lịch: thời điểm, thông tin nhận, kết quả kiểm tra dữ liệu và khung giờ, kết quả kiểm tra trùng Lead, Contact, Relationship, Enquiry (đã có kèm mã bản ghi, hoặc chưa có). |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-008 | Chưa có Lead, Contact nào khớp phụ huynh Anna Tan và trẻ Mia Tan. | Phụ huynh gửi đặt lịch khung 05/01/2027 09:00–09:45 tại C1. | Lead, Contact, Relationship, Enquiry đều có kết quả "chưa có". | ==FR-006, FR-008, BR-009, BR-010, BR-011, BR-012, DATA-002== |
| AC-009 | Đã có Lead Mia Tan, ngày sinh 10/03/2023, trạng thái In progress. | Phụ huynh gửi đặt lịch cho Mia Tan, ngày sinh 10/03/2023, email khác Lead. | Lead có kết quả "đã có" vì Họ và tên cùng Ngày sinh trùng. | ==FR-008, BR-009== |
| AC-010 | Đã có Lead Mia Tan trạng thái Closed 4 năm trước. | Phụ huynh gửi đặt lịch cho Mia Tan khớp Lead. | Lead có kết quả "chưa có" vì Lead Closed quá ngưỡng loại trừ. | BR-009  |
| AC-011 | Đã có Contact Anna Tan với NRIC S1234567A. | Phụ huynh gửi NRIC S1234567A, số điện thoại khác Contact. | Contact có kết quả "đã có" vì mã định danh trùng. | ==FR-008, BR-010== |
| AC-012 | Đã có Contact Anna Tan, chưa có mã định danh. | Phụ huynh gửi cùng họ và tên, số điện thoại nhưng email khác, không có mã định danh. | Contact có kết quả "chưa có" vì email không khớp. | BR-010  |
| AC-013 | Lead Mia Tan có Enquiry New tại C1, Preferred Level K1, Preferred Start Date 01/02/2027, Preferred Session Full Day. | Phụ huynh gửi đặt lịch khung giờ của C1 cho Mia Tan, cùng Level, Start Date, Session. | Enquiry có kết quả "đã có". | ==FR-008, BR-012== |
| AC-014 | ==Như AC-013.== | Phụ huynh gửi Preferred Session Half Day (AM). | Enquiry có kết quả "chưa có" vì Session khác. | BR-012  |
| AC-015 | — | Phụ huynh gửi đặt lịch thiếu số điện thoại phụ huynh. | EMS không kiểm tra trùng, không tạo bản ghi nào; web hiển thị lỗi tại trường số điện thoại. | ==FR-007, VAL-003, BR-007== |
| AC-016 | Khung 05/01/2027 09:00–09:45 tại C1 còn 1 Slot Available. Hai phụ huynh gửi đặt lịch khung này gần như cùng lúc. | EMS xử lý hai lượt đặt. | Lượt EMS nhận trước được đặt; lượt sau không tạo bản ghi nào và web hiển thị "Khung giờ đã hết chỗ, vui lòng chọn khung giờ khác." | ==BR-005, BR-008, VAL-004== |

## 6.3 BBA-167: US-003 - EMS tạo mới hoặc dùng lại Lead, Contact, Relationship và Enquiry

### User Story

Là nhân viên Centre, tôi muốn sau mỗi lượt phụ huynh tự đặt lịch, hồ sơ của trẻ và phụ huynh có đủ Lead, Contact, Relationship và Enquiry đúng quy tắc, để chăm sóc tiếp mà không phải nhập lại.

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-009 | EMS xử lý theo thứ tự Lead → Contact → Relationship → Enquiry: bản ghi "chưa có" thì tạo mới, bản ghi "đã có" thì dùng lại.  |
| FR-010 | Khi dùng lại Lead, Contact, EMS cập nhật theo quy tắc của tài liệu CRUD tương ứng: Reference Log, trạng thái Lead Closed, Centre Sharing.  |

### Functional Flow - Main

1\. ==Lead: "chưa có" thì EMS tạo Lead mới; "đã có" thì dùng Lead hiện có (FR-009, FR-010, BR-013).==
2\. ==Contact: "chưa có" thì EMS tạo Contact mới; "đã có" thì dùng Contact hiện có (FR-009, FR-010, BR-014).==
3\. ==Relationship: "chưa có" thì EMS tạo Relationship Parent/guardian giữa Contact và Lead; "đã có" thì giữ nguyên (FR-009, BR-015).==
4\. ==Enquiry: "chưa có" thì EMS tạo Enquiry mới tại Centre của khung giờ; "đã có" thì dùng Enquiry hiện có (FR-009, BR-016).==
5\. EMS chuyển Enquiry sang bước đặt lịch tham quan (US-004).

### Functional Flow - Alternative

1\. ==Lead dùng lại đang Closed và chưa vượt ngưỡng loại trừ. EMS chuyển Lead từ Closed sang New và ghi Reference Log (BR-013).==
2\. ==Centre của khung giờ chưa có trong Centre Sharing của Lead hoặc Contact dùng lại. EMS thêm Centre vào Centre Sharing (BR-013, BR-014).==
3\. ==Lead chưa có Relationship nào mang vai trò Primary contact. Relationship tạo mới có vai trò Primary contact (BR-015).==

### Functional Flow - Exceptions

1\. ==Một bước tạo hoặc cập nhật lỗi. EMS không giữ lại bản ghi nào đã tạo hoặc cập nhật trong lượt đặt; web hiển thị đặt lịch không thành công (BR-017).==

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-013 | Lead theo CRUD Lead. Tạo mới: thông tin trẻ, Preferred Level, Preferred Session, Preferred Start Date, Notes từ ghi chú; Source Website form, Channel Website; Centre Sharing gồm Centre của khung giờ; trạng thái New; Owner phân bổ theo cấu hình. Dùng lại: không tạo Lead mới; ghi Reference Log với Source, Campaign, Centre của lượt đặt; Lead Closed chưa vượt ngưỡng chuyển sang New, trạng thái khác giữ nguyên; thêm Centre của khung giờ vào Centre Sharing nếu chưa có (BBA-41).  |
| BR-014 | Contact theo CRUD Contact. Tạo mới: họ và tên, số điện thoại, email, mã định danh; Centre là Centre của khung giờ. Dùng lại: không tạo Contact mới, không cập nhật thông tin cá nhân của Contact; thêm Centre của khung giờ vào Centre Sharing nếu chưa có.  |
| BR-015 | Relationship theo CRUD Relationship. Tạo mới: loại Parent/guardian giữa Contact và Lead; Mối quan hệ lấy từ thông tin phụ huynh gửi, không có thì để trống; vai trò Primary contact khi Lead chưa có Relationship Approved mang vai trò này; bật Được theo dõi Children qua app; trạng thái theo cấu hình duyệt, mặc định Approved. Đã có: giữ nguyên, không cập nhật.  |
| BR-016 | Enquiry theo CRUD Enquiry. Tạo mới: thuộc Lead và Centre của khung giờ; trạng thái New; Source Website form, Channel Website; Preferred Level, Preferred Session, Preferred Start Date từ thông tin phụ huynh gửi; Notes từ ghi chú; Owner phân bổ theo cấu hình; gán Customer Journey theo BBA-59. Đã có: dùng Enquiry hiện có, không tạo Enquiry mới.  |
| BR-017 | Các bước của một lượt đặt thực hiện trọn vẹn: một bước lỗi thì EMS không giữ lại Lead, Contact, Relationship, Enquiry, Reference Log, Centre Sharing, lịch tham quan nào được tạo hoặc cập nhật trong lượt đó và không đổi trạng thái Slot.  |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-167: API-US-003-01 - Tạo mới hoặc dùng lại hồ sơ | Không có màn hình; EMS xử lý. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-003 | Lưu Lead, Contact, Relationship, Enquiry, Reference Log và Centre Sharing theo các tài liệu CRUD tương ứng. Ghi log mỗi lượt đặt: bản ghi tạo mới, bản ghi dùng lại kèm mã, thay đổi trạng thái Lead, Centre được thêm vào Centre Sharing. |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-017 | ==Như AC-008.== | EMS xử lý lượt đặt. | EMS tạo Lead Mia Tan (New, Source Website form, Centre Sharing gồm C1), Contact Anna Tan (Centre C1), Relationship Parent/guardian mang vai trò Primary contact và Enquiry New tại C1, theo thứ tự này. | ==FR-009, BR-013, BR-014, BR-015, BR-016, DATA-003== |
| AC-018 | Lead Mia Tan đã có, trạng thái In progress, Centre Sharing gồm C2. | Phụ huynh đặt lịch khung giờ của C1 cho Mia Tan. | EMS không tạo Lead mới; ghi Reference Log; thêm C1 vào Centre Sharing; Lead giữ In progress. | ==FR-010, BR-013== |
| AC-019 | Lead Mia Tan đã có, trạng thái Closed 1 năm trước. | Phụ huynh đặt lịch cho Mia Tan khớp Lead. | EMS dùng Lead hiện có, chuyển Lead sang New và ghi Reference Log. | BR-013  |
| AC-020 | Contact Anna Tan đã có, Centre Sharing gồm C2, email anna@mail.com. | Phụ huynh đặt lịch khung giờ của C1 với thông tin Anna Tan trùng Contact. | EMS không tạo Contact mới, không đổi thông tin của Contact; thêm C1 vào Centre Sharing. | ==FR-010, BR-014== |
| AC-021 | Lead Mia Tan và Contact Anna Tan đã có Relationship Parent/guardian. | Phụ huynh đặt lịch cho Mia Tan với thông tin Anna Tan. | EMS không tạo Relationship mới; Relationship hiện có giữ nguyên. | BR-015  |
| AC-022 | ==Như AC-013.== | EMS xử lý lượt đặt. | EMS không tạo Enquiry mới; dùng Enquiry hiện có ở bước đặt lịch tham quan. | ==FR-009, BR-016== |
| AC-023 | ==Như AC-017 nhưng bước tạo Enquiry lỗi.== | EMS xử lý lượt đặt. | Không còn Lead, Contact, Relationship nào được tạo trong lượt đó; Slot giữ Available; web hiển thị đặt lịch không thành công. | BR-017  |

## 6.4 BBA-167: US-004 - EMS đặt lịch tham quan trên Enquiry và gán Host ngẫu nhiên

### User Story

Là phụ huynh, tôi muốn sau khi gửi thông tin thì lịch tham quan được đặt ngay và tôi biết ngày, giờ tham quan, để đến Centre đúng hẹn.

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-011 | Sau khi có Enquiry, EMS tạo lịch tham quan (Visit) gắn với Enquiry trên một Slot Available của khung giờ phụ huynh đã chọn.  |
| FR-012 | EMS chọn ngẫu nhiên một Slot trong các Slot Available của khung giờ; Host của lịch tham quan là Host của Slot đó.  |
| FR-013 | Slot được chọn chuyển sang Booked; số chỗ còn trống của khung giờ giảm 1.  |
| FR-014 | EMS trả kết quả cho web: thành công kèm Centre, ngày, giờ bắt đầu, giờ kết thúc, Visit type; không thành công kèm lý do. Web hiển thị kết quả cho phụ huynh.  |

### Functional Flow - Main

1\. ==EMS lấy các Slot Available của khung giờ phụ huynh đã chọn (FR-011, BR-002).==
2\. ==EMS chọn ngẫu nhiên một Slot; Host của Slot là Host của lịch tham quan (FR-012, BR-018).==
3\. ==EMS tạo lịch tham quan gắn với Enquiry trên Slot đã chọn; Slot chuyển Booked (FR-011, FR-013, BR-019).==
4\. ==EMS cập nhật Enquiry theo BR-020 (BR-020).==
5\. ==EMS trả kết quả thành công; web hiển thị "Đặt lịch tham quan thành công" kèm Centre, ngày, giờ và Visit type (FR-014).==

### Functional Flow - Alternative

1\. ==Khung giờ chỉ còn 1 Slot Available. EMS dùng Slot đó; sau khi đặt, khung giờ hết chỗ và không còn hiển thị ở US-001 (BR-004, BR-019).==

### Functional Flow - Exceptions

1\. ==Slot được chọn vừa bị lượt đặt khác giữ. EMS chọn ngẫu nhiên Slot Available khác của khung giờ; không còn Slot nào thì EMS không giữ lại bản ghi nào của lượt đặt và web hiển thị "Khung giờ đã hết chỗ, vui lòng chọn khung giờ khác." (BR-008, BR-017, VAL-004).==

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-018 | Phụ huynh không chọn Host. EMS chọn ngẫu nhiên một Slot trong các Slot Available cùng Centre, ngày, giờ bắt đầu, giờ kết thúc và Visit type của khung giờ; mỗi Slot có khả năng được chọn như nhau.  |
| BR-019 | Mỗi Slot chỉ có một lịch tham quan giữ (BBA-63). Slot đã có lịch tham quan giữ chuyển Booked và không còn được tính vào số chỗ còn trống.  |
| BR-020 | Lịch tham quan hiển thị trên tab Visits của Enquiry. Trường Host của Enquiry và của Lead hiển thị Host của lịch tham quan. Enquiry chuyển trạng thái Visit Scheduled.  |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-167: API-US-004-01 - Kết quả đặt lịch |  |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Kết quả (EMS trả) | Thành công / Không thành công | — | — | FR-014 | Thành công: Centre, ngày, giờ bắt đầu, giờ kết thúc, Visit type. Không thành công: lý do, trường lỗi nếu có.  |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-004 | Lưu lịch tham quan: Enquiry, Slot, Centre, ngày, giờ bắt đầu, giờ kết thúc, Visit type, Host, nguồn đặt là trang tự đặt lịch, thời điểm. Cập nhật trạng thái Slot sang Booked và lịch sử đặt của Slot (BBA-64). Ghi log kết quả trả cho web. |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-024 | ==Khung 05/01/2027 09:00–09:45 School tour tại C1 có Slot Available của Host A và Host B. Như AC-017.== | EMS đặt lịch tham quan. | EMS tạo lịch tham quan gắn Enquiry của Mia Tan trên Slot của Host A hoặc Host B, chọn ngẫu nhiên; Slot đó chuyển Booked; khung giờ còn 1 chỗ. | ==FR-011, FR-012, FR-013, BR-018, BR-019, DATA-004== |
| AC-025 | ==Như AC-024 sau khi đặt, Host A được chọn.== | Nhân viên Centre mở Enquiry của Mia Tan. | Tab Visits có lịch tham quan 05/01/2027 09:00–09:45; Host của Enquiry và của Lead là Host A; Enquiry ở trạng thái Visit Scheduled. | BR-020  |
| AC-026 | ==Như AC-025. Phụ huynh khác đặt cùng khung giờ.== | EMS đặt lịch tham quan. | EMS dùng Slot của Host B; khung giờ hết chỗ và không còn hiển thị ở US-001. | ==BR-004, BR-019== |
| AC-027 | ==Như AC-024.== | EMS đặt lịch thành công. | Web hiển thị "Đặt lịch tham quan thành công" kèm C1, 05/01/2027, 09:00–09:45, School tour; không hiển thị Host. | FR-014  |

# 7. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRS này |
|---|---|
| EMS | Hệ thống CRM / SMS của BBA, nơi lưu Slot, Lead, Contact, Relationship, Enquiry, lịch tham quan. |
| Web khách hàng | Trang web công khai của BBA cho phụ huynh tự đặt lịch tham quan. |
| Slot | Một buổi tham quan cụ thể do hệ thống sinh từ Visit Slot Schedule (BBA-63): Centre, ngày, giờ, Visit type, một Host; nhận tối đa một lịch tham quan. |
| Khung giờ | Nhóm các Slot Available cùng Centre, ngày, giờ và Visit type, hiển thị cho phụ huynh chọn. |
| Số chỗ còn trống | Số Slot Available trong một khung giờ. |
| Host | Nhân viên phụ trách buổi tham quan, gắn với Slot. |
| Lịch tham quan (Visit) | Lượt tham quan gắn với một Enquiry và giữ một Slot. |
| Centre Sharing | Danh sách Centre được chia sẻ một Lead hoặc Contact. |
| Reference Log | Bản ghi một lần tiếp nhận gắn với Lead hiện có khi phát hiện Lead trùng. |

# 8. Phụ lục

## 8.1 Thứ tự xử lý khi nhận đặt lịch

| Bước | Đối tượng | Chưa có | Đã có |
|---|---|---|---|
| 1 | Khung giờ | Không còn Slot Available hoặc đã qua giờ: báo lỗi, dừng. | Còn Slot Available: tiếp tục. |
| 2 | Lead | Tạo Lead mới, Centre Sharing gồm Centre của khung giờ. | Dùng Lead hiện có; ghi Reference Log; Closed chưa vượt ngưỡng chuyển New; thêm Centre nếu chưa có. |
| 3 | Contact | Tạo Contact, Centre của khung giờ. | Dùng Contact hiện có, không cập nhật thông tin; thêm Centre nếu chưa có. |
| 4 | Relationship | Tạo Relationship Parent/guardian giữa Contact và Lead. | Giữ nguyên. |
| 5 | Enquiry | Tạo Enquiry New tại Centre của khung giờ. | Dùng Enquiry hiện có. |
| 6 | Lịch tham quan | Chọn ngẫu nhiên một Slot Available của khung giờ; tạo lịch tham quan trên Enquiry; Slot chuyển Booked. | — |
