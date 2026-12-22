Functional Requirements Specification

**[FRS-S6-12] Các tab tra cứu trong hồ sơ trẻ**

Dự án: Busy Bees Asia SMS Module: Children & families › Child record Tính năng: BBA-67 · 3.1.1.02 Child record tabs: Enrolment, Enrichment, Attendance, Finance (read views)

Mã tài liệu: FRS-S6-12_BBA-67 Phiên bản: 0.2 Trạng thái: Chờ xác nhận Ngày: 22/12/2026

Người soạn: Business Analysis Người duyệt: Hai Nguyen Xác nhận: BBA

# 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 18/12/2026 | Business Analysis | Tạo tài liệu | Chờ xác nhận |
| ==0.2== | ==22/12/2026== | Business Analysis | ==Cập nhật theo prototype: Enrolment là lịch sử ghi danh, mỗi lần vào lớp một dòng; 5 trạng thái dùng chung cho Enrolment và Enrichment; bộ lọc All / Current / Past; khối Days attended; nội dung Temperature alert; Bill to thành section riêng, sửa được; Deposit dạng bảng. Bỏ: Communication ở bìa; Bill to trong How this family pays; liên kết ở Payment schedule, GIRO and CDA accounts, Deposit.== | Chờ xác nhận  |

# 2. Mục tiêu và bối cảnh

==Hồ sơ trẻ gom về một chỗ những gì các module khác ghi nhận về trẻ, để giáo viên và nhân viên Centre, HQ xem nhanh thông tin của trẻ và trả lời phụ huynh mà không phải mở từng module. Tài liệu mô tả mỗi tab hiển thị thông tin gì và dữ liệu lấy từ module nào. Các tab chỉ hiển thị, không có thao tác sửa, trừ Bill to ở tab Finance; muốn thay đổi thông tin khác thì mở màn của module sở hữu qua liên kết trên tab.==

# 3. Phạm vi

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| ==**- Tab Enrolment:** lịch sử ghi danh của trẻ: mỗi lần trẻ vào một lớp (nhập học, ghi danh lại, chuyển lớp, lên lớp, chuyển Centre) là một dòng, mới nhất trước; tạm nghỉ, thôi học, tốt nghiệp không thêm dòng, chỉ đổi trạng thái của dòng đang học; chỉ xem. **- Tab Enrichment:** các lớp enrichment của trẻ, gồm lớp đang học và đã kết thúc (tên lớp, chương trình, lịch học, trainer, ngày bắt đầu, ngày kết thúc, trạng thái); chỉ xem, muốn thay đổi thì vào Learning › Enrichment. **- Tab Attendance:** thông tin điểm danh của trẻ theo từng ngày — Present / Absent / On leave, giờ check-in, giờ check-out, nhiệt độ, Temperature alert trong ngày, loại nghỉ phép; chỉ xem, muốn sửa hoặc void thì vào Daily Operations › Child attendance. **- Tab Finance:** tóm tắt cách trả phí, việc cần xử lý, payment, công nợ, lịch thanh toán, tài khoản GIRO / CDA, trợ cấp và cảnh báo trợ cấp, giảm giá, đặt cọc; chỉ xem, trừ Bill to sửa được ngay trên tab. Liên kết sang màn module, quyền xem, trạng thái rỗng.== | Các thao tác sửa, tạo, gửi (thuộc module sở hữu). Header và tab Overview Tab Guardians, Health, Documents, History Xem dưới góc nhìn phụ huynh Báo cáo và xuất dữ liệu của từng module.   |

## Các item liên quan

| Mã item / Tính năng | Tên yêu cầu | Liên quan tới BBA-67 |
|---|---|---|
| BBA-66 · 3.1.1.01 | Child record – Overview | ==Khung hồ sơ trẻ, header, tab Overview, quyền mở hồ sơ. Medical alert và nút Edit chỉ hiển thị ở tab Overview, không hiển thị ở các tab khác.== |
| BBA-142 · 3.7.2.01 | Temporary withdrawal | ==Ghi nhận tạm nghỉ của trẻ. Tab Enrolment và tab Enrichment đổi trạng thái của lớp đang học sang Temporary withdrawal; tab Attendance không có dòng cho các ngày trẻ tạm nghỉ.== |
| BBA-137 – BBA-141 · 3.7.1.01 – 3.7.1.06 | Withdrawal | ==Ghi nhận thôi học: ngày học cuối, lý do rời. Tab Enrolment đổi trạng thái của dòng đang học sang Withdrawn; lớp enrichment của trẻ kết thúc vào ngày học cuối.== |
| BBA-143 · 3.7.2.03 | Graduation – mass mode | ==Ghi nhận tốt nghiệp. Tab Enrolment đổi trạng thái của dòng đang học sang Finished.== |
| CRUD Class | Quản lý lớp học (Class) | Lớp học (Class code, Class name, Centre, Level, Programme type, Academic year) và trạng thái của trẻ trong lớp. Tab Enrolment hiển thị thông tin lớp, trạng thái của trẻ trong lớp và mở Class Detail của lớp. |
| BBA-74 · 3.2.1.02 | Temperature readings | Ghi nhận các lần đo nhiệt độ trong ngày và ngưỡng sốt. Tab Attendance hiển thị nhiệt độ và Temperature alert. |
| BBA-149, BBA-150, BBA-151 · 4.4.1.03 – 4.4.1.05 | Handover photo, pickup verification, gate temperature entry | Check-in, check-out tại cổng trên Attendance App: ảnh bàn giao, chọn người đón đã duyệt, nhập nhiệt độ khi check-in và check-out. Tab Attendance hiển thị giờ check-in, giờ check-out và nhiệt độ. |
| BBA-77 · 3.2.1.07 | Attendance correction with reason | Sửa và void bản ghi điểm danh có lý do. Tab Attendance hiển thị dữ liệu sau khi sửa; bản ghi đã void không hiển thị và không tính là ngày đi học. |
| BBA-113 · 3.2.2.01 | Subsidy compliance alert | Cài đặt và điều kiện cảnh báo trẻ chưa đủ số ngày đi học để giữ trợ cấp. Tab Finance hiển thị cảnh báo trợ cấp ở đầu tab. |
| BBA-80 · 3.6.7.01 | Payment schedule – edit per child | ==Payment template (Bill to) và payment schedule của trẻ. Tab Finance hiển thị Bill to và Payment schedule; Bill to sửa được ngay trên tab.== |
| BBA-132, BBA-133, BBA-135, BBA-136 | Invoice confirm, email, delete and void | Trạng thái hoá đơn và trạng thái thanh toán. Tab Finance hiển thị payment và số còn nợ. |
| BBA-86 · 3.6.8.03 | Discount – approve / reject | Giảm giá đã gán cho trẻ và trạng thái. Tab Finance hiển thị khối Discounts. |
| BBA-89 · 3.6.9.01, BBA-91 · 3.6.9.03 | GIRO mandate list, GIRO mandate status | ==Tài khoản GIRO của trẻ và trạng thái. Tab Finance hiển thị nhóm GIRO and CDA accounts; không có liên kết sang màn GIRO accounts.== |
| BBA-95 · 3.6.9.07 | Subsidy per child | Trợ cấp của trẻ. Tab Finance hiển thị nhóm Subsidies; sửa trợ cấp làm ở màn Subsidy per child. |

