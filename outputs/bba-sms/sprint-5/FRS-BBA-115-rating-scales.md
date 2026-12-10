# Functional Requirements Specification — Rating Scales – CRUD

**Dự án:** Busy Bees Asia SMS · **Module:** SMS — Learning › Learning setup · **Tính năng:** BBA-115 Rating scales – CRUD (+ show unrated to parents per brand)  
**Mã tài liệu:** FRS-3.4.4.03_Rating_Scales · **Sprint:** 5 · **Phiên bản:** 0.1 · **Trạng thái:** BẢN NHÁP CHỜ XÁC NHẬN · **Ngày:** 09/12/2026  
**Người soạn:** Business Analysis · **Người review:** HaiNguyen · **Người duyệt:** BBA

## 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 01/12/2026 | Business Analysis | Khởi tạo |  |

**Mức sẵn sàng:** Bản nháp đã có User Story, yêu cầu chức năng, quy tắc nghiệp vụ, quy tắc kiểm tra, yêu cầu dữ liệu và tiêu chí nghiệm thu.

## 2. Mục đích và bối cảnh

HQ Admin và HQ Curriculum quản lý danh sách thang chấm theo Brand và Centre trên màn Rating scales. Khi thêm mới, HQ chọn Brand, chọn Centre hoặc để trống để áp dụng cho toàn bộ Centre của Brand, và nhập thông tin thang chấm gồm tên thang và các mức. Chọn một thang để mở màn chi tiết, nơi HQ sửa tên thang, thêm, sửa, xóa các mức và xem lịch sử. HQ đặt chữ phụ huynh thấy cho các lựa chọn Bỏ qua và chọn có hiện mục tiêu chưa đánh giá trên báo cáo. Cấu hình có hiệu lực khi lưu thành công, không qua bước duyệt, và hệ thống ghi lại lịch sử thao tác.

## 3. Phạm vi triển khai

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Danh sách thang chấm theo Brand, Centre và bộ lọc. Thêm thang chấm cho Brand và Centre. Chi tiết thang chấm: sửa tên thang; thêm, sửa, xóa, sắp xếp mức chấm; chữ hiển thị trên báo cáo phụ huynh của từng mức; đánh dấu mức dùng làm skip option; xem lịch sử. Chọn skip option từ các mức đã đánh dấu và cấu hình hiển thị mục tiêu chưa đánh giá. Mỗi mức chấm có tên, thứ tự hiển thị và có thể có ký hiệu in kèm số lần lặp. | Thêm, sửa, xóa Brand và Centre (quản lý ở Administration › Organisation). Chấm mục tiêu, tạo báo cáo PDF cho phụ huynh, Checklist Template, Portfolio Layout và luồng duyệt khi thêm hoặc sửa thang chấm. |

## 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| HQ Admin, HQ Curriculum | Trong phạm vi Brand được phân quyền. | Thêm thang chấm cho Brand và Centre; sửa thang chấm và các mức; thêm, sửa, xóa cấu hình nội dung phụ huynh thấy. |
| Centre Director, giáo viên | Trong phạm vi Centre hoặc lớp phụ trách. | Dùng thang chấm khi chấm báo cáo trong phạm vi Centre hoặc lớp phụ trách. Quyền chỉnh sửa thuộc HQ Admin và HQ Curriculum. |

## 5. Tổng quan tính năng và phân rã chức năng

| Module | Tính năng | Mô tả | User Story |
|---|---|---|---|
| Learning setup | Danh sách thang chấm theo Brand và Centre | Xem, lọc danh sách thang chấm theo Brand, Centre, tên thang; thêm thang chấm; mở chi tiết. | BBA-115: US-001 |
| Learning setup | Chi tiết thang chấm và lịch sử thao tác | Sửa tên thang; thêm, sửa, xóa, sắp xếp mức chấm; chữ hiển thị trên báo cáo của từng mức; đánh dấu mức dùng làm skip option; xem lịch sử. | BBA-115: US-002 |
| Learning setup | Cấu hình báo cáo phụ huynh | Chọn skip option từ các mức đã đánh dấu của thang và bật/tắt hiển thị “Chưa đánh giá”. | BBA-115: US-003 |

## 6. Yêu cầu chức năng theo User Story

