# Functional Requirements Specification — Rating Scales – CRUD

**Dự án:** Busy Bees Asia SMS · **Module:** SMS — Learning › Learning setup · **Tính năng:** BBA-115 Rating scales – CRUD (+ show unrated to parents per brand)  
**Mã tài liệu:** FRS-3.4.4.03_Rating_Scales · **Sprint:** 5 · **Phiên bản:** 0.2 · **Trạng thái:** BẢN NHÁP CHỜ XÁC NHẬN · **Ngày:** 02/12/2026  
**Người soạn:** Business Analysis · **Người review:** HaiNguyen · **Người duyệt:** BBA

## 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 01/12/2026 | Business Analysis | Khởi tạo |  |

**Mức sẵn sàng:** Bản nháp đã có User Story, yêu cầu chức năng, quy tắc nghiệp vụ, quy tắc kiểm tra, yêu cầu dữ liệu và tiêu chí nghiệm thu.

## 2. Mục đích và bối cảnh

Trên SMS, HQ Admin và HQ Curriculum xem, thêm, sửa và xóa thang chấm theo Brand. Mọi thay đổi chỉ có hiệu lực sau khi được duyệt. Hệ thống ghi lại lịch sử thao tác (Scope BA, SRS LRN 2.1, Plane BBA-115).

## 3. Phạm vi và ranh giới phase

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Xem danh sách và quản lý thang chấm theo Brand. Phạm vi gồm thêm, sửa, xóa thang chấm, duyệt hoặc từ chối yêu cầu thay đổi và xem lịch sử. Mỗi mức có tên, ký hiệu tùy chọn và thứ tự hiển thị. | Cấu hình hiển thị hoặc ẩn mục tiêu chưa chấm cho phụ huynh. Chấm mục tiêu (objective) và tạo báo cáo PDF cho phụ huynh (SRS LRN 5.1). Checklist Template (BBA-114) và Portfolio Layout (BBA-116). |

## 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| HQ Admin, HQ Curriculum | Trong phạm vi Brand được phân quyền. | Thêm, sửa hoặc xóa thang chấm và gửi thay đổi để duyệt (Scope BA, SRS LRN BR-LRN-001). |
| Người duyệt | Trong phạm vi Brand được phân quyền. | Duyệt hoặc từ chối yêu cầu thay đổi thang chấm. |
| Centre Director, giáo viên | Trong phạm vi Centre hoặc lớp phụ trách. | Sử dụng thang chấm khi chấm báo cáo. Quyền chỉnh sửa thuộc HQ Admin và HQ Curriculum (SRS LRN BR-LRN-001). |

## 5. Tổng quan tính năng và phân rã chức năng

| Module | Tính năng | Mô tả | User Story |
|---|---|---|---|
| Learning setup | Danh sách thang chấm | Xem thang chấm và trạng thái theo Brand. | BBA-115: US-001 |
| Learning setup | Thêm, sửa, xóa và duyệt | Thay đổi chỉ có hiệu lực sau khi yêu cầu được duyệt. | BBA-115: US-002 |
| Learning setup | Lịch sử thao tác | Thao tác, người thực hiện, thời điểm. | BBA-115: US-003 |

## 6. Yêu cầu chức năng theo User Story

### 6.1 BBA-115: US-001 - Danh sách thang chấm

#### User Story

Là HQ Curriculum, tôi muốn xem danh sách thang chấm theo Brand để biết Brand đang dùng thang nào và có thay đổi nào đang chờ duyệt.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Hệ thống hiển thị danh sách thang chấm theo Brand. Mỗi thang hiển thị tên, số mức, tên và ký hiệu của từng mức, cùng trạng thái. |
| FR-002 | Người dùng có thể chọn Brand để lọc danh sách thang chấm. |

#### Functional Flow - Main (Luồng chính)

1. HQ Curriculum mở Learning › Setup › Rating scales (FR-001; BR-001).
2. HQ Curriculum chọn Brand cần xem trong bộ lọc (FR-002).
3. Hệ thống hiển thị các thang chấm của Brand đã chọn (FR-001, BR-002).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-001 | HQ Admin và HQ Curriculum có quyền thiết lập thang chấm. Centre Director và giáo viên chỉ sử dụng thang chấm khi chấm báo cáo. |
| BR-002 | Mỗi Brand có thang chấm riêng. Các lớp thuộc Brand sử dụng thang chấm của Brand đó. |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-115: UI-US-001 - Danh sách thang chấm | https://bba-sms-crm.lovable.app/learning/setup?tab=scales |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Brand | Bộ lọc | Không | Tất cả | FR-002 | Hiển thị các thang chấm thuộc Brand đã chọn. |
| Thẻ thang chấm | Danh sách | — | — | FR-001;BR-002 | Brand, tên thang, tên và ký hiệu từng mức, trạng thái. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-001 | Hệ thống lưu Brand, tên thang, thứ tự, tên và ký hiệu từng mức, cùng trạng thái (Scope BA, SRS LRN 2.1, Prototype). |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-001 | Small Wonder có thang: Beginning, Developing, Proficient | HQ lọc Brand Small Wonder | Danh sách hiển thị thang có 3 mức, tên và ký hiệu từng mức, cùng trạng thái Đang áp dụng. | FR-001;FR-002;DATA-001 |
| AC-002 | Small Wonder có thang Beginning, Developing, Proficient | giáo viên lớp Sunbeams của Small Wonder Tampines chấm báo cáo | Giáo viên sử dụng thang chấm của Small Wonder. | BR-002 |
| AC-003 | Centre Director mở Rating scales | CD tìm thao tác thêm, sửa, xóa | Màn hình không hiển thị thao tác thêm, sửa hoặc xóa. | BR-001 |