# 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | 4 tab |
|---|---|---|
| HQ Admin | Mọi Centre. | ==Thấy đủ 4 tab, mọi dữ liệu; chỉ xem Bill to, không sửa.== |
| HQ Enrolment | Mọi Centre. | Enrolment, Enrichment, Attendance; Finance theo quyền |
| HQ Finance | Mọi Centre. | ==Thấy đủ 4 tab; trọng tâm Finance; sửa được Bill to.== |
| Centre Director, School Admin | Centre của mình. | ==Thấy đủ 4 tab; sửa được Bill to.== |
| Teacher | Lớp của mình. | Enrolment, Enrichment, Attendance; không thấy Finance |
| Enrichment Trainer | Lớp enrichment của mình. | Chỉ Enrichment |
| System | Toàn hệ thống. | Đọc dữ liệu module, tính tóm tắt, áp quyền, ẩn hoặc che trường được bảo vệ. |

**Quy tắc chung:** quyền theo khu vực, quyền đặc biệt và trường được bảo vệ (Hidden / Masked / Read / Edit), điều không được làm thì không hiển thị ; HQ thấy trẻ mọi Centre, nhân viên Centre thấy trẻ Centre mình, Teacher thấy trẻ lớp mình .

# 5. Tổng quan và phân rã tính năng

| **Tab** | **Chức năng** | **Module sở hữu** | **User Story** |
|---|---|---|---|
| **Enrolment** | ==Lịch sử ghi danh: mỗi lần trẻ vào một lớp một dòng, trạng thái Not start / Inprocess / Temporary withdrawal / Withdrawn / Finished; chỉ xem.== | Enrolment; Joining & Leaving; Classes | US-001  |
| **Enrichment** | Các lớp enrichment của trẻ: lớp, lịch học, trainer, ngày bắt đầu, ngày kết thúc, trạng thái; chỉ xem. | Learning › Enrichment | US-002 |
| **Attendance** | Thông tin điểm danh theo ngày: Present / Absent / On leave, giờ check-in, giờ check-out, nhiệt độ, Temperature alert, loại nghỉ phép; chỉ xem. | Daily Operations › Child attendance | US-003 |
| **Finance** | ==Tóm tắt, việc cần xử lý, payment, công nợ, lịch thanh toán, GIRO / CDA, trợ cấp và cảnh báo trợ cấp, giảm giá, đặt cọc; chỉ xem, trừ Bill to sửa được ngay trên tab.== | Fees & Payments | US-004  |

# 6. Yêu cầu chức năng theo User Story

## 6.1 BBA-67: US-001 - ==Tab Enrolment: lịch sử ghi danh của trẻ==

### User Story

Là Teacher, tôi muốn xem nhanh trẻ đã ghi danh ở Centre, lớp, chương trình nào, từ ngày nào và sau đó có thay đổi gì (tạm nghỉ, thôi học, chuyển Centre, chuyển lớp, tốt nghiệp), để nắm tình hình của trẻ và trả lời phụ huynh mà không phải mở Enrolment hay Joining & leaving.

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | ==Tab Enrolment chỉ hiển thị, không có thao tác sửa, tạo hay bắt đầu case; gồm một bảng "Lịch sử ghi danh" (Enrolment history). Dữ liệu lấy từ Enrolment, Joining & leaving và Classes. Tab không hiển thị lịch sử thay đổi dữ liệu.== |
| FR-002 | ==Lịch sử ghi danh: mỗi lần trẻ vào một lớp (nhập học, ghi danh lại, chuyển lớp, lên lớp, chuyển Centre) là một dòng, mới nhất trước. Mỗi dòng gồm: Centre, Level, Class code, Class name, Programme type, Academic year, ngày ghi danh, ngày bắt đầu học, ngày học cuối, lý do rời, trạng thái của trẻ trong lớp. Dòng chuyển lớp, lên lớp, chuyển Centre ghi lớp mới của trẻ, ngày bắt đầu là ngày hiệu lực. Tạm nghỉ, thôi học, tốt nghiệp không thêm dòng, chỉ đổi trạng thái của dòng đang học. Ô chưa có giá trị hiển thị "—".== |
| FR-003 | Trẻ chưa sinh: dòng ghi danh hiển thị thêm ngày dự sinh. |
| FR-004 | ==Chọn một dòng thì mở màn tương ứng: dòng ghi danh mở màn ghi danh trong Enrolment; dòng chuyển lớp, lên lớp mở Class Detail của lớp trong Classes; dòng chuyển Centre mở màn tương ứng trong Joining & leaving.== |

### Functional Flow - Main

1\. Người dùng mở hồ sơ trẻ và chọn tab Enrolment (FR-001).
2\. ==Hệ thống hiển thị bảng Lịch sử ghi danh, mới nhất trước (FR-002).==
3\. Người dùng chọn một dòng để mở màn của module sở hữu (FR-004).

### Functional Flow - Alternative

1\. Trẻ đã ghi danh nhưng chưa tới ngày bắt đầu học: trạng thái Not start kèm ngày bắt đầu học (FR-002; BR-001).
2\. Trẻ chưa sinh: dòng ghi danh có ngày dự sinh (FR-003).
3\. ==Trẻ thôi học hoặc tốt nghiệp: không thêm dòng; dòng đang học đổi sang Withdrawn hoặc Finished; tab vẫn hiển thị đủ các dòng (FR-002; BR-003; BR-004).==
4\. ==Trẻ ghi danh lại sau khi thôi học, chuyển lớp, lên lớp hoặc chuyển Centre: bảng có thêm một dòng mới ở trên cùng; dòng cũ được giữ lại (FR-002; BR-003).==
5\. ==Trẻ tạm nghỉ: không thêm dòng; dòng đang học đổi sang Temporary withdrawal, hết thời gian tạm nghỉ thì trở về Inprocess (FR-002; BR-004).==

