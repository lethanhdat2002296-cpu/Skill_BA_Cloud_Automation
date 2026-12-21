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

Hồ sơ trẻ gom về một chỗ những gì các module khác ghi nhận về trẻ, để nhân viên Centre và HQ trả lời phụ huynh, kiểm tra học phí hay điểm danh mà không phải mở từng module. Mô tả trên Plane: các tab chỉ đọc gồm lịch sử ghi danh (centre, lớp, programme, các ngày, thay đổi trạng thái), chương trình enrichment, điểm danh (tổng hợp và theo ngày), tài chính (hoá đơn, số dư, GIRO), trao đổi (announcement, message, request); mỗi tab dẫn tới màn của module sở hữu.

# 3. Phạm vi

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| - Tab Enrolment: lịch sử ghi danh của trẻ (mỗi lần ghi danh một dòng) và các thay đổi sau ghi danh (tạm nghỉ, thôi học, chuyển Centre, chuyển lớp, tốt nghiệp); chỉ xem. - Tab Enrichment: lịch sử đăng ký lớp enrichment của trẻ, gồm lớp đang học và đã kết thúc (tên lớp, chương trình, lịch học, trainer, ngày bắt đầu, ngày kết thúc, trạng thái); chỉ xem, muốn thay đổi thì vào Learning › Enrichment. - Tab Attendance: lịch sử đi học của trẻ theo từng ngày — check-in, check-out (giờ, người đưa đón và quan hệ với trẻ, ảnh), các lần đo nhiệt độ, đi muộn, đón muộn, nghỉ phép, void, bản ghi đã sửa và cảnh báo trợ cấp khi trẻ chưa đủ số ngày đi học; chỉ xem, muốn sửa hoặc void thì vào Daily Operations › Child attendance. - Tab Finance: tóm tắt thanh toán, việc cần làm, hoá đơn, công nợ, tài khoản GIRO / CDA, trợ cấp và cảnh báo trợ cấp, giảm giá, đặt cọc, lịch thanh toán; chỉ xem. - Tab Communication: Announcements, Messages, Inquiries, Surveys & consents và Notifications (phụ huynh thấy gì, việc còn phải làm). Liên kết sang màn module, quyền xem, trạng thái rỗng. | Các thao tác sửa, tạo, gửi (thuộc module sở hữu). Header và tab Overview Tab Guardians, Health, Documents, History Xem dưới góc nhìn phụ huynh Báo cáo và xuất dữ liệu của từng module. |

## Các item liên quan

| Mã item / Tính năng | Tên yêu cầu | Liên quan tới BBA-67 |
|---|---|---|
| BBA-66 · 3.1.1.01 | Child record – Overview | Khung hồ sơ trẻ, header, tab Overview, quyền mở hồ sơ. |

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
| **Enrolment** | Lịch sử ghi danh, thay đổi sau ghi danh; chỉ xem. | Enrolment; Joining & Leaving | US-001 |
| **Enrichment** | Lịch sử đăng ký lớp enrichment của trẻ: lớp, lịch học, trainer, ngày bắt đầu, ngày kết thúc, trạng thái; chỉ xem. | Learning › Enrichment | US-002 |
| **Attendance** | Lịch sử đi học theo ngày, chi tiết một ngày mở rộng trong dòng, cảnh báo trợ cấp; chỉ xem. | Daily Operations › Child attendance | US-003 |
| **Finance** | Tóm tắt, việc cần làm, hoá đơn, công nợ, GIRO / CDA, trợ cấp và cảnh báo trợ cấp, giảm giá, đặt cọc; chỉ xem. | Fees & Payments | US-004 |
| **Communication** | Announcements, Messages, Inquiries, Surveys & consents, Notifications. | Communication | US-005 |

# 6. Yêu cầu chức năng theo User Story

## 6.1 BBA-67: US-001 - Tab Enrolment: thông tin ghi danh của trẻ

### User Story

Là School Admin, tôi muốn xem trên hồ sơ trẻ lịch sử ghi danh của trẻ: các lần trẻ được ghi danh vào Centre, lớp, chương trình nào, từ ngày nào tới ngày nào và sau đó đã có thay đổi gì, để trả lời phụ huynh mà không phải mở Enrolment hay Joining & leaving.

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Tab Enrolment chỉ hiển thị, không có thao tác sửa, tạo hay bắt đầu case (thôi học, tạm nghỉ, chuyển Centre); gồm 2 phần: Lịch sử ghi danh, Thay đổi sau ghi danh. |
| FR-002 | Phần "Lịch sử ghi danh" hiển thị mỗi lần ghi danh của trẻ một dòng, mới nhất trước: Centre, level, lớp, programme (Full day / Half day), ngày ghi danh (ngày xác nhận), ngày bắt đầu học, ngày học cuối, lý do rời, trạng thái (Enrolled, Temporary withdrawal, Withdrawn, Graduated). Ô chưa có giá trị hiển thị "—". |
| FR-003 | Trẻ chưa tới ngày bắt đầu học: trạng thái vẫn là Enrolled, ngày bắt đầu học hiển thị như bình thường. Trẻ chưa sinh: hiển thị thêm ngày dự sinh. |
| FR-004 | Phần "Thay đổi sau ghi danh" liệt kê các thay đổi do Joining & leaving và Classes ghi nhận (tạm nghỉ, thôi học, chuyển Centre, chuyển lớp, tốt nghiệp), mới nhất trước; mỗi dòng ghi loại thay đổi, ngày hiệu lực và với chuyển Centre, chuyển lớp thì ghi giá trị cũ → mới. Chưa có thay đổi nào thì hiển thị một dòng thông báo chưa có thay đổi. |
| FR-005 | Chọn một dòng trong lịch sử ghi danh mở màn ghi danh của module Enrolment; chọn một thay đổi mở màn tương ứng của Joining & leaving. |

### Functional Flow - Main

1. School Admin mở hồ sơ trẻ và chọn tab Enrolment (FR-001).
2. Hệ thống hiển thị lịch sử ghi danh và các thay đổi sau ghi danh (FR-002, FR-004).
3. School Admin chọn một lần ghi danh hoặc một thay đổi để mở màn của module sở hữu (FR-005).

### Functional Flow - Alternative

1. Trẻ đã ghi danh nhưng chưa tới ngày bắt đầu học: trạng thái Enrolled kèm ngày bắt đầu học (FR-003; BR-001).
2. Trẻ chưa sinh: dòng ghi danh có ngày dự sinh (FR-003).
3. Trẻ đã thôi học hoặc tốt nghiệp: tab vẫn hiển thị đủ lịch sử ghi danh và các thay đổi (FR-004; BR-003).
4. Trẻ ghi danh lại sau khi thôi học, hoặc chuyển Centre: lịch sử ghi danh có thêm một dòng mới; dòng cũ giữ nguyên (FR-002; BR-003).

### Functional Flow - Exceptions

1. Không có. Tab chỉ hiển thị; quyền mở hồ sơ trẻ theo Child record – Overview (BBA-66).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-001 | Trẻ có trạng thái Enrolled ngay khi ghi danh được xác nhận, kể cả trước ngày bắt đầu học. |
| BR-002 | Mọi thay đổi sau ghi danh (tạm nghỉ, thôi học, chuyển Centre, tốt nghiệp) thuộc Joining & leaving; chuyển lớp thuộc Classes; tab Enrolment chỉ hiển thị. |
| BR-003 | Mỗi lần ghi danh là một bản ghi riêng; ghi danh lại hoặc chuyển Centre tạo bản ghi mới, bản ghi cũ không bị ghi đè hay xóa; trẻ đã thôi học, tốt nghiệp vẫn xem được. |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-67: UI-US-001-01 - Tab Enrolment | . |

