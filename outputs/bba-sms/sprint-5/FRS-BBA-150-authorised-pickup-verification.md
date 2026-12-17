# Functional Requirements Specification — Authorised Pickup Verification

**Dự án:** Busy Bees Asia SMS · **Module:** Attendance App (iPad tại cổng) — Kiosk · **Tính năng:** BBA-150 Authorised pickup verification  
**Mã tài liệu:** FRS-4.4.1.04_Authorised_Pickup_Verification · **Sprint:** 5 · **Phiên bản:** 0.1 · **Trạng thái:** BẢN NHÁP CHỜ XÁC NHẬN · **Ngày:** 01/12/2026  
**Người soạn:** Business Analysis · **Người rà soát:** HaiNguyen · **Người duyệt:** BBA

## 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 26/11/2026 | Business Analysis | Khởi tạo |  |

**Mức sẵn sàng:** Tài liệu đã có User Story, yêu cầu chức năng, quy tắc nghiệp vụ, quy tắc kiểm tra, yêu cầu dữ liệu và tiêu chí nghiệm thu.

## 2. Mục đích và bối cảnh

Khi làm thủ tục trả trẻ (check-out) tại cổng, Attendance App hiển thị danh sách người được phép đón trẻ, kèm tên, ảnh. Nhân viên dùng danh sách để chọn người đến đón và xử lý trường hợp người đó chưa có tên trong danh sách.

Nhân viên chỉ giao trẻ cho người có tên trong danh sách người đón đã được duyệt của trẻ. Quy định này áp dụng cho mọi lượt check-out.

## 3. Phạm vi chức năng

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Hiển thị danh sách người đón đã được duyệt, cho nhân viên chọn người đón khi check-out. Lưu tên người đón vào bản ghi và gửi tên đó trong thông báo check-out cho phụ huynh. | Quy trình phụ huynh thêm hoặc xóa người đón trên Parents App và Centre xét duyệt. Chụp ảnh bàn giao và các bước check-out khác. Người đón tạm thời một lần. |

## 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| Nhân viên tại cổng | Trẻ thuộc Centre gắn với iPad tại cổng. | Đối chiếu và chọn người đón đã được duyệt. Liên hệ phụ huynh nếu người đến đón chưa có tên. |
| Phụ huynh (Guardian) | Con của phụ huynh. | Thêm người đón trên Parents App. Nhận thông báo check-out có tên người đón. |
| Centre Director / School Admin | Centre do mình phụ trách. | Duyệt người đón mới trên SMS. |

## 5. Tổng quan tính năng và phân rã chức năng

| Module | Tính năng | Mô tả | User Story |
|---|---|---|---|
| Attendance App | Xác minh người đón | Chọn người đón từ danh sách đã được duyệt. Nếu người đến đón chưa có tên, phụ huynh cần bổ sung thông tin và Centre phải duyệt trước khi giao trẻ. | BBA-150: US-001 |

## 6. Yêu cầu chức năng theo User Story

### 6.1 BBA-150: US-001 - Xác minh người đón khi check-out

#### User Story

Là nhân viên tại cổng, tôi muốn đối chiếu người đến đón với danh sách đã được duyệt để giao trẻ đúng người.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Khi nhân viên mở check-out, hệ thống hiển thị danh sách người đón đã được duyệt của trẻ. Mỗi người có ảnh, họ tên và mối quan hệ với trẻ. |
| FR-002 | Hệ thống chỉ cho nhân viên chọn người đón từ danh sách đã được duyệt của trẻ. |
| FR-003 | Hệ thống lưu tên người đón vào bản ghi check-out và đưa tên này vào thông báo check-out gửi phụ huynh. |

#### Functional Flow - Main (Luồng chính)

1. Nhân viên mở màn hình check-out của trẻ.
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
| BR-001 | Nhân viên chỉ giao trẻ cho người thuộc danh sách đã được duyệt của trẻ. Mỗi lượt đón áp dụng cùng quy tắc này. |
| BR-002 | Danh sách chỉ hiển thị người đón ở trạng thái đã duyệt. Người đang chờ duyệt, bị từ chối hoặc đã bị xóa đều nằm ngoài danh sách chọn. |
| BR-003 | BBA không áp dụng cơ chế cho phép đón ngoại lệ (override). Nếu người đến đón chưa có tên trong danh sách, Centre liên hệ phụ huynh để phụ huynh điền đủ thông tin người đó. Người này chỉ được đón trẻ sau khi Centre duyệt. |
| BR-004 | Thông báo check-out gửi phụ huynh hiển thị tên người đón. Tên nhân viên tại cổng không xuất hiện trong thông báo. |

#### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | Nhân viên chọn hoàn tất check-out khi chưa chọn người đón. | Hệ thống yêu cầu chọn một người đón trong danh sách trước khi lưu check-out. |

#### UI Reference (Tham chiếu giao diện)

*Lưu ý: UX/UI hiện tại mang tính tham khảo, chưa chốt.*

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
| DATA-001 | Hệ thống lưu người đón đã chọn vào bản ghi check-out. |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-001 | Mẹ và bà ngoại của Emma đều đã được duyệt làm người đón. | Nhân viên mở màn hình check-out của Emma. | Danh sách hiển thị mẹ và bà ngoại của Emma, kèm ảnh, họ tên và mối quan hệ với Emma. | FR-001;BR-002 |
| AC-002 | Phụ huynh vừa thêm cô giúp việc vào danh sách người đón và Centre chưa duyệt. | Nhân viên mở màn hình check-out của Emma. | Cô giúp việc chưa xuất hiện trong danh sách người đón có thể chọn. | BR-002 |
| AC-003 | Một người chưa có tên trong danh sách đến đón Emma. | Nhân viên làm thủ tục check-out cho Emma. | Nhân viên chưa thể chọn người này hoặc duyệt đón ngoại lệ. Centre gọi phụ huynh để bổ sung thông tin, sau đó Centre xét duyệt người đón. | FR-002;BR-001;BR-003 |
| AC-004 | Bà ngoại đến đón Emma. | Nhân viên chọn bà ngoại trong danh sách và hoàn tất check-out. | Bản ghi check-out lưu tên bà ngoại. Mẹ Emma nhận thông báo có tên bà ngoại và không có tên nhân viên. | FR-003;BR-004;DATA-001 |
| AC-005 | Nhân viên chưa chọn người đón | Nhân viên chọn hoàn tất check-out. | Hệ thống yêu cầu chọn người đón trước khi lưu, nên lượt check-out vẫn chưa được lưu. | VAL-001 |

## 7. Phụ lục

### Phụ lục A. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRS này |
|---|---|
| Người đón đã duyệt | Người được phụ huynh thêm trên Parents App và được Centre Director hoặc School Admin duyệt. |
| Override | Cơ chế cho phép người ngoài danh sách đã duyệt đón trẻ trong trường hợp ngoại lệ. BBA không áp dụng cơ chế này. |
