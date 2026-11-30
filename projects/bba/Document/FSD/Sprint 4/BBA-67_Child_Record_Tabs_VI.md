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

Hồ sơ trẻ gom về một chỗ những gì các module ghi nhận về trẻ. Tài liệu này mô tả tổng quan 5 tab Enrolment, Enrichment, Attendance, Finance, Communication: tab hiển thị gì, người dùng có quyền được thao tác gì ngay trên tab, thao tác nào mở sang module sở hữu. Chi tiết nghiệp vụ của từng thao tác nằm ở FRS của module sở hữu.

## 3. Phạm vi và ranh giới phase

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Các tab Enrolment, Enrichment, Attendance, Finance, Communication: nội dung tổng quan, thao tác theo quyền, liên kết sang module sở hữu, trạng thái rỗng. | Header, tab Overview, sửa hồ sơ trẻ, lịch sử thay đổi (BBA-66). Các tab Guardians, Health, Documents, History. Flag của trẻ (SUG Child, Staff Child, KA Child). Medical alert (BBA-68), danh sách dị ứng (BBA-69), chiều cao cân nặng (BBA-70), giấy tờ và consent (BBA-71), đưa đón (BBA-73), đo nhiệt độ (BBA-74). Chi tiết nghiệp vụ của Joining & leaving, Learning › Enrichment, Fees & Payments, Communication. Parents App. |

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
| **Children & Families** | **Tab Enrolment** | Hiển thị các lần ghi danh của trẻ; người dùng có quyền tạo withdrawal, temporary withdrawal, transfer (chuyển sang Joining & leaving) và ghi change log. | US-001 |
| **Children & Families** | **Tab Enrichment** | Hiển thị các lớp enrichment trẻ đang chờ, đang học, đã học; chỉ xem. | US-002 |
| **Children & Families** | **Tab Attendance** | Hiển thị thông tin điểm danh của trẻ theo ngày; chỉ xem. | US-003 |
| **Children & Families** | **Tab Finance** | Hiển thị thông tin tài chính của trẻ (Billing To, GIRO and CDA accounts, Payment Schedule, Deposit, Invoices, Payments / Transactions, Discounts); chỉ xem, riêng Bill to được thêm, sửa, xóa qua duyệt. | US-004 |
| **Children & Families** | **Tab Communication** | Hiển thị các cuộc chat có phụ huynh của trẻ; người dùng có quyền bắt đầu tin nhắn, trả lời. | US-005 |

## 6. Yêu cầu chức năng theo User Story

### 6.1 BBA-67: US-001 - Tab Enrolment

#### User Story

Là người dùng, tôi muốn xem lịch sử quá trình ghi danh của trẻ khi học ở trường và tạo các việc rút, tạm nghỉ, chuyển Centre ngay từ hồ sơ trẻ.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Tab hiển thị toàn bộ các lần ghi danh của trẻ dạng bảng (BR-001, BR-002). |
| FR-002 | Người dùng có quyền tạo withdrawal, temporary withdrawal, transfer từ tab Enrolment; hệ thống chuyển sang màn hình của module tương ứng (BR-003). |
| FR-003 | Mỗi lần tạo withdrawal, temporary withdrawal, transfer từ tab được ghi change log vào History của trẻ (BR-004). |

#### Functional Flow - Main (Luồng chính)

1. Người dùng mở tab Enrolment; hệ thống hiển thị bảng Enrolments (FR-001).
2. Hệ thống chuyển sang màn hình tạo yêu cầu của Joining & leaving cho trẻ và ghi change log (FR-002, FR-003).

#### Functional Flow - Alternative (Luồng thay thế)

1. Người dùng chỉ có quyền xem: không có nút “⋯”; bảng Enrolments vẫn hiển thị đầy đủ (BR-003).

#### Functional Flow - Exception (Luồng ngoại lệ)

