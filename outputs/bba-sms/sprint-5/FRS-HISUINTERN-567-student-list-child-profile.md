# Functional Requirements Specification — Student List and Child Profile

**Dự án:** Busy Bees Asia SMS · **Phân hệ:** Teacher App — Children · **Tính năng:** HISUINTERN-567 Danh sách trẻ, hồ sơ trẻ và ghi chú của nhân viên  
**Mã tài liệu:** FRS-HISUINTERN-567_Student_List_Child_Profile · **Sprint:** 5 · **Phiên bản:** 0.1 · **Trạng thái:** BẢN NHÁP CHỜ XÁC NHẬN · **Ngày:** 01/12/2026  
**Người soạn:** Business Analysis · **Người review:** HaiNguyen · **Người duyệt:** BBA

## 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 01/12/2026 | Business Analysis | Khởi tạo |  |

**Mức sẵn sàng:** Đã đặc tả User Story, FR, quy tắc, kiểm tra, dữ liệu, tiêu chí nghiệm thu.

## 2. Mục đích và bối cảnh

Trên Teacher App, giáo viên xem danh sách trẻ thuộc các lớp được phân công. Từ danh sách, giáo viên có thể mở hồ sơ để xem thông tin của trẻ và phụ huynh, hồ sơ sức khỏe do gia đình khai báo, ghi chú của nhân viên, routine trong ngày và các bài đăng có gắn thẻ trẻ.

## 3. Phạm vi triển khai

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Giáo viên có thể tìm, lọc và sắp xếp danh sách trẻ thuộc lớp được phân công. Biểu tượng y tế xuất hiện cạnh tên trẻ có dị ứng hoặc bệnh lý. Trong hồ sơ trẻ, giáo viên xem thông tin của trẻ và phụ huynh, hồ sơ sức khỏe và trạng thái xác nhận khai báo, routine trong ngày và các bài đăng có gắn thẻ trẻ. Giáo viên có thể thêm ghi chú và sửa ghi chú do mình viết. | Phụ huynh cập nhật hồ sơ sức khỏe trên Parents App (SRS TCH BR-TCH-011). Danh sách dị ứng và người đón thuộc HISUINTERN-568. Ghi routine thuộc BBA-148. Đăng Moment nằm ngoài phạm vi tài liệu này. |

## 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| Giáo viên, Senior Teacher | Lớp được phân công (SRS TCH BR-TCH-001). | Xem danh sách và hồ sơ trẻ. Thêm ghi chú và sửa ghi chú do mình viết. |
| Phụ huynh (Guardian) | Con của mình. | Khai báo và cập nhật hồ sơ sức khỏe của con trên Parents App (SRS TCH BR-TCH-011). |

## 5. Tổng quan tính năng và phân rã chức năng

| Module | Tính năng | Mô tả | User Story |
|---|---|---|---|
| Children | Danh sách trẻ | Tìm, lọc và sắp xếp trẻ thuộc các lớp được phân công. Xem biểu tượng y tế cạnh tên trẻ. | HISUINTERN-567: US-001 |
| Children | Hồ sơ trẻ và ghi chú của nhân viên | Xem thông tin của trẻ và phụ huynh, hồ sơ sức khỏe, ghi chú của nhân viên, routine trong ngày và các bài đăng có gắn thẻ trẻ. | HISUINTERN-567: US-002 |

## 6. Yêu cầu chức năng theo User Story

### 6.1 HISUINTERN-567: US-001 - Xem danh sách trẻ

#### User Story

Là giáo viên, tôi muốn xem danh sách trẻ thuộc lớp mình và nhận biết trẻ cần lưu ý về sức khỏe để chăm sóc trẻ an toàn.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Danh sách chỉ hiển thị trẻ thuộc các lớp giáo viên được phân công. Mỗi dòng gồm ảnh, họ tên, lớp, ngày sinh và biểu tượng y tế nếu có. |
| FR-002 | Giáo viên có thể tìm trẻ theo tên, lọc theo lớp và sắp xếp theo tên hoặc ngày sinh. Mặc định, danh sách sắp xếp theo tên. |

#### Functional Flow - Main (Luồng chính)

