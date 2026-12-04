# Functional Requirements Specification — Allergy List and Authorised Pickup

**Dự án:** Busy Bees Asia SMS · **Phân hệ:** Teacher App — Children · **Tính năng:** HISUINTERN-568 Danh sách dị ứng và người được phép đón trẻ  
**Mã tài liệu:** FRS-HISUINTERN-568_Allergy_List_Authorised_Pickup · **Sprint:** 5 · **Phiên bản:** 0.1 · **Trạng thái:** BẢN NHÁP CHỜ XÁC NHẬN · **Ngày:** 01/12/2026  
**Người soạn:** Business Analysis · **Người review:** HaiNguyen · **Người duyệt:** BBA

## 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 01/12/2026 | Business Analysis | Khởi tạo |  |

**Mức sẵn sàng:** Đã đặc tả User Story, FR, quy tắc, kiểm tra, dữ liệu, tiêu chí nghiệm thu.

## 2. Mục đích và bối cảnh

Trên Teacher App, giáo viên xem danh sách dị ứng theo lớp để biết trẻ dị ứng với tác nhân nào, mức độ ra sao và cần xử lý thế nào. Giáo viên cũng có thể tra cứu danh sách người đã được duyệt đón từng trẻ.

## 3. Phạm vi triển khai

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Giáo viên xem danh sách dị ứng của một hoặc nhiều lớp, kèm mức độ, phản ứng, cách xử lý, chế độ ăn và bệnh nền. Tiêu đề cho biết phạm vi và số trẻ. Giáo viên có thể tìm kiếm, lọc và sắp xếp danh sách. Trẻ có bệnh lý nhưng không có dị ứng được liệt kê riêng. Giáo viên cũng có thể xem danh sách người đã được duyệt đón một trẻ hoặc các trẻ trong lớp. | Phụ huynh cập nhật hồ sơ sức khỏe trên Parents App. Việc duyệt người đón thực hiện trên SMS Web (SRS TCH BR-TCH-005). Việc xác minh người đón tại cổng thuộc BBA-150. |

## 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| Giáo viên, Senior Teacher | Lớp được phân công (SRS TCH BR-TCH-001). | Xem danh sách dị ứng và danh sách người được phép đón trẻ. |
| Phụ huynh (Guardian) | Con của mình. | Khai báo dị ứng và thêm người đón trên Parents App. |

## 5. Tổng quan tính năng và phân rã chức năng

| Module | Tính năng | Mô tả | User Story |
|---|---|---|---|
| Children | Danh sách dị ứng | Xem trẻ có dị ứng theo lớp, mặc định sắp xếp theo mức độ dị ứng. | HISUINTERN-568: US-001 |
| Children | Người được phép đón trẻ | Xem người đã được duyệt đón một trẻ hoặc các trẻ trong lớp. | HISUINTERN-568: US-002 |

## 6. Yêu cầu chức năng theo User Story

### 6.1 HISUINTERN-568: US-001 - Xem danh sách dị ứng

#### User Story

Là giáo viên, tôi muốn xem danh sách trẻ có dị ứng theo lớp và theo mức độ để biết trẻ nào cần được ưu tiên theo dõi và cần xử lý ra sao.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Hệ thống hiển thị tất cả trẻ có dị ứng trong các lớp đã chọn. Mỗi mục gồm ảnh của trẻ, lớp, thông tin dị ứng, mức độ, phản ứng, cách xử lý, chế độ ăn và bệnh nền (SRS TCH 2.3). |
| FR-002 | Giáo viên có thể chọn một hoặc nhiều lớp được phân công. Tiêu đề hiển thị các lớp đã chọn và số trẻ, ví dụ “Nursery 2 and K1 Blue · 7 children” (SRS TCH 2.3). |
| FR-003 | Giáo viên có thể tìm theo tên trẻ hoặc dị ứng, lọc theo lớp, dị ứng hoặc mức độ, và sắp xếp theo mức độ hoặc tên trẻ. Mặc định, trẻ có mức độ dị ứng nặng hơn được xếp trước (SRS TCH 2.3). |
| FR-004 | Hệ thống hiển thị trẻ có bệnh lý nhưng không có dị ứng trong một mục riêng (SRS TCH 2.3, BR-TCH-015). |

