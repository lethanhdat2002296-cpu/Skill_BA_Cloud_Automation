# Functional Requirements Specification — Approval Authority Matrix by Brand

**Dự án:** Busy Bees Asia SMS · **Module:** Platform — Identity & Access › Roles & permissions · **Tính năng:** BBA-49 Approval authority matrix by brand  
**Mã tài liệu:** FRD-1.1.2.06_Approval_Authority_Matrix · **Sprint:** 5 · **Phiên bản:** 0.1 · **Trạng thái:** BẢN NHÁP CHỜ XÁC NHẬN · **Ngày:** 01/12/2026  
**Người soạn:** Business Analysis · **Người review:** HaiNguyen · **Người duyệt:** BBA

## 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 01/12/2026 | Business Analysis | Khởi tạo |  |

**Mức sẵn sàng:** Đã đặc tả User Story, FR, quy tắc, kiểm tra, dữ liệu, tiêu chí nghiệm thu; còn câu hỏi mở ở mục 7.

## 2. Mục đích và bối cảnh

Tài liệu đặc tả việc cấu hình ai duyệt từng loại yêu cầu theo quốc gia và brand (approval route), ví dụ withdrawal thiếu thời hạn thông báo: District Manager ở Singapore, Operations Manager ở Malaysia, Centre Director ở Odyssey (Plane BBA-49; SRS ADM 2.4, BR-ADM-020).

Approval route là nơi duy nhất đặt người duyệt; khi đổi route, yêu cầu mới đi theo route mới (SRS ADM BR-ADM-018; AC-ADM-010). Theo WF FIN, ma trận là quyết định quản trị của BBA: ai duyệt gì, đến giá trị nào.

## 3. Phạm vi và ranh giới phase

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Xem route theo loại yêu cầu, quốc gia, brand; sửa vai trò duyệt từng cấp (tối đa 2 cấp) và ngưỡng tiền; nạp route mặc định; xuất; lịch sử thay đổi route. | Cấu hình luồng duyệt chung (BBA-53); uỷ quyền duyệt (BBA-50); xử lý duyệt từng yêu cầu (My approvals); quyền cấp thêm cho nhân viên (SRS ADM 2.3). |

## 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| HQ Admin | Mọi quốc gia, brand, Centre (SRS ADM mục 2). | Cấu hình approval route. |
| HQ Ops / Head of Brand, District Manager, Operations Manager, Centre Director, Finance | Theo phạm vi. | Là người duyệt theo route (SRS ADM mục 2). |

## 5. Tổng quan tính năng và phân rã chức năng

| Module | Tính năng | Mô tả | User Story |
|---|---|---|---|
| Roles & permissions | Approval routes | Ai duyệt từng loại yêu cầu theo quốc gia, brand; cấp duyệt, ngưỡng tiền; mặc định; lịch sử. | BBA-49: US-001 |

## 6. Yêu cầu chức năng theo User Story

### 6.1 BBA-49: US-001 - Cấu hình approval route theo brand

#### User Story

Là HQ Admin, tôi muốn đặt ai duyệt từng loại yêu cầu cho từng quốc gia và brand ở một nơi, để mỗi yêu cầu đến đúng người duyệt.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Hệ thống phải hiển thị route theo loại yêu cầu, quốc gia, brand: người duyệt cấp 1, người duyệt cấp 2, ngưỡng tiền; lọc theo loại yêu cầu, quốc gia, brand (SRS ADM 2.4). |
| FR-002 | Hệ thống phải cho sửa route: chọn vai trò duyệt cho từng cấp, tối đa 2 cấp, ngưỡng tiền tuỳ chọn (SRS ADM 2.4). |
| FR-003 | Hệ thống phải cho nạp route mặc định cho mọi loại yêu cầu; HQ Admin sửa được (SRS ADM 2.4; BR-ADM-020 đến BR-ADM-023). |
| FR-004 | Hệ thống phải cho xuất mọi route và xem lịch sử mọi thay đổi route (SRS ADM 2.4). |
| FR-005 | Yêu cầu mới phải được gửi tới người duyệt theo route đang có hiệu lực, cấp 1 trước, cấp 2 chỉ sau khi cấp 1 duyệt (SRS ADM AC-ADM-009, AC-ADM-010). Ngày hiệu lực và yêu cầu đang chờ: OQ-05. |

