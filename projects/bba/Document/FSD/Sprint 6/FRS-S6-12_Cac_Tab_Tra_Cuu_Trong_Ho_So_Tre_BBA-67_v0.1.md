Functional Requirements Specification

**[FRS-S6-12] Các tab tra cứu trong hồ sơ trẻ**

Dự án: Busy Bees Asia SMS Module: Children & families › Child record Tính năng: BBA-67 · 3.1.1.02 Child record tabs: Enrolment, Enrichment, Attendance, Finance, Communication (read views)

Mã tài liệu: FRS-S6-12_BBA-67 Phiên bản: 0.1 Trạng thái: Chờ xác nhận Ngày: 18/12/2026

Người soạn: Business Analysis Người duyệt: Hai Nguyen Xác nhận: BBA

# 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 18/12/2026 | Business Analysis | Tạo tài liệu | Chờ xác nhận |

# 2. Mục tiêu và bối cảnh

Hồ sơ trẻ gom về một chỗ những gì các module khác ghi nhận về trẻ, để giáo viên và nhân viên Centre, HQ xem nhanh thông tin của trẻ và trả lời phụ huynh mà không phải mở từng module. Tài liệu mô tả mỗi tab hiển thị thông tin gì và dữ liệu lấy từ module nào. Các tab chỉ hiển thị, không có thao tác sửa; muốn thay đổi thì mở màn của module sở hữu qua liên kết trên tab.

# 3. Phạm vi

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| ==**- Tab Enrolment:** thông tin ghi danh của trẻ: mỗi lần ghi danh và mỗi thay đổi sau ghi danh (tạm nghỉ, thôi học, chuyển Centre, chuyển lớp, tốt nghiệp) là một dòng, mới nhất trước; chỉ xem. **- Tab Enrichment:** các lớp enrichment của trẻ, gồm lớp đang học và đã kết thúc (tên lớp, chương trình, lịch học, trainer, ngày bắt đầu, ngày kết thúc, trạng thái); chỉ xem, muốn thay đổi thì vào Learning › Enrichment. **- Tab Attendance:** thông tin điểm danh của trẻ theo từng ngày — Present / Absent / On leave, giờ check-in, giờ check-out, nhiệt độ, nhãn Fever và Temperature alert trong ngày, loại nghỉ phép; chỉ xem, muốn sửa hoặc void thì vào Daily Operations › Child attendance. **- Tab Finance:** tóm tắt cách trả phí, việc cần xử lý, payment và chi tiết payment (hoá đơn, giao dịch), công nợ, lịch thanh toán, tài khoản GIRO / CDA, trợ cấp và cảnh báo trợ cấp, giảm giá, đặt cọc; chỉ xem. **- Tab Communication:** Announcements, Messages, Inquiries, Surveys & consents và Notifications (phụ huynh thấy gì, việc còn phải làm). Liên kết sang màn module, quyền xem, trạng thái rỗng.== | Các thao tác sửa, tạo, gửi (thuộc module sở hữu). Header và tab Overview Tab Guardians, Health, Documents, History Xem dưới góc nhìn phụ huynh Báo cáo và xuất dữ liệu của từng module.  |

## Các item liên quan

| Mã item / Tính năng | Tên yêu cầu | Liên quan tới BBA-67 |
|---|---|---|
| BBA-66 · 3.1.1.01 | Child record – Overview | Khung hồ sơ trẻ, header, tab Overview, quyền mở hồ sơ. |
| BBA-142 · 3.7.2.01 | Temporary withdrawal | Ghi nhận tạm nghỉ của trẻ. Tab Enrolment hiển thị trạng thái Temporary withdrawal và dòng tạm nghỉ; tab Attendance không có dòng cho các ngày trẻ tạm nghỉ. |
| BBA-137 – BBA-141 · 3.7.1.01 – 3.7.1.06 | Withdrawal | Ghi nhận thôi học: ngày học cuối, lý do rời. Tab Enrolment hiển thị trạng thái Withdrawn và dòng thôi học; lớp enrichment của trẻ kết thúc vào ngày học cuối. |
| BBA-143 · 3.7.2.03 | Graduation – mass mode | Ghi nhận tốt nghiệp. Tab Enrolment hiển thị trạng thái Graduated và dòng tốt nghiệp. |
| BBA-74 · 3.2.1.02 | Temperature readings | ==Ghi nhận các lần đo nhiệt độ trong ngày và ngưỡng sốt. Tab Attendance hiển thị nhiệt độ, nhãn Fever và Temperature alert.== |
| BBA-149, BBA-150, BBA-151 · 4.4.1.03 – 4.4.1.05 | Handover photo, pickup verification, gate temperature entry | ==Check-in, check-out tại cổng trên Attendance App: ảnh bàn giao, chọn người đón đã duyệt, nhập nhiệt độ khi check-in và check-out. Tab Attendance hiển thị giờ check-in, giờ check-out và nhiệt độ.== |
| BBA-77 · 3.2.1.07 | Attendance correction with reason | ==Sửa và void bản ghi điểm danh có lý do. Tab Attendance hiển thị dữ liệu sau khi sửa; bản ghi đã void không hiển thị và không tính là ngày đi học.== |
| BBA-113 · 3.2.2.01 | Subsidy compliance alert | ==Cài đặt và điều kiện cảnh báo trẻ chưa đủ số ngày đi học để giữ trợ cấp. Tab Finance hiển thị cảnh báo trợ cấp ở đầu tab.== |
| BBA-80 · 3.6.7.01 | Payment schedule – edit per child | ==Payment template (Bill to) và payment schedule của trẻ. Tab Finance hiển thị Bill to và Payment schedule.== |
| BBA-132, BBA-133, BBA-135, BBA-136 | Invoice confirm, email, delete and void | ==Trạng thái hoá đơn và trạng thái thanh toán. Tab Finance hiển thị hoá đơn trong chi tiết payment và tính số còn nợ.== |
| BBA-86 · 3.6.8.03 | Discount – approve / reject | Giảm giá đã gán cho trẻ và trạng thái. Tab Finance hiển thị khối Discounts. |
| BBA-89 · 3.6.9.01, BBA-91 · 3.6.9.03 | GIRO mandate list, GIRO mandate status | ==Tài khoản GIRO của trẻ và trạng thái. Tab Finance hiển thị nhóm GIRO and CDA accounts và liên kết sang màn GIRO accounts.== |
| BBA-95 · 3.6.9.07 | Subsidy per child | ==Trợ cấp của trẻ. Tab Finance hiển thị nhóm Subsidies; sửa trợ cấp làm ở màn Subsidy per child.== |

# 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | 5 tab |
|---|---|---|
| HQ Admin | Mọi Centre. | Thấy đủ 5 tab, mọi dữ liệu. |
| HQ Enrolment | Mọi Centre. | Enrolment, Enrichment, Attendance, Communication; Finance theo quyền |
| HQ Finance | Mọi Centre. | Thấy đủ 5 tab; trọng tâm Finance. |
| Centre Director, School Admin | Centre của mình. | Thấy đủ 5 tab. |
| Teacher | Lớp của mình. | Enrolment, Enrichment, Attendance, Communication (Class thread lớp mình, Group chat mình tham gia, inquiry được giao; không thấy Private chat Centre Director – phụ huynh); không thấy Finance |
| Enrichment Trainer | Lớp enrichment của mình. | Chỉ Enrichment |
| System | Toàn hệ thống. | Đọc dữ liệu module, tính tóm tắt, áp quyền, ẩn hoặc che trường được bảo vệ. |

**Quy tắc chung:** quyền theo khu vực, quyền đặc biệt và trường được bảo vệ (Hidden / Masked / Read / Edit), điều không được làm thì không hiển thị ; HQ thấy trẻ mọi Centre, nhân viên Centre thấy trẻ Centre mình, Teacher thấy trẻ lớp mình .

# 5. Tổng quan và phân rã tính năng

| **Tab** | **Chức năng** | **Module sở hữu** | **User Story** |
|---|---|---|---|
| **Enrolment** | Thông tin ghi danh: mỗi lần ghi danh và mỗi thay đổi một dòng, trạng thái Đang học / Nghỉ học; chỉ xem. | Enrolment; Joining & Leaving | US-001 |
| **Enrichment** | Các lớp enrichment của trẻ: lớp, lịch học, trainer, ngày bắt đầu, ngày kết thúc, trạng thái; chỉ xem. | Learning › Enrichment | US-002 |
| **Attendance** | ==Thông tin điểm danh theo ngày: Present / Absent / On leave, giờ check-in, giờ check-out, nhiệt độ, nhãn Fever, Temperature alert, loại nghỉ phép; chỉ xem.== | Daily Operations › Child attendance | US-003  |
| **Finance** | ==Tóm tắt, việc cần xử lý, payment và chi tiết payment, công nợ, lịch thanh toán, GIRO / CDA, trợ cấp và cảnh báo trợ cấp, giảm giá, đặt cọc; chỉ xem.== | Fees & Payments | US-004  |
| **Communication** | Announcements, Messages, Inquiries, Surveys & consents, Notifications. | Communication | US-005 |

