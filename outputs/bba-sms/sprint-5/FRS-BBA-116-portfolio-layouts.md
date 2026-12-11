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

HQ Admin và HQ Curriculum quản lý Layout Template của portfolio theo Brand. Mỗi template gồm tên và một file thiết kế, người làm template tham khảo Template guide (file Template_guide_BBA-116.pdf). HQ chọn các lớp của Brand sử dụng từng template; portfolio của trẻ trong lớp dùng template của lớp. Mọi thao tác thêm, sửa, xóa đều được lưu log.

## 3. Phạm vi và ranh giới phase

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Danh sách Layout Template theo Brand, bộ lọc Brand; thêm, xóa template; xem, sửa tên và file template; thêm, xóa lớp sử dụng template; log mọi thao tác; Template guide cho file template. | Thiết kế template trên hệ thống; nhập template ban đầu (bên triển khai thực hiện); làm và hủy portfolio của trẻ (thêm, xóa Work Sample, xuất PDF) trên màn Portfolios; checklist template (BBA-114); thang chấm (BBA-115); lịch phát hành (BBA-117). |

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
| FR-001 | Hệ thống hiển thị danh sách Layout Template: Brand, tên template, số lớp sử dụng |
| FR-002 | Hệ thống cho phép lọc danh sách theo Brand. |
| FR-003 | Hệ thống cho phép thêm, xóa, view Layout Template. |

#### Functional Flow - Main (Luồng chính)

1. HQ mở Learning › Setup › Portfolio layouts; hệ thống hiển thị danh sách template (FR-001; BR-001).
2. HQ chọn Add template, chọn Brand, nhập tên template, đính kèm file rồi Lưu (FR-003; BR-002; BR-003; VAL-001; VAL-002).
3. Template xuất hiện trong danh sách; hệ thống ghi log (FR-001; BR-005).

#### Functional Flow - Alternative (Luồng thay thế)

1. HQ chọn Brand ở bộ lọc; danh sách chỉ còn template của Brand đó (FR-002).
2. HQ chọn tên template để xem chi tiết (FR-003; US-002).
3. HQ xóa một template chưa có lớp sử dụng và xác nhận; template không còn trong danh sách, các lớp đã khai báo trong template trở về chưa có template, hệ thống ghi log (FR-003; BR-004; BR-005).

#### Functional Flow - Exception (Luồng ngoại lệ)

1. Thiếu Brand, tên hoặc file; file không phải PDF hay Word: hệ thống chặn lưu (VAL-001; VAL-002).
2. Xóa template đang có lớp sử dụng: hệ thống chặn xóa (BR-004; VAL-003).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-001 | Quyền: HQ Admin và HQ Curriculum quản lý Layout Template của Brand được phân quyền. Centre Director và giáo viên không sửa được template. |
| BR-002 | Số lượng: mỗi template đính kèm đúng một file. Một Brand có bao nhiêu template cũng được. |
| BR-003 | File template: file PDF hoặc Word. Người làm template tham khảo Template guide (file Template_guide_BBA-116.pdf); hệ thống không bắt buộc file theo đúng toàn bộ guide. Template ban đầu do bên triển khai nhập sẵn; HQ dùng chức năng thêm cho các template về sau. |
| BR-004 | Xóa template: lớp đang sử dụng template là lớp đã có portfolio của trẻ làm theo template đó. Template có lớp đang sử dụng thì không xóa được. Template xóa được khi chưa khai báo lớp nào, hoặc các lớp đã khai báo chưa có portfolio. Lớp có portfolio đã submit thì phải hủy portfolio đó trước, sau đó mới xóa được template. Hệ thống hỏi xác nhận trước khi xóa. |
| BR-005 | Log: mọi thao tác thêm, sửa, xóa template và thêm, xóa lớp đều được ghi kèm người thực hiện và thời điểm. |

#### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | Lưu template thiếu Brand, tên template hoặc file. | Hệ thống chặn lưu và đánh dấu trường cần bổ sung. |
| VAL-002 | File đính kèm không phải PDF hoặc Word. | Hệ thống chặn lưu và báo chỉ nhận file PDF hoặc Word. |
| VAL-003 | Xóa template đang có lớp sử dụng. | Hệ thống chặn xóa và báo template đang được lớp sử dụng. |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-116: UI-US-001 - Danh sách Layout Template theo Brand | https://bba-sms-crm.lovable.app/learning/setup?tab=layouts |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Brand (bộ lọc) | Chọn | Không | Tất cả | FR-002 | Lọc danh sách theo Brand. |
| Bảng template | Bảng | — | — | FR-001;FR-003 | Cột Brand, Template name, Classes, Actions (Delete). Chọn tên để xem chi tiết. |
| Add template | Thao tác | — | — | FR-003 | Mở biểu mẫu thêm template. |
| Brand | Chọn | Có | — | FR-003;BR-001;VAL-001 | Brand trong phạm vi được phân quyền. |
| Template name | Nhập | Có | — | FR-003;VAL-001 | Tên template. |
| File | Đính kèm | Có | — | FR-003;BR-002;BR-003;VAL-001;VAL-002 | Một file PDF hoặc Word. |
| Delete | Thao tác | — | — | FR-003;BR-004;VAL-003 | Hỏi xác nhận rồi xóa. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-001 | Lưu Layout Template: Brand, tên template, file, người tạo, thời điểm tạo. |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-001 | Small Wonder có 3 template: Milestone book, Term journal, Bilingual double page; Agape có 1 template | HQ lọc Brand = Small Wonder | Bảng có 3 dòng của Small Wonder, mỗi dòng có tên và số lớp sử dụng | FR-001;FR-002;DATA-001 |
| AC-002 | — | HQ thêm template Monthly journal cho Small Wonder, đính kèm 1 file Word, Lưu | Small Wonder có 4 template; log ghi người thêm và thời điểm | FR-003;BR-002;BR-003;BR-005 |
| AC-003 | — | HQ lưu template chưa đính kèm file | Hệ thống chặn lưu và đánh dấu trường File | VAL-001 |
| AC-004 | — | HQ đính kèm file ảnh JPG | Hệ thống chặn lưu và báo chỉ nhận file PDF hoặc Word | BR-003;VAL-002 |
| AC-005 | Monthly journal chưa khai báo lớp nào | HQ xóa Monthly journal và xác nhận | Monthly journal không còn trong danh sách; log ghi thao tác xóa | FR-003;BR-004;BR-005 |
| AC-006 | Term journal đã khai báo lớp Meadow; Meadow chưa có portfolio | HQ xóa Term journal và xác nhận | Term journal bị xóa; Meadow trở về chưa có template | FR-003;BR-004 |
| AC-007 | Milestone book được lớp Sunbeams sử dụng; Sunbeams có portfolio đã submit | HQ xóa Milestone book | Hệ thống chặn xóa và báo template đang được lớp sử dụng | BR-004;VAL-003 |
| AC-008 | Như AC-007; portfolio của Sunbeams đã được hủy | HQ xóa Milestone book và xác nhận | Milestone book bị xóa; log ghi thao tác xóa | FR-003;BR-004;BR-005 |
| AC-009 | Centre Director mở Portfolio layouts | CD tìm thao tác thêm hoặc xóa template | Màn hình không hiển thị các thao tác này | BR-001 |

#### Dependencies (Phụ thuộc)

Brand (Administration › Organisation); Template guide (file Template_guide_BBA-116.pdf); màn Portfolios (hủy portfolio).

### 6.2 BBA-116: US-002 - Chi tiết Layout Template

#### User Story

Là HQ Curriculum, tôi muốn xem và sửa tên, file của một Layout Template và biết ai đã thay đổi vào lúc nào.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-004 | Hệ thống hiển thị thông tin chi tiết template |
| FR-005 | Hệ thống cho phép sửa tên template và thay file template. |
| FR-006 | Hệ thống hiển thị log của template: thao tác, người thực hiện, thời điểm. |

#### Functional Flow - Main (Luồng chính)

Điều kiện: HQ đã chọn một template trong danh sách (US-001).

1. Hệ thống hiển thị chi tiết template: Brand, tên template, file (FR-004).
2. HQ sửa tên hoặc thay file rồi Lưu (FR-005; BR-006; VAL-001; VAL-002).
3. Hệ thống lưu và ghi log (FR-006; BR-005).