### UI Components / Field Specification

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Lịch sử ghi danh | Bảng | Có | Mới nhất trước | — | FR-002; FR-003; chọn một dòng mở màn ghi danh (FR-005). |
| Thay đổi sau ghi danh | Danh sách | Có | Mới nhất trước; dòng thông báo khi chưa có thay đổi | — | FR-004; chọn mở màn Joining & leaving (FR-005). |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-001 | Tab đọc từ Enrolment: mỗi lần ghi danh (Centre, level, lớp, programme, ngày ghi danh, ngày bắt đầu học, ngày học cuối, lý do rời); từ hồ sơ trẻ: ngày dự sinh; từ Joining & leaving: trạng thái, các thay đổi (loại, ngày hiệu lực, giá trị cũ và mới); từ Classes: chuyển lớp (lớp cũ, lớp mới, ngày hiệu lực). Tab không ghi dữ liệu. |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-001 | Ethan được ghi danh ở Small Wonder Tampines ngày 2025-11-24, bắt đầu học 2026-01-05, N2 · Sunbeams, Full day | School Admin mở tab Enrolment | Lịch sử ghi danh có 1 dòng với đủ Centre, level, lớp, programme, 2 ngày, ngày học cuối "—" và trạng thái Enrolled; không có nút sửa hay bắt đầu case | FR-001; FR-002; DATA-001 |
| AC-002 | ghi danh của Chloe được xác nhận ngày 2026-11-11, ngày bắt đầu học 2027-01-04 | School Admin mở tab Enrolment ngày 2026-11-12 | trạng thái Enrolled, ngày bắt đầu học 2027-01-04 | FR-003; BR-001 |
| AC-003 | trẻ chưa sinh, ngày dự sinh 2027-01-15, đã ghi danh infant care | School Admin mở tab Enrolment | dòng ghi danh có ngày dự sinh 2027-01-15 | FR-003 |
| AC-004 | Mia Wong thôi học tháng 6/2026 | School Admin mở tab Enrolment của Mia | trạng thái Withdrawn; phần Thay đổi sau ghi danh có dòng thôi học kèm ngày hiệu lực | FR-004; BR-003 |
| AC-005 | Ethan chưa có thay đổi nào sau ghi danh | School Admin mở tab Enrolment | phần Thay đổi sau ghi danh hiện dòng thông báo chưa có thay đổi | FR-004 |
| AC-006 | Ethan có trạng thái Enrolled | Centre Director mở tab Enrolment | không có thao tác đổi trạng thái hay bắt đầu case trên tab | BR-002 |
| AC-007 | Mia có dòng thôi học | người dùng chọn dòng đó | màn tương ứng của Joining & leaving mở | FR-005 |
| AC-008 | Mia thôi học ở Small Wonder Tampines, ngày học cuối 2026-06-30, rồi ghi danh lại ở Small Wonder Punggol, bắt đầu học 2026-09-01 | School Admin mở tab Enrolment của Mia | Lịch sử ghi danh có 2 dòng, dòng Punggol trước với trạng thái Enrolled; dòng Tampines giữ ngày học cuối 2026-06-30, lý do rời và trạng thái Withdrawn | FR-002; BR-003 |
| AC-009 | Ethan được chuyển từ lớp N2 · Sunbeams sang K1 · Sunflowers, ngày hiệu lực 2027-01-04 | School Admin mở tab Enrolment | Thay đổi sau ghi danh có dòng chuyển lớp "N2 · Sunbeams → K1 · Sunflowers", ngày hiệu lực 2027-01-04 | FR-004; BR-002 |

## 6.2 BBA-67: US-002 - Tab Enrichment: các lớp enrichment của trẻ

### User Story

Là School Admin, tôi muốn xem lịch sử đăng ký lớp enrichment của trẻ: trẻ đã và đang học lớp nào, từ khi nào tới khi nào, với trainer nào, lịch học ra sao, để trả lời phụ huynh và biết lịch của trẻ trong ngày.

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-006 | ==Tab Enrichment cho xem lịch sử đăng ký lớp enrichment của trẻ; tab không có nút thêm, sửa hay gỡ trẻ khỏi lớp.== |
| FR-007 | Section "Enrichment programmes" hiển thị mỗi lần trẻ được đăng ký vào một lớp enrichment: Class name, Programme, Schedule, Trainer, Start date, End date, Status (Active / Left). |
| FR-008 | Bộ lọc Current / Past: mặc định Current (lớp có trạng thái Active); Past hiển thị lớp có trạng thái Left. |
| FR-009 | ==Lớp trẻ đang học hiển thị End date là "—".== |
| FR-010 | ==Lớp ở trạng thái Left hiển thị lý do trẻ rời lớp, là một trong ba giá trị: "Removed from the class", "Class closed", "Left the school".== |
| FR-011 | Xem chi tiết thông tin của Enrichment mà trẻ đang học. Chọn vào lớp trẻ đang học tại tab Enrichment. Hệ thống điều hướng đến Learning |
| FR-012 | Trẻ chưa học lớp enrichment nào: hiển thị "No enrichment programme for this child." |

### Functional Flow - Main

1. Người dùng chọn tab Enrichment; hệ thống hiển thị các lớp đang học (FR-006, FR-007, FR-008).
2. Người dùng xem lịch học, trainer, ngày bắt đầu, ngày kết thúc để trả lời phụ huynh (FR-007).
3. Người dùng chọn tên lớp (FR-011).

### Functional Flow - Alternative

1. ==Người dùng chọn Past để xem các lớp đã kết thúc và lý do rời lớp (FR-008, FR-010).==
2. Trẻ thôi học ở Centre: mọi lớp enrichment đang học kết thúc vào ngày học cuối (FR-010; BR-008).
3. Trẻ chưa học enrichment: trạng thái rỗng (FR-012).

### Functional Flow - Exceptions

1. Enrichment Trainer mở hồ sơ trẻ không thuộc lớp enrichment của mình: hồ sơ không mở (VAL-001).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-004 | Enrichment Trainer chỉ thấy lớp enrichment được giao cho mình. |
| BR-005 | ==HQ Enrichment team quản lý lớp và học sinh enrichment; mọi thay đổi (thêm trẻ vào lớp, gỡ trẻ khỏi lớp, đóng lớp) thực hiện ở Learning › Enrichment, hồ sơ trẻ chỉ hiển thị.== |
| BR-006 | Một trẻ có thể học nhiều lớp enrichment; mọi lớp đều hiện trên hồ sơ trẻ. |
| BR-007 | ==Mỗi trẻ trong lớp có ngày bắt đầu; End date chỉ có khi trẻ rời lớp. Enrichment team gỡ trẻ khỏi lớp phải nhập ngày kết thúc; lý do rời lớp là "Removed from the class".== |
| BR-008 | ==Trẻ thôi học ở Centre thì mọi lớp enrichment trẻ đang học kết thúc: End date là ngày học cuối của trẻ, lý do rời lớp là "Left the school".== |
| BR-009 | ==Lớp bị đóng thì trẻ đang học trong lớp có End date là ngày đóng lớp, lý do rời lớp là "Class closed".== |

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
| Current / Past | Bộ lọc | Có | Current | — | FR-008. |
| Section Enrichment programmes | Danh sách | Có | Start date mới nhất trước | — | Các cột ở FR-007; tên lớp là liên kết (FR-011). |
| ==Lý do rời lớp== | Text | Khi trạng thái Left | — | — | ==FR-010; BR-007; BR-008; BR-009.== |
| Trạng thái rỗng | Text | Khi không có lớp | "No enrichment programme for this child." | — | FR-012. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-002 | Tab đọc từ Learning › Enrichment: lớp (class name, programme, weekdays, start time, end time, trainer, status Active / Closed, ngày đóng lớp), trẻ trong lớp (start date, end date, status Active / Left, cách kết thúc: gỡ khỏi lớp, lớp đóng, thôi học ở Centre). Tab không ghi dữ liệu. |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-010 | Ethan học Mandarin Explorers (thứ Ba 15:30–16:15) và Speech & Drama (thứ Năm 15:30–16:30) từ 2026-07-01 | School Admin mở tab Enrichment | có 2 dòng, mỗi dòng có Class name, Programme, Schedule, Trainer, Start date 2026-07-01, End date "—", Status Active | FR-007; FR-008; FR-009; DATA-002 |
| AC-011 | Ethan học 2 lớp enrichment | School Admin xem tab Enrichment | không có nút thêm, sửa hay gỡ trẻ khỏi lớp | FR-006; BR-005; BR-006 |
| AC-012 | Enrichment team gỡ Ethan khỏi Little Chefs, End date 2026-06-30 | School Admin chọn Past | Little Chefs hiện Status Left, End date 2026-06-30, "Removed from the class" | FR-008; FR-010; BR-007 |
| AC-013 | lớp Art Explorers bị đóng ngày 2026-12-18 khi Ethan đang học | School Admin chọn Past | Art Explorers hiện Status Left, End date 2026-12-18, "Class closed" | FR-010; BR-009 |
| AC-014 | Lucas thôi học ở Centre, ngày học cuối 2026-10-31, đang học Speech & Drama | School Admin mở tab Enrichment sau 2026-10-31 | Speech & Drama ở Past với End date 2026-10-31 và "Left the school" | FR-010; BR-008 |
| AC-015 | School Admin đang xem tab Enrichment | chọn "Mandarin Explorers" | màn chi tiết lớp Mandarin Explorers trong Learning › Enrichment mở | FR-011 |
| AC-016 | Adam chưa học enrichment | School Admin mở tab Enrichment | hiện "No enrichment programme for this child." | FR-012 |
| AC-017 | Enrichment Trainer dạy Speech & Drama, Adam không học lớp này | trainer tìm Adam | không mở được hồ sơ Adam | VAL-001; BR-004 |

