# Functional Requirements Specification — Child Check-in

**Dự án:** Busy Bees Asia SMS · **Module:** Attendance App (iPad tại cổng) — Kiosk · **Tính năng:** HISUINTERN-581 Check-in trẻ  
**Mã tài liệu:** FRD-HISUINTERN-581_Child_Check_In · **Sprint:** 5 · **Phiên bản:** 0.1 · **Trạng thái:** BẢN NHÁP CHỜ XÁC NHẬN · **Ngày:** 01/12/2026  
**Người soạn:** Business Analysis · **Người review:** HaiNguyen · **Người duyệt:** BBA

## 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 01/12/2026 | Business Analysis | Khởi tạo |  |

**Mức sẵn sàng:** Đã đặc tả User Story, FR, quy tắc, kiểm tra, dữ liệu, tiêu chí nghiệm thu.

## 2. Mục đích và bối cảnh

Tài liệu đặc tả việc check-in trẻ tại cổng trên Attendance App: ghi người đưa trẻ, ảnh bàn giao, nhiệt độ, giờ đến; tự gắn cờ đi muộn; chặn check-in lần hai; báo phụ huynh (Plane HISUINTERN-581; SRS ATT 2.2).

Điểm danh làm một lần cho mỗi trẻ mỗi ngày, tại cổng trên Attendance App hoặc trên SMS web; cả hai ghi cùng một bản ghi (SRS ATT BR-ATT-001).

## 3. Phạm vi và ranh giới phase

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Check-in một lần mỗi trẻ mỗi ngày; giờ đến; người đưa trẻ; ảnh bàn giao; nhiệt độ; cờ đi muộn; chặn check-in lần hai; trẻ đi xe bus; thông báo cho phụ huynh. | Chi tiết chụp ảnh (BBA-149) và nhập nhiệt độ (BBA-151); check-out (HISUINTERN-582); yêu cầu huỷ (HISUINTERN-584); điểm danh trong lớp (SRS ATT BR-ATT-002: Teacher App không điểm danh). |

## 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| Nhân viên tại cổng | Trẻ của Centre theo phạm vi iPad. | Check-in trẻ. Không ghi tên người bấm nút (SRS ATT BR-ATT-004). |
| Phụ huynh (Guardian) | Con của mình. | Nhận thông báo check-in (SRS ATT BR-ATT-049). |

## 5. Tổng quan tính năng và phân rã chức năng

| Module | Tính năng | Mô tả | User Story |
|---|---|---|---|
| Kiosk | Check-in trẻ | Ghi giờ đến, người đưa, ảnh, nhiệt độ; cờ đi muộn; thông báo phụ huynh. | HISUINTERN-581: US-001 |

## 6. Yêu cầu chức năng theo User Story

### 6.1 HISUINTERN-581: US-001 - Check-in trẻ

#### User Story

Là nhân viên tại cổng, tôi muốn ghi nhận trẻ đến cùng người đưa, ảnh và nhiệt độ, để Centre biết trẻ đã có mặt và phụ huynh được báo.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Hệ thống phải cho check-in mỗi trẻ một lần mỗi ngày; giờ mặc định là hiện tại, nhân viên sửa được (SRS ATT 2.2). |
| FR-002 | Hệ thống phải cho ghi người đưa trẻ: chọn từ phụ huynh và danh sách người đón của trẻ, hoặc Someone else với tên và quan hệ nhập tay (SRS ATT 2.2; S4-Q Q-75-02). |
| FR-003 | Hệ thống phải yêu cầu ảnh bàn giao và nhiệt độ khi check-in (SRS ATT 2.2; BBA-149; BBA-151). |
| FR-004 | Hệ thống phải tự gắn cờ đi muộn khi giờ check-in sau giờ cut-off (SRS ATT 2.2; BR-ATT-009). |
| FR-005 | Hệ thống phải gửi thông báo check-in cho phụ huynh khi bản ghi đã lên SMS (SRS ATT 2.2; BR-ATT-049). |

#### Functional Flow - Main (Luồng chính)

1. Nhân viên tìm trẻ ở danh sách (HISUINTERN-580) và mở Check in.
2. Nhân viên chọn người đưa trẻ (FR-002; BR-003).
3. Nhân viên chụp ảnh bàn giao và nhập nhiệt độ (FR-003).
4. Nhân viên giữ giờ hiện tại hoặc sửa giờ, rồi lưu (FR-001).
5. Hệ thống lưu check-in, gắn cờ đi muộn nếu có (FR-004; BR-004) và gửi thông báo cho phụ huynh khi bản ghi lên SMS (FR-005; BR-005).

#### Functional Flow - Alternative (Luồng thay thế)

1. Người đưa không phải phụ huynh hay người trong danh sách, ví dụ tài xế xe bus hoặc người giúp việc: nhân viên chọn Someone else, nhập tên và quan hệ (BR-003).
2. Trẻ đi xe bus: nhân viên lọc theo xe để gom trẻ của xe đó; check-in từng trẻ, mỗi trẻ một bản ghi, một ảnh (BR-006).

#### Functional Flow - Exception (Luồng ngoại lệ)

