# Functional Requirements Specification — Release Calendar – CRUD

**Dự án:** Busy Bees Asia SMS · **Module:** SMS — Learning › Learning setup · **Tính năng:** BBA-117 Release calendar – CRUD  
**Mã tài liệu:** FRD-3.4.4.05_Release_Calendar · **Sprint:** 5 · **Phiên bản:** 0.1 · **Trạng thái:** BẢN NHÁP CHỜ XÁC NHẬN · **Ngày:** 01/12/2026  
**Người soạn:** Business Analysis · **Người review:** HaiNguyen · **Người duyệt:** BBA

## 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 01/12/2026 | Business Analysis | Khởi tạo |  |

**Mức sẵn sàng:** Đã đặc tả User Story, FR, quy tắc, kiểm tra, dữ liệu, tiêu chí nghiệm thu; còn câu hỏi mở ở mục 7.

## 2. Mục đích và bối cảnh

Tài liệu đặc tả việc thiết lập lịch báo cáo trên SMS: tần suất báo cáo theo brand và ngày bắt đầu nhập, ngày kết thúc nhập, ngày phát hành của từng kỳ báo cáo; báo cáo đã duyệt tự phát hành vào ngày phát hành (Plane BBA-117; SRS LRN 2.1, BR-LRN-005, BR-LRN-024).

## 3. Phạm vi và ranh giới phase

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Năm học và các kỳ theo brand; tần suất báo cáo; ngày bắt đầu nhập, ngày kết thúc nhập, ngày phát hành của từng kỳ; phát hành tự động vào ngày phát hành. | Chấm, duyệt báo cáo (SRS LRN 5.1); Centre Director gửi nhắc giáo viên (SRS LRN 5.1); portfolio (SRS LRN 6.1). |

## 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| HQ Curriculum | Theo brand. | Thiết lập năm học, kỳ, thang chấm, checklist template, portfolio layout, lịch báo cáo (SRS LRN mục 2; BR-LRN-001). |
| Centre Director, giáo viên | Centre, lớp của mình. | Dùng thiết lập; không sửa được (SRS LRN BR-LRN-001). |

## 5. Tổng quan tính năng và phân rã chức năng

| Module | Tính năng | Mô tả | User Story |
|---|---|---|---|
| Learning setup | Release calendar | Năm học, kỳ, tần suất báo cáo, ngày nhập, ngày phát hành. | BBA-117: US-001 |

## 6. Yêu cầu chức năng theo User Story

### 6.1 BBA-117: US-001 - Quản lý lịch báo cáo

#### User Story

Là HQ Curriculum, tôi muốn đặt lịch nhập và phát hành báo cáo cho brand, để giáo viên biết hạn và phụ huynh nhận báo cáo đúng ngày.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Hệ thống phải cho quản lý năm học và các kỳ theo brand: năm học bắt đầu 1 tháng 1, mặc định 4 kỳ có ngày bắt đầu và kết thúc (SRS LRN 2.1, BR-LRN-002). |
| FR-002 | Hệ thống phải cho đặt tần suất báo cáo theo brand: hằng tháng, theo kỳ hoặc theo học kỳ (SRS LRN 2.1, BR-LRN-005). |
| FR-003 | Hệ thống phải cho đặt ngày bắt đầu nhập, ngày kết thúc nhập và ngày phát hành cho từng kỳ báo cáo (SRS LRN 2.1, BR-LRN-005; Plane BBA-117). |
| FR-004 | Báo cáo đã duyệt phải tự phát hành vào ngày phát hành và phụ huynh được thông báo (SRS LRN 5.1, BR-LRN-024; 6.1). |

#### Functional Flow - Main (Luồng chính)

1. HQ Curriculum chọn brand, đặt năm học và các kỳ (FR-001; BR-001).
2. HQ Curriculum chọn tần suất báo cáo (FR-002).
3. HQ Curriculum đặt ngày bắt đầu nhập, ngày kết thúc nhập, ngày phát hành cho từng kỳ báo cáo và lưu (FR-003; VAL-001).
4. Đến ngày phát hành, báo cáo đã duyệt được phát hành và phụ huynh nhận thông báo (FR-004; BR-002).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-001 | Năm học, kỳ và lịch báo cáo do HQ Curriculum thiết lập theo brand; Centre và giáo viên không sửa được (SRS LRN BR-LRN-001). |
| BR-002 | Báo cáo đã duyệt được phát hành ngay hoặc tự động vào ngày phát hành (SRS LRN BR-LRN-024). Lịch theo Centre và cho portfolio: OQ-01; nhắc tự động: OQ-02. |
| BR-003 | Chỉ bắt đầu báo cáo cho trẻ đã học ở Centre ít nhất 3 tháng tính đến ngày bắt đầu nhập (mặc định 3 tháng, là thiết lập) (SRS LRN BR-LRN-017). |

#### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | Kỳ báo cáo thiếu ngày bắt đầu nhập, ngày kết thúc nhập hoặc ngày phát hành. | Không lưu; yêu cầu đủ 3 ngày (SRS LRN BR-LRN-005: mỗi kỳ có 3 ngày). |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-117: UI-US-001 - Quản lý lịch báo cáo | https://bba-sms-crm.lovable.app/learning/setup |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Brand | Chọn | Có | — | FR-001;BR-001 | Brand của lịch. |
| Năm học / kỳ | Ngày | Có | Năm từ 1/1; 4 kỳ | FR-001 | Ngày bắt đầu, kết thúc của từng kỳ. |
| Tần suất báo cáo | Chọn | Có | — | FR-002 | Hằng tháng, theo kỳ, theo học kỳ. |
| Ngày nhập, ngày phát hành | Ngày | Có | — | FR-003;VAL-001 | Bắt đầu nhập, kết thúc nhập, phát hành của từng kỳ báo cáo. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-001 | Lưu theo brand: năm học, kỳ, tần suất, ngày bắt đầu nhập, ngày kết thúc nhập, ngày phát hành của từng kỳ báo cáo (SRS LRN 2.1). |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-001 | Brand Agape | HQ đặt năm 2027, 4 kỳ, tần suất theo kỳ và ngày cho kỳ 1 | lịch của Agape được lưu | FR-001;FR-002;FR-003;BR-001;DATA-001 |
| AC-002 | Kỳ 1 thiếu ngày phát hành | HQ lưu | không lưu; yêu cầu đủ 3 ngày | VAL-001 |
| AC-003 | Báo cáo của Emma đã duyệt; ngày phát hành 15/11 | đến ngày 15/11 | báo cáo được phát hành; phụ huynh nhận thông báo | FR-004;BR-002 |
| AC-004 | Leo học được 2 tháng tính đến ngày bắt đầu nhập | giáo viên bắt đầu báo cáo cho Leo | không bắt đầu được | BR-003 |
| AC-005 | Centre Director mở Learning setup | CD tìm thao tác sửa lịch | không sửa được | BR-001 |

#### Dependencies (Phụ thuộc)

Báo cáo tiến bộ (SRS LRN 5.1); thông báo cho phụ huynh (SRS LRN 6.1).

## 7. Câu hỏi mở

| Mã câu hỏi | Quyết định cần có | Người quyết định | Ưu tiên | Quyết định của BBA |
|---|---|---|---|---|
| OQ-01 | Plane BBA-117 ghi lịch phát hành “per centre/brand” và dùng cho cả portfolio; SRS Learning đặt lịch theo brand, chỉ cho báo cáo tiến bộ (portfolio publish thủ công). Lịch có đặt theo Centre và áp dụng cho portfolio không? | BBA / HQ Curriculum | Cao |  |
| OQ-02 | Plane nêu lịch “feeds … reminders”; SRS chỉ có Centre Director gửi nhắc thủ công. Có nhắc tự động theo ngày kết thúc nhập không? | BBA / HQ Curriculum | Trung bình |  |

## 8. Phụ lục

### Phụ lục A. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRD này |
|---|---|
| Kỳ báo cáo | Khoảng thời gian của một báo cáo theo tần suất của brand (SRS LRN BR-LRN-005). |
| Ngày phát hành | Ngày báo cáo đã duyệt tự phát hành cho phụ huynh (SRS LRN BR-LRN-024). |

### Phụ lục B. Nguồn tham chiếu

| Tên viết tắt | Tài liệu | Ghi chú |
|---|---|---|
| SRS LRN | BBA-SMS-SRS-Learning v0.1 (14/10/2026): P1, 2.1 Learning setup, 5.1 Progress reports, 6.1 Portfolios, BR-LRN-001 đến BR-LRN-032, 6.1 Notifications | Nguồn chính. |
| PRD TCH | Busy Bees Asia Teacher Mobile App Requirements Document, Module 6 Progress reports, BR-7.1 đến BR-7.5 (tra qua Let Quill) | Thang chấm, lý do bỏ qua objective. |
| Mẫu brand | File mẫu checklist, báo cáo của Agape SG và Odyssey SG trong tài liệu “Cơ cấu tổ chức HQ-Centre và ma trận RACI”, mục 57, 59 (tra qua Let Quill) | Domain, sub-domain, objective, chấm sao. |
| Plane | Mô tả task trên Plane (BBA WBS P1) | Phạm vi task. |
| Prototype | https://bba-sms-crm.lovable.app/learning/setup | Màn Learning setup. |
