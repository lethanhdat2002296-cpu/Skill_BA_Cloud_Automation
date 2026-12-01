# Functional Requirements Specification — Rating Scales – CRUD

**Dự án:** Busy Bees Asia SMS · **Module:** SMS — Learning › Learning setup · **Tính năng:** BBA-115 Rating scales – CRUD (+ show unrated to parents per brand)  
**Mã tài liệu:** FRD-3.4.4.03_Rating_Scales · **Sprint:** 5 · **Phiên bản:** 0.1 · **Trạng thái:** BẢN NHÁP CHỜ XÁC NHẬN · **Ngày:** 01/12/2026  
**Người soạn:** Business Analysis · **Người review:** HaiNguyen · **Người duyệt:** BBA

## 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 01/12/2026 | Business Analysis | Khởi tạo |  |

**Mức sẵn sàng:** Đã đặc tả User Story, FR, quy tắc, kiểm tra, dữ liệu, tiêu chí nghiệm thu; còn câu hỏi mở ở mục 7.

## 2. Mục đích và bối cảnh

Tài liệu đặc tả việc thiết lập thang chấm theo brand và thiết lập hiện hay ẩn objective chưa chấm trong PDF cho phụ huynh, khác nhau theo brand (Plane BBA-115; SRS LRN 2.1).

## 3. Phạm vi và ranh giới phase

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Tạo, sửa thang chấm theo brand: dạng sao hoặc mức, tên và thứ tự từng mức; thiết lập hiện hay ẩn objective bỏ qua có ghi chú trong PDF cho phụ huynh theo brand. | Checklist template (BBA-114); chấm objective và PDF báo cáo (SRS LRN 5.1). |

## 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| HQ Curriculum | Theo brand. | Thiết lập năm học, kỳ, thang chấm, checklist template, portfolio layout, lịch báo cáo (SRS LRN mục 2; BR-LRN-001). |
| Centre Director, giáo viên | Centre, lớp của mình. | Dùng thiết lập; không sửa được (SRS LRN BR-LRN-001). |

## 5. Tổng quan tính năng và phân rã chức năng

| Module | Tính năng | Mô tả | User Story |
|---|---|---|---|
| Learning setup | Rating scales | Thang chấm theo brand; hiện hay ẩn objective chưa chấm cho phụ huynh. | BBA-115: US-001 |

## 6. Yêu cầu chức năng theo User Story

### 6.1 BBA-115: US-001 - Quản lý thang chấm và hiển thị objective chưa chấm

#### User Story

Là HQ Curriculum, tôi muốn đặt thang chấm và cách hiển thị objective chưa chấm cho từng brand, để báo cáo đúng cách brand đang dùng.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Hệ thống phải cho tạo thang chấm theo brand: dạng sao hoặc mức, mỗi mức có tên (SRS LRN 2.1; Plane BBA-115). |
| FR-002 | Hệ thống phải cho sửa tên và thứ tự các mức (SRS LRN 2.1). |
| FR-003 | Hệ thống phải cho thiết lập theo brand: hiện hoặc ẩn objective bỏ qua có ghi chú trong PDF cho phụ huynh (SRS LRN 2.1; Plane BBA-115). |

#### Functional Flow - Main (Luồng chính)

