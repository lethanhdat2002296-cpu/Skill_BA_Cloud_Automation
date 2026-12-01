# Functional Requirements Specification — Child Switcher

**Dự án:** Busy Bees Asia SMS · **Module:** Parents App — Account & Home · **Tính năng:** BBA-145 Child switcher  
**Mã tài liệu:** FRD-4.1.1.01_Child_Switcher · **Sprint:** 5 · **Phiên bản:** 0.1 · **Trạng thái:** BẢN NHÁP CHỜ XÁC NHẬN · **Ngày:** 26/11/2026  
**Người soạn:** Business Analysis · **Người review:** HaiNguyen · **Người duyệt:** BBA

## 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 26/11/2026 | Business Analysis | Khởi tạo | HaiNguyen |

**Mức sẵn sàng:** Đã đặc tả đủ User Story, FR, quy tắc, kiểm tra, dữ liệu, tiêu chí nghiệm thu cho phạm vi đã thống nhất;

## 2. Mục đích và bối cảnh

Tài liệu đặc tả chức năng Child switcher trên Parents App: phụ huynh xem danh sách con của mình và chọn từng trẻ để xem thông tin cơ bản của trẻ, không nhầm lẫn giữa các trẻ.

Để phụ huynh xem được thông tin của một trẻ cần thoả đồng thời 2 điều kiện: trẻ có liên kết với phụ huynh và được khai báo trên SMS, và phụ huynh được cấp quyền xem thông tin của trẻ đó. Quyền được cấp theo từng trẻ.

## 3. Phạm vi và ranh giới phase

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Hiển thị danh sách con của phụ huynh; chọn và chuyển giữa các con để xem thông tin cơ bản của trẻ; trường hợp chưa có con trong tài khoản, chỉ có một con hoặc không xem được thông tin trẻ. | Cấp, thu hồi quyền xem thông tin trẻ cho phụ huynh (SMS); tạo, sửa, gỡ quan hệ phụ huynh – trẻ, hồ sơ trẻ và Guardian (Children & Families trên SMS); đăng nhập, kích hoạt tài khoản (Account & sign-in); ghi danh, chuyển Centre, phân lớp, trạng thái của trẻ; nội dung Child profile, Home, Attendance, Routines, Learning, Fees… (đặc tả riêng); tạo và gửi thông báo. Child card, ghi nhớ trẻ chọn gần nhất, chuyển trẻ khi mở thông báo là hành vi mặc định của app, không đặc tả riêng trong tài liệu này. |

## 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| Phụ huynh (Guardian) | Con của mình (trẻ có liên kết với phụ huynh và phụ huynh được cấp quyền xem, BR-001). | Xem danh sách con; chọn từng con và xem thông tin cơ bản của trẻ. |
| System | Thông tin trẻ và quan hệ phụ huynh – trẻ trên SMS. | Hiển thị đúng các con của phụ huynh; hiển thị thông tin đúng trẻ được chọn. |

## 5. Tổng quan tính năng và phân rã chức năng

| Module | Tính năng | Mô tả | User Story |
|---|---|---|---|
| Account & home | Xem danh sách và chuyển đổi trẻ | Xem danh sách con của phụ huynh; chọn trẻ để xem thông tin cơ bản của trẻ. | BBA-145: US-001 |

## 6. Yêu cầu chức năng theo User Story

### 6.1 BBA-145: US-001 - Xem danh sách và chuyển đổi trẻ

#### User Story

Là phụ huynh có con học tại Busy Bees, tôi muốn xem danh sách các con của mình và xem đúng thông tin của trẻ đó trên Parents App.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Hệ thống phải hiển thị danh sách con của phụ huynh trên Parents App. |
| FR-002 | Hệ thống phải cho phụ huynh chọn và chuyển đổi giữa các con trong danh sách để xem thông tin cơ bản của từng trẻ. |

#### Functional Flow - Main (Luồng chính)

1. Phụ huynh mở danh sách trẻ. Hệ thống hiển thị các con của phụ huynh (FR-001; BR-001).
2. Phụ huynh chọn một trẻ. Hệ thống hiển thị thông tin của trẻ đó ở các chức năng theo trẻ (FR-002; BR-003).
3. Phụ huynh chọn trẻ khác. Thông tin hiển thị chuyển sang trẻ vừa chọn (FR-002).

#### Functional Flow - Alternative (Luồng thay thế)

1. Phụ huynh chỉ có một con: phụ huynh xem thông tin của trẻ đó, không cần chuyển đổi.
2. Phụ huynh chọn lại trẻ đang xem: tiếp tục hiển thị thông tin của trẻ đó.

#### Functional Flow - Exception (Luồng ngoại lệ)

