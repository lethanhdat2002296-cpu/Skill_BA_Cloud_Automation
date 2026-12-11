# Functional Requirements Specification — Portfolio Layouts – CRUD

**Dự án:** Busy Bees Asia SMS · **Module:** SMS — Learning › Learning setup · **Tính năng:** BBA-116 Portfolio layouts – CRUD  
**Mã tài liệu:** FRS-3.4.4.04_Portfolio_Layouts · **Sprint:** 5 · **Phiên bản:** 0.6 · **Trạng thái:** BẢN NHÁP CHỜ XÁC NHẬN · **Ngày:** 11/12/2026  
**Người soạn:** Business Analysis · **Người rà soát:** HaiNguyen · **Người duyệt:** BBA

## 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 01/12/2026 | Business Analysis | Khởi tạo |  |
| 0.6 | 11/12/2026 | Business Analysis | Đổi sang Layout Template theo Brand: thêm, xóa, sửa template; gán lớp sử dụng template; bỏ duyệt và cấu hình theo Brand; thêm Template guide. |  |

**Mức sẵn sàng:** Đã đặc tả User Story, FR, quy tắc, kiểm tra, dữ liệu, tiêu chí nghiệm thu.

## 2. Mục đích và bối cảnh

HQ Admin và HQ Curriculum quản lý Layout Template của portfolio theo Brand. Mỗi template gồm tên và một file thiết kế theo Template guide (Phụ lục C). HQ chọn các lớp của Brand sử dụng từng template; portfolio của trẻ trong lớp dùng template của lớp. Mọi thao tác thêm, sửa, xóa đều được lưu log.

## 3. Phạm vi và ranh giới phase

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Danh sách Layout Template theo Brand, bộ lọc Brand; thêm, xóa template; xem, sửa tên và file template; thêm, xóa lớp sử dụng template; log mọi thao tác; Template guide cho file template. | Thiết kế template trên hệ thống; nhập template ban đầu (bên triển khai thực hiện); làm portfolio của trẻ (thêm, xóa Work Sample, xuất PDF) trên màn Portfolios; checklist template (BBA-114); thang chấm (BBA-115); lịch phát hành (BBA-117). |

## 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| HQ Admin, HQ Curriculum | Brand được phân quyền. | Thêm, sửa, xóa Layout Template; thêm, xóa lớp sử dụng template; xem log. |
| Centre Director, giáo viên | Centre hoặc lớp phụ trách. | Làm portfolio của trẻ theo template của lớp; không sửa template và không gán lớp. |

## 5. Tổng quan tính năng và phân rã chức năng

| Module | Tính năng | Mô tả | User Story |
|---|---|---|---|
| Learning setup | Danh sách Layout Template theo Brand | Xem, lọc theo Brand; thêm, xóa template. | BBA-116: US-001 |
| Learning setup | Chi tiết Layout Template | Xem, sửa tên và file template; xem log. | BBA-116: US-002 |
| Learning setup | Lớp sử dụng template | Thêm, xóa lớp sử dụng template. | BBA-116: US-003 |

## 6. Yêu cầu chức năng theo User Story

### 6.1 BBA-116: US-001 - Danh sách Layout Template theo Brand

#### User Story

Là HQ Curriculum, tôi muốn xem danh sách Layout Template theo Brand, thêm template mới và xóa template không dùng nữa.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Hệ thống hiển thị danh sách Layout Template: Brand, tên template, số lớp sử dụng, Thao tác. |
| FR-002 | Hệ thống cho phép lọc danh sách theo Brand. |
| FR-003 | Hệ thống cho phép thêm Layout Template. |
| FR-004 | Hệ thống cho phép xóa Layout Template. |
| FR-005 | Khi HQ chọn một template, hệ thống mở chi tiết template đó (US-002). |

#### Functional Flow - Main (Luồng chính)

1. HQ mở Learning › Setup › Portfolio layouts; hệ thống hiển thị danh sách template (FR-001; BR-001).
2. HQ chọn Add template, chọn Brand, nhập tên template, đính kèm file rồi Lưu (FR-003; BR-002; BR-003; VAL-001; VAL-002).
3. Template xuất hiện trong danh sách; hệ thống ghi log (FR-001; BR-005).

#### Functional Flow - Alternative (Luồng thay thế)

1. HQ chọn Brand ở bộ lọc; danh sách chỉ còn template của Brand đó (FR-002).
2. HQ xóa một template và xác nhận; template không còn trong danh sách, hệ thống ghi log (FR-004; BR-004; BR-005).

#### Functional Flow - Exception (Luồng ngoại lệ)