#### Functional Flow - Main (Luồng chính)

1. HQ Admin mở Organisation › Approval routes và lọc theo loại yêu cầu, quốc gia, brand (FR-001).
2. HQ Admin chọn một route, đặt vai trò duyệt cấp 1, cấp 2 và ngưỡng tiền, rồi lưu (FR-002; BR-002; VAL-001).
3. Hệ thống ghi lịch sử thay đổi (FR-004).
4. Yêu cầu mới của loại đó được gửi theo route đã lưu (FR-005; BR-001).

#### Functional Flow - Alternative (Luồng thay thế)

1. Nạp route mặc định: hệ thống điền route mặc định cho mọi loại yêu cầu; HQ Admin sửa nếu cần (FR-003; BR-003).
2. Xuất mọi route (FR-004).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-001 | Người duyệt chỉ được cấu hình ở Approval routes; không màn hình nào khác đặt người duyệt (SRS ADM BR-ADM-018). |
| BR-002 | Một route có tối đa 2 cấp và một ngưỡng tiền tuỳ chọn; vượt ngưỡng thì cần cấp 2 (SRS ADM BR-ADM-019). |
| BR-003 | Route mặc định cho withdrawal: đủ thời hạn thông báo – Centre Director; thiếu thời hạn – District Manager (Singapore), Operations Manager (Malaysia), Centre Director (Odyssey), Head of Brand (Brighton); giữa tháng – Centre Director rồi District Manager hoặc Operations Manager (SRS ADM BR-ADM-020). Malaysia không có District Manager; cấp tương đương là Operations Manager (WF ENR). Temporary withdrawal, transfer: OQ-01, OQ-02. |
| BR-004 | Route mặc định khác: discount – Centre Director rồi Finance; registration fee waiver – Finance; void attendance, leave, thay đổi người đón, ảnh, báo cáo và portfolio – Centre Director; credit note, refund, notice waiver – Finance, mặc định không có ngưỡng tiền (SRS ADM BR-ADM-022, BR-ADM-023). Void attendance: OQ-03; retention fee waiver: OQ-04; giá trị ngưỡng: OQ-06. |

#### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | Route có nhiều hơn 2 cấp. | Không lưu (SRS ADM BR-ADM-019). |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-49: UI-US-001 - Cấu hình approval route theo brand | https://bba-sms-crm.lovable.app/organisation/approvals |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Bộ lọc | Chọn | Không | Tất cả | FR-001 | Loại yêu cầu, quốc gia, brand. |
| Người duyệt cấp 1 / cấp 2 | Chọn vai trò | Cấp 1: Có | Theo mặc định | FR-002;BR-002;VAL-001 | Tối đa 2 cấp. |
| Ngưỡng tiền | Số | Không | Trống | FR-002;BR-002 | Vượt ngưỡng thì cần cấp 2. |
| Load default routes | Thao tác | — | — | FR-003;BR-003;BR-004 | Điền route mặc định. |
| Export / History | Thao tác | — | — | FR-004 | Xuất route; xem lịch sử. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-001 | Lưu route theo loại yêu cầu, quốc gia, brand: vai trò cấp 1, cấp 2, ngưỡng tiền; lịch sử mỗi thay đổi (SRS ADM 2.4). |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-001 | Route discount là Centre Director rồi Finance | có yêu cầu discount ở Centre A | yêu cầu đến Centre Director trước, đến Finance chỉ sau khi cấp 1 duyệt | FR-005;BR-002 |
| AC-002 | HQ Admin đổi người duyệt withdrawal thiếu thời hạn ở Singapore | có withdrawal thiếu thời hạn mới ở Singapore | yêu cầu đến vai trò vừa đặt trong Approval routes | FR-002;FR-005;BR-001;DATA-001 |
| AC-003 | Chưa có route | HQ Admin chọn Load default routes | withdrawal thiếu thời hạn: District Manager (Singapore), Operations Manager (Malaysia), Centre Director (Odyssey), Head of Brand (Brighton) | FR-003;BR-003 |
| AC-004 | Route mặc định đã nạp | HQ Admin xem route credit note | người duyệt Finance, không có ngưỡng tiền | BR-004 |
| AC-005 | HQ Admin thêm cấp thứ 3 | HQ Admin lưu | không lưu | VAL-001 |
| AC-006 | Route đã sửa 2 lần | HQ Admin xem lịch sử và xuất | hiện 2 thay đổi; file xuất có mọi route | FR-001;FR-004 |