# 6. Yêu cầu chức năng theo User Story

## 6.1 BBA-67: US-001 - Tab Enrolment: thông tin ghi danh của trẻ

### User Story

Là Teacher, tôi muốn xem nhanh trẻ đã ghi danh ở Centre, lớp, chương trình nào, từ ngày nào và sau đó có thay đổi gì (tạm nghỉ, thôi học, chuyển Centre, chuyển lớp, tốt nghiệp), để nắm tình hình của trẻ và trả lời phụ huynh mà không phải mở Enrolment hay Joining & leaving.

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Tab Enrolment chỉ hiển thị, không có thao tác sửa, tạo hay bắt đầu case; gồm một bảng "Thông tin ghi danh". Dữ liệu lấy từ Enrolment, Joining & leaving và Classes. Tab không hiển thị lịch sử thay đổi dữ liệu. |
| FR-002 | Thông tin ghi danh: mỗi lần ghi danh và mỗi thay đổi sau ghi danh (tạm nghỉ, thôi học, chuyển Centre, chuyển lớp, tốt nghiệp) là một dòng, mới nhất trước. Dòng thay đổi ghi thông tin của trẻ sau thay đổi, ngày bắt đầu là ngày hiệu lực. Ô chưa có giá trị hiển thị "—". |
| FR-003 | Trẻ chưa sinh: dòng ghi danh hiển thị thêm ngày dự sinh. |
| FR-004 | Chọn một dòng thì mở màn tương ứng: dòng ghi danh mở màn ghi danh trong Enrolment; dòng chuyển lớp mở màn của Classes; dòng tạm nghỉ, thôi học, chuyển Centre, tốt nghiệp mở màn tương ứng trong Joining & leaving. |

### Functional Flow - Main

1\. Người dùng mở hồ sơ trẻ và chọn tab Enrolment (FR-001).
2\. Hệ thống hiển thị bảng Thông tin ghi danh, mới nhất trước (FR-002).
3\. Người dùng chọn một dòng để mở màn của module sở hữu (FR-004).

### Functional Flow - Alternative

1\. Trẻ đã ghi danh nhưng chưa tới ngày bắt đầu học: trạng thái Đang học kèm ngày bắt đầu học (FR-002; BR-001).
2\. Trẻ chưa sinh: dòng ghi danh có ngày dự sinh (FR-003).
3\. Trẻ đã thôi học hoặc tốt nghiệp: tab vẫn hiển thị đủ các dòng; dòng mới nhất có trạng thái Nghỉ học (FR-002; BR-003; BR-004).
4\. Trẻ ghi danh lại sau khi thôi học, chuyển Centre hoặc chuyển lớp: bảng có thêm một dòng mới ở trên cùng; dòng cũ giữ nguyên (FR-002; BR-003).

### Functional Flow - Exceptions

1\. Không có. Tab chỉ hiển thị; quyền mở hồ sơ trẻ theo Child record – Overview (BBA-66).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-001 | Trẻ có trạng thái Đang học ngay khi ghi danh được xác nhận, kể cả khi chưa tới ngày bắt đầu học; ngày bắt đầu học vẫn hiển thị. |
| BR-002 | Mọi thay đổi sau ghi danh (tạm nghỉ, thôi học, chuyển Centre, tốt nghiệp) thuộc Joining & leaving; chuyển lớp thuộc Classes; tab Enrolment chỉ hiển thị. |
| BR-003 | Mỗi lần ghi danh và mỗi thay đổi sau ghi danh là một dòng riêng; ghi danh lại, chuyển Centre, chuyển lớp tạo dòng mới, dòng cũ không bị ghi đè hay xóa; trẻ đã thôi học, tốt nghiệp vẫn xem được. |
| BR-004 | Trạng thái của dòng: Đang học khi trẻ đang ghi danh và học tại Centre (kể cả trước ngày bắt đầu học); Nghỉ học khi trẻ tạm nghỉ, thôi học hoặc tốt nghiệp. |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-67: UI-US-001-01 - Tab Enrolment | . |

### UI Components / Field Specification

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Thông tin ghi danh | Bảng | Có | Mới nhất trước | — | FR-002; FR-003; BR-004; chọn một dòng mở màn của module sở hữu (FR-004). |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-001 | Tab đọc từ Enrolment: mỗi lần ghi danh (Centre, level, lớp, programme, ngày ghi danh, ngày bắt đầu học, ngày học cuối, lý do rời); từ hồ sơ trẻ: ngày dự sinh; từ Joining & leaving: tạm nghỉ, thôi học, chuyển Centre, tốt nghiệp (ngày hiệu lực, Centre mới, ngày học cuối, lý do rời); từ Classes: chuyển lớp (lớp mới, ngày hiệu lực). Tab không ghi dữ liệu. |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-001 | Ethan được ghi danh ở Small Wonder Tampines ngày 2025-11-24, bắt đầu học 2026-01-05, N2 · Sunbeams, Full day | Teacher mở tab Enrolment | Thông tin ghi danh có 1 dòng với đủ Centre, level, lớp, programme, 2 ngày, ngày học cuối "—" và trạng thái Đang học; không có nút sửa hay bắt đầu case | FR-001; FR-002; DATA-001 |
| AC-002 | ghi danh của Chloe được xác nhận ngày 2026-11-11, ngày bắt đầu học 2027-01-04 | Teacher mở tab Enrolment ngày 2026-11-12 | trạng thái Đang học, ngày bắt đầu học 2027-01-04 | FR-002; BR-001 |
| AC-003 | trẻ chưa sinh, ngày dự sinh 2027-01-15, đã ghi danh infant care | Teacher mở tab Enrolment | dòng ghi danh có ngày dự sinh 2027-01-15 | FR-003 |
| AC-004 | Mia Wong thôi học, ngày học cuối 2026-06-30 | Teacher mở tab Enrolment của Mia | dòng thôi học ở trên cùng với ngày học cuối 2026-06-30, lý do rời trường và trạng thái Nghỉ học | FR-002; BR-003; BR-004 |
| AC-005 | Ethan có trạng thái Đang học | Teacher mở tab Enrolment | không có thao tác đổi trạng thái hay bắt đầu case trên tab | BR-002 |
| AC-006 | Mia có dòng thôi học | người dùng chọn dòng đó | màn tương ứng của Joining & leaving mở | FR-004 |
| AC-007 | Mia thôi học ở Small Wonder Tampines, ngày học cuối 2026-06-30, rồi ghi danh lại ở Small Wonder Punggol, bắt đầu học 2026-09-01 | Teacher mở tab Enrolment của Mia | Thông tin ghi danh có dòng Punggol ở trên cùng với trạng thái Đang học; dòng thôi học ở Tampines giữ ngày học cuối 2026-06-30, lý do rời trường và trạng thái Nghỉ học | FR-002; BR-003 |
| AC-008 | Ethan được chuyển từ lớp N2 · Sunbeams sang K1 · Sunflowers, ngày hiệu lực 2027-01-04 | Teacher mở tab Enrolment | Thông tin ghi danh có dòng mới ở trên cùng với lớp K1 · Sunflowers, ngày bắt đầu 2027-01-04, trạng thái Đang học; dòng N2 · Sunbeams giữ nguyên | FR-002; BR-002; BR-003 |

## 6.2 BBA-67: US-002 - Tab Enrichment: các lớp enrichment của trẻ

### User Story

Là Teacher, tôi muốn xem nhanh trẻ đã và đang học lớp enrichment nào, lịch học, trainer, từ ngày nào tới ngày nào, để biết lịch của trẻ trong ngày và trả lời phụ huynh.

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-005 | Tab Enrichment chỉ hiển thị các lớp enrichment trẻ đã và đang học; không có thao tác thêm, sửa hay gỡ trẻ khỏi lớp. Dữ liệu lấy từ Learning › Enrichment. |
| FR-006 | Hiển thị mỗi lần trẻ được đăng ký vào một lớp enrichment: Class name, Programme, Schedule, Trainer, Start date, End date, Status (Active / Left). |
| FR-007 | Bộ lọc Current / Past: mặc định Current (lớp có trạng thái Active); Past hiển thị lớp có trạng thái Left. |
| FR-008 | Lớp trẻ đang học hiển thị End date là "—". |
| FR-009 | Lớp ở trạng thái Left hiển thị lý do trẻ rời lớp, là một trong ba giá trị: "Removed from the class", "Class closed", "Left the school". |
| FR-010 | Xem chi tiết thông tin của Enrichment mà trẻ đang học. Chọn vào lớp trẻ đang học tại tab Enrichment. Hệ thống điều hướng đến Learning |
| FR-011 | Trẻ chưa học lớp enrichment nào: hiển thị "No enrichment programme for this child." |