### Functional Flow - Exceptions

1\. Không có. Tab chỉ hiển thị; quyền mở hồ sơ trẻ theo Child record – Overview (BBA-66).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-001 | Ghi danh đã được xác nhận nhưng chưa tới ngày bắt đầu học thì trẻ có trạng thái Not start; ngày bắt đầu học vẫn hiển thị. |
| BR-002 | ==Mọi thay đổi sau ghi danh (tạm nghỉ, thôi học, chuyển Centre, tốt nghiệp) thuộc Joining & leaving; chuyển lớp, lên lớp thuộc Classes; tab Enrolment chỉ hiển thị.== |
| BR-003 | ==Mỗi lần trẻ vào một lớp là một dòng riêng; nhập học, ghi danh lại, chuyển lớp, lên lớp, chuyển Centre tạo dòng mới, dòng cũ không bị ghi đè hay xóa; trẻ đã thôi học, tốt nghiệp vẫn xem được. Tạm nghỉ, thôi học, tốt nghiệp không thêm dòng, chỉ đổi trạng thái của dòng đang học. Trẻ thuộc nhiều lớp trong cùng một Academic year thì mỗi lớp là một dòng.== |
| BR-004 | ==Trạng thái trẻ trong lớp, dùng chung cho tab Enrolment và tab Enrichment, gồm: Not start (chưa tới ngày bắt đầu); Inprocess (đang học); Temporary withdrawal (đang tạm nghỉ); Withdrawn (thôi học hoặc bị gỡ khỏi lớp); Finished (chuyển lớp, lên lớp, chuyển Centre, tốt nghiệp hoặc lớp kết thúc). Trạng thái lấy theo trạng thái của trẻ trong lớp ở Classes.== |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-67: UI-US-001-01 - Tab Enrolment | . |

### UI Components / Field Specification

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| ==Lịch sử ghi danh== | Bảng | Có | Mới nhất trước | — | FR-002; FR-003; BR-004; chọn một dòng mở màn của module sở hữu (FR-004).  |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-001 | ==Tab đọc từ Enrolment: mỗi lần ghi danh (Centre, ngày ghi danh, ngày bắt đầu học, ngày học cuối, lý do rời); từ hồ sơ trẻ: ngày dự sinh; từ Joining & leaving: tạm nghỉ, thôi học, chuyển Centre, tốt nghiệp (ngày hiệu lực, Centre mới, ngày học cuối, lý do rời); từ Classes: lớp (Class code, Class name, Level, Programme type, Academic year), trạng thái của trẻ trong lớp, chuyển lớp, lên lớp (lớp mới, ngày hiệu lực). Tab không ghi dữ liệu.== |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-001 | Ethan được ghi danh ở Small Wonder Tampines ngày 2025-11-24, bắt đầu học 2026-01-05, Level Nursery, lớp Nursery 1 · Sunbeams, Programme type Full Day, Academic year 2026 | Teacher mở tab Enrolment | ==Lịch sử ghi danh có 1 dòng với đủ Centre, Level, Class code, Class name, Programme type, Academic year, 2 ngày, ngày học cuối "—" và trạng thái Inprocess; không có nút sửa hay bắt đầu case== | FR-001; FR-002; DATA-001  |
| AC-002 | ghi danh của Chloe được xác nhận ngày 2026-11-11, ngày bắt đầu học 2027-01-04 | Teacher mở tab Enrolment ngày 2026-11-12 | trạng thái Not start, ngày bắt đầu học 2027-01-04 | FR-002; BR-001 |
| AC-003 | trẻ chưa sinh, ngày dự sinh 2027-01-15, đã ghi danh Level Infant Care | Teacher mở tab Enrolment | dòng ghi danh có ngày dự sinh 2027-01-15 | FR-003 |
| AC-004 | Mia Wong thôi học, ngày học cuối 2026-06-30 | Teacher mở tab Enrolment của Mia | ==không có thêm dòng; dòng đang học của Mia có ngày học cuối 2026-06-30, lý do rời trường và trạng thái Withdrawn== | FR-002; BR-003; BR-004  |
| AC-005 | Ethan có trạng thái Inprocess | Teacher mở tab Enrolment | không có thao tác đổi trạng thái hay bắt đầu case trên tab | BR-002 |
| AC-006 | ==Mia có dòng chuyển Centre== | người dùng chọn dòng đó | màn tương ứng của Joining & leaving mở | FR-004  |
| AC-007 | Mia thôi học ở Small Wonder Tampines, ngày học cuối 2026-06-30, rồi ghi danh lại ở Small Wonder Punggol, bắt đầu học 2026-09-01 | Teacher mở tab Enrolment của Mia | ==Lịch sử ghi danh có dòng Punggol ở trên cùng với trạng thái Inprocess; dòng Tampines giữ ngày học cuối 2026-06-30, lý do rời trường và trạng thái Withdrawn== | FR-002; BR-003  |
| AC-008 | Ethan được chuyển từ lớp Nursery 1 · Sunbeams sang lớp K1 1 · Sunflowers, ngày hiệu lực 2027-01-04 | ==Teacher mở tab Enrolment ngày 2027-01-04== | ==Lịch sử ghi danh có dòng mới ở trên cùng với lớp K1 1 · Sunflowers, ngày bắt đầu 2027-01-04, trạng thái Inprocess; dòng Nursery 1 · Sunbeams được giữ lại với trạng thái Finished== | FR-002; BR-002; BR-003  |
| AC-009 | Mia tạm nghỉ từ 2026-11-02 đến 2026-11-13 | Teacher mở tab Enrolment của Mia ngày 2026-11-05 | ==không có thêm dòng; dòng đang học của Mia có trạng thái Temporary withdrawal== | FR-002; BR-004  |
| AC-010 | Sophie Tan tốt nghiệp, ngày học cuối 2026-11-27 | Teacher mở tab Enrolment của Sophie | ==không có thêm dòng; dòng đang học của Sophie có ngày học cuối 2026-11-27 và trạng thái Finished== | FR-002; BR-004  |

## 6.2 BBA-67: US-002 - Tab Enrichment: các lớp enrichment của trẻ

### User Story