#### Dependencies (Phụ thuộc)

Brand (SMS).

### 6.2 BBA-115: US-002 - Thêm, sửa, xóa thang chấm và duyệt

#### User Story

Là HQ Curriculum, tôi muốn gửi yêu cầu thêm, sửa hoặc xóa thang chấm theo Brand để thay đổi chỉ có hiệu lực sau khi được duyệt.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-003 | Để thêm thang chấm, HQ chọn Brand, nhập tên thang và chọn cách hiển thị dạng sao hoặc dạng mức. Thang có từ 2 đến 5 mức. HQ đặt tên và sắp thứ tự cho từng mức. Ký hiệu của mỗi mức là tùy chọn. |
| FR-004 | HQ có thể đổi tên, ký hiệu hoặc thứ tự của các mức trong thang chấm. HQ cũng có thể xóa thang chấm. |
| FR-005 | Mỗi thao tác thêm, sửa hoặc xóa theo FR-003, FR-004 tạo một yêu cầu ở trạng thái Chờ duyệt. Thay đổi chỉ có hiệu lực khi người duyệt chấp thuận. |

#### Functional Flow - Main (Luồng chính)

1. HQ Curriculum chọn Thêm thang chấm và chọn Brand (FR-003, BR-002).
2. HQ Curriculum nhập thông tin thang chấm, sắp xếp các mức và chọn Gửi duyệt (FR-003, BR-003, VAL-001).
3. Hệ thống tạo yêu cầu ở trạng thái Chờ duyệt (FR-005, BR-004).
4. Người duyệt chọn Duyệt để chấp thuận yêu cầu (FR-005).
5. Thang chấm mới có hiệu lực và hiển thị trạng thái Đang áp dụng (FR-005, BR-004).

#### Functional Flow - Alternative (Luồng thay thế)

1. HQ Curriculum sửa hoặc xóa thang chấm, sau đó chọn Gửi duyệt (FR-004, FR-005).
2. Khi từ chối, người duyệt nhập lý do. Brand tiếp tục sử dụng thang chấm hiện hành, nếu có (FR-005, BR-005).

#### Functional Flow - Exception (Luồng ngoại lệ)

1. Hệ thống báo lỗi và chặn gửi duyệt nếu thiếu Brand, thiếu tên mức hoặc số mức nằm ngoài khoảng từ 2 đến 5 (VAL-001, VAL-002).
2. Brand đã có thang chấm thì hệ thống chặn thêm thang thứ hai (VAL-003).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-003 | Mỗi thang có từ 2 đến 5 mức. Tên mức là bắt buộc và ký hiệu là tùy chọn. Nếu một mức chưa có ký hiệu, bản in hiển thị tên mức đó. |
| BR-004 | Thao tác thêm, sửa hoặc xóa chỉ có hiệu lực sau khi được duyệt. Trong thời gian chờ duyệt, Brand tiếp tục sử dụng thang chấm hiện hành, nếu có (Scope BA). |
| BR-005 | Người duyệt phải nhập lý do khi từ chối yêu cầu (Scope BA). |

#### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | Thiếu Brand hoặc tên mức. | Hệ thống đánh dấu trường bắt buộc còn thiếu và chặn gửi duyệt. |
| VAL-002 | Số mức nhỏ hơn 2 hoặc lớn hơn 5. | Hệ thống chặn gửi duyệt và báo “Thang có 2 đến 5 mức” (Prototype). |
| VAL-003 | Brand đã có thang chấm. | Hệ thống chặn gửi duyệt và báo Brand đã có thang chấm. |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-115: UI-US-002 - Thêm, sửa, xóa thang chấm và duyệt | https://bba-sms-crm.lovable.app/learning/setup?tab=scales |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Brand | Chọn | Có | — | FR-003;VAL-001;VAL-003 | Brand áp dụng thang chấm. |
| Tên thang | Nhập | Có | — | FR-003 | Ví dụ 3-point developmental scale. |
| Mức: tên, ký hiệu, thứ tự | Nhập và sắp xếp | Tên: Có | — | FR-003;FR-004;BR-003;VAL-001;VAL-002 | Thêm từ 2 đến 5 mức và chọn thứ tự hiển thị. |
| Gửi duyệt / Duyệt / Từ chối | Thao tác | — | — | FR-005;BR-004;BR-005 | Nhập lý do khi chọn Từ chối. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-002 | Hệ thống lưu loại thao tác (thêm, sửa hoặc xóa), dữ liệu đề xuất, người gửi, thời điểm gửi, trạng thái yêu cầu (Chờ duyệt, Đã duyệt hoặc Từ chối), người duyệt và lý do từ chối (Scope BA). |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-004 | Brand Bright Path chưa có thang chấm | HQ thêm thang cho Bright Path với ba mức Beginning, Developing, Proficient rồi chọn Gửi duyệt. | Hệ thống tạo yêu cầu ở trạng thái Chờ duyệt. Bright Path chưa có thang ở trạng thái Đang áp dụng. | FR-003;FR-005;BR-004;DATA-002 |
| AC-005 | Yêu cầu ở AC-004 đang ở trạng thái Chờ duyệt. | Người duyệt chọn Duyệt. | Thang chấm của Bright Path chuyển sang trạng thái Đang áp dụng. | FR-005;BR-004 |
| AC-006 | HQ đổi tên mức 3 của Agape từ Proficient sang Achieved và gửi duyệt | người duyệt từ chối, ghi lý do | Agape vẫn dùng mức Proficient. Yêu cầu chuyển sang trạng thái Từ chối và hiển thị lý do. | FR-004;FR-005;BR-005 |
| AC-007 | — | HQ tạo thang có 6 mức | Hệ thống chặn gửi duyệt và báo “Thang có 2 đến 5 mức”. | BR-003;VAL-002 |
| AC-008 | — | HQ để trống tên mức 2 và gửi duyệt | Hệ thống chặn gửi duyệt và báo tên mức là trường bắt buộc. | VAL-001 |
| AC-009 | Small Wonder đã có thang chấm | HQ thêm thang thứ hai cho Small Wonder | Hệ thống chặn gửi duyệt và báo Small Wonder đã có thang chấm. | VAL-003 |

#### Dependencies (Phụ thuộc)

US-001; báo cáo tiến bộ (SRS LRN 5.1).

### 6.3 BBA-115: US-003 - Lịch sử thang chấm

#### User Story

Là HQ Curriculum, tôi muốn xem lịch sử thao tác để biết ai đã thay đổi thang chấm, ai đã duyệt và các thao tác diễn ra khi nào.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-006 | Hệ thống lưu và hiển thị lịch sử thêm, sửa, xóa, gửi duyệt, duyệt và từ chối thang chấm. Mỗi dòng hiển thị thao tác, người thực hiện và thời điểm (Scope BA). |

#### Functional Flow - Main (Luồng chính)

1. HQ Curriculum mở lịch sử của thang chấm cần xem (FR-006).
2. Hệ thống hiển thị các thao tác theo thứ tự mới nhất trước (FR-006, BR-006).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-006 | Hệ thống ghi lại mỗi thao tác thêm, sửa, xóa, gửi duyệt, duyệt hoặc từ chối, kèm người thực hiện và thời điểm (Scope BA). |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-115: UI-US-003 - Lịch sử thang chấm | https://bba-sms-crm.lovable.app/learning/setup?tab=scales |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Lịch sử thao tác | Danh sách | — | Mới nhất trước | FR-006;BR-006 | Thao tác, người thực hiện, thời điểm. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-003 | Lịch sử lưu thang chấm, thao tác, người thực hiện và thời điểm (Scope BA). |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-010 | Priya gửi yêu cầu lúc 10:00 và Minh duyệt yêu cầu lúc 11:00 ngày 02/12/2026. | HQ mở lịch sử của thang chấm. | Lịch sử hiển thị Duyệt, Minh, 11:00 trước Gửi duyệt, Priya, 10:00. | FR-006;BR-006;DATA-003 |

#### Dependencies (Phụ thuộc)

US-002.

## 7. Phụ lục

### Phụ lục A. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRS này |
|---|---|
| Thang chấm (rating scale) | Tập hợp các mức dùng để chấm mục tiêu (objective) theo Brand (SRS LRN 2.1). |
| Chờ duyệt | Yêu cầu đã gửi và chưa có hiệu lực (Scope BA). |

### Phụ lục B. Nguồn tham chiếu

| Tên viết tắt | Tài liệu | Ghi chú |
|---|---|---|
| SRS LRN | BBA-SMS-SRS-Learning v0.1 (14/10/2026): 1.1, 2.1 Learning setup (Create rating scale, Edit rating scale), BR-LRN-001 | Nguồn chính. |
| Scope BA | Scope BBA-115 do BA chốt ngày 02/12/2026 | Quản lý thang chấm theo Brand. Duyệt và ghi lịch sử khi thêm, sửa hoặc xóa. |
| Plane | Mô tả task BBA-115 trên Plane | Rating scales per brand. |
| Prototype | Learning › Setup › Rating scales: https://bba-sms-crm.lovable.app/learning/setup?tab=scales (xem ngày 02/12/2026) | Thang chấm theo Brand có 2 đến 5 mức. Mỗi mức có tên và ký hiệu tùy chọn. |
