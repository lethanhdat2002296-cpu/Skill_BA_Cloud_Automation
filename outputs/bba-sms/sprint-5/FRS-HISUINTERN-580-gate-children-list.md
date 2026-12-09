# Functional Requirements Specification — Gate Children List

**Dự án:** Busy Bees Asia SMS · **Module:** Attendance App (iPad tại cổng) — Kiosk · **Tính năng:** HISUINTERN-580 Màn danh sách trẻ ở cổng  
**Mã tài liệu:** FRS-HISUINTERN-580_Gate_Children_List · **Sprint:** 5 · **Phiên bản:** 0.1 · **Trạng thái:** BẢN NHÁP CHỜ XÁC NHẬN · **Ngày:** 01/12/2026  
**Người soạn:** Business Analysis · **Người review:** HaiNguyen · **Người duyệt:** BBA

## 1. Danh sách tính năng

| Module | Tính năng | Mô tả | User Story |
|---|---|---|---|
| Kiosk | Danh sách trẻ ở cổng | Thẻ trẻ, trạng thái, nhiệt độ, đi muộn, tìm, lọc xe bus, xem ngày trước, ngày của trẻ. | HISUINTERN-580: US-001 |

## 2. Tính năng, quy tắc, luồng và giao diện

### 2.1 HISUINTERN-580: US-001 - Xem danh sách trẻ ở cổng

#### Tính năng (Functional Requirements)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Hệ thống phải hiển thị thẻ của từng trẻ: ảnh hoặc chữ viết tắt, họ tên, trạng thái trong ngày: Not here yet, Signed in, Signed out, On leave, Absent. |
| FR-002 | Hệ thống phải hiển thị trên thẻ trẻ đã đo nhiệt độ hôm nay hay chưa, cờ đỏ khi có số đo cao, và cờ đi muộn. |
| FR-003 | Hệ thống phải cho tìm trẻ theo tên khi đang gõ và lọc theo xe bus. |
| FR-004 | Hệ thống phải cho chọn ngày để xem lại ngày trước. |
| FR-005 | Hệ thống phải hiển thị ngày của trẻ: giờ đến, giờ về, mọi lần đo nhiệt độ và yêu cầu huỷ của ngày đó. |

#### Luồng chính (Main flow)

1. Nhân viên mở Attendance App. Màn danh sách trẻ mở sẵn, phần đầu màn hình ghi phạm vi (BR-005).
2. Hệ thống hiển thị thẻ trẻ với trạng thái, nhiệt độ, cờ đi muộn (FR-001; FR-002; BR-002; BR-003).
3. Nhân viên tìm trẻ theo tên hoặc lọc theo xe bus (FR-003).
4. Nhân viên chọn một trẻ để xem ngày của trẻ (FR-005) hoặc mở check-in, check-out.

#### Luồng thay thế (Alternative flow)

1. Nhân viên chọn ngày trước: xem dữ liệu của ngày đó; bản ghi mới luôn lưu cho hôm nay (FR-004; BR-006).
2. Không có trẻ trong phạm vi và ngày đã chọn: danh sách rỗng ghi rõ phạm vi và ngày, ví dụ “No children in K1 · Sunflower on 23/09/2026” (BR-007).

#### Quy tắc nghiệp vụ (Business Rules)

| BR ID | Quy tắc |
|---|---|
| BR-001 | Trẻ tạm nghỉ hoặc bị đình chỉ không hiển thị. |
| BR-002 | Ngày nghỉ phép đã duyệt hiển thị On leave trên thẻ trẻ. |
| BR-003 | Cờ đi muộn tự gắn khi giờ check-in sau giờ cut-off của Centre (mặc định 9:15 sáng; ví dụ buổi chiều 12:15). Cờ chỉ nhân viên thấy, không bao giờ hiện cho phụ huynh. |
| BR-004 | Màu đỏ chỉ dùng cho việc cần người xử lý, như nhiệt độ cao; Not here yet là trạng thái bình thường, không tô đỏ. |
| BR-005 | iPad chỉ thấy trẻ của Centre mình; level, lớp là lựa chọn trên thiết bị. Phạm vi luôn hiển thị ở đầu màn hình. |
| BR-006 | Xem ngày trước chỉ để xem; bản ghi mới luôn lưu cho hôm nay. |
| BR-007 | Danh sách rỗng ghi rõ phạm vi và ngày. |
| BR-008 | Sau thời gian không thao tác (mặc định 2 phút), màn hình hiện lớp che, không có tên hay ảnh trẻ. |

#### UI Components

| Field / Control | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Scope | Display | — | Centre, level, lớp của iPad | BR-005 | Luôn ở đầu màn hình. |
| Child card | List | — | Trẻ trong phạm vi | FR-001;BR-001 | Ảnh hoặc chữ viết tắt, họ tên, trạng thái. |
| Today's temperature | Badge | — | Theo trẻ | FR-002;BR-004 | Đã đo hay chưa; cờ đỏ khi số đo cao. |
| Late flag | Badge | — | Ẩn | FR-002;BR-003 | Chỉ nhân viên thấy. |
| Search | Text input | No | Trống | FR-003 | Tìm theo tên khi đang gõ. |
| Bus filter | Dropdown | No | Tất cả | FR-003 | Chỉ hiện trẻ của xe đã chọn. |
| Date | Date picker | Yes | Hôm nay | FR-004;BR-006 | Xem lại ngày trước. |

#### Prototype

| Màn hình | Link prototype |
|---|---|
| HISUINTERN-580: UI-US-001 - Xem danh sách trẻ ở cổng | https://bba-attendance-visitor.lovable.app/ |