Là Teacher, tôi muốn xem nhanh trẻ đã và đang học lớp enrichment nào, lịch học, trainer, từ ngày nào tới ngày nào, để biết lịch của trẻ trong ngày và trả lời phụ huynh.

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-005 | Tab Enrichment chỉ hiển thị các lớp enrichment trẻ đã và đang học; không có thao tác thêm, sửa hay gỡ trẻ khỏi lớp. Dữ liệu lấy từ Learning › Enrichment. |
| FR-006 | ==Hiển thị mỗi lần trẻ được đăng ký vào một lớp enrichment: Class name, Programme, Schedule, Trainer, Start date, End date, Status theo BR-004: Not start / Inprocess / Temporary withdrawal / Withdrawn / Finished.== |
| FR-007 | ==Bộ lọc All / Current / Past, mặc định All: Current hiển thị lớp Not start, Inprocess, Temporary withdrawal; Past hiển thị lớp Withdrawn, Finished.== |
| FR-008 | Lớp trẻ đang học hiển thị End date là "—". |
| FR-009 | ==Lớp ở trạng thái Withdrawn hoặc Finished hiển thị lý do trẻ rời lớp, là một trong ba giá trị: "Removed from the class", "Class closed", "Left the school".== |
| FR-010 | Xem chi tiết thông tin của Enrichment mà trẻ đang học. Chọn vào lớp trẻ đang học tại tab Enrichment. Hệ thống điều hướng đến Learning |
| FR-011 | Trẻ chưa học lớp enrichment nào: hiển thị "No enrichment programme for this child." |

### Functional Flow - Main

1\. ==Người dùng chọn tab Enrichment; hệ thống hiển thị các lớp của trẻ (FR-005, FR-006, FR-007).==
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
| BR-008 | ==Mỗi trẻ trong lớp có ngày bắt đầu; End date chỉ có khi trẻ rời lớp. Enrichment team gỡ trẻ khỏi lớp phải nhập ngày kết thúc; trạng thái là Withdrawn, lý do rời lớp là "Removed from the class".== |
| BR-009 | ==Trẻ thôi học ở Centre thì mọi lớp enrichment trẻ đang học kết thúc: End date là ngày học cuối của trẻ, trạng thái là Withdrawn, lý do rời lớp là "Left the school". Trẻ tạm nghỉ ở Centre thì các lớp enrichment đang học có trạng thái Temporary withdrawal trong thời gian đó.== |
| BR-010 | ==Lớp bị đóng thì trẻ đang học trong lớp có End date là ngày đóng lớp, trạng thái là Finished, lý do rời lớp là "Class closed".== |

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
| ==All / Current / Past== | Bộ lọc | Có | ==All== | — | FR-007.  |
| Section Enrichment programmes | Danh sách | Có | Start date mới nhất trước | — | Các cột ở FR-006; tên lớp là liên kết (FR-010). |
| Lý do rời lớp | Text | ==Khi trạng thái Withdrawn hoặc Finished== | — | — | FR-009; BR-008; BR-009; BR-010.  |
| Trạng thái rỗng | Text | Khi không có lớp | "No enrichment programme for this child." | — | FR-011. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-002 | ==Tab đọc từ Learning › Enrichment: lớp (class name, programme, weekdays, start time, end time, trainer, status Active / Closed, ngày đóng lớp), trẻ trong lớp (start date, end date, status theo BR-004, cách kết thúc: gỡ khỏi lớp, lớp đóng, thôi học ở Centre); từ Joining & leaving: thời gian tạm nghỉ. Tab không ghi dữ liệu.== |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-011 | Ethan học Mandarin Explorers (thứ Ba 15:30–16:15) và Speech & Drama (thứ Năm 15:30–16:30) từ 2026-07-01 | Teacher mở tab Enrichment | ==có 2 dòng, mỗi dòng có Class name, Programme, Schedule, Trainer, Start date 2026-07-01, End date "—", Status Inprocess== | FR-006; FR-007; FR-008; DATA-002  |
| AC-012 | Ethan học 2 lớp enrichment | Teacher xem tab Enrichment | không có nút thêm, sửa hay gỡ trẻ khỏi lớp | FR-005; BR-006; BR-007 |
| AC-013 | Enrichment team gỡ Ethan khỏi Little Chefs, End date 2026-06-30 | Teacher chọn Past | ==Little Chefs hiện Status Withdrawn, End date 2026-06-30, "Removed from the class"== | FR-007; FR-009; BR-008  |
| AC-014 | lớp Art Explorers bị đóng ngày 2026-12-18 khi Ethan đang học | Teacher chọn Past | ==Art Explorers hiện Status Finished, End date 2026-12-18, "Class closed"== | FR-009; BR-010  |
| AC-015 | Lucas thôi học ở Centre, ngày học cuối 2026-10-31, đang học Speech & Drama | Teacher mở tab Enrichment sau 2026-10-31 | ==Speech & Drama ở Past với Status Withdrawn, End date 2026-10-31 và "Left the school"== | FR-009; BR-009  |
| AC-016 | Teacher đang xem tab Enrichment | chọn "Mandarin Explorers" | màn chi tiết lớp Mandarin Explorers trong Learning › Enrichment mở | FR-010 |
| AC-017 | Adam chưa học enrichment | Teacher mở tab Enrichment | hiện "No enrichment programme for this child." | FR-011 |
| AC-018 | Enrichment Trainer dạy Speech & Drama, Adam không học lớp này | trainer tìm Adam | không mở được hồ sơ Adam | VAL-001; BR-005 |
| AC-044 | ==Ethan học Mandarin Explorers (Inprocess) và đã bị gỡ khỏi Little Chefs (Withdrawn)== | ==Teacher mở tab Enrichment, rồi chọn Current, rồi chọn Past== | ==mặc định All hiển thị cả 2 lớp; Current chỉ còn Mandarin Explorers; Past chỉ còn Little Chefs== | ==FR-007; BR-004== |

## 6.3 BBA-67: US-003 - Tab Attendance: thông tin điểm danh của trẻ

### User Story

