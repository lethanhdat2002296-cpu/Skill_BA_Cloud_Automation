# Functional Requirements Specification — Rating Scales – CRUD

**Dự án:** Busy Bees Asia SMS · **Module:** SMS — Learning › Learning setup · **Tính năng:** BBA-115 Rating scales – CRUD (+ show unrated to parents per brand)  
**Mã tài liệu:** FRS-3.4.4.03_Rating_Scales · **Sprint:** 5 · **Phiên bản:** 0.1 · **Trạng thái:** BẢN NHÁP CHỜ XÁC NHẬN · **Ngày:** 08/12/2026  
**Người soạn:** Business Analysis · **Người review:** HaiNguyen · **Người duyệt:** BBA

## 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 01/12/2026 | Business Analysis | Khởi tạo |  |

**Mức sẵn sàng:** Bản nháp đã có User Story, yêu cầu chức năng, quy tắc nghiệp vụ, quy tắc kiểm tra, yêu cầu dữ liệu và tiêu chí nghiệm thu.

## 2. Mục đích và bối cảnh

HQ Admin và HQ Curriculum quản lý danh sách Brand trên màn Rating scales. Chọn một Brand để mở màn chi tiết, nơi HQ xem, thêm hoặc sửa thang chấm của Brand đó. Mỗi Brand có tối đa một thang chấm dùng chung cho các lớp thuộc Brand. Trong chi tiết Brand, HQ cũng đặt câu giải thích và chọn có cho phụ huynh thấy các mục tiêu giáo viên bỏ qua hay không. Cấu hình có hiệu lực khi lưu thành công, không qua bước duyệt, và hệ thống ghi lại lịch sử thao tác.

## 3. Phạm vi triển khai

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Quản lý Brand, thiết lập thang chấm trong chi tiết Brand, cấu hình hiển thị mục tiêu chưa chấm cho phụ huynh và xem lịch sử thao tác. Mỗi mức chấm có tên, thứ tự hiển thị và có thể có ký hiệu in kèm số lần lặp. | Chấm mục tiêu, tạo báo cáo PDF cho phụ huynh, Checklist Template, Portfolio Layout và luồng duyệt khi thêm hoặc sửa thang chấm. |

## 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| HQ Admin, HQ Curriculum | Trong phạm vi Brand được phân quyền. | Thêm, đổi tên hoặc xóa Brand. Thêm hoặc sửa thang chấm trong chi tiết Brand. |
| Centre Director, giáo viên | Trong phạm vi Centre hoặc lớp phụ trách. | Dùng thang chấm khi chấm báo cáo trong phạm vi Centre hoặc lớp phụ trách. Quyền chỉnh sửa thuộc HQ Admin và HQ Curriculum. |

## 5. Tổng quan tính năng và phân rã chức năng

| Module | Tính năng | Mô tả | User Story |
|---|---|---|---|
| Learning setup | Quản lý Brand | Xem danh sách Brand và biết Brand nào đã có thang chấm. Thêm, đổi tên, xóa hoặc chọn Brand để mở chi tiết. | BBA-115: US-001 |
| Learning setup | Thang chấm của Brand | Tạo thang chấm nếu Brand chưa có. Nếu đã có, chỉnh sửa thang hiện tại. | BBA-115: US-002 |
| Learning setup | Lịch sử thao tác | Thao tác, người thực hiện, thời điểm. | BBA-115: US-003 |
| Learning setup | Hiển thị mục tiêu chưa chấm cho phụ huynh | Câu giải thích cho hai lý do bỏ qua; công tắc hiện hoặc ẩn mục tiêu chưa chấm theo Brand. | BBA-115: US-004 |

## 6. Yêu cầu chức năng theo User Story

### 6.1 BBA-115: US-001 - Quản lý Brand

#### User Story

Là HQ Curriculum, tôi muốn quản lý danh sách Brand và biết Brand nào chưa có thang chấm để mở đúng Brand cần thiết lập.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Mỗi dòng hiển thị tên Brand và tên thang chấm. Với Brand chưa thiết lập, hiển thị “Chưa có thang chấm”. |
| FR-002 | HQ thêm, đổi tên hoặc xóa Brand ngay trên danh sách. |
| FR-003 | Khi HQ chọn Brand, hệ thống mở chi tiết của Brand đó (US-002). |