1. Tài khoản phụ huynh chưa có con nào: thông báo chưa có trẻ để theo dõi.
2. Phụ huynh mở thông tin của trẻ không thoả BR-001 (ví dụ trẻ đã được gỡ liên kết trên SMS, hoặc phụ huynh bị thu hồi quyền xem trẻ đó): không hiển thị thông tin trẻ đó (VAL-001).
3. Không hiển thị được danh sách trẻ: thông báo lỗi và cho thử lại.
4. Không hiển thị được thông tin của trẻ vừa chọn: thông báo lỗi; không hiển thị thông tin của trẻ trước dưới tên trẻ mới.

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-001 | Để phụ huynh xem thông tin của trẻ phải thoả đồng thời 2 điều kiện:<br>1. Trẻ có liên kết với phụ huynh được khai báo trên hệ thống SMS.<br>2. Phụ huynh được cấp quyền xem thông tin của trẻ đó trên Parent App. Quyền được cấp theo từng trẻ.<br>Trẻ không thỏa một trong hai điều kiện thì không có trong danh sách, và phụ huynh không xem được thông tin của trẻ đó. |
| BR-002 | Một phụ huynh có thể có nhiều con trên cùng một tài khoản. |
| BR-003 | Khi phụ huynh chọn một trẻ, các chức năng theo trẻ như (Attendance, Enrolment, v…v…) chỉ hiển thị thông tin của trẻ đó. |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-145: UI-US-001 - Danh sách trẻ | https://bba-parents.lovable.app/children |

#### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | Phụ huynh mở thông tin của một trẻ không thoả BR-001. | Không hiển thị thông tin trẻ đó; hiển thị “This information is not available.” và đưa phụ huynh về danh sách con. |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Danh sách trẻ | Danh sách | — | Các con của phụ huynh | FR-001;BR-001 | Hiển thị các con của phụ huynh. |
| Tên trẻ | Hiển thị | — | Theo hồ sơ trẻ | BR-002 | Nhận biết trẻ trong danh sách; thông tin bổ sung chờ OQ-04. |
| Chọn trẻ | Thao tác | — | Trẻ đang xem | FR-002;BR-003 | Chọn trẻ để xem thông tin cơ bản của trẻ. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-001 | Đọc thông tin trẻ và quan hệ phụ huynh – trẻ từ SMS. Chọn trẻ không tạo hay thay đổi dữ liệu trên SMS. |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-001 | Sarah có hai con là Emma và Sophia; Noah không phải con của Sarah | Sarah mở danh sách trẻ | danh sách hiện Emma và Sophia, không có Noah | FR-001;BR-001;BR-002 |
| AC-002 | Sarah đang xem Emma | Sarah chọn Sophia | các chức năng theo trẻ hiện thông tin của Sophia, không có thông tin của Emma | FR-002;BR-003 |
| AC-003 | David chỉ có một con là Lucas | David mở chức năng theo trẻ | hiện thông tin của Lucas, không cần chuyển trẻ | FR-001;FR-002 |
| AC-004 | Không hiển thị được danh sách trẻ | Sarah mở danh sách trẻ | thông báo lỗi và cho thử lại | FR-001 |
| AC-005 | Noah không phải con của Sarah | Sarah mở thông tin của Noah | không hiện thông tin của Noah; hiện “This information is not available.” | FR-002;BR-001;VAL-001 |
| AC-006 | Tài khoản của Sarah chưa có con nào | Sarah mở danh sách trẻ | thông báo chưa có trẻ để theo dõi | FR-001;BR-001 |
| AC-007 | Sarah có Emma và Sophia; không hiển thị được thông tin của Sophia | Sarah chọn Sophia | thông báo lỗi; không hiện thông tin của Emma dưới tên Sophia | FR-002;BR-003 |
| AC-008 | Emma được gỡ khỏi Sarah trên SMS | Sarah mở lại danh sách trẻ | Emma không còn trong danh sách | FR-001;BR-001 |
| AC-009 | Sarah có hai con | Sarah chuyển từ Emma sang Sophia | hồ sơ trẻ, hồ sơ phụ huynh và quan hệ phụ huynh – trẻ không thay đổi | FR-002;DATA-001 |
| AC-010 | Sarah được liên kết và được cấp quyền xem Emma học ở Singapore và Lucas học ở Malaysia, khác Brand | Sarah mở danh sách trẻ | danh sách hiện cả Emma và Lucas | FR-001;BR-001 |
| AC-011 | Sarah có liên kết với Emma và Sophia; Sarah được cấp quyền xem Sophia, chưa được cấp quyền xem Emma | Sarah mở danh sách trẻ | danh sách chỉ có Sophia; không có Emma | FR-001;BR-001 |
| AC-012 | Sarah đang được cấp quyền xem Emma | Sarah bị thu hồi quyền xem Emma, rồi mở lại danh sách trẻ | Emma không còn trong danh sách; mở thông tin của Emma thì hiện “This information is not available.” | FR-001;BR-001;VAL-001 |

#### Dependencies (Phụ thuộc)

Thông tin trẻ, quan hệ phụ huynh – trẻ (Children & Families); tài khoản phụ huynh (Account & sign-in); trạng thái ghi danh, Centre, lớp (Joining & leaving, Enrolment) khi OQ-01, OQ-02 được chốt; các chức năng theo trẻ trên Parents App.

## 7. Phụ lục

### Phụ lục A. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRD này |
|---|---|
| Phụ huynh (Guardian) | Người giám hộ có tài khoản Parents App. |
| Con của phụ huynh | Trẻ được gắn với phụ huynh trong Children & Families trên SMS. |
| Trẻ đang chọn | Trẻ phụ huynh đang xem thông tin trên Parents App. |
| Child switcher | Chức năng xem danh sách con và chuyển đổi giữa các con. |
