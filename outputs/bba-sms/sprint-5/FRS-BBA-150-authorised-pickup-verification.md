# Functional Requirements Specification — Authorised Pickup Verification

**Dự án:** Busy Bees Asia SMS · **Module:** Attendance App (iPad tại cổng) — Kiosk · **Tính năng:** BBA-150 Authorised pickup verification  
**Mã tài liệu:** FRD-4.4.1.04_Authorised_Pickup_Verification · **Sprint:** 5 · **Phiên bản:** 0.2 · **Trạng thái:** BẢN NHÁP CHỜ XÁC NHẬN · **Ngày:** 01/12/2026  
**Người soạn:** Business Analysis · **Người review:** HaiNguyen · **Người duyệt:** BBA

## 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 26/11/2026 | Business Analysis | Khởi tạo |  |
| 0.2 | 01/12/2026 | Business Analysis | Viết lại theo SRS Attendance App, SRS Children & Families, câu trả lời Sprint 4 và Plane; mỗi quy tắc ghi nguồn. |  |

**Mức sẵn sàng:** Đã đặc tả User Story, FR, quy tắc, kiểm tra, dữ liệu, tiêu chí nghiệm thu.

## 2. Mục đích và bối cảnh

Tài liệu đặc tả việc xác minh người đón khi check-out tại cổng trên Attendance App: hiển thị người được phép đón trẻ (tên, ảnh, trạng thái), nhân viên chọn người đón trẻ, và xử lý khi người đến đón không có trong danh sách (Plane BBA-150).

Chỉ người có trong danh sách người đón đã được duyệt của trẻ mới được đón trẻ. BBA không dùng cơ chế cho phép ngoại lệ (override) (S4-Q Q-75-04).

## 3. Phạm vi và ranh giới phase

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Hiển thị danh sách người đón đã duyệt của trẻ khi check-out; chọn người đón; xử lý người không có trong danh sách; ghi tên người đón trong bản ghi check-out và thông báo cho phụ huynh. | Phụ huynh thêm, xoá người đón trên Parents App và Centre duyệt (SRS CHF 1.5); ảnh bàn giao (BBA-149); các bước check-out khác (HISUINTERN-582); người đón tạm thời một lần (SRS CHF BR-CHF-041: không hỗ trợ). |

## 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| Nhân viên tại cổng | Trẻ của Centre theo phạm vi iPad. | Xem danh sách người đón đã duyệt; chọn người đón; gọi phụ huynh khi người đến đón không có trong danh sách. |
| Phụ huynh (Guardian) | Con của mình. | Thêm người đón trên Parents App; nhận thông báo check-out kèm tên người đón. |
| Centre Director / School Admin | Centre của mình. | Duyệt người đón mới trên SMS (SRS CHF BR-CHF-037). |

## 5. Tổng quan tính năng và phân rã chức năng

| Module | Tính năng | Mô tả | User Story |
|---|---|---|---|
| Kiosk | Xác minh người đón | Chỉ chọn người đón từ danh sách đã duyệt; người ngoài danh sách không được đón cho đến khi được thêm và duyệt. | BBA-150: US-001 |

## 6. Yêu cầu chức năng theo User Story

### 6.1 BBA-150: US-001 - Xác minh người đón khi check-out

#### User Story

Là nhân viên tại cổng, tôi muốn biết ai được phép đón trẻ và chọn đúng người đón, để chỉ giao trẻ cho người đã được duyệt.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Khi check-out, hệ thống phải hiển thị danh sách người đón đã duyệt của trẻ: ảnh, họ tên, quan hệ (Plane BBA-150; SRS CHF 1.5). |
| FR-002 | Hệ thống phải cho nhân viên chọn người đón chỉ từ danh sách này (SRS ATT 2.3; BR-ATT-005). |
| FR-003 | Hệ thống phải ghi tên người đón vào bản ghi check-out và gửi cho phụ huynh trong thông báo check-out (SRS ATT 2.3; 6.1). |

#### Functional Flow - Main (Luồng chính)

1. Nhân viên mở check-out của trẻ (HISUINTERN-582).
2. Hệ thống hiển thị danh sách người đón đã duyệt của trẻ (FR-001; BR-002).
3. Nhân viên đối chiếu người đến đón với ảnh và chọn người đón trong danh sách (FR-002; BR-001).
4. Nhân viên hoàn tất check-out. Hệ thống ghi tên người đón và gửi thông báo cho phụ huynh (FR-003; BR-004).

