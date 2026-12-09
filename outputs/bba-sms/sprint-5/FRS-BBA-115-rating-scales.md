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

HQ Admin và HQ Curriculum quản lý danh sách thang chấm theo Brand và Centre trên màn Rating scales. Khi thêm mới, HQ chọn Brand, chọn Centre hoặc để trống để áp dụng cho toàn bộ Centre của Brand, và nhập thông tin thang chấm gồm tên thang và các mức. Chọn một thang để mở màn chi tiết, nơi HQ sửa tên thang, thêm, sửa, xóa các mức và xem lịch sử. Tab Parent report settings cho phép thêm, sửa, xóa cấu hình nội dung phụ huynh thấy trên báo cáo theo Brand và Centre. Cấu hình có hiệu lực khi lưu thành công, không qua bước duyệt, và hệ thống ghi lại lịch sử thao tác.

## 3. Phạm vi triển khai

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Danh sách thang chấm theo Brand, Centre và bộ lọc. Thêm thang chấm cho Brand và Centre. Chi tiết thang chấm: sửa tên thang; thêm, sửa, xóa, sắp xếp mức chấm; chữ hiển thị trên báo cáo phụ huynh của từng mức; xem lịch sử. Thêm, sửa, xóa cấu hình nội dung phụ huynh thấy trên báo cáo theo Brand và Centre. Mỗi mức chấm có tên, thứ tự hiển thị và có thể có ký hiệu in kèm số lần lặp. | Thêm, sửa, xóa Brand và Centre (quản lý ở Administration › Organisation). Chấm mục tiêu, tạo báo cáo PDF cho phụ huynh, Checklist Template, Portfolio Layout và luồng duyệt khi thêm hoặc sửa thang chấm. |

## 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| HQ Admin, HQ Curriculum | Trong phạm vi Brand được phân quyền. | Thêm thang chấm cho Brand và Centre; sửa thang chấm và các mức; thêm, sửa, xóa cấu hình nội dung phụ huynh thấy. |
| Centre Director, giáo viên | Trong phạm vi Centre hoặc lớp phụ trách. | Dùng thang chấm khi chấm báo cáo trong phạm vi Centre hoặc lớp phụ trách. Quyền chỉnh sửa thuộc HQ Admin và HQ Curriculum. |

## 5. Tổng quan tính năng và phân rã chức năng

| Module | Tính năng | Mô tả | User Story |
|---|---|---|---|
| Learning setup | Danh sách thang chấm theo Brand và Centre | Xem, lọc danh sách thang chấm theo Brand, Centre, tên thang; thêm thang chấm; mở chi tiết. | BBA-115: US-001 |
| Learning setup | Chi tiết thang chấm và lịch sử thao tác | Sửa tên thang; thêm, sửa, xóa, sắp xếp mức chấm; chữ hiển thị trên báo cáo của từng mức; xem lịch sử. | BBA-115: US-002 |
| Learning setup | Cấu hình báo cáo phụ huynh | Thêm, sửa, xóa cấu hình theo Brand và Centre: chữ in cho hai lý do bỏ qua và công tắc hiện mục tiêu chưa đánh giá. | BBA-115: US-003 |

## 6. Yêu cầu chức năng theo User Story

### 6.1 BBA-115: US-001 - Danh sách thang chấm theo Brand và Centre

#### User Story

Là HQ Curriculum, tôi muốn xem và lọc danh sách thang chấm theo Brand và Centre và thêm thang chấm mới, để mỗi Centre có thang dùng khi chấm báo cáo.