Là Teacher, tôi muốn xem nhanh thông tin điểm danh của trẻ theo từng ngày (có mặt, vắng hay nghỉ phép, giờ check-in, giờ check-out, nhiệt độ) và biết ngay khi trẻ sốt trong ngày hôm nay.

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-012 | Tab Attendance chỉ hiển thị, dữ liệu lấy từ Daily Operations › Child attendance; tab không có thao tác sửa, void. |
| FR-013 | Bảng "Attendance" liệt kê điểm danh theo ngày, mới nhất trước, gồm các cột: Date, Status, Check-in, Temp-In, Check-out, Temp-Out, Leave. Không có cột Child, Class, Centre vì tab nằm trong hồ sơ của một trẻ. Ô chưa có giá trị hiển thị "—". |
| FR-014 | Ngày nghỉ phép: Status là On leave, cột Leave hiển thị loại nghỉ (Personal / Medical). |
| FR-015 | ==Khi bản ghi điểm danh hôm nay có lần đo từ ngưỡng sốt trở lên, đầu tab hiển thị thanh "Temperature alert" gồm ngày, từng lần đo từ ngưỡng sốt trở lên (lần đo, giờ, nhiệt độ) và ngưỡng nhiệt độ (Temperature limit).== |
| FR-016 | Tab chỉ hiển thị điểm danh lớp chính tại Centre; không hiển thị điểm danh lớp enrichment. |
| FR-017 | Trẻ chưa có bản ghi điểm danh nào (ví dụ chưa tới ngày bắt đầu học): hiển thị "No attendance recorded yet." |
| FR-030 | ==Khối "Days attended" trên bảng Attendance gồm: số ngày đi học trong tháng này (this month); số ngày đi học trong học kỳ này (this term), đang giữa hai học kỳ thì lấy học kỳ vừa kết thúc (last term); số ngày vắng đã ghi nhận (absences recorded).== |

### Functional Flow - Main

1\. ==Người dùng chọn tab Attendance; hệ thống hiển thị khối Days attended và bảng Attendance, mới nhất trước (FR-030; FR-013).==

### Functional Flow - Alternative

1\. Hôm nay trẻ có lần đo nhiệt độ từ ngưỡng sốt trở lên: đầu tab hiển thị Temperature alert (FR-015; BR-012).
2\. Ngày nghỉ phép theo đơn đã duyệt: Status là On leave, cột Leave hiển thị loại nghỉ (FR-014; BR-013).

### Functional Flow - Exceptions

1\. Trẻ chưa có bản ghi điểm danh nào: hiển thị thông báo rỗng (VAL-002).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-011 | Mỗi trẻ được điểm danh một lần mỗi ngày; lần check-in đó là bản ghi điểm danh; ngày có check-in không bị void là một ngày đi học. |
| BR-012 | Temperature alert chỉ xét bản ghi điểm danh của hôm nay và liệt kê mọi lần đo trong ngày từ ngưỡng sốt trở lên. Hôm nay không có lần đo nào từ ngưỡng sốt trở lên thì không hiển thị. |
| BR-013 | Ngày nghỉ phép hiện On leave tự động từ đơn nghỉ đã duyệt. |
| BR-014 | Sửa thông tin điểm danh; tab hiển thị dữ liệu sau khi cập nhật. Bản ghi đã void không hiển thị trên tab và không tính là ngày đi học; bản ghi tạo lại sau khi void hiển thị như bản ghi thường. |
| BR-015 | Điểm danh lớp enrichment tách riêng, không có trong tab và không tính vào chuyên cần của trẻ. |
| BR-016 | Ngày chưa điểm danh và các ngày trẻ tạm nghỉ (temporary withdrawal) không có dòng trên tab. |
| BR-028 | ==Days attended đếm ngày có Status Present (BR-011); số ngày vắng đếm ngày có Status Absent; bản ghi đã void và ngày tạm nghỉ không được tính. Học kỳ lấy theo năm học, học kỳ của Centre.== |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-002 | Trẻ chưa có bản ghi điểm danh nào. | Hiển thị "No attendance recorded yet." (FR-017). |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-67: UI-US-003-01 - Tab Attendance | Prototype: Sprint 6 › Child record › Attendance |

### UI Components / Field Specification

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Temperature alert | Thanh cảnh báo | Khi hôm nay có lần đo từ ngưỡng sốt | — | BR-012 | FR-015. |
| ==Days attended== | ==3 ô tóm tắt== | Có | — | BR-028 | ==FR-030.== |
| Bảng Attendance | Bảng | Có | Mới nhất trước | VAL-002 | Các cột ở FR-013. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-003 | ==Tab đọc từ Daily Operations › Child attendance: bản ghi điểm danh (ngày, Status, giờ check-in, giờ check-out, đã void hay chưa), các lần đo nhiệt độ (lần đo, giờ, nhiệt độ), nghỉ phép (loại), thời gian tạm nghỉ; ngưỡng sốt theo quốc gia; từ Academic Year - Term: học kỳ của Centre (tên, từ ngày, đến ngày). Tab không đọc điểm danh enrichment, không đọc dữ liệu tài chính và không ghi dữ liệu.== |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-019 | Ethan có mặt ngày 29/11/2026: check-in 08:12, nhiệt độ 36,5 °C; check-out 17:20, nhiệt độ 36,7 °C | Teacher mở tab Attendance của Ethan | dòng 29/11/2026 có Status Present, Check-in 08:12, Temp-In 36,5 °C, Check-out 17:20, Temp-Out 36,7 °C, Leave "—"; không có cột Child, Class, Centre | FR-013; BR-011; DATA-003 |
| AC-020 | hôm nay Ethan check-in lúc 08:05 với nhiệt độ 37,9 °C, chưa check-out; ngưỡng sốt 37,5 °C | Teacher mở tab Attendance | ==đầu tab hiển thị Temperature alert với ngày hôm nay, lần đo Check-in 08:05 · 37,9 °C và Temperature limit 37,5 °C== | FR-015; BR-012  |
| AC-021 | hôm nay Ethan check-in với nhiệt độ 36,6 °C; hôm qua có lần đo 37,8 °C | Teacher mở tab Attendance | không có Temperature alert | FR-015; BR-012 |
| AC-022 | Mia nghỉ phép Medical ngày 20 và 21/10/2026, đơn đã duyệt | Teacher mở tab Attendance | hai ngày có Status On leave, cột Leave hiển thị Medical, các cột giờ và nhiệt độ hiển thị "—" | FR-014; BR-013 |
| AC-023 | bản ghi ngày 14/10/2026 của Ethan bị void vì check-in nhầm trẻ, sau đó được tạo lại với check-in 10:25 | Teacher mở tab Attendance | chỉ có một dòng 14/10/2026, Check-in 10:25 | BR-014 |
| AC-024 | Centre Director đang xem tab Attendance của Ethan | Centre Director xem bảng Attendance | không có nút sửa hay void trên tab | FR-012; BR-014 |
| AC-025 | Mia học lớp enrichment Art Explorers và được điểm danh có mặt ở lớp đó ngày 14/10/2026 | Teacher mở tab Attendance | không có buổi Art Explorers trong bảng | FR-016; BR-015 |
| AC-026 | Mia tạm nghỉ từ 02/11/2026 đến 13/11/2026 | Teacher mở tab Attendance của Mia | không có dòng nào từ 02/11/2026 đến 13/11/2026 | BR-016 |
| AC-027 | Chloe đã ghi danh, ngày bắt đầu học 04/01/2027, chưa có bản ghi điểm danh | Teacher mở tab Attendance của Chloe | hiển thị "No attendance recorded yet." | FR-017; VAL-002 |
| AC-045 | ==hôm nay là 22/12/2026; học kỳ Term 4 của Centre kết thúc 18/12/2026, học kỳ sau chưa bắt đầu; Ethan có 14 ngày Present trong tháng 12, 52 ngày Present trong Term 4 và 3 ngày Absent== | Teacher mở tab Attendance | ==khối Days attended hiển thị 14 this month, 52 last term, 3 absences recorded== | ==FR-030; BR-028== |

