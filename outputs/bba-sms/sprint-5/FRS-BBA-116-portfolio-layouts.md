# Functional Requirements Specification — Portfolio Layouts – CRUD

**Dự án:** Busy Bees Asia SMS · **Module:** SMS — Learning › Learning setup · **Tính năng:** BBA-116 Portfolio layouts – CRUD  
**Mã tài liệu:** FRD-3.4.4.04_Portfolio_Layouts · **Sprint:** 5 · **Phiên bản:** 0.2 · **Trạng thái:** BẢN NHÁP CHỜ XÁC NHẬN · **Ngày:** 02/12/2026  
**Người soạn:** Business Analysis · **Người review:** HaiNguyen · **Người duyệt:** BBA

## 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 01/12/2026 | Business Analysis | Khởi tạo |  |
| 0.2 | 02/12/2026 | Business Analysis | Viết lại theo scope BA review, prototype và tài liệu tra qua Let Quill: danh sách layout đã duyệt theo brand; chọn layout cho lớp; ghi các điểm lệch giữa SRS và prototype thành câu hỏi mở. |  |

**Mức sẵn sàng:** Đã đặc tả User Story, FR, quy tắc, kiểm tra, dữ liệu, tiêu chí nghiệm thu; còn câu hỏi mở ở mục 7.

## 2. Mục đích và bối cảnh

Tài liệu đặc tả việc quản lý portfolio layout trên SMS: HQ Curriculum xem các layout đã duyệt của từng brand và chọn layout mà mỗi lớp dùng để làm portfolio (Plane BBA-116; SRS LRN 2.1; Prototype).

## 3. Phạm vi và ranh giới phase

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Xem danh sách layout đã duyệt theo brand: tên, mô tả, ngày duyệt; xem bảng lớp theo năm học và layout của từng lớp; chọn layout cho lớp. | Tạo, sửa, duyệt layout, cấu hình cover, section, lưới ảnh (chờ OQ-02, OQ-03); làm, duyệt, publish portfolio của trẻ và tải portfolio PDF làm sẵn (SRS LRN 6.1); checklist template (BBA-114); lịch phát hành (BBA-117). |

## 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| HQ Curriculum | Theo brand. | Thiết lập portfolio layout (SRS LRN mục 2; BR-LRN-001). |
| Centre Director | Centre của mình. | Bắt đầu portfolio mỗi học kỳ từ layout (SRS LRN BR-LRN-029); không sửa layout (SRS LRN BR-LRN-001). |
| Giáo viên | Lớp được phân công. | Làm portfolio theo layout; không sửa layout (SRS LRN BR-LRN-001). |

## 5. Tổng quan tính năng và phân rã chức năng

| Module | Tính năng | Mô tả | User Story |
|---|---|---|---|
| Learning setup | Danh sách layout đã duyệt | Layout theo brand: tên, mô tả, ngày duyệt. | BBA-116: US-001 |
| Learning setup | Chọn layout cho lớp | Bảng lớp theo năm học; layout của từng lớp. | BBA-116: US-002 |

## 6. Yêu cầu chức năng theo User Story

### 6.1 BBA-116: US-001 - Xem layout đã duyệt theo brand

#### User Story

Là HQ Curriculum, tôi muốn xem các layout portfolio đã duyệt của từng brand, để biết các lớp có thể dùng layout nào.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Hệ thống phải cho chọn brand và hiển thị các layout đã duyệt của brand: tên, mô tả, ngày duyệt (Prototype; SRS LRN 2.1). |

#### Functional Flow - Main (Luồng chính)

1. HQ Curriculum mở Learning › Setup › Portfolio layouts (BR-001).
2. HQ Curriculum chọn brand (FR-001).
3. Hệ thống hiển thị các layout đã duyệt của brand (FR-001; BR-002).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-001 | Portfolio layout do HQ Curriculum thiết lập theo brand; Centre và giáo viên không sửa được (SRS LRN BR-LRN-001). |
| BR-002 | Layout được kiểm soát: chỉ chọn từ danh sách layout đã duyệt, không tự thiết kế (WF CUR). Ai tạo và duyệt layout: OQ-03. |
| BR-003 | Trang của portfolio gồm Cover, About me (họ tên, ngày sinh, lớp, chiều cao, cân nặng), trang theo domain, trang tiếng Trung, Summary (SRS LRN 6.1). Phụ huynh thấy portfolio gồm cover, báo cáo tiến bộ, nhận xét của giáo viên theo lĩnh vực và ảnh (PRD PAR BR-7.1) |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-116: UI-US-001 - Xem layout đã duyệt theo brand | https://bba-sms-crm.lovable.app/learning/setup?tab=layouts |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Brand | Chọn | Có | — | FR-001;BR-001 | Brand của layout. |
| Thẻ layout | Danh sách | — | Layout đã duyệt | FR-001;BR-002;BR-003 | Tên, mô tả, “Approved <ngày>”. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-001 | Xem danh sách layout không thay đổi dữ liệu (Prototype). |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-001 | Small Wonder có 3 layout đã duyệt: Milestone book, Term journal, Bilingual double page | HQ chọn brand Small Wonder | hiện 3 layout với mô tả và ngày duyệt, ví dụ Milestone book “One page per learning domain, ratings above the photographs.” Approved 10 Jan 2025 | FR-001;BR-002;BR-003;DATA-001 |
| AC-002 | Centre Director mở Portfolio layouts | CD tìm thao tác sửa layout | không sửa được | BR-001 |