## 6.3 BBA-67: US-003 - Tab Attendance: lịch sử đi học của trẻ

### User Story

Là Centre Director, tôi muốn xem lịch sử đi học của một trẻ theo từng ngày (ai đưa, ai đón, mấy giờ, nhiệt độ, đi muộn, đón muộn, nghỉ phép, bản ghi đã void hoặc đã sửa), để trả lời phụ huynh, theo dõi chuyên cần và biết sớm khi trẻ chưa đủ số ngày đi học để giữ trợ cấp.

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-013 | ==Tab Attendance cho xem lịch sử đi học của trẻ; tab không có thao tác sửa giờ hay void. Chi tiết một ngày có liên kết "Open in Child attendance" mở màn Daily Operations › Child attendance, chọn sẵn lớp của trẻ và ngày đang xem.== |
| FR-014 | ==Danh sách các ngày đã có bản ghi điểm danh, mới nhất trước, phân trang 20 / 50 / 100; mỗi dòng: ngày, trạng thái (Present, Absent, On leave), giờ check-in, giờ check-out, dấu đi muộn, dấu đón muộn, dấu sốt, nhãn "Pending void", "Voided" hoặc "Corrected" (nếu có).== |
| FR-015 | ==Chọn một ngày thì dòng đó mở rộng ngay trong tab để hiện chi tiết ngày: check-in (giờ, người đưa và quan hệ với trẻ, ảnh); check-out (giờ, người đón và quan hệ với trẻ, ảnh); nguồn ghi nhận (App / SMS); các lần đo nhiệt độ (Round, giờ, nhiệt độ, cách đo, lý do nếu có, dấu sốt); loại nghỉ (Personal / Medical) của ngày nghỉ phép.== |
| FR-016 | ==Bản ghi đang chờ void hiển thị nhãn "Pending void". Bản ghi đã void hiển thị gạch ngang, nhãn "Voided", người yêu cầu, người duyệt, thời điểm, lý do.== |
| FR-017 | Bản ghi đã sửa hiển thị từng trường đã sửa (giờ, ảnh, nhiệt độ, người đưa đón, kết quả điểm danh) với giá trị cũ → giá trị mới, người sửa, thời điểm, lý do. |
| FR-018 | ==Ngày nghỉ phép hiển thị trạng thái On leave và loại nghỉ; tab không hiển thị số tiền hay thông tin học phí cạnh ngày nghỉ phép.== |
| FR-019 | ==Tab chỉ hiển thị điểm danh lớp chính tại Centre; không hiển thị điểm danh lớp enrichment.== |
| FR-020 | ==Khi trẻ chưa đủ số ngày đi học tối thiểu trong tháng để giữ trợ cấp, tab hiện cảnh báo trợ cấp "This child is below the minimum attendance required for the subsidy this month." kèm số ngày đã đi học, số ngày tối thiểu và số ngày còn lại trong tháng.== |
| FR-021 | Trẻ chưa có bản ghi điểm danh nào (ví dụ chưa tới ngày bắt đầu học): hiển thị "No attendance recorded yet." |

### Functional Flow - Main

1. Người dùng chọn tab Attendance; hệ thống hiển thị danh sách ngày, mới nhất trước (FR-014).
2. Người dùng chọn một ngày; dòng đó mở rộng để hiện chi tiết ngày (FR-015).
3. Cần sửa giờ hoặc void: người dùng chọn "Open in Child attendance" ở chi tiết ngày để sang màn Daily Operations › Child attendance (FR-013).

### Functional Flow - Alternative

1. Người dùng chuyển trang để xem các ngày cũ hơn (FR-014).
2. Ngày có bản ghi đang chờ void, đã void hoặc đã sửa: chi tiết ngày hiển thị thông tin void hoặc giá trị cũ → giá trị mới (FR-016, FR-017).
3. Trẻ công dân Singapore học ở Centre Singapore chưa đủ số ngày đi học tối thiểu trong tháng, đã tới ngày cảnh báo: tab hiện cảnh báo trợ cấp (FR-020; BR-018).

### Functional Flow - Exceptions

1. Trẻ chưa có bản ghi điểm danh nào: hiển thị thông báo rỗng (VAL-002).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-010 | Mỗi trẻ được điểm danh một lần mỗi ngày; lần check-in đó là bản ghi điểm danh; ngày có check-in không bị void là một ngày đi học. |
| BR-011 | Người đưa trẻ là người trong danh sách gia đình của trẻ, hoặc "Someone else" kèm họ tên và quan hệ với trẻ; người đón chỉ là người trong danh sách đón đã duyệt; mỗi lần check-in, check-out có ảnh. |
| BR-012 | Một ngày có thể đo nhiệt độ nhiều lần, mỗi lần thuộc một Round (On arrival, Before nap, After nap, Before pickup, Extra); lần đo từ ngưỡng sốt trở lên được đánh dấu; ngưỡng cài theo quốc gia, mặc định 37,5 °C. |
| BR-013 | Đi muộn được đánh dấu tự động khi check-in sau giờ chốt đi muộn của Centre; đón muộn được đánh dấu khi check-out sau giờ chốt đón muộn của Centre. Hai dấu độc lập; tab hiển thị dấu đã lưu, kể cả dấu do người có quyền sửa. |
| BR-014 | Ngày nghỉ phép hiện On leave tự động từ đơn đã duyệt; nghỉ phép không làm giảm học phí. |
| BR-015 | ==Bản ghi sai được void, không xóa. Yêu cầu void đang chờ duyệt: bản ghi ở trạng thái Pending và vẫn tính là ngày đi học. Yêu cầu được duyệt: bản ghi chuyển Voided, không tính là ngày đi học, vẫn nằm trong lịch sử. Bản ghi tạo lại sau void là bản ghi thường.== |
| BR-016 | ==Sửa giờ và void chỉ làm trên SMS web ở màn Daily Operations › Child attendance, bắt buộc có lý do; mọi thay đổi lưu trường đã sửa, giá trị cũ và mới, ai, khi nào, vì sao.== |
| BR-017 | ==Điểm danh lớp enrichment tách riêng, không có trong tab và không tính vào chuyên cần của trẻ.== |
| BR-018 | ==Cảnh báo trợ cấp chỉ áp cho trẻ công dân Singapore học ở Centre Singapore và dùng cùng điều kiện, số liệu với Subsidy compliance alert ở màn điểm danh. Một ngày đi học là ngày có ít nhất một check-in lớp chính không bị void; check-in lớp enrichment và nghỉ phép đã duyệt không tính. Ngày cảnh báo và số ngày đi học tối thiểu theo cài đặt Subsidy compliance alert của HQ Admin. Cảnh báo hiện từ ngày cảnh báo tới cuối tháng, mất khi trẻ đủ số ngày tối thiểu; cảnh báo không làm thay đổi điểm danh, trợ cấp hay hoá đơn.== |
| BR-019 | Ngày trẻ đang tạm nghỉ (temporary withdrawal) không có dòng trong danh sách ngày. |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-002 | Trẻ chưa có bản ghi điểm danh nào. | Hiển thị "No attendance recorded yet." (FR-021). |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-67: UI-US-003-01 - Tab Attendance | Wireframe: Diagram/Wireframe/attendance-draft-sprint4.html |