### Functional Flow - Main

1\. Người dùng chọn tab Enrichment; hệ thống hiển thị các lớp đang học (FR-005, FR-006, FR-007).
2\. Người dùng xem lịch học, trainer, ngày bắt đầu, ngày kết thúc để trả lời phụ huynh (FR-006).
3\. Người dùng chọn tên lớp (FR-010).

### Functional Flow - Alternative

1\. Người dùng chọn Past để xem các lớp đã kết thúc và lý do rời lớp (FR-007, FR-009).
2\. Trẻ thôi học ở Centre: mọi lớp enrichment đang học kết thúc vào ngày học cuối (FR-009; BR-009).
3\. Trẻ chưa học enrichment: trạng thái rỗng (FR-011).

### Functional Flow - Exceptions

1\. Enrichment Trainer mở hồ sơ trẻ không thuộc lớp enrichment của mình: hồ sơ không mở (VAL-001).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-005 | Enrichment Trainer chỉ thấy lớp enrichment được giao cho mình. |
| BR-006 | HQ Enrichment team quản lý lớp và học sinh enrichment; mọi thay đổi (thêm trẻ vào lớp, gỡ trẻ khỏi lớp, đóng lớp) thực hiện ở Learning › Enrichment, hồ sơ trẻ chỉ hiển thị. |
| BR-007 | Một trẻ có thể học nhiều lớp enrichment; mọi lớp đều hiện trên hồ sơ trẻ. |
| BR-008 | Mỗi trẻ trong lớp có ngày bắt đầu; End date chỉ có khi trẻ rời lớp. Enrichment team gỡ trẻ khỏi lớp phải nhập ngày kết thúc; lý do rời lớp là "Removed from the class". |
| BR-009 | Trẻ thôi học ở Centre thì mọi lớp enrichment trẻ đang học kết thúc: End date là ngày học cuối của trẻ, lý do rời lớp là "Left the school". |
| BR-010 | Lớp bị đóng thì trẻ đang học trong lớp có End date là ngày đóng lớp, lý do rời lớp là "Class closed". |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | Trẻ không thuộc lớp enrichment nào của Enrichment Trainer. | Không hiển thị hồ sơ trẻ cho Enrichment Trainer. |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-67: UI-US-002-01 - Tab Enrichment | Chưa có wireframe cho bản nháp này. |

### UI Components / Field Specification

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Current / Past | Bộ lọc | Có | Current | — | FR-007. |
| Section Enrichment programmes | Danh sách | Có | Start date mới nhất trước | — | Các cột ở FR-006; tên lớp là liên kết (FR-010). |
| Lý do rời lớp | Text | Khi trạng thái Left | — | — | FR-009; BR-008; BR-009; BR-010. |
| Trạng thái rỗng | Text | Khi không có lớp | "No enrichment programme for this child." | — | FR-011. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-002 | Tab đọc từ Learning › Enrichment: lớp (class name, programme, weekdays, start time, end time, trainer, status Active / Closed, ngày đóng lớp), trẻ trong lớp (start date, end date, status Active / Left, cách kết thúc: gỡ khỏi lớp, lớp đóng, thôi học ở Centre). Tab không ghi dữ liệu. |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-009 | Ethan học Mandarin Explorers (thứ Ba 15:30–16:15) và Speech & Drama (thứ Năm 15:30–16:30) từ 2026-07-01 | Teacher mở tab Enrichment | có 2 dòng, mỗi dòng có Class name, Programme, Schedule, Trainer, Start date 2026-07-01, End date "—", Status Active | FR-006; FR-007; FR-008; DATA-002 |
| AC-010 | Ethan học 2 lớp enrichment | Teacher xem tab Enrichment | không có nút thêm, sửa hay gỡ trẻ khỏi lớp | FR-005; BR-006; BR-007 |
| AC-011 | Enrichment team gỡ Ethan khỏi Little Chefs, End date 2026-06-30 | Teacher chọn Past | Little Chefs hiện Status Left, End date 2026-06-30, "Removed from the class" | FR-007; FR-009; BR-008 |
| AC-012 | lớp Art Explorers bị đóng ngày 2026-12-18 khi Ethan đang học | Teacher chọn Past | Art Explorers hiện Status Left, End date 2026-12-18, "Class closed" | FR-009; BR-010 |
| AC-013 | Lucas thôi học ở Centre, ngày học cuối 2026-10-31, đang học Speech & Drama | Teacher mở tab Enrichment sau 2026-10-31 | Speech & Drama ở Past với End date 2026-10-31 và "Left the school" | FR-009; BR-009 |
| AC-014 | Teacher đang xem tab Enrichment | chọn "Mandarin Explorers" | màn chi tiết lớp Mandarin Explorers trong Learning › Enrichment mở | FR-010 |
| AC-015 | Adam chưa học enrichment | Teacher mở tab Enrichment | hiện "No enrichment programme for this child." | FR-011 |
| AC-016 | Enrichment Trainer dạy Speech & Drama, Adam không học lớp này | trainer tìm Adam | không mở được hồ sơ Adam | VAL-001; BR-005 |

## 6.3 BBA-67: US-003 - Tab Attendance: thông tin điểm danh của trẻ

### User Story

==Là Teacher, tôi muốn xem nhanh thông tin điểm danh của trẻ theo từng ngày (có mặt, vắng hay nghỉ phép, giờ check-in, giờ check-out, nhiệt độ) và biết ngay khi trẻ sốt trong ngày hôm nay.==

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-012 | ==Tab Attendance chỉ hiển thị, dữ liệu lấy từ Daily Operations › Child attendance; tab không có thao tác sửa, void.== |
| FR-013 | ==Bảng "Attendance" liệt kê điểm danh theo ngày, mới nhất trước, gồm các cột: Date, Status, Check-in, Temp-In, Check-out, Temp-Out, Leave. Không có cột Child, Class, Centre vì tab nằm trong hồ sơ của một trẻ. Ô chưa có giá trị hiển thị "—".== |
| FR-014 | ==Bảng phân trang: chọn số dòng mỗi trang (Rows: 20 / 50 / 100), hiển thị khoảng dòng đang xem ("1-20 of 62"), nút "‹ Prev" và "Next ›".== |
| FR-015 | ==Cột Status hiển thị Present, Absent hoặc On leave. Ngày có lần đo nhiệt độ từ ngưỡng sốt trở lên: cột Status có thêm nhãn "Fever"; nhiệt độ từ ngưỡng sốt trở lên ở cột Temp-In, Temp-Out hiển thị màu cảnh báo.== |
| FR-016 | ==Ngày nghỉ phép: Status là On leave, cột Leave hiển thị loại nghỉ (Personal / Medical).== |
| FR-017 | ==Khi bản ghi điểm danh hôm nay có lần đo từ ngưỡng sốt trở lên, đầu tab hiển thị thanh "Temperature alert" gồm ngày, từng lần đo từ ngưỡng sốt trở lên (lần đo, giờ, nhiệt độ) và ngưỡng nhiệt độ ("Temperature limit").== |
| FR-018 | Tab chỉ hiển thị điểm danh lớp chính tại Centre; không hiển thị điểm danh lớp enrichment.  |
| FR-019 | Trẻ chưa có bản ghi điểm danh nào (ví dụ chưa tới ngày bắt đầu học): hiển thị "No attendance recorded yet."  |

### Functional Flow - Main

1\. ==Người dùng chọn tab Attendance; hệ thống hiển thị bảng Attendance, mới nhất trước, 20 dòng mỗi trang (FR-013, FR-014).==
2\. ==Người dùng chuyển trang bằng "‹ Prev", "Next ›" hoặc đổi số dòng mỗi trang ở Rows (FR-014).==

### Functional Flow - Alternative

1\. ==Hôm nay trẻ có lần đo nhiệt độ từ ngưỡng sốt trở lên: đầu tab hiển thị Temperature alert (FR-017; BR-013).==
2\. ==Ngày có lần đo nhiệt độ từ ngưỡng sốt trở lên: cột Status có nhãn Fever, nhiệt độ đó hiển thị màu cảnh báo (FR-015; BR-012).==
3\. ==Ngày nghỉ phép theo đơn đã duyệt: Status là On leave, cột Leave hiển thị loại nghỉ (FR-016; BR-014).==

### Functional Flow - Exceptions