#### Functional Flow - Main (Luồng chính)

1. Giáo viên mở danh sách dị ứng và chọn lớp cần xem (FR-002, BR-001).
2. Hệ thống hiển thị trẻ có dị ứng trong các lớp đã chọn, theo thứ tự từ mức độ nặng nhất trở xuống (FR-001, FR-003, BR-002).
3. Giáo viên có thể tìm kiếm, dùng bộ lọc hoặc mở hồ sơ của trẻ (FR-003).
4. Hệ thống liệt kê riêng trẻ có bệnh lý nhưng không có dị ứng (FR-004).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-001 | Giáo viên chỉ xem được trẻ thuộc lớp được phân công (SRS TCH BR-TCH-001). |
| BR-002 | Biểu mẫu của BBA có ba mức độ dị ứng: Mild (nhẹ), Moderate (trung bình) và Life Threatening (đe dọa tính mạng). Khi sắp xếp theo mức độ nặng nhất trước, Life Threatening đứng đầu (S4-Q Q-70-03). |
| BR-003 | Phụ huynh khai báo thông tin dị ứng. Giáo viên xem thông tin trên Teacher App ở chế độ chỉ đọc (SRS TCH BR-TCH-011, S4-Q Q-70-10). |
| BR-004 | Mỗi trẻ có thể có nhiều dị ứng và bệnh lý, không giới hạn số lượng (S4-Q Q-70-02). |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| HISUINTERN-568: UI-US-001 - Xem danh sách dị ứng | https://bba-teacher.lovable.app/allergies |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Chọn lớp | Chọn nhiều | Có | Lớp đang chọn | FR-002;BR-001 | Chọn một hoặc nhiều lớp được phân công. |
| Tiêu đề | Hiển thị | — | — | FR-002 | Hiển thị các lớp đã chọn và số trẻ. |
| Dòng trẻ | Danh sách | — | Mức độ nặng nhất trước | FR-001;BR-002;BR-003 | Ảnh, lớp, dị ứng, mức độ, phản ứng, cách xử lý, chế độ ăn, bệnh nền. |
| Tìm / lọc / sắp xếp | Nhập / chọn | Không | Mức độ | FR-003 | Tìm theo tên trẻ hoặc dị ứng. Lọc theo lớp, dị ứng hoặc mức độ. Sắp xếp theo mức độ hoặc tên trẻ. |
| Trẻ có bệnh lý nhưng không có dị ứng | Danh sách | — | — | FR-004 | Hiển thị trong một mục riêng. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-001 | Thao tác xem danh sách không cập nhật hồ sơ sức khỏe của trẻ (SRS TCH BR-TCH-011). |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-001 | Nursery 2 có 4 trẻ dị ứng và K1 Blue có 3 trẻ dị ứng. | Cô Priya chọn cả hai lớp. | Tiêu đề hiển thị “Nursery 2 and K1 Blue · 7 children”. Danh sách có 7 trẻ. | FR-001;FR-002;BR-001;DATA-001 |
| AC-002 | Mức độ dị ứng của Emma là Life Threatening, của Leo là Mild và của Mia là Moderate. | Cô Priya mở danh sách với thứ tự mặc định. | Danh sách hiển thị lần lượt Emma, Mia và Leo. | FR-003;BR-002 |
| AC-003 | Ava bị hen suyễn và không có dị ứng. | Cô Priya mở danh sách. | Ava xuất hiện trong mục trẻ có bệnh lý nhưng không có dị ứng. | FR-004 |
| AC-004 | Danh sách có trẻ dị ứng đậu phộng và trẻ dị ứng sữa. | Cô Priya lọc theo dị ứng đậu phộng. | Danh sách chỉ hiển thị trẻ dị ứng đậu phộng. | FR-003 |
| AC-005 | Emma có ba dị ứng. | Cô Priya xem thông tin của Emma trong danh sách. | Cả ba dị ứng đều hiển thị ở chế độ chỉ xem. | BR-003;BR-004 |

#### Dependencies (Phụ thuộc)