### UI Components / Field Specification

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Cảnh báo trợ cấp | Cảnh báo | ==Khi đủ điều kiện BR-018== | Ẩn | — | FR-020; BR-018. |
| Danh sách ngày | Danh sách | Có | Mới nhất trước; 20 dòng mỗi trang | VAL-002. | FR-014; chọn ngày để mở rộng dòng. |
| Chi tiết ngày | Dòng mở rộng | Khi chọn ngày | — | — | FR-015; FR-016; FR-017. |
| Open in Child attendance | Liên kết | Trong chi tiết ngày | — | — | Mở Daily Operations › Child attendance, đúng lớp và ngày (FR-013). |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-003 | Tab đọc từ Daily Operations › Child attendance: bản ghi điểm danh (ngày, lớp, trạng thái, giờ check-in, người đưa và quan hệ, ảnh check-in, giờ check-out, người đón và quan hệ, ảnh check-out, nguồn ghi nhận, dấu đi muộn, dấu đón muộn), các lần đo nhiệt độ (Round, giờ, nhiệt độ, cách đo, lý do, dấu sốt), nghỉ phép (loại), void (trạng thái Pending / Voided, người yêu cầu, người duyệt, thời điểm, lý do), lịch sử sửa (trường, giá trị cũ, giá trị mới, người sửa, thời điểm, lý do), thời gian tạm nghỉ; danh sách trẻ trong Subsidy compliance alert (số ngày đã đi học, số ngày tối thiểu). Tab không đọc điểm danh enrichment và không ghi dữ liệu. |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-018 | Mia được check-in lúc 8:10 với bố là người đưa, có ảnh; check-out lúc 17:30 với bà là người đón, có ảnh | Centre Director chọn ngày đó | dòng của ngày mở rộng ngay trong tab, hiện giờ, người đưa và quan hệ, ảnh check-in; giờ, người đón và quan hệ, ảnh check-out | FR-014; FR-015; BR-011; DATA-003 |
| AC-019 | Mia đo 36,6 °C ở Round On arrival và 37,8 °C ở Round After nap; ngưỡng sốt 37,5 °C | Centre Director chọn ngày đó | chi tiết ngày có 2 lần đo; lần 37,8 °C được đánh dấu sốt; dòng của ngày trong danh sách có dấu sốt | FR-014; FR-015; BR-012 |
| AC-020 | giờ chốt đi muộn của Centre là 9:15; Noah check-in lúc 9:20 | Centre Director mở tab Attendance của Noah | ngày đó có dấu đi muộn | FR-014; BR-013 |
| AC-021 | giờ chốt đón muộn của Centre là 18:30; Noah check-out lúc 18:45 | Centre Director mở tab Attendance của Noah | ngày đó có dấu đón muộn; dấu đi muộn không đổi | FR-014; BR-013 |
| AC-022 | Mia nghỉ phép Medical ngày 20 và 21/10/2026, đơn đã duyệt | Centre Director mở tab Attendance | hai ngày hiện On leave, loại Medical; không có số tiền hay thông tin học phí cạnh hai ngày này | FR-015; FR-018; BR-014 |
| AC-023 | Liam bị check-in nhầm, Centre Admin void với lý do "Wrong child" | Centre Director chọn ngày đó | bản ghi gạch ngang, nhãn "Voided", người yêu cầu, người duyệt, thời điểm, lý do "Wrong child"; ngày đó không tính vào số ngày đi học | FR-016; BR-010; BR-015 |
| AC-024 | yêu cầu void bản ghi ngày 2026-10-15 của Liam đang chờ duyệt | Centre Director mở tab Attendance của Liam | dòng ngày 2026-10-15 có nhãn "Pending void" và vẫn tính là ngày đi học | FR-016; BR-015 |
| AC-025 | giờ check-in của Mia được sửa từ 8:40 thành 8:10, lý do "Time entered late at the gate" | Centre Director chọn ngày đó | ==chi tiết ngày hiện "Check-in 8:40 → 8:10", người sửa, thời điểm, lý do; dòng của ngày có nhãn "Corrected"== | FR-014; FR-017; BR-016 |
| AC-026 | Centre Director đang xem tab Attendance | Centre Director mở chi tiết ngày 2026-10-14 của Mia (lớp N2 · Sunbeams) và chọn "Open in Child attendance" | tab không có thao tác sửa hay void; màn Daily Operations › Child attendance mở với lớp N2 · Sunbeams, ngày 2026-10-14 | FR-013; BR-016 |
| AC-027 | Mia học lớp enrichment Art Explorers và được điểm danh có mặt ở lớp đó ngày 14/10/2026 | Centre Director mở tab Attendance | không có buổi Art Explorers trong danh sách | FR-019; BR-017 |
| AC-028 | cài đặt Subsidy compliance alert của Centre Singapore: ngày cảnh báo 18, tối thiểu 1 ngày; ngày 19/10/2026, Ava là công dân Singapore và Ben là trẻ nước ngoài, cả hai chưa có ngày đi học nào trong tháng 10 | Centre Director mở tab Attendance của Ava, rồi của Ben | tab của Ava hiện cảnh báo trợ cấp với 0 ngày đã đi học, tối thiểu 1 ngày, 13 ngày còn lại; tab của Ben không có cảnh báo | FR-020; BR-018 |
| AC-029 | Chloe đã ghi danh, ngày bắt đầu học 2027-01-04, chưa có bản ghi điểm danh | Centre Director mở tab Attendance của Chloe | hiện "No attendance recorded yet." | FR-021; VAL-002 |
| AC-030 | Mia tạm nghỉ từ 2026-11-02 đến 2026-11-13 | Centre Director mở tab Attendance của Mia | không có dòng nào từ 2026-11-02 đến 2026-11-13 | FR-014; BR-019 |

## 6.4 BBA-67: US-004 - Tab Finance: hoá đơn, công nợ, GIRO

### User Story