1\. Trẻ chưa có bản ghi điểm danh nào: hiển thị thông báo rỗng (VAL-002).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-011 | Mỗi trẻ được điểm danh một lần mỗi ngày; lần check-in đó là bản ghi điểm danh; ngày có check-in không bị void là một ngày đi học. |
| BR-012 | ==Nhiệt độ được đo khi check-in và check-out, có thể đo thêm trong ngày (ví dụ sau giờ ngủ trưa). Temp-In là lần đo khi check-in, Temp-Out là lần đo khi check-out. Ngày có bất kỳ lần đo nào từ ngưỡng sốt trở lên, kể cả lần đo thêm, có nhãn Fever. Ngưỡng cài theo quốc gia, mặc định 37,5 °C.== |
| BR-013 | ==Temperature alert chỉ xét bản ghi điểm danh của hôm nay và liệt kê mọi lần đo trong ngày từ ngưỡng sốt trở lên. Hôm nay không có lần đo nào từ ngưỡng sốt trở lên thì không hiển thị.== |
| BR-014 | Ngày nghỉ phép hiện On leave tự động từ đơn nghỉ đã duyệt. |
| BR-015 | ==Sửa giờ, nhiệt độ và void chỉ làm ở màn Daily Operations › Child attendance, bắt buộc có lý do; tab hiển thị dữ liệu sau khi cập nhật. Bản ghi đã void không hiển thị trên tab và không tính là ngày đi học; bản ghi tạo lại sau khi void hiển thị như bản ghi thường.== |
| BR-016 | Điểm danh lớp enrichment tách riêng, không có trong tab và không tính vào chuyên cần của trẻ. |
| BR-017 | ==Ngày chưa điểm danh và các ngày trẻ tạm nghỉ (temporary withdrawal) không có dòng trên tab.== |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-002 | Trẻ chưa có bản ghi điểm danh nào. | ==Hiển thị "No attendance recorded yet." (FR-019).== |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-67: UI-US-003-01 - Tab Attendance | ==Prototype: Sprint 6 › Child record › Attendance== |

### UI Components / Field Specification

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| ==Temperature alert== | ==Thanh cảnh báo== | ==Khi hôm nay có lần đo từ ngưỡng sốt== | — | BR-013 | ==FR-017.== |
| ==Bảng Attendance== | Bảng | Có | Mới nhất trước | VAL-002 | ==Các cột ở FR-013; nhãn Fever, màu cảnh báo ở FR-015.== |
| ==Rows== | ==Chọn== | — | ==20== | — | ==20, 50, 100 (FR-014).== |
| ==‹ Prev / Next ›== | ==Nút== | — | ==Không bấm được ở trang đầu / trang cuối== | — | ==Chuyển trang (FR-014).== |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-003 | ==Tab đọc từ Daily Operations › Child attendance: bản ghi điểm danh (ngày, Status, giờ check-in, giờ check-out, đã void hay chưa), các lần đo nhiệt độ (lần đo, giờ, nhiệt độ), nghỉ phép (loại), thời gian tạm nghỉ; ngưỡng sốt theo quốc gia. Tab không đọc điểm danh enrichment, không đọc dữ liệu tài chính và không ghi dữ liệu.== |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-017 | ==Ethan có mặt ngày 29/11/2026: check-in 08:12, nhiệt độ 36,5 °C; check-out 17:20, nhiệt độ 36,7 °C== | Teacher mở tab Attendance của Ethan | ==dòng 29/11/2026 có Status Present, Check-in 08:12, Temp-In 36,5 °C, Check-out 17:20, Temp-Out 36,7 °C, Leave "—"; không có cột Child, Class, Centre== | ==FR-013; BR-011; DATA-003== |
| AC-018 | ==ngày 14/12/2026 Ethan có nhiệt độ check-in 36,6 °C, lần đo sau giờ ngủ trưa 37,8 °C, check-out 37,6 °C; ngưỡng sốt 37,5 °C== | Teacher mở tab Attendance | ==dòng 14/12/2026 có Status Present kèm nhãn Fever; Temp-In 36,6 °C; Temp-Out 37,6 °C hiển thị màu cảnh báo== | ==FR-015; BR-012== |
| AC-019 | ==hôm nay Ethan check-in lúc 08:05 với nhiệt độ 37,9 °C, chưa check-out; ngưỡng sốt 37,5 °C== | Teacher mở tab Attendance | ==đầu tab hiển thị Temperature alert với ngày hôm nay, "Check-in 08:05 · 37.9 °C" và "Temperature limit 37.5 °C"== | ==FR-017; BR-013== |
| AC-020 | ==hôm nay Ethan check-in với nhiệt độ 36,6 °C; hôm qua có lần đo 37,8 °C== | Teacher mở tab Attendance | ==không có Temperature alert; dòng hôm qua có nhãn Fever== | ==FR-015; FR-017; BR-013== |
| AC-021 | Mia nghỉ phép Medical ngày 20 và 21/10/2026, đơn đã duyệt | Teacher mở tab Attendance | ==hai ngày có Status On leave, cột Leave hiển thị Medical, các cột giờ và nhiệt độ hiển thị "—"== | FR-016; BR-014  |
| AC-022 | ==bản ghi ngày 14/10/2026 của Ethan bị void vì check-in nhầm trẻ, sau đó được tạo lại với check-in 10:25== | Teacher mở tab Attendance | ==chỉ có một dòng 14/10/2026, Check-in 10:25== | BR-015  |
| AC-023 | ==Centre Director đang xem tab Attendance của Ethan== | ==Centre Director xem bảng Attendance== | ==không có nút sửa hay void trên tab== | FR-012; BR-015  |
| AC-024 | Mia học lớp enrichment Art Explorers và được điểm danh có mặt ở lớp đó ngày 14/10/2026 | Teacher mở tab Attendance | ==không có buổi Art Explorers trong bảng== | ==FR-018; BR-016== |
| AC-025 | ==Mia tạm nghỉ từ 02/11/2026 đến 13/11/2026== | Teacher mở tab Attendance của Mia | ==không có dòng nào từ 02/11/2026 đến 13/11/2026== | BR-017  |
| AC-026 | ==Ethan có 62 ngày điểm danh== | ==Teacher chọn Rows 50, rồi chọn "Next ›"== | ==trang 1 hiển thị "1-50 of 62"; trang 2 hiển thị "51-62 of 62" và "Next ›" không bấm được== | FR-014  |
| AC-027 | ==Chloe đã ghi danh, ngày bắt đầu học 04/01/2027, chưa có bản ghi điểm danh== | Teacher mở tab Attendance của Chloe | ==hiển thị "No attendance recorded yet."== | ==FR-019; VAL-002== |

## 6.4 BBA-67: US-004 - ==Tab Finance: payment, công nợ, GIRO==

### User Story