## 6.4 BBA-67: US-004 - Tab Finance: payment, công nợ, GIRO

### User Story

==Là HQ Finance, tôi muốn xem trên hồ sơ trẻ cách gia đình trả phí, các payment và số còn nợ, việc cần xử lý, lịch thanh toán, tài khoản GIRO / CDA, trợ cấp, giảm giá, tiền đặt cọc, đổi người nhận hoá đơn khi gia đình yêu cầu, và mở nhanh màn của Fees & Payments, để trả lời phụ huynh và xử lý công nợ.==

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-018 | ==Khối "How this family pays" gồm: - Payment method; - Deposit held kèm pháp nhân giữ cọc; - Outstanding (tổng còn nợ).== |
| FR-019 | Khi có việc cần xử lý, đầu tab hiển thị thanh "Action needed" kèm số việc. Chọn View mở danh sách "What needs doing"; từ mỗi việc mở được payment hoặc màn xử lý tương ứng ở Fees & Payments. |
| FR-020 | Khi trẻ chưa đủ số ngày đi học tối thiểu trong tháng để giữ trợ cấp, đầu tab hiển thị cảnh báo trợ cấp kèm số ngày đã đi học, số ngày tối thiểu và số ngày còn lại trong tháng. |
| FR-021 | Bảng "Payments" liệt kê payment của trẻ, mới nhất trước, lọc được All / Outstanding. Cột: Payment No., Type, Payer, No. of invoices, Total payable, Collected, Outstanding, Status. Chọn một dòng thì mở màn chi tiết payment. |
| FR-022 | ==Payment schedule: số tiền từng tháng (Month, Fee, Discount, To pay); chỉ xem, không có liên kết sang màn khác.== |
| FR-023 | ==GIRO and CDA accounts: tài khoản GIRO của trẻ (Type, Bank · account, DDA reference, Submitted as, Status, Pays by GIRO); chỉ xem, không có liên kết sang màn khác.== |
| FR-024 | Subsidies: trợ cấp của trẻ (Subsidy, Per month, Expires, ECDA form, Reference). |
| FR-025 | Discounts: giảm giá đã gán cho trẻ (Discount, Rate, Period, From → to, Added by, Applied). |
| FR-026 | ==Deposit: bảng tiền đặt cọc, mỗi khoản cọc một dòng (Received, Reference, Amount, Remaining); chỉ xem, không có liên kết sang màn khác.== |
| FR-027 | Tiền đặt cọc hiển thị đầy đủ hoặc che theo vai trò người xem. |
| FR-028 | Trẻ chưa có dữ liệu thanh toán: hiển thị "No billing yet for this child." |
| FR-029 | ==Ngoài Bill to, tab chỉ xem, không có thao tác thêm, sửa, xóa; thay đổi thực hiện ở Fees & Payments.== |
| FR-031 | ==Section "Bill to" nằm dưới khối How this family pays, hiển thị người nhận hoá đơn dạng bảng. Parent: chỉ hiển thị Recipient là Parent, không hiển thị tên. Company: hiển thị Recipient, Company name, Registration number, Billing email, Billing address. Người có quyền chọn Edit ở section để đổi: chọn Parent hoặc Company; chọn Company thì chọn một công ty trong danh sách, hệ thống hiển thị mã số đăng ký, email và địa chỉ nhận hoá đơn của công ty đó.== |

### Functional Flow - Main

1\. ==HQ Finance chọn tab Finance; hệ thống hiển thị Action needed (khi có việc), cảnh báo trợ cấp (khi đủ điều kiện), How this family pays, Bill to, bảng Payments và các khối Payment schedule, GIRO and CDA accounts, Subsidies, Discounts, Deposit (FR-018 đến FR-021, FR-022 đến FR-026).==
2\. HQ Finance chọn một payment; hệ thống mở màn chi tiết payment (FR-021).
3\. ==Ngoài Bill to, tab không có thao tác thêm, sửa, xóa; muốn thay đổi, HQ Finance mở màn của Fees & Payments (FR-029).==

### Functional Flow - Alternative

1\. Có việc cần xử lý: HQ Finance chọn View ở thanh Action needed, rồi chọn "View payment" hoặc "Open in {màn}" ở một việc (FR-019; BR-021).
2\. ==Đổi người nhận hoá đơn: người dùng chọn Edit ở Bill to, chọn Parent hoặc Company, chọn công ty khi là Company, rồi chọn Save changes; hệ thống lưu, ghi lịch sử và hiển thị người nhận mới (FR-031; BR-022; BR-029; BR-030).==
3\. ==HQ Finance chọn bộ lọc Outstanding: bảng chỉ còn payment có Outstanding lớn hơn 0 (FR-021; BR-020).==
4\. ==Trẻ công dân Singapore chưa đủ số ngày đi học tối thiểu trong tháng: đầu tab hiển thị cảnh báo trợ cấp (FR-020; BR-025).==
5\. ==Trẻ ở Centre Malaysia: không có nhóm GIRO and CDA accounts và Subsidies (VAL-003).==
6\. ==Trẻ chưa có dữ liệu thanh toán: hiển thị "No billing yet for this child." (FR-028).==

### Functional Flow - Exceptions

