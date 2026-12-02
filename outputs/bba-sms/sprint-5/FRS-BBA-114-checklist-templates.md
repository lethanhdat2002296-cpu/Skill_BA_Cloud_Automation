# Functional Requirements Specification — Checklist Templates – CRUD

**Dự án:** Busy Bees Asia SMS · **Module:** SMS — Learning › Learning setup · **Tính năng:** BBA-114 Checklist templates – CRUD  
**Mã tài liệu:** FRS-3.4.4.01_Checklist_Templates · **Sprint:** 5 · **Phiên bản:** 0.3 · **Trạng thái:** BẢN NHÁP CHỜ XÁC NHẬN · **Ngày:** 02/12/2026  
**Người soạn:** Business Analysis · **Người review:** HaiNguyen · **Người duyệt:** BBA

## 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 01/12/2026 | Business Analysis | Khởi tạo |  |
| 0.2 | 02/12/2026 | Business Analysis | Viết lại theo scope BA review và prototype. |  |
| 0.3 | 02/12/2026 | Business Analysis | Viết lại theo scope BA chốt: danh sách; thêm mới bằng import theo file mẫu, sửa, xóa; chỉ template đã publish được dùng; lưu log. |  |

**Mức sẵn sàng:** Đã đặc tả User Story, FR, quy tắc, kiểm tra, dữ liệu, tiêu chí nghiệm thu.

## 2. Mục đích và bối cảnh

Tài liệu đặc tả việc quản lý checklist template trên SMS: HQ Admin, HQ Curriculum xem danh sách template; thêm mới bằng import theo file mẫu, sửa, xóa; template mới import hoặc vừa sửa chỉ được dùng sau khi publish; hệ thống lưu log (Scope BA; SRS LRN 2.1; Plane BBA-114).

## 3. Phạm vi và ranh giới phase

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Danh sách template theo Brand, Level, Language, Year; xem objective theo domain; thêm mới bằng import theo file mẫu hoặc copy sang năm sau; sửa objective trên Draft; xóa template Draft; publish; phiên bản; log. | Thang chấm (BBA-115); portfolio layout (BBA-116); lịch báo cáo (BBA-117); năm học và kỳ (Learning setup › Academic year & terms); chấm báo cáo tiến bộ (SRS LRN 5.1). |

## 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| HQ Admin, HQ Curriculum | Theo brand. | Import, sửa, xóa, publish template (Scope BA; SRS LRN BR-LRN-001). |
| Centre Director, giáo viên | Centre, lớp của mình. | Dùng template đã publish khi chấm báo cáo; không sửa được (SRS LRN BR-LRN-001). |

## 5. Tổng quan tính năng và phân rã chức năng

| Module | Tính năng | Mô tả | User Story |
|---|---|---|---|
| Learning setup | Danh sách checklist template | Lọc theo Brand, Level, Language, Year; objective theo domain. | BBA-114: US-001 |
| Learning setup | Thêm mới bằng import, sửa, xóa, publish | Import theo file mẫu; sửa trên Draft; xóa Draft; publish để dùng. | BBA-114: US-002 |
| Learning setup | Log và phiên bản | Phiên bản; thao tác, người thực hiện, thời điểm. | BBA-114: US-003 |

## 6. Yêu cầu chức năng theo User Story

### 6.1 BBA-114: US-001 - Danh sách checklist template

#### User Story

Là HQ Curriculum, tôi muốn xem danh sách checklist template theo brand, level, ngôn ngữ, năm, để biết template nào đang dùng và template nào còn ở bản nháp.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Hệ thống phải hiển thị danh sách template: Brand, Level, Language, Year, phiên bản, trạng thái (Draft / Published), số objective (SRS LRN 2.1; Prototype). |
| FR-002 | Hệ thống phải cho lọc theo Brand, Level, Language, Year, trạng thái và tìm theo tên template (SRS LRN 2.1; Prototype). |
| FR-003 | Hệ thống phải hiển thị objective của template theo domain, sub-domain nếu có, có số thứ tự (SRS LRN 2.1; Prototype). |

#### Functional Flow - Main (Luồng chính)

