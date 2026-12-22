Gate Check-in and Check-out

Project: Busy Bees Asia SMS     Module: Attendance App (Kiosk)
Feature: BBA-149 · 4.4.1.03 Handover photo capture; BBA-150 · 4.4.1.04 Authorised pickup verification; BBA-151 · 4.4.1.05 Gate temperature entry

Document ID: BBA-149_BBA-150_BBA-151_Gate_Check_In_Check_Out
Version: 0.1     Status: Pending confirmation     Date: 14/12/2026

Prepared by: Business Analysis     Approved by: Hai Nguyen     Sign-off: BBA

# Functional Requirements Specification — 1. Document Control

| Version | Date | Author | Change Summary | Approval |
|---|---|---|---|---|
| 0.1 | 14/12/2026 | Business Analysis | Gộp BBA-149, BBA-150, BBA-151 thành một tài liệu | Pending confirmation |
| 0.1.1 | 22/12/2026 | Business Analysis | BR-002, DATA-001, AC-005: lưu tên tài khoản user đang đăng nhập thực hiện check-in/check-out thay vì tên nhân viên | Pending confirmation |

# Functional Requirements Specification — 2. Purpose and Background

Tại cổng, nhân viên dùng Attendance App trên iPad để nhận trẻ (check-in) và trả trẻ (check-out). Mỗi lượt điểm danh cần một ảnh bàn giao (BBA-149) và số đo nhiệt độ của trẻ (BBA-151). Khi check-out, nhân viên chỉ giao trẻ cho người có tên trong danh sách người đón đã được duyệt (BBA-150).

Hệ thống lưu ảnh, người đón và số đo vào bản ghi điểm danh, gửi thông báo check-out có tên người đón cho phụ huynh và gửi cảnh báo khi số đo vượt ngưỡng sốt. Phụ huynh xem ảnh bàn giao của con trên Parents App.

# Functional Requirements Specification — 3. Scope

| In Scope | Out of Scope |
|---|---|
| Chụp ảnh bàn giao bắt buộc khi check-in và check-out; đổi camera, xem lại và chụp lại trước khi lưu; hiển thị ảnh bàn giao trên Parents App (BBA-149). Hiển thị danh sách người đón đã được duyệt, chọn người đón khi check-out, lưu tên người đón và gửi trong thông báo check-out (BBA-150). Ghi nhiệt độ bắt buộc ở cả check-in và check-out bằng bộ chọn, nhập tay hoặc nhiệt kế Bluetooth; đánh dấu và thông báo khi vượt ngưỡng sốt (BBA-151). | Nhận diện khuôn mặt (ngoài Phase 1). Check-in, check-out trẻ đi xe buýt. Phụ huynh thêm, xóa người đón trên Parents App và Centre xét duyệt. Người đón tạm thời một lần. Cấu hình ngưỡng sốt trên SMS Web. Hiển thị nhiệt độ cho phụ huynh. Các lần đo nhiệt độ khác trong ngày (Temperature entry trên Teacher App). |

## Related Items

| Item ID / Feature | Requirement Name | Relevance to BBA-149 / BBA-150 / BBA-151 |
|---|---|---|
| BBA-74 | Temperature readings | Quy định ngưỡng sốt theo quốc gia (mặc định 37.5°C), khoảng giá trị hợp lệ và nội dung thông báo sốt mà BBA-151 dùng khi lưu số đo tại cổng. |
| Authorised pickup | Thêm và duyệt người đón | Phụ huynh thêm người đón trên Parents App, Centre Director hoặc School Admin duyệt trên SMS. BBA-150 chỉ đọc danh sách người đón đã duyệt. |
| Parents App · Attendance | Điểm danh của con trên Parents App | Hiển thị ảnh bàn giao ở lượt check-in và check-out (BBA-149) và tên người đón trong thông báo check-out (BBA-150). |
| Void điểm danh | Hủy kết quả điểm danh | Nhân viên gửi yêu cầu hủy bản ghi điểm danh kèm lý do khi cần thay ảnh hoặc sửa bản ghi đã lưu (BBA-149). |
| Teacher App, Centre Director App, SMS | Thông báo | Nhận cảnh báo khi số đo nhiệt độ vượt ngưỡng sốt (BBA-151). |

