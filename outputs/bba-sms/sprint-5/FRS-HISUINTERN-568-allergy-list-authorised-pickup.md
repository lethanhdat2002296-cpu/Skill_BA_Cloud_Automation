# Functional Requirements Specification — Allergy List and Authorised Pickup

**Dự án:** Busy Bees Asia SMS · **Module:** Teacher App — Children · **Tính năng:** HISUINTERN-568 Danh sách dị ứng và người đón hộ  
**Mã tài liệu:** FRD-HISUINTERN-568_Allergy_List_Authorised_Pickup · **Sprint:** 5 · **Phiên bản:** 0.1 · **Trạng thái:** BẢN NHÁP CHỜ XÁC NHẬN · **Ngày:** 01/12/2026  
**Người soạn:** Business Analysis · **Người review:** HaiNguyen · **Người duyệt:** BBA

## 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 01/12/2026 | Business Analysis | Khởi tạo |  |

**Mức sẵn sàng:** Đã đặc tả User Story, FR, quy tắc, kiểm tra, dữ liệu, tiêu chí nghiệm thu.

## 2. Mục đích và bối cảnh

Tài liệu đặc tả danh sách dị ứng theo lớp và danh sách người đón đã duyệt trên Teacher App, để giáo viên biết trẻ nào dị ứng gì, cần xử lý thế nào, và ai được đón trẻ (Plane HISUINTERN-568; SRS TCH 2.3, 2.4).

## 3. Phạm vi và ranh giới phase

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Danh sách dị ứng theo một hoặc nhiều lớp: thông tin dị ứng, mức độ, phản ứng, cách xử lý, chế độ ăn, bệnh nền; tiêu đề có số trẻ; tìm, lọc, sắp xếp; trẻ có bệnh lý không dị ứng liệt kê riêng. Danh sách người đón đã duyệt của một trẻ và của cả lớp. | Sửa hồ sơ sức khoẻ (phụ huynh, Parents App); duyệt người đón (SMS web; SRS TCH BR-TCH-005: không có trên Teacher App); xác minh người đón tại cổng (BBA-150). |

## 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| Giáo viên, Senior Teacher | Lớp được phân công (SRS TCH BR-TCH-001). | Xem danh sách dị ứng và người đón. |
| Phụ huynh (Guardian) | Con của mình. | Khai dị ứng; thêm người đón trên Parents App. |

## 5. Tổng quan tính năng và phân rã chức năng

| Module | Tính năng | Mô tả | User Story |
|---|---|---|---|
| Children | Danh sách dị ứng | Trẻ có dị ứng theo lớp, sắp theo mức độ. | HISUINTERN-568: US-001 |
| Children | Người đón đã duyệt | Người đón của một trẻ và của cả lớp. | HISUINTERN-568: US-002 |

## 6. Yêu cầu chức năng theo User Story

### 6.1 HISUINTERN-568: US-001 - Xem danh sách dị ứng

#### User Story

Là giáo viên, tôi muốn xem danh sách trẻ dị ứng của lớp, sắp theo mức độ, để biết trẻ nào cần chú ý trước và xử lý thế nào.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Hệ thống phải hiển thị mọi trẻ có dị ứng trong các lớp đã chọn: ảnh, lớp, dị ứng, mức độ và phản ứng, cách xử lý, chế độ ăn, bệnh nền (SRS TCH 2.3). |
| FR-002 | Hệ thống phải cho chọn một lớp hoặc nhiều lớp của giáo viên; tiêu đề ghi rõ phạm vi và số trẻ, ví dụ “Nursery 2 and K1 Blue · 7 children” (SRS TCH 2.3). |
| FR-003 | Hệ thống phải cho tìm theo tên trẻ, dị ứng; lọc theo lớp, dị ứng, mức độ; sắp theo mức độ nặng nhất trước (mặc định) hoặc theo tên (SRS TCH 2.3). |
| FR-004 | Hệ thống phải liệt kê riêng trẻ có bệnh lý nhưng không có dị ứng (SRS TCH 2.3; BR-TCH-015). |

#### Functional Flow - Main (Luồng chính)

1. Giáo viên mở danh sách dị ứng và chọn lớp (FR-002; BR-001).
2. Hệ thống hiển thị trẻ có dị ứng, sắp mức độ nặng nhất trước (FR-001; FR-003; BR-002).
3. Giáo viên tìm, lọc hoặc mở hồ sơ trẻ (FR-003).
4. Trẻ có bệnh lý không dị ứng hiện ở phần riêng (FR-004).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-001 | Giáo viên chỉ thấy trẻ của lớp được phân công (SRS TCH BR-TCH-001). |
| BR-002 | Mức độ dị ứng theo form chính thức của BBA có 3 mức: Mild, Moderate, Life Threatening; Life Threatening lên đầu khi sắp mức độ nặng nhất trước (S4-Q Q-70-03). |
| BR-003 | Thông tin dị ứng do phụ huynh khai; chỉ xem trên Teacher App (SRS TCH BR-TCH-011; S4-Q Q-70-10). |
| BR-004 | Một trẻ không giới hạn số dị ứng, bệnh lý (S4-Q Q-70-02). |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| HISUINTERN-568: UI-US-001 - Xem danh sách dị ứng | https://bba-teacher.lovable.app/allergies |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Chọn lớp | Chọn nhiều | Có | Lớp đang chọn | FR-002;BR-001 | Một hoặc nhiều lớp của giáo viên. |
| Tiêu đề | Hiển thị | — | — | FR-002 | Phạm vi và số trẻ. |
| Dòng trẻ | Danh sách | — | Mức độ nặng nhất trước | FR-001;BR-002;BR-003 | Ảnh, lớp, dị ứng, mức độ, phản ứng, cách xử lý, chế độ ăn, bệnh nền. |
| Tìm / lọc / sắp xếp | Nhập / chọn | Không | Mức độ | FR-003 | Tên, dị ứng; lớp, dị ứng, mức độ; mức độ hoặc tên. |
| Bệnh lý không dị ứng | Danh sách | — | — | FR-004 | Liệt kê riêng. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-001 | Xem danh sách không thay đổi hồ sơ sức khoẻ (SRS TCH BR-TCH-011). |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-001 | Nursery 2 có 4 trẻ dị ứng, K1 Blue có 3 trẻ | cô Priya chọn cả hai lớp | tiêu đề “Nursery 2 and K1 Blue · 7 children”; hiện 7 trẻ | FR-001;FR-002;BR-001;DATA-001 |
| AC-002 | Emma dị ứng Life Threatening, Leo Mild, Mia Moderate | cô xem danh sách mặc định | thứ tự Emma, Mia, Leo | FR-003;BR-002 |
| AC-003 | Ava bị hen suyễn, không dị ứng | cô xem danh sách | Ava ở phần bệnh lý không dị ứng | FR-004 |
| AC-004 | Danh sách có trẻ dị ứng đậu phộng và trẻ dị ứng sữa | cô lọc dị ứng đậu phộng | chỉ còn trẻ dị ứng đậu phộng | FR-003 |
| AC-005 | Emma có 3 dị ứng | cô xem dòng của Emma | hiện đủ 3 dị ứng; không sửa được | BR-003;BR-004 |