Là HQ Finance, tôi muốn xem trên hồ sơ trẻ tình hình tài chính của trẻ — phương thức thanh toán, hoá đơn, số còn nợ, tài khoản GIRO / CDA, trợ cấp, giảm giá, tiền đặt cọc — và mở nhanh màn của Fees & Payments, để trả lời phụ huynh và xử lý công nợ.

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-022 | ==Khối "How this family pays" tóm tắt cách gia đình trả phí: phương thức thanh toán của trẻ (GIRO, GIRO CDA hoặc PayNow), citizenship dùng để tính học phí, người nhận hoá đơn (Bill to: Parent / Company), tiền đặt cọc đang giữ và pháp nhân giữ cọc, tổng còn nợ.== |
| FR-023 | ==Khối "What needs doing" liệt kê việc cần xử lý của trẻ: hoá đơn quá hạn, tài khoản GIRO bị từ chối, hoàn tiền không thành công. Chọn một dòng thì mở màn xử lý tương ứng của Fees & Payments (Receivables, GIRO accounts, Refunds). Không có việc nào thì hiện "Nothing needs doing."== |
| FR-024 | ==Bảng "Invoices" liệt kê hoá đơn của trẻ, chia nhóm theo loại (School fees, Enrichment, Registration, Ad hoc), mới nhất trước. Mỗi hoá đơn có: số hoá đơn, tháng, hạn thanh toán, phương thức thanh toán, tài khoản thu (CDA / non-CDA), trạng thái hoá đơn, trạng thái thanh toán, dấu quá hạn, số tiền, số còn lại. Chọn số hoá đơn thì mở chi tiết hoá đơn.== |
| FR-025 | ==Khối "Outstanding" cho biết trẻ còn nợ bao nhiêu: tổng còn nợ, từng hoá đơn chưa trả hết kèm hạn thanh toán, các lần đã nhắc phí (ngày, người nhận); liên kết "Open in Receivables".== |
| FR-026 | ==Bảng "GIRO and CDA accounts" liệt kê tài khoản GIRO của trẻ (tối đa 2: CDA và non-CDA): loại tài khoản (CDA / non-CDA), ngân hàng, số tài khoản (che, chỉ còn 4 số cuối), DDA reference, kênh đăng ký (Manual GIRO / eGIRO), trạng thái, "Pays by GIRO"; tài khoản có cảnh báo hiện biểu tượng cảnh báo đầu dòng; liên kết "Open in GIRO accounts".== |
| FR-027 | ==Khối "Subsidies" liệt kê trợ cấp của trẻ: loại trợ cấp (Subsidy, Additional subsidy, Financial assistance), số tiền mỗi tháng, ngày hiệu lực, ngày hết hạn, mẫu ECDA và số tham chiếu, trạng thái.== |
| FR-028 | ==Khi trẻ chưa đủ số ngày đi học tối thiểu trong tháng để giữ trợ cấp, khối "Subsidies" hiện cảnh báo trợ cấp giống tab Attendance (FR-020): câu cảnh báo, số ngày đã đi học, số ngày tối thiểu và số ngày còn lại trong tháng.== |
| FR-029 | ==Khối "Discounts" liệt kê giảm giá đã gán cho trẻ: tên, mức giảm, kỳ áp, từ ngày → đến ngày, người thêm, trạng thái; giảm giá không được áp vào hoá đơn hiện lý do.== |
| FR-030 | ==Khối "Deposit": ngày nhận, số tham chiếu, số tiền, số còn lại; liên kết "Open in Deposits". Khối "Payment schedule": các kỳ thu của trẻ, mỗi kỳ có học phí, giảm giá, trợ cấp, số phải trả và trạng thái kỳ; liên kết "Open schedule".== |
| FR-031 | ==Tiền đặt cọc là trường được bảo vệ: hiển thị đầy đủ, che hoặc ẩn theo vai trò người xem.== |
| FR-032 | Tab Finance chỉ hiển thị; không có thao tác thêm, sửa, xóa trên tab, kể cả Bill to, payment method, trợ cấp, giảm giá và tài khoản GIRO. Thay đổi thực hiện ở màn của module sở hữu. |

### Functional Flow - Main

1. HQ Finance chọn tab Finance; hệ thống hiển thị How this family pays, What needs doing, Invoices, Outstanding, GIRO and CDA accounts, Subsidies, Discounts, Deposit, Payment schedule (FR-022 đến FR-030).
2. HQ Finance chọn một hoá đơn hoặc một việc cần làm để mở màn của Fees & Payments (FR-023, FR-024).
3. Tab không có thao tác thêm, sửa, xóa; muốn thay đổi, HQ Finance mở màn của Fees & Payments (FR-032).

### Functional Flow - Alternative

1. Không có việc cần làm: khối What needs doing hiện "Nothing needs doing." (FR-023).
2. Trẻ ở Centre Malaysia: không có khối GIRO and CDA accounts và không có Subsidies ECDA (VAL-003).
3. Trẻ công dân Singapore chưa đủ số ngày đi học tối thiểu trong tháng: khối Subsidies hiện cảnh báo trợ cấp (FR-028; BR-031).
4. ==Tài khoản GIRO có cảnh báo: dòng tài khoản hiện biểu tượng cảnh báo (FR-026; BR-030).==

### Functional Flow - Exceptions

1. Vai trò không được xem tab Finance: tab không hiển thị (VAL-004).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-020 | ==GIRO, CDA, trợ cấp (Subsidy, Additional subsidy, Financial assistance) và cảnh báo trợ cấp chỉ áp cho trẻ học ở Centre Singapore; trợ cấp tính theo tháng, bằng SGD.== |
| BR-021 | ==Số tài khoản GIRO trên tab luôn che, chỉ hiện 4 số cuối; số đầy đủ chỉ xem được ở màn GIRO accounts với người có quyền.== |
| BR-022 | ==Giảm giá của trẻ có trạng thái Pending, Rejected, Scheduled, Active hoặc Ended. Chỉ giảm giá đã duyệt (hoặc không cần duyệt) và còn trong ngày hiệu lực được áp vào hoá đơn; giảm giá Pending, Rejected không được áp. Nhiều giảm giá cùng đủ điều kiện cho một khoản phí: Centre Singapore áp giảm giá cao nhất, Centre Malaysia cộng dồn; tổng giảm không vượt số tiền của khoản phí.== |
| BR-023 | Payment method thuộc hồ sơ trẻ: GIRO, GIRO CDA hoặc PayNow. Mỗi hoá đơn mang theo phương thức này để Finance lọc hàng loạt. |
| BR-024 | ==Trạng thái hoá đơn: Unconfirmed, Confirmed, Voided; trạng thái thanh toán: Unpaid, Partially Paid, Fully Paid; quá hạn là dấu riêng. Chỉ hoá đơn Confirmed được tính vào số còn nợ; hoá đơn Voided không tính.== |
| BR-025 | ==Số còn lại của một hoá đơn bằng số tiền hoá đơn trừ các khoản thanh toán đã phân bổ và credit note đã áp. Tổng còn nợ là tổng số còn lại của các hoá đơn Confirmed.== |
| BR-026 | ==Hạn thanh toán là ngày hoá đơn được xác nhận cộng số ngày Payment Due trong cài đặt. Hoá đơn quá hạn khi đã qua hạn thanh toán mà số còn lại lớn hơn 0.== |
| BR-027 | ==Lịch sử nhắc phí chỉ ghi lần nhắc gửi thành công tới ít nhất một người nhận; một lần gửi tính một lần dù gửi tới nhiều người nhận, qua nhiều kênh. Khoản thu có hoá đơn đang chờ kết quả trừ tiền GIRO thì tạm dừng nhắc phí.== |
| BR-028 | Một trẻ có thể có 2 tài khoản GIRO (CDA và non-CDA); phần thu từ CDA và non-CDA được xuất thành hoá đơn riêng. |
| BR-029 | ==Trạng thái tài khoản GIRO: Pending with Parent, Pending on bank, Active, Rejected, Deactivated, Terminated. Chỉ tài khoản Active được dùng để trừ tiền; trừ tiền không thành công không làm đổi trạng thái tài khoản; tài khoản Rejected, Deactivated, Terminated không quay lại Active.== |
| BR-030 | ==Tài khoản GIRO có biểu tượng cảnh báo khi: tài khoản Deactivated hoặc Terminated mà chưa có tài khoản thay thế Active; tài khoản Active đăng ký với pháp nhân khác pháp nhân hiện tại của Centre chính của trẻ (trẻ chuyển sang Centre thuộc pháp nhân khác thì phụ huynh đăng ký GIRO lại với pháp nhân mới); hai tài khoản liên kết cùng Active. Cảnh báo mất khi điều kiện không còn.== |
| BR-031 | Cảnh báo trợ cấp trên khối Subsidies dùng cùng điều kiện và số liệu với cảnh báo trên tab Attendance (BR-018); cảnh báo chỉ để nhắc Centre liên hệ phụ huynh, không làm thay đổi trợ cấp, hoá đơn hay điểm danh. |
| BR-032 | ==Trạng thái trợ cấp: Scheduled trước ngày hiệu lực; Active từ ngày hiệu lực tới hết ngày hết hạn; Inactive khi Finance dừng trợ cấp trước ngày hết hạn; Expired sau ngày hết hạn. Trợ cấp không có ngày hết hạn không chuyển Expired. Trợ cấp mới chỉ trừ vào hoá đơn tạo sau đó; hoá đơn đã tạo không đổi.== |
| BR-033 | ==Mỗi trẻ có một payment schedule gồm các kỳ thu; kỳ Open khi chưa có hoá đơn, Invoiced khi đã có hoá đơn, Inactive khi payment template của trẻ ngừng. Số tiền của kỳ (học phí, giảm giá, trợ cấp, số phải trả) được lưu khi tạo hoặc tính lại kỳ; thay đổi giảm giá, trợ cấp sau đó không tự cập nhật kỳ đã có hoá đơn.== |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-003 | Trẻ thuộc Centre Malaysia. | Ẩn khối GIRO and CDA accounts và trợ cấp ECDA |
| VAL-004 | Vai trò không có quyền xem Fees & Payments. | Không hiển thị tab Finance |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-67: UI-US-004-01 - Tab Finance |  |