1. Không chuyển được sang màn hình Joining & leaving: hệ thống báo lỗi theo hành vi chuẩn, không ghi change log.

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-001 | Bảng Enrolments: mỗi lần ghi danh một dòng, mới nhất hiển thị lên trước. |
| BR-002 | Status gồm Active (đang học), Transferred (đã chuyển Centre), Completed (đã kết thúc). Ghi danh và thay đổi không bị xóa. |
| BR-003 | Withdrawal, temporary withdrawal, transfer được tạo và xử lý ở Joining & leaving; tab Enrolment chỉ mở sang màn hình đó. Trạng thái ghi danh chỉ thay đổi qua Joining & leaving. |
| BR-004 | Change log ghi: thao tác (tạo withdrawal / temporary withdrawal / transfer), người thực hiện, thời điểm. |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| Child record › Enrolment |  |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Tiêu đề | Display | — | “Enrolments” | — | Dòng phụ “One row per enrolment, newest first. Enrolments and changes are never deleted.” |
| Tóm tắt | Display | — | — | — | “n enrolments · n running now” (BR-002). |
| Menu Start a case on this child | Menu | — | Ẩn với người chỉ có quyền xem | — | Góc phải bảng; mục Start withdrawal, Start temporary withdrawal, Start transfer (BR-003). |
| Bảng Enrolments | Bảng | — | Mới nhất trước | — | Cột theo BR-001; chỉ xem. |
| Status | Nhãn | — | — | — | Active, Transferred, Completed (BR-002). |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-001 | Tab đọc dữ liệu ghi danh của trẻ; change log lưu vào History của trẻ theo BR-004. |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-001 | Ethan có 3 lần ghi danh: N2 Sunbeams 2026 đang học, N1 Little Stars 2025 đã chuyển Centre, Infant care Little Stars 2024 đã kết thúc | người dùng mở tab Enrolment | bảng có 3 dòng, mới nhất trước; dòng 2026 End date “ongoing”, Status Active; dòng 2025 Transferred; dòng 2024 Completed; tóm tắt “3 enrolments · 1 running now” | FR-001; BR-001; BR-002; DATA-001 |
| AC-002 | người dùng có quyền | chọn Start transfer | hệ thống chuyển sang màn hình tạo Transfer của Joining & leaving cho Ethan; History có dòng tạo yêu cầu transfer kèm người thực hiện, thời điểm | FR-002; FR-003; BR-003; BR-004 |
| AC-003 | người dùng chỉ có quyền xem | mở tab Enrolment | không có nút “⋯”; bảng Enrolments hiển thị đầy đủ | BR-003 |

#### Dependencies (Phụ thuộc)

Enrolment; Joining & leaving; History của trẻ (BBA-66).

### 6.2 BBA-67: US-002 - Tab Enrichment

#### User Story

Là người dùng, tôi muốn xem các lớp enrichment của trẻ, để biết trẻ học gì, khi nào, ở đâu.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-004 | Tab chỉ hiển thị các lớp enrichment của trẻ đã đăng ký và yêu cầu đang chờ HQ xác nhận (BR-005, BR-006). |

#### Functional Flow - Main (Luồng chính)

1. Người dùng mở tab Enrichment; hệ thống hiển thị thông tin Enrichment programmes (FR-004).

#### Functional Flow - Alternative (Luồng thay thế)

1. Trẻ có yêu cầu tham gia lớp đang chờ HQ: dòng lớp có trạng thái Waiting (BR-005).

#### Functional Flow - Exception (Luồng ngoại lệ)

1. Trẻ chưa học lớp enrichment nào: hiển thị thông báo rỗng (VAL-001).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-005 | Mỗi lớp đăng ký là một dòng; Status gồm Waiting (chờ HQ xác nhận), Active (đang học), Completed (đã học xong), Withdrawn (đã rút). Lớp đang học có End date “—”. Một trẻ học được nhiều lớp. |
| BR-006 | Tab chỉ hiển thị thông tin; không có thao tác thêm, sửa, xóa. Người có quyền thao tác và người chỉ có quyền xem thấy cùng một nội dung. |

#### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | Trẻ chưa có lớp enrichment và không có yêu cầu chờ. | Hiển thị “No enrichment programme for this child.” |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| Child record › Enrichment |  |

#### UX / UI

