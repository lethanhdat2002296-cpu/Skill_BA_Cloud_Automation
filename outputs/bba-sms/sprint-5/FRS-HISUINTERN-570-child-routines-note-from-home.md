# Functional Requirements Specification — Child Routines and Note from Home

**Dự án:** Busy Bees Asia SMS · **Module:** Teacher App — Children · **Tính năng:** HISUINTERN-570 Routines từng trẻ: sửa/xoá, ngày của trẻ, note từ nhà  
**Mã tài liệu:** FRD-HISUINTERN-570_Child_Routines_Note_From_Home · **Sprint:** 5 · **Phiên bản:** 0.1 · **Trạng thái:** BẢN NHÁP CHỜ XÁC NHẬN · **Ngày:** 01/12/2026  
**Người soạn:** Business Analysis · **Người review:** HaiNguyen · **Người duyệt:** BBA

## 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 01/12/2026 | Business Analysis | Khởi tạo |  |

**Mức sẵn sàng:** Đã đặc tả User Story, FR, quy tắc, kiểm tra, dữ liệu, tiêu chí nghiệm thu.

## 2. Mục đích và bối cảnh

Tài liệu đặc tả phần routine của từng trẻ trên Teacher App: xem ngày của trẻ, sửa, xoá routine, và đọc note từ nhà do phụ huynh viết (Plane HISUINTERN-570; SRS TCH 3.1).

Ghi routine cho cả lớp, field, quy tắc dữ liệu và quy tắc sửa, xoá routine theo BBA-148 (bám BBA-78). Tài liệu này không lặp lại các quy tắc đó.

## 3. Phạm vi và ranh giới phase

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Ngày của một trẻ theo thứ tự thời gian; sửa, xoá routine của trẻ; xem note từ nhà dưới “From the family” (chỉ xem); dấu note chưa đọc trên dòng trẻ. | Tổng quan routine của lớp và ghi routine cho cả lớp (BBA-148); phụ huynh viết note từ nhà (Parents App; SRS PAR BR-PAR-016); phụ huynh xem routine (BBA-146). |

## 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| Giáo viên, Senior Teacher | Lớp được phân công. | Xem ngày của trẻ; sửa, xoá routine; đọc note từ nhà. |
| Phụ huynh (Guardian) | Con của mình. | Viết một note từ nhà mỗi ngày trên Parents App (SRS PAR BR-PAR-016). |

## 5. Tổng quan tính năng và phân rã chức năng

| Module | Tính năng | Mô tả | User Story |
|---|---|---|---|
| Daily care | Ngày của trẻ, sửa, xoá routine | Routine của trẻ theo thời gian; sửa, xoá theo BBA-148. | HISUINTERN-570: US-001 |
| Daily care | Note từ nhà | Đọc note phụ huynh viết; dấu chưa đọc. | HISUINTERN-570: US-002 |

## 6. Yêu cầu chức năng theo User Story

### 6.1 HISUINTERN-570: US-001 - Xem ngày của trẻ, sửa và xoá routine

#### User Story

Là giáo viên, tôi muốn xem mọi routine trong ngày của một trẻ và sửa, xoá routine ghi nhầm, để thông tin gửi phụ huynh luôn đúng.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Hệ thống phải hiển thị ngày của một trẻ: các routine trong ngày theo thứ tự thời gian (SRS TCH 3.1). |
| FR-002 | Hệ thống phải cho sửa thời gian và nội dung của routine, ghi lại người sửa (SRS TCH 3.1). |
| FR-003 | Hệ thống phải cho xoá routine sau khi xác nhận; routine đã xoá ẩn với phụ huynh và vẫn còn trong lịch sử (SRS TCH 3.1). |

#### Functional Flow - Main (Luồng chính)

1. Giáo viên chọn một trẻ ở màn routine của lớp. Hệ thống hiển thị ngày của trẻ (FR-001).
2. Giáo viên sửa một routine và lưu; hệ thống ghi người sửa (FR-002; BR-001; BR-002).
3. Giáo viên xoá một routine và xác nhận; routine ẩn với phụ huynh (FR-003; BR-003).

#### Functional Flow - Alternative (Luồng thay thế)

1. Giáo viên huỷ xác nhận xoá: routine giữ nguyên (FR-003).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-001 | Field, kiểm tra dữ liệu, thông báo và phạm vi sửa, xoá routine theo BBA-148 US-002, US-003 (bám BBA-78). |
| BR-002 | Mỗi routine ghi người tạo và người sửa gần nhất; “Logged by” là người đăng nhập, không đổi được (SRS TCH BR-TCH-022). |
| BR-003 | Xoá cần xác nhận; routine đã xoá không hiện với phụ huynh và vẫn có trong lịch sử (SRS TCH 3.1). |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| HISUINTERN-570: UI-US-001 - Xem ngày của trẻ, sửa và xoá routine | https://bba-teacher.lovable.app/routines |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Dòng routine | Danh sách | — | Theo thứ tự thời gian | FR-001;BR-002 | Loại, thời gian, nội dung, Logged by, người sửa. |
| Sửa | Thao tác | — | — | FR-002;BR-001 | Mở form sửa theo BBA-148. |
| Xoá | Thao tác | — | — | FR-003;BR-003 | Xác nhận rồi xoá. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-001 | Lịch sử sửa, xoá routine: giá trị cũ, giá trị mới, người thao tác, thời điểm (BBA-148 DATA-003). |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-001 | Emma có Meals 11:45 và Sleep 12:30 | cô Priya mở ngày của Emma | Meals hiện trước Sleep | FR-001 |
| AC-002 | Cô Priya ghi Meals cho Emma | cô Lan sửa Amount eaten và lưu | routine hiện Logged by Priya và người sửa là cô Lan; lịch sử có giá trị cũ, mới | FR-002;BR-001;BR-002;DATA-001 |
| AC-003 | Milk 10:00 của Emma ghi nhầm | giáo viên xoá và xác nhận | phụ huynh không còn thấy Milk 10:00; lịch sử còn bản ghi | FR-003;BR-003 |