1. HQ Curriculum chọn brand và tạo thang chấm: chọn dạng sao hoặc mức, đặt tên từng mức (FR-001; BR-001).
2. HQ Curriculum sắp thứ tự các mức và lưu (FR-002).
3. HQ Curriculum chọn hiện hoặc ẩn objective chưa chấm trong PDF cho phụ huynh của brand (FR-003; BR-003).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-001 | Thang chấm do HQ Curriculum thiết lập theo brand; Centre và giáo viên không sửa được (SRS LRN BR-LRN-001). Thang cố định hay tuỳ chỉnh: OQ-01; sửa thang đã dùng: OQ-02. |
| BR-002 | Mỗi objective được chấm theo thang của brand, hoặc bỏ qua kèm ghi chú. Objective bỏ qua hiển thị khác objective đã chấm trong PDF cho phụ huynh (SRS LRN BR-LRN-018). Lý do bỏ qua “Not taught yet” và “Taught, not yet achieved” không được gộp (PRD TCH BR-7.2, BR-7.3). |
| BR-003 | Hiện hay ẩn objective bỏ qua trong PDF cho phụ huynh là thiết lập riêng của từng brand (SRS LRN 2.1; Plane BBA-115). |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-115: UI-US-001 - Quản lý thang chấm và hiển thị objective chưa chấm | https://bba-sms-crm.lovable.app/learning/setup |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Brand | Chọn | Có | — | FR-001;BR-001 | Brand của thang chấm. |
| Dạng thang | Chọn | Có | — | FR-001 | Sao hoặc mức. |
| Tên mức | Nhập | Có | — | FR-001;FR-002 | Ví dụ Emerging, Developing, Achieved. |
| Thứ tự mức | Thao tác | — | — | FR-002 | Đổi thứ tự. |
| Hiện objective chưa chấm cho phụ huynh | Bật / tắt | — | — | FR-003;BR-003 | Theo brand. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-001 | Lưu thang chấm theo brand: dạng, tên, thứ tự từng mức; thiết lập hiện hay ẩn objective chưa chấm theo brand (SRS LRN 2.1). |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-001 | Brand Agape chưa có thang chấm | HQ tạo thang dạng mức với Emerging, Developing, Achieved | Agape có thang 3 mức theo thứ tự đã đặt | FR-001;FR-002;BR-001;DATA-001 |
| AC-002 | Brand Odyssey dùng sao | HQ tạo thang dạng sao 1–3 | Odyssey có thang sao | FR-001 |
| AC-003 | Agape ẩn objective chưa chấm, Odyssey hiện | phụ huynh mỗi brand xem PDF báo cáo có objective bỏ qua | PDF của Agape không có objective bỏ qua; PDF của Odyssey có, hiển thị khác objective đã chấm | FR-003;BR-002;BR-003 |
| AC-004 | Centre Director mở Learning setup | CD tìm thao tác sửa thang chấm | không sửa được | BR-001 |

#### Dependencies (Phụ thuộc)

Báo cáo tiến bộ và PDF cho phụ huynh (SRS LRN 5.1); checklist template (BBA-114).

## 7. Câu hỏi mở

| Mã câu hỏi | Quyết định cần có | Người quyết định | Ưu tiên | Quyết định của BBA |
|---|---|---|---|---|
| OQ-01 | Thang chấm cố định 3 mức Emerging / Developing / Achieved (PRD TCH BR-7.1) hay tuỳ chỉnh theo brand (SRS LRN 2.1; mẫu Agape, Odyssey dùng sao)? | BBA / HQ Curriculum | Cao |  |
| OQ-02 | Sửa thang chấm khi đã có báo cáo dùng thang đó thì báo cáo cũ xử lý thế nào? Nguồn chưa nêu. | BBA / HQ Curriculum | Trung bình |  |

## 8. Phụ lục

### Phụ lục A. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRD này |
|---|---|
| Thang chấm | Các mức dùng để chấm objective, theo brand (SRS LRN 2.1). |
| Objective chưa chấm | Objective được bỏ qua kèm ghi chú (SRS LRN BR-LRN-018). |

### Phụ lục B. Nguồn tham chiếu

| Tên viết tắt | Tài liệu | Ghi chú |
|---|---|---|
| SRS LRN | BBA-SMS-SRS-Learning v0.1 (14/10/2026): P1, 2.1 Learning setup, 5.1 Progress reports, 6.1 Portfolios, BR-LRN-001 đến BR-LRN-032, 6.1 Notifications | Nguồn chính. |
| PRD TCH | Busy Bees Asia Teacher Mobile App Requirements Document, Module 6 Progress reports, BR-7.1 đến BR-7.5 (tra qua Let Quill) | Thang chấm, lý do bỏ qua objective. |
| Mẫu brand | File mẫu checklist, báo cáo của Agape SG và Odyssey SG trong tài liệu “Cơ cấu tổ chức HQ-Centre và ma trận RACI”, mục 57, 59 (tra qua Let Quill) | Domain, sub-domain, objective, chấm sao. |
| Plane | Mô tả task trên Plane (BBA WBS P1) | Phạm vi task. |
| Prototype | https://bba-sms-crm.lovable.app/learning/setup | Màn Learning setup. |