# Functional Requirements Specification — 4. Actors, Roles and Access

| Actor | Scope | Permissions / Responsibilities |
|---|---|---|
| Nhân viên tại cổng | Trẻ thuộc Centre gắn với iPad tại cổng. | Chụp ảnh bàn giao, chọn người đón đã được duyệt, ghi nhiệt độ khi check-in và check-out. Liên hệ phụ huynh khi người đến đón chưa có tên trong danh sách. |
| Phụ huynh (Guardian) | Con của phụ huynh. | Xem ảnh bàn giao của con trên Parents App. Thêm người đón trên Parents App. Nhận thông báo check-out có tên người đón. |
| Giáo viên lớp, Centre Director | Centre do mình phụ trách. | Nhận thông báo khi số đo của trẻ vượt ngưỡng sốt. Centre Director hoặc School Admin duyệt người đón mới trên SMS. |
| HQ Admin | Theo quốc gia. | Thiết lập ngưỡng sốt cho từng quốc gia. |
| System | Bản ghi điểm danh của trẻ. | Kiểm tra ảnh, người đón và số đo trước khi lưu; lưu bản ghi; gửi thông báo check-out và cảnh báo sốt. |

# Functional Requirements Specification — 5. Feature Overview and Breakdown

| Module | Feature | Description | User Story |
|---|---|---|---|
| Attendance App | Chụp ảnh bàn giao | Mỗi lượt check-in hoặc check-out cần một ảnh bàn giao; ảnh lưu cùng bản ghi điểm danh. | US-001 · BBA-149 |
| Attendance App | Xác minh người đón | Chọn người đón từ danh sách đã được duyệt khi check-out. | US-002 · BBA-150 |
| Attendance App | Nhập nhiệt độ tại cổng | Bắt buộc ghi nhiệt độ khi check-in và check-out; cảnh báo khi vượt ngưỡng. | US-003 · BBA-151 |

# Functional Requirements Specification — 6. Functional Requirements by User Story

## 6.1 BBA-149: US-001 - Chụp ảnh bàn giao

### User Story

Là nhân viên tại cổng, tôi muốn chụp ảnh trẻ cùng người đưa hoặc người đón mỗi lần nhận hoặc trả trẻ để có ảnh đối chiếu khi cần.

### Functional Requirements

| FR ID | Functional Requirements |
|---|---|
| FR-001 | Mỗi lần check-in hoặc check-out cần một ảnh bàn giao. Hệ thống chỉ lưu bản ghi khi đã có ảnh. |
| FR-002 | Hệ thống mở camera để nhân viên chụp ảnh, chụp lại và lưu ảnh. |
| FR-003 | Hệ thống lưu ảnh bàn giao cùng bản ghi điểm danh tương ứng của trẻ. |
| FR-004 | Trên Parents App, phụ huynh có thể xem ảnh bàn giao của con mình ở lượt check-in và lượt check-out. |

### Functional Flow - Main

Chụp ảnh khi check-in hoặc check-out

1. Nhân viên mở thao tác check-in hoặc check-out của trẻ.

2. Nhân viên mở camera và chụp ảnh trẻ cùng người đưa hoặc người đón (FR-001, FR-002).

3. Nhân viên xem ảnh vừa chụp rồi chọn dùng ảnh hoặc chụp lại (FR-002).

4. Nhân viên lưu lượt check-in hoặc check-out. Hệ thống lưu ảnh cùng bản ghi điểm danh tương ứng (FR-003, BR-001).

5. Phụ huynh xem ảnh bàn giao của con trên Parents App (FR-004, BR-003).

### Functional Flow - Alternative

