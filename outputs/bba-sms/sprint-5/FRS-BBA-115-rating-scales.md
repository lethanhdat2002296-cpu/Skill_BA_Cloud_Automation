# Functional Requirements Specification — Rating Scales – CRUD

**Dự án:** Busy Bees Asia SMS · **Module:** SMS — Learning › Learning setup · **Tính năng:** BBA-115 Rating scales – CRUD (+ show unrated to parents per brand)  
**Mã tài liệu:** FRS-3.4.4.03_Rating_Scales · **Sprint:** 5 · **Phiên bản:** 0.2 · **Trạng thái:** BẢN NHÁP CHỜ XÁC NHẬN · **Ngày:** 08/12/2026  
**Người soạn:** Business Analysis · **Người review:** HaiNguyen · **Người duyệt:** BBA

## 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 01/12/2026 | Business Analysis | Khởi tạo |  |

**Mức sẵn sàng:** Bản nháp đã có User Story, yêu cầu chức năng, quy tắc nghiệp vụ, quy tắc kiểm tra, yêu cầu dữ liệu và tiêu chí nghiệm thu.

## 2. Mục đích và bối cảnh

Trên SMS, HQ Admin và HQ Curriculum quản lý thang chấm theo Brand. Màn Rating scales liệt kê các Brand có sẵn trên SMS. Bấm vào một Brand thì mở màn chi tiết của Brand đó, nơi HQ thêm hoặc sửa thang chấm của Brand. Mỗi Brand có một thang chấm. Thay đổi có hiệu lực ngay, không qua bước duyệt. Hệ thống ghi lại lịch sử thao tác.

## 3. Phạm vi và ranh giới phase

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Danh sách Brand có sẵn. Màn chi tiết Brand: thêm thang chấm cho Brand chưa có thang, sửa thang chấm. Mỗi mức có tên, ký hiệu in tùy chọn, số lượng ký hiệu và thứ tự hiển thị. Xem lịch sử. | Thêm, sửa, xóa Brand (quản lý ở Administration › Organisation). Cấu hình hiển thị hoặc ẩn mục tiêu chưa chấm cho phụ huynh. Chấm mục tiêu (objective) và tạo báo cáo PDF cho phụ huynh. Checklist Template và Portfolio Layout. Quy trình duyệt khi thêm, sửa thang chấm. |

## 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| HQ Admin, HQ Curriculum | Trong phạm vi Brand được phân quyền. | Thêm, sửa thang chấm của Brand. |
| Centre Director, giáo viên | Trong phạm vi Centre hoặc lớp phụ trách. | Sử dụng thang chấm khi chấm báo cáo. Quyền chỉnh sửa thuộc HQ Admin và HQ Curriculum. |

## 5. Tổng quan tính năng và phân rã chức năng

| Module | Tính năng | Mô tả | User Story |
|---|---|---|---|
| Learning setup | Danh sách Brand | Liệt kê Brand có sẵn và cho biết Brand đã có thang chấm chưa; mở chi tiết Brand. | BBA-115: US-001 |
| Learning setup | Thang chấm của Brand | Trong chi tiết Brand: thêm thang chấm khi Brand chưa có, sửa thang chấm. | BBA-115: US-002 |
| Learning setup | Lịch sử thao tác | Thao tác, người thực hiện, thời điểm. | BBA-115: US-003 |

## 6. Yêu cầu chức năng theo User Story

### 6.1 BBA-115: US-001 - Danh sách Brand

#### User Story

Là HQ Curriculum, tôi muốn xem các Brand và biết Brand nào đã có thang chấm, để mở chi tiết Brand và thiết lập thang chấm.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Hệ thống hiển thị danh sách Brand có sẵn trên SMS. Mỗi dòng có tên Brand và tên thang chấm của Brand, hoặc “Chưa có thang chấm”. |
| FR-002 | Khi HQ chọn một Brand, hệ thống mở màn chi tiết của Brand đó (US-002). |

#### Functional Flow - Main (Luồng chính)

