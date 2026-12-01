# Functional Requirements Specification — Student List and Child Profile

**Dự án:** Busy Bees Asia SMS · **Module:** Teacher App — Children · **Tính năng:** HISUINTERN-567 Danh sách trẻ, hồ sơ trẻ, ghi chú staff  
**Mã tài liệu:** FRD-HISUINTERN-567_Student_List_Child_Profile · **Sprint:** 5 · **Phiên bản:** 0.1 · **Trạng thái:** BẢN NHÁP CHỜ XÁC NHẬN · **Ngày:** 01/12/2026  
**Người soạn:** Business Analysis · **Người review:** HaiNguyen · **Người duyệt:** BBA

## 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 01/12/2026 | Business Analysis | Khởi tạo |  |

**Mức sẵn sàng:** Đã đặc tả User Story, FR, quy tắc, kiểm tra, dữ liệu, tiêu chí nghiệm thu.

## 2. Mục đích và bối cảnh

Tài liệu đặc tả danh sách trẻ và hồ sơ trẻ trên Teacher App: giáo viên xem trẻ của lớp mình, mở hồ sơ trẻ để xem phụ huynh, hồ sơ sức khoẻ do gia đình khai, ghi chú của nhân viên, routine hôm nay và các update có trẻ (Plane HISUINTERN-567; SRS TCH 2.1, 2.2).

## 3. Phạm vi và ranh giới phase

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Danh sách trẻ của các lớp được phân công: tìm, lọc, sắp xếp; biểu tượng y tế; hồ sơ trẻ: thông tin trẻ, phụ huynh, hồ sơ sức khoẻ (chỉ xem), xác nhận khai báo của phụ huynh; thêm, sửa ghi chú của nhân viên; routine hôm nay; update có trẻ. | Sửa hồ sơ sức khoẻ (phụ huynh làm trên Parents App, SRS TCH BR-TCH-011); danh sách dị ứng và người đón (HISUINTERN-568); ghi routine (BBA-148); đăng moment. |

## 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| Giáo viên, Senior Teacher | Lớp được phân công (SRS TCH BR-TCH-001). | Xem danh sách, hồ sơ trẻ; thêm, sửa ghi chú của mình. |
| Phụ huynh (Guardian) | Con của mình. | Khai và cập nhật hồ sơ sức khoẻ trên Parents App (SRS TCH BR-TCH-011). |

## 5. Tổng quan tính năng và phân rã chức năng

| Module | Tính năng | Mô tả | User Story |
|---|---|---|---|
| Children | Danh sách trẻ | Trẻ của lớp được phân công; tìm, lọc, sắp xếp; biểu tượng y tế. | HISUINTERN-567: US-001 |
| Children | Hồ sơ trẻ và ghi chú staff | Thông tin trẻ, phụ huynh, hồ sơ sức khoẻ, ghi chú của nhân viên, routine hôm nay, update có trẻ. | HISUINTERN-567: US-002 |

## 6. Yêu cầu chức năng theo User Story

### 6.1 HISUINTERN-567: US-001 - Xem danh sách trẻ

#### User Story

Là giáo viên, tôi muốn xem danh sách trẻ của lớp mình và nhận ra ngay trẻ có vấn đề sức khoẻ, để chăm trẻ an toàn.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Hệ thống phải hiển thị trẻ của các lớp được phân công: ảnh, họ tên, lớp, ngày sinh, biểu tượng y tế (SRS TCH 2.1). |
| FR-002 | Hệ thống phải cho tìm theo tên trẻ, lọc theo lớp, sắp xếp theo tên (mặc định) hoặc ngày sinh (SRS TCH 2.1). |

#### Functional Flow - Main (Luồng chính)

