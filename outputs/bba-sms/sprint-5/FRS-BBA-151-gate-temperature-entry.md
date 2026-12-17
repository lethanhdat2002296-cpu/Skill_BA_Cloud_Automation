# Functional Requirements Specification — Gate Temperature Entry

**Dự án:** Busy Bees Asia SMS · **Module:** Attendance App (iPad tại cổng) — Kiosk · **Tính năng:** BBA-151 Gate temperature entry  
**Mã tài liệu:** FRS-4.4.1.05_Gate_Temperature_Entry · **Sprint:** 5 · **Phiên bản:** 0.2 · **Trạng thái:** BẢN NHÁP CHỜ XÁC NHẬN · **Ngày:** 01/12/2026  
**Người soạn:** Business Analysis · **Người rà soát:** HaiNguyen · **Người duyệt:** BBA

## 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 26/11/2026 | Business Analysis | Khởi tạo |  |

**Mức sẵn sàng:** Tài liệu đã có User Story, yêu cầu chức năng, quy tắc nghiệp vụ, kiểm tra dữ liệu, yêu cầu lưu trữ và tiêu chí nghiệm thu.

## 2. Mục đích và bối cảnh

Nhân viên tại cổng dùng Attendance App để ghi nhiệt độ khi trẻ đến (check-in) và khi trẻ về (check-out). Hệ thống đánh dấu và gửi thông báo nếu số đo vượt ngưỡng sốt đã cấu hình.

## 3. Phạm vi chức năng

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Ghi nhiệt độ bắt buộc ở cả lượt check-in và check-out tại cổng. Nhân viên chọn một mức trên bộ chọn (mặc định 36.5°C), nhập tay hoặc lấy số đo từ nhiệt kế Bluetooth. Hệ thống đánh dấu số đo vượt ngưỡng và gửi thông báo. | Cấu hình ngưỡng sốt trên SMS Web do HQ Admin thực hiện. Hiển thị nhiệt độ cho phụ huynh. Ghi nhiệt độ các lần đo khác trong ngày (trước giờ ngủ, trước giờ đón), thuộc chức năng Temperature entry trên Teacher App và Temperature readings trên SMS Web. |

## 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| Nhân viên tại cổng | Trẻ thuộc Centre gắn với iPad tại cổng. | Ghi nhiệt độ của trẻ khi check-in và check-out. |
| Giáo viên lớp, Centre Director | Centre do mình phụ trách. | Nhận thông báo khi số đo của trẻ vượt ngưỡng sốt. |
| HQ Admin | Theo quốc gia. | Thiết lập ngưỡng sốt cho từng quốc gia. |

## 5. Tổng quan tính năng và phân rã chức năng

| Module | Tính năng | Mô tả | User Story |
|---|---|---|---|
| Attendance App | Nhập nhiệt độ tại cổng | Bắt buộc ghi nhiệt độ khi check-in và check-out. Hệ thống cảnh báo khi số đo vượt ngưỡng. | BBA-151: US-001 |

## 6. Yêu cầu chức năng theo User Story

### 6.1 BBA-151: US-001 - Nhập nhiệt độ tại cổng

#### User Story

Là nhân viên tại cổng, tôi muốn ghi nhanh nhiệt độ của trẻ khi đến và khi về để giáo viên và Centre Director được báo khi số đo vượt ngưỡng.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Hệ thống yêu cầu ghi nhiệt độ của trẻ để hoàn tất check-in. |
| FR-002 | Hệ thống yêu cầu ghi nhiệt độ của trẻ để hoàn tất check-out tại cổng. |
| FR-003 | Khi số đo vượt ngưỡng sốt, hệ thống hiển thị số đo màu đỏ và gửi thông báo cho giáo viên và Centre Director. |

#### Functional Flow - Main (Luồng chính)

1. Nhân viên mở check-in hoặc check-out cho trẻ. Hệ thống yêu cầu ghi nhiệt độ (FR-001; FR-002).
2. Nhân viên chọn một giá trị trên bộ chọn, nhập tay hoặc dùng số đo từ nhiệt kế Bluetooth (BR-002; BR-003; VAL-002).
3. Nhân viên chọn lưu. Nếu số đo vượt ngưỡng sốt, hệ thống hiển thị số đo màu đỏ và gửi thông báo (FR-003; BR-004).

#### Functional Flow - Exception (Luồng ngoại lệ)

1. Nếu chưa có số đo, hệ thống yêu cầu nhập nhiệt độ trước khi lưu check-in hoặc check-out (FR-001; FR-002; VAL-001).
2. Hệ thống chỉ lưu khi số đo nằm trong khoảng 36.0–40.0°C và theo bước 0.1°C (VAL-002).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-001 | Attendance App ghi nhiệt độ của trẻ ở cả hai lượt tại cổng. Mỗi lần đo lưu giờ đo, giá trị và lượt đo tương ứng (check-in hoặc check-out). |
| BR-002 | Bộ chọn mặc định ở mức 36.5°C. Nhân viên chọn một mức khác trong khoảng 36.0–40.0°C hoặc nhập trực tiếp một giá trị. Bộ chọn không hiển thị sẵn danh sách mức chọn nhanh. |
| BR-003 | Nếu nhiệt kế Bluetooth đã ghép nối, hệ thống tự điền số đo. Nhân viên có thể sửa giá trị này trước khi lưu. |
| BR-004 | Ngưỡng sốt được thiết lập theo từng quốc gia, mặc định 37.5°C. Nếu số đo cao hơn ngưỡng, hệ thống hiển thị số đo màu đỏ và gửi thông báo cho giáo viên và Centre Director qua Teacher App và Centre Director App, đồng thời hiển thị thông báo trên SMS. Thông báo hiển thị “{{Child Name}} – {{Class Name}} has a temperature above the fever threshold of {{X}}°C. Current temperature: {{Y}}°C.” |
| BR-005 | Dùng màu đỏ cho các trường hợp cần người xử lý, chẳng hạn số đo nhiệt độ vượt ngưỡng. |
| BR-006 | Giá trị hợp lệ nằm trong khoảng 36.0–40.0°C, tính theo bước 0.1°C. |

#### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | Nhân viên chọn lưu check-in hoặc check-out khi chưa có số đo. | Hệ thống yêu cầu nhập nhiệt độ trước khi lưu. |
| VAL-002 | Giá trị nhập tay nằm ngoài khoảng 36.0–40.0°C hoặc không theo bước 0.1°C. | Hệ thống không lưu lượt điểm danh và hiển thị “Check the temperature: it must be between 36.0 and 40.0 °C, in steps of 0.1.” |

#### UI Reference (Tham chiếu giao diện)

*Lưu ý: UX/UI hiện tại mang tính tham khảo, chưa chốt.*

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-151: UI-US-001 - Nhập nhiệt độ tại cổng | https://bba-attendance-visitor.lovable.app/ |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Nhiệt độ | Bộ chọn số | Có khi check-in và check-out | Mặc định 36.5°C. | BR-002;BR-006;VAL-001;VAL-002 | Chọn một mức trong khoảng 36.0–40.0°C hoặc chọn Enter manually để nhập tay. Khoảng hợp lệ là 36.0–40.0°C, theo bước 0.1°C. |
| Enter manually | Thao tác | — | — | BR-002 | Cho phép nhập số đo bằng tay. |
| Lượt đo | Hiển thị | — | Theo thao tác | BR-001 | Hệ thống tự ghi lượt đo theo thao tác đang thực hiện, gồm check-in hoặc check-out. |
| Nhãn cảnh báo sốt | Nhãn | — | Ẩn | BR-004;BR-005 | Hiển thị màu đỏ khi số đo vượt ngưỡng. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-001 | Mỗi lần đo lưu thông tin trẻ, ngày đo, giờ đo, giá trị và lượt đo tương ứng (check-in hoặc check-out). |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-001 | Nhân viên đang check-in cho Emma. | Nhân viên chọn lưu khi chưa nhập nhiệt độ. | Hệ thống yêu cầu nhập nhiệt độ trước khi lưu. | FR-001;VAL-001 |
| AC-002 | Nhân viên mở phần nhập nhiệt độ. | Nhân viên xem các lựa chọn trên bộ chọn. | Bộ chọn mặc định ở 36.5°C, chọn được mọi mức từ 36.0 đến 40.0°C theo bước 0.1°C và có nút Enter manually; không có danh sách mức chọn nhanh. | BR-002 |
| AC-003 | Nhiệt kế Bluetooth tự điền 36.9°C. | Nhân viên sửa số đo thành 37.0°C rồi lưu. | Hệ thống lưu giá trị 37.0°C. | BR-003 |
| AC-004 | Ngưỡng sốt của Singapore là 37.5°C. | Nhân viên nhập 37.8°C cho Emma, lớp Nursery 2. | Hệ thống hiển thị số đo màu đỏ. Giáo viên và Centre Director nhận thông báo “Emma – Nursery 2 has a temperature above the fever threshold of 37.5°C. Current temperature: 37.8°C.” | FR-003;BR-004;BR-005 |
| AC-005 | Emma đã check-in lúc 08:10 với số đo 36.6°C. | Lúc 17:30, nhân viên check-out cho Emma và nhập 36.8°C. | Hệ thống lưu hai lần đo riêng. Check-in lúc 08:10 ghi 36.6°C. Check-out lúc 17:30 ghi 36.8°C. | FR-002;BR-001;DATA-001 |
| AC-006 | Nhân viên đang check-out cho Emma. | Nhân viên chọn lưu khi chưa nhập nhiệt độ. | Hệ thống yêu cầu nhập nhiệt độ trước khi lưu. | FR-002;VAL-001 |
| AC-007 | Ngưỡng sốt đã cấu hình là 37.5°C. | Nhân viên nhập số đo 37.5°C cho Emma. | Số đo giữ màu thông thường và hệ thống không gửi thông báo. | BR-004 |
| AC-008 | Nhân viên chọn nhập nhiệt độ bằng tay. | Nhân viên nhập 41.0°C rồi chọn lưu. | Hệ thống không lưu lượt điểm danh và hiển thị “Check the temperature: it must be between 36.0 and 40.0 °C, in steps of 0.1.” | BR-006;VAL-002 |

## 7. Phụ lục

### Phụ lục A. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRS này |
|---|---|
| Ngưỡng sốt | Mức nhiệt độ dùng để xác định khi nào hệ thống cảnh báo sốt. Chỉ số đo cao hơn mức này mới kích hoạt cảnh báo. Ngưỡng được thiết lập theo từng quốc gia, mặc định 37.5°C. |
| Lượt đo | Lượt điểm danh gắn với số đo tại cổng, gồm check-in khi trẻ đến và check-out khi trẻ về. |