#### Dependencies (Phụ thuộc)

Luồng duyệt chung (BBA-53); uỷ quyền duyệt (BBA-50); vai trò người dùng (SRS ADM 2.3); các module có yêu cầu cần duyệt (Joining & leaving, Fees, Daily operations, Learning).

## 7. Câu hỏi mở

| Mã câu hỏi | Quyết định cần có | Người quyết định | Ưu tiên | Quyết định của BBA |
|---|---|---|---|---|
| OQ-01 | Temporary withdrawal: SRS ADM BR-ADM-021 (Singapore: Centre Director; Malaysia: Centre Director rồi Operations Manager), WF CD/DM 16/09 (Odyssey: Centre Director, brand khác: District Manager, một cấp), PRD SMS 7.2 (“Always two”) khác nhau. Route mặc định nào đúng? | BBA HQ Ops | Cao |  |
| OQ-02 | Transfer thiếu thời hạn: SRS ADM BR-ADM-021 (District Manager của cả hai Centre) khác PRD SMS (Centre Director bên chuyển rồi bên nhận). Route nào đúng? | BBA HQ Ops | Cao |  |
| OQ-03 | Void attendance: SRS ADM BR-ADM-023 (Centre Director) khác PRD SMS và S4-Q Q-81-03 (Centre Admin, Centre Director hoặc Senior Teacher được chỉ định, một trong ba). Route nào đúng? | BBA | Trung bình |  |
| OQ-04 | Retention fee waiver (Malaysia) có 3 bước (SRS ADM BR-ADM-022) nhưng route tối đa 2 cấp (BR-ADM-019). Xử lý thế nào? | BBA Finance | Trung bình |  |
| OQ-05 | Plane BBA-49 có “effective dating”: đổi route có ngày hiệu lực không, và yêu cầu đang chờ duyệt khi đổi route đi theo route cũ hay mới? Nguồn chưa nêu. | BBA / HQ Admin | Cao |  |
| OQ-06 | Giá trị ngưỡng tiền cho từng loại yêu cầu (WF FIN: “who approves what, and up to what value”). Nguồn chưa có giá trị. | BBA Finance | Trung bình |  |

## 8. Phụ lục

### Phụ lục A. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRD này |
|---|---|
| Approval route | Cấu hình người duyệt cho một loại yêu cầu theo quốc gia, brand: tối đa 2 cấp, ngưỡng tiền tuỳ chọn (SRS ADM 2.4). |
| Ngưỡng tiền | Giá trị mà vượt quá thì yêu cầu cần cấp 2 duyệt (SRS ADM BR-ADM-019). |

### Phụ lục B. Nguồn tham chiếu

| Tên viết tắt | Tài liệu | Ghi chú |
|---|---|---|
| SRS ADM | BBA-SMS-SRS-Administration v0.1 (14/10/2026): 2.4 Approval routes, BR-ADM-018 đến BR-ADM-023, AC-ADM-009, AC-ADM-010 | Nguồn chính. |
| PRD SMS | Busy Bees Asia — Tài liệu yêu cầu sản phẩm hệ thống quản lý học viên, mục 7.2 “The routes” (tra qua Let Quill) | Bảng route theo quy trình. |
| WF CD/DM | Workflow Centre Director và District Manager: “The approval authority matrix” (khách hàng chỉnh 16/09) (tra qua Let Quill) | Odyssey duyệt ở Centre Director. |
| WF ENR | Quy trình tuyển sinh CS, Enrolment, Admin, Centre Director: Actors & Conventions (phản hồi 22/09) (tra qua Let Quill) | Malaysia không có District Manager; Operations Manager. |
| WF FIN | Finance Workflows Requirements Workshop Output: Three approval flows (tra qua Let Quill) | Ma trận là quyết định quản trị. |
| S4-Q | Bảng tổng hợp câu hỏi làm rõ và phản hồi SMS Sprint 4: Q-81-03 | Người duyệt void điểm danh. |
| Plane | Mô tả task BBA-49 trên Plane | Phạm vi task. |
| Prototype | https://bba-sms-crm.lovable.app/organisation/approvals | Màn Approval routes. |
