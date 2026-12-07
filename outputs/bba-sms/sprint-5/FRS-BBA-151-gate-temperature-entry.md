# Functional Requirements Specification — Gate Temperature Entry

**Dự án:** Busy Bees Asia SMS · **Module:** Attendance App (iPad tại cổng) — Kiosk · **Tính năng:** BBA-151 Gate temperature entry  
**Mã tài liệu:** FRS-4.4.1.05_Gate_Temperature_Entry · **Sprint:** 5 · **Phiên bản:** 0.2 · **Trạng thái:** BẢN NHÁP CHỜ XÁC NHẬN · **Ngày:** 01/12/2026  
**Người soạn:** Business Analysis · **Người rà soát:** HaiNguyen · **Người duyệt:** BBA

## 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 26/11/2026 | Business Analysis | Khởi tạo |  |

**Mức sẵn sàng:** Đã đặc tả User Story, FR, quy tắc, kiểm tra, dữ liệu, tiêu chí nghiệm thu.

## 2. Mục đích và bối cảnh

Tài liệu đặc tả việc nhập nhiệt độ của trẻ tại cổng trên Attendance App: nhập nhiệt độ khi trẻ đến, nhập nhiệt độ khi trẻ về, cảnh báo khi vượt ngưỡng sốt và đưa số đo vào ngày của trẻ (Plane BBA-151).

## 3. Phạm vi và ranh giới phase

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Nhập nhiệt độ bắt buộc khi check-in; nhập nhiệt độ khi check-out tại cổng; chọn nhanh, nhập tay hoặc đọc từ nhiệt kế Bluetooth; đánh dấu và thông báo khi sốt; xem các lần đo trong ngày của trẻ. | Nhiệt độ của nhân viên khi chấm công (SRS ATT 3.1); thiết lập ngưỡng sốt (HQ Admin, SMS web); phụ huynh xem nhiệt độ (HISUINTERN-546); các bước check-in khác (HISUINTERN-581); đo thêm nhiệt độ trong ngày ngoài lúc check-in, check-out (SRS ATT 2.4, P3). |

## 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| Nhân viên tại cổng | Trẻ của Centre theo phạm vi iPad. | Nhập nhiệt độ khi check-in và check-out. |
| Giáo viên lớp, Centre Director | Centre của mình. | Nhận thông báo khi trẻ sốt (SRS ATT 6.1). |
| HQ Admin | Theo quốc gia. | Thiết lập ngưỡng sốt (SRS ATT mục 2; BR-ATT-015). |

## 5. Tổng quan tính năng và phân rã chức năng

| Module | Tính năng | Mô tả | User Story |
|---|---|---|---|
| Kiosk | Nhập nhiệt độ tại cổng | Nhiệt độ bắt buộc khi check-in, nhập nhiệt độ khi check-out, cảnh báo sốt. | BBA-151: US-001 |

## 6. Yêu cầu chức năng theo User Story

### 6.1 BBA-151: US-001 - Nhập nhiệt độ tại cổng

#### User Story

Là nhân viên tại cổng, tôi muốn nhập nhanh nhiệt độ của trẻ khi đến và khi về, để phát hiện trẻ sốt và báo đúng người.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Hệ thống phải yêu cầu nhiệt độ khi check-in (SRS ATT 2.2; BR-ATT-012). |
| FR-002 | Hệ thống phải cho nhân viên nhập nhiệt độ của trẻ khi check-out tại cổng (Scope BA; HISUINTERN-582). |
| FR-003 | Hệ thống phải đánh dấu số đo bằng hoặc trên ngưỡng sốt và thông báo cho giáo viên lớp và Centre Director (SRS ATT BR-ATT-015; 6.1). |
| FR-004 | Hệ thống phải hiển thị các lần đo của trẻ trong ngày (khi check-in và khi check-out) theo thứ tự thời gian, có giờ, giá trị và lượt đo (SRS ATT 2.4; Plane BBA-151). |

