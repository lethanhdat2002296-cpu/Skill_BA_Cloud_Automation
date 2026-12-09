# Functional Requirements Specification — My Children – Child Profile

**Dự án:** Busy Bees Asia SMS · **Module:** Parents App — Account & Home · **Tính năng:** HISUINTERN-544 Danh sách con, hồ sơ con, lớp học  
**Mã tài liệu:** FRS-HISUINTERN-544_My_Children · **Sprint:** 5 · **Phiên bản:** 0.1 · **Trạng thái:** BẢN NHÁP CHỜ XÁC NHẬN · **Ngày:** 09/12/2026  
**Người soạn:** Business Analysis · **Người review:** HaiNguyen · **Người duyệt:** BBA

## 1. Danh sách tính năng

| Module | Tính năng | Mô tả | User Story |
|---|---|---|---|
| Account & Home | Hồ sơ trẻ (Profile) | Thông tin định danh, dị ứng, lớp chính, Centre, Brand, Country; danh sách phụ huynh, người giám hộ; danh sách người đưa đón; thêm người đưa đón. | HISUINTERN-544: US-001 |
| Account & Home | Danh sách lớp (Class List) | Lớp chính và các lớp ngoại khoá của trẻ, kèm thông tin cơ bản của từng lớp. | HISUINTERN-544: US-002 |

## 2. Tính năng, quy tắc, luồng và giao diện

### 2.1 HISUINTERN-544: US-001 - Hồ sơ trẻ

#### Tính năng (Functional Requirements)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Hồ sơ hiển thị thông tin định danh của trẻ đang xem: họ tên trẻ. |
| FR-002 | Hồ sơ hiển thị thông tin dị ứng và bệnh lý của trẻ; nút View in Health mở hồ sơ sức khỏe đầy đủ. |
| FR-003 | Hồ sơ hiển thị lớp học chính, Centre, Brand và Country của trẻ. Ví dụ: Nursery 2 · Tampines · Small Wonder Preschool · Singapore. |
| FR-004 | Hồ sơ hiển thị danh sách phụ huynh và người giám hộ của trẻ. Mỗi người gồm họ tên, quan hệ với trẻ và số điện thoại; người nhận hoá đơn có nhãn Billing contact. |
| FR-005 | Hồ sơ hiển thị danh sách người đưa đón (Authorised pickup) của trẻ. Mỗi người gồm họ tên, quan hệ với trẻ và trạng thái Approved hoặc Pending. |
| FR-006 | Phụ huynh thêm người đưa đón bằng nút Add person. Người mới ở trạng thái Pending cho đến khi Centre Director duyệt; luồng tạo yêu cầu theo BBA-181. |

#### Luồng chính (Main flow)

1. Phụ huynh mở hồ sơ của trẻ đang xem (FR-001).
2. Ứng dụng hiển thị thông tin định danh, dị ứng, lớp chính, Centre, Brand, Country (FR-001; FR-002; FR-003; BR-001; BR-002).
3. Ứng dụng hiển thị danh sách phụ huynh, người giám hộ (FR-004; BR-001).
4. Ứng dụng hiển thị danh sách người đưa đón (FR-005).

#### Luồng thay thế (Alternative flow)

1. Phụ huynh chuyển sang trẻ khác theo BBA-145. Hồ sơ hiển thị thông tin của trẻ vừa chọn (FR-001).
2. Phụ huynh chọn View in Health. Ứng dụng mở hồ sơ sức khỏe đầy đủ của trẻ (FR-002).
3. Phụ huynh chọn Add person, nhập thông tin người đưa đón và gửi; người mới hiện trong danh sách với trạng thái Pending (FR-006; BR-004).

#### Luồng ngoại lệ (Exception flow)

1. Không tải được hồ sơ: ứng dụng báo lỗi và cho phụ huynh thử lại (FR-001).

#### Quy tắc nghiệp vụ (Business Rules)