==Là HQ Finance, tôi muốn xem trên hồ sơ trẻ cách gia đình trả phí, các payment và số còn nợ, việc cần xử lý, lịch thanh toán, tài khoản GIRO / CDA, trợ cấp, giảm giá, tiền đặt cọc, và mở nhanh màn của Fees & Payments, để trả lời phụ huynh và xử lý công nợ.==

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-020 | ==Khối "How this family pays" gồm 4 ô: Payment method; Bill to (Parent / Company) kèm tên và quan hệ với trẻ của người có vai trò Billing contact, chưa có người này thì hiển thị "No billing contact selected."; Deposit held kèm pháp nhân giữ cọc; Outstanding (tổng còn nợ).== |
| FR-021 | ==Khi trẻ có việc cần xử lý, đầu tab hiển thị thanh "Action needed" với số việc ("{số} items to resolve") và nút "View". Chọn View mở hộp "What needs doing": mỗi việc gồm tên việc, mã tham chiếu, số tiền, ngày, số ngày quá hạn hoặc ghi chú. Việc "Payment overdue" có nút "View payment" mở chi tiết payment; việc khác có nút "Open in {màn}" mở màn tương ứng của Fees & Payments (Refunds, GIRO accounts).== |
| FR-022 | ==Khi trẻ chưa đủ số ngày đi học tối thiểu trong tháng để giữ trợ cấp, đầu tab hiển thị cảnh báo "This child is below the minimum attendance required for the subsidy this month." kèm Days attended, Minimum days và Days left this month.== |
| FR-023 | ==Bảng "Payments" liệt kê payment của trẻ, mới nhất trước, có bộ lọc All ({số}) / Outstanding ({số}). Mỗi dòng gồm: Payment No. (kèm ngày tạo, Earliest due date, số ngày quá hạn nếu có), Type (Normal / Ad hoc), Payer, No. of invoices, Total payable, Collected, Outstanding, Status. Chọn một dòng thì mở chi tiết payment. Không có payment phù hợp bộ lọc thì hiển thị "No payments found."== |
| FR-024 | ==Chi tiết payment hiển thị mã payment, trạng thái, nút "← Back to Finance" và 3 tab: Overview, Invoices ({số}), Transactions ({số}). Overview gồm Basic information (Type, Payer, Child, Centre, Created, Earliest due date kèm số ngày quá hạn, No. of invoices) và Payment summary (Total payable, Collected, Outstanding); payment Ad hoc có thêm bảng Fee items (Fee item, Qty, Unit price, Amount).== |
| FR-025 | ==Tab Invoices của payment liệt kê hoá đơn: Invoice, Type, Month, Due date, Payment method, Status, Amount, Balance; chọn số hoá đơn thì mở chi tiết hoá đơn ở Fees & Payments. Payment Ad hoc hiển thị "Ad hoc payments have no invoices."== |
| FR-026 | ==Tab Transactions của payment liệt kê giao dịch đã thu: Transaction, Date, Payment method, Reference, Receipt, Amount. Chưa có giao dịch thì hiển thị "No transactions yet."== |
| FR-027 | ==Khối chi tiết thanh toán dưới bảng Payments có các nhóm Payment schedule, GIRO and CDA accounts ({số}), Subsidies ({số}), Discounts ({số}), Deposit; mỗi lần hiển thị một nhóm, mặc định Payment schedule.== |
| FR-028 | ==Nhóm "Payment schedule" liệt kê từng tháng: Month, Fee, Discount, To pay; liên kết "Open schedule ›".== |
| FR-029 | ==Nhóm "GIRO and CDA accounts" liệt kê tài khoản GIRO của trẻ: Type (GIRO / GIRO CDA), Bank · account (số tài khoản che, chỉ còn 4 số cuối), DDA reference, Submitted as (e-GIRO / Paper form), Status, Pays by GIRO (Yes / No); liên kết "Open in GIRO accounts ›". Không có tài khoản thì hiển thị "No linked accounts."== |
| FR-030 | ==Nhóm "Subsidies" liệt kê trợ cấp của trẻ: Subsidy, Per month, Expires (kèm nhãn "Expires soon" khi sắp hết hạn), ECDA form, Reference.== |
| FR-031 | ==Nhóm "Discounts" liệt kê giảm giá đã gán cho trẻ: Discount, Rate, Period, From → to, Added by, Applied (Applied / Not applied kèm lý do). Không có giảm giá thì hiển thị "No discounts."== |
| FR-032 | ==Nhóm "Deposit" gồm Received, Reference, Amount, Remaining; liên kết "Open in Deposits ›".== |
| FR-033 | ==Tiền đặt cọc là trường được bảo vệ: Deposit held, Amount, Remaining hiển thị đầy đủ hoặc che ("SGD •••••") theo vai trò người xem.== |
| FR-034 | ==Trẻ chưa có dữ liệu thanh toán: hiển thị "No billing yet for this child."; cảnh báo trợ cấp vẫn hiển thị khi đủ điều kiện.== |
| FR-035 | Tab Finance chỉ hiển thị; không có thao tác thêm, sửa, xóa trên tab, kể cả Bill to, payment method, trợ cấp, giảm giá và tài khoản GIRO. Thay đổi thực hiện ở màn của module sở hữu.  |

### Functional Flow - Main

1\. ==HQ Finance chọn tab Finance; hệ thống hiển thị Action needed (khi có việc), cảnh báo trợ cấp (khi đủ điều kiện), How this family pays, bảng Payments và khối chi tiết thanh toán với nhóm Payment schedule (FR-020 đến FR-023, FR-027, FR-028).==
2\. ==HQ Finance chọn một payment; hệ thống mở chi tiết payment ở tab Overview. HQ Finance chọn tab Invoices hoặc Transactions để xem hoá đơn, giao dịch; chọn "← Back to Finance" để quay lại (FR-024 đến FR-026).==
3\. ==HQ Finance chọn nhóm GIRO and CDA accounts, Subsidies, Discounts hoặc Deposit để xem; chọn liên kết "Open…" để mở màn của Fees & Payments (FR-027 đến FR-032).==
4\. ==Tab không có thao tác thêm, sửa, xóa; muốn thay đổi, HQ Finance mở màn của Fees & Payments (FR-035).==

### Functional Flow - Alternative

1\. ==Có việc cần xử lý: HQ Finance chọn View ở thanh Action needed, rồi chọn "View payment" hoặc "Open in {màn}" ở một việc (FR-021; BR-025).==
2\. ==HQ Finance chọn bộ lọc Outstanding: bảng chỉ còn payment có Outstanding lớn hơn 0 (FR-023; BR-021).==
3\. ==Payment Ad hoc: Overview có bảng Fee items; tab Invoices hiển thị "Ad hoc payments have no invoices." (FR-024; FR-025; BR-021).==
4\. ==Trẻ công dân Singapore chưa đủ số ngày đi học tối thiểu trong tháng: đầu tab hiển thị cảnh báo trợ cấp (FR-022; BR-029).==
5\. ==Trẻ ở Centre Malaysia: không có nhóm GIRO and CDA accounts và Subsidies (VAL-003).==
6\. ==Trẻ chưa có dữ liệu thanh toán: hiển thị "No billing yet for this child." (FR-034).==

### Functional Flow - Exceptions

1\. Vai trò không được xem tab Finance: tab không hiển thị (VAL-004).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-018 | ==Nhóm GIRO and CDA accounts, Subsidies và cảnh báo trợ cấp chỉ có với trẻ học ở Centre Singapore. Số tiền hiển thị theo tiền tệ của Centre (SGD, MYR).== |
| BR-019 | Số tài khoản GIRO trên tab luôn che, chỉ hiện 4 số cuối; số đầy đủ chỉ xem được ở màn GIRO accounts với người có quyền. |
| BR-020 | ==Payment method thuộc hồ sơ trẻ: GIRO, GIRO CDA hoặc PayNow ở Singapore; Bank transfer ở Malaysia. Mỗi hoá đơn mang theo phương thức này.== |
| BR-021 | ==Một payment thu một hoặc nhiều hoá đơn; payment Ad hoc thu các khoản phí lẻ (fee item), không có hoá đơn. Total payable bằng tổng số tiền các hoá đơn của payment (Ad hoc: tổng Qty × Unit price của các fee item). Collected bằng tổng số tiền các giao dịch. Outstanding bằng Total payable trừ Collected. Payment đã void có Total payable, Collected, Outstanding bằng 0. Outstanding ở How this family pays bằng tổng Outstanding của các payment.== |
| BR-022 | ==Trạng thái payment: Voided khi payment đã void; Settled khi Outstanding bằng 0; Partially paid khi đã thu một phần; Unpaid khi chưa thu.== |
| BR-023 | ==Hạn thanh toán của hoá đơn là ngày hoá đơn được xác nhận cộng số ngày Payment Due trong cài đặt. Earliest due date của payment là hạn thanh toán sớm nhất trong các hoá đơn còn số dư. Payment quá hạn khi đã qua Earliest due date mà Outstanding lớn hơn 0; số ngày quá hạn tính từ Earliest due date tới hôm nay.== |
| BR-024 | ==Trạng thái hoá đơn trong chi tiết payment: Billed, Partially paid, Paid. Balance bằng số tiền hoá đơn trừ phần đã thu.== |
| BR-025 | ==What needs doing gồm việc do Fees & Payments ghi nhận cho trẻ (ví dụ Refund failed, GIRO deduction rejected) và mỗi payment quá hạn (Payment overdue, số tiền là Outstanding của payment); sắp xếp theo ngày, mới nhất trước. Không có việc nào thì không hiển thị thanh Action needed.== |
| BR-026 | ==Tên ở Bill to là người có vai trò Billing contact ở tab Relationship của trẻ; mỗi trẻ có một Billing contact. Đổi Billing contact ở tab Relationship thì Bill to đổi theo.== |
| BR-027 | ==Một trẻ có thể có 2 tài khoản GIRO (GIRO CDA và GIRO); phần thu từ CDA và non-CDA được xuất thành hoá đơn riêng.== |
| BR-028 | ==Tài khoản GIRO đăng ký với pháp nhân của Centre; trẻ chuyển sang Centre thuộc pháp nhân khác thì phụ huynh đăng ký GIRO lại với pháp nhân mới.== |
| BR-029 | ==Cảnh báo trợ cấp chỉ áp cho trẻ công dân Singapore đang học (Enrolled), đã tới ngày bắt đầu học, ở Centre Singapore, và dùng cùng điều kiện, số liệu với Subsidy compliance alert ở màn điểm danh. Một ngày đi học là ngày có check-in lớp chính, Status Present, không bị void. Ngày cảnh báo và số ngày đi học tối thiểu theo cài đặt Subsidy compliance alert của HQ Admin. Cảnh báo hiển thị từ ngày cảnh báo tới cuối tháng khi số ngày đi học trong tháng nhỏ hơn số ngày tối thiểu, mất khi trẻ đủ số ngày tối thiểu. Days left this month tính cả hôm nay. Cảnh báo chỉ để nhắc Centre liên hệ phụ huynh, không làm thay đổi điểm danh, trợ cấp hay hoá đơn.== |
| BR-030 | ==Trợ cấp có nhãn "Expires soon" khi ngày hết hạn còn từ 0 tới 30 ngày tính từ hôm nay.== |
| BR-031 | ==Giảm giá được áp vào hoá đơn hiển thị Applied; giảm giá không được áp hiển thị Not applied kèm lý do. Nhiều giảm giá cùng đủ điều kiện cho một khoản phí: Centre Singapore áp giảm giá cao nhất, Centre Malaysia cộng dồn; tổng giảm không vượt số tiền của khoản phí.== |
| BR-032 | ==Payment schedule có mỗi tháng một dòng; To pay bằng Fee trừ Discount.== |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-003 | Trẻ thuộc Centre Malaysia. | ==Không hiển thị nhóm GIRO and CDA accounts và Subsidies.== |
| VAL-004 | ==Vai trò không có quyền xem Fees & Payments (Teacher, HQ Enrolment).== | ==Không hiển thị tab Finance.== |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-67: UI-US-004-01 - Tab Finance | ==Prototype: Sprint 6 › Child record › Finance== |
| ==BBA-67: UI-US-004-02 - Chi tiết payment== | ==Prototype: Sprint 6 › Child record › Finance › chọn một payment== |

