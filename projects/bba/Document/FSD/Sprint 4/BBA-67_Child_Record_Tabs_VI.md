# Child Record Tabs – All

| Thuộc tính | Giá trị |
|---|---|
| Dự án | Busy Bees Asia SMS |
| Module | Children & Families — Child record |
| Tính năng | BBA-67 Các tab của hồ sơ trẻ (Enrolment, Enrichment, Attendance, Finance, Communication) |
| Mã tài liệu | FRD-3.1.1.02_Child_Record_Tabs |
| Sprint | 4 |
| Phiên bản | 0.1 |
| Trạng thái | BẢN NHÁP CHỜ XÁC NHẬN |
| Ngày | 10/11/2026 |
| Người soạn | Business Analysis |
| Người review | HaiNguyen |
| Người duyệt | HaiNguyen |

## 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 10/11/2026 | Business Analysis | Khởi tạo | HaiNguyen |

**Mức sẵn sàng:** Đã đặc tả nội dung tổng quan, thao tác theo quyền và liên kết sang module của 5 tab.

## 2. Mục đích và bối cảnh

Hồ sơ trẻ gom về một chỗ những gì các module ghi nhận về trẻ. Tài liệu này mô tả tổng quan 5 tab Enrolment, Enrichment, Attendance, Finance, Communication của một trẻ: tab hiển thị gì và người dùng có quyền được làm gì trên tab. Enrolment mở sang Joining & leaving để lưu yêu cầu rút, tạm nghỉ, chuyển Centre. Finance cho tạo yêu cầu thay đổi Bill to. Enrichment, Attendance, Communication chỉ xem. Chi tiết nghiệp vụ của từng thao tác nằm ở FRS của module sở hữu.

## 3. Phạm vi và ranh giới phase

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| 5 tab Enrolment, Enrichment, Attendance, Finance, Communication của một trẻ: nội dung hiển thị, thao tác theo quyền (Enrolment mở sang Joining & leaving; Finance tạo yêu cầu thay đổi Bill to), trạng thái rỗng. Enrichment, Attendance, Communication chỉ xem. | \1, sửa hồ sơ trẻ, lịch sử thay đổi (BBA-66). Các tab Guardians, Health, Documents, History. Flag của trẻ (SUG Child, Staff Child, KA Child). Medical alert (BBA-68), danh sách dị ứng (BBA-69), chiều cao cân nặng (BBA-70), giấy tờ và consent (BBA-71), đưa đón (BBA-73), đo nhiệt độ (BBA-74). Chi tiết nghiệp vụ của Joining & leaving, Learning › Enrichment, Fees & Payments, Communication. Parents App. |

## 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| Authorised User | Trẻ trong phạm vi dữ liệu được cấp (HQ: mọi Centre; nhân viên Centre: Centre của mình; Teacher: lớp của mình). | Xem các tab được cấp quyền; thực hiện thao tác trên tab theo quyền. |
| System | Dữ liệu các module của trẻ. | Đọc dữ liệu module, áp quyền, che hoặc ẩn trường được bảo vệ, ghi History. |
| Unauthorised User | Ngoài vai trò hoặc phạm vi được cấp. | Không thấy tab hoặc hồ sơ trẻ. |

**Quy tắc chung:** Quyền xem từng tab và từng thao tác do BBA cấu hình trong Roles & permissions; thao tác không có quyền thì không hiển thị. Tài liệu này không gán cứng quyền cho vai trò nào.

## 5. Tổng quan tính năng và phân rã chức năng

