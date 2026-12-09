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

HQ Admin và HQ Curriculum quản lý danh sách thang chấm theo Brand trên màn Rating scales. Khi thêm mới, HQ chọn Brand và nhập thông tin thang chấm gồm tên thang và các mức. Chọn một thang để mở màn chi tiết, nơi HQ sửa tên thang, thêm, sửa, xóa các mức, xem lịch sử và cấu hình hiển thị mục tiêu chưa chấm cho phụ huynh. Mỗi Brand có tối đa một thang chấm dùng chung cho các lớp thuộc Brand. Cấu hình có hiệu lực khi lưu thành công, không qua bước duyệt, và hệ thống ghi lại lịch sử thao tác.

## 3. Phạm vi triển khai

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Danh sách thang chấm theo Brand và bộ lọc. Thêm thang chấm cho Brand. Chi tiết thang chấm: sửa tên thang; thêm, sửa, xóa, sắp xếp mức chấm; xem lịch sử. Cấu hình hiển thị mục tiêu chưa chấm cho phụ huynh. Mỗi mức chấm có tên, thứ tự hiển thị và có thể có ký hiệu in kèm số lần lặp. | Thêm, sửa, xóa Brand (quản lý ở Administration › Organisation). Chấm mục tiêu, tạo báo cáo PDF cho phụ huynh, Checklist Template, Portfolio Layout và luồng duyệt khi thêm hoặc sửa thang chấm. |

## 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| HQ Admin, HQ Curriculum | Trong phạm vi Brand được phân quyền. | Thêm thang chấm cho Brand; sửa thang chấm và các mức; cấu hình hiển thị cho phụ huynh. |
| Centre Director, giáo viên | Trong phạm vi Centre hoặc lớp phụ trách. | Dùng thang chấm khi chấm báo cáo trong phạm vi Centre hoặc lớp phụ trách. Quyền chỉnh sửa thuộc HQ Admin và HQ Curriculum. |

## 5. Tổng quan tính năng và phân rã chức năng

| Module | Tính năng | Mô tả | User Story |
|---|---|---|---|
| Learning setup | Danh sách thang chấm theo Brand | Xem, lọc danh sách thang chấm theo Brand; thêm thang chấm; mở chi tiết. | BBA-115: US-001 |
| Learning setup | Chi tiết thang chấm và lịch sử thao tác | Sửa tên thang; thêm, sửa, xóa, sắp xếp mức chấm; xem lịch sử. | BBA-115: US-002 |
| Learning setup | Hiển thị mục tiêu chưa chấm cho phụ huynh | Câu giải thích cho hai lý do bỏ qua; công tắc hiện hoặc ẩn mục tiêu chưa chấm theo Brand. | BBA-115: US-003 |

## 6. Yêu cầu chức năng theo User Story

### 6.1 BBA-115: US-001 - Danh sách thang chấm theo Brand

#### User Story

Là HQ Curriculum, tôi muốn xem và lọc danh sách thang chấm của các Brand và thêm thang chấm cho Brand chưa có, để mỗi Brand có thang dùng khi chấm báo cáo.

Thang chấm là cả bộ mức đánh giá của một Brand. Mức chấm là một lựa chọn trong bộ đó, chẳng hạn Beginning, Developing hoặc Proficient.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Hệ thống hiển thị danh sách thang chấm. Mỗi dòng gồm Brand, Tên thang chấm và Thao tác. |
| FR-002 | HQ lọc danh sách theo Brand. |
| FR-003 | HQ thêm thang chấm: chọn Brand, nhập tên thang chấm và các mức (tên mức, ký hiệu in, số lần lặp ký hiệu, thứ tự) rồi lưu. |
| FR-004 | Khi HQ chọn Sửa trên một dòng, hệ thống mở chi tiết thang chấm đó (US-002). |

#### Functional Flow - Main (Luồng chính)

1. HQ mở Learning › Setup › Rating scales. Hệ thống hiển thị danh sách thang chấm (FR-001; BR-001).
2. HQ chọn Thêm thang chấm, chọn Brand, nhập tên thang, chọn Thêm mức cho từng mức và sắp xếp theo thứ tự hiển thị; nhập tên từng mức và ký hiệu in nếu cần (FR-003; BR-002; BR-003; VAL-001; VAL-002).
3. HQ chọn Lưu. Thang chấm xuất hiện trong danh sách và có hiệu lực ngay (FR-001; FR-003).