#### Dependencies (Phụ thuộc)

BBA-148 (ghi, sửa, xoá routine); BBA-146 (phụ huynh xem routine).

### 6.2 HISUINTERN-570: US-002 - Đọc note từ nhà

#### User Story

Là giáo viên, tôi muốn đọc note phụ huynh gửi trong ngày, để chăm trẻ theo dặn dò của gia đình.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-004 | Hệ thống phải hiển thị note từ nhà dưới “From the family”, kèm người viết và thời điểm, ở chế độ chỉ xem (SRS TCH 3.1). |
| FR-005 | Hệ thống phải đánh dấu trên dòng trẻ khi có note từ nhà chưa đọc, cho đến khi giáo viên mở ngày của trẻ (SRS TCH 3.1). |

#### Functional Flow - Main (Luồng chính)

1. Phụ huynh viết note từ nhà trên Parents App (BR-004).
2. Dòng trẻ ở màn routine của lớp có dấu note chưa đọc (FR-005).
3. Giáo viên mở ngày của trẻ; note hiện dưới “From the family” với người viết, thời điểm; dấu chưa đọc biến mất (FR-004; FR-005; BR-005).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-004 | Phụ huynh viết được một note từ nhà mỗi ngày, về giấc ngủ, ăn uống, tâm trạng (SRS PAR 3.2, BR-PAR-016). |
| BR-005 | Nhân viên chỉ đọc note từ nhà, không sửa, không xoá (SRS TCH BR-TCH-028). |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| HISUINTERN-570: UI-US-002 - Đọc note từ nhà | https://bba-teacher.lovable.app/routines |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| From the family | Khối hiển thị | — | Ẩn khi không có note | FR-004;BR-005 | Note, người viết, thời điểm; chỉ xem. |
| Dấu note chưa đọc | Nhãn | — | Ẩn | FR-005 | Hiện trên dòng trẻ cho đến khi mở ngày của trẻ. |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-004 | Mẹ Chloe viết “She slept late last night” | cô Priya xem màn routine của lớp | dòng Chloe có dấu note chưa đọc | FR-005;BR-004 |
| AC-005 | Như AC-004 | cô Priya mở ngày của Chloe | note hiện dưới “From the family” với người viết, thời điểm; không sửa, xoá được; dấu chưa đọc biến mất | FR-004;FR-005;BR-005 |

#### Dependencies (Phụ thuộc)

Phụ huynh viết note từ nhà (Parents App); màn routine của lớp (BBA-148 US-001).

## 7. Phụ lục

### Phụ lục A. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRD này |
|---|---|
| Note từ nhà | Ghi chú phụ huynh viết trong ngày trên Parents App cho giáo viên đọc (SRS PAR BR-PAR-016; SRS TCH 3.1). |
| From the family | Khối hiển thị note từ nhà trong ngày của trẻ (SRS TCH 3.1). |

### Phụ lục B. Nguồn tham chiếu

| Tên viết tắt | Tài liệu | Ghi chú |
|---|---|---|
| SRS TCH | BBA-SMS-SRS-Teacher-App v0.1 (14/10/2026): 2.1–2.4, 3.1, BR-TCH-001 đến BR-TCH-028, 6.1, AC-TCH | Nguồn chính của Teacher App. |
| PRD TCH | Busy Bees Asia Teacher Mobile App Requirements Document: Module 3 Routines, Module 7 Students and allergies (tra qua Let Quill) | Quy tắc nghiệp vụ của Teacher App. |
| S4-Q | Bảng tổng hợp câu hỏi làm rõ và phản hồi SMS Sprint 4 (BBA_SMS_S4_Tổng hợp câu hỏi phản hồi.xlsx) | Câu trả lời của BBA; ưu tiên khi khác SRS. |
| SRS PAR | BBA-SMS-SRS-Parents-App v0.1: BR-PAR-016 | Phụ huynh viết note from home. |
| SRS CHF | BBA-SMS-SRS-Children-and-Families v0.1: 1.3, 1.5, BR-CHF-038 | Hồ sơ sức khoẻ, người đón. |
| BBA-78 | FRS BBA-78 Daily routines – view & edit (web) v0.1 | Chuẩn dữ liệu routine. |
| BBA-148 | FRS BBA-148 Routines – bulk record v0.2 | Ghi, sửa, xoá routine trên Teacher App. |
| Plane | Mô tả task trên Plane | Phạm vi task. |