Thang chấm là cả bộ mức đánh giá. Mức chấm là một lựa chọn trong bộ đó, chẳng hạn Beginning, Developing hoặc Proficient.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Hệ thống hiển thị danh sách thang chấm. Mỗi dòng gồm Brand, Centre (hoặc “Tất cả” khi áp dụng toàn bộ Centre của Brand), Tên thang chấm, số mức và Thao tác. |
| FR-002 | HQ lọc danh sách theo Brand, Centre và tên thang. |
| FR-003 | HQ thêm thang chấm: chọn Brand, chọn một Centre của Brand hoặc để trống, nhập tên thang chấm và các mức (tên mức, chữ hiển thị trên báo cáo, ký hiệu in, số lần lặp ký hiệu, thứ tự) rồi lưu. |
| FR-004 | Khi HQ chọn Sửa trên một dòng, hệ thống mở chi tiết thang chấm đó (US-002). |

#### Functional Flow - Main (Luồng chính)

1. HQ mở Learning › Setup › Rating scales. Hệ thống hiển thị danh sách thang chấm (FR-001; BR-001).
2. HQ chọn Thêm thang chấm, chọn Brand, chọn Centre hoặc để trống, nhập tên thang, chọn Thêm mức cho từng mức và sắp xếp theo thứ tự hiển thị; nhập tên từng mức và ký hiệu in nếu cần (FR-003; BR-002; BR-003; VAL-001; VAL-002).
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
| BR-001 | HQ Admin và HQ Curriculum có quyền thiết lập thang chấm. Centre Director và giáo viên chỉ sử dụng thang chấm khi chấm báo cáo. |
| BR-002 | Thang chấm áp dụng theo Brand và Centre. Để trống Centre thì thang áp dụng cho toàn bộ Centre của Brand. Mỗi Centre có tối đa một thang chấm: hệ thống chống trùng theo Brand – Centre, nên một Brand đã có thang áp dụng “Tất cả” thì không thêm thang khác cho Centre của Brand đó và ngược lại. Các lớp của một Centre dùng thang chấm của Centre đó ở mọi Level. Brand và Centre lấy từ dữ liệu có sẵn trên SMS. |
| BR-003 | Thang chấm phải có ít nhất một mức; không giới hạn số mức tối đa. Tên mức là bắt buộc. Ký hiệu in là tùy chọn, số lần lặp mặc định là 1; nếu bỏ trống ký hiệu, bản in dùng chữ hiển thị của mức. Chữ hiển thị trên báo cáo mặc định bằng tên mức; HQ sửa được, để trống thì báo cáo dùng tên mức. |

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
| Brand | Chọn | Có | — | FR-003;BR-002;VAL-001 | Brand trong phạm vi được phân quyền. |
| Centre | Chọn | Không | Trống = Tất cả Centre của Brand | FR-003;BR-002;VAL-002 | Chỉ liệt kê Centre thuộc Brand đã chọn. |
| Tên thang | Nhập | Có | — | FR-003;VAL-001 | Ví dụ 3-point developmental scale. |
| Các mức chấm | Nhập và sắp xếp | Tên: Có | Số lần lặp ký hiệu mặc định là 1 | FR-003;BR-003;VAL-001 | Mỗi mức gồm Level name, Display text instead of Level name, Printed symbol, Repeat. HQ thêm, bỏ hoặc đổi thứ tự các mức. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-001 | Lưu thang chấm: Brand, Centre áp dụng (hoặc Tất cả), tên thang, người tạo, thời điểm tạo. Với mỗi mức, lưu thứ tự hiển thị, tên mức, chữ hiển thị trên báo cáo, ký hiệu in và số lần lặp ký hiệu. |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-001 | Small Wonder có thang 3-point developmental scale cho Tampines; Agape có thang Agape developmental scale cho tất cả Centre | HQ mở Rating scales | Bảng có 2 dòng: Small Wonder · Tampines · 3-point developmental scale; Agape · Tất cả · Agape developmental scale | FR-001;DATA-001 |
| AC-002 | Như AC-001 | HQ lọc Centre = Tampines | Bảng chỉ còn dòng Small Wonder | FR-002 |
| AC-003 | Small Wonder Mountbatten chưa có thang | HQ thêm thang cho Small Wonder · Mountbatten với ba mức Beginning, Developing, Proficient rồi Lưu | Dòng Small Wonder · Mountbatten xuất hiện trong bảng; thang có hiệu lực ngay | FR-003;BR-003;DATA-001 |
| AC-004 | Small Wonder Tampines đã có thang chấm | HQ thêm thang khác cho Small Wonder · Tampines, hoặc thêm thang cho Small Wonder để trống Centre | Hệ thống chặn lưu và báo đã có thang chấm cho Brand và Centre này | BR-002;VAL-002 |
| AC-005 | Bright Path chưa có thang nào | HQ thêm thang cho Bright Path, để trống Centre | Thang áp dụng cho toàn bộ Centre của Bright Path; cột Centre hiển thị “Tất cả” | FR-003;BR-002 |
| AC-006 | — | HQ thêm thang, để trống tên mức 2 và Lưu | Hệ thống chặn lưu và báo tên mức là trường bắt buộc | VAL-001 |
| AC-007 | Agape có mức Beginning ký hiệu ✿, số lần lặp 1; Developing ✿, số lần lặp 2 | In báo cáo của trẻ thuộc Agape | Beginning in ✿, Developing in ✿✿ | BR-003 |
| AC-008 | Centre Director mở Rating scales | CD tìm thao tác Thêm thang chấm hoặc Sửa | Màn hình không hiển thị thao tác thêm hoặc sửa. | BR-001 |