1\. Vai trò không được xem tab Finance: tab không hiển thị (VAL-004).
2\. ==Chọn Company nhưng chưa chọn công ty: hệ thống không lưu và báo tại trường Company (VAL-005).==

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-017 | Nhóm GIRO and CDA accounts, Subsidies và cảnh báo trợ cấp chỉ có với trẻ học ở Centre Singapore. Số tiền hiển thị theo tiền tệ của Centre. |
| BR-018 | Số tài khoản GIRO luôn che, chỉ hiện 4 số cuối. |
| BR-019 | Payment method lấy từ hồ sơ trẻ. |
| BR-020 | Số liệu và trạng thái của payment (Total payable, Collected, Outstanding, Status, Earliest due date, số ngày quá hạn) lấy từ Fees & Payments. Outstanding ở How this family pays là tổng Outstanding của các payment. |
| BR-021 | What needs doing gồm việc cần xử lý do Fees & Payments ghi nhận và các payment quá hạn. Không có việc nào thì không hiển thị Action needed. |
| BR-022 | ==Bill to mặc định là Parent. Người nhận hoá đơn phía phụ huynh là người có vai trò Billing contact ở tab Relationship, không hiển thị ở tab Finance.== |
| BR-023 | Một trẻ có tối đa 2 tài khoản GIRO: GIRO CDA và GIRO. |
| BR-024 | Tài khoản GIRO đăng ký theo pháp nhân của Centre; trẻ chuyển sang Centre thuộc pháp nhân khác thì phụ huynh đăng ký GIRO lại. |
| BR-025 | Cảnh báo trợ cấp dùng cùng điều kiện và số liệu với Subsidy compliance alert; cảnh báo chỉ để nhắc, không làm thay đổi điểm danh, trợ cấp hay hoá đơn. |
| BR-026 | Trợ cấp còn tối đa 30 ngày tới ngày hết hạn có nhãn "Expires soon". |
| BR-027 | Giảm giá không được áp vào hoá đơn hiển thị Not applied kèm lý do. |
| BR-029 | ==Centre Director, School Admin và HQ Finance được sửa Bill to; HQ Admin chỉ xem. Mỗi lần lưu ghi lịch sử: người sửa, thời điểm, giá trị cũ và giá trị mới.== |
| BR-030 | ==Danh sách Company chỉ gồm công ty cùng quốc gia với Centre của trẻ. Đổi Bill to không làm thay đổi payment và hoá đơn đã tạo.== |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-003 | Trẻ thuộc Centre Malaysia. | Không hiển thị nhóm GIRO and CDA accounts và Subsidies. |
| VAL-004 | Vai trò không có quyền xem Fees & Payments (Teacher, HQ Enrolment). | Không hiển thị tab Finance. |
| VAL-005 | ==Bill to là Company nhưng chưa chọn công ty.== | ==Không lưu; báo "Select a company." tại trường Company.== |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-67: UI-US-004-01 - Tab Finance | Prototype: Sprint 6 › Child record › Finance |