### UI Components / Field Specification

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| How this family pays | Summary cards | Có | — | — | FR-022. |
| What needs doing | List | Có | Mới nhất trước | — | FR-023; mỗi dòng là liên kết. |
| Invoices | Grouped table | Có | Mới nhất trước | — | FR-024. |
| Outstanding | Section | Có | — | — | FR-025. |
| GIRO and CDA accounts | Table | Singapore | — | VAL-003. | ==FR-026; số tài khoản che (BR-021); cảnh báo (BR-030).== |
| Subsidies | List | Singapore | — | VAL-003. | FR-027; cảnh báo trợ cấp khi đủ điều kiện (FR-028, BR-031). |
| Discounts | List | Có | — | — | FR-029. |
| Deposit, Payment schedule | Section | Có | — | — | FR-030. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-004 | ==Tab đọc payment method từ hồ sơ trẻ; đọc từ Fees & Payments: billing profile (citizenship used, bill to), invoice (number, type, month, due date, payment method carried, account CDA / non-CDA, invoice status, payment status, overdue, amount, balance), reminders (ngày gửi thành công, người nhận), GIRO / CDA account (account type, bank, masked number, DDA reference, channel, status, warning, pays by GIRO), subsidy (type, monthly amount, effective date, expiry date, form, reference, status), danh sách trẻ trong Subsidy compliance alert (số ngày đã đi học, số ngày tối thiểu), discount (name, rate, period, from, to, added by, status, applied / not applied reason), deposit (date, reference, amount, remaining), payment schedule (period, fee, discount, subsidy, net, period status). Tab không ghi dữ liệu.== |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-031 | hồ sơ Ethan ghi payment method GIRO, citizenship Singapore Citizen, cọc 1.180 SGD ở Small Wonder Preschools Pte Ltd | HQ Finance mở tab Finance | How this family pays hiện GIRO, Singapore Citizen, "SGD 1,180 · Small Wonder Preschools Pte Ltd" và tổng còn nợ | FR-022; DATA-004 |
| AC-032 | hoá đơn SW-TAM-2026-10-0041 quá hạn 34 ngày, còn 137,58 SGD | HQ Finance mở tab Finance | ==What needs doing có dòng hoá đơn SW-TAM-2026-10-0041 quá hạn 34 ngày, còn 137,58 SGD; chọn dòng mở Receivables== | ==FR-023; BR-026== |
| AC-033 | Ethan có 2 hoá đơn học phí và 1 hoá đơn enrichment | HQ Finance mở tab Finance | ==bảng Invoices có nhóm "School fees · 2" và "Enrichment · 1" với số, tháng, hạn, phương thức, tài khoản, trạng thái hoá đơn, trạng thái thanh toán, số tiền; chọn số hoá đơn mở chi tiết== | ==FR-024; BR-023; BR-024== |
| AC-034 | Ethan có tài khoản GIRO CDA (OCBC) và GIRO non-CDA (DBS); học phí tháng 11 thu một phần từ CDA | HQ Finance mở tab Finance | bảng GIRO and CDA accounts có 2 dòng CDA và non-CDA; bảng Invoices có 2 hoá đơn học phí tháng 11 riêng, một dòng tài khoản CDA, một dòng non-CDA | FR-024; FR-026; BR-028 |
| AC-035 | Ethan còn nợ 992,98 SGD qua 3 hoá đơn | HQ Finance mở khối Outstanding | ==tổng "SGD 992.98", từng hoá đơn chưa trả hết với hạn thanh toán, ngày nhắc phí đã gửi và người nhận== | ==FR-025; BR-025; BR-027== |
| AC-036 | ==Ethan có hoá đơn SW-TAM-2026-09-0030 đã Voided và 3 hoá đơn Confirmed còn nợ 992,98 SGD== | ==HQ Finance mở khối Outstanding== | ==tổng còn nợ "SGD 992.98", không gồm hoá đơn đã Voided== | ==FR-025; BR-024; BR-025== |
| AC-037 | Ethan có tài khoản GIRO DBS 072-311-4021 Active | School Admin mở tab Finance | ==bảng hiện "DBS · ••••4021", DDA reference, Manual GIRO, Active, Pays by GIRO== | ==FR-026; BR-021; BR-029== |
| AC-038 | ==tài khoản GIRO non-CDA của Ethan bị ngân hàng từ chối== | ==HQ Finance mở tab Finance== | ==bảng GIRO and CDA accounts hiện trạng thái Rejected; What needs doing có dòng GIRO bị từ chối, chọn dòng mở GIRO accounts== | ==FR-023; FR-026; BR-029== |
| AC-039 | ==tài khoản GIRO Active của Ethan đăng ký với Small Wonder Preschools Pte Ltd; Centre chính của Ethan chuyển sang pháp nhân khác== | ==HQ Finance mở tab Finance== | ==dòng tài khoản có biểu tượng cảnh báo== | ==FR-026; BR-030== |
| AC-040 | ==Additional subsidy của Ethan có ngày hết hạn 30/09/2026; Subsidy có ngày hiệu lực 01/11/2026; hôm nay 10/10/2026== | người dùng mở Subsidies | ==Additional subsidy hiện trạng thái Expired; Subsidy hiện trạng thái Scheduled== | ==FR-027; BR-032== |
| AC-041 | Ethan là công dân Singapore ở Centre Singapore; cài đặt Subsidy compliance alert: ngày cảnh báo 18, tối thiểu 4 ngày; ngày 20/10/2026 Ethan mới đi học 2 ngày trong tháng | HQ Finance mở khối Subsidies | khối hiện cảnh báo trợ cấp với 2 ngày đã đi học, tối thiểu 4 ngày, 12 ngày còn lại; trợ cấp và hoá đơn của Ethan không đổi | FR-028; BR-031 |
| AC-042 | ==Ethan ở Centre Singapore có Staff child 50% và Second child 5%, cùng áp cho học phí== | người dùng mở Discounts | Staff child discount hiện "applied"; Second child hiện "not applied" kèm lý do | FR-029; BR-022 |
| AC-043 | cọc của Ethan là trường che với School Admin | School Admin mở khối Deposit | số tiền cọc hiện dạng che | FR-030; FR-031 |
| AC-044 | ==kỳ 10–12/2026 của Ethan đã có hoá đơn, kỳ 01–03/2027 chưa có hoá đơn== | ==HQ Finance mở khối Payment schedule== | ==kỳ 10–12/2026 hiện Invoiced, kỳ 01–03/2027 hiện Open== | ==FR-030; BR-033== |
| AC-045 | Adam thuộc Centre Malaysia | HQ Finance mở tab Finance | không có khối GIRO and CDA accounts và Subsidies ECDA | VAL-003; BR-020 |
| AC-046 | Teacher không có quyền xem Fees & Payments | Teacher mở hồ sơ Ethan | không có tab Finance | VAL-004 |
| AC-047 | HQ Finance có quyền sửa trong Fees & Payments | mở tab Finance của Ethan | không có nút thêm, sửa, xóa ở mọi khối, kể cả Bill to, payment method và Subsidies | FR-032 |