1. HQ Curriculum mở Learning › Setup › Checklist templates (FR-001; BR-001).
2. HQ Curriculum lọc theo Brand, Level, Language, Year (FR-002; BR-002).
3. Hệ thống hiển thị template, trạng thái, phiên bản và objective theo domain (FR-001; FR-003).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-001 | Checklist template do HQ Admin, HQ Curriculum thiết lập theo brand; Centre và giáo viên không sửa được (SRS LRN BR-LRN-001). |
| BR-002 | Mỗi template thuộc một brand, một level, một ngôn ngữ, một năm. Tiếng Trung, tiếng Mã Lai là template riêng, không phải bản dịch tiếng Anh (SRS LRN BR-LRN-003; Prototype). |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-114: UI-US-001 - Danh sách checklist template | https://bba-sms-crm.lovable.app/learning/setup?tab=checklists |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Brand / Level / Language / Year / Trạng thái | Bộ lọc | Không | — | FR-002;BR-002 | Language: English, Chinese, Malay. |
| Tìm kiếm | Nhập | Không | — | FR-002 | Theo tên template. |
| Trạng thái, phiên bản, số objective | Hiển thị | — | — | FR-001 | Ví dụ Published · v3 · 15 objectives. |
| Objectives | Danh sách | — | Theo domain | FR-003 | Số thứ tự trong domain. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-001 | Lưu template: Brand, Level, Language, Year, phiên bản, trạng thái; domain, sub-domain, objective, thứ tự (SRS LRN 2.1). |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-001 | Small Wonder · N2 · English · 2026 có v3 Published, 15 objective | HQ lọc đúng bộ lọc đó | hiện Published · v3 · 15 objectives và objective theo 4 domain | FR-001;FR-002;FR-003;DATA-001 |
| AC-002 | N2 có template English, Chinese, Malay | HQ đổi Language sang Chinese | hiện template tiếng Trung riêng | FR-002;BR-002 |
| AC-003 | Centre Director mở Checklist templates | CD tìm thao tác import, sửa, xóa, publish | không có thao tác này | BR-001 |

#### Dependencies (Phụ thuộc)

Brand, level (SMS).

### 6.2 BBA-114: US-002 - Thêm mới bằng import, sửa, xóa và publish

#### User Story

Là HQ Curriculum, tôi muốn thêm template bằng file import theo mẫu, sửa và xóa bản nháp, rồi publish, để chỉ template đã publish được dùng khi chấm.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-004 | Hệ thống phải cho tải file mẫu và import template: chọn Brand, Level, Language, Year; mỗi dòng của file gồm Domain, Sub-domain (tùy chọn), Objective; tùy chọn lấy thứ tự theo file. Import tạo template mới hoặc ghi đè một Draft, ở trạng thái Draft (Scope BA; SRS LRN 2.1; Prototype). |
| FR-005 | Hệ thống phải cho tạo template Draft của năm học kế tiếp từ template đang có: cùng brand, level, ngôn ngữ, đủ domain, objective và thứ tự (Plane BBA-114; Prototype). |
| FR-006 | Trên Draft, hệ thống phải cho thêm, sửa, xóa objective và đổi thứ tự objective trong domain; template Published được sửa bằng “Edit as a new draft” (SRS LRN 2.1; Prototype). |
| FR-007 | Hệ thống phải cho xóa template ở trạng thái Draft (Scope BA). |
| FR-008 | Hệ thống phải cho publish Draft và chọn Centre nhận; template Published áp dụng ngay cho mọi lớp của level ở các Centre đã chọn (SRS LRN 2.1, BR-LRN-004). |

#### Functional Flow - Main (Luồng chính)

1. HQ Curriculum tải file mẫu, điền và import, chọn Brand, Level, Language, Year (FR-004; BR-003; VAL-001).
2. Hệ thống tạo template Draft (FR-004; BR-004).
3. HQ Curriculum chỉnh objective trên Draft nếu cần (FR-006).
4. HQ Curriculum publish, chọn Centre nhận (FR-008; BR-005).
5. Template Published, áp dụng cho mọi lớp của level ở các Centre đã chọn (FR-008; BR-005).

#### Functional Flow - Alternative (Luồng thay thế)

1. Import ghi đè Draft đang có: objective của Draft được thay bằng nội dung file (FR-004).
2. Copy sang năm sau: HQ Curriculum chọn template nguồn, hệ thống tạo Draft của năm kế tiếp (FR-005; VAL-002).
3. Sửa template Published: chọn Edit as a new draft, sửa rồi publish phiên bản mới (FR-006; BR-006).
4. Xóa template Draft: template không còn trong danh sách (FR-007; BR-007).