1. Nhân viên chuyển giữa camera trước và camera sau trước khi chụp (FR-002).

### Functional Flow - Exceptions

1. Chưa có ảnh: hệ thống yêu cầu chụp ảnh trước khi lưu lượt check-in hoặc check-out (FR-001, VAL-001).

### Business Rules

| BR ID | Rule |
|---|---|
| BR-001 | Mỗi lượt check-in hoặc check-out lưu một ảnh bàn giao và thời điểm thực hiện lượt đó. |
| BR-002 | Hệ thống lưu tên tài khoản user đang đăng nhập thực hiện check-in hoặc check-out vào bản ghi điểm danh, không lưu tên nhân viên, vì Attendance App có thể chỉ dùng một tài khoản chung. Parents App không hiển thị thông tin người thực hiện. |
| BR-003 | Phụ huynh chỉ được xem ảnh bàn giao của con mình. |
| BR-004 | Sau khi lưu, nhân viên không sửa hoặc xóa được bản ghi điểm danh hay ảnh đi kèm. Nếu cần hủy bản ghi, nhân viên gửi yêu cầu hủy kèm lý do qua chức năng hủy (void) kết quả điểm danh. |

### Validation Rules

| VAL ID | Condition | System Response |
|---|---|---|
| VAL-001 | Nhân viên chọn lưu lượt check-in hoặc check-out khi chưa có ảnh. | Hệ thống yêu cầu chụp ảnh trước khi lưu và giữ lượt điểm danh ở trạng thái chưa lưu. |

### UI References

*Lưu ý: UX/UI hiện tại mang tính tham khảo, chưa chốt.*

| Screen ID / Version | Reference / Link |
|---|---|
| BBA-149: UI-US-001-01 - Chụp ảnh bàn giao | https://bba-attendance-visitor.lovable.app/ |

### UI Components / Field Specification

| Field / Component | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Camera | Màn hình chụp | Có | — | FR-002 | Chụp ảnh, đổi camera trước hoặc sau, chụp lại và lưu. |
| Ảnh bàn giao | Ảnh | Có | — | FR-001, VAL-001 | Cho nhân viên xem ảnh đã chụp trước khi lưu. |

### Data and Audit

| ID | Requirement |
|---|---|
| DATA-001 | Lưu ảnh bàn giao kèm bản ghi điểm danh tương ứng: trẻ, ngày, loại lượt (check-in hoặc check-out), thời điểm thực hiện và tên tài khoản user đang đăng nhập thực hiện check-in hoặc check-out. |

### Acceptance Criteria

| AC ID | Given | When | Then | Related Rules |
|---|---|---|---|---|
| AC-001 | Emma chưa có bản ghi check-in. | Nhân viên chọn lưu check-in khi chưa chụp ảnh. | Hệ thống yêu cầu chụp ảnh trước khi lưu. | FR-001, VAL-001 |
| AC-002 | Nhân viên đã chụp ảnh nhưng ảnh bị mờ. | Nhân viên chụp lại ảnh rồi lưu. | Bản ghi check-in lưu ảnh mới. | FR-002, BR-001 |
| AC-003 | Emma đã check-out lúc 17:30 và có ảnh bàn giao. | Mẹ Emma mở mục Attendance trên Parents App. | Mẹ Emma thấy ảnh bàn giao lúc check-out của Emma. Quyền xem ảnh giới hạn ở con mình. | FR-003, FR-004, BR-003, DATA-001 |
| AC-004 | Bản ghi check-in của Emma đã được lưu. | Nhân viên muốn thay ảnh bàn giao. | Ảnh và bản ghi đã lưu không sửa hoặc xóa được. Nhân viên gửi yêu cầu hủy bản ghi kèm lý do. | BR-004 |
| AC-005 | Nhân viên dùng tài khoản chung của Centre để check-in Emma. | Mẹ Emma xem lượt check-in trên Parents App. | Parents App không hiển thị thông tin người thực hiện. Bản ghi điểm danh lưu tên tài khoản chung đang đăng nhập khi check-in. | BR-002 |

