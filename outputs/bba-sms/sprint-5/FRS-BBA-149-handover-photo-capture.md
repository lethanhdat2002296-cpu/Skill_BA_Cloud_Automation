# Functional Requirements Specification — Chụp ảnh bàn giao trẻ

**Dự án:** Busy Bees Asia SMS · **Module:** Attendance App (iPad tại cổng) — Kiosk · **Tính năng:** BBA-149 Handover photo capture  
**Mã tài liệu:** FRS-4.4.1.03_Handover_Photo_Capture · **Sprint:** 5 · **Phiên bản:** 0.2 · **Trạng thái:** BẢN NHÁP CHỜ XÁC NHẬN · **Ngày:** 01/12/2026  
**Người soạn:** Business Analysis · **Người rà soát:** HaiNguyen · **Người duyệt:** BBA

## 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 26/11/2026 | Business Analysis | Khởi tạo |  |

**Mức sẵn sàng:** Tài liệu đã có User Story, yêu cầu chức năng, quy tắc nghiệp vụ, kiểm tra dữ liệu và tiêu chí nghiệm thu. Chính sách lưu ảnh còn chờ BBA xác nhận ở mục 7.

## 2. Mục đích và bối cảnh

Mỗi lần nhận trẻ (check-in) hoặc trả trẻ (check-out) tại cổng, nhân viên dùng Attendance App để chụp ảnh trẻ cùng người đưa hoặc người đón. Hệ thống lưu ảnh kèm bản ghi điểm danh để đối chiếu khi cần (Plane BBA-149). Phụ huynh có thể xem ảnh bàn giao của con mình trên Parents App (S4-Q Q-81-02).

## 3. Phạm vi chức năng

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Chụp ảnh bắt buộc khi nhận hoặc trả trẻ. Nhân viên có thể đổi camera, xem lại ảnh và chụp lại trước khi lưu. Hệ thống lưu ảnh cùng bản ghi điểm danh và hiển thị ảnh bàn giao trên Parents App. | Chọn người đưa (HISUINTERN-581) và người đón (BBA-150, HISUINTERN-582). Đo nhiệt độ (BBA-151) và hủy bản ghi điểm danh (SRS ATT 2.5). Xem và xuất ảnh trên SMS Web. Nhận diện khuôn mặt nằm ngoài Phase 1 (SRS CHF 1.2). |

## 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| Nhân viên tại cổng | Trẻ thuộc Centre trong phạm vi được cấp quyền. | Chụp ảnh bàn giao khi nhận hoặc trả trẻ. Ảnh và bản ghi điểm danh không ghi tên nhân viên thực hiện thao tác (SRS ATT BR-ATT-004). |
| Phụ huynh (Guardian) | Con của phụ huynh. | Xem ảnh bàn giao của con trên Parents App (S4-Q Q-81-02). |
| Hệ thống | Bản ghi điểm danh của trẻ. | Lưu ảnh cùng bản ghi điểm danh. |

## 5. Tổng quan tính năng và phân rã chức năng

| Module | Tính năng | Mô tả | User Story |
|---|---|---|---|
| Kiosk | Chụp ảnh bàn giao | Mỗi lần nhận hoặc trả trẻ cần một ảnh bàn giao. Hệ thống lưu ảnh cùng bản ghi điểm danh tương ứng. | BBA-149: US-001 |

## 6. Yêu cầu chức năng theo User Story

### 6.1 BBA-149: US-001 - Chụp ảnh bàn giao

#### User Story

Là nhân viên tại cổng, tôi muốn chụp ảnh trẻ cùng người đưa hoặc người đón mỗi lần nhận hoặc trả trẻ để có ảnh đối chiếu khi cần.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Mỗi lần check-in hoặc check-out cần một ảnh bàn giao. Hệ thống chỉ lưu bản ghi khi đã có ảnh (SRS ATT 2.2, 2.3; BR-ATT-006). |
| FR-002 | Hệ thống mở camera toàn màn hình để nhân viên chụp ảnh, chuyển giữa camera trước và sau, chụp lại và lưu ảnh (SRS ATT 2.2). |
| FR-003 | Hệ thống lưu ảnh bàn giao cùng bản ghi điểm danh tương ứng của trẻ (Plane BBA-149). |
| FR-004 | Trên Parents App, phụ huynh có thể xem ảnh bàn giao của con mình ở lượt check-in và lượt check-out (S4-Q Q-81-02; SRS PAR 3.1). |

