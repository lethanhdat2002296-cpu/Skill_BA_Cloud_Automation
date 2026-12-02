# Functional Requirements Specification — Rating Scales – CRUD

**Dự án:** Busy Bees Asia SMS · **Module:** SMS — Learning › Learning setup · **Tính năng:** BBA-115 Rating scales – CRUD (+ show unrated to parents per brand)  
**Mã tài liệu:** FRS-3.4.4.03_Rating_Scales · **Sprint:** 5 · **Phiên bản:** 0.2 · **Trạng thái:** BẢN NHÁP CHỜ XÁC NHẬN · **Ngày:** 02/12/2026  
**Người soạn:** Business Analysis · **Người review:** HaiNguyen · **Người duyệt:** BBA

## 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 01/12/2026 | Business Analysis | Khởi tạo |  |
| 0.2 | 02/12/2026 | Business Analysis | Viết lại theo scope BA chốt: danh sách thang chấm; thêm, sửa, xóa theo Brand, Centre, Class qua bước duyệt; lưu log. |  |

**Mức sẵn sàng:** Đã đặc tả User Story, FR, quy tắc, kiểm tra, dữ liệu, tiêu chí nghiệm thu.

## 2. Mục đích và bối cảnh

Tài liệu đặc tả việc quản lý thang chấm (rating scale) trên SMS: HQ Admin, HQ Curriculum xem danh sách thang chấm; thêm, sửa, xóa thang chấm theo Brand, Centre, Class; mọi thay đổi chỉ có hiệu lực sau khi được duyệt; hệ thống lưu log (Scope BA; SRS LRN 2.1; Plane BBA-115).

## 3. Phạm vi và ranh giới phase

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Danh sách thang chấm; thêm, sửa, xóa thang chấm theo Brand, Centre, Class: tên, các mức (tên, ký hiệu, thứ tự); thiết lập hiển thị objective chưa chấm cho phụ huynh theo brand; duyệt hoặc từ chối thay đổi; log. | Chấm objective và PDF báo cáo cho phụ huynh (SRS LRN 5.1); checklist template (BBA-114); portfolio layout (BBA-116); cấu hình người duyệt (BBA-49). |

## 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| HQ Admin, HQ Curriculum | Theo brand. | Thêm, sửa, xóa thang chấm; gửi duyệt (Scope BA; SRS LRN BR-LRN-001). |
| Người duyệt | Theo brand. | Duyệt hoặc từ chối thay đổi thang chấm; người duyệt theo ma trận phê duyệt theo brand (BBA-49). |
| Centre Director, giáo viên | Centre, lớp của mình. | Dùng thang chấm khi chấm báo cáo; không sửa được (SRS LRN BR-LRN-001). |

## 5. Tổng quan tính năng và phân rã chức năng

| Module | Tính năng | Mô tả | User Story |
|---|---|---|---|
| Learning setup | Danh sách thang chấm | Thang chấm theo Brand, Centre, Class; trạng thái; hiển thị cho phụ huynh. | BBA-115: US-001 |
| Learning setup | Thêm, sửa, xóa và duyệt | Mọi thay đổi gửi duyệt; có hiệu lực sau khi duyệt. | BBA-115: US-002 |
| Learning setup | Log | Thao tác, người thực hiện, thời điểm. | BBA-115: US-003 |

## 6. Yêu cầu chức năng theo User Story

### 6.1 BBA-115: US-001 - Danh sách thang chấm

#### User Story

Là HQ Curriculum, tôi muốn xem danh sách thang chấm theo Brand, Centre, Class, để biết mỗi nơi đang dùng thang nào và thay đổi nào đang chờ duyệt.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Hệ thống phải hiển thị danh sách thang chấm: Brand, Centre, Class, tên thang, số mức, tên và ký hiệu từng mức, trạng thái (Scope BA; Prototype). |
| FR-002 | Hệ thống phải cho lọc danh sách theo Brand, Centre, Class, trạng thái (Scope BA). |
| FR-003 | Hệ thống phải hiển thị thiết lập hiển thị cho phụ huynh của từng brand: lý do bỏ qua và hiện hay ẩn objective chưa chấm (SRS LRN 2.1; Prototype). |

#### Functional Flow - Main (Luồng chính)

