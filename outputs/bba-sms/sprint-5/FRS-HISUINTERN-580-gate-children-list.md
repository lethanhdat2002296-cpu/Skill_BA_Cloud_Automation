# Functional Requirements Specification — Gate Children List

**Dự án:** Busy Bees Asia SMS · **Module:** Attendance App (iPad tại cổng) — Kiosk · **Tính năng:** HISUINTERN-580 Màn danh sách trẻ ở cổng  
**Mã tài liệu:** FRD-HISUINTERN-580_Gate_Children_List · **Sprint:** 5 · **Phiên bản:** 0.1 · **Trạng thái:** BẢN NHÁP CHỜ XÁC NHẬN · **Ngày:** 01/12/2026  
**Người soạn:** Business Analysis · **Người review:** HaiNguyen · **Người duyệt:** BBA

## 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 01/12/2026 | Business Analysis | Khởi tạo |  |

**Mức sẵn sàng:** Đã đặc tả User Story, FR, quy tắc, kiểm tra, dữ liệu, tiêu chí nghiệm thu.

## 2. Mục đích và bối cảnh

Tài liệu đặc tả màn danh sách trẻ trên Attendance App tại cổng: nhân viên thấy ai đã đến, ai chưa đến trong ngày, tìm trẻ, lọc theo xe bus, xem lại ngày trước và xem ngày của một trẻ (Plane HISUINTERN-580; SRS ATT 2.1). App trả lời một câu hỏi: “who is here, and who is not” (PRD ATT).

## 3. Phạm vi và ranh giới phase

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Thẻ trẻ với trạng thái trong ngày; trạng thái đo nhiệt độ và cờ sốt; cờ đi muộn; tìm theo tên; lọc theo xe bus; xem ngày trước; ẩn trẻ tạm nghỉ hoặc bị đình chỉ; trạng thái danh sách rỗng; ngày của trẻ. | Check-in (HISUINTERN-581), check-out (HISUINTERN-582); nhập nhiệt độ (BBA-151); thiết lập iPad (HISUINTERN-579); yêu cầu huỷ điểm danh (HISUINTERN-584); báo cáo, thống kê (SRS ATT BR-ATT-028: chỉ trên SMS web). |

## 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| Nhân viên tại cổng | Trẻ của Centre theo phạm vi iPad (level, lớp) (SRS ATT BR-ATT-024). | Xem danh sách, tìm, lọc, xem ngày của trẻ. |
| HQ Admin | Theo Centre. | Thiết lập giờ đi muộn (cut-off) (SRS ATT mục 2). |

## 5. Tổng quan tính năng và phân rã chức năng

| Module | Tính năng | Mô tả | User Story |
|---|---|---|---|
| Kiosk | Danh sách trẻ ở cổng | Thẻ trẻ, trạng thái, nhiệt độ, đi muộn, tìm, lọc xe bus, xem ngày trước, ngày của trẻ. | HISUINTERN-580: US-001 |

## 6. Yêu cầu chức năng theo User Story

### 6.1 HISUINTERN-580: US-001 - Xem danh sách trẻ ở cổng

#### User Story

Là nhân viên tại cổng, tôi muốn thấy ngay trẻ nào đã đến, trẻ nào chưa, để đón và trả trẻ đúng.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Hệ thống phải hiển thị thẻ của từng trẻ: ảnh hoặc chữ viết tắt, họ tên, trạng thái trong ngày: Not here yet, Signed in, Signed out, On leave, Absent (SRS ATT 2.1). |
| FR-002 | Hệ thống phải hiển thị trên thẻ trẻ đã đo nhiệt độ hôm nay hay chưa, cờ đỏ khi có số đo cao, và cờ đi muộn (SRS ATT 2.1). |
| FR-003 | Hệ thống phải cho tìm trẻ theo tên khi đang gõ và lọc theo xe bus (SRS ATT 2.1). |
| FR-004 | Hệ thống phải cho chọn ngày để xem lại ngày trước (SRS ATT 2.1). |
| FR-005 | Hệ thống phải hiển thị ngày của trẻ: giờ đến, giờ về, mọi lần đo nhiệt độ và yêu cầu huỷ của ngày đó (SRS ATT 2.1). |

#### Functional Flow - Main (Luồng chính)

1. Nhân viên mở Attendance App. Màn danh sách trẻ mở sẵn, phần đầu màn hình ghi phạm vi (BR-005).
2. Hệ thống hiển thị thẻ trẻ với trạng thái, nhiệt độ, cờ đi muộn (FR-001; FR-002; BR-002; BR-003).
3. Nhân viên tìm trẻ theo tên hoặc lọc theo xe bus (FR-003).
4. Nhân viên chọn một trẻ để xem ngày của trẻ (FR-005) hoặc mở check-in, check-out.

#### Functional Flow - Alternative (Luồng thay thế)