| Phân hệ | Chức năng | Mô tả | User Story |
|---|---|---|---|
| **Children & Families** | **Tab Enrolment** | Hiển thị các lần ghi danh của trẻ; người dùng có quyền mở màn hình Joining & leaving để lưu yêu cầu withdrawal, temporary withdrawal, transfer; History ghi nhận khi yêu cầu được lưu thành công. | US-001 |
| **Children & Families** | **Tab Enrichment** | Hiển thị các lớp enrichment trẻ đang chờ, đang học, đã học; chỉ xem. | US-002 |
| **Children & Families** | **Tab Attendance** | Hiển thị thông tin đưa / đón và nhiệt độ của trẻ theo ngày; chỉ xem. | US-003 |
| **Children & Families** | **Tab Finance** | Hiển thị thông tin tài chính của trẻ (Billing To, GIRO and CDA accounts, Payment Schedule, Deposit, Invoices, Payments / Transactions, Discounts); chỉ xem, riêng Bill to người dùng có quyền tạo yêu cầu thêm, sửa, xóa, chờ duyệt. | US-004 |
| **Children & Families** | **Tab Communication** | Mở và đọc cuộc trò chuyện của lớp trẻ đang học; giáo viên đang phụ trách trẻ đọc được cuộc trò chuyện của các lớp trẻ đã học trước đó trong phạm vi được cấp; chỉ xem. | US-005 |

## 6. Yêu cầu chức năng theo User Story

### 6.1 BBA-67: US-001 - Tab Enrolment

#### User Story

Là người dùng, tôi muốn xem lịch sử quá trình ghi danh của trẻ khi học ở trường và mở màn hình lưu yêu cầu rút, tạm nghỉ, chuyển Centre ngay từ hồ sơ trẻ.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Tab hiển thị toàn bộ các lần ghi danh của trẻ dạng bảng (BR-001). |
| FR-002 | Người dùng có quyền chọn Start withdrawal, Start temporary withdrawal hoặc Start transfer tại tab Enrolment; hệ thống mở màn hình đúng loại yêu cầu trong Joining & leaving cho trẻ đang xem (BR-002). |
| FR-003 | Khi yêu cầu được lưu thành công trong Joining & leaving, History của trẻ ghi loại yêu cầu, người thực hiện và thời điểm lưu (BR-003). |

#### Functional Flow - Main (Luồng chính)

1. Người dùng mở tab Enrolment; hệ thống hiển thị bảng Enrolments (FR-001).
2. Người dùng có quyền chọn Start withdrawal, Start temporary withdrawal hoặc Start transfer (FR-002).
3. Hệ thống mở màn hình đúng loại yêu cầu trong Joining & leaving cho trẻ đang xem (FR-002; BR-002).
4. Người dùng lưu yêu cầu trong Joining & leaving; lưu thành công thì History của trẻ có dòng ghi nhận (FR-003; BR-003).

#### Functional Flow - Alternative (Luồng thay thế)

1. Người dùng chỉ có quyền xem: không có nút “⋯”; bảng Enrolments vẫn hiển thị đầy đủ (BR-002).
2. Người dùng đóng màn hình Joining & leaving trước khi lưu: không có yêu cầu nào được lưu; History không có dòng ghi nhận (BR-003).

#### Functional Flow - Exception (Luồng ngoại lệ)