#### Dependencies (Phụ thuộc)

Hồ sơ sức khoẻ do phụ huynh khai (Parents App; SRS CHF 1.3); phân công lớp (SMS).

### 6.2 HISUINTERN-568: US-002 - Xem người đón đã duyệt

#### User Story

Là giáo viên, tôi muốn xem ai được đón trẻ của lớp mình, để biết người đến đón có hợp lệ không.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-005 | Hệ thống phải hiển thị người đón đã duyệt của một trẻ: ảnh, họ tên, quan hệ (SRS TCH 2.4). |
| FR-006 | Hệ thống phải hiển thị người đón đã duyệt của mọi trẻ trong lớp (SRS TCH 2.4). |

#### Functional Flow - Main (Luồng chính)

1. Giáo viên mở người đón của một trẻ từ hồ sơ trẻ, hoặc mở danh sách người đón của lớp (FR-005; FR-006).
2. Hệ thống hiển thị người đón đã duyệt (BR-005).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-005 | Chỉ hiện người đón đã duyệt; người đang chờ duyệt hoặc đã bị xoá không bao giờ hiện (SRS TCH BR-TCH-016; SRS CHF BR-CHF-038). |
| BR-006 | Duyệt người đón không có trên Teacher App (SRS TCH BR-TCH-005). |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| HISUINTERN-568: UI-US-002 - Xem người đón đã duyệt | https://bba-teacher.lovable.app/allergies |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Người đón của trẻ | Danh sách | — | Người đã duyệt | FR-005;BR-005 | Ảnh, họ tên, quan hệ. |
| Người đón của lớp | Danh sách | — | Người đã duyệt | FR-006;BR-005 | Theo từng trẻ của lớp. |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-006 | Emma có mẹ và bà ngoại đã duyệt, cô giúp việc đang chờ duyệt | cô Priya xem người đón của Emma | chỉ hiện mẹ và bà ngoại | FR-005;BR-005 |
| AC-007 | Lớp Nursery 2 có 15 trẻ | cô mở người đón của lớp | hiện người đón đã duyệt của từng trẻ | FR-006 |
| AC-008 | Cô giúp việc của Emma đang chờ duyệt | cô Priya tìm thao tác duyệt | Teacher App không có thao tác duyệt người đón | BR-006 |

#### Dependencies (Phụ thuộc)

Danh sách người đón (SRS CHF 1.5); hồ sơ trẻ (HISUINTERN-567).

## 7. Phụ lục

### Phụ lục A. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRD này |
|---|---|
| Mức độ dị ứng | Mild, Moderate, Life Threatening theo form của BBA (S4-Q Q-70-03). |

### Phụ lục B. Nguồn tham chiếu

| Tên viết tắt | Tài liệu | Ghi chú |
|---|---|---|
| SRS TCH | BBA-SMS-SRS-Teacher-App v0.1 (14/10/2026): 2.1–2.4, 3.1, BR-TCH-001 đến BR-TCH-028, 6.1, AC-TCH | Nguồn chính của Teacher App. |
| PRD TCH | Busy Bees Asia Teacher Mobile App Requirements Document: Module 3 Routines, Module 7 Students and allergies (tra qua Let Quill) | Quy tắc nghiệp vụ của Teacher App. |
| S4-Q | Bảng tổng hợp câu hỏi làm rõ và phản hồi SMS Sprint 4 (BBA_SMS_S4_Tổng hợp câu hỏi phản hồi.xlsx) | Câu trả lời của BBA; ưu tiên khi khác SRS. |
| SRS PAR | BBA-SMS-SRS-Parents-App v0.1: BR-PAR-016 | Phụ huynh viết note from home. |
| SRS CHF | BBA-SMS-SRS-Children-and-Families v0.1: 1.3, 1.5, BR-CHF-038 | Hồ sơ sức khoẻ, người đón. |
| BBA-78 | FRS BBA-78 Daily routines – view & edit (web) v0.1 | Chuẩn dữ liệu routine. |
| BBA-148 | FRS BBA-148 Routines – bulk record v0.2 | Ghi, sửa, xoá routine trên Teacher App. |
| Plane | Mô tả task trên Plane | Phạm vi task. |