#### Functional Flow - Exception (Luồng ngoại lệ)

1. File có dòng thiếu Domain hoặc Objective, hoặc sai cột so với file mẫu: báo lỗi theo từng dòng, không tạo template (VAL-001).
2. Năm đích đã có template cùng brand, level, ngôn ngữ: không tạo bản copy (VAL-002).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-003 | File import phải theo file mẫu: mỗi dòng một objective, gồm Domain, Sub-domain (tùy chọn), Objective (Scope BA; Prototype). |
| BR-004 | Template mới import, mới copy hoặc đang sửa ở trạng thái Draft; Draft chưa được dùng để chấm (Scope BA; SRS LRN BR-LRN-004). |
| BR-005 | Chỉ template Published được dùng; template Published áp dụng ngay cho mọi lớp của level ở các Centre đã chọn (Scope BA; SRS LRN BR-LRN-004). |
| BR-006 | Sửa template Published tạo phiên bản mới; báo cáo đã bắt đầu giữ phiên bản của nó (SRS LRN BR-LRN-004). |
| BR-007 | Chỉ xóa được template Draft; template Published không có thao tác xóa (Scope BA: xóa nếu có). |

#### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | Dòng thiếu Domain hoặc Objective, hoặc file sai cột so với file mẫu. | Báo lỗi theo từng dòng, không tạo template (SRS LRN 2.1). |
| VAL-002 | Năm đích đã có template cùng brand, level, ngôn ngữ. | Không tạo bản copy, báo năm đích đã có template (Prototype: one template per brand and level). |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-114: UI-US-002 - Thêm mới bằng import, sửa, xóa và publish | https://bba-sms-crm.lovable.app/learning/setup?tab=checklists |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Import from Excel | Hộp thoại | — | — | FR-004;BR-003;VAL-001 | Download sample file; tải file; The file sets the order outright. |
| Copy into next year | Thao tác | — | — | FR-005;VAL-002 | Tạo Draft năm kế tiếp. |
| Add / Edit / Delete goal, ↑ / ↓ | Thao tác | — | Chỉ ở Draft | FR-006 | Sửa objective. |
| Edit as a new draft | Thao tác | — | Chỉ ở Published | FR-006;BR-006 | Tạo Draft để sửa. |
| Xóa template | Thao tác | — | Chỉ ở Draft | FR-007;BR-007 | Xóa Draft. |
| Publish, Centre nhận | Thao tác + chọn | Centre: Có | Chỉ ở Draft | FR-008;BR-005 | Publish Draft. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-002 | Mỗi lần publish lưu phiên bản: số phiên bản, ngày hiệu lực, Centre nhận, số objective, người publish (SRS LRN 2.1; Prototype). |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-004 | — | HQ import file 15 dòng cho Small Wonder · N2 · English · 2027 | có template Draft với 15 objective theo domain | FR-004;BR-003;BR-004 |
| AC-005 | File có dòng 5 thiếu Objective | HQ import | báo lỗi dòng 5, không tạo template | VAL-001 |
| AC-006 | Draft N2 · English · 2027 có 15 objective | HQ import file 12 dòng ghi đè Draft | Draft có 12 objective theo file | FR-004 |
| AC-007 | Small Wonder · N2 · English · 2026 có 15 objective, 2027 chưa có template | HQ chọn Copy into next year | có template 2027 · Draft · 15 objective cùng thứ tự | FR-005;BR-004 |
| AC-008 | 2027 đã có template N2 · English | HQ chọn Copy into next year từ 2026 | không tạo bản copy, báo năm đích đã có template | VAL-002 |
| AC-009 | Draft 2027 vừa import | giáo viên chấm báo cáo | báo cáo không dùng Draft | BR-004;BR-005 |
| AC-010 | Draft N2 · English · 2027 | HQ publish, chọn Small Wonder Tampines và Small Wonder Bukit Timah | template Published; mọi lớp N2 ở 2 Centre dùng template này | FR-008;BR-005;DATA-002 |
| AC-011 | v3 Published, lớp Sunbeams đã chấm 1 báo cáo theo v3 | HQ chọn Edit as a new draft, sửa rồi publish | có v4; báo cáo đã chấm vẫn theo v3 | FR-006;BR-006 |
| AC-012 | Template Draft 2027 | HQ xóa template | template không còn trong danh sách | FR-007;BR-007 |
| AC-013 | Template Published | HQ tìm thao tác xóa | không có thao tác xóa | BR-007 |

