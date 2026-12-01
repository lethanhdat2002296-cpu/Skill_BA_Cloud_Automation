# Functional Requirements Specification — Portfolio Layouts – CRUD

**Dự án:** Busy Bees Asia SMS · **Module:** SMS — Learning › Learning setup · **Tính năng:** BBA-116 Portfolio layouts – CRUD  
**Mã tài liệu:** FRD-3.4.4.04_Portfolio_Layouts · **Sprint:** 5 · **Phiên bản:** 0.1 · **Trạng thái:** BẢN NHÁP CHỜ XÁC NHẬN · **Ngày:** 01/12/2026  
**Người soạn:** Business Analysis · **Người review:** HaiNguyen · **Người duyệt:** BBA

## 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 01/12/2026 | Business Analysis | Khởi tạo |  |

**Mức sẵn sàng:** Đã đặc tả User Story, FR, quy tắc, kiểm tra, dữ liệu, tiêu chí nghiệm thu; còn câu hỏi mở ở mục 7.

## 2. Mục đích và bối cảnh

Tài liệu đặc tả việc thiết lập portfolio layout theo brand trên SMS: mọi lớp của một brand dùng cùng layout; Centre Director bắt đầu portfolio mỗi học kỳ từ layout của brand (Plane BBA-116; SRS LRN 2.1, 6.1).

## 3. Phạm vi và ranh giới phase

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Tạo, sửa layout portfolio theo brand: các trang của portfolio (Cover, About me, trang theo domain, trang tiếng Trung, Summary) và thứ tự trang. | Tạo, chỉnh, duyệt, publish portfolio của từng trẻ (SRS LRN 6.1); checklist template (BBA-114); lịch phát hành (BBA-117). |

## 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| HQ Curriculum | Theo brand. | Thiết lập năm học, kỳ, thang chấm, checklist template, portfolio layout, lịch báo cáo (SRS LRN mục 2; BR-LRN-001). |
| Centre Director | Centre của mình. | Bắt đầu portfolio mỗi học kỳ từ layout của brand (SRS LRN BR-LRN-029). |

## 5. Tổng quan tính năng và phân rã chức năng

| Module | Tính năng | Mô tả | User Story |
|---|---|---|---|
| Learning setup | Portfolio layouts | Layout theo brand dùng để bắt đầu portfolio. | BBA-116: US-001 |

## 6. Yêu cầu chức năng theo User Story

### 6.1 BBA-116: US-001 - Quản lý portfolio layout

#### User Story

Là HQ Curriculum, tôi muốn đặt một layout portfolio cho brand, để mọi lớp của brand làm portfolio theo cùng khuôn.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Hệ thống phải cho quản lý portfolio layout theo brand (SRS LRN 2.1). |
| FR-002 | Layout gồm các trang của portfolio: Cover, About me (họ tên, ngày sinh, lớp, chiều cao, cân nặng), trang theo domain, trang tiếng Trung, Summary (SRS LRN 6.1; Plane BBA-116: “cover, sections, photo grid”). Lưới ảnh: OQ-01. |

#### Functional Flow - Main (Luồng chính)

1. HQ Curriculum mở Learning setup › Portfolio layouts và chọn brand (FR-001; BR-001).
2. HQ Curriculum đặt các trang và thứ tự trang của layout rồi lưu (FR-002).
3. Centre Director bắt đầu portfolio của học kỳ từ layout của brand (BR-002).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-001 | Portfolio layout do HQ Curriculum thiết lập theo brand; mọi lớp của một brand dùng cùng layout; Centre và giáo viên không sửa được (SRS LRN BR-LRN-001, BR-LRN-006). |
| BR-002 | Centre Director bắt đầu portfolio mỗi học kỳ từ layout của brand (SRS LRN BR-LRN-029). |
| BR-003 | Portfolio chỉ tạo, sửa trên web; Parents App và app của nhân viên chỉ xem (SRS LRN BR-LRN-032). |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-116: UI-US-001 - Quản lý portfolio layout | https://bba-sms-crm.lovable.app/learning/setup |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Brand | Chọn | Có | — | FR-001;BR-001 | Brand của layout. |
| Trang của layout | Danh sách | Có | — | FR-002 | Cover, About me, domain, tiếng Trung, Summary; thứ tự trang. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-001 | Lưu layout theo brand: các trang và thứ tự (SRS LRN 2.1, 6.1). |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-001 | Brand Agape chưa có layout | HQ đặt layout gồm Cover, About me, 3 trang domain, trang tiếng Trung, Summary và lưu | Agape có layout với các trang theo thứ tự đã đặt | FR-001;FR-002;BR-001;DATA-001 |
| AC-002 | Agape có layout | Centre Director của Centre Agape bắt đầu portfolio học kỳ 1 | portfolio của các lớp dùng layout của Agape | BR-002 |
| AC-003 | Giáo viên mở portfolio trên app | giáo viên tìm thao tác sửa | chỉ xem được | BR-003 |

#### Dependencies (Phụ thuộc)

Portfolio của trẻ (SRS LRN 6.1); brand (Organisation, SMS).

## 7. Câu hỏi mở

| Mã câu hỏi | Quyết định cần có | Người quyết định | Ưu tiên | Quyết định của BBA |
|---|---|---|---|---|
| OQ-01 | Plane BBA-116 nêu “photo grid”; SRS Learning không mô tả lưới ảnh trong layout, và tài liệu không nêu layout theo brand gồm gì ngoài các trang. Lưới ảnh và nội dung từng trang thiết lập thế nào? | BBA / HQ Curriculum | Trung bình |  |

## 8. Phụ lục

### Phụ lục A. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRD này |
|---|---|
| Portfolio layout | Khuôn trang portfolio của một brand (SRS LRN BR-LRN-006). |

### Phụ lục B. Nguồn tham chiếu

| Tên viết tắt | Tài liệu | Ghi chú |
|---|---|---|
| SRS LRN | BBA-SMS-SRS-Learning v0.1 (14/10/2026): P1, 2.1 Learning setup, 5.1 Progress reports, 6.1 Portfolios, BR-LRN-001 đến BR-LRN-032, 6.1 Notifications | Nguồn chính. |
| PRD TCH | Busy Bees Asia Teacher Mobile App Requirements Document, Module 6 Progress reports, BR-7.1 đến BR-7.5 (tra qua Let Quill) | Thang chấm, lý do bỏ qua objective. |
| Mẫu brand | File mẫu checklist, báo cáo của Agape SG và Odyssey SG trong tài liệu “Cơ cấu tổ chức HQ-Centre và ma trận RACI”, mục 57, 59 (tra qua Let Quill) | Domain, sub-domain, objective, chấm sao. |
| Plane | Mô tả task trên Plane (BBA WBS P1) | Phạm vi task. |
| Prototype | https://bba-sms-crm.lovable.app/learning/setup | Màn Learning setup. |