### 6.1 BBA-115: US-001 - Danh sách thang chấm theo Brand và Centre

#### User Story

Là HQ Curriculum, tôi muốn xem và lọc danh sách thang chấm theo Brand và Centre và thêm thang chấm mới, để mỗi Centre có thang dùng khi chấm báo cáo.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Hệ thống hiển thị danh sách thang chấm theo Brand, Centre. |
| FR-002 | HQ lọc danh sách theo Brand, Centre và tên thang. |
| FR-003 | HQ thêm thang chấm: chọn Brand, chọn một Centre của Brand hoặc để trống, nhập tên thang chấm và các mức rồi lưu. |
| FR-004 | Khi HQ chọn Sửa trên một dòng, hệ thống mở chi tiết thang chấm đó (US-002). |

#### Functional Flow - Main (Luồng chính)

1. HQ mở Learning › Setup › Rating scales. Hệ thống hiển thị danh sách thang chấm (FR-001; BR-001).
2. HQ chọn Thêm thang chấm, chọn Brand, chọn Centre hoặc để trống, nhập tên thang, chọn Thêm mức cho từng mức và sắp xếp theo thứ tự hiển thị; nhập tên từng mức và ký hiệu in nếu cần (FR-003; BR-002; BR-003; BR-005; BR-006; BR-007; VAL-001; VAL-002).
3. HQ chọn Lưu. Thang chấm xuất hiện trong danh sách và có hiệu lực ngay (FR-001; FR-003).

#### Functional Flow - Alternative (Luồng thay thế)

1. HQ chọn Brand, Centre hoặc nhập tên thang ở bộ lọc; danh sách chỉ còn các thang khớp (FR-002).
2. HQ chọn Sửa trên một dòng để mở chi tiết thang chấm (FR-004).
3. HQ để trống Centre khi thêm: thang áp dụng cho toàn bộ Centre của Brand, cột Centre hiển thị “Tất cả” (FR-001; FR-003; BR-002).

#### Functional Flow - Exception (Luồng ngoại lệ)

1. Thiếu Brand, tên thang, chưa có mức nào hoặc có mức chưa nhập tên: hệ thống chặn lưu (VAL-001).
2. Centre đã chọn đã có thang chấm khác cùng Brand (kể cả thang áp dụng “Tất cả”): hệ thống chặn lưu (VAL-002).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-001 | HQ Admin và HQ Curriculum thiết lập thang chấm. Centre Director và giáo viên chỉ sử dụng thang chấm khi chấm báo cáo. |
| BR-002 | Phạm vi: thang chấm áp dụng cho một Brand và một Centre của Brand đó. Để trống Centre thì thang áp dụng cho tất cả Centre của Brand và hiển thị “Tất cả”. |
| BR-003 | Chống trùng: mỗi Centre chỉ có một thang chấm. Brand đã có thang “Tất cả” thì không thêm thang cho Centre nào của Brand đó; Brand đã có thang cho một Centre thì không thêm thang “Tất cả”. |
| BR-004 | Sử dụng: mọi lớp của Centre dùng thang chấm của Centre đó, ở mọi Level. Brand và Centre lấy từ dữ liệu có sẵn trên SMS. |
| BR-005 | Mức chấm: thang phải có ít nhất một mức, không giới hạn số mức tối đa. Tên mức là bắt buộc. |
| BR-006 | Chữ hiển thị: mặc định bằng tên mức; HQ sửa được. Để trống thì báo cáo dùng tên mức. |
| BR-007 | Ký hiệu in: không bắt buộc, số lần lặp mặc định là 1. Để trống ký hiệu thì bản in dùng chữ hiển thị của mức. |

#### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | Lưu thang chấm thiếu Brand, thiếu tên thang, chưa có mức nào hoặc có mức chưa nhập tên. | Hệ thống chặn lưu và đánh dấu nội dung cần bổ sung. |
| VAL-002 | Lưu thang chấm có Centre trùng với thang khác cùng Brand, hoặc để trống Centre khi Brand đã có thang cho Centre bất kỳ. | Hệ thống chặn lưu và báo “Đã có thang chấm cho Brand và Centre này.” |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-115: UI-US-001 - Danh sách thang chấm theo Brand và Centre | https://bba-sms-crm.lovable.app/learning/setup?tab=scales |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Bộ lọc Brand / Centre / Scale name | Chọn / Nhập | Không | Tất cả | FR-002 | Lọc danh sách. |
| Bảng thang chấm | Bảng | — | Sắp theo Brand | FR-001;BR-001 | Cột Brand, Centre, Scale name, Levels, Actions (Sửa). |
| Thêm thang chấm | Thao tác | — | — | FR-003;VAL-002 | Mở biểu mẫu thêm thang. |
| Brand | Chọn | Có | — | FR-003;BR-002;BR-004;VAL-001 | Brand trong phạm vi được phân quyền. |
| Centre | Chọn | Không | Trống = Tất cả Centre của Brand | FR-003;BR-002;BR-003;VAL-002 | Chỉ liệt kê Centre thuộc Brand đã chọn. |
| Tên thang | Nhập | Có | — | FR-003;VAL-001 | Ví dụ 3-point developmental scale. |
| Các mức chấm | Nhập và sắp xếp | Tên: Có | Số lần lặp ký hiệu mặc định là 1 | FR-003;BR-005;BR-006;BR-007;VAL-001 | Mỗi mức gồm Level name, Display text instead of Level name, Printed symbol, Repeat, Skip option. HQ thêm, bỏ hoặc đổi thứ tự các mức. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-001 | Lưu thang chấm: Brand, Centre áp dụng (hoặc Tất cả), tên thang, người tạo, thời điểm tạo. Với mỗi mức, lưu thứ tự hiển thị, tên mức, chữ hiển thị trên báo cáo, ký hiệu in, số lần lặp ký hiệu và đánh dấu skip option. |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-001 | Small Wonder có thang 3-point developmental scale cho Tampines; Agape có thang Agape developmental scale cho tất cả Centre | HQ mở Rating scales | Bảng có 2 dòng: Small Wonder · Tampines · 3-point developmental scale; Agape · Tất cả · Agape developmental scale | FR-001;DATA-001 |
| AC-002 | Như AC-001 | HQ lọc Centre = Tampines | Bảng chỉ còn dòng Small Wonder | FR-002 |
| AC-003 | Small Wonder Mountbatten chưa có thang | HQ thêm thang cho Small Wonder · Mountbatten với ba mức Beginning, Developing, Proficient rồi Lưu | Dòng Small Wonder · Mountbatten xuất hiện trong bảng; thang có hiệu lực ngay | FR-003;BR-005;DATA-001 |
| AC-004 | Small Wonder Tampines đã có thang chấm | HQ thêm thang khác cho Small Wonder · Tampines, hoặc thêm thang cho Small Wonder để trống Centre | Hệ thống chặn lưu và báo đã có thang chấm cho Brand và Centre này | BR-003;VAL-002 |
| AC-005 | Bright Path chưa có thang nào | HQ thêm thang cho Bright Path, để trống Centre | Thang áp dụng cho toàn bộ Centre của Bright Path; cột Centre hiển thị “Tất cả”; mọi lớp của các Centre này dùng thang ở mọi Level | FR-003;BR-002;BR-004 |
| AC-006 | — | HQ thêm thang, để trống tên mức 2 và Lưu | Hệ thống chặn lưu và báo tên mức là trường bắt buộc | VAL-001 |
| AC-007 | Agape có mức Beginning ký hiệu ✿, số lần lặp 1; Developing ✿, số lần lặp 2 | In báo cáo của trẻ thuộc Agape | Beginning in ✿, Developing in ✿✿ | BR-007 |
| AC-008 | Centre Director mở Rating scales | CD tìm thao tác Thêm thang chấm hoặc Sửa | Màn hình không hiển thị thao tác thêm hoặc sửa. | BR-001 |

#### Dependencies (Phụ thuộc)

Brand và Centre trên SMS (Administration › Organisation); US-002.

### 6.2 BBA-115: US-002 - Chi tiết thang chấm và lịch sử thao tác

#### User Story

