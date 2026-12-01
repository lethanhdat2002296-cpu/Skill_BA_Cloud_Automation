# Functional Requirements Specification — Handover Photo Capture

**Dự án:** Busy Bees Asia SMS · **Module:** Attendance App (iPad tại cổng) — Kiosk · **Tính năng:** BBA-149 Handover photo capture  
**Mã tài liệu:** FRD-4.4.1.03_Handover_Photo_Capture · **Sprint:** 5 · **Phiên bản:** 0.2 · **Trạng thái:** BẢN NHÁP CHỜ XÁC NHẬN · **Ngày:** 01/12/2026  
**Người soạn:** Business Analysis · **Người review:** HaiNguyen · **Người duyệt:** BBA

## 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 26/11/2026 | Business Analysis | Khởi tạo |  |
| 0.2 | 01/12/2026 | Business Analysis | Viết lại theo SRS Attendance App, câu trả lời Sprint 4 và Plane; mỗi quy tắc ghi nguồn; bỏ nội dung kỹ thuật và nội dung không có nguồn. |  |

**Mức sẵn sàng:** Đã đặc tả User Story, FR, quy tắc, kiểm tra, dữ liệu, tiêu chí nghiệm thu; còn câu hỏi mở ở mục 7.

## 2. Mục đích và bối cảnh

Tài liệu đặc tả việc chụp ảnh bàn giao tại cổng trên Attendance App: mỗi lần check-in và check-out, nhân viên chụp ảnh trẻ cùng người đưa hoặc người đón. Ảnh được lưu cùng bản ghi điểm danh để đối chiếu (Plane BBA-149) và phụ huynh thấy ảnh lúc giao nhận trên Parents App (S4-Q Q-81-02).

## 3. Phạm vi và ranh giới phase

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Chụp ảnh bàn giao bắt buộc khi check-in và check-out; chụp lại, đổi camera; ảnh của trẻ đi xe bus; lưu ảnh cùng bản ghi điểm danh; phụ huynh xem ảnh giao nhận. | Chọn người đưa (HISUINTERN-581) và người đón (BBA-150, HISUINTERN-582); nhiệt độ (BBA-151); huỷ bản ghi điểm danh (SRS ATT 2.5); xem, xuất ảnh trên SMS web; nhận diện khuôn mặt (SRS CHF 1.2: không thuộc Phase 1). |

## 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| Nhân viên tại cổng | Trẻ của Centre theo phạm vi iPad (SRS ATT BR-ATT-024). | Chụp ảnh bàn giao khi check-in, check-out. Không ghi tên người bấm nút (SRS ATT BR-ATT-004). |
| Phụ huynh (Guardian) | Con của mình. | Xem ảnh giao nhận trên Parents App (S4-Q Q-81-02). |
| System | Bản ghi điểm danh của trẻ. | Lưu ảnh cùng bản ghi điểm danh. |

## 5. Tổng quan tính năng và phân rã chức năng

| Module | Tính năng | Mô tả | User Story |
|---|---|---|---|
| Kiosk | Chụp ảnh bàn giao | Ảnh bắt buộc cho mỗi lần check-in, check-out; lưu cùng bản ghi điểm danh. | BBA-149: US-001 |

## 6. Yêu cầu chức năng theo User Story

### 6.1 BBA-149: US-001 - Chụp ảnh bàn giao

#### User Story

Là nhân viên tại cổng, tôi muốn chụp ảnh trẻ cùng người đưa hoặc người đón mỗi lần nhận và trả trẻ, để có bằng chứng bàn giao.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Hệ thống phải yêu cầu một ảnh cho mỗi lần check-in và mỗi lần check-out; chưa có ảnh thì không lưu được (SRS ATT 2.2, 2.3; BR-ATT-006). |
| FR-002 | Hệ thống phải mở camera toàn màn hình với các thao tác chụp, đổi camera, chụp lại và lưu (SRS ATT 2.2). |
| FR-003 | Hệ thống phải lưu ảnh cùng bản ghi điểm danh của trẻ (Plane BBA-149). |
| FR-004 | Hệ thống phải cho phụ huynh xem ảnh giao nhận lúc check-in và check-out của con mình trên Parents App (S4-Q Q-81-02; SRS PAR 3.1). |

#### Functional Flow - Main (Luồng chính)

1. Nhân viên mở check-in hoặc check-out của trẻ (HISUINTERN-581, HISUINTERN-582).
2. Nhân viên mở camera, chụp trẻ cùng người đưa hoặc người đón (FR-001; FR-002).
3. Nhân viên xem lại ảnh: dùng ảnh hoặc chụp lại (FR-002).
4. Nhân viên lưu check-in hoặc check-out. Hệ thống lưu ảnh cùng bản ghi điểm danh (FR-003; BR-001).
5. Phụ huynh xem ảnh giao nhận trên Parents App (FR-004; BR-004).

#### Functional Flow - Alternative (Luồng thay thế)

