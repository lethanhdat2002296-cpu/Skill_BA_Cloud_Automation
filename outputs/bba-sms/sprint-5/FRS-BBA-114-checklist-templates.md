# Functional Requirements Specification — Checklist Templates – CRUD

**Dự án:** Busy Bees Asia SMS · **Module:** SMS — Learning › Learning setup · **Tính năng:** BBA-114 Checklist templates – CRUD  
**Mã tài liệu:** FRD-3.4.4.01_Checklist_Templates · **Sprint:** 5 · **Phiên bản:** 0.2 · **Trạng thái:** BẢN NHÁP CHỜ XÁC NHẬN · **Ngày:** 02/12/2026  
**Người soạn:** Business Analysis · **Người review:** HaiNguyen · **Người duyệt:** BBA

## 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 01/12/2026 | Business Analysis | Khởi tạo |  |
| 0.2 | 02/12/2026 | Business Analysis | Viết lại theo scope BA đã review và prototype: chọn checklist theo Brand, Level, Language, Year; sửa objective trên Draft; Publish và phiên bản; Import from Excel; Copy into next year; Where this is used. |  |

**Mức sẵn sàng:** Đã đặc tả User Story, FR, quy tắc, kiểm tra, dữ liệu, tiêu chí nghiệm thu.

## 2. Mục đích và bối cảnh

Tài liệu đặc tả việc quản lý checklist template trên SMS: Người dùng xem và chọn checklist theo Brand, Level, Language, Year; sửa objective trên bản Draft; publish và quản lý phiên bản; nhập objective từ Excel; sao chép sang năm học kế tiếp; tra cứu nơi đang dùng checklist (Plane BBA-114; SRS LRN 2.1; Prototype).

## 3. Phạm vi và ranh giới phase

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Xem, chọn checklist theo Brand, Level, Language, Year; thêm, sửa, xoá, đổi thứ tự objective trong từng domain trên Draft; Publish; danh sách phiên bản; Import from Excel; Copy into next year; Where this is used. | Thang chấm (BBA-115); portfolio layout (BBA-116); lịch báo cáo (BBA-117); năm học và kỳ (Learning setup › Academic year & terms); chấm báo cáo tiến bộ (SRS LRN 5.1). |

## 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| Người dùng | Theo brand. | Thiết lập năm học, kỳ, thang chấm, checklist template, portfolio layout, lịch báo cáo (SRS LRN mục 2; BR-LRN-001). |
| Centre Director, giáo viên | Centre, lớp của mình. | Dùng thiết lập; không sửa được (SRS LRN BR-LRN-001). |

## 5. Tổng quan tính năng và phân rã chức năng

| Module | Tính năng | Mô tả | User Story |
|---|---|---|---|
| Learning setup | Xem checklist và nơi sử dụng | Chọn theo Brand, Level, Language, Year; Where this is used. | BBA-114: US-001 |
| Learning setup | Sửa Draft và Import from Excel | Thêm, sửa, xoá, đổi thứ tự objective; nhập từ Excel. | BBA-114: US-002 |
| Learning setup | Publish và phiên bản | Draft / Published; Edit as a new draft; Versions. | BBA-114: US-003 |
| Learning setup | Copy into next year | Tạo checklist năm sau từ checklist đang có. | BBA-114: US-004 |

## 6. Yêu cầu chức năng theo User Story

### 6.1 BBA-114: US-001 - Xem checklist và nơi sử dụng

#### User Story

Là Người dùng, tôi muốn chọn đúng checklist theo brand, level, ngôn ngữ, năm và biết checklist đó đang được dùng ở đâu, để thay đổi có chủ đích.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Hệ thống phải cho chọn checklist theo Brand, Level, Language (English, Chinese, Malay), Year, và hiển thị trạng thái, phiên bản, số objective (Prototype; SRS LRN 2.1). |
| FR-002 | Hệ thống phải hiển thị objective theo từng domain, có số thứ tự (Prototype). |
| FR-003 | Hệ thống phải hiển thị Where this is used: số Centre, số lớp đang dùng checklist; từng Centre với lớp ở level đó hoặc “no class at this level”; số báo cáo tiến bộ đã chấm theo từng phiên bản (Prototype). |

#### Functional Flow - Main (Luồng chính)