Là HQ Curriculum, tôi muốn sửa thang chấm, thêm, sửa, xóa các mức tùy ý và biết ai đã thay đổi vào lúc nào.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-005 | Chi tiết thang chấm hiển thị Brand, Centre, tên thang và các mức. |
| FR-006 | HQ sửa tên thang; thêm, sửa, xóa mức; đánh dấu mức dùng làm skip option. Thay đổi có hiệu lực ngay khi lưu, không qua bước duyệt. |
| FR-007 | Hệ thống ghi lịch sử thao tác khi HQ thêm, xóa, sửa. Mỗi dòng hiển thị thao tác, người thực hiện và thời điểm. |

#### Functional Flow - Main (Luồng chính)

Điều kiện: HQ đã chọn một thang chấm trong danh sách (US-001). Màn chi tiết chỉ hiển thị và sửa thang đã chọn.

1. HQ chọn Sửa trên một dòng của danh sách; hệ thống mở chi tiết thang chấm (FR-004; FR-005).
2. HQ đổi tên thang; thêm, sửa, xóa mức, sửa chữ hiển thị hoặc sắp xếp lại rồi chọn Lưu (FR-006; BR-005; BR-006; BR-008; VAL-003).
3. Hệ thống lưu, áp dụng ngay và ghi lịch sử (FR-006; FR-007; BR-009).

#### Functional Flow - Alternative (Luồng thay thế)

1. Xem lịch sử: HQ mở tab History từ màn Rating scales để xem lịch sử chung, hoặc từ chi tiết thang chấm để xem lịch sử của thang đó. Hệ thống xếp thao tác mới nhất lên đầu (FR-007; BR-009).

#### Functional Flow - Exception (Luồng ngoại lệ)

1. Lưu khi thiếu tên thang, xóa hết mức hoặc có mức chưa nhập tên: hệ thống chặn lưu (VAL-003).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-008 | HQ thêm, sửa, xóa mức tùy ý, miễn thang còn ít nhất một mức (BR-005). Màn chi tiết không có thao tác xóa cả thang. |
| BR-009 | Mỗi thao tác thêm thang, sửa thang, sửa mức đều được ghi kèm người thực hiện và thời điểm. |
| BR-010 | Skip option: mức được đánh dấu Skip option thì có trong danh sách chọn skip option ở US-003. Mức không đánh dấu chỉ dùng như mức chấm thông thường. Mặc định không đánh dấu. |

#### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-003 | HQ chọn Lưu khi thiếu tên thang, không còn mức nào hoặc có mức chưa nhập tên. | Hệ thống chặn lưu và đánh dấu nội dung cần bổ sung. |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-115: UI-US-002 - Chi tiết thang chấm | https://bba-sms-crm.lovable.app/learning/setup?tab=scales |
| BBA-115: UI-US-002 - Lịch sử thao tác | https://bba-sms-crm.lovable.app/learning/setup?tab=scales |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Brand | Hiển thị | — | — | FR-005 | Không đổi được Brand của thang. |
| Tên thang | Nhập | Có | Tên hiện tại | FR-006;VAL-003 | Sửa được. |
| Các mức chấm | Nhập và sắp xếp | Tên: Có | Các mức hiện tại | FR-006;BR-008;VAL-003 | Thêm mức, sửa, xóa từng mức, đổi thứ tự. |
| Display text instead of Level name | Nhập | Không | Bằng tên mức | FR-006;BR-006 | Chữ hiển thị của mức trên báo cáo phụ huynh; để trống thì dùng tên mức. |
| Skip option | Ô tích | Không | Không tích | FR-006;BR-010 | Tích thì mức có trong danh sách chọn skip option ở US-003. |
| Lưu | Thao tác | — | — | FR-006 | Thang chấm có hiệu lực ngay sau khi lưu thành công. |
| Lịch sử thao tác | Danh sách | — | Mới nhất trước | FR-007;BR-009 | Thao tác, người thực hiện, thời điểm. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-002 | Lịch sử lưu thang chấm hoặc cấu hình báo cáo phụ huynh, thao tác, người thực hiện và thời điểm. |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-009 | Agape có thang dùng mức Proficient | HQ đổi tên mức 3 thành Achieved, thêm mức 4 Exceeding và Lưu | Thang hiển thị bốn mức, gồm Achieved và Exceeding. Thay đổi có hiệu lực ngay sau khi lưu. | FR-006;BR-008 |
| AC-010 | Small Wonder có 3 mức | HQ xóa mức Developing và Lưu | Thang còn 2 mức Beginning, Proficient | FR-006;BR-008 |
| AC-011 | Thang chỉ còn 1 mức | HQ xóa mức đó và Lưu | Hệ thống chặn lưu và báo thang cần ít nhất một mức | BR-005;VAL-003 |
| AC-012 | Small Wonder đã có thang chấm | HQ chọn Sửa trên dòng Small Wonder | Mở chi tiết thang của Small Wonder; không có thao tác xóa cả thang; Brand chỉ hiển thị, không đổi được | FR-004;FR-005;BR-008 |
| AC-013 | Mức Developing của Small Wonder chưa có chữ hiển thị | HQ nhập “Đang phát triển” vào Display text của mức Developing và Lưu | Báo cáo phụ huynh in “Đang phát triển” cho mục tiêu chấm Developing; xóa trống thì báo cáo in lại “Developing” | FR-006;BR-006 |
| AC-014 | Priya thêm thang lúc 10:00 và Minh sửa thang lúc 11:00 ngày 02/12/2026 | HQ mở lịch sử trên màn Rating scales. | Lịch sử lần lượt hiển thị Sửa thang (Minh, 11:00) và Thêm thang (Priya, 10:00). | FR-007;BR-009;DATA-002 |
| AC-015 | Thang Small Wonder · Tampines có các mức Beginning, Developing, Proficient | HQ thêm mức “Chưa dạy”, tích Skip option và Lưu | Mức “Chưa dạy” có trong danh sách chọn skip option ở US-003; Beginning, Developing, Proficient không có | FR-006;BR-010 |