1. Không mở được màn hình Joining & leaving: hệ thống báo lỗi theo hành vi chuẩn; History không có dòng ghi nhận (BR-003).
2. Lưu thất bại trong Joining & leaving: yêu cầu không được lưu; History không có dòng ghi nhận (BR-003).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-001 | Bảng Enrolments: mỗi lần ghi danh một dòng, mới nhất hiển thị lên trước. |
| BR-002 | Người dùng có quyền chọn Start withdrawal, Start temporary withdrawal hoặc Start transfer tại tab Enrolment. Hệ thống mở màn hình đúng loại yêu cầu trong Joining & leaving cho trẻ đang xem. Việc lưu yêu cầu và cập nhật trạng thái ghi danh thực hiện theo Joining & leaving. |
| BR-003 | Khi yêu cầu được lưu thành công trong Joining & leaving, History của trẻ hiển thị loại yêu cầu, người thực hiện và thời điểm lưu. Nếu người dùng chỉ mở màn hình, đóng trước khi lưu hoặc lưu thất bại, History không có dòng ghi nhận. |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| Child record › Enrolment |  |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Tiêu đề | Display | — | “Enrolments” | — | Dòng phụ “One row per enrolment, newest first. Enrolments and changes are never deleted.” |
| Menu Start a case on this child | Menu | — | Ẩn với người chỉ có quyền xem | — | Góc phải bảng; mục Start withdrawal, Start temporary withdrawal, Start transfer (BR-002). |
| Bảng Enrolments | Bảng | — | Mới nhất trước | — | Cột theo BR-001; chỉ xem. |
| Status | Nhãn | — | — | — | Active, Transferred, Completed (BR-001). |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-001 | Tab đọc dữ liệu ghi danh của trẻ. Khi yêu cầu được lưu thành công trong Joining & leaving, History của trẻ lưu loại yêu cầu, người thực hiện và thời điểm lưu (BR-003). |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-001 | Ethan có 3 lần ghi danh: N2 Sunbeams 2026 đang học, N1 Little Stars 2025 đã chuyển Centre, Infant care Little Stars 2024 đã kết thúc | người dùng mở tab Enrolment | bảng có 3 dòng, mới nhất trước; dòng 2026 End date “ongoing”, Status Active; dòng 2025 Transferred; dòng 2024 Completed | FR-001; BR-001; DATA-001 |
| AC-002 | người dùng có quyền đang xem hồ sơ Ethan | chọn Start transfer | hệ thống mở màn hình Transfer của Joining & leaving cho Ethan; History chưa có dòng ghi nhận | FR-002; BR-002 |
| AC-023 | màn hình Transfer của Ethan đang mở từ tab Enrolment | người dùng lưu yêu cầu thành công | History của Ethan có dòng ghi loại yêu cầu Transfer, người thực hiện và thời điểm lưu | FR-003; BR-003; DATA-001 |
| AC-024 | màn hình Transfer của Ethan đang mở từ tab Enrolment | người dùng đóng màn hình trước khi lưu, hoặc lưu thất bại | History của Ethan không có dòng ghi nhận | FR-003; BR-003 |
| AC-003 | người dùng chỉ có quyền xem | mở tab Enrolment | không có nút “⋯”; bảng Enrolments hiển thị đầy đủ | BR-002 |

#### Dependencies (Phụ thuộc)

Enrolment; Joining & leaving; History của trẻ (BBA-66).

### 6.2 BBA-67: US-002 - Tab Enrichment

#### User Story

Là người dùng, tôi muốn xem các lớp enrichment của trẻ, để biết trẻ học gì, khi nào, ở đâu.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-004 | Tab chỉ hiển thị các lớp enrichment của trẻ đã đăng ký và yêu cầu đang chờ HQ xác nhận (BR-004, BR-005). |

#### Functional Flow - Main (Luồng chính)

1. Người dùng mở tab Enrichment; hệ thống hiển thị thông tin Enrichment programmes (FR-004).

#### Functional Flow - Alternative (Luồng thay thế)

1. Trẻ có yêu cầu tham gia lớp đang chờ HQ: dòng lớp có trạng thái Waiting (BR-004).

#### Functional Flow - Exception (Luồng ngoại lệ)

1. Trẻ chưa học lớp enrichment nào: hiển thị thông báo rỗng (VAL-001).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-004 | Mỗi lớp đăng ký là một dòng; Status gồm Waiting (chờ HQ xác nhận), Active (đang học), Completed (đã học xong), Withdrawn (đã rút). Lớp đang học có End date “—”. Một trẻ học được nhiều lớp. |
| BR-005 | Tab chỉ hiển thị thông tin; không có thao tác thêm, sửa, xóa. |

#### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | Trẻ chưa có lớp enrichment và không có yêu cầu chờ. | Hiển thị “No enrichment programme for this child.” |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| Child record › Enrichment |  |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Tiêu đề | Display | — | “Enrichment programmes” | — | Dòng phụ “Pending requests first, followed by current and past programmes.” |
| Tóm tắt | Display | — | — | — | “n programmes · n Waiting · n active”. |
| Bảng Enrichment programmes | Bảng | — | — | VAL-001. | Cột Programme, Centre, Day, From, To, Start date, End date, Status; chỉ xem (BR-004; BR-005). |
| Day | Display | — | “—” khi Waiting | — | Thứ trong tuần của buổi học, ví dụ Thursday. |
| From / To | Display | — | “—” khi Waiting | — | Giờ bắt đầu / kết thúc buổi học, ví dụ 15:30 / 16:30. |
| Start date / End date | Display | — | “—” khi chưa có | — | Ngày bắt đầu / kết thúc học lớp; lớp đang học End date “—”. |
| Status | Nhãn | — | — | — | Waiting, Active, Completed, Withdrawn (BR-004). |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-002 | Tab đọc dữ liệu của Learning; không lưu dữ liệu riêng. |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-004 | trẻ học Speech & Drama (Thứ Năm 15:30–16:30) và Swimming từ 01/07/2026; đã học xong Little Coders (12/01–29/06/2026); đã rút Art Explorers; yêu cầu Mandarin Explorers chờ HQ | người dùng mở tab Enrichment | tóm tắt “5 programmes · 1 Waiting · 2 active”; Mandarin Explorers Waiting, các ô lịch và ngày “—”; Speech & Drama, Swimming Active, End date “—”; Little Coders Completed; Art Explorers Withdrawn | FR-004; BR-004; DATA-002 |
| AC-005 | người dùng có quyền xem trẻ | mở tab Enrichment | không có thao tác thêm, sửa, xóa | BR-005 |
| AC-006 | trẻ chưa có lớp enrichment | mở tab Enrichment | hiện “No enrichment programme for this child.” | VAL-001 |

#### Dependencies (Phụ thuộc)

Learning › Enrichment. Đề xuất hiển thị bổ sung chờ xác nhận: Phụ lục C (OQ-02).

### 6.3 BBA-67: US-003 - Tab Attendance

#### User Story

Là người dùng, tôi muốn xem giờ đến, giờ về, nhiệt độ lúc đưa và lúc đón của trẻ theo từng ngày, để trả lời phụ huynh mà không phải mở màn điểm danh của lớp.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-005 | Tab hiển thị bảng đưa / đón của trẻ đang xem, mỗi ngày có dữ liệu một dòng (BR-006). |
| FR-006 | Người dùng có quyền chỉ xem thông tin trên tab (BR-007). |

#### Functional Flow - Main (Luồng chính)

1. Người dùng mở tab Attendance; hệ thống hiển thị bảng đưa / đón của trẻ, ngày mới nhất trước (FR-005).

#### Functional Flow - Alternative (Luồng thay thế)

1. Ngày chưa có giờ về hoặc chưa có nhiệt độ lúc đưa / lúc đón: ô thiếu hiển thị “—” (BR-006).

#### Functional Flow - Exception (Luồng ngoại lệ)

1. Trẻ chưa có dữ liệu đưa / đón: hiển thị bảng rỗng (VAL-002).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-006 | Bảng đưa / đón của trẻ đang xem: mỗi ngày có dữ liệu một dòng, ngày mới nhất trước. Các cột gồm Ngày, Giờ đến, Giờ về, Nhiệt độ lúc đưa (°C), Nhiệt độ lúc đón (°C). Ô chưa có giá trị hiển thị “—”. Số đo thêm trong ngày không thay thế nhiệt độ lúc đưa hoặc lúc đón. |
| BR-007 | Người dùng có quyền chỉ xem thông tin trên tab. Việc ghi nhận hoặc bổ sung thông tin đưa / đón thực hiện theo BBA-73; thông tin bổ sung trên SMS chỉ hiển thị sau khi được duyệt. Việc ghi nhận nhiệt độ thực hiện theo BBA-74. |

#### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-002 | Trẻ chưa có dữ liệu đưa / đón. | Hiển thị bảng rỗng. |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| Child record › Attendance | |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Bảng đưa / đón | Bảng | — | Mới nhất trước | VAL-002. | Cột Ngày, Giờ đến, Giờ về, Nhiệt độ lúc đưa (°C), Nhiệt độ lúc đón (°C); “—” khi thiếu; chỉ xem (BR-006; BR-007). |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-003 | Tab đọc dữ liệu đưa / đón (BBA-73) và nhiệt độ (BBA-74); không lưu dữ liệu riêng. |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-007 | ngày 25/11/2026 trẻ có giờ đến 08:03, giờ về 17:20, nhiệt độ lúc đưa 36,6 °C, lúc đón 36,8 °C | người dùng mở tab Attendance | dòng 25/11/2026 hiện bốn giá trị đúng cột: Giờ đến 08:03, Giờ về 17:20, Nhiệt độ lúc đưa 36,6 °C, Nhiệt độ lúc đón 36,8 °C | FR-005; BR-006; DATA-003 |
| AC-008 | ngày 26/11/2026 trẻ mới đến lúc 08:10, chưa có giờ về và nhiệt độ lúc đón | người dùng mở tab Attendance | Giờ về và Nhiệt độ lúc đón hiện “—” | BR-006 |
| AC-009 | người dùng có quyền xem trẻ | mở tab Attendance | không có thao tác thêm, sửa, xóa | FR-006; BR-007 |
| AC-010 | trẻ chưa có dữ liệu đưa / đón | mở tab Attendance | bảng rỗng | VAL-002 |
| AC-025 | ngày 25/11/2026 trẻ có nhiệt độ lúc đưa 36,6 °C và một lần đo thêm 37,0 °C lúc 11:00 | người dùng mở tab Attendance | Nhiệt độ lúc đưa vẫn hiện 36,6 °C | BR-006 |
| AC-026 | giờ về của trẻ được bổ sung trên SMS theo BBA-73 và đang chờ duyệt | người dùng mở tab Attendance | Giờ về chưa hiện giá trị mới cho tới khi được duyệt | BR-007 |

#### Dependencies (Phụ thuộc)

Điểm danh đưa / đón (BBA-73); đo nhiệt độ (BBA-74).

### 6.4 BBA-67: US-004 - Tab Finance

#### User Story

Là người dùng, tôi muốn xem thông tin tài chính của trẻ ở một chỗ, để trả lời phụ huynh mà không phải mở từng màn của Fees & Payments.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-007 | Tab hiển thị Billing To, GIRO and CDA accounts, Payment Schedule, Deposit, Invoices, Payments / Transactions và Discounts; thao tác thay đổi trên tab áp dụng riêng cho trường Bill to (BR-008 đến BR-015; VAL-003). |
| FR-008 | Người dùng có quyền tạo yêu cầu thêm Bill to khi chưa có giá trị, sửa hoặc xóa giá trị hiện hành; mỗi yêu cầu phải qua duyệt (BR-016, BR-017, BR-018). |

#### Functional Flow - Main (Luồng chính)

1. Người dùng mở tab Finance; hệ thống hiển thị các thông tin như: Billing to, Giro Account, Payment Schedule, v…v…  (FR-007).
2. Người dùng có quyền chọn Edit ở khối Billing To, chọn Parent hoặc Company, chọn Save để tạo yêu cầu sửa Bill to (FR-008).
3. Yêu cầu chờ duyệt; người duyệt chọn Approve trong My approvals; hệ thống hiển thị giá trị đã duyệt và ghi changelog (FR-008; BR-017, BR-018).

#### Functional Flow - Alternative (Luồng thay thế)

1. Trẻ chưa có Bill to: người dùng có quyền tạo yêu cầu thêm Bill to; yêu cầu chờ duyệt (FR-008; BR-016).
2. Người dùng có quyền tạo yêu cầu xóa Bill to; yêu cầu chờ duyệt; sau khi duyệt, Bill to hiển thị “—” (FR-008; BR-016, BR-017).
3. Người duyệt chọn Reject: Bill to giữ giá trị hiện hành (BR-017).
4. Người dùng chọn Cancel hoặc “×”: đóng form, không tạo yêu cầu.

#### Functional Flow - Exception (Luồng ngoại lệ)