#### Dependencies (Phụ thuộc)

US-001; Centre (SMS); năm học (Learning setup › Academic year & terms); báo cáo tiến bộ (SRS LRN 5.1).

### 6.3 BBA-114: US-003 - Log và phiên bản

#### User Story

Là HQ Curriculum, tôi muốn xem phiên bản và log của template, để biết ai đã import, sửa, xóa, publish và khi nào.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-009 | Hệ thống phải hiển thị danh sách phiên bản của template: phiên bản, ngày hiệu lực, Centre nhận, số objective, người publish (SRS LRN 2.1; Prototype). |
| FR-010 | Hệ thống phải lưu và hiển thị log của template: thao tác (import, copy, sửa, xóa, publish), người thực hiện, thời điểm (Scope BA; SRS LRN 2.1: Template versions, who, when). |

#### Functional Flow - Main (Luồng chính)

1. HQ Curriculum mở một template và xem Versions (FR-009).
2. HQ Curriculum mở log; hệ thống hiển thị các lần thao tác, mới nhất trước (FR-010; BR-008).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-008 | Mỗi lần import, copy, sửa, xóa, publish được ghi log với thao tác, người thực hiện, thời điểm (Scope BA; SRS LRN 2.1). |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-114: UI-US-003 - Log và phiên bản | https://bba-sms-crm.lovable.app/learning/setup?tab=checklists |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Versions | Danh sách | — | — | FR-009 | Phiên bản, Effective date, Centre nhận, số objective, người publish. |
| Log | Danh sách | — | Mới nhất trước | FR-010;BR-008 | Thao tác, người thực hiện, thời điểm. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-003 | Lưu log: template, thao tác, người thực hiện, thời điểm (Scope BA). |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-014 | HQ Priya publish v3 ngày 06/01/2026 | HQ mở Versions | có dòng v3 · Effective 06/01/2026 · Centre nhận · 15 objectives · Priya Nair | FR-009;DATA-002 |
| AC-015 | HQ Priya import lúc 10:00 và publish lúc 11:00 ngày 02/12/2026 | HQ mở log của template | có dòng Import, Priya, 10:00 và dòng Publish, Priya, 11:00 | FR-010;BR-008;DATA-003 |

#### Dependencies (Phụ thuộc)

US-002.

## 7. Phụ lục

### Phụ lục A. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRS này |
|---|---|
| Checklist template | Bộ domain, objective của một brand, level, ngôn ngữ, năm (SRS LRN BR-LRN-003; Prototype). |
| Draft / Published | Draft đang chuẩn bị, chưa được dùng; Published đang được dùng (SRS LRN 2.1). |
| File mẫu | File import có các cột Domain, Sub-domain (tùy chọn), Objective; mỗi dòng một objective (Prototype). |

### Phụ lục B. Nguồn tham chiếu

| Tên viết tắt | Tài liệu | Ghi chú |
|---|---|---|
| SRS LRN | BBA-SMS-SRS-Learning v0.1 (14/10/2026): 2.1 Learning setup (View template list, Filter, Create, Edit, Import template from Excel, Reorder objectives, Publish template), 1.1 View “Waiting on you”, BR-LRN-001, BR-LRN-003, BR-LRN-004 | Nguồn chính. |
| Scope BA | Scope BBA-114 do BA chốt ngày 02/12/2026 | Quản lý danh sách; thêm mới bằng import theo mẫu, sửa, xóa; import hay sửa phải publish mới dùng được; lưu log. |
| Plane | Mô tả task BBA-114 trên Plane | Checklist templates per brand/level: domains, objectives, sequence; copy from previous year. |
| Prototype | Learning › Setup › Checklist templates: https://bba-sms-crm.lovable.app/learning/setup?tab=checklists (xem ngày 02/12/2026) | One template per brand and level; Import from Excel; Copy into next year; Edit as a new draft; Versions. |