1. Trẻ đi xe bus: nhân viên lọc theo xe để gom trẻ của xe đó; check-in, check-out vẫn làm từng trẻ, mỗi trẻ một ảnh chụp cùng phụ xe (BR-002).
2. Nhân viên đổi camera trước, sau trước khi chụp (FR-002).

#### Functional Flow - Exception (Luồng ngoại lệ)

1. Chưa có ảnh: không lưu được check-in hoặc check-out (FR-001; VAL-001).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-001 | Mỗi lần check-in và check-out có một ảnh và một thời gian (SRS ATT BR-ATT-006; SRS OPS BR-OPS-005). |
| BR-002 | Lọc theo xe bus chỉ để gom trẻ của một xe vào một danh sách. Check-in, check-out vẫn làm từng trẻ; mỗi trẻ có bản ghi riêng, ảnh riêng. Khi xe đến, người giao là tài xế; khi trẻ về, người nhận là phụ xe của công ty bus. Giáo viên chụp ảnh trẻ cùng phụ xe khi xe đến và trước khi xe đi (S4-Q Q-75-10). Câu trả lời này khác SRS ATT BR-ATT-008 (check-in theo nhóm); tài liệu theo Q-75-10. |
| BR-003 | Ảnh và bản ghi không ghi tên nhân viên bấm nút (SRS ATT BR-ATT-004). |
| BR-004 | Phụ huynh chỉ thấy ảnh giao nhận của con mình (S4-Q Q-81-02; SRS PAR BR-PAR-003). |
| BR-005 | Bản ghi điểm danh đã lên SMS không sửa, xoá được trên iPad, kể cả ảnh; nhân viên gửi yêu cầu huỷ bản ghi (SRS ATT BR-ATT-018, BR-ATT-019). |

#### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | Lưu check-in hoặc check-out khi chưa có ảnh. | Không lưu; yêu cầu chụp ảnh (SRS ATT 2.2, 2.3: “Required”). |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-149: UI-US-001 - Chụp ảnh bàn giao | https://bba-attendance-visitor.lovable.app/ |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Camera | Màn hình chụp | Có | Mở toàn màn hình | FR-002 | Chụp, đổi camera, chụp lại, lưu. |
| Ảnh bàn giao | Ảnh | Có | — | FR-001;VAL-001 | Hiển thị ảnh đã chụp trước khi lưu. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-001 | Lưu ảnh cùng bản ghi điểm danh của trẻ: trẻ, ngày, check-in hoặc check-out, thời gian (Plane BBA-149; SRS ATT BR-ATT-006). Thời gian lưu ảnh: OQ-01. |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-001 | Emma chưa check-in | nhân viên lưu check-in khi chưa chụp ảnh | không lưu; yêu cầu chụp ảnh | FR-001;VAL-001 |
| AC-002 | Nhân viên đã chụp ảnh nhưng ảnh mờ | nhân viên chọn chụp lại rồi lưu | bản ghi check-in có ảnh mới | FR-002;BR-001 |
| AC-003 | Xe bus A có 7 trẻ | nhân viên lọc theo xe bus A và check-in | mỗi trẻ có một bản ghi và một ảnh riêng; không có thao tác lưu chung cho cả xe | BR-002 |
| AC-004 | Emma check-out lúc 17:30 có ảnh | mẹ Emma mở Attendance trên Parents App | thấy ảnh giao nhận lúc check-out của Emma; không thấy ảnh của trẻ khác | FR-003;FR-004;BR-004;DATA-001 |
| AC-005 | Bản ghi check-in của Emma đã lên SMS | nhân viên muốn đổi ảnh trên iPad | không sửa được; nhân viên gửi yêu cầu huỷ bản ghi | BR-005 |
| AC-006 | Nhân viên check-in Emma | nhân viên xem bản ghi | bản ghi không có tên nhân viên bấm nút | BR-003 |

#### Dependencies (Phụ thuộc)

Check-in (HISUINTERN-581), check-out (HISUINTERN-582); Attendance của Parents App (HISUINTERN-546); huỷ bản ghi điểm danh (SRS ATT 2.5).

## 7. Câu hỏi mở

| Mã câu hỏi | Quyết định cần có | Người quyết định | Ưu tiên | Quyết định của BBA |
|---|---|---|---|---|
| OQ-01 | Ảnh bàn giao lưu bao lâu, ai được xem và xuất, có tự xoá hoặc ẩn không? (S4-Q Q-75-12: chưa phản hồi; Plane BBA-149 có nêu “retention rule”.) | BBA | Cao |  |

## 8. Phụ lục

### Phụ lục A. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRD này |
|---|---|
| Ảnh bàn giao | Ảnh trẻ cùng người đưa hoặc người đón, chụp khi check-in hoặc check-out. |
| Bản ghi điểm danh | Một lần check-in hoặc check-out của trẻ trong ngày (SRS ATT BR-ATT-001). |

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