### UI Components / Field Specification

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Action needed | Thanh cảnh báo + nút View | Khi có việc cần xử lý | — | BR-021 | View mở hộp What needs doing (FR-019). |
| Cảnh báo trợ cấp | Thanh cảnh báo | Khi đủ điều kiện | — | BR-025 | FR-020. |
| How this family pays | ==3 ô tóm tắt== | Có | — | FR-027 | FR-018.  |
| ==Bill to== | ==Section dạng bảng; nút Edit mở hộp thoại; lựa chọn Parent / Company; danh sách Company== | ==Có; Company bắt buộc khi chọn Company== | ==Parent== | ==BR-022; BR-029; BR-030; VAL-005== | ==FR-031.== |
| Payments | Bảng + bộ lọc All / Outstanding | Có | All; mới nhất trước | BR-020 | Chọn dòng mở màn chi tiết payment (FR-021). |
| ==Deposit== | Bảng | Có | — | FR-027 | ==Mỗi khoản cọc một dòng (FR-026).== |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-004 | ==Tab đọc payment method từ hồ sơ trẻ; từ Fees & Payments: bill to (Parent / Company), công ty (tên, mã số đăng ký, email, địa chỉ nhận hoá đơn, quốc gia), payment (mã, ngày tạo, type, payer, số hoá đơn, Total payable, Collected, Outstanding, status, earliest due date, số ngày quá hạn), việc cần xử lý (tên việc, mã tham chiếu, số tiền, ngày, ghi chú, màn xử lý), GIRO / CDA account (type, bank, masked number, DDA reference, submitted as, status, pays by GIRO), subsidy (name, monthly amount, expiry date, ECDA form, reference), danh sách trẻ trong Subsidy compliance alert (số ngày đã đi học, số ngày tối thiểu), discount (name, rate, period, from, to, added by, applied / not applied reason), deposit (date, reference, amount, remaining, entity), payment schedule (month, fee, discount). Tab chỉ ghi Bill to của trẻ và lịch sử sửa Bill to.== |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-028 | ==Ethan có payment method GIRO, Bill to Parent, cọc 1.180 SGD ở Small Wonder Preschools Pte Ltd, tổng còn nợ 992,98 SGD== | HQ Finance mở tab Finance | ==How this family pays hiển thị GIRO; "SGD 1,180.00" kèm Small Wonder Preschools Pte Ltd; Outstanding "SGD 992.98"; section Bill to có một dòng Recipient là Parent, không hiển thị tên== | ==FR-018; FR-031; BR-020; BR-022; DATA-004== |
| AC-029 | Ethan có 7 payment, 3 payment còn nợ: PAY-00118 (655,40 SGD), PAY-00104 (200,00 SGD), PAY-00091 (137,58 SGD) | HQ Finance chọn bộ lọc Outstanding | bộ lọc hiển thị All (7) và Outstanding (3); bảng chỉ còn PAY-00118, PAY-00104, PAY-00091 | FR-021; BR-020 |
| AC-030 | PAY-00104 gồm hoá đơn SW-TAM-2026-11-0071 (200,00 SGD, chưa thu) và SW-TAM-2026-11-0072 (655,40 SGD, đã thu đủ); hạn thanh toán của cả hai đã qua 12 ngày | HQ Finance xem dòng PAY-00104 | Total payable "SGD 855.40", Collected "SGD 655.40", Outstanding "SGD 200.00", Status Partially paid, "12 days overdue" | FR-021; BR-020 |
| AC-031 | ADH-00019 là payment Ad hoc đã void | HQ Finance xem bảng Payments | dòng ADH-00019 có Type Ad hoc, Status Voided, Total payable "SGD 0.00" | FR-021; BR-020 |
| AC-032 | Ethan có việc Refund failed (RF-0032, 45,00 SGD), GIRO deduction rejected (SW-TAM-2026-11-0071, 200,00 SGD, "OCBC · Insufficient funds") và 2 payment quá hạn PAY-00104, PAY-00091 | HQ Finance mở tab Finance và chọn View | thanh Action needed hiển thị "4 items to resolve"; hộp What needs doing có 4 việc theo ngày, mới nhất trước; Payment overdue có nút "View payment", Refund failed có nút "Open in Refunds", GIRO deduction rejected có nút "Open in GIRO accounts" | FR-019; BR-021 |
| AC-033 | như AC-032 | HQ Finance chọn "View payment" ở việc Payment overdue của PAY-00091 | màn chi tiết PAY-00091 mở | FR-019 |
| AC-034 | Ethan có tài khoản GIRO CDA OCBC 501-882-7788 (e-GIRO) và GIRO DBS 072-311-4021 (Paper form), cả hai Active | School Admin chọn nhóm GIRO and CDA accounts | nhóm hiển thị "GIRO and CDA accounts (2)"; dòng "OCBC · •••7788", CDA-2026-0144, e-GIRO, Active, Yes và dòng "DBS · •••4021", DDA-2025-0981, Paper form, Active, Yes | FR-023; BR-018; BR-023 |
| AC-035 | Basic subsidy của Ethan hết hạn 30/06/2027; Additional subsidy hết hạn sau 18 ngày | người dùng chọn nhóm Subsidies | Additional subsidy có nhãn "Expires soon"; Basic subsidy không có nhãn | FR-024; BR-026 |
| AC-036 | Ethan là công dân Singapore ở Centre Singapore; cài đặt Subsidy compliance alert: ngày cảnh báo 18, tối thiểu 4 ngày; ngày 20/10/2026 Ethan mới đi học 2 ngày trong tháng | HQ Finance mở tab Finance | đầu tab hiển thị cảnh báo trợ cấp với Days attended 2, Minimum days 4, Days left this month 12; trợ cấp và hoá đơn của Ethan không đổi | FR-020; BR-025 |
| AC-037 | Ethan ở Centre Singapore có Staff child discount 50% và Second child discount 5%, cùng áp cho học phí | người dùng chọn nhóm Discounts | Staff child discount hiển thị Applied; Second child discount hiển thị Not applied kèm lý do "Only one discount applies to an invoice; the higher one is used." | FR-025; BR-027 |
| AC-038 | cọc của Ethan là trường che với School Admin | School Admin mở tab Finance và chọn nhóm Deposit | ==bảng Deposit có 1 dòng; Deposit held, Amount, Remaining hiển thị "SGD •••••"== | FR-026; FR-027  |
| AC-039 | payment schedule năm 2026 của Ethan có Fee 1.710,80 SGD và Discount 855,40 SGD mỗi tháng | HQ Finance mở tab Finance | Payment schedule hiển thị mỗi tháng từ Jan 2026 tới Dec 2026 một dòng, To pay "SGD 855.40" | FR-022 |
| AC-040 | Adam thuộc Centre Malaysia, payment method Bank transfer | HQ Finance mở tab Finance | số tiền hiển thị bằng MYR; không có nhóm GIRO and CDA accounts và Subsidies | VAL-003; BR-017; BR-019 |
| AC-041 | Chloe đã ghi danh, chưa có dữ liệu thanh toán | HQ Finance mở tab Finance của Chloe | hiển thị "No billing yet for this child." | FR-028 |
| AC-042 | Teacher không có quyền xem Fees & Payments | Teacher mở hồ sơ Ethan | không có tab Finance | VAL-004 |
| AC-043 | HQ Finance có quyền sửa trong Fees & Payments | HQ Finance mở tab Finance của Ethan | ==chỉ Bill to có nút Edit; các khối khác không có nút thêm, sửa, xóa, kể cả payment method, Subsidies== | FR-029  |
| AC-046 | ==Bill to của Ethan là Parent== | ==Centre Director chọn Edit ở Bill to, chọn Company, chọn ABC Technology Pte Ltd rồi chọn Save changes== | ==bảng Bill to hiển thị Company, ABC Technology Pte Ltd, mã số đăng ký, email và địa chỉ nhận hoá đơn; lịch sử ghi Parent → Company · ABC Technology Pte Ltd, người sửa và thời điểm; bảng Payments không đổi== | ==FR-031; BR-029; BR-030== |
| AC-047 | ==hộp thoại Edit bill to đang mở== | ==người dùng chọn Company, không chọn công ty và chọn Save changes== | ==hệ thống báo "Select a company."; Bill to không đổi== | VAL-005  |
| AC-048 | ==Bill to của Ethan là ABC Technology Pte Ltd== | ==HQ Finance chọn Edit, chọn Parent rồi chọn Save changes== | ==bảng Bill to chỉ còn Recipient là Parent, không còn thông tin công ty== | ==FR-031; BR-022== |
| AC-049 | ==Adam thuộc Centre Malaysia== | ==School Admin của Centre mở Edit bill to và chọn Company== | ==danh sách chỉ có công ty ở Malaysia== | BR-030  |
| AC-050 | ==HQ Admin chỉ được xem Bill to== | ==HQ Admin mở tab Finance của Ethan== | ==Bill to hiển thị đủ thông tin, không có nút Edit== | BR-029  |
| AC-051 | ==Ethan có payment schedule, tài khoản GIRO, khoản cọc và việc cần xử lý== | HQ Finance mở tab Finance | ==Payment schedule, GIRO and CDA accounts, Deposit không có liên kết sang màn khác; What needs doing vẫn có nút "View payment" và "Open in {màn}"== | ==FR-019; FR-022; FR-023; FR-026== |

# 7. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRS này |
|---|---|
| Read view | ==Tab chỉ hiển thị dữ liệu của module khác, không có thao tác sửa. Ngoại lệ: Bill to ở tab Finance.== |
| Enrolment | Ghi danh: bước xác nhận sau cùng sau khi đăng ký (Registration); từ lúc này trẻ có trạng thái Enrolled, kể cả khi chưa tới ngày bắt đầu học hoặc chưa sinh. |
| Day record | Toàn bộ dữ liệu điểm danh của trẻ trong một ngày. |
| Void | Huỷ một bản ghi điểm danh sai; bản ghi giữ lại trong lịch sử, không tính có mặt. |
| Cảnh báo trợ cấp | Cảnh báo khi trẻ công dân Singapore học ở Centre Singapore chưa đủ số ngày đi học tối thiểu trong tháng để giữ trợ cấp ECDA; cùng điều kiện với Subsidy compliance alert ở màn điểm danh. |
| Payment | Một lần thu tiền của trẻ, gồm một hoặc nhiều hoá đơn; payment Ad hoc thu khoản phí lẻ, không có hoá đơn. |
| GIRO / CDA | Ghi nợ tự động từ tài khoản ngân hàng / Child Development Account (Singapore). |
| DDA reference | Số tham chiếu uỷ quyền ghi nợ trực tiếp với ngân hàng. |
| GIRO CDA / non-CDA | Hai tài khoản GIRO của trẻ: từ Child Development Account và từ tài khoản ngân hàng thường; xuất hoá đơn riêng. |