#### Functional Flow - Alternative (Luồng thay thế)

1. HQ chọn Brand ở bộ lọc; danh sách chỉ còn thang chấm của Brand đó (FR-002).
2. HQ chọn Sửa trên một dòng để mở chi tiết thang chấm (FR-004).

#### Functional Flow - Exception (Luồng ngoại lệ)

1. Thiếu Brand, tên thang, chưa có mức nào hoặc có mức chưa nhập tên: hệ thống chặn lưu (VAL-001).
2. Brand đã có thang chấm: hệ thống chặn tạo thang thứ hai và hướng dẫn HQ sửa thang hiện có (VAL-002).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-001 | HQ Admin và HQ Curriculum có quyền thiết lập thang chấm. Centre Director và giáo viên chỉ sử dụng thang chấm khi chấm báo cáo. |
| BR-002 | Mỗi Brand có tối đa một thang chấm. Các lớp thuộc Brand dùng chung thang đó ở mọi Centre và Level. Danh sách Brand khi thêm thang lấy từ Brand có sẵn trên SMS và chỉ gồm Brand chưa có thang chấm. |
| BR-003 | Thang chấm phải có ít nhất một mức; không giới hạn số mức tối đa. Tên mức là bắt buộc. Ký hiệu in là tùy chọn, số lần lặp mặc định là 1; nếu bỏ trống ký hiệu, bản in dùng tên mức. |

#### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | Lưu thang chấm thiếu Brand, thiếu tên thang, chưa có mức nào hoặc có mức chưa nhập tên. | Hệ thống chặn lưu và đánh dấu nội dung cần bổ sung. |
| VAL-002 | Thêm thang cho Brand đã có thang chấm. | Hệ thống chặn tạo và báo “Brand đã có thang chấm. Sửa thang hiện có.” |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-115: UI-US-001 - Danh sách thang chấm theo Brand | https://bba-sms-crm.lovable.app/learning/setup?tab=scales |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Bộ lọc Brand | Chọn | Không | Tất cả | FR-002 | Lọc danh sách theo Brand. |
| Bảng thang chấm | Bảng | — | Sắp theo Brand | FR-001;BR-001 | Cột Brand, Tên thang chấm, Thao tác (Sửa). |
| Thêm thang chấm | Thao tác | — | — | FR-003;VAL-002 | Mở biểu mẫu thêm thang. |
| Brand | Chọn | Có | — | FR-003;BR-002;VAL-001 | Chỉ liệt kê Brand chưa có thang chấm. |
| Tên thang | Nhập | Có | — | FR-003;VAL-001 | Ví dụ 3-point developmental scale. |
| Các mức chấm | Nhập và sắp xếp | Tên: Có | Số lần lặp ký hiệu mặc định là 1 | FR-003;BR-003;VAL-001 | HQ thêm, bỏ hoặc đổi thứ tự các mức. Nhập tên cho từng mức. Ký hiệu in là tùy chọn. Bản in dùng tên mức nếu ô ký hiệu trống. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-001 | Lưu thang chấm: Brand, tên thang, người tạo, thời điểm tạo. Với mỗi mức, lưu thứ tự hiển thị, tên mức, ký hiệu in và số lần lặp ký hiệu. |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-001 | Small Wonder có thang 3-point developmental scale; Agape có thang Agape developmental scale | HQ mở Rating scales | Bảng có 2 dòng: Small Wonder · 3-point developmental scale; Agape · Agape developmental scale; mỗi dòng có thao tác Sửa | FR-001;DATA-001 |
| AC-002 | Như AC-001 | HQ chọn Brand Agape ở bộ lọc | Bảng chỉ còn dòng Agape | FR-002 |
| AC-003 | Bright Path chưa có thang chấm | HQ thêm thang cho Bright Path với ba mức Beginning, Developing, Proficient rồi Lưu | Dòng Bright Path xuất hiện trong bảng; thang có hiệu lực ngay | FR-003;BR-003;DATA-001 |
| AC-004 | Small Wonder đã có thang chấm | HQ mở Thêm thang chấm | Danh sách Brand không có Small Wonder | BR-002;VAL-002 |
| AC-005 | — | HQ thêm thang, để trống tên mức 2 và Lưu | Hệ thống chặn lưu và báo tên mức là trường bắt buộc | VAL-001 |
| AC-006 | Agape có mức Beginning ký hiệu ✿, số lần lặp 1; Developing ✿, số lần lặp 2 | In báo cáo của trẻ thuộc Agape | Beginning in ✿, Developing in ✿✿ | BR-003 |
| AC-007 | Small Wonder có thang 3 mức chưa đặt ký hiệu | In báo cáo | Bản in hiển thị tên mức Beginning, Developing, Proficient | BR-003 |
| AC-008 | Centre Director mở Rating scales | CD tìm thao tác Thêm thang chấm hoặc Sửa | Màn hình không hiển thị thao tác thêm hoặc sửa. | BR-001 |

