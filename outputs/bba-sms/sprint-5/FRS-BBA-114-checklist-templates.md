# Functional Requirements Specification — Checklist Templates – CRUD

**Dự án:** Busy Bees Asia SMS · **Module:** SMS — Learning › Learning setup · **Tính năng:** BBA-114 Checklist templates – CRUD  
**Mã tài liệu:** FRD-3.4.4.01_Checklist_Templates · **Sprint:** 5 · **Phiên bản:** 0.1 · **Trạng thái:** BẢN NHÁP CHỜ XÁC NHẬN · **Ngày:** 01/12/2026  
**Người soạn:** Business Analysis · **Người review:** HaiNguyen · **Người duyệt:** BBA

## 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 01/12/2026 | Business Analysis | Khởi tạo |  |

**Mức sẵn sàng:** Đã đặc tả User Story, FR, quy tắc, kiểm tra, dữ liệu, tiêu chí nghiệm thu; còn câu hỏi mở ở mục 7.

## 2. Mục đích và bối cảnh

Tài liệu đặc tả việc thiết lập checklist template trên SMS: HQ Curriculum tạo template theo brand, level, ngôn ngữ, gồm domain, sub-domain, objective và thứ tự; nhập từ Excel; publish cho các Centre; sửa tạo phiên bản mới (Plane BBA-114; SRS LRN 2.1).

## 3. Phạm vi và ranh giới phase

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Danh sách template; tạo, sửa template ở trạng thái Draft; domain, sub-domain, objective, thứ tự; nhập từ Excel; publish cho Centre được chọn; phiên bản; lịch sử. | Thang chấm (BBA-115); portfolio layout (BBA-116); lịch báo cáo (BBA-117); chấm báo cáo tiến bộ (SRS LRN 5.1). |

## 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| HQ Curriculum | Theo brand. | Thiết lập năm học, kỳ, thang chấm, checklist template, portfolio layout, lịch báo cáo (SRS LRN mục 2; BR-LRN-001). |
| Centre Director, giáo viên | Centre, lớp của mình. | Dùng thiết lập; không sửa được (SRS LRN BR-LRN-001). |

## 5. Tổng quan tính năng và phân rã chức năng

| Module | Tính năng | Mô tả | User Story |
|---|---|---|---|
| Learning setup | Checklist templates | Tạo, sửa, nhập, publish template theo brand, level, ngôn ngữ. | BBA-114: US-001 |

## 6. Yêu cầu chức năng theo User Story

### 6.1 BBA-114: US-001 - Quản lý checklist template

#### User Story

Là HQ Curriculum, tôi muốn định nghĩa checklist theo brand và level một lần rồi áp dụng cho các Centre, để mọi lớp cùng level chấm trên cùng một bộ objective.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Hệ thống phải hiển thị danh sách template: brand, level, ngôn ngữ, phiên bản, trạng thái (Draft / Published); tìm theo tên; lọc theo brand, level, ngôn ngữ, trạng thái (SRS LRN 2.1). |
| FR-002 | Hệ thống phải cho tạo template với brand, level, ngôn ngữ; gồm domain, sub-domain (tuỳ chọn), objective; cho đổi thứ tự objective trong domain (SRS LRN 2.1; Plane BBA-114). |
| FR-003 | Hệ thống phải cho nhập template từ Excel: tải file mẫu, tải lên, báo lỗi theo từng dòng, rồi tạo template mới hoặc ghi đè một Draft (SRS LRN 2.1). |
| FR-004 | Hệ thống phải cho publish template: chuyển Draft sang Published và chọn Centre nhận (SRS LRN 2.1). |
| FR-005 | Hệ thống phải lưu lịch sử phiên bản template: ai, khi nào (SRS LRN 2.1). |

#### Functional Flow - Main (Luồng chính)

1. HQ Curriculum tạo template, chọn brand, level, ngôn ngữ (FR-002; BR-002).
2. HQ Curriculum thêm domain, sub-domain, objective và sắp thứ tự (FR-002).
3. HQ Curriculum publish và chọn Centre nhận. Mọi lớp của level đó ở các Centre được chọn dùng template ngay (FR-004; BR-003).

#### Functional Flow - Alternative (Luồng thay thế)

1. Nhập từ Excel: HQ Curriculum tải file mẫu, điền, tải lên; hệ thống báo lỗi theo dòng; HQ Curriculum chọn tạo mới hoặc ghi đè một Draft (FR-003).
2. Sửa template đã publish: tạo phiên bản mới; báo cáo đã bắt đầu giữ phiên bản cũ (BR-004).

#### Functional Flow - Exception (Luồng ngoại lệ)