## 6.2 BBA-150: US-002 - Xác minh người đón khi check-out

### User Story

Là nhân viên tại cổng, tôi muốn đối chiếu người đến đón với danh sách đã được duyệt để giao trẻ đúng người.

### Functional Requirements

| FR ID | Functional Requirements |
|---|---|
| FR-005 | Khi nhân viên mở check-out, hệ thống hiển thị danh sách người đón đã được duyệt của trẻ. Mỗi người có ảnh, họ tên và mối quan hệ với trẻ. |
| FR-006 | Hệ thống chỉ cho nhân viên chọn người đón từ danh sách đã được duyệt của trẻ. |
| FR-007 | Hệ thống lưu tên người đón vào bản ghi check-out và đưa tên này vào thông báo check-out gửi phụ huynh. |

### Functional Flow - Main

Chọn người đón khi check-out

1. Nhân viên mở màn hình check-out của trẻ.

2. Hệ thống hiển thị danh sách người đón đã được duyệt của trẻ (FR-005, BR-006).

3. Nhân viên đối chiếu người đến đón với ảnh trong danh sách, rồi chọn đúng người (FR-006, BR-005).

4. Nhân viên hoàn tất check-out. Hệ thống lưu tên người đón vào bản ghi và gửi thông báo cho phụ huynh (FR-007, BR-008).

### Functional Flow - Alternative

1. Người đến đón chưa có tên trong danh sách: nhân viên dừng check-out và Centre gọi phụ huynh. Phụ huynh bổ sung người đón trên Parents App, sau đó Centre xét duyệt. Khi người đón đã được duyệt và xuất hiện trong danh sách, nhân viên mới chọn người đó để tiếp tục check-out (BR-007).

### Functional Flow - Exceptions

1. Trẻ chưa có người đón nào được duyệt: hệ thống không cho hoàn tất check-out. Centre liên hệ phụ huynh, bổ sung thông tin và xét duyệt như ở luồng thay thế (BR-005, BR-007).

### Business Rules

| BR ID | Rule |
|---|---|
| BR-005 | Nhân viên chỉ giao trẻ cho người thuộc danh sách đã được duyệt của trẻ. Mỗi lượt đón áp dụng cùng quy tắc này. |
| BR-006 | Danh sách chỉ hiển thị người đón ở trạng thái đã duyệt. Người đang chờ duyệt, bị từ chối hoặc đã bị xóa đều nằm ngoài danh sách chọn. |
| BR-007 | BBA không áp dụng cơ chế cho phép đón ngoại lệ (override). Nếu người đến đón chưa có tên trong danh sách, Centre liên hệ phụ huynh để phụ huynh điền đủ thông tin người đó. Người này chỉ được đón trẻ sau khi Centre duyệt. |
| BR-008 | Thông báo check-out gửi phụ huynh hiển thị tên người đón. Tên nhân viên tại cổng không xuất hiện trong thông báo. |

### Validation Rules

| VAL ID | Condition | System Response |
|---|---|---|
| VAL-002 | Nhân viên chọn hoàn tất check-out khi chưa chọn người đón. | Hệ thống yêu cầu chọn một người đón trong danh sách trước khi lưu check-out. |

### UI References

*Lưu ý: UX/UI hiện tại mang tính tham khảo, chưa chốt.*

| Screen ID / Version | Reference / Link |
|---|---|
| BBA-150: UI-US-002-01 - Xác minh người đón khi check-out | https://bba-attendance-visitor.lovable.app/ |

### UI Components / Field Specification

| Field / Component | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Danh sách người đón | Danh sách chọn | Có | Người đón đã được duyệt của trẻ | FR-005, BR-006 | Hiển thị ảnh, họ tên và mối quan hệ với trẻ. |
| Người đón | Chọn | Có | Chưa chọn | FR-006, VAL-002 | Chọn một người trong danh sách người đón đã được duyệt. |

