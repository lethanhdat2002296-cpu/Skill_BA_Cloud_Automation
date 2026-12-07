# Functional Requirements Specification — Authorised Pickup Verification

**Dự án:** Busy Bees Asia SMS · **Module:** Attendance App (iPad tại cổng) — Kiosk · **Tính năng:** BBA-150 Authorised pickup verification  
**Mã tài liệu:** FRS-4.4.1.04_Authorised_Pickup_Verification · **Sprint:** 5 · **Phiên bản:** 0.2 · **Trạng thái:** BẢN NHÁP CHỜ XÁC NHẬN · **Ngày:** 01/12/2026  
**Người soạn:** Business Analysis · **Người rà soát:** HaiNguyen · **Người duyệt:** BBA

## 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 26/11/2026 | Business Analysis | Khởi tạo |  |
| 0.2 | 01/12/2026 | Business Analysis | Cập nhật theo SRS Attendance App, SRS Children & Families, phản hồi Sprint 4 và Plane. Bổ sung nguồn cho từng quy tắc. |  |

**Mức sẵn sàng:** Tài liệu đã có User Story, yêu cầu chức năng, quy tắc nghiệp vụ, quy tắc kiểm tra, yêu cầu dữ liệu và tiêu chí nghiệm thu.

## 2. Mục đích và bối cảnh

Khi làm thủ tục trả trẻ (check-out) tại cổng, Attendance App hiển thị danh sách người được phép đón trẻ, kèm tên, ảnh và trạng thái. Nhân viên dùng danh sách để chọn người đến đón và xử lý trường hợp người đó chưa có tên trong danh sách (Plane BBA-150).

Nhân viên chỉ giao trẻ cho người có tên trong danh sách người đón đã được duyệt của trẻ. Quy định này áp dụng cho mọi lượt check-out (S4-Q Q-75-04).

## 3. Phạm vi chức năng

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Hiển thị danh sách người đón đã được duyệt, cho nhân viên chọn người đón khi check-out và hướng dẫn xử lý khi người đến đón chưa có tên trong danh sách. Lưu tên người đón vào bản ghi và gửi tên đó trong thông báo check-out cho phụ huynh. | Quy trình phụ huynh thêm hoặc xóa người đón trên Parents App và Centre xét duyệt (SRS CHF 1.5). Chụp ảnh bàn giao (BBA-149) và các bước check-out khác (HISUINTERN-582). SRS CHF BR-CHF-041 không hỗ trợ người đón tạm thời một lần. |

## 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| Nhân viên tại cổng | Trẻ thuộc Centre gắn với iPad tại cổng. | Đối chiếu và chọn người đón đã được duyệt. Liên hệ phụ huynh nếu người đến đón chưa có tên. |
| Phụ huynh (Guardian) | Con của phụ huynh. | Thêm người đón trên Parents App. Nhận thông báo check-out có tên người đón. |
| Centre Director / School Admin | Centre do mình phụ trách. | Duyệt người đón mới trên SMS (SRS CHF BR-CHF-037). |

## 5. Tổng quan tính năng và phân rã chức năng

| Module | Tính năng | Mô tả | User Story |
|---|---|---|---|
| Kiosk | Xác minh người đón | Chọn người đón từ danh sách đã được duyệt. Nếu người đến đón chưa có tên, phụ huynh cần bổ sung thông tin và Centre phải duyệt trước khi giao trẻ. | BBA-150: US-001 |

## 6. Yêu cầu chức năng theo User Story

### 6.1 BBA-150: US-001 - Xác minh người đón khi check-out

#### User Story

Là nhân viên tại cổng, tôi muốn đối chiếu người đến đón với danh sách đã được duyệt để giao trẻ đúng người.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Khi nhân viên mở check-out, hệ thống hiển thị danh sách người đón đã được duyệt của trẻ. Mỗi người có ảnh, họ tên và mối quan hệ với trẻ (Plane BBA-150; SRS CHF 1.5). |
| FR-002 | Hệ thống chỉ cho nhân viên chọn người đón từ danh sách đã được duyệt của trẻ (SRS ATT 2.3; BR-ATT-005). |
| FR-003 | Hệ thống lưu tên người đón vào bản ghi check-out và đưa tên này vào thông báo check-out gửi phụ huynh (SRS ATT 2.3; 6.1). |

#### Functional Flow - Main (Luồng chính)

1. Nhân viên mở màn hình check-out của trẻ (HISUINTERN-582).
2. Hệ thống hiển thị danh sách người đón đã được duyệt của trẻ (FR-001; BR-002).
3. Nhân viên đối chiếu người đến đón với ảnh trong danh sách, rồi chọn đúng người (FR-002; BR-001).
4. Nhân viên hoàn tất check-out. Hệ thống lưu tên người đón vào bản ghi và gửi thông báo cho phụ huynh (FR-003; BR-004).

#### Functional Flow - Alternative (Luồng thay thế)

1. Nếu người đến đón chưa có tên trong danh sách, nhân viên dừng check-out và Centre gọi phụ huynh. Phụ huynh bổ sung người đón trên Parents App, sau đó Centre xét duyệt. Khi người đón đã được duyệt và xuất hiện trong danh sách, nhân viên mới chọn người đó để tiếp tục check-out (BR-003).

#### Functional Flow - Exception (Luồng ngoại lệ)