## 6.5 BBA-67: US-005 - Tab Communication: thông báo, chat, inquiry, khảo sát, thông báo tới phụ huynh

### User Story

Là Centre Director, tôi muốn xem trên hồ sơ trẻ mọi thông báo, cuộc chat, inquiry, khảo sát và giấy đồng ý liên quan đến trẻ, và thấy được phụ huynh đang thấy gì và còn phải làm gì, để biết gia đình đã được báo gì, đang chờ trả lời gì trước khi gọi cho họ.

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-033 | Tab Communication có 5 phần chọn bằng segmented control, mỗi phần ghi số mục: Announcements, Messages, Inquiries, Surveys & consents, Notifications. Mặc định mở Messages. |
| FR-034 | **Announcements** (thông báo chung, một chiều): liệt kê thông báo đã gửi tới phụ huynh của trẻ — tiêu đề, phạm vi gửi (HQ, brand, Centre, lớp, hoặc level ở mọi Centre, vd. "Every K1 parent in every centre"), người gửi (HQ hoặc Centre Director), ngày đăng hoặc ngày hẹn đăng, status (Scheduled, Sent, Recalled), biểu tượng có tệp đính kèm, nhãn "Also sent by email" khi bật gửi kèm email, phụ huynh đã đọc hay chưa; mới nhất trước. Không có ô trả lời hay bình luận. |
| FR-035 | **Messages** (chat hằng ngày): liệt kê các cuộc chat có phụ huynh của trẻ, nhóm theo loại: (1) Class thread của lớp hiện tại — có sẵn cho mỗi trẻ, gồm phụ huynh, mọi giáo viên lớp và Centre Director; (2) Class thread của lớp cũ — nhãn "Previous class · read only", giữ tới khi trẻ rời trường; (3) Group chat — gắn theo người, không theo lớp (vd. cho sự kiện); (4) Private chat Centre Director – phụ huynh. Mỗi dòng: tên, loại, người tham gia, tin gần nhất (người, thời điểm, đoạn đầu), "Waiting on a reply · <n> days" khi tin cuối là của phụ huynh. |
| FR-036 | **Inquiries** (ticket cần văn phòng xử lý hoặc form cần điền): tiêu đề, loại (vd. Fees, Birthday, General), người nhận theo quy tắc chia, người đang phụ trách (kể cả khi được Centre Director chuyển cho giáo viên), status (Open, In progress, Closed), thời gian chờ; mặc định chờ lâu nhất trước. |
| FR-037 | Chọn một thông báo, cuộc chat, inquiry, khảo sát hoặc giấy đồng ý mở màn tương ứng trong Communication; tab không có ô trả lời, không tạo tin nhắn. |
| FR-038 | Teacher chỉ thấy Class thread và Group chat mình tham gia, và inquiry được giao cho mình; Teacher không thấy Private chat Centre Director – phụ huynh. Centre Director và School Admin thấy mọi cuộc chat giữa giáo viên và phụ huynh của Centre và mọi inquiry. |
| FR-039 | **Surveys & consents**: liệt kê khảo sát và giấy đồng ý gửi tới phụ huynh của trẻ — tên, loại (Survey / Consent), phiên bản, status (Not sent, Sent awaiting parent, Answered / Agreed, Declined), ngày trả lời, câu trả lời của trẻ này (vd. "Going" / "Not going" cho khảo sát dã ngoại), biểu tượng tệp đính kèm, liên kết tới announcement đi kèm khảo sát. |
| FR-040 | **Notifications** — màn mô phỏng phụ huynh thấy gì: tiêu đề "What one guardian sees", ô chọn "Viewing as guardian" liệt kê các guardian có tài khoản Parents App của trẻ, mặc định primary contact. Màn hiển thị thông báo, chat, inquiry, khảo sát của guardian đó như trong Parents App, chỉ đọc. |
| FR-041 | Khối **"Needs you"** đầu màn Notifications: việc guardian phải làm — trả hoá đơn, ký consent, trả lời khảo sát, điền form inquiry — mỗi việc có hạn và liên kết sang màn module. Việc chỉ biến mất khi đã làm xong (đã trả, đã ký, đã trả lời), không biến mất khi guardian chỉ đọc. |
| FR-042 | Mỗi tin nhắn gửi theo trẻ hiển thị người nhận thực tế: mặc định cả bố và mẹ; khi một guardian bị bỏ chọn (vd. ly hôn), dòng chat ghi "Sent to <tên> only". |

### Functional Flow - Main

1. Người dùng chọn tab Communication; hệ thống mở phần Messages với số mục của 5 phần (FR-033, FR-035).

2. Người dùng chọn Announcements, Inquiries hoặc Surveys & consents (FR-034, FR-036, FR-039).

3. Người dùng chọn Notifications, chọn guardian ở "Viewing as guardian" để xem phụ huynh đó thấy gì và còn việc gì trong "Needs you" (FR-040, FR-041).

4. Người dùng chọn một mục để mở màn Communication và xử lý ở đó (FR-037).

### Functional Flow - Alternative

1. Phần không có mục: hiện "No <announcements / messages / inquiries / surveys or consents> for this child."

2. Teacher mở tab: chỉ thấy chat và inquiry của mình, không có Private chat Centre Director – phụ huynh (FR-038).

3. Trẻ đã lên lớp: Class thread lớp mới ở đầu, thread lớp cũ có nhãn "Previous class · read only" (FR-035).

4. Inquiry đã được Centre Director chuyển cho giáo viên: dòng hiện người đang phụ trách là giáo viên, Centre Director vẫn thấy (FR-036; BR-039).

### Functional Flow - Exceptions

1. Thông báo đã thu hồi (Recalled): vẫn hiển thị với nhãn Recalled, mở chi tiết chỉ đọc (VAL-005).