#### Functional Flow - Main (Luồng chính)

1. HQ mở Learning › Setup › Rating scales. Hệ thống hiển thị danh sách Brand (FR-001, BR-001).
2. HQ thêm, đổi tên hoặc chọn xóa Brand trên danh sách (FR-002, BR-003, VAL-001, VAL-002).
3. HQ chọn Brand cần thiết lập để mở màn chi tiết (FR-003).

#### Functional Flow - Alternative (Luồng thay thế)

1. Khi HQ chọn Xóa, hệ thống yêu cầu xác nhận. Nếu HQ chọn Hủy, Brand vẫn nằm trong danh sách (FR-002).
2. Brand mới hiển thị “Chưa có thang chấm”. HQ có thể thiết lập thang chấm sau (BR-002).

#### Functional Flow - Exception (Luồng ngoại lệ)

1. Nếu tên Brand bỏ trống hoặc trùng tên Brand khác, hệ thống chặn lưu (VAL-001).
2. Nếu Brand đã có Centre, lớp hoặc báo cáo đã chấm, hệ thống chặn xóa (VAL-002).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-001 | HQ Admin và HQ Curriculum có quyền thiết lập Brand và thang chấm. Centre Director và giáo viên chỉ sử dụng thang chấm khi chấm báo cáo. |
| BR-002 | Mỗi Brand có tối đa một thang chấm. Các lớp thuộc Brand dùng chung thang đó ở mọi Centre và Level. Brand mới có thể để trống thang chấm. |
| BR-003 | Hệ thống luôn yêu cầu xác nhận khi xóa Brand. Nếu Brand đã có Centre, lớp hoặc báo cáo đã chấm, hệ thống chặn xóa. |

#### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | Lưu Brand thiếu tên hoặc trùng tên Brand khác. | Hệ thống đánh dấu ô tên Brand, hiển thị lỗi và chặn lưu. |
| VAL-002 | Xóa Brand đã có Centre, lớp hoặc báo cáo đã chấm. | Hệ thống chặn xóa và báo “Brand đã có Centre, lớp hoặc báo cáo, không xóa được”. |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-115: UI-US-001 - Danh sách Brand | https://bba-sms-crm.lovable.app/learning/setup?tab=scales |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Danh sách Brand | Danh sách | — | — | FR-001;FR-003;BR-001 | Tên Brand; tên thang chấm hoặc “Chưa có thang chấm”. Bấm vào Brand để mở chi tiết. |
| Thêm Brand | Thao tác | Tên Brand: Có | — | FR-002;VAL-001 | Mở biểu mẫu nhập tên Brand. |
| Sửa / Xóa Brand | Thao tác | — | Trên từng dòng Brand | FR-002;BR-003;VAL-001;VAL-002 | Sửa tên Brand; Xóa có hỏi xác nhận. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-001 | Hệ thống lưu Brand: tên Brand, người tạo, thời điểm tạo. |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-001 | Small Wonder có thang 3-point developmental scale; Bright Path chưa có thang | HQ mở Rating scales | Dòng Small Wonder hiển thị 3-point developmental scale; dòng Bright Path hiển thị “Chưa có thang chấm” | FR-001;BR-002 |
| AC-002 | — | HQ chọn dòng Small Wonder | Hệ thống mở màn chi tiết của Small Wonder | FR-003 |
| AC-003 | — | HQ thêm Brand Little Explorers | Little Explorers xuất hiện trong danh sách với “Chưa có thang chấm” | FR-002;BR-002;DATA-001 |
| AC-004 | Đã có Brand Small Wonder | HQ thêm Brand tên Small Wonder | Không lưu; báo tên Brand bị trùng | VAL-001 |
| AC-005 | Small Wonder đã có Centre Tampines | HQ xóa Small Wonder | Không xóa; báo Brand đã có Centre, lớp hoặc báo cáo | BR-003;VAL-002 |
| AC-006 | Little Explorers chưa có Centre, lớp hay báo cáo | HQ xóa Little Explorers và xác nhận | Little Explorers không còn trong danh sách | FR-002;BR-003 |
| AC-007 | Small Wonder có thang Beginning, Developing, Proficient | giáo viên lớp Sunbeams của Small Wonder Tampines chấm báo cáo | Giáo viên sử dụng thang chấm của Small Wonder. | BR-002 |
| AC-008 | Centre Director mở Rating scales | CD tìm thao tác thêm, sửa Brand hoặc thang chấm | Màn hình không hiển thị thao tác thêm hoặc sửa. | BR-001 |

