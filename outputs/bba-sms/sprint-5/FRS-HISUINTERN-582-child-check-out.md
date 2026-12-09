# Functional Requirements Specification — Child Check-out

**Dự án:** Busy Bees Asia SMS · **Module:** Attendance App (iPad tại cổng) — Kiosk · **Tính năng:** HISUINTERN-582 Check-out trẻ  
**Mã tài liệu:** FRS-HISUINTERN-582_Child_Check_Out · **Sprint:** 5 · **Phiên bản:** 0.1 · **Trạng thái:** BẢN NHÁP CHỜ XÁC NHẬN · **Ngày:** 01/12/2026  
**Người soạn:** Business Analysis · **Người review:** HaiNguyen · **Người duyệt:** BBA

## 1. Danh sách tính năng

| Module | Tính năng | Mô tả | User Story |
|---|---|---|---|
| Kiosk | Check-out trẻ | Ghi giờ về, người đón đã duyệt, ảnh; thông báo phụ huynh. | HISUINTERN-582: US-001 |

## 2. Tính năng, quy tắc, luồng và giao diện

### 2.1 HISUINTERN-582: US-001 - Check-out trẻ

#### Tính năng (Functional Requirements)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Hệ thống phải cho check-out mỗi trẻ một lần mỗi ngày; giờ mặc định là hiện tại, nhân viên sửa được. |
| FR-002 | Hệ thống phải cho chọn người đón chỉ từ danh sách người đón đã duyệt của trẻ. |
| FR-003 | Hệ thống phải yêu cầu ảnh bàn giao khi check-out. |
| FR-004 | Hệ thống phải chặn check-out khi trẻ chưa check-in và gợi ý Check in trước. |
| FR-005 | Hệ thống phải gửi thông báo check-out cho phụ huynh, có tên người đón. |

#### Luồng chính (Main flow)

1. Nhân viên tìm trẻ ở danh sách và mở Check out.
2. Nhân viên chọn người đón trong danh sách đã duyệt (FR-002; BR-002).
3. Nhân viên chụp ảnh bàn giao (FR-003).
4. Nhân viên giữ giờ hiện tại hoặc sửa giờ, rồi lưu (FR-001).
5. Hệ thống lưu check-out và gửi thông báo cho phụ huynh có tên người đón (FR-005; BR-004).

#### Luồng thay thế (Alternative flow)

1. Trẻ đi xe bus: nhân viên lọc theo xe; check-out từng trẻ, mỗi trẻ một ảnh chụp cùng phụ xe; người nhận trẻ là phụ xe của công ty bus (BR-005).
2. Người đến đón không có trong danh sách: không check-out; xử lý theo BBA-150 (BR-002).

#### Luồng ngoại lệ (Exception flow)

1. Trẻ chưa check-in: không check-out được; màn hình giải thích và gợi ý Check in trước (FR-004; BR-003).
2. Trẻ đã check-out hôm nay: không check-out lần hai (BR-001).
3. Thiếu người đón hoặc ảnh: không lưu (VAL-001).

#### Quy tắc nghiệp vụ (Business Rules)

| BR ID | Quy tắc |
|---|---|
| BR-001 | Mỗi trẻ check-out một lần mỗi ngày. |
| BR-002 | Chỉ người có trong danh sách người đón đã duyệt của trẻ mới được đón; không có lựa chọn người lạ, đón tạm thời hay cho phép ngoại lệ. |
| BR-003 | Không check-out được trẻ chưa check-in. |
| BR-004 | Thông báo check-out gửi phụ huynh khi bản ghi lên SMS, có tên người đón và giờ check-out thực tế; không nhắc nhân viên tại cổng. |
| BR-005 | Trẻ đi xe bus check-out từng trẻ, có ảnh; người nhận trẻ về là phụ xe của công ty bus. |

#### Quy tắc kiểm tra (Validation Rules)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | Lưu check-out khi chưa chọn người đón hoặc chưa có ảnh. | Không lưu; yêu cầu bổ sung. |

#### UI Components

| Field / Control | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Picked up by | Dropdown | Yes | Trống | FR-002;VAL-001 | Chỉ người đã duyệt của trẻ. |
| Handover photo | Photo | Yes | — | FR-003;VAL-001 | Theo BBA-149. |
| Check-out time | Time | Yes | Hiện tại | FR-001 | Sửa được. |
| Check in first | Action | — | Hiện khi trẻ chưa check-in | FR-004;BR-003 | Mở check-in của trẻ. |

#### Prototype

| Màn hình | Link prototype |
|---|---|
| HISUINTERN-582: UI-US-001 - Check-out trẻ | https://bba-attendance-visitor.lovable.app/ |