#### Dependencies (Phụ thuộc)

Brand trên SMS (Administration › Organisation); US-002.

### 6.2 BBA-115: US-002 - Chi tiết thang chấm và lịch sử thao tác

#### User Story

Là HQ Curriculum, tôi muốn sửa thang chấm của một Brand, thêm, sửa, xóa các mức tùy ý và biết ai đã thay đổi vào lúc nào.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-005 | Chi tiết thang chấm hiển thị Brand, tên thang và các mức (thứ tự, tên mức, ký hiệu in, số lần lặp). |
| FR-006 | HQ sửa tên thang; thêm, sửa, xóa mức và sắp xếp lại thứ tự. Thay đổi có hiệu lực ngay khi lưu, không qua bước duyệt. |
| FR-007 | Hệ thống ghi lịch sử khi HQ thêm thang chấm, sửa thang chấm hoặc các mức và khi HQ sửa cấu hình hiển thị cho phụ huynh. Mỗi dòng hiển thị thao tác, người thực hiện và thời điểm. |

#### Functional Flow - Main (Luồng chính)

1. HQ chọn Sửa trên một dòng của danh sách; hệ thống mở chi tiết thang chấm (FR-004; FR-005).
2. HQ đổi tên thang; thêm, sửa, xóa mức hoặc sắp xếp lại rồi chọn Lưu (FR-006; BR-003; BR-004; VAL-003).
3. Hệ thống lưu, áp dụng ngay và ghi lịch sử (FR-006; FR-007; BR-005).

#### Functional Flow - Alternative (Luồng thay thế)

1. Xem lịch sử: HQ mở Lịch sử thao tác từ màn Rating scales để xem lịch sử chung, hoặc từ chi tiết thang chấm để xem lịch sử của thang đó. Hệ thống xếp thao tác mới nhất lên đầu (FR-007; BR-005).

#### Functional Flow - Exception (Luồng ngoại lệ)

1. Lưu khi thiếu tên thang, xóa hết mức hoặc có mức chưa nhập tên: hệ thống chặn lưu (VAL-003).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-004 | HQ thêm, sửa, xóa mức tùy ý, miễn thang còn ít nhất một mức (BR-003). Màn chi tiết không có thao tác xóa cả thang. |
| BR-005 | Mỗi thao tác thêm thang, sửa thang, sửa mức hoặc sửa cấu hình hiển thị cho phụ huynh đều được ghi kèm người thực hiện và thời điểm. |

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
| Lưu | Thao tác | — | — | FR-006 | Thang chấm có hiệu lực ngay sau khi lưu thành công. |
| Lịch sử thao tác | Danh sách | — | Mới nhất trước | FR-007;BR-005 | Thao tác, người thực hiện, thời điểm. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-002 | Lịch sử lưu thang chấm, thao tác, người thực hiện và thời điểm. |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-009 | Agape có thang dùng mức Proficient | HQ đổi tên mức 3 thành Achieved, thêm mức 4 Exceeding và Lưu | Thang hiển thị bốn mức, gồm Achieved và Exceeding. Thay đổi có hiệu lực ngay sau khi lưu. | FR-006;BR-004 |
| AC-010 | Small Wonder có 3 mức | HQ xóa mức Developing và Lưu | Thang còn 2 mức Beginning, Proficient | FR-006;BR-004 |
| AC-011 | Thang chỉ còn 1 mức | HQ xóa mức đó và Lưu | Hệ thống chặn lưu và báo thang cần ít nhất một mức | BR-003;VAL-003 |
| AC-012 | Small Wonder đã có thang chấm | HQ chọn Sửa trên dòng Small Wonder | Mở chi tiết thang của Small Wonder; không có thao tác xóa cả thang; Brand chỉ hiển thị, không đổi được | FR-004;FR-005;BR-004 |
| AC-013 | Priya thêm thang lúc 10:00 và Minh sửa thang lúc 11:00 ngày 02/12/2026 | HQ mở lịch sử trên màn Rating scales. | Lịch sử lần lượt hiển thị Sửa thang (Minh, 11:00) và Thêm thang (Priya, 10:00). | FR-007;BR-005;DATA-002 |

