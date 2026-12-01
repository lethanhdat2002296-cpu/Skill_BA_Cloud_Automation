# Functional Requirements Specification — Attendance (Parents App)

**Dự án:** Busy Bees Asia SMS · **Module:** Parents App · **Tính năng:** HISUINTERN-546 Xem điểm danh  
**Mã tài liệu:** FRD-HISUINTERN-546_Parent_Attendance · **Sprint:** 5 · **Phiên bản:** 0.1 · **Trạng thái:** BẢN NHÁP CHỜ XÁC NHẬN · **Ngày:** 01/12/2026  
**Người soạn:** Business Analysis · **Người review:** HaiNguyen · **Người duyệt:** BBA

## 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 01/12/2026 | Business Analysis | Khởi tạo |  |

**Mức sẵn sàng:** Đã đặc tả User Story, FR, quy tắc, kiểm tra, dữ liệu, tiêu chí nghiệm thu.

## 2. Mục đích và bối cảnh

Tài liệu đặc tả màn Attendance trên Parents App: phụ huynh xem điểm danh từng ngày của con (giờ đến, giờ về, người đưa, người đón, ảnh bàn giao, nhiệt độ), tổng kết tháng và lý do ngày vắng (Plane HISUINTERN-546; SRS PAR 3.1).

## 3. Phạm vi và ranh giới phase

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Bản ghi theo ngày: giờ check-in, check-out, người đưa, người đón, ảnh bàn giao, các lần đo nhiệt độ; tổng kết tháng; lý do ngày vắng; chọn ngày. | Check-in, check-out (nhân viên làm tại cổng; SRS PAR BR-PAR-012); gửi yêu cầu nghỉ (SRS PAR 3.3); routine (BBA-146). |

## 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| Phụ huynh (Guardian) | Con của mình theo BBA-145. | Xem điểm danh của con. |

## 5. Tổng quan tính năng và phân rã chức năng

| Module | Tính năng | Mô tả | User Story |
|---|---|---|---|
| Attendance & day | Xem điểm danh | Bản ghi theo ngày, tổng kết tháng, lý do ngày vắng. | HISUINTERN-546: US-001 |

## 6. Yêu cầu chức năng theo User Story

### 6.1 HISUINTERN-546: US-001 - Xem điểm danh của con

#### User Story

Là phụ huynh, tôi muốn xem con đến, về lúc nào, ai đưa đón, nhiệt độ trong ngày, để yên tâm về ngày của con.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Hệ thống phải hiển thị bản ghi theo ngày: giờ check-in, giờ check-out, người đưa, người đón (SRS PAR 3.1). |
| FR-002 | Hệ thống phải hiển thị ảnh bàn giao lúc check-in và lúc check-out (SRS PAR 3.1; S4-Q Q-81-02). |
| FR-003 | Hệ thống phải hiển thị mọi lần đo nhiệt độ trong ngày kèm giờ và nhãn (SRS PAR 3.1). |
| FR-004 | Hệ thống phải hiển thị tổng kết tháng: số ngày có mặt, số ngày vắng; và lý do của ngày vắng: nghỉ phép, Centre đóng cửa, ngày lễ, hoặc vắng (SRS PAR 3.1). |
| FR-005 | Hệ thống phải cho chọn ngày bất kỳ kể từ ngày con bắt đầu học (SRS PAR 3.1). |

#### Functional Flow - Main (Luồng chính)

1. Phụ huynh mở Attendance. Hệ thống hiển thị bản ghi hôm nay của con đang chọn (FR-001; BR-001).
2. Phụ huynh xem giờ đến, giờ về, người đưa, người đón, ảnh bàn giao, nhiệt độ (FR-001; FR-002; FR-003; BR-002; BR-003).
3. Phụ huynh xem tổng kết tháng hoặc chọn ngày khác (FR-004; FR-005).

#### Functional Flow - Alternative (Luồng thay thế)