### Data and Audit

| ID | Requirement |
|---|---|
| DATA-002 | Lưu người đón đã chọn vào bản ghi check-out. |

### Acceptance Criteria

| AC ID | Given | When | Then | Related Rules |
|---|---|---|---|---|
| AC-006 | Mẹ và bà ngoại của Emma đều đã được duyệt làm người đón. | Nhân viên mở màn hình check-out của Emma. | Danh sách hiển thị mẹ và bà ngoại của Emma, kèm ảnh, họ tên và mối quan hệ với Emma. | FR-005, BR-006 |
| AC-007 | Phụ huynh vừa thêm cô giúp việc vào danh sách người đón và Centre chưa duyệt. | Nhân viên mở màn hình check-out của Emma. | Cô giúp việc không xuất hiện trong danh sách chọn. | BR-006 |
| AC-008 | Một người chưa có tên trong danh sách đến đón Emma. | Nhân viên làm thủ tục check-out cho Emma. | Nhân viên không chọn được người này và không có thao tác đón ngoại lệ. Centre gọi phụ huynh để bổ sung thông tin, sau đó Centre xét duyệt người đón. | FR-006, BR-005, BR-007 |
| AC-009 | Bà ngoại đến đón Emma. | Nhân viên chọn bà ngoại trong danh sách và hoàn tất check-out. | Bản ghi check-out lưu tên bà ngoại. Mẹ Emma nhận thông báo có tên bà ngoại và không có tên nhân viên. | FR-007, BR-008, DATA-002 |
| AC-010 | Nhân viên chưa chọn người đón. | Nhân viên chọn hoàn tất check-out. | Hệ thống yêu cầu chọn người đón và lượt check-out chưa được lưu. | VAL-002 |

## 6.3 BBA-151: US-003 - Nhập nhiệt độ tại cổng

### User Story

Là nhân viên tại cổng, tôi muốn ghi nhanh nhiệt độ của trẻ khi đến và khi về để giáo viên và Centre Director được báo khi số đo vượt ngưỡng.

### Functional Requirements

| FR ID | Functional Requirements |
|---|---|
| FR-008 | Hệ thống yêu cầu ghi nhiệt độ của trẻ để hoàn tất check-in. |
| FR-009 | Hệ thống yêu cầu ghi nhiệt độ của trẻ để hoàn tất check-out tại cổng. |
| FR-010 | Khi số đo vượt ngưỡng sốt, hệ thống hiển thị số đo màu đỏ và gửi thông báo cho giáo viên và Centre Director. |

### Functional Flow - Main

Ghi nhiệt độ khi check-in hoặc check-out

1. Nhân viên mở check-in hoặc check-out cho trẻ. Hệ thống yêu cầu ghi nhiệt độ (FR-008, FR-009).

2. Nhân viên chọn một mức trên bộ chọn, nhập tay hoặc dùng số đo từ nhiệt kế Bluetooth (BR-010, BR-011, VAL-004).

3. Nhân viên chọn lưu. Nếu số đo vượt ngưỡng sốt, hệ thống hiển thị số đo màu đỏ và gửi thông báo (FR-010, BR-012).

### Functional Flow - Exceptions

1. Chưa có số đo: hệ thống yêu cầu nhập nhiệt độ trước khi lưu check-in hoặc check-out (FR-008, FR-009, VAL-003).

2. Số đo ngoài khoảng 36.0–40.0°C hoặc không theo bước 0.1°C: hệ thống không lưu (VAL-004).

### Business Rules

