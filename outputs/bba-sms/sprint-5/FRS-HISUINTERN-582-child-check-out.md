# Functional Requirements Specification — Child Check-out

**Dự án:** Busy Bees Asia SMS · **Module:** Attendance App (iPad tại cổng) — Kiosk · **Tính năng:** HISUINTERN-582 Check-out trẻ  
**Mã tài liệu:** FRD-HISUINTERN-582_Child_Check_Out · **Sprint:** 5 · **Phiên bản:** 0.1 · **Trạng thái:** BẢN NHÁP CHỜ XÁC NHẬN · **Ngày:** 01/12/2026  
**Người soạn:** Business Analysis · **Người review:** HaiNguyen · **Người duyệt:** BBA

## 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 01/12/2026 | Business Analysis | Khởi tạo |  |

**Mức sẵn sàng:** Đã đặc tả User Story, FR, quy tắc, kiểm tra, dữ liệu, tiêu chí nghiệm thu.

## 2. Mục đích và bối cảnh

Tài liệu đặc tả việc check-out trẻ tại cổng trên Attendance App: ghi giờ về, người đón trong danh sách đã duyệt, ảnh bàn giao; chặn check-out khi trẻ chưa check-in; báo phụ huynh kèm tên người đón (Plane HISUINTERN-582; SRS ATT 2.3).

## 3. Phạm vi và ranh giới phase

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Check-out một lần mỗi trẻ mỗi ngày; giờ về; người đón từ danh sách đã duyệt; ảnh bàn giao; chặn check-out trước check-in; trẻ đi xe bus; thông báo cho phụ huynh. | Chi tiết xác minh người đón (BBA-150) và chụp ảnh (BBA-149); check-in (HISUINTERN-581); yêu cầu huỷ (HISUINTERN-584). |

## 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| Nhân viên tại cổng | Trẻ của Centre theo phạm vi iPad. | Check-out trẻ. Không ghi tên người bấm nút (SRS ATT BR-ATT-004). |
| Phụ huynh (Guardian) | Con của mình. | Nhận thông báo check-out có tên người đón (SRS ATT 6.1). |

## 5. Tổng quan tính năng và phân rã chức năng

| Module | Tính năng | Mô tả | User Story |
|---|---|---|---|
| Kiosk | Check-out trẻ | Ghi giờ về, người đón đã duyệt, ảnh; thông báo phụ huynh. | HISUINTERN-582: US-001 |

## 6. Yêu cầu chức năng theo User Story

### 6.1 HISUINTERN-582: US-001 - Check-out trẻ

#### User Story

Là nhân viên tại cổng, tôi muốn ghi nhận trẻ về cùng đúng người được phép đón, để giao trẻ an toàn và phụ huynh biết ai đã đón.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Hệ thống phải cho check-out mỗi trẻ một lần mỗi ngày; giờ mặc định là hiện tại, nhân viên sửa được (SRS ATT 2.3). |
| FR-002 | Hệ thống phải cho chọn người đón chỉ từ danh sách người đón đã duyệt của trẻ (SRS ATT 2.3; BBA-150). |
| FR-003 | Hệ thống phải yêu cầu ảnh bàn giao khi check-out (SRS ATT 2.3; BBA-149). |
| FR-004 | Hệ thống phải chặn check-out khi trẻ chưa check-in và gợi ý Check in trước (SRS ATT 2.3). |
| FR-005 | Hệ thống phải gửi thông báo check-out cho phụ huynh, có tên người đón (SRS ATT 2.3; 6.1). |

#### Functional Flow - Main (Luồng chính)

1. Nhân viên tìm trẻ ở danh sách (HISUINTERN-580) và mở Check out.
2. Nhân viên chọn người đón trong danh sách đã duyệt (FR-002; BR-002).
3. Nhân viên chụp ảnh bàn giao (FR-003).
4. Nhân viên giữ giờ hiện tại hoặc sửa giờ, rồi lưu (FR-001).
5. Hệ thống lưu check-out và gửi thông báo cho phụ huynh có tên người đón (FR-005; BR-004).

#### Functional Flow - Alternative (Luồng thay thế)

1. Trẻ đi xe bus: nhân viên lọc theo xe; check-out từng trẻ, mỗi trẻ một ảnh chụp cùng phụ xe; người nhận trẻ là phụ xe của công ty bus (BR-005).
2. Người đến đón không có trong danh sách: không check-out; xử lý theo BBA-150 (BR-002).

#### Functional Flow - Exception (Luồng ngoại lệ)