#### Functional Flow - Alternative (Luồng thay thế)

1. Người đến đón không có trong danh sách: không check-out cho người này. Centre gọi phụ huynh; phụ huynh thêm người này trên Parents App, Centre duyệt; sau đó nhân viên chọn người này trong danh sách (BR-003).

#### Functional Flow - Exception (Luồng ngoại lệ)

1. Trẻ chưa có người đón nào được duyệt: không có người để chọn, không check-out được; xử lý như luồng thay thế 1 (BR-001; BR-003).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-001 | Chỉ người có trong danh sách người đón đã duyệt của trẻ mới được đón trẻ. Không có lựa chọn người lạ hay đón tạm thời (SRS ATT BR-ATT-005; S4-Q Q-75-02; SRS CHF BR-CHF-041). |
| BR-002 | Danh sách chỉ gồm người ở trạng thái đã duyệt; người đang chờ duyệt, bị từ chối hoặc đã bị xoá không hiển thị (SRS CHF BR-CHF-038). |
| BR-003 | Không có cơ chế cho phép ngoại lệ (override). Khi người lạ đến đón, Centre gọi phụ huynh, phụ huynh điền đủ thông tin người đó, Centre duyệt, rồi người đó mới được đón (S4-Q Q-75-04; SRS ATT BR-ATT-005). Plane BBA-150 ghi “requires CD override”; tài liệu theo câu trả lời Q-75-04 của BBA. |
| BR-004 | Thông báo check-out gửi phụ huynh có tên người đón; không nhắc tên nhân viên tại cổng (SRS ATT 6.1; BR-ATT-051). |

#### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | Hoàn tất check-out khi chưa chọn người đón. | Không lưu; yêu cầu chọn người đón trong danh sách (SRS ATT 2.3). |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-150: UI-US-001 - Xác minh người đón khi check-out | https://bba-attendance-visitor.lovable.app/ |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Danh sách người đón | Danh sách chọn | Có | Người đã duyệt của trẻ | FR-001;BR-002 | Ảnh, họ tên, quan hệ. |
| Người đón | Chọn | Có | Trống | FR-002;VAL-001 | Chọn một người trong danh sách. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-001 | Bản ghi check-out lưu người đón được chọn (SRS ATT 2.3). |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-001 | Danh sách người đón của Emma gồm mẹ và bà ngoại, cả hai đã duyệt | nhân viên mở check-out của Emma | hiện mẹ và bà ngoại với ảnh, họ tên, quan hệ | FR-001;BR-002 |
| AC-002 | Phụ huynh vừa thêm cô giúp việc, chưa được duyệt | nhân viên mở check-out của Emma | cô giúp việc không có trong danh sách | BR-002 |
| AC-003 | Một người không có trong danh sách đến đón Emma | nhân viên tìm cách check-out cho người này | không có lựa chọn người khác hay cho phép ngoại lệ; Centre gọi phụ huynh để thêm và duyệt người này | FR-002;BR-001;BR-003 |
| AC-004 | Bà ngoại đến đón Emma | nhân viên chọn bà ngoại và hoàn tất check-out | bản ghi check-out có tên bà ngoại; mẹ Emma nhận thông báo check-out có tên bà ngoại, không có tên nhân viên | FR-003;BR-004;DATA-001 |
| AC-005 | Nhân viên chưa chọn người đón | nhân viên hoàn tất check-out | không lưu; yêu cầu chọn người đón | VAL-001 |

#### Dependencies (Phụ thuộc)

Danh sách người đón đã duyệt (SRS CHF 1.5); phụ huynh thêm người đón trên Parents App; check-out (HISUINTERN-582); ảnh bàn giao (BBA-149).

## 7. Phụ lục

### Phụ lục A. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRD này |
|---|---|
| Người đón đã duyệt | Người phụ huynh thêm trên Parents App và được Centre Director hoặc School Admin duyệt (SRS CHF BR-CHF-036, BR-CHF-037). |
| Override | Cho phép ngoại lệ để người không có trong danh sách đón trẻ. BBA không dùng (S4-Q Q-75-04). |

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