1. HQ Curriculum mở Learning › Setup › Rating scales (FR-001; BR-001).
2. HQ Curriculum lọc theo Brand, Centre, Class hoặc trạng thái (FR-002).
3. Hệ thống hiển thị các thang chấm và thiết lập hiển thị cho phụ huynh của brand (FR-001; FR-003; BR-002).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-001 | Thang chấm do HQ Admin, HQ Curriculum thiết lập; Centre và giáo viên không sửa được (SRS LRN BR-LRN-001). |
| BR-002 | Thang chấm có phạm vi Brand (bắt buộc), Centre và Class (tùy chọn) (Scope BA). Khi chấm, hệ thống dùng thang của phạm vi cụ thể nhất: Class, rồi Centre, rồi Brand, theo nguyên tắc kế thừa thiết lập (SRS ADM BR-ADM-036). |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-115: UI-US-001 - Danh sách thang chấm | https://bba-sms-crm.lovable.app/learning/setup?tab=scales |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Brand / Centre / Class / Trạng thái | Bộ lọc | Không | Tất cả | FR-002 | Lọc danh sách. |
| Thẻ thang chấm | Danh sách | — | — | FR-001;BR-002 | Phạm vi, tên thang, các mức (tên, ký hiệu), trạng thái. |
| What a parent sees | Hiển thị | — | — | FR-003 | Theo brand. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-001 | Lưu thang chấm: Brand, Centre, Class, tên thang, các mức (thứ tự, tên, ký hiệu), trạng thái (Scope BA; SRS LRN 2.1; Prototype). |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-001 | Small Wonder có thang cấp Brand: Beginning, Developing, Proficient | HQ lọc Brand Small Wonder | hiện thang 3 mức với tên, ký hiệu, trạng thái Đang áp dụng | FR-001;FR-002;DATA-001 |
| AC-002 | Small Wonder có thang cấp Brand và thang riêng cho lớp Sunbeams | giáo viên lớp Sunbeams chấm báo cáo | dùng thang của lớp Sunbeams | BR-002 |
| AC-003 | Centre Director mở Rating scales | CD tìm thao tác thêm, sửa, xóa | không có thao tác này | BR-001 |

#### Dependencies (Phụ thuộc)

Brand, Centre, lớp (SMS).

### 6.2 BBA-115: US-002 - Thêm, sửa, xóa thang chấm và duyệt

#### User Story

Là HQ Curriculum, tôi muốn thêm, sửa, xóa thang chấm theo Brand, Centre, Class và gửi duyệt, để thang chấm chỉ thay đổi khi đã được duyệt.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-004 | Hệ thống phải cho thêm thang chấm: chọn Brand, Centre (tùy chọn), Class (tùy chọn); đặt tên thang; dạng sao hoặc mức; 2 đến 5 mức, mỗi mức có tên và ký hiệu (tùy chọn); sắp thứ tự các mức (Scope BA; SRS LRN 2.1; Prototype). |
| FR-005 | Hệ thống phải cho sửa tên, ký hiệu, thứ tự các mức và xóa thang chấm (SRS LRN 2.1; Scope BA). |
| FR-006 | Hệ thống phải cho thiết lập theo brand: hiện hoặc ẩn objective chưa chấm trong PDF cho phụ huynh, hiển thị là “Not rated” (SRS LRN 2.1; Plane BBA-115; Prototype). |
| FR-007 | Mỗi lần thêm, sửa, xóa ở FR-004 đến FR-006 tạo một yêu cầu ở trạng thái Chờ duyệt; người duyệt duyệt thì thay đổi có hiệu lực, từ chối thì không (Scope BA). |

#### Functional Flow - Main (Luồng chính)

1. HQ Curriculum chọn thêm thang chấm, chọn Brand, Centre, Class (FR-004; BR-002).
2. HQ Curriculum đặt tên thang, các mức, ký hiệu, thứ tự và gửi duyệt (FR-004; BR-003; VAL-001).
3. Hệ thống tạo yêu cầu Chờ duyệt (FR-007; BR-004).
4. Người duyệt duyệt yêu cầu (FR-007).
5. Thang chấm có hiệu lực, trạng thái Đang áp dụng (FR-007; BR-004).