1. Nếu trẻ chưa có người đón nào được duyệt, hệ thống không cho hoàn tất check-out. Centre thực hiện các bước liên hệ phụ huynh, bổ sung thông tin và xét duyệt như ở luồng thay thế (BR-001; BR-003).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-001 | Nhân viên chỉ giao trẻ cho người thuộc danh sách đã được duyệt của trẻ. Mỗi lượt đón áp dụng cùng quy tắc này, kể cả khi người đến đón là người ngoài danh sách hoặc chỉ đón một lần (SRS ATT BR-ATT-005; S4-Q Q-75-02; SRS CHF BR-CHF-041). |
| BR-002 | Danh sách chỉ hiển thị người đón ở trạng thái đã duyệt. Người đang chờ duyệt, bị từ chối hoặc đã bị xóa đều nằm ngoài danh sách chọn (SRS CHF BR-CHF-038). |
| BR-003 | BBA không áp dụng cơ chế cho phép đón ngoại lệ (override). Nếu người đến đón chưa có tên trong danh sách, Centre liên hệ phụ huynh để phụ huynh điền đủ thông tin người đó. Người này chỉ được đón trẻ sau khi Centre duyệt. |
| BR-004 | Thông báo check-out gửi phụ huynh hiển thị tên người đón. Tên nhân viên tại cổng không xuất hiện trong thông báo (SRS ATT 6.1; BR-ATT-051). |

#### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | Nhân viên chọn hoàn tất check-out khi chưa chọn người đón. | Hệ thống yêu cầu chọn một người đón trong danh sách trước khi lưu check-out (SRS ATT 2.3). |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-150: UI-US-001 - Xác minh người đón khi check-out | https://bba-attendance-visitor.lovable.app/ |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Danh sách người đón | Danh sách chọn | Có | Danh sách người đón đã được duyệt cho trẻ | FR-001;BR-002 | Hiển thị ảnh, họ tên và mối quan hệ với trẻ. |
| Người đón | Chọn | Có | Chưa chọn | FR-002;VAL-001 | Chọn một người trong danh sách người đón đã được duyệt. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-001 | Hệ thống lưu người đón đã chọn vào bản ghi check-out (SRS ATT 2.3). |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-001 | Mẹ và bà ngoại của Emma đều đã được duyệt làm người đón. | Nhân viên mở màn hình check-out của Emma. | Danh sách hiển thị mẹ và bà ngoại của Emma, kèm ảnh, họ tên và mối quan hệ với Emma. | FR-001;BR-002 |
| AC-002 | Phụ huynh vừa thêm cô giúp việc vào danh sách người đón và Centre chưa duyệt. | Nhân viên mở màn hình check-out của Emma. | Cô giúp việc chưa xuất hiện trong danh sách người đón có thể chọn. | BR-002 |
| AC-003 | Một người chưa có tên trong danh sách đến đón Emma. | Nhân viên làm thủ tục check-out cho Emma. | Nhân viên chưa thể chọn người này hoặc duyệt đón ngoại lệ. Centre gọi phụ huynh để bổ sung thông tin, sau đó Centre xét duyệt người đón. | FR-002;BR-001;BR-003 |
| AC-004 | Bà ngoại đến đón Emma. | Nhân viên chọn bà ngoại trong danh sách và hoàn tất check-out. | Bản ghi check-out lưu tên bà ngoại. Mẹ Emma nhận thông báo có tên bà ngoại và không có tên nhân viên. | FR-003;BR-004;DATA-001 |
| AC-005 | Nhân viên chưa chọn người đón | Nhân viên chọn hoàn tất check-out. | Hệ thống yêu cầu chọn người đón trước khi lưu, nên lượt check-out vẫn chưa được lưu. | VAL-001 |

#### Dependencies (Phụ thuộc)

Danh sách người đón đã được duyệt (SRS CHF 1.5), chức năng thêm người đón trên Parents App, luồng check-out (HISUINTERN-582) và chụp ảnh bàn giao (BBA-149).

## 7. Phụ lục

### Phụ lục A. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRS này |
|---|---|
| Người đón đã duyệt | Người được phụ huynh thêm trên Parents App và được Centre Director hoặc School Admin duyệt (SRS CHF BR-CHF-036, BR-CHF-037). |
| Override | Cơ chế cho phép người ngoài danh sách đã duyệt đón trẻ trong trường hợp ngoại lệ. BBA không áp dụng cơ chế này (S4-Q Q-75-04). |

### Phụ lục B. Nguồn tham chiếu

| Tên viết tắt | Tài liệu | Ghi chú |
|---|---|---|
| SRS ATT | BBA-SMS-SRS-Attendance-App v0.1 (14/10/2026): P1, P2, 2.1–2.5, BR-ATT-001 đến BR-ATT-051, 6.1 | Nguồn chính của Attendance App. |
| SRS OPS | SRS Phase 1 Daily Operations: BR-OPS-001 đến BR-OPS-012 (tra qua Let Quill) | Quy tắc nhận trẻ, trả trẻ và ghi nhiệt độ dùng chung với SMS Web. |
| S4-Q | Bảng tổng hợp câu hỏi làm rõ và phản hồi SMS Sprint 4 (BBA_SMS_S4_Tổng hợp câu hỏi phản hồi.xlsx) | Ưu tiên áp dụng phản hồi của BBA khi nội dung khác với SRS. |
| SRS CHF | BBA-SMS-SRS-Children-and-Families v0.1: 1.5 Authorised pickup, BR-CHF-036 đến BR-CHF-041 | Quy định về danh sách người đón đã được duyệt. |
| SRS PAR | BBA-SMS-SRS-Parents-App v0.1: 3.1 Attendance, BR-PAR-013 đến BR-PAR-015 | Mô tả cách phụ huynh xem thông tin điểm danh. |
| PRD ATT | Busy Bees Asia — Attendance App, Product Requirements Document (tra qua Let Quill) | “who is here, and who is not”; iPad của Centre tại cổng. |
| Plane | Mô tả task trên Plane (BBA WBS P1) | Phạm vi task. |
| Prototype | https://bba-attendance-visitor.lovable.app/ | Giao diện Attendance App. |