1. Thiếu Brand, tên hoặc file; file không đúng Template guide: hệ thống chặn lưu (VAL-001; VAL-002).
2. Xóa template đang có lớp sử dụng: hệ thống chặn xóa (BR-004; VAL-003).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-001 | Quyền: HQ Admin và HQ Curriculum quản lý Layout Template của Brand được phân quyền. Centre Director và giáo viên không sửa được template. |
| BR-002 | Số lượng: mỗi template đính kèm đúng một file. Một Brand có bao nhiêu template cũng được. |
| BR-003 | File template: là file PDF theo Template guide (Phụ lục C). Template ban đầu do bên triển khai nhập sẵn; HQ dùng chức năng thêm cho các template về sau. |
| BR-004 | Xóa: hỏi xác nhận trước khi xóa. Template còn lớp sử dụng thì không xóa được; HQ phải bỏ hết lớp ở US-003 trước. |
| BR-005 | Log: mọi thao tác thêm, sửa, xóa template và thêm, xóa lớp đều được ghi kèm người thực hiện và thời điểm. |

#### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | Lưu template thiếu Brand, tên template hoặc file. | Hệ thống chặn lưu và đánh dấu trường cần bổ sung. |
| VAL-002 | File không phải PDF hoặc không đúng Template guide (khổ trang, số trang). | Hệ thống chặn lưu và báo file không đúng Template guide. |
| VAL-003 | Xóa template còn lớp sử dụng. | Hệ thống chặn xóa và báo template đang được lớp sử dụng. |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-116: UI-US-001 - Danh sách Layout Template theo Brand | https://bba-sms-crm.lovable.app/learning/setup?tab=layouts |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Brand (bộ lọc) | Chọn | Không | Tất cả | FR-002 | Lọc danh sách theo Brand. |
| Bảng template | Bảng | — | — | FR-001;FR-005 | Cột Brand, Template name, Classes, Actions (Delete). Chọn tên để mở chi tiết. |
| Add template | Thao tác | — | — | FR-003 | Mở biểu mẫu thêm template. |
| Brand | Chọn | Có | — | FR-003;BR-001;VAL-001 | Brand trong phạm vi được phân quyền. |
| Template name | Nhập | Có | — | FR-003;VAL-001 | Tên template. |
| File | Đính kèm | Có | — | FR-003;BR-002;BR-003;VAL-001;VAL-002 | Một file PDF theo Template guide. |
| Delete | Thao tác | — | — | FR-004;BR-004;VAL-003 | Hỏi xác nhận rồi xóa. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-001 | Lưu Layout Template: Brand, tên template, file, người tạo, thời điểm tạo. |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-001 | Small Wonder có 3 template: Milestone book, Term journal, Bilingual double page; Agape có 1 template | HQ lọc Brand = Small Wonder | Bảng có 3 dòng của Small Wonder, mỗi dòng có tên và số lớp sử dụng | FR-001;FR-002;DATA-001 |
| AC-002 | — | HQ thêm template Monthly journal cho Small Wonder, đính kèm 1 file PDF đúng Template guide, Lưu | Small Wonder có 4 template; log ghi người thêm và thời điểm | FR-003;BR-002;BR-005 |
| AC-003 | — | HQ lưu template chưa đính kèm file | Hệ thống chặn lưu và đánh dấu trường File | VAL-001 |
| AC-004 | — | HQ đính kèm file DOCX, hoặc file PDF khổ A5 | Hệ thống chặn lưu và báo file không đúng Template guide | BR-003;VAL-002 |
| AC-005 | Monthly journal chưa có lớp sử dụng | HQ xóa Monthly journal và xác nhận | Monthly journal không còn trong danh sách; log ghi thao tác xóa | FR-004;BR-004;BR-005 |
| AC-006 | Milestone book đang được lớp Sunbeams sử dụng | HQ xóa Milestone book | Hệ thống chặn xóa và báo template đang được lớp sử dụng | BR-004;VAL-003 |
| AC-007 | Centre Director mở Portfolio layouts | CD tìm thao tác thêm hoặc xóa template | Màn hình không hiển thị các thao tác này | BR-001 |

#### Dependencies (Phụ thuộc)

Brand (Administration › Organisation); Template guide (Phụ lục C).

### 6.2 BBA-116: US-002 - Chi tiết Layout Template

#### User Story

Là HQ Curriculum, tôi muốn xem và sửa tên, file của một Layout Template và biết ai đã thay đổi vào lúc nào.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-006 | Hệ thống hiển thị chi tiết template: Brand, tên template, file và bản xem trước. |
| FR-007 | Hệ thống cho phép sửa tên template và thay file template. |
| FR-008 | Hệ thống hiển thị log của template: thao tác, người thực hiện, thời điểm. |