1. Người dùng không có quyền: không thấy Edit ở khối Billing To; các khối khác chỉ xem (BR-008).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-008 | Tab hiển thị Billing To, GIRO and CDA accounts, Payment Schedule, Deposit, Invoices, Payments / Transactions và Discounts, chỉ xem. Thao tác thay đổi trên tab áp dụng riêng cho trường Bill to (BR-016). |
| BR-009 | Billing To: bảng Information / Value, dòng Bill to với giá trị Parent hoặc Company. |
| BR-010 | GIRO and CDA accounts: các ủy quyền trích nợ đã đăng ký. |
| BR-011 | Payment Schedule: các khoản phí dự kiến theo kỳ. |
| BR-012 | Deposit: khoản đặt cọc của trẻ, số tiền đang giữ và số còn lại. |
| BR-013 | Invoices: các hóa đơn đã phát hành cho trẻ và trạng thái thanh toán của từng hóa đơn. |
| BR-014 | Payments / Transactions: các khoản thanh toán đã thực hiện cho hóa đơn của trẻ. |
| BR-015 | Discounts: các giảm giá áp dụng cho trẻ và thời gian hiệu lực. |
| BR-016 | Người dùng có quyền được tạo yêu cầu thêm Bill to khi chưa có giá trị, sửa giá trị hiện hành hoặc xóa giá trị hiện hành. Khi thêm hoặc sửa, chọn Parent hoặc Company. |
| BR-017 | Mỗi yêu cầu thêm, sửa, xóa Bill to phải qua duyệt trong My approvals (BBA-52, BBA-53). Trong lúc chờ duyệt hoặc khi yêu cầu bị từ chối, tiếp tục hiển thị giá trị hiện hành. Sau khi duyệt thêm hoặc sửa, hiển thị giá trị đã duyệt. Sau khi duyệt xóa, giữ khối Billing To và hiển thị Bill to là “—”. |
| BR-018 | Mỗi lần thêm, sửa, xóa Bill to ghi changelog. |

#### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-003 | Vai trò không có quyền xem Fees & Payments. | Không hiển thị tab Finance. |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| Child record › Finance | Wireframe BBA-67 › tab Finance |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Khối Billing To | Section | — | Mở sẵn | — | Bảng Information / Value (BR-009). |
| Edit | Nút | — | Theo quyền | — | Mở form Billing To (BR-016). |
| Bill to | Chọn | Có | Giá trị hiện tại | — | Parent / Company (BR-016). |
| Save / Cancel / × | Nút | — | Trong form | — | Save tạo yêu cầu chờ duyệt (BR-017); Cancel và × đóng form, không tạo yêu cầu. |
| Khối GIRO and CDA accounts | Section | — | Thu gọn | — | Chỉ xem (BR-010). |
| Khối Payment Schedule | Section | — | Thu gọn | — | Chỉ xem (BR-011). |
| Khối Deposit | Section | — | Thu gọn | — | Chỉ xem (BR-012). |
| Khối Invoices | Section | — | Thu gọn | — | Chỉ xem (BR-013). |
| Khối Payments / Transactions | Section | — | Thu gọn | — | Chỉ xem (BR-014). |
| Khối Discounts | Section | — | Thu gọn | — | Chỉ xem (BR-015). |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-004 | Các khối đọc dữ liệu của Fees & Payments; tab không lưu dữ liệu riêng, trừ các yêu cầu thay đổi Bill to được tạo trên tab. |
| DATA-005 | Lưu các yêu cầu thêm, sửa, xóa Bill to đã tạo kèm kết quả duyệt; ghi changelog theo BR-018. |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-011 | Ethan có Bill to = Parent, 1 tài khoản eGIRO non-CDA, 2 hóa đơn, 1 khoản đặt cọc DEP-001 | người dùng mở tab Finance | 7 khối hiển thị đúng thứ tự; Billing To mở sẵn với Bill to = Parent; các khối khác thu gọn | FR-007; BR-009; DATA-004 |
| AC-012 | khối GIRO and CDA accounts đang thu gọn | người dùng bấm tên khối | khối mở ra, hiện tài khoản DBS với số tài khoản “•••• 1234”, DDA reference DDA-001 | FR-007; BR-010 |
| AC-013 | hóa đơn INV-2026-10 quá hạn | người dùng mở khối Invoices | dòng INV-2026-10 có Status Overdue, số tiền SGD 180.00; không có thao tác trên dòng | BR-008; BR-013 |
| AC-014 | người dùng có quyền xem tab | mở các khối GIRO and CDA accounts, Payment Schedule, Deposit, Invoices, Payments / Transactions, Discounts | không có nút thêm, sửa, xóa ở các khối này | BR-008; BR-011; BR-012; BR-014; BR-015 |
| AC-015 | Bill to = Parent | người dùng có quyền chọn Edit, chọn Company, Save | yêu cầu sửa được tạo và chờ duyệt; Bill to vẫn là Parent cho tới khi được duyệt | FR-008; BR-016; BR-017 |
| AC-016 | yêu cầu đổi Bill to sang Company đang chờ duyệt | người duyệt chọn Approve | Bill to = Company; lịch sử có giá trị cũ, giá trị mới, người thực hiện, người duyệt, thời điểm | BR-017; BR-018; DATA-005 |
| AC-017 | yêu cầu xóa Bill to đang chờ duyệt | người duyệt chọn Reject | Bill to giữ nguyên; lịch sử có kết quả Reject | BR-017; BR-018 |
| AC-018 | người dùng không có quyền sửa Bill to | mở tab Finance | không có nút Edit ở khối Billing To | BR-008 |
| AC-019 | vai trò không có quyền Fees & Payments | mở hồ sơ trẻ | không có tab Finance | VAL-003 |
| AC-027 | trẻ chưa có Bill to | người dùng có quyền tạo yêu cầu thêm Parent | Bill to hiển thị “—” trong lúc chờ duyệt; sau khi duyệt, Bill to hiển thị Parent | FR-008; BR-016; BR-017; BR-018 |
| AC-028 | Bill to = Company | người dùng có quyền tạo yêu cầu xóa | trong lúc chờ duyệt vẫn hiển thị Company; sau khi duyệt xóa, khối Billing To vẫn hiện và Bill to hiển thị “—” | FR-008; BR-016; BR-017; BR-018 |

