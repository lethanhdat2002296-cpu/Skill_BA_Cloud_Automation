# Functional Requirements Specification — Child Check-in

**Dự án:** Busy Bees Asia SMS · **Module:** Attendance App (iPad tại cổng) — Kiosk · **Tính năng:** HISUINTERN-581 Check-in trẻ  
**Mã tài liệu:** FRS-HISUINTERN-581_Child_Check_In · **Sprint:** 5 · **Phiên bản:** 0.1 · **Trạng thái:** BẢN NHÁP CHỜ XÁC NHẬN · **Ngày:** 01/12/2026  
**Người soạn:** Business Analysis · **Người review:** HaiNguyen · **Người duyệt:** BBA

## 1. Danh sách tính năng

| Module | Tính năng | Mô tả | User Story |
|---|---|---|---|
| Kiosk | Check-in trẻ | Ghi giờ đến, người đưa, ảnh, nhiệt độ; cờ đi muộn; thông báo phụ huynh. | HISUINTERN-581: US-001 |

## 2. Tính năng, quy tắc, luồng và giao diện

### 2.1 HISUINTERN-581: US-001 - Check-in trẻ

#### Tính năng (Functional Requirements)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Hệ thống phải cho check-in mỗi trẻ một lần mỗi ngày; giờ mặc định là hiện tại, nhân viên sửa được. |
| FR-002 | Hệ thống phải cho ghi người đưa trẻ: chọn từ phụ huynh và danh sách người đón của trẻ, hoặc Someone else với tên và quan hệ nhập tay. |
| FR-003 | Hệ thống phải yêu cầu ảnh bàn giao và nhiệt độ khi check-in. |
| FR-004 | Hệ thống phải tự gắn cờ đi muộn khi giờ check-in sau giờ cut-off. |
| FR-005 | Hệ thống phải gửi thông báo check-in cho phụ huynh khi bản ghi đã lên SMS. |

#### Luồng chính (Main flow)

1. Nhân viên tìm trẻ ở danh sách và mở Check in.
2. Nhân viên chọn người đưa trẻ (FR-002; BR-003).
3. Nhân viên chụp ảnh bàn giao và nhập nhiệt độ (FR-003).
4. Nhân viên giữ giờ hiện tại hoặc sửa giờ, rồi lưu (FR-001).
5. Hệ thống lưu check-in, gắn cờ đi muộn nếu có (FR-004; BR-004) và gửi thông báo cho phụ huynh khi bản ghi lên SMS (FR-005; BR-005).

#### Luồng thay thế (Alternative flow)

1. Người đưa không phải phụ huynh hay người trong danh sách, ví dụ tài xế xe bus hoặc người giúp việc: nhân viên chọn Someone else, nhập tên và quan hệ (BR-003).
2. Trẻ đi xe bus: nhân viên lọc theo xe để gom trẻ của xe đó; check-in từng trẻ, mỗi trẻ một bản ghi, một ảnh (BR-006).

#### Luồng ngoại lệ (Exception flow)

1. Trẻ đã check-in hôm nay: không có nút Check in; hiện “Already checked in at 08:10” (BR-002).
2. Thiếu ảnh hoặc nhiệt độ: không lưu (VAL-001).

#### Quy tắc nghiệp vụ (Business Rules)

| BR ID | Quy tắc |
|---|---|
| BR-001 | Mỗi trẻ check-in một lần mỗi ngày, tại cổng trên Attendance App hoặc trên SMS web; cả hai ghi cùng một bản ghi. |
| BR-002 | Trẻ đã check-in hiện “Already checked in at <giờ>” thay cho nút Check in. |
| BR-003 | Check-in ghi người đưa trẻ, không ghi nhân viên bấm nút. Người đưa có thể không phải phụ huynh hay người trong danh sách đón. |
| BR-004 | Cờ đi muộn tự gắn theo giờ cut-off của Centre, so với giờ check-in tại cổng; chỉ nhân viên thấy. |
| BR-005 | Thông báo check-in gửi phụ huynh khi bản ghi lên SMS, với giờ check-in thực tế; không nhắc cờ đi muộn hay nhân viên tại cổng. |
| BR-006 | Lọc theo xe bus chỉ để gom trẻ; check-in vẫn làm từng trẻ, mỗi trẻ bản ghi riêng, ảnh riêng; người giao khi xe đến là tài xế. |

#### Quy tắc kiểm tra (Validation Rules)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | Lưu check-in khi thiếu ảnh hoặc nhiệt độ. | Không lưu; yêu cầu bổ sung. |
| VAL-002 | Lưu check-in khi chưa chọn người đưa, hoặc chọn Someone else mà thiếu tên hoặc quan hệ. | Không lưu; yêu cầu bổ sung. |

#### UI Components

| Field / Control | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Dropped off by | Dropdown | Yes | — | FR-002;VAL-002 | Phụ huynh, người trong danh sách đón, hoặc Someone else. |
| Name, Relationship (Someone else) | Text input | Yes (Someone else) | Trống | VAL-002 | Nhập tay. |
| Handover photo | Photo | Yes | — | FR-003;VAL-001 | Theo BBA-149. |
| Temperature | Number picker | Yes | 36.5°C | FR-003;VAL-001 | Theo BBA-151. |
| Check-in time | Time | Yes | Hiện tại | FR-001 | Sửa được. |

#### Prototype

| Màn hình | Link prototype |
|---|---|
| HISUINTERN-581: UI-US-001 - Check-in trẻ | https://bba-attendance-visitor.lovable.app/ |