1. Giáo viên mở danh sách trẻ (FR-001; BR-001).
2. Hệ thống hiển thị trẻ của lớp đang chọn; ở All my classes thì nhóm theo lớp (BR-002).
3. Giáo viên tìm, lọc, sắp xếp (FR-002) và chọn một trẻ để mở hồ sơ (US-002).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-001 | Giáo viên chỉ thấy lớp được phân công; bị gỡ khỏi lớp thì không còn thấy trẻ của lớp đó (SRS TCH BR-TCH-001, BR-TCH-002; PRD TCH Module 7). |
| BR-002 | Ở chế độ All my classes, danh sách nhóm theo lớp (SRS TCH BR-TCH-007). |
| BR-003 | Biểu tượng y tế hiện cạnh tên mọi trẻ có dị ứng hoặc bệnh lý, trên mọi danh sách của app (SRS TCH BR-TCH-014). Cảnh báo được sinh tự động từ hồ sơ sức khoẻ (S4-Q Q-69-02, Q-69-03). |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| HISUINTERN-567: UI-US-001 - Xem danh sách trẻ | https://bba-teacher.lovable.app/students |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Dòng trẻ | Danh sách | — | Trẻ của lớp đang chọn | FR-001;BR-001;BR-003 | Ảnh, họ tên, lớp, ngày sinh, biểu tượng y tế. |
| Tìm kiếm | Nhập | Không | Trống | FR-002 | Theo tên trẻ. |
| Lọc lớp | Chọn | Không | Lớp đang chọn | FR-002;BR-002 | Lớp được phân công. |
| Sắp xếp | Chọn | Không | Tên | FR-002 | Tên hoặc ngày sinh. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-001 | Xem danh sách không thay đổi dữ liệu trẻ (SRS TCH BR-TCH-011). |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-001 | Cô Priya dạy Nursery 2 và K1 Blue | cô mở danh sách trẻ ở All my classes | chỉ có trẻ của Nursery 2 và K1 Blue, nhóm theo lớp | FR-001;BR-001;BR-002;DATA-001 |
| AC-002 | Cô Priya vừa bị gỡ khỏi K1 Blue | cô mở danh sách trẻ | không còn trẻ của K1 Blue | BR-001 |
| AC-003 | Emma dị ứng đậu phộng | cô Priya xem danh sách | tên Emma có biểu tượng y tế | BR-003 |
| AC-004 | Danh sách có Emma và Ava | cô gõ “Em” và sắp theo ngày sinh | chỉ còn Emma; khi xoá tìm kiếm, danh sách sắp theo ngày sinh | FR-002 |

#### Dependencies (Phụ thuộc)

Phân công lớp (SMS); hồ sơ sức khoẻ (Parents App, SRS CHF 1.3).

### 6.2 HISUINTERN-567: US-002 - Xem hồ sơ trẻ và ghi chú của nhân viên

#### User Story

Là giáo viên, tôi muốn xem hồ sơ trẻ và ghi lại điều mình quan sát, để cả nhóm chăm trẻ có cùng thông tin.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-003 | Hệ thống phải hiển thị thông tin trẻ: ảnh, họ tên, lớp, phòng, ngày sinh; và phụ huynh: họ tên, quan hệ, điện thoại, email (SRS TCH 2.2). |
| FR-004 | Hệ thống phải hiển thị hồ sơ sức khoẻ ở chế độ chỉ xem: dị ứng, bệnh lý, tiền sử, ghi chú của gia đình, người cập nhật và ngày cập nhật gần nhất, và việc phụ huynh đã tick xác nhận khai báo (SRS TCH 2.2). |
| FR-005 | Hệ thống phải cho giáo viên thêm ghi chú của nhân viên, và cho người viết sửa ghi chú của mình; thay đổi được lưu lịch sử (SRS TCH 2.2). |
| FR-006 | Hệ thống phải hiển thị routine hôm nay của trẻ theo loại, kèm đường dẫn ghi routine, và các update có gắn trẻ (SRS TCH 2.2). |

#### Functional Flow - Main (Luồng chính)

1. Giáo viên mở hồ sơ trẻ từ danh sách (FR-003).
2. Hệ thống hiển thị thông tin trẻ, phụ huynh, hồ sơ sức khoẻ, ghi chú của nhân viên, routine hôm nay, update có trẻ (FR-004; FR-006).
3. Giáo viên thêm ghi chú của nhân viên (FR-005; BR-005).

#### Functional Flow - Alternative (Luồng thay thế)