| BR ID | Rule |
|---|---|
| BR-009 | Attendance App ghi nhiệt độ của trẻ ở cả hai lượt tại cổng. Mỗi lần đo lưu giờ đo, giá trị và lượt đo tương ứng (check-in hoặc check-out). |
| BR-010 | Bộ chọn mặc định ở mức 36.5°C. Nhân viên chọn một mức khác trong khoảng 36.0–40.0°C hoặc nhập trực tiếp một giá trị. Bộ chọn không hiển thị sẵn danh sách mức chọn nhanh. |
| BR-011 | Nếu nhiệt kế Bluetooth đã ghép nối, hệ thống tự điền số đo. Nhân viên sửa được giá trị này trước khi lưu. |
| BR-012 | Ngưỡng sốt được thiết lập theo từng quốc gia, mặc định 37.5°C. Số đo cao hơn ngưỡng thì hệ thống hiển thị số đo màu đỏ và gửi thông báo cho giáo viên và Centre Director qua Teacher App và Centre Director App, đồng thời hiển thị thông báo trên SMS (nội dung ở mục 8.1). |
| BR-013 | Dùng màu đỏ cho các trường hợp cần người xử lý, chẳng hạn số đo nhiệt độ vượt ngưỡng. |
| BR-014 | Giá trị hợp lệ nằm trong khoảng 36.0–40.0°C, tính theo bước 0.1°C. |

### Validation Rules

| VAL ID | Condition | System Response |
|---|---|---|
| VAL-003 | Nhân viên chọn lưu check-in hoặc check-out khi chưa có số đo. | Hệ thống yêu cầu nhập nhiệt độ trước khi lưu. |
| VAL-004 | Giá trị nhập tay nằm ngoài khoảng 36.0–40.0°C hoặc không theo bước 0.1°C. | Hệ thống không lưu lượt điểm danh và hiển thị thông báo lỗi ở mục 8.2. |

### UI References

*Lưu ý: UX/UI hiện tại mang tính tham khảo, chưa chốt.*

| Screen ID / Version | Reference / Link |
|---|---|
| BBA-151: UI-US-003-01 - Nhập nhiệt độ tại cổng | https://bba-attendance-visitor.lovable.app/ |

### UI Components / Field Specification

| Field / Component | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Nhiệt độ | Bộ chọn số | Có khi check-in và check-out | Mặc định 36.5°C | BR-010, BR-014, VAL-003, VAL-004 | Chọn một mức trong khoảng 36.0–40.0°C hoặc chọn Enter manually để nhập tay, theo bước 0.1°C. |
| Enter manually | Thao tác | — | — | BR-010 | Cho phép nhập số đo bằng tay. |
| Lượt đo | Hiển thị | — | Theo thao tác | BR-009 | Hệ thống tự ghi lượt đo theo thao tác đang thực hiện: check-in hoặc check-out. |
| Nhãn cảnh báo sốt | Nhãn | — | Ẩn | BR-012, BR-013 | Hiển thị màu đỏ khi số đo vượt ngưỡng. |

### Data and Audit

| ID | Requirement |
|---|---|
| DATA-003 | Mỗi lần đo lưu thông tin trẻ, ngày đo, giờ đo, giá trị và lượt đo tương ứng (check-in hoặc check-out). |

### Acceptance Criteria