#### Functional Flow - Main (Luồng chính)

Điều kiện: HQ đã chọn một template trong danh sách (US-001).

1. Hệ thống hiển thị chi tiết template và bản xem trước (FR-006; BR-007).
2. HQ sửa tên hoặc thay file rồi Lưu (FR-007; BR-006; VAL-001; VAL-002).
3. Hệ thống lưu và ghi log (FR-008; BR-005).

#### Functional Flow - Alternative (Luồng thay thế)

1. HQ mở tab History để xem log của template, mới nhất trước (FR-008; BR-005).

#### Functional Flow - Exception (Luồng ngoại lệ)

1. Xóa trống tên hoặc file thay thế không đúng Template guide: hệ thống chặn lưu (VAL-001; VAL-002).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-006 | Sửa: chỉ sửa tên và file template. Brand của template không đổi được. |
| BR-007 | Xem trước: bản xem trước đổ dữ liệu minh họa vào các khung theo Template guide, ví dụ khung tên trẻ hiển thị “Ethan Lim”. |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-116: UI-US-002 - Chi tiết Layout Template | https://bba-sms-crm.lovable.app/learning/setup?tab=layouts |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Brand | Hiển thị | — | — | FR-006;BR-006 | Không đổi được. |
| Template name | Nhập | Có | Tên hiện tại | FR-007;VAL-001 | Sửa được. |
| File | Đính kèm | Có | File hiện tại | FR-007;VAL-002 | Thay bằng file PDF khác theo Template guide. |
| Preview | Hiển thị | — | — | FR-006;BR-007 | Bản xem trước với dữ liệu minh họa. |
| Save | Thao tác | — | — | FR-007 | Lưu thay đổi. |
| History | Tab | — | Mới nhất trước | FR-008;BR-005 | Thao tác, người thực hiện, thời điểm. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-002 | Lưu log: template, thao tác (thêm, sửa tên, thay file, xóa, thêm lớp, bỏ lớp), người thực hiện, thời điểm. |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-008 | — | HQ mở chi tiết Milestone book | Màn hình hiển thị Brand Small Wonder, tên, file và bản xem trước có tên “Ethan Lim” ở khung tên trẻ | FR-005;FR-006;BR-007 |
| AC-009 | — | HQ đổi tên Milestone book thành Milestone book 2027 và thay file mới, Lưu | Danh sách hiển thị tên mới; bản xem trước dùng file mới | FR-007;BR-006 |
| AC-010 | Priya thêm Milestone book lúc 10:00 và Minh thay file lúc 11:00 ngày 11/12/2026 | HQ mở tab History | Log lần lượt hiển thị Thay file (Minh, 11:00) và Thêm (Priya, 10:00) | FR-008;BR-005;DATA-002 |

#### Dependencies (Phụ thuộc)

US-001; Template guide (Phụ lục C).

### 6.3 BBA-116: US-003 - Lớp sử dụng template

#### User Story

Là HQ Curriculum, tôi muốn chọn các lớp sử dụng một Layout Template, để portfolio của trẻ trong lớp dùng đúng template.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-009 | Hệ thống hiển thị danh sách lớp đang sử dụng template. |
| FR-010 | Hệ thống cho phép thêm, xóa lớp sử dụng template. |
| FR-011 | Mọi thao tác thêm, xóa lớp đều được ghi log. |

#### Functional Flow - Main (Luồng chính)

Điều kiện: HQ đang ở chi tiết của một template (US-002).

1. HQ mở tab Classes; hệ thống hiển thị các lớp đang sử dụng template (FR-009).
2. HQ chọn Add class, chọn một hoặc nhiều lớp rồi Lưu (FR-010; BR-008; BR-009; VAL-004).
3. Hệ thống lưu và ghi log (FR-011; BR-005).

#### Functional Flow - Alternative (Luồng thay thế)

1. HQ bỏ một lớp khỏi template và xác nhận; lớp đó được chọn lại ở template khác cùng Brand (FR-010; FR-011; BR-008).

#### Functional Flow - Exception (Luồng ngoại lệ)

1. Lưu khi chưa chọn lớp nào: hệ thống chặn lưu (VAL-004).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-008 | Chọn lớp: danh sách chọn chỉ có lớp thuộc Brand của template và chưa được chọn ở template khác cùng Brand. Mỗi lớp dùng tối đa một template. |
| BR-009 | Áp dụng: portfolio của trẻ trong lớp dùng template của lớp. Giáo viên không chọn template trên màn Portfolios. |

#### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-004 | HQ chọn Lưu khi chưa chọn lớp nào. | Hệ thống chặn lưu và báo cần chọn ít nhất một lớp. |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-116: UI-US-003 - Lớp sử dụng template | https://bba-sms-crm.lovable.app/learning/setup?tab=layouts |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Bảng lớp | Bảng | — | — | FR-009 | Cột Class, Level, Centre, Actions (Remove). |
| Add class | Thao tác | — | — | FR-010 | Mở danh sách chọn lớp. |
| Class | Chọn nhiều | Có (ít nhất 1) | — | FR-010;BR-008;VAL-004 | Chỉ liệt kê lớp thuộc Brand và chưa dùng template khác cùng Brand. |
| Remove | Thao tác | — | — | FR-010;FR-011 | Hỏi xác nhận rồi bỏ lớp. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-003 | Lưu lớp sử dụng template: template, lớp, người thêm, thời điểm thêm. |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-011 | Small Wonder có lớp Sunbeams, Bumblebees, Meadow; Sunbeams đã dùng Term journal | HQ chọn Add class ở Milestone book | Danh sách chọn có Bumblebees, Meadow; không có Sunbeams và không có lớp của Brand khác | BR-008 |
| AC-012 | Như AC-011 | HQ chọn Bumblebees, Meadow và Lưu | Tab Classes của Milestone book có 2 lớp; log ghi người thêm và thời điểm | FR-009;FR-010;FR-011;DATA-003 |
| AC-013 | — | HQ chọn Add class rồi Lưu mà không chọn lớp nào | Hệ thống chặn lưu và báo cần chọn ít nhất một lớp | VAL-004 |
| AC-014 | Meadow dùng Milestone book | HQ bỏ Meadow khỏi Milestone book và xác nhận | Meadow không còn trong tab Classes; Meadow xuất hiện trong danh sách chọn lớp của Term journal | FR-010;BR-008 |
| AC-015 | Bumblebees dùng Milestone book | Giáo viên lớp Bumblebees mở portfolio của trẻ | Portfolio dùng Milestone book; màn hình không cho chọn template khác | BR-009 |

#### Dependencies (Phụ thuộc)

US-002; lớp học (Administration › Organisation); màn Portfolios.

## 7. Phụ lục

### Phụ lục A. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRS này |
|---|---|
| Layout Template | Mẫu trình bày portfolio của một Brand, gồm tên và một file PDF theo Template guide. |
| Template guide | Bản quy định khổ trang, thứ tự trang và vị trí các khung dữ liệu mà file template phải tuân theo. |
| Work Sample | Cặp hai trang Activity Description và Child's Comment; giáo viên thêm, xóa trên màn Portfolios. |

### Phụ lục B. Điểm cần xác nhận

| # | Nội dung |
|---|---|
| 1 | Lớp chưa được gán template nào thì portfolio của lớp dùng gì: chặn khởi tạo portfolio hay dùng một template mặc định của Brand. |
| 2 | Thay file template, bỏ lớp hoặc chuyển lớp sang template khác khi lớp đã có portfolio trong kỳ: portfolio đã tạo giữ template cũ hay đổi theo. |
| 3 | Lớp thay đổi theo năm học: việc gán lớp có tính theo năm học không, hay HQ gán lại lớp mới mỗi năm. |
| 4 | Tài liệu bỏ bước duyệt và publish template theo mô tả mới; cần xác nhận không còn yêu cầu duyệt. |

### Phụ lục C. Template guide (tóm tắt)

Chi tiết khung và kích thước ở file Template_guide_BBA-116.pdf.

| Trang | Loại trang | Lặp lại | Dữ liệu hệ thống đổ vào |
|---|---|---|---|
| 1 | Cover | Không | Ảnh trẻ, họ tên, lớp và Level, Centre, kỳ và năm học |
| 2 | About Me | Không | Họ tên, tuổi, năm, Level, Centre, chiều cao, cân nặng |
| 3 | Work Sample · Activity Description | Có | Ngày, giáo viên, tên hoạt động, objectives, mô tả hoạt động, ảnh |
| 4 | Work Sample · Child's Comment | Có | Lời của trẻ, nhận xét giáo viên, hướng học tiếp |
| 5 | Summary Report | Không | Nội dung tổng kết từ báo cáo tiến bộ |
| 6 | Developmental Checklist | Không | Domain, objective, mức chấm (Display text theo BBA-115) |
| 7 | Back cover | Không | Không có dữ liệu, chỉ nền thiết kế |