#### Functional Flow - Main (Luồng chính)

1. Nhân viên check-in trẻ (HISUINTERN-581). Hệ thống yêu cầu nhiệt độ (FR-001).
2. Nhân viên chọn giá trị trên bộ chọn, nhập tay, hoặc dùng số đo từ nhiệt kế Bluetooth (BR-002; BR-003).
3. Nhân viên lưu. Số đo bằng hoặc trên ngưỡng sốt được đánh dấu đỏ và thông báo (FR-003; BR-004).
4. Số đo hiện trong ngày của trẻ (FR-004).

#### Functional Flow - Alternative (Luồng thay thế)

1. Khi trẻ về: nhân viên check-out trẻ (HISUINTERN-582), nhập nhiệt độ theo cách ở bước 2 và lưu (FR-002; BR-001).

#### Functional Flow - Exception (Luồng ngoại lệ)

1. Chưa có nhiệt độ: không lưu được check-in (FR-001; VAL-001).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-001 | Nhiệt độ của trẻ chỉ được đo tại cổng, khi check-in và khi check-out. Mỗi lần đo có giờ, giá trị và lượt đo (check-in hoặc check-out). Không có thao tác thêm lần đo khác trong ngày (Scope BA; khác SRS ATT BR-ATT-013 cho đo không giới hạn trong ngày). |
| BR-002 | Bộ chọn mặc định 36.5°C, hiện sẵn dải 36.3–36.7°C để chọn nhanh; thang không cần dưới 36°C nhưng phải lên được 39–40°C; nút nhập tay ghi “Enter manually” (S4-Q Q-76-05; SRS ATT BR-ATT-014). |
| BR-003 | Nhiệt kế Bluetooth đã ghép nối tự điền số đo; nhân viên sửa được số đo này (SRS ATT BR-ATT-014; S4-Q Q-76-06). |
| BR-004 | Số đo bằng hoặc trên ngưỡng sốt hiện màu đỏ trên thẻ trẻ và trong ngày của trẻ, và được thông báo cho giáo viên lớp và Centre Director. Ngưỡng là thiết lập theo quốc gia, mặc định 37.5°C (SRS ATT BR-ATT-015). |
| BR-005 | Màu đỏ chỉ dùng cho việc cần người xử lý, như nhiệt độ cao (SRS ATT BR-ATT-016). |

#### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | Lưu check-in khi chưa có nhiệt độ. | Không lưu; yêu cầu nhập nhiệt độ (SRS ATT BR-ATT-012). |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-151: UI-US-001 - Nhập nhiệt độ tại cổng | https://bba-attendance-visitor.lovable.app/ |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Nhiệt độ | Bộ chọn số | Có khi check-in | 36.5°C; dải chọn nhanh 36.3–36.7°C | BR-002;VAL-001 | Chọn giá trị hoặc Enter manually. Giá trị ngoài dải: OQ-01. |
| Enter manually | Thao tác | — | — | BR-002 | Nhập tay giá trị. |
| Lượt đo | Hiển thị | — | Theo thao tác | BR-001 | Check-in hoặc check-out; hệ thống tự gắn theo thao tác đang làm. |
| Cờ sốt | Nhãn | — | Ẩn | BR-004;BR-005 | Màu đỏ khi số đo bằng hoặc trên ngưỡng. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-001 | Mỗi lần đo lưu trẻ, ngày, giờ, giá trị, lượt đo (check-in hoặc check-out) vào ngày của trẻ (SRS ATT BR-ATT-013; Plane BBA-151). |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-001 | Emma đang check-in | nhân viên lưu khi chưa nhập nhiệt độ | không lưu; yêu cầu nhập nhiệt độ | FR-001;VAL-001 |
| AC-002 | Nhân viên mở nhập nhiệt độ | nhân viên xem bộ chọn | mặc định 36.5°C, có dải chọn nhanh 36.3–36.7°C và nút Enter manually | BR-002 |
| AC-003 | Nhiệt kế Bluetooth điền 36.9°C | nhân viên sửa thành 37.0°C và lưu | lưu 37.0°C | BR-003 |
| AC-004 | Ngưỡng sốt của Singapore là 37.5°C | nhân viên nhập 37.8°C cho Emma | số đo hiện đỏ trên thẻ và trong ngày của Emma; giáo viên lớp và Centre Director nhận thông báo | FR-003;BR-004;BR-005 |
| AC-005 | Emma check-in lúc 08:10 với 36.6°C | lúc 17:30 nhân viên check-out Emma và nhập 36.8°C | ngày của Emma có 2 lần đo theo thứ tự thời gian: 08:10 check-in 36.6°C, 17:30 check-out 36.8°C | FR-002;FR-004;BR-001;DATA-001 |
| AC-006 | Emma đã check-in | nhân viên tìm thao tác thêm lần đo nhiệt độ trong ngày | không có thao tác thêm lần đo ngoài check-in và check-out | BR-001 |