1. Người dùng mở Learning › Setup › Checklist templates (BR-001).
2. Người dùng chọn Brand, Level, Language, Year (FR-001; BR-002).
3. Hệ thống hiển thị trạng thái, phiên bản, số objective và objective theo domain (FR-001; FR-002).
4. Người dùng chọn Where this is used để xem Centre, lớp và báo cáo theo phiên bản (FR-003).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-001 | Checklist template do Người dùng thiết lập theo brand; Centre và giáo viên không sửa được (SRS LRN BR-LRN-001). |
| BR-002 | Mỗi checklist thuộc một brand, một level, một ngôn ngữ. Tiếng Trung, tiếng Mã Lai là checklist riêng với objective riêng, không phải bản dịch của tiếng Anh (SRS LRN BR-LRN-003; Prototype). |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-114: UI-US-001 - Xem checklist và nơi sử dụng | https://bba-sms-crm.lovable.app/learning/setup |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Brand / Level / Language / Year | Chọn | Có | — | FR-001;BR-002 | Language: English, Chinese, Malay. |
| Trạng thái, phiên bản, số objective | Hiển thị | — | — | FR-001 | Ví dụ Published · v3 · 15 objectives. |
| Objectives | Danh sách | — | Theo domain | FR-002 | Số thứ tự trong domain. |
| Where this is used | Tab | — | — | FR-003 | Centre, lớp; báo cáo theo phiên bản. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-001 | Xem checklist và nơi sử dụng không thay đổi dữ liệu (Prototype). |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-001 | Small Wonder · N2 · English · 2026 có v3 Published, 15 objective | HQ chọn bộ lọc đó | hiện Published · v3 · 15 objectives và objective theo 4 domain | FR-001;FR-002;DATA-001 |
| AC-002 | N2 có checklist English, Chinese, Malay | HQ đổi Language sang Chinese | hiện checklist tiếng Trung riêng, objective khác bản tiếng Anh | FR-001;BR-002 |
| AC-003 | Checklist v3 được 4 Centre, 2 lớp dùng; 1 báo cáo đã chấm theo v3 | HQ mở Where this is used | hiện “4 centres · 2 classes”, từng Centre với lớp hoặc “no class at this level”, và v3 · 1 report | FR-003 |
| AC-004 | Centre Director mở Learning setup | CD tìm thao tác sửa checklist | không sửa được | BR-001 |

#### Dependencies (Phụ thuộc)

Brand, level, Centre, lớp (SMS); báo cáo tiến bộ (SRS LRN 5.1).

### 6.2 BBA-114: US-002 - Sửa objective trên Draft và Import from Excel

#### User Story

Là Người dùng, tôi muốn sửa objective trên bản nháp và nhập hàng loạt từ Excel, để chuẩn bị checklist nhanh mà không ảnh hưởng lớp đang dùng.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-004 | Trên Draft, hệ thống phải cho thêm, sửa, xóa objective và đổi thứ tự objective trong từng domain (Prototype; SRS LRN 2.1). |
| FR-005 | Hệ thống phải cho nhập objective hàng loạt từ Excel: người dùng tải file mẫu, tải file lên hoặc dán dữ liệu vào hộp thoại (mỗi dòng gồm Domain, Sub-domain nếu có, Objective), chọn có lấy thứ tự theo file hay không (“The file sets the order outright”), rồi tạo objective (Prototype; SRS LRN 2.1). |

#### Functional Flow - Main (Luồng chính)

1. Người dùng mở một Draft (FR-004; BR-003).
2. Người dùng thêm objective vào domain, sửa, xoá hoặc đổi thứ tự objective (FR-004).
3. Người dùng lưu Draft; Draft chưa áp dụng cho lớp (BR-004).

#### Functional Flow - Alternative (Luồng thay thế)

1. Import from Excel: Người dùng tải file mẫu, tải lên hoặc dán dữ liệu, chọn có lấy thứ tự theo file hay không, rồi tạo objective (FR-005; VAL-001).

#### Functional Flow - Exception (Luồng ngoại lệ)

1. Dòng dữ liệu nhập không hợp lệ: báo lỗi theo từng dòng (VAL-001).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-003 | Objective chỉ sửa được trên Draft. Không thêm, sửa, xoá domain trên màn hình; prototype chỉ có thao tác với objective (Prototype). |
| BR-004 | Draft chưa áp dụng cho lớp và chưa dùng để chấm báo cáo |
| BR-005 | Sub-domain là tuỳ chọn và có trong dữ liệu nhập (Prototype; SRS LRN 2.1). |
| BR-006 | Chọn “The file sets the order outright” thì thứ tự objective lấy theo thứ tự trong file (Prototype). |

#### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | Dòng nhập thiếu Domain hoặc Objective, hoặc sai cấu trúc. | Báo lỗi theo từng dòng (SRS LRN 2.1). |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-114: UI-US-002 - Sửa objective trên Draft và Import from Excel | https://bba-sms-crm.lovable.app/learning/setup |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Add a learning goal | Nhập + thao tác | — | Trống | FR-004;BR-003 | Mỗi domain một ô; nút Add. |
| Edit goal / Delete goal | Thao tác | — | — | FR-004 | Trên từng objective. |
| ↑ / ↓ | Thao tác | — | — | FR-004 | Đổi thứ tự trong domain. |
| Import from Excel | Hộp thoại | — | — | FR-005;BR-005;BR-006;VAL-001 | Download sample file; dán hoặc tải file; The file sets the order outright; Create N objectives. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-002 | Lưu objective theo domain, sub-domain nếu có, thứ tự (SRS LRN 2.1). |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-005 | Draft N2 · English có domain Literacy 5 objective | HQ thêm “Retells a short story”, xoá 1 objective, đưa 1 objective lên đầu rồi lưu | Literacy có 5 objective theo thứ tự mới | FR-004;BR-003;DATA-002 |
| AC-006 | Checklist đang Published | HQ xem objective | không có Edit goal, Delete goal, Add; có nút Edit as a new draft | BR-003 |
| AC-007 | Draft vừa sửa | giáo viên chấm báo cáo | báo cáo vẫn dùng bản Published, không dùng Draft | BR-004 |
| AC-008 | File có 20 dòng, 3 dòng có Sub-domain, chọn The file sets the order outright | HQ nhập | tạo 20 objective, có sub-domain ở 3 dòng, thứ tự theo file | FR-005;BR-005;BR-006 |
| AC-009 | Dòng 5 thiếu Objective | HQ nhập | báo lỗi dòng 5 | VAL-001 |

#### Dependencies (Phụ thuộc)

US-001; US-003.

### 6.3 BBA-114: US-003 - Publish và quản lý phiên bản

#### User Story

Là Người dùng, tôi muốn publish checklist và giữ lịch sử phiên bản, để lớp dùng đúng bản và báo cáo cũ không bị ảnh hưởng.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-006 | Hệ thống phải cho publish Draft; sau khi publish, checklist áp dụng cho các lớp của level đó (Prototype; SRS LRN 2.1, BR-LRN-004). |
| FR-007 | Hệ thống phải cho sửa checklist đã publish bằng “Edit as a new draft” (Prototype; SRS LRN BR-LRN-004). |
| FR-008 | Hệ thống phải hiển thị danh sách Versions: phiên bản, ngày hiệu lực, phạm vi, số objective, người thực hiện (Prototype). |

#### Functional Flow - Main (Luồng chính)

1. Người dùng mở Draft đã sửa và chọn Publish (FR-006).
2. Checklist chuyển sang Published và áp dụng cho lớp của level đó (BR-007).
3. Versions thêm một dòng: phiên bản, ngày hiệu lực, phạm vi, số objective, người publish (FR-008).

#### Functional Flow - Alternative (Luồng thay thế)

1. Sửa checklist đang Published: chọn Edit as a new draft, sửa trên Draft rồi publish phiên bản mới (FR-007; BR-008).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-007 | Checklist Published áp dụng ngay cho lớp của level đó (SRS LRN BR-LRN-004). |
| BR-008 | Checklist đã Published không sửa trực tiếp. Muốn sửa, người dùng chọn Edit as a new draft để tạo bản Draft, sửa rồi Publish; khi đó hệ thống tạo một phiên bản mới, ví dụ v3 thành v4. Báo cáo tiến bộ đã bắt đầu chấm trước khi publish vẫn dùng phiên bản cũ, không đổi theo phiên bản mới (SRS LRN BR-LRN-004; Prototype: Progress reports marked against each version). |
| BR-009 | Checklist đã được dùng không bị xoá (SRS GEN BR-GEN-005). |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-114: UI-US-003 - Publish và quản lý phiên bản | https://bba-sms-crm.lovable.app/learning/setup |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Publish | Thao tác | — | Chỉ ở Draft | FR-006;BR-007 | Publish Draft. |
| Edit as a new draft | Thao tác | — | Chỉ ở Published | FR-007;BR-008 | Tạo Draft để sửa. |
| Versions | Danh sách | — | — | FR-008 | Phiên bản, Effective date, phạm vi, số objective, người thực hiện. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-003 | Lưu mỗi phiên bản: số phiên bản, ngày hiệu lực, phạm vi, số objective, người thực hiện; báo cáo lưu phiên bản đã dùng (Prototype; SRS LRN 2.1). |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-010 | Draft N2 · English đã sửa | HQ chọn Publish | checklist Published; lớp N2 dùng ngay; Versions có dòng mới với ngày hiệu lực, phạm vi, số objective, tên HQ | FR-006;FR-008;BR-007;DATA-003 |
| AC-011 | v3 Published, lớp Sunbeams đã chấm 1 báo cáo theo v3 | HQ sửa bằng Edit as a new draft rồi publish | có phiên bản mới; báo cáo đã chấm vẫn theo v3 | FR-007;BR-008 |
| AC-012 | Checklist v3 đã có báo cáo dùng | HQ tìm thao tác xoá checklist | không xoá được | BR-009 |