#### Dependencies (Phụ thuộc)

US-001; báo cáo tiến bộ sử dụng cách hiển thị của từng mức đã cấu hình.

### 6.3 BBA-115: US-003 - Cấu hình hiển thị tiêu đề báo cáo phụ huynh

#### User Story

Là HQ Curriculum, tôi muốn thêm, sửa, xóa cấu hình tiêu đề báo cáo phụ huynh trong thang đo của Brand và Centre và chọn có hiện mục tiêu “chưa đánh giá” cho phụ huynh hay không.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-008 | Hệ thống cho phép thêm, xóa skip option của thang, chọn từ các mức đã đánh dấu Skip option (US-002). |
| FR-009 | Hệ thống cho phép bật hoặc tắt hiển thị trạng thái “Chưa đánh giá” trên báo cáo phụ huynh. |
| FR-010 | Mọi thao tác thêm, sửa, xóa cấu hình đều được ghi log. |

#### Functional Flow - Main (Luồng chính)

Điều kiện: HQ đang ở chi tiết của một thang chấm (US-002). Cấu hình chỉ áp dụng cho thang đó.

1. HQ mở cấu hình báo cáo phụ huynh của thang chấm (FR-008).
2. HQ thêm skip option: chọn từ các mức đã đánh dấu Skip option; bật hoặc tắt “Chưa đánh giá” rồi Lưu (FR-008; FR-009; BR-011; BR-012; BR-013).
3. Hệ thống lưu, áp dụng ngay và ghi log (FR-010; DATA-003).
4. Khi giáo viên chấm, mỗi skip option là một lựa chọn “Bỏ qua · <tên mức>”; chọn thì ô chấm hiện dòng “Phụ huynh thấy: …” và báo cáo gửi phụ huynh in chữ theo BR-012.

#### Functional Flow - Alternative (Luồng thay thế)