1. Giáo viên mở danh sách trẻ (FR-001; BR-001).
2. Hệ thống hiển thị trẻ của lớp đang chọn. Khi giáo viên chọn All my classes, hệ thống nhóm trẻ theo lớp (BR-002).
3. Giáo viên có thể tìm, lọc hoặc sắp xếp danh sách (FR-002), sau đó chọn một trẻ để mở hồ sơ (US-002).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-001 | Giáo viên chỉ xem được trẻ thuộc các lớp được phân công. Khi giáo viên không còn được phân công một lớp, danh sách không hiển thị trẻ của lớp đó (SRS TCH BR-TCH-001, BR-TCH-002, PRD TCH Module 7). |
| BR-002 | Khi chọn All my classes, giáo viên thấy danh sách trẻ được nhóm theo lớp (SRS TCH BR-TCH-007). |
| BR-003 | Trên mọi danh sách trong Teacher App, hệ thống tự động hiển thị biểu tượng y tế cạnh tên trẻ có dị ứng hoặc bệnh lý đã ghi nhận trong hồ sơ sức khỏe (SRS TCH BR-TCH-014, S4-Q Q-69-02, Q-69-03). |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| HISUINTERN-567: UI-US-001 - Xem danh sách trẻ | https://bba-teacher.lovable.app/students |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Dòng trẻ | Danh sách | — | Trẻ của lớp đang chọn | FR-001;BR-001;BR-003 | Ảnh, họ tên, lớp, ngày sinh, biểu tượng y tế. |
| Tìm kiếm | Nhập | Không | Trống | FR-002 | Tìm trẻ theo tên. |
| Lọc lớp | Chọn | Không | Lớp đang chọn | FR-002;BR-002 | Chỉ chọn được lớp giáo viên được phân công. |
| Sắp xếp | Chọn | Không | Tên | FR-002 | Sắp xếp theo tên hoặc ngày sinh. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-001 | Việc xem danh sách không làm thay đổi dữ liệu của trẻ (SRS TCH BR-TCH-011). |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-001 | Cô Priya dạy Nursery 2 và K1 Blue | Cô Priya mở danh sách và chọn All my classes. | Danh sách chỉ hiển thị trẻ của Nursery 2 và K1 Blue, theo từng nhóm lớp. | FR-001;BR-001;BR-002;DATA-001 |
| AC-002 | Cô Priya không còn được phân công lớp K1 Blue. | Cô Priya mở danh sách trẻ. | Trẻ của lớp K1 Blue không còn xuất hiện trong danh sách. | BR-001 |
| AC-003 | Emma dị ứng đậu phộng | Cô Priya xem danh sách trẻ. | Biểu tượng y tế xuất hiện cạnh tên Emma. | BR-003 |
| AC-004 | Danh sách có Emma và Ava | Giáo viên nhập “Em” vào ô tìm kiếm và chọn sắp xếp theo ngày sinh. | Kết quả tìm kiếm chỉ hiển thị Emma. Khi xóa từ khóa, danh sách hiển thị lại các trẻ theo thứ tự ngày sinh. | FR-002 |

#### Dependencies (Phụ thuộc)

Thông tin phân công lớp trên SMS và hồ sơ sức khỏe trên Parents App (SRS CHF 1.3).

### 6.2 HISUINTERN-567: US-002 - Xem hồ sơ trẻ và ghi chú của nhân viên

#### User Story

Là giáo viên, tôi muốn xem hồ sơ của trẻ và ghi lại những điều quan sát được để nhóm chăm sóc cùng nắm thông tin.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-003 | Hồ sơ hiển thị hai nhóm thông tin. Thông tin trẻ gồm ảnh, họ tên, lớp, phòng và ngày sinh. Thông tin phụ huynh gồm họ tên, quan hệ với trẻ, số điện thoại và email (SRS TCH 2.2). |
| FR-004 | Giáo viên chỉ xem hồ sơ sức khỏe. Hồ sơ hiển thị dị ứng, bệnh lý, tiền sử, ghi chú của gia đình, người cập nhật gần nhất, ngày cập nhật và trạng thái xác nhận khai báo của phụ huynh (SRS TCH 2.2). |
| FR-005 | Giáo viên có thể thêm ghi chú của nhân viên. Chỉ người viết được sửa ghi chú của mình. Hệ thống lưu lịch sử mỗi lần sửa (SRS TCH 2.2). |
| FR-006 | Hồ sơ hiển thị routine trong ngày theo loại, đường dẫn sang chức năng ghi routine và các bài đăng (Moment) có gắn thẻ trẻ (SRS TCH 2.2). |