1. Tab Enrichment nằm sau tab Enrolment trên thanh tab của hồ sơ trẻ; tab đang chọn được gạch chân.
2. Nội dung tab là một khối duy nhất: tiêu đề “Enrichment programmes”; bên dưới, dòng phụ “Pending requests first, followed by current and past programmes.” ở bên trái và dòng tóm tắt ở bên phải; sau đó là bảng.
3. Dòng tóm tắt đếm theo bảng: tổng số lớp, số lớp Waiting, số lớp Active, ví dụ “5 programmes · 1 Waiting · 2 active”.
4. Tên Programme in đậm. Dòng Waiting có nền màu nhạt để nổi bật yêu cầu đang chờ.
5. Status hiển thị dạng nhãn (badge): Waiting màu vàng, Active màu xanh lá, Completed và Withdrawn màu xám.
6. Bảng không có nút, không có ô chọn, không có menu thao tác; không bấm vào dòng để mở màn hình khác.
7. Ô không có dữ liệu hiển thị “—”. Ngày hiển thị dạng “01 Jul 2026”; giờ dạng 24 giờ “15:30”.

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Tiêu đề | Display | — | “Enrichment programmes” | — | Dòng phụ “Pending requests first, followed by current and past programmes.” |
| Tóm tắt | Display | — | — | — | “n programmes · n Waiting · n active”. |
| Bảng Enrichment programmes | Bảng | — | — | VAL-001. | Cột Programme, Centre, Day, From, To, Start date, End date, Status; chỉ xem (BR-005; BR-006). |
| Day | Display | — | “—” khi Waiting | — | Thứ trong tuần của buổi học, ví dụ Thursday. |
| From / To | Display | — | “—” khi Waiting | — | Giờ bắt đầu / kết thúc buổi học, ví dụ 15:30 / 16:30. |
| Start date / End date | Display | — | “—” khi chưa có | — | Ngày bắt đầu / kết thúc học lớp; lớp đang học End date “—”. |
| Status | Nhãn | — | — | — | Waiting, Active, Completed, Withdrawn (BR-005). |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-002 | Tab đọc dữ liệu của Learning; không lưu dữ liệu riêng. |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-004 | trẻ học Speech & Drama (Thứ Năm 15:30–16:30) và Swimming từ 01/07/2026; đã học xong Little Coders (12/01–29/06/2026); đã rút Art Explorers; yêu cầu Mandarin Explorers chờ HQ | người dùng mở tab Enrichment | tóm tắt “5 programmes · 1 Waiting · 2 active”; Mandarin Explorers Waiting, các ô lịch và ngày “—”; Speech & Drama, Swimming Active, End date “—”; Little Coders Completed; Art Explorers Withdrawn | FR-004; BR-005; DATA-002 |
| AC-005 | người dùng có quyền thao tác hoặc chỉ có quyền xem | mở tab Enrichment | cùng một nội dung; không có thao tác thêm, sửa, xóa | BR-006 |
| AC-006 | trẻ chưa có lớp enrichment | mở tab Enrichment | hiện “No enrichment programme for this child.” | VAL-001 |

#### Dependencies (Phụ thuộc)

Learning › Enrichment.

### 6.3 BBA-67: US-003 - Tab Attendance

#### User Story

Là người dùng, tôi muốn xem giờ vào, giờ ra và nhiệt độ của trẻ theo từng ngày, để trả lời phụ huynh mà không phải mở màn điểm danh của lớp.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-005 | Tab hiển thị thông tin điểm danh của trẻ (BR-007). |
| FR-006 | Tab chỉ hiển thị; không có thao tác thêm, sửa, xóa (BR-008). |

#### Functional Flow - Main (Luồng chính)

1. Người dùng mở tab Attendance; hệ thống hiển thị bảng điểm danh của trẻ (FR-005).

#### Functional Flow - Alternative (Luồng thay thế)

1. Ngày chưa có giờ ra hoặc chưa đo nhiệt độ: ô thiếu hiển thị “—” (BR-007).

#### Functional Flow - Exception (Luồng ngoại lệ)