#### Dependencies (Phụ thuộc)

Brand và Centre trên SMS (Administration › Organisation); US-002.

### 6.2 BBA-115: US-002 - Chi tiết thang chấm và lịch sử thao tác

#### User Story

Là HQ Curriculum, tôi muốn sửa thang chấm, thêm, sửa, xóa các mức tùy ý, đặt chữ hiển thị của từng mức trên báo cáo phụ huynh và biết ai đã thay đổi vào lúc nào.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-005 | Chi tiết thang chấm hiển thị Brand, Centre, tên thang và các mức (thứ tự, tên mức, chữ hiển thị trên báo cáo, ký hiệu in, số lần lặp). |
| FR-006 | HQ sửa tên thang; thêm, sửa, xóa mức, sửa chữ hiển thị của từng mức và sắp xếp lại thứ tự. Thay đổi có hiệu lực ngay khi lưu, không qua bước duyệt. |
| FR-007 | Hệ thống ghi lịch sử khi HQ thêm thang chấm, sửa thang chấm hoặc các mức và khi HQ thêm, sửa, xóa cấu hình báo cáo phụ huynh. Mỗi dòng hiển thị thao tác, người thực hiện và thời điểm. |

#### Functional Flow - Main (Luồng chính)

1. HQ chọn Sửa trên một dòng của danh sách; hệ thống mở chi tiết thang chấm (FR-004; FR-005).
2. HQ đổi tên thang; thêm, sửa, xóa mức, sửa chữ hiển thị hoặc sắp xếp lại rồi chọn Lưu (FR-006; BR-003; BR-004; VAL-003).
3. Hệ thống lưu, áp dụng ngay và ghi lịch sử (FR-006; FR-007; BR-005).

#### Functional Flow - Alternative (Luồng thay thế)

1. Xem lịch sử: HQ mở tab History từ màn Rating scales để xem lịch sử chung, hoặc từ chi tiết thang chấm để xem lịch sử của thang đó. Hệ thống xếp thao tác mới nhất lên đầu (FR-007; BR-005).

#### Functional Flow - Exception (Luồng ngoại lệ)