#### Functional Flow - Main (Luồng chính)

1. Giáo viên mở hồ sơ trẻ từ danh sách (FR-003).
2. Hồ sơ hiển thị thông tin của trẻ và phụ huynh, hồ sơ sức khỏe, ghi chú của nhân viên, routine trong ngày và các bài đăng có gắn thẻ trẻ (FR-004, FR-006).
3. Giáo viên thêm ghi chú của nhân viên (FR-005; BR-005).

#### Functional Flow - Alternative (Luồng thay thế)

1. Giáo viên có thể sửa ghi chú do mình viết. Hệ thống giữ nội dung cũ trong lịch sử (FR-005, BR-006).
2. Nếu nghi ngờ thông tin gia đình khai báo có sai sót, giáo viên báo Centre Director. Hồ sơ sức khỏe trên Teacher App ở chế độ chỉ xem (BR-004).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-004 | Phụ huynh khai báo và cập nhật hồ sơ sức khỏe của con trên Parents App. Giáo viên xem hồ sơ trên Teacher App ở chế độ chỉ đọc. Nếu phát hiện sai sót, giáo viên báo Centre Director (SRS TCH BR-TCH-011, BR-TCH-013, S4-Q Q-70-10). |
| BR-005 | Hệ thống hiển thị ghi chú của nhân viên thành mục riêng cạnh thông tin gia đình khai báo, kèm tên người viết. Thông tin gia đình khai báo được giữ nguyên. Phụ huynh không thấy ghi chú của nhân viên (SRS TCH BR-TCH-012, PRD TCH Module 7, S4-Q Q-69-08). |
| BR-006 | Chỉ người viết được sửa ghi chú của mình. Hệ thống lưu lịch sử mỗi lần sửa (SRS TCH 2.2). |
| BR-007 | Hệ thống phân biệt hai trường hợp: phụ huynh chưa khai báo và phụ huynh đã xác nhận trẻ không có dị ứng (S4-Q Q-70-09). |

#### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | Người dùng muốn sửa ghi chú do người khác viết. | Hệ thống chặn thao tác sửa (SRS TCH 2.2). |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| HISUINTERN-567: UI-US-002 - Xem hồ sơ trẻ và ghi chú của nhân viên | https://bba-teacher.lovable.app/students |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Thông tin trẻ | Hiển thị | — | — | FR-003 | Ảnh, họ tên, lớp, phòng, ngày sinh. |
| Phụ huynh | Hiển thị | — | — | FR-003 | Họ tên, quan hệ với trẻ, số điện thoại và email. |
| Hồ sơ sức khỏe | Hiển thị | — | Chỉ xem | FR-004;BR-004;BR-007 | Dị ứng, bệnh lý, tiền sử, ghi chú của gia đình, người và ngày cập nhật gần nhất, trạng thái xác nhận khai báo. |
| Note from staff | Nhập | Không | Trống | FR-005;BR-005;BR-006;VAL-001 | Thêm ghi chú hoặc sửa ghi chú do mình viết. |
| Routine hôm nay | Hiển thị | — | — | FR-006 | Hiển thị routine trong ngày theo loại, kèm đường dẫn sang chức năng ghi routine (BBA-148). |
| Bài đăng có gắn thẻ trẻ | Danh sách | — | — | FR-006 | Danh sách Moment có gắn thẻ trẻ đang xem. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-002 | Mỗi ghi chú lưu người viết, thời điểm tạo và nội dung. Khi có chỉnh sửa, lịch sử lưu nội dung trước và sau khi sửa, cùng thời điểm sửa (SRS TCH 2.2). |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-005 | Sarah và John là bố mẹ của Emma. | Cô Priya mở hồ sơ Emma. | Hồ sơ hiển thị thông tin Emma và thông tin của Sarah, John, gồm quan hệ với Emma, số điện thoại và email. | FR-003 |
| AC-006 | Mẹ Emma đã khai báo và xác nhận Emma bị dị ứng đậu phộng. | Cô Priya xem hồ sơ sức khỏe. | Hồ sơ hiển thị dị ứng đã khai báo, người và ngày cập nhật gần nhất, cùng trạng thái xác nhận. Các trường ở chế độ chỉ xem. | FR-004;BR-004 |
| AC-007 | Phụ huynh chưa khai báo hồ sơ sức khỏe của Leo. | Cô Priya mở hồ sơ Leo. | Hồ sơ hiển thị trạng thái “Chưa khai báo”. Trạng thái “Không có dị ứng” chỉ dùng khi phụ huynh đã khai báo như vậy. | BR-007 |
| AC-008 | Cô Priya thấy Emma nổi mẩn sau bữa trưa. | Cô Priya thêm ghi chú về quan sát của mình. | Ghi chú xuất hiện cạnh thông tin gia đình đã khai, kèm tên cô Priya. Thông tin gia đình giữ nguyên. Phụ huynh không thấy ghi chú. | FR-005;BR-005;DATA-002 |
| AC-009 | Ghi chú do cô Priya viết | Cô Lan mở ghi chú. | Cô Lan không thể sửa ghi chú. | VAL-001;BR-006 |
| AC-010 | Cô Priya thay đổi nội dung ghi chú do mình viết. | Cô Priya lưu thay đổi. | Ghi chú hiển thị nội dung mới. Nội dung trước khi sửa vẫn có trong lịch sử. | BR-006;DATA-002 |
| AC-011 | Emma có routine Meals và Milk trong ngày, đồng thời được gắn thẻ trong một Moment. | Giáo viên mở hồ sơ Emma. | Hồ sơ hiển thị Meals và Milk theo từng loại, cùng bài đăng có gắn thẻ Emma. | FR-006 |

#### Dependencies (Phụ thuộc)

US-001, hồ sơ sức khỏe trên Parents App, routine (BBA-148) và Moment (Teacher App 4.2).

## 7. Phụ lục

### Phụ lục A. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRS này |
|---|---|
| Note from staff | Ghi chú về quan sát của nhân viên đối với trẻ, hiển thị riêng cạnh thông tin gia đình khai báo (SRS TCH BR-TCH-012). |
| Biểu tượng y tế | Biểu tượng cạnh tên trẻ có dị ứng hoặc bệnh lý (SRS TCH BR-TCH-014). |

### Phụ lục B. Nguồn tham chiếu

| Tên viết tắt | Tài liệu | Ghi chú |
|---|---|---|
| SRS TCH | BBA-SMS-SRS-Teacher-App v0.1 (14/10/2026): 2.1–2.4, 3.1, BR-TCH-001 đến BR-TCH-028, 6.1, AC-TCH | Nguồn chính của Teacher App. |
| PRD TCH | Busy Bees Asia Teacher Mobile App Requirements Document: Module 3 Routines, Module 7 Students and allergies (tra qua Let Quill) | Quy tắc nghiệp vụ của Teacher App. |
| S4-Q | Bảng tổng hợp câu hỏi làm rõ và phản hồi SMS Sprint 4 (BBA_SMS_S4_Tổng hợp câu hỏi phản hồi.xlsx) | Khi nội dung khác với SRS, ưu tiên phản hồi của BBA. |
| SRS PAR | BBA-SMS-SRS-Parents-App v0.1: BR-PAR-016 | Phụ huynh viết note from home. |
| SRS CHF | BBA-SMS-SRS-Children-and-Families v0.1: 1.3, 1.5, BR-CHF-038 | Hồ sơ sức khỏe và người đón. |
| BBA-78 | FRS BBA-78 Daily routines – view & edit (web) v0.1 | Chuẩn dữ liệu routine. |
| BBA-148 | FRS BBA-148 Routines – bulk record v0.2 | Ghi, sửa, xoá routine trên Teacher App. |
| Plane | Mô tả task trên Plane | Phạm vi task. |