1. Ngày con vắng: hiển thị lý do của ngày đó (FR-004).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-001 | Phụ huynh chỉ xem điểm danh của con mình (SRS PAR BR-PAR-003; BBA-145). |
| BR-002 | App hiện người đưa và người đón, không bao giờ hiện nhân viên ghi nhận (SRS PAR BR-PAR-013; SRS ATT BR-ATT-004). |
| BR-003 | Một ngày có thể có nhiều lần đo nhiệt độ, mỗi lần có nhãn do nhân viên nhập; số đo từ 37.5°C trở lên được đánh dấu là cao (SRS PAR BR-PAR-014). |
| BR-004 | Không bao giờ hiện cờ đi muộn cho phụ huynh (SRS PAR BR-PAR-015; SRS ATT BR-ATT-009; S4-Q Q-77-05). |
| BR-005 | Chỉ nhân viên check-in, check-out trẻ; phụ huynh không check-in, check-out được (SRS PAR BR-PAR-012). |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| HISUINTERN-546: UI-US-001 - Xem điểm danh của con | https://bba-parents.lovable.app/attendance |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Ngày | Chọn ngày | Có | Hôm nay | FR-005 | Từ ngày con bắt đầu học. |
| Bản ghi ngày | Hiển thị | — | — | FR-001;FR-002;BR-002 | Giờ check-in, check-out, người đưa, người đón, ảnh bàn giao. |
| Nhiệt độ | Danh sách | — | — | FR-003;BR-003 | Giờ, giá trị, nhãn; đánh dấu khi từ 37.5°C. |
| Tổng kết tháng | Hiển thị | — | Tháng đang xem | FR-004 | Số ngày có mặt, số ngày vắng. |
| Lý do ngày vắng | Nhãn | — | — | FR-004 | Nghỉ phép, Centre đóng cửa, ngày lễ, vắng. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-001 | Phụ huynh chỉ xem; màn Attendance không tạo hay thay đổi bản ghi điểm danh (SRS PAR BR-PAR-012). |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-001 | Emma check-in 08:10 do mẹ đưa, check-out 17:30 do bà ngoại đón | Sarah mở Attendance hôm nay | hiện 08:10, mẹ, 17:30, bà ngoại, ảnh lúc check-in và check-out; không có tên nhân viên | FR-001;FR-002;BR-002;DATA-001 |
| AC-002 | Emma có 2 lần đo: 36.6°C On arrival, 37.6°C After nap | Sarah xem nhiệt độ | hiện cả 2 lần với giờ, nhãn; 37.6°C được đánh dấu cao | FR-003;BR-003 |
| AC-003 | Emma check-in 09:20, sau cut-off của Centre | Sarah xem ngày đó | không có cờ đi muộn | BR-004 |
| AC-004 | Tháng 11 Emma có 18 ngày có mặt, 2 ngày vắng, trong đó 1 ngày nghỉ phép | Sarah xem tổng kết tháng 11 | hiện 18 ngày có mặt, 2 ngày vắng; ngày nghỉ phép ghi lý do nghỉ phép | FR-004 |
| AC-005 | Emma bắt đầu học ngày 03/11/2026 | Sarah mở chọn ngày | chọn được ngày bất kỳ từ 03/11/2026 | FR-005 |
| AC-006 | Noah không phải con của Sarah | Sarah tìm điểm danh của Noah | không xem được | BR-001 |
| AC-007 | Sarah mở Attendance | Sarah tìm thao tác check-in | không có thao tác check-in, check-out | BR-005 |

#### Dependencies (Phụ thuộc)

Check-in, check-out (HISUINTERN-581, HISUINTERN-582); ảnh bàn giao (BBA-149); nhiệt độ (BBA-151); nghỉ phép (SRS PAR 3.3); lịch đóng cửa, ngày lễ (SMS); BBA-145.

## 7. Phụ lục

### Phụ lục A. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRD này |
|---|---|
| Tổng kết tháng | Số ngày có mặt và số ngày vắng của con trong tháng (SRS PAR 3.1). |

### Phụ lục B. Nguồn tham chiếu

| Tên viết tắt | Tài liệu | Ghi chú |
|---|---|---|
| SRS PAR | BBA-SMS-SRS-Parents-App v0.1 (14/10/2026): 1.2 My children, 3.1 Attendance, BR-PAR-001 đến BR-PAR-016 | Nguồn chính của Parents App. |
| WF PAR | Parent App To-Be Workflows for Busy Bees Asia: “One Account, Every Centre” (tra qua Let Quill) | Một tài khoản thấy mọi con. |
| SRS ATT | BBA-SMS-SRS-Attendance-App v0.1: BR-ATT-004, BR-ATT-009, BR-ATT-049, 6.1 | Bản ghi điểm danh phụ huynh xem. |
| S4-Q | Bảng tổng hợp câu hỏi làm rõ và phản hồi SMS Sprint 4 | Câu trả lời của BBA. |
| BBA-145 | FRS BBA-145 Child switcher (bản BA sửa ngày 01/12/2026) | Điều kiện danh sách con, chuyển trẻ. |
| Plane | Mô tả task trên Plane | Phạm vi task. |