1. File Excel có dòng lỗi: báo lỗi theo từng dòng (FR-003; VAL-001).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-001 | Checklist template do HQ Curriculum thiết lập theo brand; Centre và giáo viên không sửa được (SRS LRN BR-LRN-001). |
| BR-002 | Mỗi template thuộc một brand, một level, một ngôn ngữ. Tiếng Trung là một domain riêng có objective riêng, không phải bản dịch của tiếng Anh (SRS LRN BR-LRN-003, 2.1). |
| BR-003 | Template đã publish áp dụng ngay cho mọi lớp của level đó ở các Centre được chọn (SRS LRN BR-LRN-004). |
| BR-004 | Domain, sub-domain, objective chỉ sửa khi template ở Draft. Sửa template đã publish tạo phiên bản mới; báo cáo đã bắt đầu giữ phiên bản của nó (SRS LRN 2.1, BR-LRN-004). |

#### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | Dòng trong file Excel không hợp lệ. | Báo lỗi theo từng dòng (SRS LRN 2.1). |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-114: UI-US-001 - Quản lý checklist template | https://bba-sms-crm.lovable.app/learning/setup |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Brand / Level / Ngôn ngữ | Chọn | Có | — | FR-002;BR-002 | Thuộc tính của template. |
| Domain / Sub-domain / Objective | Nhập | Domain, objective: Có; sub-domain: Không | — | FR-002;BR-004 | Sửa khi Draft. |
| Thứ tự objective | Thao tác | — | — | FR-002 | Lên, xuống trong domain. |
| Import from Excel | Thao tác | — | — | FR-003;VAL-001 | Tải mẫu, tải lên, báo lỗi theo dòng. |
| Publish | Thao tác | — | Draft | FR-004;BR-003 | Chọn Centre nhận. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-001 | Lưu template, phiên bản, trạng thái, Centre nhận; lịch sử phiên bản: ai, khi nào (SRS LRN 2.1). |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-001 | HQ Curriculum tạo template Agape · K1 · English | HQ thêm domain Language and Literacy, 2 objective, đổi thứ tự rồi lưu | template ở Draft với 2 objective theo thứ tự mới | FR-002;BR-002 |
| AC-002 | Template K1 · English ở Draft | HQ publish cho Centre Tampines và Punggol | mọi lớp K1 của hai Centre dùng template ngay; trạng thái Published | FR-004;BR-003;DATA-001 |
| AC-003 | Template đã publish; lớp K1A đã bắt đầu báo cáo | HQ sửa template | tạo phiên bản mới; báo cáo của K1A giữ phiên bản cũ | BR-004;FR-005 |
| AC-004 | File Excel có dòng 5 thiếu objective | HQ tải lên | báo lỗi dòng 5 | FR-003;VAL-001 |
| AC-005 | Có template ở nhiều brand | HQ lọc brand Agape, trạng thái Draft | chỉ hiện template Draft của Agape | FR-001 |
| AC-006 | Centre Director mở Learning setup | CD tìm thao tác sửa template | không sửa được | BR-001 |
| AC-007 | Template tiếng Trung cho K1 | HQ tạo domain tiếng Trung | domain có objective riêng, không lấy từ bản tiếng Anh | BR-002 |

#### Dependencies (Phụ thuộc)

Brand, level, Centre (Organisation, SMS); thang chấm (BBA-115); báo cáo tiến bộ dùng template (SRS LRN 5.1). Kỳ áp dụng và copy từ năm trước: OQ-01.

## 7. Câu hỏi mở

| Mã câu hỏi | Quyết định cần có | Người quyết định | Ưu tiên | Quyết định của BBA |
|---|---|---|---|---|
| OQ-01 | Plane BBA-114 có “applicable terms” và “copy from previous year”; SRS Learning không mô tả hai chức năng này. Có làm trong Phase 1 không, và quy tắc thế nào? | BBA / HQ Curriculum | Trung bình |  |

## 8. Phụ lục

### Phụ lục A. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRD này |
|---|---|
| Checklist template | Bộ domain, sub-domain, objective của một brand, level, ngôn ngữ (SRS LRN BR-LRN-003). |
| Objective | Mục tiêu được chấm trong báo cáo tiến bộ. |

### Phụ lục B. Nguồn tham chiếu

| Tên viết tắt | Tài liệu | Ghi chú |
|---|---|---|
| SRS LRN | BBA-SMS-SRS-Learning v0.1 (14/10/2026): P1, 2.1 Learning setup, 5.1 Progress reports, 6.1 Portfolios, BR-LRN-001 đến BR-LRN-032, 6.1 Notifications | Nguồn chính. |
| PRD TCH | Busy Bees Asia Teacher Mobile App Requirements Document, Module 6 Progress reports, BR-7.1 đến BR-7.5 (tra qua Let Quill) | Thang chấm, lý do bỏ qua objective. |
| Mẫu brand | File mẫu checklist, báo cáo của Agape SG và Odyssey SG trong tài liệu “Cơ cấu tổ chức HQ-Centre và ma trận RACI”, mục 57, 59 (tra qua Let Quill) | Domain, sub-domain, objective, chấm sao. |
| Plane | Mô tả task trên Plane (BBA WBS P1) | Phạm vi task. |
| Prototype | https://bba-sms-crm.lovable.app/learning/setup | Màn Learning setup. |