#### Dependencies (Phụ thuộc)

Đối chiếu Centre, lớp và báo cáo đã chấm của Brand khi xử lý yêu cầu xóa. Màn chi tiết Brand được mô tả ở US-002.

### 6.2 BBA-115: US-002 - Thiết lập thang chấm của Brand

#### User Story

Là HQ Curriculum, tôi muốn quản lý thang chấm trong chi tiết Brand để các lớp thuộc Brand dùng chung một thang đánh giá.

Thang chấm là cả bộ mức đánh giá của một Brand. Mức chấm là một lựa chọn trong bộ đó, chẳng hạn Beginning, Developing hoặc Proficient.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-004 | HQ quản lý thang chấm ngay trong chi tiết Brand. |
| FR-005 | HQ thêm và lưu thang chấm cho Brand. |
| FR-006 | HQ sửa thang chấm, bao gồm thêm, sửa hoặc xóa mức chấm. |

#### Functional Flow - Main (Luồng chính)

1. HQ mở chi tiết Brand và chọn Thêm thang chấm (FR-004, FR-005).
2. HQ nhập tên thang, chọn Thêm mức cho từng mức muốn dùng và sắp xếp các mức theo thứ tự hiển thị. HQ nhập tên cho từng mức và điền ký hiệu in nếu cần (FR-005, BR-004, VAL-003).
3. HQ chọn Lưu. Khi lưu thành công, thang chấm hiển thị trong chi tiết Brand và có hiệu lực ngay (BR-005).

#### Functional Flow - Alternative (Luồng thay thế)

1. HQ chọn Sửa trong chi tiết Brand. HQ có thể đổi tên thang, sửa thông tin từng mức, thêm hoặc bỏ mức và sắp xếp lại. Sau khi lưu thành công, cấu hình cập nhật có hiệu lực ngay (FR-006, BR-005).

#### Functional Flow - Exception (Luồng ngoại lệ)

1. Hệ thống chặn lưu nếu thiếu tên thang, chưa có mức nào hoặc có mức chưa nhập tên. Hệ thống đánh dấu nội dung cần bổ sung (VAL-003).
2. Nếu Brand đã có thang chấm, hệ thống chặn tạo thang thứ hai và hướng dẫn HQ sửa thang hiện tại (BR-002, VAL-004).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-004 | Thang chấm phải có ít nhất một mức; không giới hạn số mức tối đa. Tên mức là bắt buộc. Nếu bỏ trống ký hiệu in, bản in dùng tên mức. |
| BR-005 | HQ có thể xóa từng mức trong thang hiện tại. Màn chi tiết Brand không có thao tác xóa cả thang. Thang chấm có hiệu lực ngay khi lưu thành công và không qua phê duyệt. |

#### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-003 | HQ chọn Lưu khi thiếu tên thang, chưa có mức nào hoặc có mức chưa nhập tên. | Hệ thống chặn lưu và đánh dấu nội dung cần bổ sung. |
| VAL-004 | HQ thao tác thêm thang cho Brand đã có thang chấm. | Hệ thống chặn tạo và báo “Brand đã có thang chấm. Sửa thang hiện có.” |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-115: UI-US-002 - Chi tiết Brand: thang chấm | https://bba-sms-crm.lovable.app/learning/setup?tab=scales |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Thang chấm | Hiển thị | — | “Chưa có thang chấm” nếu Brand chưa có | FR-004 | Nếu đã có thang, hiển thị tên thang, số mức, tên và ký hiệu từng mức, cùng nút Sửa. |
| Thêm thang chấm | Thao tác | — | Chỉ hiện khi Brand chưa có thang | FR-005;BR-002;VAL-004 | Mở biểu mẫu thêm thang. |
| Tên thang | Nhập | Có | — | FR-005;VAL-003 | Ví dụ 3-point developmental scale. |
| Các mức chấm | Nhập và sắp xếp | Tên: Có | Số lần lặp ký hiệu mặc định là 1 | FR-005;FR-006;BR-004;VAL-003 | HQ thêm, bỏ hoặc đổi thứ tự các mức. Nhập tên cho từng mức. Ký hiệu in là tùy chọn. Bản in dùng tên mức nếu ô ký hiệu trống. |
| Lưu | Thao tác | — | — | BR-005 | Thang chấm có hiệu lực ngay sau khi lưu thành công. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-002 | Lưu Brand áp dụng và tên thang. Với mỗi mức, lưu thứ tự hiển thị, tên mức, ký hiệu in và số lần lặp ký hiệu. |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-009 | Bright Path chưa có thang chấm | HQ mở chi tiết Bright Path, thêm thang với ba mức Beginning, Developing, Proficient rồi Lưu | Thang hiển thị trong chi tiết Bright Path và có hiệu lực ngay | FR-004;FR-005;BR-005;DATA-002 |
| AC-010 | Agape có mức Beginning ký hiệu ✿, số lượng 1; Developing ✿, số lượng 2 | HQ xem thang của Agape | Beginning hiển thị ✿. Developing hiển thị ✿✿. | FR-004;FR-005 |
| AC-011 | Small Wonder có thang 3 mức chưa đặt ký hiệu | In báo cáo | Bản in hiển thị tên mức Beginning, Developing, Proficient | FR-005;BR-004 |
| AC-012 | Agape có thang dùng mức Proficient | HQ đổi tên mức 3 thành Achieved, thêm mức 4 Exceeding và Lưu | Thang hiển thị bốn mức, gồm Achieved và Exceeding. Thay đổi có hiệu lực ngay sau khi lưu. | FR-006;BR-004;BR-005 |
| AC-013 | — | HQ để trống tên mức 2 và Lưu | Hệ thống chặn lưu và báo tên mức là trường bắt buộc. | VAL-003 |
| AC-014 | Small Wonder đã có thang chấm | HQ mở chi tiết Small Wonder | Thao tác duy nhất với thang đang có là Sửa. | BR-002;BR-005;VAL-004 |

#### Dependencies (Phụ thuộc)

Mở chi tiết Brand từ US-001. Báo cáo tiến bộ sử dụng cách hiển thị của từng mức đã cấu hình.

### 6.3 BBA-115: US-003 - Xem lịch sử thao tác

#### User Story

Là HQ Curriculum, tôi muốn biết ai đã thay đổi Brand hoặc thang chấm và thay đổi vào lúc nào.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-007 | Hệ thống ghi lịch sử khi HQ thêm, đổi tên hoặc xóa Brand, khi HQ thêm hoặc sửa thang chấm và khi HQ sửa cấu hình hiển thị cho phụ huynh. Mỗi dòng hiển thị thao tác, người thực hiện và thời điểm. |

#### Functional Flow - Main (Luồng chính)

1. HQ mở Lịch sử thao tác từ màn Rating scales để xem lịch sử chung hoặc mở từ chi tiết Brand để xem lịch sử của Brand đó (FR-007).
2. Hệ thống xếp các thao tác mới nhất lên đầu (FR-007, BR-006).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-006 | Mỗi thao tác thêm, đổi tên, xóa Brand, thêm, sửa thang chấm hoặc sửa cấu hình hiển thị cho phụ huynh đều được ghi kèm người thực hiện và thời điểm. |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-115: UI-US-003 - Lịch sử thang chấm | https://bba-sms-crm.lovable.app/learning/setup?tab=scales |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Lịch sử thao tác | Danh sách | — | Mới nhất trước | FR-007;BR-006 | Thao tác, người thực hiện, thời điểm. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-003 | Lịch sử lưu Brand hoặc thang chấm, thao tác, người thực hiện và thời điểm. |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-015 | Priya thêm Brand Little Explorers lúc 09:00, thêm thang lúc 10:00 và Minh sửa thang lúc 11:00 ngày 02/12/2026 | HQ mở lịch sử trên màn Rating scales. | Lịch sử lần lượt hiển thị Sửa thang (Minh, 11:00), Thêm thang (Priya, 10:00) và Thêm Brand (Priya, 09:00). | FR-007;BR-006;DATA-003 |