#### Functional Flow - Alternative (Luồng thay thế)

1. HQ Curriculum sửa hoặc xóa thang chấm, hoặc đổi thiết lập hiển thị cho phụ huynh của brand, rồi gửi duyệt (FR-005; FR-006; FR-007).
2. Người duyệt từ chối và ghi lý do: thay đổi không có hiệu lực, thang đang áp dụng giữ nguyên (FR-007; BR-005).

#### Functional Flow - Exception (Luồng ngoại lệ)

1. Thiếu Brand, tên mức, hoặc số mức ngoài 2 đến 5: không gửi duyệt, báo lỗi (VAL-001; VAL-002).
2. Phạm vi đã có thang chấm: không thêm thang thứ hai (VAL-003).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-003 | Mỗi thang có 2 đến 5 mức; mỗi mức có tên, ký hiệu tùy chọn; mức chưa có ký hiệu thì bản in hiện tên mức (Prototype; SRS LRN 2.1). |
| BR-004 | Mọi thêm, sửa, xóa thang chấm và thiết lập hiển thị phải được duyệt mới có hiệu lực; trong khi chờ duyệt, thang đang áp dụng giữ nguyên (Scope BA). Người duyệt theo ma trận phê duyệt theo brand (BBA-49). |
| BR-005 | Từ chối phải ghi lý do (Scope BA). |
| BR-006 | Hiện hay ẩn objective chưa chấm trong PDF cho phụ huynh là thiết lập theo brand. Objective bỏ qua phải có lý do: Not taught yet hoặc Taught but not achieved (SRS LRN 2.1; Prototype). |

#### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | Thiếu Brand hoặc tên mức. | Không gửi duyệt, báo trường bắt buộc. |
| VAL-002 | Số mức nhỏ hơn 2 hoặc lớn hơn 5. | Không gửi duyệt, báo “Thang có 2 đến 5 mức” (Prototype). |
| VAL-003 | Brand, Centre, Class đã có thang chấm. | Không gửi duyệt, báo phạm vi đã có thang. |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-115: UI-US-002 - Thêm, sửa, xóa thang chấm và duyệt | https://bba-sms-crm.lovable.app/learning/setup?tab=scales |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Brand | Chọn | Có | — | FR-004;VAL-001;VAL-003 | Brand của thang. |
| Centre | Chọn | Không | Trống = cả brand | FR-004;BR-002;VAL-003 | Centre của brand. |
| Class | Chọn | Không | Trống = cả Centre | FR-004;BR-002;VAL-003 | Lớp của Centre đã chọn. |
| Tên thang | Nhập | Có | — | FR-004 | Ví dụ 3-point developmental scale. |
| Mức: tên, ký hiệu, thứ tự | Nhập + thao tác | Tên: Có | — | FR-004;FR-005;BR-003;VAL-001;VAL-002 | 2 đến 5 mức. |
| Show goals with no rating yet to parents as “Not rated” | Bật / tắt | — | — | FR-006;BR-006 | Theo brand. |
| Gửi duyệt / Duyệt / Từ chối | Thao tác | — | — | FR-007;BR-004;BR-005 | Từ chối cần lý do. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-002 | Lưu yêu cầu thay đổi: loại (thêm, sửa, xóa), dữ liệu đề xuất, người gửi, thời điểm gửi, trạng thái (Chờ duyệt, Đã duyệt, Từ chối), người duyệt, lý do từ chối (Scope BA). |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-004 | — | HQ thêm thang cho lớp Sunbeams của Small Wonder Tampines: Beginning, Developing, Proficient, rồi gửi duyệt | có yêu cầu Chờ duyệt; lớp Sunbeams vẫn dùng thang cấp Brand | FR-004;FR-007;BR-004;DATA-002 |
| AC-005 | Yêu cầu ở AC-004 Chờ duyệt | người duyệt duyệt | thang của lớp Sunbeams Đang áp dụng | FR-007;BR-004 |
| AC-006 | HQ đổi tên mức 3 của Agape từ Proficient sang Achieved và gửi duyệt | người duyệt từ chối, ghi lý do | Agape vẫn dùng Proficient; yêu cầu Từ chối kèm lý do | FR-005;FR-007;BR-005 |
| AC-007 | Small Wonder đang ẩn objective chưa chấm | HQ bật Show goals with no rating yet to parents, gửi duyệt, người duyệt duyệt | PDF cho phụ huynh của Small Wonder hiện objective chưa chấm là “Not rated” | FR-003;FR-006;BR-006 |
| AC-008 | — | HQ tạo thang có 6 mức | không gửi duyệt, báo “Thang có 2 đến 5 mức” | BR-003;VAL-002 |
| AC-009 | — | HQ để trống tên mức 2 và gửi duyệt | không gửi duyệt, báo trường bắt buộc | VAL-001 |
| AC-010 | Small Wonder đã có thang cấp Brand | HQ thêm thang cấp Brand thứ hai cho Small Wonder | không gửi duyệt, báo phạm vi đã có thang | VAL-003 |