1. Lưu khi thiếu tên thang, xóa hết mức hoặc có mức chưa nhập tên: hệ thống chặn lưu (VAL-003).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-004 | HQ thêm, sửa, xóa mức tùy ý, miễn thang còn ít nhất một mức (BR-003). Màn chi tiết không có thao tác xóa cả thang. |
| BR-005 | Mỗi thao tác thêm thang, sửa thang, sửa mức hoặc thêm, sửa, xóa cấu hình báo cáo phụ huynh đều được ghi kèm người thực hiện và thời điểm. |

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
| Các mức chấm | Nhập và sắp xếp | Tên: Có | Các mức hiện tại | FR-006;BR-004;VAL-003 | Thêm mức, sửa, xóa từng mức, đổi thứ tự. |
| Display text instead of Level name | Nhập | Không | Bằng tên mức | FR-006;BR-003 | Chữ hiển thị của mức trên báo cáo phụ huynh; để trống thì dùng tên mức. |
| Lưu | Thao tác | — | — | FR-006 | Thang chấm có hiệu lực ngay sau khi lưu thành công. |
| Lịch sử thao tác | Danh sách | — | Mới nhất trước | FR-007;BR-005 | Thao tác, người thực hiện, thời điểm. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-002 | Lịch sử lưu thang chấm hoặc cấu hình báo cáo phụ huynh, thao tác, người thực hiện và thời điểm. |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-009 | Agape có thang dùng mức Proficient | HQ đổi tên mức 3 thành Achieved, thêm mức 4 Exceeding và Lưu | Thang hiển thị bốn mức, gồm Achieved và Exceeding. Thay đổi có hiệu lực ngay sau khi lưu. | FR-006;BR-004 |
| AC-010 | Small Wonder có 3 mức | HQ xóa mức Developing và Lưu | Thang còn 2 mức Beginning, Proficient | FR-006;BR-004 |
| AC-011 | Thang chỉ còn 1 mức | HQ xóa mức đó và Lưu | Hệ thống chặn lưu và báo thang cần ít nhất một mức | BR-003;VAL-003 |
| AC-012 | Small Wonder đã có thang chấm | HQ chọn Sửa trên dòng Small Wonder | Mở chi tiết thang của Small Wonder; không có thao tác xóa cả thang; Brand chỉ hiển thị, không đổi được | FR-004;FR-005;BR-004 |
| AC-013 | Mức Developing của Small Wonder chưa có chữ hiển thị | HQ nhập “Đang phát triển” vào Display text của mức Developing và Lưu | Báo cáo phụ huynh in “Đang phát triển” cho mục tiêu chấm Developing; xóa trống thì báo cáo in lại “Developing” | FR-006;BR-003 |
| AC-014 | Priya thêm thang lúc 10:00 và Minh sửa thang lúc 11:00 ngày 02/12/2026 | HQ mở lịch sử trên màn Rating scales. | Lịch sử lần lượt hiển thị Sửa thang (Minh, 11:00) và Thêm thang (Priya, 10:00). | FR-007;BR-005;DATA-002 |

#### Dependencies (Phụ thuộc)

US-001; báo cáo tiến bộ sử dụng cách hiển thị của từng mức đã cấu hình.

### 6.3 BBA-115: US-003 - Cấu hình báo cáo phụ huynh

#### User Story

Là HQ Curriculum, tôi muốn thêm, sửa, xóa cấu hình báo cáo phụ huynh cho từng Brand và Centre, để đặt chữ in cho mục tiêu giáo viên bỏ qua và chọn có hiện mục tiêu chưa đánh giá cho phụ huynh hay không.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-008 | Tab Parent report settings trong chi tiết thang chấm hiển thị danh sách cấu hình: Brand, Centre, chữ cho lý do Chưa dạy, chữ cho lý do Đã dạy nhưng chưa đạt, trạng thái công tắc Show “Not rated” và Thao tác. |
| FR-009 | HQ thêm hoặc sửa một cấu hình: Brand là Brand của thang, chọn Centre trong các Centre của thang, nhập hoặc để trống hai ô Chưa dạy, Đã dạy nhưng chưa đạt, bật hoặc tắt công tắc “Show ‘Not rated’ to parents for objectives with no rating yet”. |
| FR-010 | HQ xóa một cấu hình sau khi xác nhận; Centre đó quay về cách hiển thị mặc định (BR-008). |
| FR-011 | Trên báo cáo gửi phụ huynh của trẻ thuộc Centre: mục tiêu bị bỏ qua in chữ đã nhập cho lý do tương ứng, để trống thì in tên lý do. Mục tiêu chưa đánh giá: công tắc bật thì hiện với nhãn “Chưa đánh giá”; công tắc tắt thì không hiện. |