1. HQ Curriculum mở Learning › Setup › Rating scales; hệ thống hiển thị danh sách Brand (FR-001; BR-001).
2. HQ Curriculum chọn một Brand để mở màn chi tiết (FR-002).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-001 | HQ Admin và HQ Curriculum có quyền thiết lập thang chấm. Centre Director và giáo viên chỉ sử dụng thang chấm khi chấm báo cáo. Danh sách Brand lấy từ Brand có sẵn trên SMS; màn này không thêm, sửa, xóa Brand. |
| BR-002 | Mỗi Brand có tối đa một thang chấm. Các lớp thuộc Brand sử dụng thang chấm của Brand đó; thang chấm không tách theo Centre, Level hay lớp. Brand mới chưa có thang chấm thì không bắt buộc tạo ngay. |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-115: UI-US-001 - Danh sách Brand | https://bba-sms-crm.lovable.app/learning/setup?tab=scales |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Danh sách Brand | Danh sách | — | — | FR-001;FR-002;BR-001 | Tên Brand; tên thang chấm hoặc “Chưa có thang chấm”. Bấm vào Brand để mở chi tiết. |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-001 | Small Wonder có thang 3-point developmental scale; Bright Path chưa có thang | HQ mở Rating scales | Dòng Small Wonder hiển thị 3-point developmental scale; dòng Bright Path hiển thị “Chưa có thang chấm” | FR-001;BR-002 |
| AC-002 | — | HQ chọn dòng Small Wonder | Hệ thống mở màn chi tiết của Small Wonder | FR-002 |
| AC-003 | HQ mở Rating scales | HQ tìm thao tác thêm, sửa, xóa Brand | Màn hình không có thao tác này | BR-001 |
| AC-004 | Small Wonder có thang Beginning, Developing, Proficient | giáo viên lớp Sunbeams của Small Wonder Tampines chấm báo cáo | Giáo viên sử dụng thang chấm của Small Wonder. | BR-002 |
| AC-005 | Centre Director mở Rating scales | CD tìm thao tác thêm, sửa thang chấm | Màn hình không hiển thị thao tác thêm hoặc sửa. | BR-001 |

#### Dependencies (Phụ thuộc)

Brand trên SMS (Administration › Organisation); US-002.

### 6.2 BBA-115: US-002 - Thang chấm của Brand

#### User Story

Là HQ Curriculum, tôi muốn thêm hoặc sửa thang chấm trong màn chi tiết của Brand, để mọi lớp của Brand chấm theo cùng một thang.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-003 | Màn chi tiết Brand hiển thị thang chấm của Brand: tên thang, số mức, tên và ký hiệu của từng mức. Brand chưa có thang thì hiển thị “Chưa có thang chấm” và thao tác Thêm thang chấm. |
| FR-004 | Để thêm thang chấm cho Brand chưa có thang, HQ nhập tên thang, thêm các mức và sắp thứ tự. Mỗi mức có tên mức (bắt buộc), ký hiệu in (tùy chọn, ví dụ ✿) và số lượng ký hiệu (ví dụ 2 cho ✿✿). Mức có ký hiệu thì bản in hiển thị dạng ký hiệu; mức để trống ký hiệu thì bản in hiển thị dạng chữ (tên mức). |
| FR-005 | HQ có thể đổi tên thang, tên, ký hiệu, số lượng ký hiệu hoặc thứ tự của các mức. HQ có thể thêm hoặc bỏ mức. Thay đổi có hiệu lực ngay khi lưu, không qua bước duyệt. |

#### Functional Flow - Main (Luồng chính)

1. HQ Curriculum mở chi tiết Brand chưa có thang và chọn Thêm thang chấm (FR-003; FR-004).
2. HQ Curriculum nhập tên thang, thêm và sắp xếp các mức rồi chọn Lưu (FR-004; BR-003; VAL-001).
3. Hệ thống lưu thang chấm; thang có hiệu lực ngay (FR-005).

#### Functional Flow - Alternative (Luồng thay thế)

1. Brand đã có thang: HQ Curriculum chọn Sửa, thay đổi rồi Lưu; thay đổi có hiệu lực ngay (FR-005).

#### Functional Flow - Exception (Luồng ngoại lệ)

1. Thiếu tên thang, chưa có mức nào hoặc thiếu tên mức: không lưu (VAL-001).
2. Brand đã có thang: không thêm thang thứ hai (BR-002; VAL-002).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-003 | Mỗi thang có ít nhất một mức; không giới hạn số mức tối đa. Tên mức là bắt buộc và ký hiệu là tùy chọn. Nếu một mức chưa có ký hiệu, bản in hiển thị tên mức đó. |
| BR-004 | Thang chấm của Brand không xóa được; muốn thay đổi thì HQ sửa thang. Brand đã có thang thì luôn còn thang để các lớp chấm. |

#### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | Lưu thang thiếu tên thang, chưa có mức nào, hoặc có mức thiếu tên. | Không lưu; đánh dấu trường bắt buộc còn thiếu. |
| VAL-002 | Thêm thang cho Brand đã có thang chấm. | Không tạo; báo “Brand đã có thang chấm. Sửa thang hiện có.” |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-115: UI-US-002 - Chi tiết Brand: thang chấm | https://bba-sms-crm.lovable.app/learning/setup?tab=scales |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Thang chấm | Hiển thị | — | “Chưa có thang chấm” nếu Brand chưa có | FR-003 | Tên thang, số mức, tên và ký hiệu từng mức; thao tác Sửa. |
| Thêm thang chấm | Thao tác | — | Chỉ hiện khi Brand chưa có thang | FR-004;BR-002;VAL-002 | Mở biểu mẫu thêm thang. |
| Tên thang | Nhập | Có | — | FR-004;VAL-001 | Ví dụ 3-point developmental scale. |
| Mức: tên, ký hiệu, số lượng ký hiệu, thứ tự | Nhập và sắp xếp | Tên: Có | Số lượng ký hiệu: 1 | FR-004;FR-005;BR-003;VAL-001 | Thêm mức (Add point), bỏ mức, sắp thứ tự hiển thị. Để trống ký hiệu thì bản in hiển thị tên mức. |
| Lưu | Thao tác | — | — | FR-005 | Có hiệu lực ngay. Không có thao tác xóa thang (BR-004). |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-001 | Hệ thống lưu thang chấm: Brand, tên thang; mỗi mức có thứ tự, tên, ký hiệu và số lượng ký hiệu. |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-006 | Bright Path chưa có thang chấm | HQ mở chi tiết Bright Path, thêm thang với ba mức Beginning, Developing, Proficient rồi Lưu | Thang hiển thị trong chi tiết Bright Path và có hiệu lực ngay | FR-003;FR-004;FR-005;DATA-001 |
| AC-007 | Agape có mức Beginning ký hiệu ✿, số lượng 1; Developing ✿, số lượng 2 | HQ xem thang của Agape | Beginning hiển thị ✿, Developing hiển thị ✿✿ | FR-003;FR-004 |
| AC-008 | Small Wonder có thang 3 mức chưa đặt ký hiệu | In báo cáo | Bản in hiển thị tên mức Beginning, Developing, Proficient | FR-004;BR-003 |
| AC-009 | Agape có thang dùng mức Proficient | HQ đổi tên mức 3 thành Achieved, thêm mức 4 Exceeding và Lưu | Thang có 4 mức, hiển thị Achieved và Exceeding ngay, không qua bước duyệt | FR-005;BR-003 |
| AC-010 | — | HQ để trống tên mức 2 và Lưu | Không lưu; báo tên mức là trường bắt buộc | VAL-001 |
| AC-011 | Small Wonder đã có thang chấm | HQ mở chi tiết Small Wonder | Không có thao tác Thêm thang chấm và không có thao tác xóa thang; chỉ có Sửa | BR-002;BR-004;VAL-002 |

#### Dependencies (Phụ thuộc)

US-001; báo cáo tiến bộ.

### 6.3 BBA-115: US-003 - Lịch sử thang chấm

#### User Story

Là HQ Curriculum, tôi muốn xem lịch sử thao tác để biết ai đã thay đổi thang chấm và các thao tác diễn ra khi nào.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-006 | Hệ thống lưu và hiển thị lịch sử thêm, sửa thang chấm. Mỗi dòng hiển thị thao tác, người thực hiện và thời điểm. |

#### Functional Flow - Main (Luồng chính)

1. HQ Curriculum mở lịch sử trong chi tiết Brand (FR-006).
2. Hệ thống hiển thị các thao tác theo thứ tự mới nhất trước (FR-006; BR-005).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-005 | Hệ thống ghi lại mỗi thao tác thêm, sửa thang chấm, kèm người thực hiện và thời điểm. |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-115: UI-US-003 - Lịch sử thang chấm | https://bba-sms-crm.lovable.app/learning/setup?tab=scales |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Lịch sử thao tác | Danh sách | — | Mới nhất trước | FR-006;BR-005 | Thao tác, người thực hiện, thời điểm. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-002 | Lịch sử lưu thang chấm, thao tác, người thực hiện và thời điểm. |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-012 | Priya thêm thang lúc 10:00 và Minh sửa thang lúc 11:00 ngày 02/12/2026 | HQ mở lịch sử trong chi tiết Brand. | Lịch sử hiển thị Sửa, Minh, 11:00 trước Thêm, Priya, 10:00. | FR-006;BR-005;DATA-002 |

#### Dependencies (Phụ thuộc)

US-002.

## 7. Phụ lục

### Phụ lục A. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRS này |
|---|---|
| Thang chấm (rating scale) | Tập hợp các mức dùng để chấm mục tiêu (objective) theo Brand. |
| Chi tiết Brand | Màn mở ra khi chọn một Brand trên màn Rating scales, nơi thêm hoặc sửa thang chấm của Brand đó. |