1. Nhân viên chọn ngày trước: xem dữ liệu của ngày đó; bản ghi mới luôn lưu cho hôm nay (FR-004; BR-006).
2. Không có trẻ trong phạm vi và ngày đã chọn: danh sách rỗng ghi rõ phạm vi và ngày, ví dụ “No children in K1 · Sunflower on 23/09/2026” (BR-007).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-001 | Trẻ tạm nghỉ hoặc bị đình chỉ không hiển thị (SRS ATT BR-ATT-010). |
| BR-002 | Ngày nghỉ phép đã duyệt hiển thị On leave trên thẻ trẻ (SRS ATT BR-ATT-011). |
| BR-003 | Cờ đi muộn tự gắn khi giờ check-in sau giờ cut-off của Centre (mặc định 9:15 sáng; ví dụ buổi chiều 12:15). Cờ chỉ nhân viên thấy, không bao giờ hiện cho phụ huynh (SRS ATT BR-ATT-009; S4-Q Q-77-03, Q-77-05). |
| BR-004 | Màu đỏ chỉ dùng cho việc cần người xử lý, như nhiệt độ cao; Not here yet là trạng thái bình thường, không tô đỏ (SRS ATT BR-ATT-016). |
| BR-005 | iPad chỉ thấy trẻ của Centre mình; level, lớp là lựa chọn trên thiết bị. Phạm vi luôn hiển thị ở đầu màn hình (SRS ATT BR-ATT-024, BR-ATT-025). |
| BR-006 | Xem ngày trước chỉ để xem; bản ghi mới luôn lưu cho hôm nay (SRS ATT 2.1). |
| BR-007 | Danh sách rỗng ghi rõ phạm vi và ngày (SRS ATT 2.1). |
| BR-008 | Sau thời gian không thao tác (mặc định 2 phút), màn hình hiện lớp che, không có tên hay ảnh trẻ (SRS ATT BR-ATT-026). |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| HISUINTERN-580: UI-US-001 - Xem danh sách trẻ ở cổng | https://bba-attendance-visitor.lovable.app/ |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Phạm vi | Hiển thị | — | Centre, level, lớp của iPad | BR-005 | Luôn ở đầu màn hình. |
| Thẻ trẻ | Danh sách | — | Trẻ trong phạm vi | FR-001;BR-001 | Ảnh hoặc chữ viết tắt, họ tên, trạng thái. |
| Nhiệt độ hôm nay | Nhãn | — | Theo trẻ | FR-002;BR-004 | Đã đo hay chưa; cờ đỏ khi số đo cao. |
| Cờ đi muộn | Nhãn | — | Ẩn | FR-002;BR-003 | Chỉ nhân viên thấy. |
| Tìm kiếm | Nhập | Không | Trống | FR-003 | Tìm theo tên khi đang gõ. |
| Lọc xe bus | Chọn | Không | Tất cả | FR-003 | Chỉ hiện trẻ của xe đã chọn. |
| Ngày | Chọn ngày | Có | Hôm nay | FR-004;BR-006 | Xem lại ngày trước. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-001 | Xem danh sách không tạo hay thay đổi bản ghi điểm danh (SRS ATT BR-ATT-028; BR-006). |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-001 | Lớp K1 · Sunflower có 15 trẻ; 10 trẻ đã check-in, 1 trẻ nghỉ phép đã duyệt | nhân viên mở danh sách | 10 thẻ Signed in, 1 thẻ On leave, 4 thẻ Not here yet; Not here yet không tô đỏ | FR-001;BR-002;BR-004;DATA-001 |
| AC-002 | Leo check-in lúc 09:20; cut-off của Centre là 9:15 | nhân viên xem thẻ của Leo | thẻ có cờ đi muộn; phụ huynh của Leo không thấy cờ này | FR-002;BR-003 |
| AC-003 | Mia có số đo 37.8°C, ngưỡng 37.5°C | nhân viên xem thẻ của Mia | thẻ có cờ đỏ nhiệt độ | FR-002;BR-004 |
| AC-004 | Noah đang tạm nghỉ | nhân viên xem danh sách | không có thẻ của Noah | BR-001 |
| AC-005 | Nhân viên gõ “Em” | nhân viên xem danh sách | hiện các trẻ có tên khớp “Em” ngay khi gõ | FR-003 |
| AC-006 | Xe bus A có 7 trẻ | nhân viên lọc theo xe bus A | chỉ hiện 7 trẻ của xe bus A | FR-003 |
| AC-007 | Hôm nay là 01/12/2026 | nhân viên chọn ngày 30/11/2026 | hiện dữ liệu ngày 30/11/2026; check-in mới vẫn lưu cho 01/12/2026 | FR-004;BR-006 |
| AC-008 | Lớp K1 · Sunflower không có trẻ ngày 23/09/2026 | nhân viên chọn ngày đó | hiện “No children in K1 · Sunflower on 23/09/2026” | BR-007 |
| AC-009 | Emma có giờ đến, giờ về và 2 lần đo nhiệt độ | nhân viên mở ngày của Emma | hiện giờ đến, giờ về, 2 lần đo nhiệt độ và yêu cầu huỷ nếu có | FR-005 |
| AC-010 | iPad của Centre A, phạm vi K1 · Sunflower | nhân viên mở danh sách | đầu màn hình ghi K1 · Sunflower; không có trẻ của Centre khác | BR-005 |
| AC-011 | Không ai thao tác trên iPad 2 phút | nhân viên quay lại iPad | màn hình hiện lớp che, không có tên hay ảnh trẻ | BR-008 |

#### Dependencies (Phụ thuộc)

Thiết lập iPad và phạm vi (HISUINTERN-579); check-in, check-out (HISUINTERN-581, HISUINTERN-582); nhiệt độ (BBA-151); nghỉ phép (Parents App); giờ cut-off và ngưỡng sốt (SMS web).

## 7. Phụ lục

### Phụ lục A. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRD này |
|---|---|
| Not here yet | Trẻ chưa check-in trong ngày; là trạng thái bình thường (SRS ATT BR-ATT-016). |
| Cut-off | Giờ của Centre mà check-in sau giờ đó bị gắn cờ đi muộn (SRS ATT BR-ATT-009). |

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