#### Dependencies (Phụ thuộc)

US-001; báo cáo tiến bộ sử dụng cách hiển thị của từng mức đã cấu hình.

### 6.3 BBA-115: US-003 - Hiển thị mục tiêu chưa chấm cho phụ huynh

#### User Story

Là HQ Curriculum, tôi muốn đặt câu giải thích cho các mục tiêu giáo viên bỏ qua và chọn có cho phụ huynh thấy các mục tiêu này hay không, để phụ huynh hiểu vì sao một mục tiêu chưa có mức chấm.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-008 | Trong chi tiết thang chấm của Brand, mục “Hiển thị cho phụ huynh” có hai câu giải thích: một câu cho lý do Chưa dạy (Not taught yet), một câu cho lý do Đã dạy nhưng chưa đạt (Taught but not achieved). HQ sửa và lưu hai câu này. |
| FR-009 | Mục “Hiển thị cho phụ huynh” có công tắc “Hiện mục tiêu chưa chấm cho phụ huynh” (Show goals with no rating yet to parents as “Not rated”). HQ bật hoặc tắt; thay đổi có hiệu lực ngay khi lưu. |
| FR-010 | Công tắc bật: mục tiêu giáo viên bỏ qua hiện trên báo cáo gửi phụ huynh với nhãn “Not rated” kèm câu giải thích theo lý do giáo viên chọn. Công tắc tắt: mục tiêu bị bỏ qua không hiện trên báo cáo gửi phụ huynh. |

#### Functional Flow - Main (Luồng chính)

1. HQ Curriculum mở chi tiết thang chấm, mục Hiển thị cho phụ huynh (FR-008; FR-009; BR-006).
2. HQ Curriculum sửa hai câu giải thích nếu cần, bật hoặc tắt công tắc rồi chọn Lưu (FR-008; FR-009; VAL-004).
3. Hệ thống lưu cấu hình và ghi lịch sử (FR-007; DATA-003).
4. Khi giáo viên bỏ qua một mục tiêu và chọn lý do, báo cáo gửi phụ huynh hiển thị theo cấu hình của Brand (FR-010; BR-007).

#### Functional Flow - Exception (Luồng ngoại lệ)

1. Câu giải thích để trống: không lưu (VAL-004).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-006 | Cấu hình hiển thị cho phụ huynh đặt một lần cho cả Brand, không theo thang chấm hay từng mức chấm. |
| BR-007 | Cấu hình chỉ áp dụng cho mục tiêu giáo viên bỏ qua kèm lý do. Mục tiêu đã chấm một mức luôn hiện cho phụ huynh, công tắc không ẩn được. |
| BR-008 | Mặc định công tắc tắt. Câu giải thích mặc định là “Coming up later” cho lý do Chưa dạy và “Still working on it” cho lý do Đã dạy nhưng chưa đạt. Hai câu mặc định được đánh dấu “Chờ BBA xác nhận” cho đến khi Busy Bees xác nhận. |

#### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-004 | Lưu khi một trong hai câu giải thích để trống. | Không lưu; báo “Nhập câu giải thích cho phụ huynh”. |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-115: UI-US-003 - Chi tiết thang chấm: hiển thị cho phụ huynh | https://bba-sms-crm.lovable.app/learning/setup?tab=scales |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Câu giải thích: Chưa dạy | Nhập | Có | “Coming up later” | FR-008;BR-008;VAL-004 | Câu phụ huynh đọc khi giáo viên bỏ qua mục tiêu với lý do Chưa dạy. |
| Câu giải thích: Đã dạy nhưng chưa đạt | Nhập | Có | “Still working on it” | FR-008;BR-008;VAL-004 | Câu phụ huynh đọc khi giáo viên bỏ qua mục tiêu với lý do Đã dạy nhưng chưa đạt. |
| Nhãn Chờ BBA xác nhận | Nhãn | — | Hiện cạnh câu mặc định | BR-008 | Cho biết câu mặc định chưa được Busy Bees xác nhận. |
| Hiện mục tiêu chưa chấm cho phụ huynh | Công tắc | — | Tắt | FR-009;FR-010;BR-006;BR-007 | Bật thì mục tiêu bị bỏ qua hiện với nhãn “Not rated”; tắt thì ẩn. |
| Lưu | Thao tác | — | — | FR-008;FR-009 | Có hiệu lực ngay. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-003 | Hệ thống lưu cấu hình hiển thị cho phụ huynh theo Brand: hai câu giải thích, trạng thái công tắc, người sửa, thời điểm sửa. |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-014 | Small Wonder chưa đổi cấu hình hiển thị cho phụ huynh | HQ mở chi tiết thang chấm của Small Wonder | Mục Hiển thị cho phụ huynh có “Coming up later”, “Still working on it” kèm nhãn Chờ BBA xác nhận; công tắc tắt | FR-008;FR-009;BR-008 |
| AC-015 | — | HQ đổi câu Chưa dạy thành “We will cover this next term” và Lưu | Câu mới được lưu; lịch sử ghi người sửa và thời điểm | FR-008;FR-007;DATA-003 |
| AC-016 | Công tắc của Small Wonder bật; báo cáo của Mia có 10 mục tiêu: 8 mục đã chấm, 2 mục bỏ qua với lý do Chưa dạy | Phụ huynh của Mia mở báo cáo | Báo cáo có 10 mục; 2 mục bỏ qua hiện “Not rated” kèm “Coming up later” | FR-010;BR-007 |
| AC-017 | Như AC-016 nhưng công tắc tắt | Phụ huynh của Mia mở báo cáo | Báo cáo chỉ có 8 mục đã chấm; 2 mục bỏ qua không hiện | FR-010;BR-007 |
| AC-018 | — | HQ xóa trống câu Đã dạy nhưng chưa đạt và Lưu | Không lưu; báo nhập câu giải thích cho phụ huynh | VAL-004 |
| AC-019 | Small Wonder bật công tắc; Agape tắt công tắc | Giáo viên hai Brand cùng bỏ qua một mục tiêu | Phụ huynh Small Wonder thấy mục đó với “Not rated”; phụ huynh Agape không thấy | BR-006 |

#### Dependencies (Phụ thuộc)

US-002 (chi tiết thang chấm); chấm báo cáo tiến bộ (giáo viên bỏ qua mục tiêu kèm lý do); báo cáo gửi phụ huynh.

## 7. Phụ lục

### Phụ lục A. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRS này |
|---|---|
| Thang chấm (rating scale) | Danh sách các mức dùng để chấm mục tiêu (objective). Mỗi Brand thiết lập tối đa một thang chấm. |
| Chi tiết thang chấm | Màn hình mở khi HQ chọn Sửa trên một dòng của danh sách Rating scales. Tại đây HQ sửa thang chấm, xem lịch sử và cấu hình hiển thị cho phụ huynh. |
| Mức chấm | Một lựa chọn trong thang chấm, ví dụ Beginning, Developing hoặc Proficient. |
| Mục tiêu chưa chấm | Mục tiêu giáo viên bỏ qua khi chấm báo cáo và chọn lý do Chưa dạy hoặc Đã dạy nhưng chưa đạt. |

### Phụ lục B. Điểm cần xác nhận

| # | Nội dung |
|---|---|
| 1 | HQ được xóa mức tùy ý và thay đổi áp dụng ngay. Tài liệu chưa mô tả cách hiển thị trên báo cáo đã chấm nếu mức từng được dùng bị đổi tên hoặc bị xóa. |