| BR ID | Quy tắc |
|---|---|
| BR-001 | Phụ huynh chỉ xem hồ sơ trẻ; không cập nhật được thông tin cá nhân của trẻ và thông tin phụ huynh, người giám hộ. |
| BR-002 | Thông tin sức khỏe phân biệt trẻ chưa khai báo với trẻ đã khai báo không có dị ứng, bệnh lý. Trẻ chưa khai báo thì hiển thị chưa khai báo. |
| BR-003 | Hồ sơ không hiển thị lớp ngoại khoá; lớp ngoại khoá nằm ở Danh sách lớp (US-002). |
| BR-004 | Người đưa đón mới thêm cần Centre Director duyệt; trong lúc chờ hiển thị Pending. |

#### UI Components

| Field / Control | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Child name | Display | — | Trẻ đang xem | FR-001;BR-001 | Họ tên trẻ. Chỉ xem. |
| Medical conditions and allergies | Display | — | — | FR-002;BR-002 | Dị ứng, bệnh lý; hoặc chưa khai báo. |
| View in Health | Action | — | — | FR-002 | Mở hồ sơ sức khỏe đầy đủ. |
| Main class · Centre · Brand · Country | Display | — | — | FR-003;BR-003 | Chỉ lớp chính; không có lớp ngoại khoá. |
| Parent contacts | List | — | — | FR-004;BR-001 | Họ tên, quan hệ, số điện thoại của từng phụ huynh, người giám hộ; nhãn Billing contact. Không có thao tác sửa. |
| Authorised pickup | List | — | — | FR-005 | Họ tên, quan hệ, trạng thái Approved / Pending. |
| Add person | Action | — | — | FR-006;BR-004 | Mở luồng thêm người đưa đón (BBA-181). |

#### Prototype

| Màn hình | Link prototype |
|---|---|
| HISUINTERN-544: UI-US-001 - Hồ sơ trẻ | https://bba-parents.lovable.app/profile |

### 2.2 HISUINTERN-544: US-002 - Danh sách lớp

#### Tính năng (Functional Requirements)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-007 | Danh sách lớp hiển thị lớp học chính của trẻ trước, sau đó các lớp ngoại khoá trẻ đang theo học. |
| FR-008 | Mỗi lớp hiển thị thông tin cơ bản: tên lớp, loại lớp (Main class hoặc Paid enrichment), thời gian học (Study period, từ ngày đến ngày) và giáo viên phụ trách (Lead teacher). |

#### Luồng chính (Main flow)

1. Phụ huynh mở Class List của trẻ đang xem (FR-007).
2. Ứng dụng hiển thị lớp chính, rồi các lớp ngoại khoá, mỗi lớp kèm thông tin cơ bản (FR-007; FR-008; BR-005).

#### Luồng thay thế (Alternative flow)

1. Trẻ không học lớp ngoại khoá nào: danh sách chỉ có lớp chính (FR-007).

#### Luồng ngoại lệ (Exception flow)

1. Trẻ đang tạm nghỉ: không hiển thị danh sách lớp cho đến khi trẻ quay lại (BR-006).

#### Quy tắc nghiệp vụ (Business Rules)

| BR ID | Quy tắc |
|---|---|
| BR-005 | Danh sách lớp không hiển thị tên, ảnh hay thông tin của trẻ khác trong lớp. |
| BR-006 | Trẻ đang tạm nghỉ thì không hiển thị danh sách lớp cho đến khi trẻ quay lại. |

#### UI Components

| Field / Control | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Class card | List | — | Main class trước, Paid enrichment sau | FR-007;BR-005 | Mỗi thẻ một lớp. |
| Class name | Display | — | — | FR-008 | Ví dụ Nursery 2 · Kindness; Enrichment · Creative Movement. |
| Class type | Badge | — | — | FR-008 | Main class hoặc Paid enrichment. |
| Study period | Display | — | — | FR-008 | Từ ngày đến ngày, ví dụ 2 Jan – 18 Dec 2026. |
| Lead teacher | Display | — | — | FR-008 | Tên giáo viên phụ trách lớp. |

#### Prototype

| Màn hình | Link prototype |
|---|---|
| HISUINTERN-544: UI-US-002 - Danh sách lớp | https://bba-parents.lovable.app/class-list |
