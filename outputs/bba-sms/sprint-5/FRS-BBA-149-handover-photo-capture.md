# Functional Requirements Specification — Handover Photo Capture

**Dự án:** Busy Bees Asia SMS · **Module:** Attendance App (iPad tại cổng) — Kiosk · **Tính năng:** BBA-149 Handover photo capture  
**Mã tài liệu:** FRS-4.4.1.03_Handover_Photo_Capture · **Sprint:** 5 · **Phiên bản:** 0.1 · **Trạng thái:** BẢN NHÁP CHỜ XÁC NHẬN · **Ngày:** 01/12/2026  
**Người soạn:** Business Analysis · **Người rà soát:** HaiNguyen · **Người duyệt:** BBA

## 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 26/11/2026 | Business Analysis | Khởi tạo |  |
| 0.1.1 | 22/12/2026 | Business Analysis | BR-002, DATA-001, AC-005: lưu tên tài khoản user đang đăng nhập thực hiện check-in/check-out thay vì tên nhân viên | |

**Mức sẵn sàng:** Tài liệu đã có User Story, yêu cầu chức năng, quy tắc nghiệp vụ, kiểm tra dữ liệu và tiêu chí nghiệm thu.

## 2. Mục đích và bối cảnh

Mỗi lần nhận trẻ (check-in) hoặc trả trẻ (check-out) tại cổng, nhân viên dùng Attendance App để chụp ảnh trẻ cùng người đưa hoặc người đón. Hệ thống lưu ảnh kèm bản ghi điểm danh để đối chiếu khi cần. Phụ huynh có thể xem ảnh bàn giao của con mình trên Parents App.

## 3. Phạm vi chức năng

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Chụp ảnh bắt buộc khi nhận hoặc trả trẻ. Nhân viên có thể đổi camera, xem lại ảnh và chụp lại trước khi lưu. Hệ thống lưu ảnh cùng bản ghi điểm danh và hiển thị ảnh bàn giao trên Parents App. | Nhận diện khuôn mặt nằm ngoài Phase 1. Check-in, check-out trẻ đi xe buýt |

## 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| Nhân viên/Giáo viên | Trẻ thuộc Centre trong phạm vi được cấp quyền. | Chụp ảnh bàn giao khi nhận hoặc trả trẻ. Tên nhân viên/giáo viên thực hiện không hiển thị trên Parents App. |
| Phụ huynh (Guardian) | Con của phụ huynh. | Xem ảnh bàn giao của con trên Parents App. |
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
| FR-001 | Mỗi lần check-in hoặc check-out cần một ảnh bàn giao. Hệ thống chỉ lưu bản ghi khi đã có ảnh. |
| FR-002 | Hệ thống mở camera để nhân viên chụp ảnh, chụp lại và lưu ảnh. |
| FR-003 | Hệ thống lưu ảnh bàn giao cùng bản ghi điểm danh tương ứng của trẻ. |
| FR-004 | Trên Parents App, phụ huynh có thể xem ảnh bàn giao của con mình ở lượt check-in và lượt check-out. |

#### Functional Flow - Main (Luồng chính)

1. Nhân viên mở thao tác check-in hoặc check-out của trẻ.
2. Nhân viên mở camera và chụp ảnh trẻ cùng người đưa hoặc người đón (FR-001; FR-002).
3. Nhân viên xem ảnh vừa chụp rồi chọn dùng ảnh hoặc chụp lại (FR-002).
4. Nhân viên lưu lượt check-in hoặc check-out. Hệ thống lưu ảnh cùng bản ghi điểm danh tương ứng (FR-003; BR-001).
5. Phụ huynh xem ảnh bàn giao của con trên Parents App (FR-004; BR-003).

#### Functional Flow - Alternative (Luồng thay thế)

1. Nhân viên có thể chuyển giữa camera trước và camera sau trước khi chụp (FR-002).

#### Functional Flow - Exception (Luồng ngoại lệ)

1. Nếu chưa có ảnh, hệ thống yêu cầu chụp ảnh trước khi lưu lượt check-in hoặc check-out (FR-001; VAL-001).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-001 | Mỗi lượt check-in hoặc check-out lưu một ảnh bàn giao và thời điểm thực hiện lượt đó. |
| BR-002 | Hệ thống lưu tên tài khoản user đang đăng nhập thực hiện check-in hoặc check-out vào bản ghi điểm danh, không lưu tên nhân viên, vì Attendance App có thể chỉ dùng một tài khoản chung. Parents App không hiển thị thông tin người thực hiện. |
| BR-003 | Phụ huynh chỉ được xem ảnh bàn giao của con mình. |
| BR-004 | Sau khi lưu, nhân viên không thể sửa hoặc xóa bản ghi điểm danh hay ảnh đi kèm. Nếu cần hủy bản ghi, nhân viên gửi yêu cầu hủy kèm lý do qua chức năng hủy (void) kết quả điểm danh. |

#### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | Nhân viên chọn lưu lượt check-in hoặc check-out khi chưa có ảnh. | Hệ thống yêu cầu chụp ảnh trước khi lưu và giữ lượt điểm danh ở trạng thái chưa lưu. |

#### UI Reference (Tham chiếu giao diện)

*Lưu ý: UX/UI hiện tại mang tính tham khảo, chưa chốt.*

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
| DATA-001 | Hệ thống lưu ảnh bàn giao kèm bản ghi điểm danh tương ứng. Bản ghi gồm trẻ, ngày, loại lượt điểm danh (check-in hoặc check-out), thời điểm thực hiện và tên tài khoản user đang đăng nhập thực hiện check-in hoặc check-out. Thời hạn lưu ảnh còn chờ xác nhận theo OQ-01. |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-001 | Emma chưa có bản ghi check-in. | Nhân viên chọn lưu check-in khi chưa chụp ảnh. | Hệ thống yêu cầu chụp ảnh trước khi lưu. | FR-001;VAL-001 |
| AC-002 | Nhân viên đã chụp ảnh nhưng ảnh bị mờ. | Nhân viên chụp lại ảnh rồi lưu. | Bản ghi check-in lưu ảnh mới. | FR-002;BR-001 |
| AC-003 | Emma đã check-out lúc 17:30 và có ảnh bàn giao. | Mẹ Emma mở mục Attendance trên Parents App. | Mẹ Emma thấy ảnh bàn giao lúc check-out của Emma. Quyền xem ảnh giới hạn ở con mình. | FR-003;FR-004;BR-003;DATA-001 |
| AC-004 | Bản ghi check-in của Emma đã được lưu. | Nhân viên muốn thay ảnh bàn giao. | Ảnh và bản ghi đã lưu không sửa hoặc xóa được. Nhân viên gửi yêu cầu hủy bản ghi kèm lý do. | BR-004 |
| AC-005 | Nhân viên dùng tài khoản chung của Centre để check-in Emma. | Mẹ Emma xem lượt check-in trên Parents App. | Parents App không hiển thị thông tin người thực hiện. Bản ghi điểm danh lưu tên tài khoản chung đang đăng nhập khi check-in. | BR-002 |

## 7. Phụ lục

### Phụ lục A. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRS này |
|---|---|
| Ảnh bàn giao | Ảnh chụp trẻ cùng người đưa khi check-in hoặc cùng người đón khi check-out. |
| Bản ghi điểm danh | Bản ghi cho một lượt check-in hoặc check-out của trẻ trong ngày. |