#### Functional Flow - Main (Luồng chính)

1. Nhân viên mở thao tác check-in hoặc check-out của trẻ (HISUINTERN-581, HISUINTERN-582).
2. Nhân viên mở camera và chụp ảnh trẻ cùng người đưa hoặc người đón (FR-001; FR-002).
3. Nhân viên xem ảnh vừa chụp rồi chọn dùng ảnh hoặc chụp lại (FR-002).
4. Nhân viên lưu lượt check-in hoặc check-out. Hệ thống lưu ảnh cùng bản ghi điểm danh tương ứng (FR-003; BR-001).
5. Phụ huynh xem ảnh bàn giao của con trên Parents App (FR-004; BR-004).

#### Functional Flow - Alternative (Luồng thay thế)

1. Với trẻ đi xe buýt, nhân viên lọc danh sách theo xe rồi check-in hoặc check-out lần lượt từng trẻ. Mỗi trẻ có một ảnh riêng chụp cùng phụ xe (BR-002).
2. Nhân viên có thể chuyển giữa camera trước và camera sau trước khi chụp (FR-002).

#### Functional Flow - Exception (Luồng ngoại lệ)

1. Nếu chưa có ảnh, hệ thống yêu cầu chụp ảnh trước khi lưu lượt check-in hoặc check-out (FR-001; VAL-001).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-001 | Mỗi lượt check-in hoặc check-out lưu một ảnh bàn giao và thời điểm thực hiện lượt đó (SRS ATT BR-ATT-006; SRS OPS BR-OPS-005). |
| BR-002 | Bộ lọc xe buýt hiển thị trẻ đi cùng xe. Nhân viên thực hiện check-in hoặc check-out riêng cho từng trẻ, với một bản ghi và một ảnh riêng. Khi xe đến, tài xế là người giao trẻ. Khi trẻ về, phụ xe của công ty xe buýt là người nhận trẻ. Giáo viên chụp ảnh từng trẻ cùng phụ xe khi xe đến và trước khi xe đi. Quy định check-in theo nhóm trong SRS ATT BR-ATT-008 khác với phản hồi Q-75-10 (S4-Q). Áp dụng phản hồi Q-75-10. |
| BR-003 | Tên nhân viên thực hiện thao tác không được ghi trên ảnh hoặc trong bản ghi điểm danh (SRS ATT BR-ATT-004). |
| BR-004 | Phụ huynh chỉ được xem ảnh bàn giao của con mình (S4-Q Q-81-02; SRS PAR BR-PAR-003). |
| BR-005 | Khi bản ghi điểm danh đã được chuyển lên SMS, nhân viên không thể sửa hoặc xóa bản ghi hay ảnh đi kèm trên iPad. Nếu cần hủy bản ghi, nhân viên gửi yêu cầu hủy (SRS ATT BR-ATT-018, BR-ATT-019). |

#### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | Nhân viên chọn lưu lượt check-in hoặc check-out khi chưa có ảnh. | Hệ thống yêu cầu chụp ảnh trước khi lưu và giữ lượt điểm danh ở trạng thái chưa lưu (SRS ATT 2.2, 2.3, trường “Required”). |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-149: UI-US-001 - Chụp ảnh bàn giao | https://bba-attendance-visitor.lovable.app/ |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Camera | Màn hình chụp | Có | Mở toàn màn hình | FR-002 | Cho phép chụp ảnh, đổi camera, chụp lại và lưu. |
| Ảnh bàn giao | Ảnh | Có | — | FR-001;VAL-001 | Cho nhân viên xem ảnh đã chụp trước khi lưu. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-001 | Hệ thống lưu ảnh bàn giao kèm bản ghi điểm danh tương ứng. Bản ghi gồm trẻ, ngày, loại lượt điểm danh (check-in hoặc check-out) và thời điểm thực hiện (Plane BBA-149; SRS ATT BR-ATT-006). Thời hạn lưu ảnh còn chờ xác nhận theo OQ-01. |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-001 | Emma chưa có bản ghi check-in. | Nhân viên chọn lưu check-in khi chưa chụp ảnh. | Hệ thống yêu cầu chụp ảnh trước khi lưu. | FR-001;VAL-001 |
| AC-002 | Nhân viên đã chụp ảnh nhưng ảnh bị mờ. | Nhân viên chụp lại ảnh rồi lưu. | Bản ghi check-in lưu ảnh mới. | FR-002;BR-001 |
| AC-003 | Xe buýt A có 7 trẻ. | Nhân viên lọc danh sách theo xe buýt A và thực hiện check-in. | Nhân viên lưu từng trẻ riêng. Mỗi trẻ có một bản ghi check-in và một ảnh bàn giao. | BR-002 |
| AC-004 | Emma đã check-out lúc 17:30 và có ảnh bàn giao. | Mẹ Emma mở mục Attendance trên Parents App. | Mẹ Emma thấy ảnh bàn giao lúc check-out của Emma. Quyền xem ảnh giới hạn ở con mình. | FR-003;FR-004;BR-004;DATA-001 |
| AC-005 | Bản ghi check-in của Emma đã được chuyển lên SMS. | Nhân viên muốn thay ảnh bàn giao trên iPad. | Ảnh đã lưu không thể sửa trên iPad. Nhân viên gửi yêu cầu hủy bản ghi. | BR-005 |
| AC-006 | Nhân viên đã check-in Emma. | Nhân viên mở bản ghi điểm danh. | Bản ghi không hiển thị tên nhân viên đã thực hiện thao tác. | BR-003 |

#### Dependencies (Phụ thuộc)

Check-in (HISUINTERN-581), check-out (HISUINTERN-582), mục Attendance trên Parents App (HISUINTERN-546) và quy trình hủy bản ghi điểm danh (SRS ATT 2.5).

## 7. Câu hỏi mở

| Mã câu hỏi | Quyết định cần có | Người quyết định | Ưu tiên | Quyết định của BBA |
|---|---|---|---|---|
| OQ-01 | Cần xác nhận thời hạn lưu ảnh bàn giao, ai được quyền xem và xuất ảnh, và hệ thống có tự ẩn hoặc xóa ảnh hay không. Câu hỏi Q-75-12 (S4-Q) chưa có phản hồi. Task BBA-149 trên Plane có đề cập quy tắc lưu ảnh (“retention rule”). | BBA | Cao |  |

## 8. Phụ lục

### Phụ lục A. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRS này |
|---|---|
| Ảnh bàn giao | Ảnh chụp trẻ cùng người đưa khi check-in hoặc cùng người đón khi check-out. |
| Bản ghi điểm danh | Bản ghi cho một lượt check-in hoặc check-out của trẻ trong ngày (SRS ATT BR-ATT-001). |

### Phụ lục B. Nguồn tham chiếu

| Tên viết tắt | Tài liệu | Ghi chú |
|---|---|---|
| SRS ATT | BBA-SMS-SRS-Attendance-App v0.1 (14/10/2026): P1, P2, 2.1–2.5, BR-ATT-001 đến BR-ATT-051, 6.1 | Nguồn chính của Attendance App. |
| SRS OPS | SRS Phase 1 Daily Operations: BR-OPS-001 đến BR-OPS-012 (tra qua Let Quill) | Quy tắc nhận trẻ, trả trẻ và ghi nhiệt độ dùng chung với SMS Web. |
| S4-Q | Bảng tổng hợp câu hỏi làm rõ và phản hồi SMS Sprint 4 (BBA_SMS_S4_Tổng hợp câu hỏi phản hồi.xlsx) | Ưu tiên áp dụng phản hồi của BBA khi nội dung khác với SRS. |
| SRS CHF | BBA-SMS-SRS-Children-and-Families v0.1: 1.5 Authorised pickup, BR-CHF-036 đến BR-CHF-041 | Danh sách người đón được duyệt. |
| SRS PAR | BBA-SMS-SRS-Parents-App v0.1: 3.1 Attendance, BR-PAR-013 đến BR-PAR-015 | Mô tả cách phụ huynh xem thông tin điểm danh. |
| PRD ATT | Busy Bees Asia — Attendance App, Product Requirements Document (tra qua Let Quill) | “who is here, and who is not”; iPad của Centre tại cổng. |
| Plane | Mô tả task trên Plane (BBA WBS P1) | Phạm vi task. |
| Prototype | https://bba-attendance-visitor.lovable.app/ | Giao diện Attendance App. |