### UI Components / Field Specification

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| ==Action needed== | ==Thanh cảnh báo + nút View== | ==Khi có việc cần xử lý== | — | BR-025 | ==View mở hộp What needs doing (FR-021).== |
| Cảnh báo trợ cấp | ==Thanh cảnh báo== | ==Khi đủ điều kiện== | — | BR-029 | FR-022.  |
| How this family pays | ==4 ô tóm tắt== | Có | — | ==BR-026; FR-033== | ==FR-020.== |
| ==Payments== | ==Bảng + bộ lọc All / Outstanding== | Có | ==All; mới nhất trước== | ==BR-021; BR-022; BR-023== | ==Chọn dòng mở chi tiết payment (FR-023).== |
| ==Chi tiết payment== | ==Màn con: Overview, Invoices, Transactions== | ==Khi chọn payment== | ==Overview== | ==BR-021; BR-024== | =="← Back to Finance" quay lại tab (FR-024 đến FR-026).== |
| ==Khối chi tiết thanh toán== | ==Nhóm chọn một== | Có | ==Payment schedule== | VAL-003 | ==FR-027 đến FR-032.== |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-004 | ==Tab đọc payment method từ hồ sơ trẻ; Billing contact từ tab Relationship; từ Fees & Payments: bill to, payment (mã, ngày tạo, type, payer, hoá đơn, fee item, đã void hay chưa), invoice (number, type, month, due date, payment method, status, amount, balance), transaction (mã, ngày, payment method, reference, receipt, amount), việc cần xử lý (tên việc, mã tham chiếu, số tiền, ngày, ghi chú, màn xử lý), GIRO / CDA account (type, bank, masked number, DDA reference, submitted as, status, pays by GIRO), subsidy (name, monthly amount, expiry date, ECDA form, reference), danh sách trẻ trong Subsidy compliance alert (số ngày đã đi học, số ngày tối thiểu), discount (name, rate, period, from, to, added by, applied / not applied reason), deposit (date, reference, amount, remaining, entity), payment schedule (month, fee, discount). Tab không ghi dữ liệu.== |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-028 | ==Ethan có payment method GIRO, Bill to Parent, Billing contact là Serena Lim (mẹ), cọc 1.180 SGD ở Small Wonder Preschools Pte Ltd, tổng còn nợ 992,98 SGD== | HQ Finance mở tab Finance | ==How this family pays hiển thị GIRO; Parent kèm Serena Lim và quan hệ; "SGD 1,180.00" kèm Small Wonder Preschools Pte Ltd; Outstanding "SGD 992.98"== | ==FR-020; BR-021; BR-026; DATA-004== |
| AC-029 | ==Ethan có 7 payment, 3 payment còn nợ: PAY-00118 (655,40 SGD), PAY-00104 (200,00 SGD), PAY-00091 (137,58 SGD)== | ==HQ Finance chọn bộ lọc Outstanding== | ==bộ lọc hiển thị All (7) và Outstanding (3); bảng chỉ còn PAY-00118, PAY-00104, PAY-00091== | ==FR-023; BR-021== |
| AC-030 | ==PAY-00104 gồm hoá đơn SW-TAM-2026-11-0071 (200,00 SGD, chưa thu) và SW-TAM-2026-11-0072 (655,40 SGD, đã thu đủ); hạn thanh toán của cả hai đã qua 12 ngày== | ==HQ Finance xem dòng PAY-00104== | ==Total payable "SGD 855.40", Collected "SGD 655.40", Outstanding "SGD 200.00", Status Partially paid, "12 days overdue"== | ==FR-023; BR-021; BR-022; BR-023== |
| AC-031 | ==như AC-030== | ==HQ Finance chọn PAY-00104, rồi chọn tab Invoices, rồi tab Transactions== | ==Overview hiển thị Type Normal, Payer Serena Lim, Child Ethan Tan, Centre Small Wonder Tampines, No. of invoices 2; tab Invoices có SW-TAM-2026-11-0071 Billed, Balance "SGD 200.00" và SW-TAM-2026-11-0072 Paid, Balance "SGD 0.00"; tab Transactions có TRX-00311, GIRO, DDA-2025-0981, RCP-00311, "SGD 655.40"== | ==FR-024; FR-025; FR-026; BR-024== |
| AC-032 | ==ADH-00019 là payment Ad hoc đã void, fee item School uniform 1 × 45,00 SGD== | ==HQ Finance mở ADH-00019== | ==Status Voided, Total payable "SGD 0.00"; Overview có bảng Fee items với School uniform; tab Invoices hiển thị "Ad hoc payments have no invoices."== | ==FR-024; FR-025; BR-021; BR-022== |
| AC-033 | ==Ethan có việc Refund failed (RF-0032, 45,00 SGD), GIRO deduction rejected (SW-TAM-2026-11-0071, 200,00 SGD, "OCBC · Insufficient funds") và 2 payment quá hạn PAY-00104, PAY-00091== | ==HQ Finance mở tab Finance và chọn View== | ==thanh Action needed hiển thị "4 items to resolve"; hộp What needs doing có 4 việc theo ngày, mới nhất trước; Payment overdue có nút "View payment", Refund failed có nút "Open in Refunds", GIRO deduction rejected có nút "Open in GIRO accounts"== | ==FR-021; BR-025== |
| AC-034 | ==như AC-033== | ==HQ Finance chọn "View payment" ở việc Payment overdue của PAY-00091== | ==chi tiết PAY-00091 mở ở tab Overview== | ==FR-021; FR-024== |
| AC-035 | ==Ethan có tài khoản GIRO CDA OCBC 501-882-7788 (e-GIRO) và GIRO DBS 072-311-4021 (Paper form), cả hai Active== | ==School Admin chọn nhóm GIRO and CDA accounts== | ==nhóm hiển thị "GIRO and CDA accounts (2)"; dòng "OCBC · •••7788", CDA-2026-0144, e-GIRO, Active, Yes và dòng "DBS · •••4021", DDA-2025-0981, Paper form, Active, Yes== | ==FR-029; BR-019; BR-027== |
| AC-036 | ==Basic subsidy của Ethan hết hạn 30/06/2027; Additional subsidy hết hạn sau 18 ngày== | ==người dùng chọn nhóm Subsidies== | ==Additional subsidy có nhãn "Expires soon"; Basic subsidy không có nhãn== | ==FR-030; BR-030== |
| AC-037 | Ethan là công dân Singapore ở Centre Singapore; cài đặt Subsidy compliance alert: ngày cảnh báo 18, tối thiểu 4 ngày; ngày 20/10/2026 Ethan mới đi học 2 ngày trong tháng | HQ Finance mở tab Finance | ==đầu tab hiển thị cảnh báo trợ cấp với Days attended 2, Minimum days 4, Days left this month 12; trợ cấp và hoá đơn của Ethan không đổi== | ==FR-022; BR-029== |
| AC-038 | ==Ethan ở Centre Singapore có Staff child discount 50% và Second child discount 5%, cùng áp cho học phí== | ==người dùng chọn nhóm Discounts== | ==Staff child discount hiển thị Applied; Second child discount hiển thị Not applied kèm lý do "Only one discount applies to an invoice; the higher one is used."== | ==FR-031; BR-031== |
| AC-039 | cọc của Ethan là trường che với School Admin | ==School Admin mở tab Finance và chọn nhóm Deposit== | ==Deposit held, Amount, Remaining hiển thị "SGD •••••"== | ==FR-032; FR-033== |
| AC-040 | ==payment schedule năm 2026 của Ethan có Fee 1.710,80 SGD và Discount 855,40 SGD mỗi tháng== | HQ Finance mở tab Finance | ==nhóm Payment schedule hiển thị mặc định, mỗi tháng từ Jan 2026 tới Dec 2026 một dòng, To pay "SGD 855.40"== | ==FR-027; FR-028; BR-032== |
| AC-041 | ==Adam thuộc Centre Malaysia, payment method Bank transfer== | HQ Finance mở tab Finance | ==số tiền hiển thị bằng MYR; không có nhóm GIRO and CDA accounts và Subsidies== | ==VAL-003; BR-018; BR-020== |
| AC-042 | ==Chloe đã ghi danh, chưa có dữ liệu thanh toán== | ==HQ Finance mở tab Finance của Chloe== | ==hiển thị "No billing yet for this child."== | FR-034  |
| AC-043 | Teacher không có quyền xem Fees & Payments | Teacher mở hồ sơ Ethan | không có tab Finance | VAL-004  |
| AC-044 | HQ Finance có quyền sửa trong Fees & Payments | ==HQ Finance mở tab Finance của Ethan== | ==không có nút thêm, sửa, xóa ở mọi khối, kể cả Bill to, payment method, Subsidies== | FR-035  |