#### Dependencies (Phụ thuộc)

Fees & Payments (GIRO / CDA, lịch thanh toán, đặt cọc, hóa đơn, giao dịch, giảm giá); approval route (BBA-53); My approvals (BBA-52).

### 6.5 BBA-67: US-005 - Tab Communication

#### User Story

Là người dùng có quyền, tôi muốn xem cuộc trò chuyện của lớp liên quan đến trẻ trên hồ sơ trẻ để tra cứu nội dung đã trao đổi.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-009 | Người dùng mở và đọc cuộc trò chuyện của lớp mà trẻ đang học (BR-019, BR-021). |
| FR-010 | Giáo viên đang phụ trách trẻ mở và đọc được cuộc trò chuyện của các lớp trẻ đã học trước đó, trong phạm vi được cấp (BR-020, BR-021). |

#### Functional Flow - Main (Luồng chính)

1. Người dùng mở tab Communication; hệ thống hiển thị cuộc trò chuyện của lớp trẻ đang học; người dùng mở để đọc (FR-009).

#### Functional Flow - Alternative (Luồng thay thế)

1. Giáo viên đang phụ trách trẻ mở tab: ngoài cuộc trò chuyện của lớp hiện tại, giáo viên thấy thêm cuộc trò chuyện của các lớp trẻ đã học trước đó trong phạm vi được cấp và mở từng cuộc để đọc (FR-010).

#### Functional Flow - Exception (Luồng ngoại lệ)