#### Functional Flow - Alternative (Luồng thay thế)

1. HQ mở tab History để xem log của template, mới nhất trước (FR-006; BR-005).

#### Functional Flow - Exception (Luồng ngoại lệ)

1. Xóa trống tên, hoặc file thay thế không phải PDF hay Word: hệ thống chặn lưu (VAL-001; VAL-002).
2. Thay file của template đang có lớp sử dụng: hệ thống chặn lưu (BR-006; VAL-004).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-006 | Sửa template: tên sửa được bất cứ lúc nào; Brand không đổi được. Thay file theo cùng điều kiện như xóa template (BR-004): template có lớp đang sử dụng thì không thay được file; lớp có portfolio đã submit thì phải hủy portfolio đó trước. |

#### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-004 | Thay file của template đang có lớp sử dụng. | Hệ thống chặn lưu và báo template đang được lớp sử dụng. |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-116: UI-US-002 - Chi tiết Layout Template | https://bba-sms-crm.lovable.app/learning/setup?tab=layouts |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Brand | Hiển thị | — | — | FR-004;BR-006 | Không đổi được. |
| Template name | Nhập | Có | Tên hiện tại | FR-005;VAL-001 | Sửa được. |
| File | Đính kèm | Có | File hiện tại | FR-005;BR-006;VAL-002;VAL-004 | Thay bằng file PDF hoặc Word khác khi template chưa có lớp sử dụng. |
| Save | Thao tác | — | — | FR-005 | Lưu thay đổi. |
| History | Tab | — | Mới nhất trước | FR-006;BR-005 | Thao tác, người thực hiện, thời điểm. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-002 | Lưu log: template, thao tác (thêm, sửa tên, thay file, xóa, thêm lớp, bỏ lớp), người thực hiện, thời điểm. |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-010 | — | HQ mở chi tiết Milestone book | Màn hình hiển thị Brand Small Wonder, tên template và file | FR-003;FR-004 |
| AC-011 | Bilingual double page chưa có lớp sử dụng | HQ đổi tên thành Bilingual 2027 và thay file mới, Lưu | Danh sách hiển thị tên mới; chi tiết hiển thị file mới | FR-005;BR-006 |
| AC-012 | Milestone book được lớp Sunbeams sử dụng | HQ thay file của Milestone book | Hệ thống chặn lưu và báo template đang được lớp sử dụng | BR-006;VAL-004 |
| AC-013 | Như AC-012 | HQ chỉ đổi tên Milestone book và Lưu | Tên mới được lưu | FR-005;BR-006 |
| AC-014 | Priya thêm Milestone book lúc 10:00 và Minh đổi tên lúc 11:00 ngày 11/12/2026 | HQ mở tab History | Log lần lượt hiển thị Sửa tên (Minh, 11:00) và Thêm (Priya, 10:00) | FR-006;BR-005;DATA-002 |

#### Dependencies (Phụ thuộc)

US-001; Template guide (file Template_guide_BBA-116.pdf).

### 6.3 BBA-116: US-003 - Lớp sử dụng template

#### User Story

Là HQ Curriculum, tôi muốn chọn các lớp sử dụng một Layout Template, để portfolio của trẻ trong lớp dùng đúng template.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-007 | Hệ thống hiển thị danh sách lớp đang sử dụng template. |
| FR-008 | Hệ thống cho phép thêm, xóa lớp sử dụng template. |
| FR-009 | Mọi thao tác thêm, xóa lớp đều được ghi log. |

#### Functional Flow - Main (Luồng chính)

Điều kiện: HQ đang ở chi tiết của một template (US-002).

1. HQ mở tab Classes; hệ thống hiển thị các lớp đã khai báo trong template (FR-007).
2. HQ chọn Add class, chọn một hoặc nhiều lớp rồi Lưu (FR-008; BR-007; BR-008; VAL-005).
3. Hệ thống lưu và ghi log (FR-009; BR-005).

#### Functional Flow - Alternative (Luồng thay thế)

1. HQ bỏ một lớp chưa có portfolio khỏi template và xác nhận; lớp đó được chọn lại ở template khác cùng Brand (FR-008; FR-009; BR-007; BR-009).

