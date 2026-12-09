# Functional Requirements Specification — Child Routines and Note from Home

**Dự án:** Busy Bees Asia SMS · **Module:** Teacher App — Children · **Tính năng:** HISUINTERN-570 Routines từng trẻ: sửa/xoá, ngày của trẻ, note từ nhà  
**Mã tài liệu:** FRS-HISUINTERN-570_Child_Routines_Note_From_Home · **Sprint:** 5 · **Phiên bản:** 0.1 · **Trạng thái:** BẢN NHÁP CHỜ XÁC NHẬN · **Ngày:** 01/12/2026  
**Người soạn:** Business Analysis · **Người review:** HaiNguyen · **Người duyệt:** BBA

## 1. Danh sách tính năng

| Module | Tính năng | Mô tả | User Story |
|---|---|---|---|
| Daily care | Ngày của trẻ, sửa, xoá routine | Routine của trẻ theo thời gian; sửa, xoá theo BBA-148. | HISUINTERN-570: US-001 |
| Daily care | Note từ nhà | Đọc note phụ huynh viết; dấu chưa đọc. | HISUINTERN-570: US-002 |

## 2. Tính năng, quy tắc, luồng và giao diện

### 2.1 HISUINTERN-570: US-001 - Xem ngày của trẻ, sửa và xoá routine

#### Tính năng (Functional Requirements)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Hệ thống phải hiển thị ngày của một trẻ: các routine trong ngày theo thứ tự thời gian. |
| FR-002 | Hệ thống phải cho sửa thời gian và nội dung của routine, ghi lại người sửa. |
| FR-003 | Hệ thống phải cho xoá routine sau khi xác nhận; routine đã xoá ẩn với phụ huynh và vẫn còn trong lịch sử. |

#### Luồng chính (Main flow)

1. Giáo viên chọn một trẻ ở màn routine của lớp. Hệ thống hiển thị ngày của trẻ (FR-001).
2. Giáo viên sửa một routine và lưu; hệ thống ghi người sửa (FR-002; BR-001; BR-002).
3. Giáo viên xoá một routine và xác nhận; routine ẩn với phụ huynh (FR-003; BR-003).

#### Luồng thay thế (Alternative flow)

1. Giáo viên huỷ xác nhận xoá: routine giữ nguyên (FR-003).

#### Quy tắc nghiệp vụ (Business Rules)

| BR ID | Quy tắc |
|---|---|
| BR-001 | Field, kiểm tra dữ liệu, thông báo và phạm vi sửa, xoá routine theo BBA-148 US-002, US-003. |
| BR-002 | Mỗi routine ghi người tạo và người sửa gần nhất; “Logged by” là người đăng nhập, không đổi được. |
| BR-003 | Xoá cần xác nhận; routine đã xoá không hiện với phụ huynh và vẫn có trong lịch sử. |

#### UI Components

| Field / Control | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| Routine row | List | — | Theo thứ tự thời gian | FR-001;BR-002 | Loại, thời gian, nội dung, Logged by, người sửa. |
| Edit | Action | — | — | FR-002;BR-001 | Mở form sửa theo BBA-148. |
| Delete | Action | — | — | FR-003;BR-003 | Xác nhận rồi xoá. |

#### Prototype

| Màn hình | Link prototype |
|---|---|
| HISUINTERN-570: UI-US-001 - Xem ngày của trẻ, sửa và xoá routine | https://bba-teacher.lovable.app/routines |

### 2.2 HISUINTERN-570: US-002 - Đọc note từ nhà

#### Tính năng (Functional Requirements)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-004 | Hệ thống phải hiển thị note từ nhà dưới “From the family”, kèm người viết và thời điểm, ở chế độ chỉ xem. |
| FR-005 | Hệ thống phải đánh dấu trên dòng trẻ khi có note từ nhà chưa đọc, cho đến khi giáo viên mở ngày của trẻ. |

#### Luồng chính (Main flow)

1. Phụ huynh viết note từ nhà trên Parents App (BR-004).
2. Dòng trẻ ở màn routine của lớp có dấu note chưa đọc (FR-005).
3. Giáo viên mở ngày của trẻ; note hiện dưới “From the family” với người viết, thời điểm; dấu chưa đọc biến mất (FR-004; FR-005; BR-005).

#### Quy tắc nghiệp vụ (Business Rules)

| BR ID | Quy tắc |
|---|---|
| BR-004 | Phụ huynh viết được một note từ nhà mỗi ngày, về giấc ngủ, ăn uống, tâm trạng. |
| BR-005 | Nhân viên chỉ đọc note từ nhà, không sửa, không xoá. |

#### UI Components

| Field / Control | Type | Required | Default / State | Validation | Behaviour |
|---|---|---|---|---|---|
| From the family | Section | — | Ẩn khi không có note | FR-004;BR-005 | Note, người viết, thời điểm; chỉ xem. |
| Unread note badge | Badge | — | Ẩn | FR-005 | Hiện trên dòng trẻ cho đến khi mở ngày của trẻ. |

#### Prototype

| Màn hình | Link prototype |
|---|---|
| HISUINTERN-570: UI-US-002 - Đọc note từ nhà | https://bba-teacher.lovable.app/routines |