#### Dependencies (Phụ thuộc)

US-001; US-002.

### 6.4 BBA-115: US-004 - Hiển thị mục tiêu chưa chấm cho phụ huynh

#### User Story

Là HQ Curriculum, tôi muốn đặt câu giải thích cho các mục tiêu giáo viên bỏ qua và chọn có cho phụ huynh thấy các mục tiêu này hay không, để phụ huynh hiểu vì sao một mục tiêu chưa có mức chấm.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-008 | Trong chi tiết Brand, mục “Hiển thị cho phụ huynh” có hai câu giải thích: một câu cho lý do Chưa dạy (Not taught yet), một câu cho lý do Đã dạy nhưng chưa đạt (Taught but not achieved). HQ sửa và lưu hai câu này. |
| FR-009 | Mục “Hiển thị cho phụ huynh” có công tắc “Hiện mục tiêu chưa chấm cho phụ huynh” (Show goals with no rating yet to parents as “Not rated”). HQ bật hoặc tắt; thay đổi có hiệu lực ngay khi lưu. |
| FR-010 | Công tắc bật: mục tiêu giáo viên bỏ qua hiện trên báo cáo gửi phụ huynh với nhãn “Not rated” kèm câu giải thích theo lý do giáo viên chọn. Công tắc tắt: mục tiêu bị bỏ qua không hiện trên báo cáo gửi phụ huynh. |

#### Functional Flow - Main (Luồng chính)

1. HQ Curriculum mở chi tiết Brand, mục Hiển thị cho phụ huynh (FR-008; FR-009; BR-007).
2. HQ Curriculum sửa hai câu giải thích nếu cần, bật hoặc tắt công tắc rồi chọn Lưu (FR-008; FR-009; VAL-005).
3. Hệ thống lưu cấu hình và ghi lịch sử (FR-007; DATA-004).
4. Khi giáo viên bỏ qua một mục tiêu và chọn lý do, báo cáo gửi phụ huynh hiển thị theo cấu hình của Brand (FR-010; BR-008).

#### Functional Flow - Exception (Luồng ngoại lệ)

1. Câu giải thích để trống: không lưu (VAL-005).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-007 | Cấu hình hiển thị cho phụ huynh đặt một lần cho cả Brand, không theo thang chấm hay từng mức chấm. |
| BR-008 | Cấu hình chỉ áp dụng cho mục tiêu giáo viên bỏ qua kèm lý do. Mục tiêu đã chấm một mức luôn hiện cho phụ huynh, công tắc không ẩn được. |
| BR-009 | Mặc định công tắc tắt. Câu giải thích mặc định là “Coming up later” cho lý do Chưa dạy và “Still working on it” cho lý do Đã dạy nhưng chưa đạt. Hai câu mặc định được đánh dấu “Chờ BBA xác nhận” cho đến khi Busy Bees xác nhận. |

#### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-005 | Lưu khi một trong hai câu giải thích để trống. | Không lưu; báo “Nhập câu giải thích cho phụ huynh”. |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-115: UI-US-004 - Chi tiết Brand: hiển thị cho phụ huynh | https://bba-sms-crm.lovable.app/learning/setup?tab=scales |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Câu giải thích: Chưa dạy | Nhập | Có | “Coming up later” | FR-008;BR-009;VAL-005 | Câu phụ huynh đọc khi giáo viên bỏ qua mục tiêu với lý do Chưa dạy. |
| Câu giải thích: Đã dạy nhưng chưa đạt | Nhập | Có | “Still working on it” | FR-008;BR-009;VAL-005 | Câu phụ huynh đọc khi giáo viên bỏ qua mục tiêu với lý do Đã dạy nhưng chưa đạt. |
| Nhãn Chờ BBA xác nhận | Nhãn | — | Hiện cạnh câu mặc định | BR-009 | Cho biết câu mặc định chưa được Busy Bees xác nhận. |
| Hiện mục tiêu chưa chấm cho phụ huynh | Công tắc | — | Tắt | FR-009;FR-010;BR-007;BR-008 | Bật thì mục tiêu bị bỏ qua hiện với nhãn “Not rated”; tắt thì ẩn. |
| Lưu | Thao tác | — | — | FR-008;FR-009 | Có hiệu lực ngay. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-004 | Hệ thống lưu cấu hình hiển thị cho phụ huynh theo Brand: hai câu giải thích, trạng thái công tắc, người sửa, thời điểm sửa. |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-016 | Small Wonder chưa đổi cấu hình hiển thị cho phụ huynh | HQ mở chi tiết Small Wonder | Mục Hiển thị cho phụ huynh có “Coming up later”, “Still working on it” kèm nhãn Chờ BBA xác nhận; công tắc tắt | FR-008;FR-009;BR-009 |
| AC-017 | — | HQ đổi câu Chưa dạy thành “We will cover this next term” và Lưu | Câu mới được lưu; lịch sử ghi người sửa và thời điểm | FR-008;FR-007;DATA-004 |
| AC-018 | Công tắc của Small Wonder bật; báo cáo của Mia có 10 mục tiêu: 8 mục đã chấm, 2 mục bỏ qua với lý do Chưa dạy | Phụ huynh của Mia mở báo cáo | Báo cáo có 10 mục; 2 mục bỏ qua hiện “Not rated” kèm “Coming up later” | FR-010;BR-008 |
| AC-019 | Như AC-018 nhưng công tắc tắt | Phụ huynh của Mia mở báo cáo | Báo cáo chỉ có 8 mục đã chấm; 2 mục bỏ qua không hiện | FR-010;BR-008 |
| AC-020 | — | HQ xóa trống câu Đã dạy nhưng chưa đạt và Lưu | Không lưu; báo nhập câu giải thích cho phụ huynh | VAL-005 |
| AC-021 | Small Wonder bật công tắc; Agape tắt công tắc | Giáo viên hai Brand cùng bỏ qua một mục tiêu | Phụ huynh Small Wonder thấy mục đó với “Not rated”; phụ huynh Agape không thấy | BR-007 |

#### Dependencies (Phụ thuộc)

US-002 (chi tiết Brand); chấm báo cáo tiến bộ (giáo viên bỏ qua mục tiêu kèm lý do); báo cáo gửi phụ huynh.

## 7. Phụ lục

### Phụ lục A. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRS này |
|---|---|
| Thang chấm (rating scale) | Danh sách các mức dùng để chấm mục tiêu (objective). Mỗi Brand thiết lập tối đa một thang chấm. |
| Chi tiết Brand | Màn hình mở khi HQ chọn một Brand từ danh sách Rating scales. Tại đây HQ xem, thêm hoặc sửa thang chấm của Brand. |
| Mức chấm | Một lựa chọn trong thang chấm, ví dụ Beginning, Developing hoặc Proficient. |
| Mục tiêu chưa chấm | Mục tiêu giáo viên bỏ qua khi chấm báo cáo và chọn lý do Chưa dạy hoặc Đã dạy nhưng chưa đạt. |

### Phụ lục B. Điểm cần xác nhận

| # | Nội dung |
|---|---|
| 1 | BR-003 cho phép xóa Brand khi chưa có Centre, lớp hoặc báo cáo đã chấm. BR-005 quy định thang chấm không có thao tác xóa riêng. Tài liệu chưa nói cách xử lý thang khi xóa một Brand đã có thang và đủ điều kiện xóa. |
| 2 | US-002 cho phép bỏ mức và áp dụng thay đổi ngay sau khi lưu. Tài liệu chưa mô tả cách hiển thị trên báo cáo đã chấm nếu mức từng được dùng bị đổi tên hoặc bị bỏ. |