Không có.

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-019 | Tab hiển thị cuộc trò chuyện chung của lớp mà trẻ đang học, không phải cuộc trò chuyện riêng của từng trẻ. |
| BR-020 | Mỗi lớp trẻ đã học có một cuộc trò chuyện lớp. Khi trẻ chuyển lên lớp mới, giáo viên đang phụ trách trẻ ở lớp mới đọc được cuộc trò chuyện của các lớp trẻ đã học trước đó, trong phạm vi được cấp. Quyền xem cuộc trò chuyện ở Centre cũ khi trẻ chuyển Centre chờ xác nhận (OQ-01). |
| BR-021 | Người dùng được mở và đọc các cuộc trò chuyện được phép xem trên tab Communication. Tab không có thao tác soạn, gửi, trả lời, chỉnh sửa hoặc xóa tin nhắn và không phát sinh thông báo. |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| Child record › Communication | |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Cuộc trò chuyện lớp hiện tại | Hiển thị | — | — | — | Cuộc trò chuyện của lớp trẻ đang học; chỉ mở và đọc (BR-019; BR-021). |
| Cuộc trò chuyện các lớp trước | Danh sách | — | Hiện với giáo viên đang phụ trách trẻ, trong phạm vi được cấp | — | Mỗi lớp trẻ đã học một dòng; chọn để mở và đọc (BR-020; BR-021). |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-006 | Tab đọc cuộc trò chuyện từ Communication; không lưu dữ liệu riêng. |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-020 | Mia đang học lớp Bumblebees | người dùng mở tab Communication | thấy cuộc trò chuyện của lớp Bumblebees; không có cuộc trò chuyện riêng của Mia | FR-009; BR-019; DATA-006 |
| AC-021 | Mia đã học lớp Little Stars và Sunbeams, nay học lớp Bumblebees | giáo viên chủ nhiệm lớp Bumblebees mở tab Communication | thấy cuộc trò chuyện lớp Bumblebees và 2 cuộc trò chuyện của lớp Little Stars, Sunbeams | FR-010; BR-020 |
| AC-022 | người dùng có quyền mở một cuộc trò chuyện trên tab Communication | đọc cuộc trò chuyện | không có ô nhập tin, không có nút gửi, trả lời, sửa hoặc xóa tin nhắn | BR-021 |
| AC-029 | trẻ đã chuyển Centre | giáo viên đang phụ trách trẻ ở Centre mới mở tab Communication | chỉ thấy các cuộc trò chuyện lớp thuộc phạm vi xem đã được cấp | FR-010; BR-020 |

#### Dependencies (Phụ thuộc)

Communication (cuộc trò chuyện lớp); phân công giáo viên phụ trách lớp (Classes).

## 7. Câu hỏi mở

| Mã câu hỏi | Quyết định cần có | Người quyết định | Ưu tiên | Quyết định của BBA |
|---|---|---|---|---|
| OQ-01 | Khi trẻ chuyển Centre, giáo viên ở Centre mới có được đọc cuộc trò chuyện lớp ở Centre cũ không? Hiện tab chỉ hiển thị cuộc trò chuyện thuộc phạm vi xem đã được cấp (BR-020). | HQ Ops | Trung bình |  |
| OQ-02 | Tab Enrichment có hiển thị thêm ngày và lý do rút, kết quả hoàn tiền, thông tin đổi chương trình theo đề xuất ở Phụ lục C không? Quy tắc rút, đăng ký và hoàn tiền vẫn thuộc Learning › Enrichment. | HQ Ops / Learning | Trung bình |  |

## 8. Phụ lục

### Phụ lục A. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRD này |
|---|---|
| Module sở hữu | Module lưu dữ liệu và quy tắc nghiệp vụ của thao tác; tab chỉ hiển thị hoặc mở thao tác. |
| Trường được bảo vệ | Trường hiển thị đầy đủ, che hoặc ẩn theo quyền; xem đầy đủ được ghi History. |

### Phụ lục B. Danh mục

| Danh mục | Mô tả | Phụ thuộc vào |
|---|---|---|
| Thứ tự tab | Overview, Enrolment, Enrichment, Guardians, Attendance, Finance, Health, Communication, Documents, History. | BBA-66 FR-003. |

### Phụ lục C. Đề xuất hiển thị tab Enrichment (chờ xác nhận, OQ-02)

Các nội dung dưới đây chưa áp dụng. Tab Enrichment vẫn chỉ xem theo FR-004, BR-004, BR-005.

| Tình huống | Nội dung hiển thị đề xuất |
|---|---|
| Lớp đang học | Trạng thái Active. Nếu chưa có ngày kết thúc, End date hiển thị “—”. |
| Phụ huynh rút qua Parents App | Trạng thái Withdrawn, ngày rút và lý do đã ghi nhận nếu có. Chỉ hiển thị “No refund” khi nghiệp vụ Enrichment đã xác định kết quả đó. |
| Trẻ đổi chương trình | Hiển thị hai dòng với trạng thái và ngày tương ứng của chương trình cũ và mới. Khi có thông tin về việc đổi, hiển thị tên chương trình liên quan và ngày báo nếu đã ghi nhận. |