1. Trẻ chưa có thông tin điểm danh: hiển thị thông báo rỗng (VAL-002).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-007 | Bảng điểm danh mỗi ngày một dòng: Dữ liệu lấy từ điểm danh (BBA-73) và đo nhiệt độ (BBA-74). |
| BR-008 | Tab không có thao tác thêm, sửa, xóa. |

#### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-002 | Trẻ chưa có thông tin điểm danh. | Hiển thị bảng rỗng theo thiết kế chuẩn. |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| Child record › Attendance | |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Bảng điểm danh | Bảng | — | Mới nhất trước | VAL-002. | Cột Ngày, Giờ vào, Giờ ra, Nhiệt độ; “—” khi thiếu (BR-007; BR-008). |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-003 | Tab đọc dữ liệu điểm danh và nhiệt độ; không lưu dữ liệu riêng. |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-007 | ngày 25/11/2026 trẻ vào 08:03, ra 17:20, đo 36.7 °C lúc đến | người dùng mở tab Attendance | dòng 25/11/2026 hiện giờ vào 08:03, giờ ra 17:20, nhiệt độ 36.7 °C | FR-005; BR-007; DATA-003 |
| AC-008 | ngày 26/11/2026 trẻ vào 08:10, chưa ra, chưa đo nhiệt độ | người dùng mở tab Attendance | giờ ra và nhiệt độ hiện “—” | BR-007 |
| AC-009 | người dùng có quyền xem trẻ | mở tab Attendance | không có thao tác thêm, sửa, xóa | FR-006; BR-008 |
| AC-010 | trẻ chưa có thông tin điểm danh | mở tab Attendance | bảng rỗng | VAL-002 |

#### Dependencies (Phụ thuộc)

Điểm danh đưa / đón (BBA-73); đo nhiệt độ (BBA-74).

### 6.4 BBA-67: US-004 - Tab Finance

#### User Story

Là người dùng, tôi muốn xem thông tin tài chính của trẻ ở một chỗ, để trả lời phụ huynh mà không phải mở từng màn của Fees & Payments.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-007 | Tab hiển thị thông tin tài chính của trẻ theo các khối, chỉ xem (BR-009 đến BR-016; VAL-003). |
| FR-008 | Người dùng có quyền thêm, sửa, xóa Bill to; mỗi thao tác phải qua duyệt (BR-017, BR-018, BR-019). |

#### Functional Flow - Main (Luồng chính)

1. Người dùng mở tab Finance; hệ thống hiển thị các thông tin như: Billing to, Giro Account, Payment Schedule, v…v…  (FR-007).
2. Người dùng có quyền chọn Edit ở khối Billing To, chọn Parent hoặc Company, chọn Save (FR-008).
3. Hệ thống gửi yêu cầu đi duyệt; người duyệt chọn Approve trong My approvals; hệ thống cập nhật Bill to và ghi lịch sử (FR-008; BR-018, BR-019).

#### Functional Flow - Alternative (Luồng thay thế)

1. Trẻ chưa có Bill to: người dùng có quyền thêm Bill to; yêu cầu thêm được gửi đi duyệt (FR-008; BR-017).
2. Người dùng xóa Bill to: yêu cầu xóa được gửi đi duyệt (FR-008; BR-017).
3. Người duyệt chọn Reject: Bill to giữ nguyên như trước (BR-018).
4. Người dùng chọn Cancel hoặc “×”: đóng form, không gửi yêu cầu.

#### Functional Flow - Exception (Luồng ngoại lệ)