1. Trẻ chưa check-in: không check-out được; màn hình giải thích và gợi ý Check in trước (FR-004; BR-003).
2. Trẻ đã check-out hôm nay: không check-out lần hai (BR-001).
3. Thiếu người đón hoặc ảnh: không lưu (VAL-001).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-001 | Mỗi trẻ check-out một lần mỗi ngày (SRS ATT 2.3; BR-ATT-001). |
| BR-002 | Chỉ người có trong danh sách người đón đã duyệt của trẻ mới được đón; không có lựa chọn người lạ, đón tạm thời hay cho phép ngoại lệ (SRS ATT BR-ATT-005; S4-Q Q-75-02, Q-75-04). |
| BR-003 | Không check-out được trẻ chưa check-in (SRS ATT BR-ATT-007). |
| BR-004 | Thông báo check-out gửi phụ huynh khi bản ghi lên SMS, có tên người đón và giờ check-out thực tế; không nhắc nhân viên tại cổng (SRS ATT BR-ATT-049 đến BR-ATT-051). |
| BR-005 | Trẻ đi xe bus check-out từng trẻ, có ảnh; người nhận trẻ về là phụ xe của công ty bus (SRS ATT BR-ATT-008; S4-Q Q-75-10). |

#### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | Lưu check-out khi chưa chọn người đón hoặc chưa có ảnh. | Không lưu; yêu cầu bổ sung (SRS ATT 2.3; BR-ATT-006). |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| HISUINTERN-582: UI-US-001 - Check-out trẻ | https://bba-attendance-visitor.lovable.app/ |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Người đón | Chọn | Có | Trống | FR-002;VAL-001 | Chỉ người đã duyệt của trẻ (BBA-150). |
| Ảnh bàn giao | Ảnh | Có | — | FR-003;VAL-001 | Theo BBA-149. |
| Giờ check-out | Giờ | Có | Hiện tại | FR-001 | Sửa được. |
| Check in trước | Thao tác | — | Hiện khi trẻ chưa check-in | FR-004;BR-003 | Mở check-in của trẻ. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-001 | Bản ghi check-out lưu trẻ, ngày, giờ, người đón, ảnh (SRS ATT 2.3). |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-001 | Emma đã check-in; bà ngoại có trong danh sách đã duyệt | nhân viên chọn bà ngoại, chụp ảnh, lưu | Emma có bản ghi check-out với người đón là bà ngoại; mẹ nhận thông báo có tên bà ngoại | FR-001;FR-002;FR-003;FR-005;BR-004;DATA-001 |
| AC-002 | Leo chưa check-in hôm nay | nhân viên mở Check out của Leo | không check-out được; màn hình giải thích và gợi ý Check in trước | FR-004;BR-003 |
| AC-003 | Một người không có trong danh sách đến đón Mia | nhân viên tìm người này trong danh sách | không có người này; không check-out được cho đến khi người này được thêm và duyệt | FR-002;BR-002 |
| AC-004 | Emma đã check-out lúc 17:30 | nhân viên mở Emma | không có thao tác check-out lần hai | BR-001 |
| AC-005 | Nhân viên chưa chụp ảnh | nhân viên lưu check-out | không lưu; yêu cầu chụp ảnh | VAL-001 |
| AC-006 | Xe bus A chở 7 trẻ về | nhân viên lọc theo xe bus A | check-out từng trẻ, mỗi trẻ một ảnh; người nhận là phụ xe | BR-005 |

#### Dependencies (Phụ thuộc)

Danh sách trẻ ở cổng (HISUINTERN-580); check-in (HISUINTERN-581); xác minh người đón (BBA-150); ảnh bàn giao (BBA-149); thông báo Parents App.

## 7. Phụ lục

### Phụ lục A. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRD này |
|---|---|
| Phụ xe | Người của công ty bus nhận trẻ khi trẻ về bằng xe bus (S4-Q Q-75-10). |

### Phụ lục B. Nguồn tham chiếu

| Tên viết tắt | Tài liệu | Ghi chú |
|---|---|---|
| SRS ATT | BBA-SMS-SRS-Attendance-App v0.1 (14/10/2026): P1, P2, 2.1–2.5, BR-ATT-001 đến BR-ATT-051, 6.1 | Nguồn chính của Attendance App. |
| SRS OPS | SRS Phase 1 Daily Operations: BR-OPS-001 đến BR-OPS-012 (tra qua Let Quill) | Quy tắc check-in, check-out, nhiệt độ dùng chung với SMS web. |
| S4-Q | Bảng tổng hợp câu hỏi làm rõ và phản hồi SMS Sprint 4 (BBA_SMS_S4_Tổng hợp câu hỏi phản hồi.xlsx) | Câu trả lời của BBA; ưu tiên khi khác SRS. |
| SRS CHF | BBA-SMS-SRS-Children-and-Families v0.1: 1.5 Authorised pickup, BR-CHF-036 đến BR-CHF-041 | Danh sách người đón được duyệt. |
| SRS PAR | BBA-SMS-SRS-Parents-App v0.1: 3.1 Attendance, BR-PAR-013 đến BR-PAR-015 | Phụ huynh xem điểm danh. |
| PRD ATT | Busy Bees Asia — Attendance App, Product Requirements Document (tra qua Let Quill) | “who is here, and who is not”; iPad của Centre tại cổng. |
| Plane | Mô tả task trên Plane (BBA WBS P1) | Phạm vi task. |
| Prototype | https://bba-attendance-visitor.lovable.app/ | Màn Attendance App. |
