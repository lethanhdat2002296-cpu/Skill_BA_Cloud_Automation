# Functional Requirements Specification — Attendance (Parents App)

**Dự án:** Busy Bees Asia SMS · **Module:** Parents App · **Tính năng:** HISUINTERN-546 Xem điểm danh  
**Mã tài liệu:** FRS-HISUINTERN-546_Parent_Attendance · **Sprint:** 5 · **Phiên bản:** 0.1 · **Trạng thái:** BẢN NHÁP CHỜ XÁC NHẬN · **Ngày:** 01/12/2026  
**Người soạn:** Business Analysis · **Người review:** HaiNguyen · **Người duyệt:** BBA

## 1. Danh sách tính năng

| Module | Tính năng | Mô tả | User Story |
|---|---|---|---|
| Attendance & day | Xem điểm danh | Bản ghi theo ngày, tổng kết tháng, lý do ngày vắng. | HISUINTERN-546: US-001 |

## 2. Tính năng, quy tắc, luồng và giao diện

### 2.1 HISUINTERN-546: US-001 - Xem điểm danh của con

#### Tính năng (Functional Requirements)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Hệ thống phải hiển thị bản ghi theo ngày: giờ check-in, giờ check-out, người đưa, người đón. |
| FR-002 | Hệ thống phải hiển thị ảnh bàn giao lúc check-in và lúc check-out. |
| FR-003 | Hệ thống phải hiển thị mọi lần đo nhiệt độ trong ngày kèm giờ và nhãn. |
| FR-004 | Hệ thống phải hiển thị tổng kết tháng: số ngày có mặt, số ngày vắng; và lý do của ngày vắng: nghỉ phép, Centre đóng cửa, ngày lễ, hoặc vắng. |
| FR-005 | Hệ thống phải cho chọn ngày bất kỳ kể từ ngày con bắt đầu học. |

#### Luồng chính (Main flow)

1. Phụ huynh mở Attendance. Hệ thống hiển thị bản ghi hôm nay của con đang chọn (FR-001; BR-001).
2. Phụ huynh xem giờ đến, giờ về, người đưa, người đón, ảnh bàn giao, nhiệt độ (FR-001; FR-002; FR-003; BR-002; BR-003).
3. Phụ huynh xem tổng kết tháng hoặc chọn ngày khác (FR-004; FR-005).

#### Luồng thay thế (Alternative flow)

1. Ngày con vắng: hiển thị lý do của ngày đó (FR-004).

#### Quy tắc nghiệp vụ (Business Rules)

| BR ID | Quy tắc |
|---|---|
| BR-001 | Phụ huynh chỉ xem điểm danh của con mình. |
| BR-002 | App hiện người đưa và người đón, không bao giờ hiện nhân viên ghi nhận. |
| BR-003 | Một ngày có thể có nhiều lần đo nhiệt độ, mỗi lần có nhãn do nhân viên nhập; số đo từ 37.5°C trở lên được đánh dấu là cao. |
| BR-004 | Không bao giờ hiện cờ đi muộn cho phụ huynh. |
| BR-005 | Chỉ nhân viên check-in, check-out trẻ; phụ huynh không check-in, check-out được. |

#### UI Components

| Field / Control | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Date | Date picker | Yes | Hôm nay | FR-005 | Từ ngày con bắt đầu học. |
| Daily record | Display | — | — | FR-001;FR-002;BR-002 | Giờ check-in, check-out, người đưa, người đón, ảnh bàn giao. |
| Temperature | List | — | — | FR-003;BR-003 | Giờ, giá trị, nhãn; đánh dấu khi từ 37.5°C. |
| Monthly summary | Display | — | Tháng đang xem | FR-004 | Số ngày có mặt, số ngày vắng. |
| Absence reason | Badge | — | — | FR-004 | Nghỉ phép, Centre đóng cửa, ngày lễ, vắng. |

#### Prototype

| Màn hình | Link prototype |
|---|---|
| HISUINTERN-546: UI-US-001 - Xem điểm danh của con | https://bba-parents.lovable.app/attendance |
