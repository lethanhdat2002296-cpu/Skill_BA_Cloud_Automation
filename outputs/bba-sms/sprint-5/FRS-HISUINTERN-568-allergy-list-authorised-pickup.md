# Functional Requirements Specification — Allergy List and Authorised Pickup

**Dự án:** Busy Bees Asia SMS · **Phân hệ:** Teacher App — Children · **Tính năng:** HISUINTERN-568 Danh sách dị ứng và người được phép đón trẻ  
**Mã tài liệu:** FRS-HISUINTERN-568_Allergy_List_Authorised_Pickup · **Sprint:** 5 · **Phiên bản:** 0.1 · **Trạng thái:** BẢN NHÁP CHỜ XÁC NHẬN · **Ngày:** 01/12/2026  
**Người soạn:** Business Analysis · **Người review:** HaiNguyen · **Người duyệt:** BBA

## 1. Danh sách tính năng

| Module | Tính năng | Mô tả | User Story |
|---|---|---|---|
| Children | Danh sách dị ứng | Xem trẻ có dị ứng theo lớp, mặc định sắp xếp theo mức độ dị ứng. | HISUINTERN-568: US-001 |
| Children | Người được phép đón trẻ | Xem người đã được duyệt đón một trẻ hoặc các trẻ trong lớp. | HISUINTERN-568: US-002 |

## 2. Tính năng, quy tắc, luồng và giao diện

### 2.1 HISUINTERN-568: US-001 - Xem danh sách dị ứng

#### Tính năng (Functional Requirements)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Hệ thống hiển thị tất cả trẻ có dị ứng trong các lớp đã chọn. Mỗi mục gồm ảnh của trẻ, lớp, thông tin dị ứng, mức độ, phản ứng, cách xử lý, chế độ ăn và bệnh nền. |
| FR-002 | Giáo viên có thể chọn một hoặc nhiều lớp được phân công. Tiêu đề hiển thị các lớp đã chọn và số trẻ, ví dụ “Nursery 2 and K1 Blue · 7 children”. |
| FR-003 | Giáo viên có thể tìm theo tên trẻ hoặc dị ứng, lọc theo lớp, dị ứng hoặc mức độ, và sắp xếp theo mức độ hoặc tên trẻ. Mặc định, trẻ có mức độ dị ứng nặng hơn được xếp trước. |
| FR-004 | Hệ thống hiển thị trẻ có bệnh lý nhưng không có dị ứng trong một mục riêng. |

#### Luồng chính (Main flow)

1. Giáo viên mở danh sách dị ứng và chọn lớp cần xem (FR-002, BR-001).
2. Hệ thống hiển thị trẻ có dị ứng trong các lớp đã chọn, theo thứ tự từ mức độ nặng nhất trở xuống (FR-001, FR-003, BR-002).
3. Giáo viên có thể tìm kiếm, dùng bộ lọc hoặc mở hồ sơ của trẻ (FR-003).
4. Hệ thống liệt kê riêng trẻ có bệnh lý nhưng không có dị ứng (FR-004).

#### Quy tắc nghiệp vụ (Business Rules)

| BR ID | Quy tắc |
|---|---|
| BR-001 | Giáo viên chỉ xem được trẻ thuộc lớp được phân công. |
| BR-002 | Biểu mẫu của BBA có ba mức độ dị ứng: Mild (nhẹ), Moderate (trung bình) và Life Threatening (đe dọa tính mạng). Khi sắp xếp theo mức độ nặng nhất trước, Life Threatening đứng đầu. |
| BR-003 | Phụ huynh khai báo thông tin dị ứng. Giáo viên xem thông tin trên Teacher App ở chế độ chỉ đọc. |
| BR-004 | Mỗi trẻ có thể có nhiều dị ứng và bệnh lý, không giới hạn số lượng. |

#### UI Components

| Field / Control | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Class selector | Multi-select | Yes | Lớp đang chọn | FR-002;BR-001 | Chọn một hoặc nhiều lớp được phân công. |
| Title | Display | — | — | FR-002 | Hiển thị các lớp đã chọn và số trẻ. |
| Child row | List | — | Mức độ nặng nhất trước | FR-001;BR-002;BR-003 | Ảnh, lớp, dị ứng, mức độ, phản ứng, cách xử lý, chế độ ăn, bệnh nền. |
| Search / Filter / Sort | Input / Select | No | Mức độ | FR-003 | Tìm theo tên trẻ hoặc dị ứng. Lọc theo lớp, dị ứng hoặc mức độ. Sắp xếp theo mức độ hoặc tên trẻ. |
| Medical conditions without allergies | List | — | — | FR-004 | Hiển thị trong một mục riêng. |

#### Prototype

| Màn hình | Link prototype |
|---|---|
| HISUINTERN-568: UI-US-001 - Xem danh sách dị ứng | https://bba-teacher.lovable.app/allergies |

### 2.2 HISUINTERN-568: US-002 - Xem người đón đã duyệt

#### Tính năng (Functional Requirements)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-005 | Hồ sơ của mỗi trẻ hiển thị danh sách người đã được duyệt đón trẻ, gồm ảnh, họ tên và quan hệ với trẻ. |
| FR-006 | Danh sách theo lớp hiển thị người đã được duyệt đón từng trẻ trong lớp. |

#### Luồng chính (Main flow)

1. Giáo viên mở danh sách người đón từ hồ sơ của một trẻ hoặc từ danh sách theo lớp (FR-005, FR-006).
2. Hệ thống hiển thị người đã được duyệt đón trẻ trong phạm vi đang xem (BR-005).

#### Quy tắc nghiệp vụ (Business Rules)

| BR ID | Quy tắc |
|---|---|
| BR-005 | Danh sách chỉ hiển thị người đã được duyệt đón trẻ. Người đang chờ duyệt hoặc đã bị xóa không xuất hiện. |

#### UI Components

| Field / Control | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Child's authorised pickups | List | — | Người đã duyệt | FR-005;BR-005 | Hiển thị ảnh, họ tên và quan hệ với trẻ. |
| Class authorised pickups | List | — | Người đã duyệt | FR-006;BR-005 | Hiển thị danh sách người đón theo từng trẻ trong lớp. |

#### Prototype

| Màn hình | Link prototype |
|---|---|
| HISUINTERN-568: UI-US-002 - Xem người đón đã duyệt | https://bba-teacher.lovable.app/allergies |