1. Muốn đổi chữ phụ huynh thấy, HQ sửa Display text của mức ở US-002; màn chấm và báo cáo dùng chữ mới (FR-006; BR-012).
2. HQ xóa một skip option khỏi thang rồi Lưu; màn chấm không còn lựa chọn đó (FR-008; FR-010; BR-011).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-011 | Không khai báo skip option: màn chấm chỉ có các mức của thang. Báo cáo phụ huynh không bị ảnh hưởng. |
| BR-012 | Có khai báo skip option: danh sách chọn chỉ có các mức đã đánh dấu Skip option của thang; mỗi mức chỉ thêm một lần. Mỗi skip option hiện trên màn chấm thành một lựa chọn “Bỏ qua · <tên mức>”. Báo cáo phụ huynh dùng Display text của mức (US-002); trống thì dùng tên mức. |
| BR-013 | Mục tiêu chưa đánh giá (giáo viên chưa chọn mức và chưa chọn Bỏ qua): bật thì báo cáo hiện mục tiêu đó với nhãn “Chưa đánh giá”; tắt thì ẩn. Mặc định tắt. |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-115: UI-US-003 - Cấu hình báo cáo phụ huynh | https://bba-sms-crm.lovable.app/learning/setup?tab=scales |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Skip option | Chọn | Có | — | FR-008;BR-012 | Chỉ liệt kê các mức đã đánh dấu Skip option; mức đã thêm không hiện lại. |
| Show “Not rated” to parents for objectives with no rating yet | Công tắc | — | Tắt | FR-009;BR-013 | Bật thì hiện “Chưa đánh giá”; tắt thì ẩn. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-003 | Lưu cấu hình báo cáo phụ huynh của thang: các skip option đã thêm, trạng thái “Chưa đánh giá”, người sửa, thời điểm sửa. |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-016 | Thang Small Wonder · Tampines chưa khai báo skip option | Giáo viên mở ô chấm một mục tiêu của Ethan | Ô chấm chỉ có Bắt đầu, Đang phát triển, Thành thạo; không có lựa chọn Bỏ qua | BR-011 |
| AC-017 | Như AC-016; mức “Chưa dạy” đã đánh dấu Skip option (AC-015) | HQ chọn skip option “Chưa dạy”, Lưu; giáo viên chọn Bỏ qua · Chưa dạy cho mục tiêu của Ethan | Ô chấm có thêm Bỏ qua · Chưa dạy; báo cáo của Ethan in “Chưa dạy”; danh sách chọn không còn “Chưa dạy”; log ghi người sửa và thời điểm | FR-008;FR-010;BR-012;DATA-003 |
| AC-018 | Như AC-017 | HQ nhập “Sẽ học sau” vào Display text của mức “Chưa dạy” ở US-002 và Lưu | Ô chấm hiện “Phụ huynh thấy: “Sẽ học sau””; báo cáo của Ethan in “Sẽ học sau” | FR-006;BR-012 |
| AC-019 | Bật “Chưa đánh giá”; Noah có 1 mục tiêu chưa đánh giá | Phụ huynh của Noah mở báo cáo | Mục tiêu đó hiện với nhãn “Chưa đánh giá” | FR-009;BR-013 |
| AC-020 | Như AC-019 nhưng tắt | Phụ huynh của Noah mở báo cáo | Mục tiêu chưa đánh giá không hiện | FR-009;BR-013 |

#### Dependencies (Phụ thuộc)

US-001; US-002; màn chấm (Bảng đánh giá); báo cáo gửi phụ huynh.

## 7. Phụ lục

### Phụ lục A. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRS này |
|---|---|
| Thang chấm (rating scale) | Danh sách các mức dùng để chấm mục tiêu (objective). Mỗi Centre của một Brand dùng tối đa một thang chấm. |
| Chi tiết thang chấm | Màn hình mở khi HQ chọn Sửa trên một dòng của danh sách Rating scales. Tại đây HQ sửa thang chấm, cấu hình báo cáo phụ huynh và xem lịch sử. |
| Mức chấm | Một lựa chọn trong thang chấm, ví dụ Beginning, Developing hoặc Proficient. |
| Chữ hiển thị (Display text) | Chữ của một mức chấm in trên báo cáo phụ huynh; mặc định bằng tên mức. |
| Mục tiêu bị bỏ qua | Mục tiêu giáo viên không chấm mức mà chọn một skip option, ví dụ Bỏ qua · Chưa dạy. |
| Mục tiêu chưa đánh giá | Mục tiêu giáo viên chưa chấm mức và chưa bỏ qua. |

### Phụ lục B. Điểm cần xác nhận

| # | Nội dung |
|---|---|
| 1 | HQ được xóa mức tùy ý và thay đổi áp dụng ngay. Tài liệu chưa mô tả cách hiển thị trên báo cáo đã chấm nếu mức từng được dùng bị đổi tên hoặc bị xóa. |
| 2 | Mức đã đánh dấu Skip option và đã được dùng khi chấm: cần xác nhận có cho bỏ đánh dấu hoặc xóa mức đó không, và báo cáo cũ hiển thị thế nào. |