1. Người dùng không có quyền: không thấy Edit ở khối Billing To; các khối khác chỉ xem (BR-009).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-009 | Mọi khối trong tab chỉ xem, không có thao tác thêm, sửa, xóa. Ngoại lệ duy nhất là Bill to (BR-017). |
| BR-010 | Billing To: bảng Information / Value, dòng Bill to với giá trị Parent hoặc Company. |
| BR-011 | GIRO and CDA accounts: các ủy quyền trích nợ đã đăng ký. |
| BR-012 | Payment Schedule: các khoản phí dự kiến theo kỳ. |
| BR-013 | Deposit: khoản đặt cọc của trẻ, số tiền đang giữ và số còn lại. |
| BR-014 | Invoices: các hóa đơn đã phát hành cho trẻ và trạng thái thanh toán của từng hóa đơn. |
| BR-015 | Payments / Transactions: các khoản thanh toán đã thực hiện cho hóa đơn của trẻ. |
| BR-016 | Discounts: các giảm giá áp dụng cho trẻ và thời gian hiệu lực. |
| BR-017 | Người dùng có quyền được thêm, sửa, xóa Bill to. |
| BR-018 | Mỗi lần thêm, sửa, xóa Bill to phải qua duyệt. Bill to chỉ thay đổi khi được duyệt; bị từ chối thì giữ nguyên. |
| BR-019 | Mỗi lần thêm, sửa, xóa Bill to ghi changelog. |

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
| Khối Billing To | Section | — | Mở sẵn | — | Bảng Information / Value (BR-010). |
| Edit | Nút | — | Theo quyền | — | Mở form Billing To (BR-017). |
| Bill to | Chọn | Có | Giá trị hiện tại | — | Parent / Company (BR-017). |
| Save / Cancel / × | Nút | — | Trong form | — | Save gửi yêu cầu đi duyệt (BR-018); Cancel và × đóng form, không gửi yêu cầu. |
| Khối GIRO and CDA accounts | Section | — | Thu gọn | — | Chỉ xem (BR-011). |
| Khối Payment Schedule | Section | — | Thu gọn | — | Chỉ xem (BR-012). |
| Khối Deposit | Section | — | Thu gọn | — | Chỉ xem (BR-013). |
| Khối Invoices | Section | — | Thu gọn | — | Chỉ xem (BR-014). |
| Khối Payments / Transactions | Section | — | Thu gọn | — | Chỉ xem (BR-015). |
| Khối Discounts | Section | — | Thu gọn | — | Chỉ xem (BR-016). |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-004 | Các khối đọc dữ liệu của Fees & Payments; tab không lưu dữ liệu riêng, trừ yêu cầu thay đổi Bill to. |
| DATA-005 | Lưu yêu cầu thêm, sửa, xóa Bill to kèm kết quả duyệt; ghi lịch sử theo BR-019. |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-011 | Ethan có Bill to = Parent, 1 tài khoản eGIRO non-CDA, 2 hóa đơn, 1 khoản đặt cọc DEP-001 | người dùng mở tab Finance | 7 khối hiển thị đúng thứ tự; Billing To mở sẵn với Bill to = Parent; các khối khác thu gọn | FR-007; BR-010; DATA-004 |
| AC-012 | khối GIRO and CDA accounts đang thu gọn | người dùng bấm tên khối | khối mở ra, hiện tài khoản DBS với số tài khoản “•••• 1234”, DDA reference DDA-001 | FR-007; BR-011 |
| AC-013 | hóa đơn INV-2026-10 quá hạn | người dùng mở khối Invoices | dòng INV-2026-10 có Status Overdue, số tiền SGD 180.00; không có thao tác trên dòng | BR-009; BR-014 |
| AC-014 | người dùng có quyền xem tab | mở các khối GIRO and CDA accounts, Payment Schedule, Deposit, Invoices, Payments / Transactions, Discounts | không có nút thêm, sửa, xóa ở các khối này | BR-009; BR-012; BR-013; BR-015; BR-016 |
| AC-015 | Bill to = Parent | người dùng có quyền chọn Edit, chọn Company, Save | yêu cầu được gửi đi duyệt; Bill to vẫn là Parent cho tới khi được duyệt | FR-008; BR-017; BR-018 |
| AC-016 | yêu cầu đổi Bill to sang Company đang chờ duyệt | người duyệt chọn Approve | Bill to = Company; lịch sử có giá trị cũ, giá trị mới, người thực hiện, người duyệt, thời điểm | BR-018; BR-019; DATA-005 |
| AC-017 | yêu cầu xóa Bill to đang chờ duyệt | người duyệt chọn Reject | Bill to giữ nguyên; lịch sử có kết quả Reject | BR-018; BR-019 |
| AC-018 | người dùng không có quyền sửa Bill to | mở tab Finance | không có nút Edit ở khối Billing To | BR-009 |
| AC-019 | vai trò không có quyền Fees & Payments | mở hồ sơ trẻ | không có tab Finance | VAL-003 |