#### Dependencies (Phụ thuộc)

Check-in (HISUINTERN-581); check-out (HISUINTERN-582); thiết lập ngưỡng sốt theo quốc gia (SMS web); thông báo cho nhân viên; nhiệt độ hiển thị cho phụ huynh (HISUINTERN-546).

## 7. Câu hỏi mở

| Mã câu hỏi | Quyết định cần có | Người quyết định | Ưu tiên | Quyết định của BBA |
|---|---|---|---|---|
| OQ-01 | Nhập tay giá trị ngoài dải của bộ chọn thì cảnh báo hay chặn? (S4-Q Q-76-05: chưa trả lời phần này; SRS ATT BR-ATT-014 ghi dải 36–40°C.) | BBA | Trung bình |  |

## 8. Phụ lục

### Phụ lục A. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRS này |
|---|---|
| Ngưỡng sốt | Nhiệt độ từ mức này trở lên được coi là sốt; thiết lập theo quốc gia, mặc định 37.5°C (SRS ATT BR-ATT-015). |
| Lượt đo | Thời điểm đo nhiệt độ tại cổng: check-in hoặc check-out (Scope BA). |

### Phụ lục B. Nguồn tham chiếu

| Tên viết tắt | Tài liệu | Ghi chú |
|---|---|---|
| SRS ATT | BBA-SMS-SRS-Attendance-App v0.1 (14/10/2026): P1, P2, 2.1–2.5, BR-ATT-001 đến BR-ATT-051, 6.1 | Nguồn chính của Attendance App. |
| SRS OPS | SRS Phase 1 Daily Operations: BR-OPS-001 đến BR-OPS-012 (tra qua Let Quill) | Quy tắc check-in, check-out, nhiệt độ dùng chung với SMS web. |
| S4-Q | Bảng tổng hợp câu hỏi làm rõ và phản hồi SMS Sprint 4 (BBA_SMS_S4_Tổng hợp câu hỏi phản hồi.xlsx) | Câu trả lời của BBA; ưu tiên khi khác SRS. |
| SRS CHF | BBA-SMS-SRS-Children-and-Families v0.1: 1.5 Authorised pickup, BR-CHF-036 đến BR-CHF-041 | Danh sách người đón được duyệt. |
| SRS PAR | BBA-SMS-SRS-Parents-App v0.1: 3.1 Attendance, BR-PAR-013 đến BR-PAR-015 | Phụ huynh xem điểm danh. |
| PRD ATT | Busy Bees Asia — Attendance App, Product Requirements Document (tra qua Let Quill) | “who is here, and who is not”; iPad của Centre tại cổng. |
| Scope BA | Scope BBA-151 do BA chốt ngày 07/12/2026 | Chỉ đo nhiệt độ khi check-in và check-out tại cổng. |
| Plane | Mô tả task trên Plane (BBA WBS P1) | Phạm vi task. |
| Prototype | https://bba-attendance-visitor.lovable.app/ | Màn Attendance App. |