Hồ sơ sức khỏe do phụ huynh khai trên Parents App (SRS CHF 1.3) và thông tin phân công lớp trên SMS.

### 6.2 HISUINTERN-568: US-002 - Xem người đón đã duyệt

#### User Story

Là giáo viên, tôi muốn tra cứu danh sách người được phép đón trẻ của lớp mình để biết người đến đón đã được duyệt hay chưa.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-005 | Hồ sơ của mỗi trẻ hiển thị danh sách người đã được duyệt đón trẻ, gồm ảnh, họ tên và quan hệ với trẻ (SRS TCH 2.4). |
| FR-006 | Danh sách theo lớp hiển thị người đã được duyệt đón từng trẻ trong lớp (SRS TCH 2.4). |

#### Functional Flow - Main (Luồng chính)

1. Giáo viên mở danh sách người đón từ hồ sơ của một trẻ hoặc từ danh sách theo lớp (FR-005, FR-006).
2. Hệ thống hiển thị người đã được duyệt đón trẻ trong phạm vi đang xem (BR-005).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-005 | Danh sách chỉ hiển thị người đã được duyệt đón trẻ. Người đang chờ duyệt hoặc đã bị xóa không xuất hiện (SRS TCH BR-TCH-016, SRS CHF BR-CHF-038). |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| HISUINTERN-568: UI-US-002 - Xem người đón đã duyệt | https://bba-teacher.lovable.app/allergies |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Người đón của trẻ | Danh sách | — | Người đã duyệt | FR-005;BR-005 | Hiển thị ảnh, họ tên và quan hệ với trẻ. |
| Người đón của lớp | Danh sách | — | Người đã duyệt | FR-006;BR-005 | Hiển thị danh sách người đón theo từng trẻ trong lớp. |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-006 | Mẹ và bà ngoại của Emma đã được duyệt. Cô giúp việc đang chờ duyệt. | Cô Priya mở danh sách người đón của Emma. | Danh sách chỉ hiển thị mẹ và bà ngoại của Emma. | FR-005;BR-005 |
| AC-007 | Lớp Nursery 2 có 15 trẻ. | Giáo viên mở danh sách người đón của lớp. | Hệ thống hiển thị danh sách người đã được duyệt đón theo từng trẻ. | FR-006 |

#### Dependencies (Phụ thuộc)

Danh sách người đón (SRS CHF 1.5) và hồ sơ trẻ (HISUINTERN-567).

## 7. Phụ lục

### Phụ lục A. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRS này |
|---|---|
| Mức độ dị ứng | Ba mức độ theo biểu mẫu của BBA gồm Mild, Moderate và Life Threatening (S4-Q Q-70-03). |

### Phụ lục B. Nguồn tham chiếu

| Tên viết tắt | Tài liệu | Ghi chú |
|---|---|---|
| SRS TCH | BBA-SMS-SRS-Teacher-App v0.1 (14/10/2026): 2.1–2.4, 3.1, BR-TCH-001 đến BR-TCH-028, 6.1, AC-TCH | Nguồn chính của Teacher App. |
| PRD TCH | Busy Bees Asia Teacher Mobile App Requirements Document: Module 3 Routines, Module 7 Students and allergies (tra qua Let Quill) | Quy tắc nghiệp vụ của Teacher App. |
| S4-Q | Bảng tổng hợp câu hỏi làm rõ và phản hồi SMS Sprint 4 (BBA_SMS_S4_Tổng hợp câu hỏi phản hồi.xlsx) | Khi nội dung khác với SRS, ưu tiên phản hồi của BBA. |
| SRS PAR | BBA-SMS-SRS-Parents-App v0.1: BR-PAR-016 | Phụ huynh viết note from home. |
| SRS CHF | BBA-SMS-SRS-Children-and-Families v0.1: 1.3, 1.5, BR-CHF-038 | Hồ sơ sức khỏe và người đón. |
| BBA-78 | FRS BBA-78 Daily routines – view & edit (web) v0.1 | Chuẩn dữ liệu routine. |
| BBA-148 | FRS BBA-148 Routines – bulk record v0.2 | Ghi, sửa và xóa routine trên Teacher App. |
| Plane | Mô tả công việc trên Plane | Phạm vi công việc. |