## 6.5 BBA-67: US-005 - Tab Communication: thông báo, chat, inquiry, khảo sát, thông báo tới phụ huynh

### User Story

Là Centre Director, tôi muốn xem trên hồ sơ trẻ mọi thông báo, cuộc chat, inquiry, khảo sát và giấy đồng ý liên quan đến trẻ, và thấy được phụ huynh đang thấy gì và còn phải làm gì, để biết gia đình đã được báo gì, đang chờ trả lời gì trước khi gọi cho họ.

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-036 | Tab Communication có 5 phần chọn bằng segmented control, mỗi phần ghi số mục: Announcements, Messages, Inquiries, Surveys & consents, Notifications. Mặc định mở Messages. |
| FR-037 | **Announcements** (thông báo chung, một chiều): liệt kê thông báo đã gửi tới phụ huynh của trẻ — tiêu đề, phạm vi gửi (HQ, brand, Centre, lớp, hoặc level ở mọi Centre, vd. "Every K1 parent in every centre"), người gửi (HQ hoặc Centre Director), ngày đăng hoặc ngày hẹn đăng, status (Scheduled, Sent, Recalled), biểu tượng có tệp đính kèm, nhãn "Also sent by email" khi bật gửi kèm email, phụ huynh đã đọc hay chưa; mới nhất trước. Không có ô trả lời hay bình luận. |
| FR-038 | **Messages** (chat hằng ngày): liệt kê các cuộc chat có phụ huynh của trẻ, nhóm theo loại: (1) Class thread của lớp hiện tại — có sẵn cho mỗi trẻ, gồm phụ huynh, mọi giáo viên lớp và Centre Director; (2) Class thread của lớp cũ — nhãn "Previous class · read only", giữ tới khi trẻ rời trường; (3) Group chat — gắn theo người, không theo lớp (vd. cho sự kiện); (4) Private chat Centre Director – phụ huynh. Mỗi dòng: tên, loại, người tham gia, tin gần nhất (người, thời điểm, đoạn đầu), "Waiting on a reply · <n> days" khi tin cuối là của phụ huynh. |
| FR-039 | **Inquiries** (ticket cần văn phòng xử lý hoặc form cần điền): tiêu đề, loại (vd. Fees, Birthday, General), người nhận theo quy tắc chia, người đang phụ trách (kể cả khi được Centre Director chuyển cho giáo viên), status (Open, In progress, Closed), thời gian chờ; mặc định chờ lâu nhất trước. |
| FR-040 | Chọn một thông báo, cuộc chat, inquiry, khảo sát hoặc giấy đồng ý mở màn tương ứng trong Communication; tab không có ô trả lời, không tạo tin nhắn. |
| FR-041 | Teacher chỉ thấy Class thread và Group chat mình tham gia, và inquiry được giao cho mình; Teacher không thấy Private chat Centre Director – phụ huynh. Centre Director và School Admin thấy mọi cuộc chat giữa giáo viên và phụ huynh của Centre và mọi inquiry. |
| FR-042 | **Surveys & consents**: liệt kê khảo sát và giấy đồng ý gửi tới phụ huynh của trẻ — tên, loại (Survey / Consent), phiên bản, status (Not sent, Sent awaiting parent, Answered / Agreed, Declined), ngày trả lời, câu trả lời của trẻ này (vd. "Going" / "Not going" cho khảo sát dã ngoại), biểu tượng tệp đính kèm, liên kết tới announcement đi kèm khảo sát. |
| FR-043 | **Notifications** — màn mô phỏng phụ huynh thấy gì: tiêu đề "What one guardian sees", ô chọn "Viewing as guardian" liệt kê các guardian có tài khoản Parents App của trẻ, mặc định primary contact. Màn hiển thị thông báo, chat, inquiry, khảo sát của guardian đó như trong Parents App, chỉ đọc. |
| FR-044 | Khối **"Needs you"** đầu màn Notifications: việc guardian phải làm — trả hoá đơn, ký consent, trả lời khảo sát, điền form inquiry — mỗi việc có hạn và liên kết sang màn module. Việc chỉ biến mất khi đã làm xong (đã trả, đã ký, đã trả lời), không biến mất khi guardian chỉ đọc. |
| FR-045 | Mỗi tin nhắn gửi theo trẻ hiển thị người nhận thực tế: mặc định cả bố và mẹ; khi một guardian bị bỏ chọn (vd. ly hôn), dòng chat ghi "Sent to <tên> only". |

### Functional Flow - Main

1\. Người dùng chọn tab Communication; hệ thống mở phần Messages với số mục của 5 phần (FR-036, FR-038).

2\. Người dùng chọn Announcements, Inquiries hoặc Surveys & consents (FR-037, FR-039, FR-042).

3\. Người dùng chọn Notifications, chọn guardian ở "Viewing as guardian" để xem phụ huynh đó thấy gì và còn việc gì trong "Needs you" (FR-043, FR-044).

4\. Người dùng chọn một mục để mở màn Communication và xử lý ở đó (FR-040).

### Functional Flow - Alternative

1\. Phần không có mục: hiện "No <announcements / messages / inquiries / surveys or consents> for this child."

2\. Teacher mở tab: chỉ thấy chat và inquiry của mình, không có Private chat Centre Director – phụ huynh (FR-041).

3\. Trẻ đã lên lớp: Class thread lớp mới ở đầu, thread lớp cũ có nhãn "Previous class · read only" (FR-038).

4\. Inquiry đã được Centre Director chuyển cho giáo viên: dòng hiện người đang phụ trách là giáo viên, Centre Director vẫn thấy (FR-039; BR-038).

### Functional Flow - Exceptions

1\. Thông báo đã thu hồi (Recalled): vẫn hiển thị với nhãn Recalled, mở chi tiết chỉ đọc (VAL-005).

2\. Guardian chưa kích hoạt Parents App: không có trong "Viewing as guardian" (VAL-006).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-033 | Announcement là một chiều: không trả lời, không bình luận; phụ huynh muốn hỏi thì dùng chat hoặc inquiry. Người gửi là HQ hoặc Centre Director (quyền cấu hình được), Teacher chỉ xem. Không có bước duyệt; có hẹn giờ đăng; mọi announcement đính kèm được tệp, chèn ảnh vào thân bài và có lựa chọn gửi kèm email. Thông báo thu hồi bị gỡ khỏi Parents App nhưng bản ghi được giữ với status Recalled. |
| BR-034 | Inquiry đi qua Open → In progress → Closed; mỗi lần trả lời và đổi status, phụ huynh được thông báo. |
| BR-035 | Mỗi trẻ có sẵn một Class thread cho lớp hiện tại; phụ huynh không tự tạo cuộc chat. Trẻ lên lớp thì có thread mới; thread cũ chỉ đọc và được giữ tới khi trẻ rời trường. |
| BR-036 | Private chat Centre Director – phụ huynh dành cho việc nhạy cảm, chỉ Centre Director khởi tạo, giáo viên không thấy. Không có chat Centre Director – giáo viên trong module này, không có chat nhiều phụ huynh của nhiều lớp. Centre Director xem được mọi cuộc chat giữa giáo viên và phụ huynh. |
| BR-037 | Ở Malaysia, School Admin được báo mỗi khi giáo viên nhắn phụ huynh, để kiểm tra tiếng Anh. |
| BR-038 | Phụ huynh không tự chọn người nhận inquiry; hệ thống chia theo loại: Fees → School Admin hoặc Centre Director; Birthday form → giáo viên chủ nhiệm; loại khác → Centre Director và School Admin. Centre Director và School Admin luôn thấy mọi inquiry; Centre Director chuyển được inquiry cho giáo viên và vẫn theo dõi được. |
| BR-039 | Survey đính kèm được tệp; tạo survey thì có announcement kèm liên kết tới survey (vd. thông báo đi dã ngoại, rồi survey hỏi bé nào đi). |
| BR-040 | Việc trong "Needs you" chỉ biến mất khi guardian đã làm xong, không biến mất khi đã đọc. |
| BR-041 | Trẻ chuyển centre: nhân viên centre mới xem được tin nhắn và inquiry trước đó với centre cũ, theo phân công centre và quyền của nhân viên. |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-005 | Thông báo có status Recalled. | Hiển thị nhãn "Recalled"; chi tiết mở ở chế độ chỉ đọc. |
| VAL-006 | Guardian chưa có tài khoản Parents App đã kích hoạt. | Không có trong ô "Viewing as guardian"; dưới ô ghi "<tên> has not activated the Parents App." |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-67: UI-US-005-01 - Tab Communication |  |