1. Giáo viên sửa ghi chú do chính mình viết; lịch sử giữ nội dung cũ (FR-005; BR-006).
2. Thông tin của gia đình có vẻ sai: giáo viên báo Centre Director, không sửa trên app (BR-004).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-004 | Phụ huynh là chủ hồ sơ sức khoẻ và khai trên Parents App. Không trường nào sửa được trên Teacher App; nhân viên không ghi đè thông tin phụ huynh khai. Thấy sai thì giáo viên báo Centre Director (SRS TCH BR-TCH-011, BR-TCH-013; S4-Q Q-70-10). |
| BR-005 | Ghi chú của nhân viên nằm cạnh nội dung của gia đình, ghi rõ do nhân viên viết, không thay thế và không gộp vào nội dung của gia đình (SRS TCH BR-TCH-012; PRD TCH Module 7). Phụ huynh không cần thấy ghi chú này (S4-Q Q-69-08). |
| BR-006 | Chỉ người viết sửa được ghi chú của mình; mọi thay đổi được giữ trong lịch sử (SRS TCH 2.2). |
| BR-007 | Hồ sơ chưa khai báo khác với hồ sơ đã khai báo là không có dị ứng (S4-Q Q-70-09). |

#### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | Sửa ghi chú do người khác viết. | Không cho sửa (SRS TCH 2.2). |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| HISUINTERN-567: UI-US-002 - Xem hồ sơ trẻ và ghi chú của nhân viên | https://bba-teacher.lovable.app/students |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Thông tin trẻ | Hiển thị | — | — | FR-003 | Ảnh, họ tên, lớp, phòng, ngày sinh. |
| Phụ huynh | Hiển thị | — | — | FR-003 | Họ tên, quan hệ, điện thoại, email. |
| Hồ sơ sức khoẻ | Hiển thị | — | Chỉ xem | FR-004;BR-004;BR-007 | Dị ứng, bệnh lý, tiền sử, ghi chú của gia đình, người và ngày cập nhật, xác nhận khai báo. |
| Note from staff | Nhập | Không | Trống | FR-005;BR-005;BR-006;VAL-001 | Thêm, sửa ghi chú của mình. |
| Routine hôm nay | Hiển thị | — | — | FR-006 | Theo loại; đường dẫn ghi routine (BBA-148). |
| Update có trẻ | Danh sách | — | — | FR-006 | Moment có gắn trẻ. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-002 | Ghi chú của nhân viên lưu người viết, thời điểm, nội dung; mỗi lần sửa lưu nội dung cũ, nội dung mới, thời điểm (SRS TCH 2.2). |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-005 | Emma có bố mẹ là Sarah và John | cô Priya mở hồ sơ Emma | hiện thông tin Emma và Sarah, John với quan hệ, điện thoại, email | FR-003 |
| AC-006 | Mẹ Emma khai dị ứng đậu phộng và đã tick xác nhận | cô Priya xem hồ sơ sức khoẻ | hiện dị ứng, người và ngày cập nhật, xác nhận khai báo; không sửa được trường nào | FR-004;BR-004 |
| AC-007 | Hồ sơ sức khoẻ của Leo chưa khai báo | cô Priya mở hồ sơ Leo | hồ sơ hiện là chưa khai báo, không hiện là không có dị ứng | BR-007 |
| AC-008 | Cô Priya thấy Emma nổi mẩn sau bữa trưa | cô thêm ghi chú của nhân viên | ghi chú hiện cạnh nội dung của gia đình, ghi tên cô Priya; nội dung của gia đình giữ nguyên; phụ huynh không thấy ghi chú | FR-005;BR-005;DATA-002 |
| AC-009 | Ghi chú do cô Priya viết | cô Lan mở ghi chú | cô Lan không sửa được | VAL-001;BR-006 |
| AC-010 | Cô Priya sửa ghi chú của mình | cô lưu | ghi chú cập nhật; lịch sử giữ nội dung cũ | BR-006;DATA-002 |
| AC-011 | Emma có Meals và Milk hôm nay, được gắn trong 1 moment | cô mở hồ sơ Emma | hiện routine hôm nay theo loại và moment có Emma | FR-006 |

#### Dependencies (Phụ thuộc)

US-001; hồ sơ sức khoẻ (Parents App); routine (BBA-148); moment (Teacher App 4.2).

## 7. Phụ lục

### Phụ lục A. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRD này |
|---|---|
| Note from staff | Ghi chú của nhân viên về điều quan sát ở trẻ, nằm cạnh nội dung của gia đình (SRS TCH BR-TCH-012). |
| Biểu tượng y tế | Biểu tượng cạnh tên trẻ có dị ứng hoặc bệnh lý (SRS TCH BR-TCH-014). |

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