#### Dependencies (Phụ thuộc)

Fees & Payments (GIRO / CDA, lịch thanh toán, đặt cọc, hóa đơn, giao dịch, giảm giá); approval route (BBA-53); My approvals (BBA-52).

### 6.5 BBA-67: US-005 - Tab Communication

#### User Story

Là người dùng, tôi muốn xem các cuộc trao đổi với phụ huynh của trẻ và nhắn tin ngay trên hồ sơ, để không bỏ sót tin phụ huynh đang chờ.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-009 | Tab hiển thị các cuộc chat có phụ huynh của trẻ, giống phụ huynh thấy trong app (BR-020, BR-021). |
| FR-010 | Người dùng có quyền bắt đầu tin nhắn và trả lời (BR-022). |

#### Functional Flow - Main (Luồng chính)

1. Người dùng mở tab Communication; hệ thống hiển thị danh sách cuộc chat (FR-009).
2. Người dùng mở một cuộc chat, nhập trả lời, chọn Send (FR-010).

#### Functional Flow - Alternative (Luồng thay thế)

1. Người dùng chọn Start a message để mở cuộc chat mới (FR-010).
2. Người dùng chọn Hide conversation để thu gọn cuộc chat (FR-009).

#### Functional Flow - Exception (Luồng ngoại lệ)

1. Thread lớp cũ: chỉ đọc, không có ô trả lời (BR-021).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-020 | Mỗi cuộc chat hiện tên, loại (Class, Group, Private), người tham gia, ngày bắt đầu, tin gần nhất; tin cuối của phụ huynh chưa được trả lời hiện “Waiting on a reply · n days”. |
| BR-021 | Người dùng chỉ thấy cuộc chat theo quyền của Communication; Teacher không thấy Private chat Centre Director – phụ huynh. Thread lớp cũ chỉ đọc. |
| BR-022 | Gửi tin, bắt đầu cuộc chat theo quy tắc của Communication. |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| Child record › Communication | Prototype: Records › Child › Communication |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Start a message | Nút | — | Theo quyền | — | FR-010. |
| Danh sách cuộc chat | Danh sách | — | — | — | BR-020. |
| Reply / Send | Ô nhập + nút | — | Ẩn ở thread chỉ đọc | — | BR-021; BR-022. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-006 | Tin gửi từ tab lưu ở Communication như tin gửi từ màn Communication. |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-020 | tin cuối của Mr Wong trong class thread Bumblebees chưa được trả lời 67 ngày | người dùng mở tab Communication | cuộc chat hiện loại Class, người tham gia, “Waiting on a reply · 67 days” | FR-009; BR-020 |
| AC-021 | người dùng có quyền | nhập trả lời, chọn Send | tin hiện trong cuộc chat | FR-010; BR-022; DATA-006 |
| AC-022 | Teacher của lớp | mở tab Communication | không thấy Private chat Centre Director – phụ huynh; thread lớp cũ không có ô trả lời | BR-021 |

#### Dependencies (Phụ thuộc)

Communication.

## 7. Phụ lục

### Phụ lục A. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRD này |
|---|---|
| Module sở hữu | Module lưu dữ liệu và quy tắc nghiệp vụ của thao tác; tab chỉ hiển thị hoặc mở thao tác. |
| Trường được bảo vệ | Trường hiển thị đầy đủ, che hoặc ẩn theo quyền; xem đầy đủ được ghi History. |

### Phụ lục B. Danh mục

| Danh mục | Mô tả | Phụ thuộc vào |
|---|---|---|
| Thứ tự tab | Overview, Enrolment, Enrichment, Guardians, Attendance, Finance, Health, Communication, Documents, History. | BBA-66 FR-003. |