#### Dependencies (Phụ thuộc)

Brand (Organisation, SMS); portfolio của trẻ (SRS LRN 6.1).

### 6.2 BBA-116: US-002 - Chọn layout cho lớp

#### User Story

Là HQ Curriculum, tôi muốn biết mỗi lớp đang dùng layout nào và chọn layout cho lớp chưa có, để Centre Director bắt đầu portfolio đúng mẫu.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-002 | Hệ thống phải hiển thị bảng lớp theo năm học của brand: lớp, Centre, level, layout (Prototype). |
| FR-003 | Hệ thống phải cho chọn layout cho từng lớp từ danh sách layout đã duyệt của brand; lớp chưa có layout hiện “Choose a layout” (Prototype). |

#### Functional Flow - Main (Luồng chính)

1. HQ Curriculum mở bảng lớp của năm học (FR-002).
2. HQ Curriculum chọn layout cho lớp từ danh sách đã duyệt (FR-003; BR-004).
3. Centre Director bắt đầu portfolio của học kỳ từ layout của lớp (BR-005).

#### Functional Flow - Alternative (Luồng thay thế)

1. Lớp chưa có layout: ô layout hiện “Choose a layout” (FR-003). Lớp chưa có layout có bắt đầu portfolio được không: OQ-04.

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-004 | Chọn layout theo từng lớp; |
| BR-005 | Centre Director bắt đầu portfolio mỗi học kỳ từ layout |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-116: UI-US-002 - Chọn layout cho lớp | https://bba-sms-crm.lovable.app/learning/setup?tab=layouts |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Bảng lớp | Danh sách | — | Năm học hiện tại | FR-002 | Lớp, Centre, level, layout. |
| Layout của lớp | Chọn | Không | “Choose a layout” khi chưa chọn | FR-003;BR-004 | Layout đã duyệt của brand. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-002 | Lưu layout của từng lớp theo năm học (Prototype). |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-003 | Năm 2026 Small Wonder có lớp Sunbeams (N2, Tampines) dùng Milestone book, Honeycombs (K1, Tampines) dùng Term journal | HQ mở bảng lớp 2026 | hiện từng lớp với Centre, level, layout | FR-002 |
| AC-004 | Lớp Willows (N2, Mountbatten) chưa có layout | HQ chọn Bilingual double page | Willows dùng Bilingual double page; danh sách chỉ có layout đã duyệt của Small Wonder | FR-003;BR-004;DATA-002 |
| AC-005 | Lớp Sunbeams dùng Milestone book | Centre Director bắt đầu portfolio học kỳ 1 | portfolio của Sunbeams theo Milestone book | BR-005 |

#### Dependencies (Phụ thuộc)

US-001; lớp theo năm học (SMS); portfolio của trẻ (SRS LRN 6.1).

## 7. Câu hỏi mở

| Mã câu hỏi | Quyết định cần có | Người quyết định | Ưu tiên | Quyết định của BBA |
|---|---|---|---|---|
| OQ-01 | Plane ghi layout gồm cover, sections, photo grid; prototype chưa có màn hình tạo hoặc sửa các thành phần này; không tài liệu nào mô tả lưới ảnh. Có cấu hình các thành phần này trên SMS không, và cấu hình gì? | BBA / HQ Curriculum | Cao |  |

## 8. Phụ lục

### Phụ lục A. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRD này |
|---|---|
| Portfolio layout | Mẫu trình bày portfolio đã duyệt của một brand (SRS LRN 2.1; Prototype). |
| Layout đã duyệt | Layout có trong danh sách của brand, kèm ngày duyệt; giáo viên chỉ chọn từ danh sách này (WF CUR; Prototype). |