#### Functional Flow - Main (Luồng chính)

1. HQ mở chi tiết thang chấm, tab Parent report settings; hệ thống hiển thị các cấu hình (FR-008).
2. HQ chọn Add setting, chọn Centre, nhập hoặc để trống hai ô, bật hoặc tắt công tắc rồi Lưu (FR-009; BR-006; BR-008; VAL-004).
3. Hệ thống lưu, áp dụng ngay và ghi lịch sử (FR-007; DATA-003).
4. Báo cáo gửi phụ huynh của trẻ thuộc Centre hiển thị theo cấu hình (FR-011; BR-007).

#### Functional Flow - Alternative (Luồng thay thế)

1. HQ chọn Sửa trên một cấu hình, đổi nội dung rồi Lưu (FR-009).
2. HQ chọn Xóa trên một cấu hình và xác nhận; Centre đó dùng cách hiển thị mặc định (FR-010; BR-008).

#### Functional Flow - Exception (Luồng ngoại lệ)

1. Chưa chọn Centre, Centre không thuộc thang, hoặc Brand – Centre đã có cấu hình: hệ thống chặn lưu (VAL-004).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-006 | Mỗi Brand – Centre có tối đa một cấu hình báo cáo phụ huynh; Centre phải thuộc phạm vi của thang chấm (Centre của thang, hoặc mọi Centre của Brand khi thang áp dụng “Tất cả”). Cấu hình không theo từng mức chấm. |
| BR-007 | Mục tiêu đã chấm một mức và mục tiêu bị bỏ qua luôn hiện trên báo cáo gửi phụ huynh. Công tắc giữ nhãn như prototype: bật thì hiện “Chưa đánh giá” cho mục tiêu chưa đánh giá, tắt thì ẩn các mục tiêu đó. |
| BR-008 | Hai ô chữ không bắt buộc; để trống thì báo cáo in đúng tên lý do (“Chưa dạy”, “Đã dạy nhưng chưa đạt”). Công tắc mặc định tắt. Centre chưa có cấu hình dùng cách hiển thị mặc định: in tên lý do và ẩn mục tiêu chưa đánh giá. |

#### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-004 | Lưu cấu hình chưa chọn Centre, chọn Centre không thuộc thang chấm, hoặc Brand – Centre đã có cấu hình. | Hệ thống chặn lưu và báo “Chọn Centre của thang chấm này” hoặc “Đã có cấu hình cho Brand và Centre này”. |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-115: UI-US-003 - Chi tiết thang chấm: tab Parent report settings | https://bba-sms-crm.lovable.app/learning/setup?tab=scales |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Bảng cấu hình | Bảng | — | — | FR-008 | Cột Brand, Centre, Not taught yet, Taught but not achieved, Show “Not rated”, Actions (Sửa, Xóa). |
| Add setting | Thao tác | — | — | FR-009 | Mở biểu mẫu cấu hình; Brand điền sẵn theo thang. |
| Centre | Chọn | Có | — | FR-009;BR-006;VAL-004 | Chỉ liệt kê Centre của thang chấm. |
| Not taught yet | Nhập | Không | Trống | FR-009;FR-011;BR-008 | Chữ in cho mục tiêu bỏ qua với lý do Chưa dạy; trống thì in “Chưa dạy”. |
| Taught but not achieved | Nhập | Không | Trống | FR-009;FR-011;BR-008 | Chữ in cho mục tiêu bỏ qua với lý do Đã dạy nhưng chưa đạt; trống thì in “Đã dạy nhưng chưa đạt”. |
| Show “Not rated” to parents for objectives with no rating yet | Công tắc | — | Tắt | FR-009;FR-011;BR-007 | Bật thì mục tiêu chưa đánh giá hiện “Chưa đánh giá”; tắt thì ẩn. |
| Xóa | Thao tác | — | — | FR-010;BR-008 | Hỏi xác nhận rồi xóa. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-003 | Lưu cấu hình báo cáo phụ huynh: Brand, Centre, chữ cho hai lý do bỏ qua, trạng thái công tắc, người sửa, thời điểm sửa. |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-015 | Thang của Agape áp dụng “Tất cả”; chưa có cấu hình nào | HQ mở tab Parent report settings | Bảng trống; báo cáo của mọi Centre thuộc Agape in tên lý do cho mục tiêu bỏ qua và ẩn mục tiêu chưa đánh giá | FR-008;BR-008 |
| AC-016 | — | HQ thêm cấu hình cho Tampines: Not taught yet = “Sẽ dạy vào kỳ sau”, để trống ô còn lại, bật công tắc, Lưu | Bảng có dòng Small Wonder · Tampines; lịch sử ghi người thêm và thời điểm | FR-009;FR-007;DATA-003 |
| AC-017 | Như AC-016; báo cáo của Ethan (Tampines) có 5 mục tiêu: 2 đã chấm, 1 bỏ qua lý do Chưa dạy, 1 bỏ qua lý do Đã dạy nhưng chưa đạt, 1 chưa đánh giá | Phụ huynh của Ethan mở báo cáo | Có đủ 5 mục: “Sẽ dạy vào kỳ sau”, “Đã dạy nhưng chưa đạt” và “Chưa đánh giá” cho 3 mục tương ứng | FR-011;BR-007;BR-008 |
| AC-018 | Như AC-017 nhưng công tắc tắt | Phụ huynh của Ethan mở báo cáo | Báo cáo có 4 mục; mục chưa đánh giá không hiện | FR-011;BR-007 |
| AC-019 | Tampines đã có cấu hình | HQ thêm cấu hình thứ hai cho Tampines | Hệ thống chặn lưu và báo đã có cấu hình cho Brand và Centre này | BR-006;VAL-004 |
| AC-020 | Tampines có cấu hình bật công tắc | HQ xóa cấu hình đó và xác nhận | Dòng Tampines không còn; báo cáo của Tampines quay về in tên lý do và ẩn mục tiêu chưa đánh giá | FR-010;BR-008 |

#### Dependencies (Phụ thuộc)

US-001; US-002; chấm báo cáo tiến bộ (giáo viên chấm mức, bỏ qua kèm lý do hoặc chưa đánh giá); báo cáo gửi phụ huynh.

## 7. Phụ lục

### Phụ lục A. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRS này |
|---|---|
| Thang chấm (rating scale) | Danh sách các mức dùng để chấm mục tiêu (objective). Mỗi Centre của một Brand dùng tối đa một thang chấm. |
| Chi tiết thang chấm | Màn hình mở khi HQ chọn Sửa trên một dòng của danh sách Rating scales. Tại đây HQ sửa thang chấm, cấu hình báo cáo phụ huynh và xem lịch sử. |
| Mức chấm | Một lựa chọn trong thang chấm, ví dụ Beginning, Developing hoặc Proficient. |
| Chữ hiển thị (Display text) | Chữ của một mức chấm in trên báo cáo phụ huynh; mặc định bằng tên mức. |
| Mục tiêu bị bỏ qua | Mục tiêu giáo viên không chấm mức mà chọn lý do Chưa dạy hoặc Đã dạy nhưng chưa đạt. |
| Mục tiêu chưa đánh giá | Mục tiêu giáo viên chưa chấm mức và chưa bỏ qua. |

### Phụ lục B. Điểm cần xác nhận

| # | Nội dung |
|---|---|
| 1 | HQ được xóa mức tùy ý và thay đổi áp dụng ngay. Tài liệu chưa mô tả cách hiển thị trên báo cáo đã chấm nếu mức từng được dùng bị đổi tên hoặc bị xóa. |
