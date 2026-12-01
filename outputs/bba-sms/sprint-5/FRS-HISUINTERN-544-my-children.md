# Functional Requirements Specification — My Children, Child Profile and Classes

**Dự án:** Busy Bees Asia SMS · **Module:** Parents App · **Tính năng:** HISUINTERN-544 Danh sách con, hồ sơ con, lớp học  
**Mã tài liệu:** FRD-HISUINTERN-544_My_Children · **Sprint:** 5 · **Phiên bản:** 0.1 · **Trạng thái:** BẢN NHÁP CHỜ XÁC NHẬN · **Ngày:** 01/12/2026  
**Người soạn:** Business Analysis · **Người review:** HaiNguyen · **Người duyệt:** BBA

## 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 01/12/2026 | Business Analysis | Khởi tạo |  |

**Mức sẵn sàng:** Đã đặc tả User Story, FR, quy tắc, kiểm tra, dữ liệu, tiêu chí nghiệm thu.

## 2. Mục đích và bối cảnh

Tài liệu đặc tả phần My children trên Parents App: phụ huynh xem các con của mình, xem hồ sơ của từng con và các lớp con đang học kèm giáo viên (Plane HISUINTERN-544; SRS PAR 1.2).

Danh sách con và việc chuyển giữa các con theo BBA-145; tài liệu này không lặp lại các quy tắc đó.

## 3. Phạm vi và ranh giới phase

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Xem danh sách con; hồ sơ con: ảnh, họ tên, brand, Centre, lớp, quốc gia; lớp chính và lớp enrichment kèm giáo viên. | Điều kiện danh sách con và chuyển trẻ (BBA-145); sửa ghi danh, lớp, Centre của trẻ (SRS PAR BR-PAR-006: phụ huynh không sửa được); đăng nhập, kích hoạt tài khoản. |

## 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| Phụ huynh (Guardian) | Con của mình theo BBA-145. | Xem danh sách con, hồ sơ con, lớp học. |

## 5. Tổng quan tính năng và phân rã chức năng

| Module | Tính năng | Mô tả | User Story |
|---|---|---|---|
| Account & Home | My children | Danh sách con, hồ sơ con, lớp chính và lớp enrichment kèm giáo viên. | HISUINTERN-544: US-001 |

## 6. Yêu cầu chức năng theo User Story

### 6.1 HISUINTERN-544: US-001 - Xem con, hồ sơ con và lớp học

#### User Story

Là phụ huynh, tôi muốn xem các con của mình, hồ sơ và lớp học của từng con, để biết con học ở đâu, với giáo viên nào.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Hệ thống phải hiển thị mọi con của phụ huynh trên cùng một tài khoản, kể cả khác brand, Centre, quốc gia; danh sách theo điều kiện của BBA-145 (SRS PAR 1.2, BR-PAR-002; WF PAR). |
| FR-002 | Hệ thống phải hiển thị hồ sơ của con: ảnh, họ tên, brand, Centre, lớp, quốc gia (SRS PAR 1.2). |
| FR-003 | Hệ thống phải hiển thị lớp chính và các lớp enrichment của con, kèm giáo viên của từng lớp (SRS PAR 1.2). |

#### Functional Flow - Main (Luồng chính)

1. Phụ huynh mở My children. Hệ thống hiển thị các con (FR-001; BR-001).
2. Phụ huynh chọn một con. Hệ thống hiển thị hồ sơ của con (FR-002; BR-003).
3. Phụ huynh xem lớp chính, lớp enrichment và giáo viên (FR-003; BR-002).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-001 | Một tài khoản thấy mọi con được liên kết với phụ huynh, kể cả khác brand, Centre, quốc gia; đăng nhập một lần (SRS PAR BR-PAR-002; WF PAR). Điều kiện con có trong danh sách theo BBA-145 BR-001. |
| BR-002 | Màn lớp học không bao giờ liệt kê trẻ khác (SRS PAR 1.2, BR-PAR-003). |
| BR-003 | Phụ huynh không sửa được ghi danh, lớp, Centre của con (SRS PAR BR-PAR-006). |
| BR-004 | Con đang tạm nghỉ bị ẩn khỏi màn lớp học cho đến khi quay lại (SRS PAR BR-PAR-007). |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| HISUINTERN-544: UI-US-001 - Xem con, hồ sơ con và lớp học | https://bba-parents.lovable.app/children |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Danh sách con | Danh sách | — | Các con theo BBA-145 | FR-001;BR-001 | Ảnh, họ tên. |
| Hồ sơ con | Hiển thị | — | — | FR-002;BR-003 | Ảnh, họ tên, brand, Centre, lớp, quốc gia; chỉ xem. |
| Lớp học | Danh sách | — | — | FR-003;BR-002;BR-004 | Lớp chính, lớp enrichment, giáo viên. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-001 | Xem My children không thay đổi dữ liệu của trẻ (SRS PAR BR-PAR-006). |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-001 | Sarah có Emma ở Singapore và Lucas ở Malaysia, khác brand | Sarah mở My children | hiện cả Emma và Lucas trên cùng tài khoản | FR-001;BR-001;DATA-001 |
| AC-002 | Emma học Nursery 2 ở Small Wonder Tampines | Sarah mở hồ sơ Emma | hiện ảnh, họ tên, brand, Centre, lớp, quốc gia; không sửa được | FR-002;BR-003 |
| AC-003 | Emma học lớp chính Nursery 2 và lớp enrichment Piano | Sarah mở lớp học của Emma | hiện Nursery 2 và Piano với giáo viên của từng lớp; không có tên trẻ khác | FR-003;BR-002 |
| AC-004 | Emma đang tạm nghỉ | Sarah mở lớp học của Emma | lớp học của Emma bị ẩn cho đến khi Emma quay lại | BR-004 |

#### Dependencies (Phụ thuộc)

BBA-145 (danh sách con, chuyển trẻ); dữ liệu trẻ, lớp, enrichment trên SMS.

## 7. Phụ lục

### Phụ lục A. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRD này |
|---|---|
| Lớp enrichment | Lớp học thêm ngoài lớp chính, ví dụ Piano (SRS PAR 1.2). |

### Phụ lục B. Nguồn tham chiếu

| Tên viết tắt | Tài liệu | Ghi chú |
|---|---|---|
| SRS PAR | BBA-SMS-SRS-Parents-App v0.1 (14/10/2026): 1.2 My children, 3.1 Attendance, BR-PAR-001 đến BR-PAR-016 | Nguồn chính của Parents App. |
| WF PAR | Parent App To-Be Workflows for Busy Bees Asia: “One Account, Every Centre” (tra qua Let Quill) | Một tài khoản thấy mọi con. |
| SRS ATT | BBA-SMS-SRS-Attendance-App v0.1: BR-ATT-004, BR-ATT-009, BR-ATT-049, 6.1 | Bản ghi điểm danh phụ huynh xem. |
| S4-Q | Bảng tổng hợp câu hỏi làm rõ và phản hồi SMS Sprint 4 | Câu trả lời của BBA. |
| BBA-145 | FRS BBA-145 Child switcher (bản BA sửa ngày 01/12/2026) | Điều kiện danh sách con, chuyển trẻ. |
| Plane | Mô tả task trên Plane | Phạm vi task. |