2. Guardian chưa kích hoạt Parents App: không có trong "Viewing as guardian" (VAL-006).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-034 | Announcement là một chiều: không trả lời, không bình luận; phụ huynh muốn hỏi thì dùng chat hoặc inquiry. Người gửi là HQ hoặc Centre Director (quyền cấu hình được), Teacher chỉ xem. Không có bước duyệt; có hẹn giờ đăng; mọi announcement đính kèm được tệp, chèn ảnh vào thân bài và có lựa chọn gửi kèm email. Thông báo thu hồi bị gỡ khỏi Parents App nhưng bản ghi được giữ với status Recalled. |
| BR-035 | Inquiry đi qua Open → In progress → Closed; mỗi lần trả lời và đổi status, phụ huynh được thông báo. |
| BR-036 | Mỗi trẻ có sẵn một Class thread cho lớp hiện tại; phụ huynh không tự tạo cuộc chat. Trẻ lên lớp thì có thread mới; thread cũ chỉ đọc và được giữ tới khi trẻ rời trường. |
| BR-037 | Private chat Centre Director – phụ huynh dành cho việc nhạy cảm, chỉ Centre Director khởi tạo, giáo viên không thấy. Không có chat Centre Director – giáo viên trong module này, không có chat nhiều phụ huynh của nhiều lớp. Centre Director xem được mọi cuộc chat giữa giáo viên và phụ huynh. |
| BR-038 | Ở Malaysia, School Admin được báo mỗi khi giáo viên nhắn phụ huynh, để kiểm tra tiếng Anh. |
| BR-039 | Phụ huynh không tự chọn người nhận inquiry; hệ thống chia theo loại: Fees → School Admin hoặc Centre Director; Birthday form → giáo viên chủ nhiệm; loại khác → Centre Director và School Admin. Centre Director và School Admin luôn thấy mọi inquiry; Centre Director chuyển được inquiry cho giáo viên và vẫn theo dõi được. |
| BR-040 | Survey đính kèm được tệp; tạo survey thì có announcement kèm liên kết tới survey (vd. thông báo đi dã ngoại, rồi survey hỏi bé nào đi). |
| BR-041 | Việc trong "Needs you" chỉ biến mất khi guardian đã làm xong, không biến mất khi đã đọc. |
| BR-042 | Trẻ chuyển centre: nhân viên centre mới xem được tin nhắn và inquiry trước đó với centre cũ, theo phân công centre và quyền của nhân viên. |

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
| Announcements (n) / Messages (n) / Inquiries (n) / Surveys & consents (n) / Notifications | Segmented | Có | Messages | — | FR-033. |
| Danh sách thông báo | Table | Có | Mới nhất trước | VAL-005. | FR-034; biểu tượng tệp, nhãn "Also sent by email". |
| Danh sách chat | Grouped list | Có | Class thread hiện tại ở đầu | — | FR-035; FR-042. |
| Danh sách inquiry | Table | Có | Chờ lâu nhất trước | — | FR-036. |
| Danh sách khảo sát và giấy đồng ý | Table | Có | Mới nhất trước | — | FR-039. |
| Viewing as guardian | Select | Có | Primary contact | VAL-006. | FR-040. |
| Needs you | Card list | Có | Việc chưa xong | — | FR-041; mỗi việc là liên kết. |
| Open in Communication | Link | Có | Mỗi mục | — | FR-037. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-005 | Tab đọc từ Communication: announcement (title, audience scope, sender, scheduled / sent date, status, attachments, email flag, read by guardian), thread (type: class / previous class / group / private CD, participants, recipients per child, last message, waiting time, read-only flag), inquiry (subject, category, routed to, current assignee, status, waiting time), survey / consent (name, type, version, status, answer for this child, answered date, linked announcement, attachments), guardian feed và danh sách "Needs you" (task type, due date, done flag). |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-048 | phụ huynh Ethan có 3 thông báo, 5 cuộc chat, 1 inquiry, 4 khảo sát / giấy đồng ý | Centre Director mở tab Communication | segmented hiện "Announcements (3)", "Messages (5)", "Inquiries (1)", "Surveys & consents (4)", "Notifications"; phần Messages được chọn | FR-033 |
| AC-049 | Serena Lim gửi tin cuối trong class thread Sunbeams 51 ngày trước | Centre Director xem Messages | dòng Sunbeams (N2) ở đầu, loại "Class thread", người tham gia gồm phụ huynh, mọi giáo viên lớp và Centre Director, "Waiting on a reply · 51 days" | FR-035; BR-036; DATA-005 |
| AC-050 | Ethan lên lớp từ Bumblebees sang Sunbeams | người dùng xem Messages | thread Bumblebees có nhãn "Previous class · read only" | FR-035; BR-036 |
| AC-051 | thông báo "Field trip to the zoo" gửi tới mọi phụ huynh K1 ở mọi Centre, có tệp đính kèm, bật gửi kèm email | người dùng chọn Announcements | dòng hiện phạm vi "Every K1 parent in every centre", người gửi, biểu tượng tệp, nhãn "Also sent by email"; không có ô trả lời | FR-034; BR-034 |
| AC-052 | thông báo "Sports day" đã bị thu hồi | người dùng xem Announcements | dòng có nhãn "Recalled"; mở chi tiết ở chế độ chỉ đọc | VAL-005; BR-034 |
| AC-053 | inquiry Birthday của Ethan được chia cho giáo viên chủ nhiệm Aisyah Rahman | người dùng chọn Inquiries | dòng hiện loại Birthday, người nhận "Homeroom teacher", người phụ trách Aisyah Rahman, status, thời gian chờ | FR-036; BR-035; BR-039 |
| AC-054 | người dùng đang xem Messages | người dùng chọn hội thoại "Ethan Lim · both parents" | màn hội thoại trong Communication mở; tab không có ô trả lời | FR-037 |
| AC-055 | Grace Tan (Centre Director) có Private chat với Serena Lim | Teacher Aisyah mở tab Communication | Messages không có Private chat đó; Grace Tan mở tab thì thấy | FR-038; BR-037 |
| AC-056 | survey "Zoo trip — is your child going?" đi kèm announcement, Serena trả lời "Going" | người dùng chọn Surveys & consents | dòng hiện loại Survey, status Answered, câu trả lời "Going", ngày trả lời, liên kết tới announcement | FR-039; BR-040 |
| AC-057 | Ethan có hoá đơn tháng 11 chưa trả và consent "Outings and excursions" chưa ký | người dùng chọn Notifications, Viewing as guardian = Serena Lim | tiêu đề "What one guardian sees"; khối "Needs you" có 2 việc: trả hoá đơn, ký consent | FR-040; FR-041 |
| AC-058 | Serena đã đọc nhưng chưa ký consent "Outings and excursions" | người dùng mở Notifications của Serena | consent vẫn nằm trong "Needs you" | FR-041; BR-041 |
| AC-059 | Auntie Rosnah chưa kích hoạt Parents App | người dùng mở ô "Viewing as guardian" | danh sách không có Auntie Rosnah; dưới ô ghi "Auntie Rosnah has not activated the Parents App." | VAL-006 |
| AC-060 | Centre Director bỏ chọn Daniel Ng khi nhắn tin về Ethan | người dùng xem Messages | tin nhắn đó ghi "Sent to Serena Lim only" | FR-042 |
| AC-061 | Centre Malaysia, giáo viên nhắn phụ huynh Iman | School Admin xem Communication của Iman | cuộc chat hiển thị bình thường; School Admin đã nhận thông báo trong Communication (quy tắc của module) | BR-038 |
| AC-062 | Ethan chuyển từ centre A sang centre B thuộc pháp nhân khác; phụ huynh chưa đăng ký GIRO mới | School Admin centre B mở tab Finance | khối GIRO không có tài khoản GIRO đang hiệu lực với pháp nhân của centre B | BR-030 |
| AC-063 | Ethan chuyển từ centre A sang centre B; có class thread và inquiry với centre A trước ngày chuyển | Centre Director centre B mở tab Communication | Messages và Inquiries có các mục trước ngày chuyển, trong phạm vi quyền của Centre Director | BR-042 |

# 7. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRS này |
|---|---|
| Read view | Tab chỉ hiển thị dữ liệu của module khác, không có thao tác sửa. |
| Enrolment | Ghi danh: bước xác nhận sau cùng sau khi đăng ký (Registration); từ lúc này trẻ có trạng thái Enrolled, kể cả khi chưa tới ngày bắt đầu học hoặc chưa sinh. |
| Day record | Toàn bộ dữ liệu điểm danh của trẻ trong một ngày. |
| Void | Huỷ một bản ghi điểm danh sai; bản ghi giữ lại trong lịch sử, không tính có mặt. |
| Cảnh báo trợ cấp | Cảnh báo khi trẻ công dân Singapore học ở Centre Singapore chưa đủ số ngày đi học tối thiểu trong tháng để giữ trợ cấp ECDA; cùng điều kiện với Subsidy compliance alert ở màn điểm danh. |
| GIRO / CDA | Ghi nợ tự động từ tài khoản ngân hàng / Child Development Account (Singapore). |
| DDA reference | Số tham chiếu uỷ quyền ghi nợ trực tiếp với ngân hàng. |
| Inquiry | "Ticket" cần văn phòng trả lời hoặc form cần điền, theo loại (vd. Fees, Birthday); có status Open, In progress, Closed. |
| Announcement | Thông báo chung một chiều từ HQ hoặc Centre Director; không trả lời, không bình luận. |
| Class thread | Cuộc chat có sẵn của lớp hiện tại của trẻ: phụ huynh, mọi giáo viên lớp, Centre Director. |
| Private chat | Chat Centre Director – phụ huynh cho việc nhạy cảm; giáo viên không thấy. |
| Needs you | Việc phụ huynh còn phải làm (trả tiền, ký consent…); chỉ biến mất khi đã làm xong. |
| GIRO CDA / non-CDA | Hai tài khoản GIRO của trẻ: từ Child Development Account và từ tài khoản ngân hàng thường; xuất hoá đơn riêng. |