#### Dependencies (Phụ thuộc)

US-002; báo cáo tiến bộ (SRS LRN 5.1).

### 6.4 BBA-114: US-004 - Copy into next year

#### User Story

Là Người dùng, tôi muốn lấy checklist năm nay làm cơ sở cho năm sau, để chỉ chỉnh phần thay đổi mà không phải chuẩn bị lại file Excel.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-009 | Hệ thống phải cho tạo checklist năm học kế tiếp từ checklist đang xem: cùng brand, level, ngôn ngữ, đủ domain, objective và thứ tự, ở trạng thái Draft (Prototype; Plane BBA-114). |

#### Functional Flow - Main (Luồng chính)

1. Người dùng chọn checklist nguồn và chọn Copy into next year (FR-009).
2. Hệ thống tạo checklist năm kế tiếp ở Draft, v1, đủ objective (BR-010).
3. Người dùng chỉnh objective rồi publish (US-002; US-003).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-010 | Bản copy là Draft của năm học kế tiếp, giữ domain, objective và thứ tự của nguồn (Prototype: 2027 · Draft · v1 · 15 objectives). |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-114: UI-US-004 - Copy into next year | https://bba-sms-crm.lovable.app/learning/setup |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Copy into next year | Thao tác | — | — | FR-009;BR-010 | Tạo Draft năm sau từ checklist đang xem. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-004 | Bản copy lưu brand, level, ngôn ngữ, năm đích, domain, objective, thứ tự (Prototype). |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-013 | Small Wonder · N2 · English · 2026 có 15 objective | HQ chọn Copy into next year | có checklist 2027 · Draft · v1 với 15 objective, cùng thứ tự | FR-009;BR-010;DATA-004 |

#### Dependencies (Phụ thuộc)

US-002; US-003; năm học (Learning setup › Academic year & terms).

## 7. Phụ lục

### Phụ lục A. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRD này |
|---|---|
| Checklist template | Bộ domain, objective của một brand, level, ngôn ngữ, năm (SRS LRN BR-LRN-003; Prototype). |
| Draft / Published | Draft đang chuẩn bị, chưa áp dụng; Published đang áp dụng cho lớp (Prototype; SRS LRN 2.1). |
| Where this is used | Màn tra cứu Centre, lớp và báo cáo đang dùng checklist theo phiên bản (Prototype). |

### Phụ lục B. Nguồn tham chiếu

| Tên viết tắt | Tài liệu | Ghi chú |
|---|---|---|
| SRS LRN | BBA-SMS-SRS-Learning v0.1 (14/10/2026): P1, 2.1 Learning setup, 5.1 Progress reports, 6.1 Portfolios, BR-LRN-001 đến BR-LRN-032, 6.1 Notifications | Nguồn chính. |
| SRS GEN | BBA-SMS-SRS-00-General-Requirements v0.1: BR-GEN-005 | Bản ghi đã dùng không xoá. |
| PRD TCH | Busy Bees Asia Teacher Mobile App Requirements Document, Module 6 Progress reports, BR-7.1 đến BR-7.5 (tra qua Let Quill) | Thang chấm, lý do bỏ qua objective. |
| Mẫu brand | File mẫu checklist, báo cáo của Agape SG và Odyssey SG trong tài liệu “Cơ cấu tổ chức HQ-Centre và ma trận RACI”, mục 57, 59 (tra qua Let Quill) | Domain, sub-domain, objective, chấm sao. |
| Plane | Mô tả task trên Plane (BBA WBS P1) | Phạm vi task. |
| Prototype | Learning › Setup › Checklist templates: https://bba-sms-crm.lovable.app/learning/setup (xem ngày 02/12/2026) | Màn chọn checklist, Draft, Versions, Import from Excel, Copy into next year, Where this is used. |