| AC ID | Given | When | Then | Related Rules |
|---|---|---|---|---|
| AC-011 | Nhân viên đang check-in cho Emma. | Nhân viên chọn lưu khi chưa nhập nhiệt độ. | Hệ thống yêu cầu nhập nhiệt độ trước khi lưu. | FR-008, VAL-003 |
| AC-012 | Nhân viên mở phần nhập nhiệt độ. | Nhân viên xem các lựa chọn trên bộ chọn. | Bộ chọn mặc định ở 36.5°C, chọn được mọi mức từ 36.0 đến 40.0°C theo bước 0.1°C và có nút Enter manually; không có danh sách mức chọn nhanh. | BR-010 |
| AC-013 | Nhiệt kế Bluetooth tự điền 36.9°C. | Nhân viên sửa số đo thành 37.0°C rồi lưu. | Hệ thống lưu giá trị 37.0°C. | BR-011 |
| AC-014 | Ngưỡng sốt của Singapore là 37.5°C. | Nhân viên nhập 37.8°C cho Emma, lớp Nursery 2. | Hệ thống hiển thị số đo màu đỏ. Giáo viên và Centre Director nhận thông báo “Emma – Nursery 2 has a temperature above the fever threshold of 37.5°C. Current temperature: 37.8°C.” | FR-010, BR-012, BR-013 |
| AC-015 | Emma đã check-in lúc 08:10 với số đo 36.6°C. | Lúc 17:30, nhân viên check-out cho Emma và nhập 36.8°C. | Hệ thống lưu hai lần đo riêng: check-in 08:10 ghi 36.6°C, check-out 17:30 ghi 36.8°C. | FR-009, BR-009, DATA-003 |
| AC-016 | Nhân viên đang check-out cho Emma. | Nhân viên chọn lưu khi chưa nhập nhiệt độ. | Hệ thống yêu cầu nhập nhiệt độ trước khi lưu. | FR-009, VAL-003 |
| AC-017 | Ngưỡng sốt đã cấu hình là 37.5°C. | Nhân viên nhập số đo 37.5°C cho Emma. | Số đo giữ màu thông thường và hệ thống không gửi thông báo. | BR-012 |
| AC-018 | Nhân viên chọn nhập nhiệt độ bằng tay. | Nhân viên nhập 41.0°C rồi chọn lưu. | Hệ thống không lưu lượt điểm danh và hiển thị “Check the temperature: it must be between 36.0 and 40.0 °C, in steps of 0.1.” | BR-014, VAL-004 |

# Functional Requirements Specification — 7. Glossary

| Term | Definition in This FRS |
|---|---|
| Bản ghi điểm danh | Bản ghi cho một lượt check-in hoặc check-out của trẻ trong ngày, gồm ảnh bàn giao, người đón (khi check-out) và số đo nhiệt độ. |
| Ảnh bàn giao | Ảnh chụp trẻ cùng người đưa khi check-in hoặc cùng người đón khi check-out. |
| Người đón đã duyệt | Người được phụ huynh thêm trên Parents App và được Centre Director hoặc School Admin duyệt. |
| Override | Cơ chế cho phép người ngoài danh sách đã duyệt đón trẻ trong trường hợp ngoại lệ. BBA không áp dụng cơ chế này. |
| Ngưỡng sốt | Mức nhiệt độ dùng để xác định khi nào hệ thống cảnh báo sốt. Chỉ số đo cao hơn mức này mới kích hoạt cảnh báo. Thiết lập theo từng quốc gia, mặc định 37.5°C. |
| Lượt đo | Lượt điểm danh gắn với số đo tại cổng: check-in khi trẻ đến, check-out khi trẻ về. |

# Functional Requirements Specification — 8. Appendix

## 8.1 Notifications

| Notification | Content |
|---|---|
| Thông báo check-out gửi phụ huynh | Có tên người đón và giờ check-out; không có tên nhân viên tại cổng (BR-008). |
| Cảnh báo sốt gửi giáo viên và Centre Director | {{Child Name}} – {{Class Name}} has a temperature above the fever threshold of {{X}}°C. Current temperature: {{Y}}°C. |

## 8.2 Error messages

Khi dữ liệu không đạt quy tắc kiểm tra ở mục 6, thông báo lỗi hiển thị ngay dưới trường cần sửa trên màn check-in hoặc check-out.

| Condition | Error message |
|---|---|
| Chưa chụp ảnh bàn giao (VAL-001) | Yêu cầu chụp ảnh trước khi lưu; lượt điểm danh chưa được lưu. |
| Chưa chọn người đón (VAL-002) | Yêu cầu chọn một người đón trong danh sách trước khi lưu check-out. |
| Chưa nhập nhiệt độ (VAL-003) | Yêu cầu nhập nhiệt độ trước khi lưu. |
| Nhiệt độ ngoài khoảng hoặc sai bước (VAL-004) | Check the temperature: it must be between 36.0 and 40.0 °C, in steps of 0.1. |