1. Trẻ đã check-in hôm nay: không có nút Check in; hiện “Already checked in at 08:10” (BR-002).
2. Thiếu ảnh hoặc nhiệt độ: không lưu (VAL-001).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-001 | Mỗi trẻ check-in một lần mỗi ngày, tại cổng trên Attendance App hoặc trên SMS web; cả hai ghi cùng một bản ghi (SRS ATT BR-ATT-001, BR-ATT-003). |
| BR-002 | Trẻ đã check-in hiện “Already checked in at <giờ>” thay cho nút Check in (SRS ATT 2.2). |
| BR-003 | Check-in ghi người đưa trẻ, không ghi nhân viên bấm nút. Người đưa có thể không phải phụ huynh hay người trong danh sách đón (S4-Q Q-75-02; SRS ATT BR-ATT-004). |
| BR-004 | Cờ đi muộn tự gắn theo giờ cut-off của Centre, so với giờ check-in tại cổng; chỉ nhân viên thấy (SRS ATT BR-ATT-009; S4-Q Q-77-03). |
| BR-005 | Thông báo check-in gửi phụ huynh khi bản ghi lên SMS, với giờ check-in thực tế; không nhắc cờ đi muộn hay nhân viên tại cổng (SRS ATT BR-ATT-049 đến BR-ATT-051). |
| BR-006 | Lọc theo xe bus chỉ để gom trẻ; check-in vẫn làm từng trẻ, mỗi trẻ bản ghi riêng, ảnh riêng; người giao khi xe đến là tài xế (S4-Q Q-75-10). Câu trả lời này khác SRS ATT BR-ATT-008 (check-in theo nhóm); tài liệu theo Q-75-10. |

#### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | Lưu check-in khi thiếu ảnh hoặc nhiệt độ. | Không lưu; yêu cầu bổ sung (SRS ATT 2.2; BR-ATT-006, BR-ATT-012). |
| VAL-002 | Lưu check-in khi chưa chọn người đưa, hoặc chọn Someone else mà thiếu tên hoặc quan hệ. | Không lưu; yêu cầu bổ sung (SRS ATT 2.2). |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| HISUINTERN-581: UI-US-001 - Check-in trẻ | https://bba-attendance-visitor.lovable.app/ |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Người đưa trẻ | Chọn | Có | — | FR-002;VAL-002 | Phụ huynh, người trong danh sách đón, hoặc Someone else. |
| Tên, quan hệ (Someone else) | Nhập | Có khi chọn Someone else | Trống | VAL-002 | Nhập tay. |
| Ảnh bàn giao | Ảnh | Có | — | FR-003;VAL-001 | Theo BBA-149. |
| Nhiệt độ | Bộ chọn số | Có | 36.5°C | FR-003;VAL-001 | Theo BBA-151. |
| Giờ check-in | Giờ | Có | Hiện tại | FR-001 | Sửa được. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-001 | Bản ghi check-in lưu trẻ, ngày, giờ, người đưa (hoặc tên và quan hệ khi Someone else), ảnh, nhiệt độ, cờ đi muộn (SRS ATT 2.2). |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-001 | Emma chưa check-in | mẹ đưa Emma đến; nhân viên chọn mẹ, chụp ảnh, nhập 36.6°C và lưu | Emma có bản ghi check-in với người đưa là mẹ, ảnh, nhiệt độ; mẹ nhận thông báo check-in | FR-001;FR-002;FR-003;FR-005;BR-005;DATA-001 |
| AC-002 | Emma đã check-in lúc 08:10 | nhân viên mở Emma | không có nút Check in; hiện “Already checked in at 08:10” | BR-001;BR-002 |
| AC-003 | Người giúp việc đưa Leo đến, không có trong danh sách | nhân viên chọn Someone else, nhập tên và quan hệ rồi lưu | bản ghi có tên và quan hệ đã nhập | BR-003 |
| AC-004 | Nhân viên chọn Someone else nhưng chưa nhập quan hệ | nhân viên lưu | không lưu; yêu cầu nhập quan hệ | VAL-002 |
| AC-005 | Cut-off của Centre là 9:15 | Mia check-in lúc 09:20 | bản ghi có cờ đi muộn; thông báo cho phụ huynh không nhắc đi muộn | FR-004;BR-004;BR-005 |
| AC-006 | Nhân viên chưa chụp ảnh | nhân viên lưu check-in | không lưu; yêu cầu chụp ảnh | VAL-001 |
| AC-007 | Xe bus A có 7 trẻ | nhân viên lọc theo xe bus A và check-in | mỗi trẻ có bản ghi riêng, ảnh riêng; người đưa là tài xế | BR-006 |

#### Dependencies (Phụ thuộc)

Danh sách trẻ ở cổng (HISUINTERN-580); ảnh bàn giao (BBA-149); nhiệt độ (BBA-151); danh sách người đón (SRS CHF 1.5); thông báo Parents App; giờ cut-off (SMS web).

## 7. Phụ lục

### Phụ lục A. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRD này |
|---|---|
| Someone else | Người đưa trẻ không phải phụ huynh và không có trong danh sách người đón; nhập tay tên và quan hệ (SRS ATT 2.2). |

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