#### Functional Flow - Exception (Luồng ngoại lệ)

1. Lưu khi chưa chọn lớp nào: hệ thống chặn lưu (VAL-005).
2. Bỏ lớp đang sử dụng template: hệ thống chặn (BR-009; VAL-006).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-007 | Chọn lớp: danh sách chọn chỉ có lớp thuộc Brand của template và chưa được chọn ở template khác cùng Brand. Mỗi lớp dùng tối đa một template. |
| BR-008 | Áp dụng: portfolio của trẻ trong lớp dùng template của lớp. Giáo viên không chọn template trên màn Portfolios. |
| BR-009 | Bỏ lớp: theo cùng điều kiện như xóa template (BR-004). Lớp đã có portfolio làm theo template thì không bỏ được; lớp có portfolio đã submit thì phải hủy portfolio đó trước. Hệ thống hỏi xác nhận trước khi bỏ lớp. |

#### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-005 | HQ chọn Lưu khi chưa chọn lớp nào. | Hệ thống chặn lưu và báo cần chọn ít nhất một lớp. |
| VAL-006 | Bỏ lớp đã có portfolio làm theo template. | Hệ thống chặn và báo lớp đang sử dụng template. |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-116: UI-US-003 - Lớp sử dụng template | https://bba-sms-crm.lovable.app/learning/setup?tab=layouts |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Bảng lớp | Bảng | — | — | FR-007 | Cột Class, Level, Centre, Actions (Remove). |
| Add class | Thao tác | — | — | FR-008 | Mở danh sách chọn lớp. |
| Class | Chọn nhiều | Có (ít nhất 1) | — | FR-008;BR-007;VAL-005 | Chỉ liệt kê lớp thuộc Brand và chưa dùng template khác cùng Brand. |
| Remove | Thao tác | — | — | FR-008;FR-009;BR-009;VAL-006 | Hỏi xác nhận rồi bỏ lớp. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-003 | Lưu lớp sử dụng template: template, lớp, người thêm, thời điểm thêm. |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-015 | Small Wonder có lớp Sunbeams, Bumblebees, Meadow; Sunbeams đã dùng Term journal | HQ chọn Add class ở Milestone book | Danh sách chọn có Bumblebees, Meadow; không có Sunbeams và không có lớp của Brand khác | BR-007 |
| AC-016 | Như AC-015 | HQ chọn Bumblebees, Meadow và Lưu | Tab Classes của Milestone book có 2 lớp; log ghi người thêm và thời điểm | FR-007;FR-008;FR-009;DATA-003 |
| AC-017 | — | HQ chọn Add class rồi Lưu mà không chọn lớp nào | Hệ thống chặn lưu và báo cần chọn ít nhất một lớp | VAL-005 |
| AC-018 | Meadow dùng Milestone book, chưa có portfolio | HQ bỏ Meadow khỏi Milestone book và xác nhận | Meadow không còn trong tab Classes; Meadow xuất hiện trong danh sách chọn lớp của Term journal | FR-008;BR-007;BR-009 |
| AC-019 | Bumblebees dùng Milestone book và có portfolio đã submit | HQ bỏ Bumblebees khỏi Milestone book | Hệ thống chặn và báo lớp đang sử dụng template | BR-009;VAL-006 |
| AC-020 | Bumblebees dùng Milestone book | Giáo viên lớp Bumblebees mở portfolio của trẻ | Portfolio dùng Milestone book; màn hình không cho chọn template khác | BR-008 |

#### Dependencies (Phụ thuộc)

US-002; lớp học (Administration › Organisation); màn Portfolios (hủy portfolio).

## 7. Phụ lục

### Phụ lục A. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRS này |
|---|---|
| Layout Template | Mẫu trình bày portfolio của một Brand, gồm tên và một file PDF hoặc Word. |
| Template guide | Bản hướng dẫn khổ trang, thứ tự trang và vị trí các khung dữ liệu để người làm template tham khảo. |
| Lớp đang sử dụng template | Lớp đã có portfolio của trẻ làm theo template đó. |
| Work Sample | Cặp hai trang Activity Description và Child's Comment; giáo viên thêm, xóa trên màn Portfolios. |