### UI Components / Field Specification

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Announcements (n) / Messages (n) / Inquiries (n) / Surveys & consents (n) / Notifications | Segmented | Có | Messages | — | FR-036. |
| Danh sách thông báo | Table | Có | Mới nhất trước | VAL-005. | FR-037; biểu tượng tệp, nhãn "Also sent by email". |
| Danh sách chat | Grouped list | Có | Class thread hiện tại ở đầu | — | FR-038; FR-045. |
| Danh sách inquiry | Table | Có | Chờ lâu nhất trước | — | FR-039. |
| Danh sách khảo sát và giấy đồng ý | Table | Có | Mới nhất trước | — | FR-042. |
| Viewing as guardian | Select | Có | Primary contact | VAL-006. | FR-043. |
| Needs you | Card list | Có | Việc chưa xong | — | FR-044; mỗi việc là liên kết. |
| Open in Communication | Link | Có | Mỗi mục | — | FR-040. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-005 | Tab đọc từ Communication: announcement (title, audience scope, sender, scheduled / sent date, status, attachments, email flag, read by guardian), thread (type: class / previous class / group / private CD, participants, recipients per child, last message, waiting time, read-only flag), inquiry (subject, category, routed to, current assignee, status, waiting time), survey / consent (name, type, version, status, answer for this child, answered date, linked announcement, attachments), guardian feed và danh sách "Needs you" (task type, due date, done flag). |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-045 | phụ huynh Ethan có 3 thông báo, 5 cuộc chat, 1 inquiry, 4 khảo sát / giấy đồng ý | Centre Director mở tab Communication | segmented hiện "Announcements (3)", "Messages (5)", "Inquiries (1)", "Surveys & consents (4)", "Notifications"; phần Messages được chọn | FR-036 |
| AC-046 | Serena Lim gửi tin cuối trong class thread Sunbeams 51 ngày trước | Centre Director xem Messages | dòng Sunbeams (N2) ở đầu, loại "Class thread", người tham gia gồm phụ huynh, mọi giáo viên lớp và Centre Director, "Waiting on a reply · 51 days" | FR-038; BR-035; DATA-005 |
| AC-047 | Ethan lên lớp từ Bumblebees sang Sunbeams | người dùng xem Messages | thread Bumblebees có nhãn "Previous class · read only" | FR-038; BR-035 |
| AC-048 | thông báo "Field trip to the zoo" gửi tới mọi phụ huynh K1 ở mọi Centre, có tệp đính kèm, bật gửi kèm email | người dùng chọn Announcements | dòng hiện phạm vi "Every K1 parent in every centre", người gửi, biểu tượng tệp, nhãn "Also sent by email"; không có ô trả lời | FR-037; BR-033 |
| AC-049 | thông báo "Sports day" đã bị thu hồi | người dùng xem Announcements | dòng có nhãn "Recalled"; mở chi tiết ở chế độ chỉ đọc | VAL-005; BR-033 |
| AC-050 | inquiry Birthday của Ethan được chia cho giáo viên chủ nhiệm Aisyah Rahman | người dùng chọn Inquiries | dòng hiện loại Birthday, người nhận "Homeroom teacher", người phụ trách Aisyah Rahman, status, thời gian chờ | FR-039; BR-034; BR-038 |
| AC-051 | người dùng đang xem Messages | người dùng chọn hội thoại "Ethan Lim · both parents" | màn hội thoại trong Communication mở; tab không có ô trả lời | FR-040 |
| AC-052 | Grace Tan (Centre Director) có Private chat với Serena Lim | Teacher Aisyah mở tab Communication | Messages không có Private chat đó; Grace Tan mở tab thì thấy | FR-041; BR-036 |
| AC-053 | survey "Zoo trip — is your child going?" đi kèm announcement, Serena trả lời "Going" | người dùng chọn Surveys & consents | dòng hiện loại Survey, status Answered, câu trả lời "Going", ngày trả lời, liên kết tới announcement | FR-042; BR-039 |
| AC-054 | Ethan có hoá đơn tháng 11 chưa trả và consent "Outings and excursions" chưa ký | người dùng chọn Notifications, Viewing as guardian = Serena Lim | tiêu đề "What one guardian sees"; khối "Needs you" có 2 việc: trả hoá đơn, ký consent | FR-043; FR-044 |
| AC-055 | Serena đã đọc nhưng chưa ký consent "Outings and excursions" | người dùng mở Notifications của Serena | consent vẫn nằm trong "Needs you" | FR-044; BR-040 |
| AC-056 | Auntie Rosnah chưa kích hoạt Parents App | người dùng mở ô "Viewing as guardian" | danh sách không có Auntie Rosnah; dưới ô ghi "Auntie Rosnah has not activated the Parents App." | VAL-006 |
| AC-057 | Centre Director bỏ chọn Daniel Ng khi nhắn tin về Ethan | người dùng xem Messages | tin nhắn đó ghi "Sent to Serena Lim only" | FR-045 |
| AC-058 | Centre Malaysia, giáo viên nhắn phụ huynh Iman | School Admin xem Communication của Iman | cuộc chat hiển thị bình thường; School Admin đã nhận thông báo trong Communication (quy tắc của module) | BR-037 |
| AC-059 | Ethan chuyển từ centre A sang centre B thuộc pháp nhân khác; phụ huynh chưa đăng ký GIRO mới | School Admin centre B mở tab Finance | khối GIRO không có tài khoản GIRO đang hiệu lực với pháp nhân của centre B | BR-028 |
| AC-060 | Ethan chuyển từ centre A sang centre B; có class thread và inquiry với centre A trước ngày chuyển | Centre Director centre B mở tab Communication | Messages và Inquiries có các mục trước ngày chuyển, trong phạm vi quyền của Centre Director | BR-041 |

# 7. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRS này |
|---|---|
| Read view | Tab chỉ hiển thị dữ liệu của module khác, không có thao tác sửa. |
| Enrolment | Ghi danh: bước xác nhận sau cùng sau khi đăng ký (Registration); từ lúc này trẻ có trạng thái Enrolled, kể cả khi chưa tới ngày bắt đầu học hoặc chưa sinh. |
| Day record | Toàn bộ dữ liệu điểm danh của trẻ trong một ngày. |
| Void | Huỷ một bản ghi điểm danh sai; bản ghi giữ lại trong lịch sử, không tính có mặt. |
| Cảnh báo trợ cấp | Cảnh báo khi trẻ công dân Singapore học ở Centre Singapore chưa đủ số ngày đi học tối thiểu trong tháng để giữ trợ cấp ECDA; cùng điều kiện với Subsidy compliance alert ở màn điểm danh. |
| ==Payment== | ==Một lần thu tiền của trẻ, gồm một hoặc nhiều hoá đơn; payment Ad hoc thu khoản phí lẻ, không có hoá đơn.== |
| GIRO / CDA | Ghi nợ tự động từ tài khoản ngân hàng / Child Development Account (Singapore). |
| DDA reference | Số tham chiếu uỷ quyền ghi nợ trực tiếp với ngân hàng. |
| Inquiry | "Ticket" cần văn phòng trả lời hoặc form cần điền, theo loại (vd. Fees, Birthday); có status Open, In progress, Closed. |
| Announcement | Thông báo chung một chiều từ HQ hoặc Centre Director; không trả lời, không bình luận. |
| Class thread | Cuộc chat có sẵn của lớp hiện tại của trẻ: phụ huynh, mọi giáo viên lớp, Centre Director. |
| Private chat | Chat Centre Director – phụ huynh cho việc nhạy cảm; giáo viên không thấy. |
| Needs you | Việc phụ huynh còn phải làm (trả tiền, ký consent…); chỉ biến mất khi đã làm xong. |
| GIRO CDA / non-CDA | Hai tài khoản GIRO của trẻ: từ Child Development Account và từ tài khoản ngân hàng thường; xuất hoá đơn riêng. |