#### Dependencies (Phụ thuộc)

US-001; ma trận phê duyệt theo brand (BBA-49); báo cáo tiến bộ và PDF cho phụ huynh (SRS LRN 5.1).

### 6.3 BBA-115: US-003 - Log thang chấm

#### User Story

Là HQ Curriculum, tôi muốn xem log của thang chấm, để biết ai đã thay đổi gì, ai duyệt và khi nào.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-008 | Hệ thống phải lưu và hiển thị log của thang chấm: thao tác (thêm, sửa, xóa, gửi duyệt, duyệt, từ chối), người thực hiện, thời điểm (Scope BA). |

#### Functional Flow - Main (Luồng chính)

1. HQ Curriculum mở log của một thang chấm (FR-008).
2. Hệ thống hiển thị các lần thao tác, mới nhất trước (FR-008; BR-007).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-007 | Mỗi lần thêm, sửa, xóa, gửi duyệt, duyệt, từ chối được ghi log với thao tác, người thực hiện, thời điểm (Scope BA). |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-115: UI-US-003 - Log thang chấm | https://bba-sms-crm.lovable.app/learning/setup?tab=scales |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Log | Danh sách | — | Mới nhất trước | FR-008;BR-007 | Thao tác, người thực hiện, thời điểm. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-003 | Lưu log: thang chấm, thao tác, người thực hiện, thời điểm (Scope BA). |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-011 | HQ Priya gửi duyệt lúc 10:00, người duyệt Minh duyệt lúc 11:00 ngày 02/12/2026 | HQ mở log của thang | có dòng Gửi duyệt, Priya, 10:00 và dòng Duyệt, Minh, 11:00 | FR-008;BR-007;DATA-003 |

#### Dependencies (Phụ thuộc)

US-002.

## 7. Phụ lục

### Phụ lục A. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRS này |
|---|---|
| Thang chấm (rating scale) | Các mức dùng để chấm objective (SRS LRN 2.1). |
| Phạm vi thang chấm | Brand, Centre, Class mà thang áp dụng (Scope BA). |
| Objective chưa chấm | Objective được bỏ qua kèm lý do (SRS LRN 2.1; Prototype). |
| Chờ duyệt | Thay đổi đã gửi, chưa có hiệu lực (Scope BA). |

### Phụ lục B. Nguồn tham chiếu

| Tên viết tắt | Tài liệu | Ghi chú |
|---|---|---|
| SRS LRN | BBA-SMS-SRS-Learning v0.1 (14/10/2026): 1.1, 2.1 Learning setup (Create rating scale, Edit rating scale, Set display of unrated objectives), BR-LRN-001 | Nguồn chính. |
| SRS ADM | BBA-SMS-SRS-Administration v0.1: BR-ADM-036 | Thiết lập kế thừa từ country → brand → cluster → centre; cấp dưới ghi đè được. |
| Scope BA | Scope BBA-115 do BA chốt ngày 02/12/2026 | Quản lý danh sách; thêm, sửa, xóa theo Brand, Centre, Class, mọi thay đổi phải duyệt; lưu log. |
| Plane | Mô tả task BBA-115 trên Plane | Rating scales per brand; setting whether goals with no rating are shown to parents (differs by brand). |
| Prototype | Learning › Setup › Rating scales: https://bba-sms-crm.lovable.app/learning/setup?tab=scales (xem ngày 02/12/2026) | Two to five levels per brand; tên mức, ký hiệu; What a parent sees. |
