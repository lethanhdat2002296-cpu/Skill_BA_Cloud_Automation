# Functional Requirements Specification — Portfolio Layouts – CRUD

**Dự án:** Busy Bees Asia SMS · **Module:** SMS — Learning › Learning setup · **Tính năng:** BBA-116 Portfolio layouts – CRUD  
**Mã tài liệu:** FRS-3.4.4.04_Portfolio_Layouts · **Sprint:** 5 · **Phiên bản:** 0.7 · **Trạng thái:** BẢN NHÁP CHỜ XÁC NHẬN · **Ngày:** 13/12/2026  
**Người soạn:** Business Analysis · **Người rà soát:** HaiNguyen · **Người duyệt:** BBA

## 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 01/12/2026 | Business Analysis | Khởi tạo |  |
| 0.6 | 11/12/2026 | Business Analysis | Layout Template theo Brand: thêm, xóa, sửa template; gán lớp sử dụng template. |  |
| 0.7 | 13/12/2026 | Business Analysis | Layout do bên triển khai dựng sẵn theo mẫu của từng Brand; HQ đặt tên, bật/tắt, duyệt và gán layout ở nhiều cấp tới lớp. |  |

**Mức sẵn sàng:** Đã đặc tả User Story, FR, quy tắc, kiểm tra, dữ liệu, tiêu chí nghiệm thu.

## 2. Mục đích và bối cảnh

Bên triển khai dựng sẵn các layout portfolio cho từng Brand theo mẫu portfolio Brand đang dùng, gồm logo, màu, ảnh bìa, font và mascot hoặc hình nền. HQ Admin và HQ Curriculum đặt tên, bật hoặc tắt layout; HQ Curriculum duyệt layout. Layout đã duyệt được gán ở cấp Brand, Centre hoặc lớp; cấp nhỏ hơn được ưu tiên. Đổi layout chỉ áp dụng cho portfolio tạo sau đó. Kỳ của portfolio theo mốc công bố báo cáo tiến bộ. Mọi thao tác đều được lưu log.

## 3. Phạm vi và ranh giới phase

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Danh sách layout theo Brand và bộ lọc; đặt tên, bật, tắt layout; duyệt hoặc từ chối layout; gán layout ở cấp Brand, Centre, lớp; xem layout đang áp dụng của từng lớp; log mọi thao tác. | Thiết kế và dựng layout (bên triển khai thực hiện theo mẫu đã được BBA chốt); làm portfolio của trẻ trên màn Portfolios; lịch công bố báo cáo (BBA-117); checklist template (BBA-114); thang chấm (BBA-115). |

## 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| HQ Admin, HQ Curriculum | Brand được phân quyền. | Đặt tên, bật, tắt layout; gán layout; xem log. |
| HQ Curriculum | Brand được phân quyền. | Duyệt hoặc từ chối layout. |
| Centre Director, giáo viên | Centre hoặc lớp phụ trách. | Làm portfolio của trẻ theo layout đang áp dụng cho lớp; không sửa, không gán layout. |

## 5. Tổng quan tính năng và phân rã chức năng

| Module | Tính năng | Mô tả | User Story |
|---|---|---|---|
| Learning setup | Danh sách layout theo Brand | Xem, lọc layout; đặt tên, bật, tắt layout. | BBA-116: US-001 |
| Learning setup | Duyệt layout | Duyệt hoặc từ chối layout chờ duyệt. | BBA-116: US-002 |
| Learning setup | Gán layout | Gán layout ở cấp Brand, Centre, lớp; xem layout đang áp dụng của từng lớp. | BBA-116: US-003 |

## 6. Yêu cầu chức năng theo User Story

### 6.1 BBA-116: US-001 - Danh sách layout theo Brand

#### User Story

Là HQ Curriculum, tôi muốn xem các layout của từng Brand, đặt tên dễ nhận biết và bật hoặc tắt layout, để chỉ những layout đang dùng mới được chọn khi gán.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Hệ thống hiển thị danh sách layout: Brand, tên layout, trạng thái duyệt, trạng thái bật/tắt, số nơi đang gán. |
| FR-002 | Hệ thống cho phép lọc danh sách theo Brand, trạng thái duyệt và trạng thái bật/tắt. |
| FR-003 | Hệ thống cho phép đặt tên, bật, tắt layout. |
| FR-004 | Mọi thao tác trên layout đều được ghi log. |

#### Functional Flow - Main (Luồng chính)

1. HQ mở Learning › Setup › Portfolio layouts; hệ thống hiển thị danh sách layout (FR-001; BR-001; BR-002).
2. HQ đổi tên một layout rồi Lưu (FR-003; VAL-001).
3. Hệ thống lưu và ghi log (FR-004; BR-004).

#### Functional Flow - Alternative (Luồng thay thế)

1. HQ lọc theo Brand hoặc trạng thái (FR-002).
2. HQ tắt một layout chưa được gán ở đâu; layout chuyển sang Inactive và không còn trong danh sách chọn khi gán (FR-003; BR-003).
3. HQ bật lại một layout Inactive (FR-003; BR-003).

#### Functional Flow - Exception (Luồng ngoại lệ)

1. Xóa trống tên layout: hệ thống chặn lưu (VAL-001).
2. Tắt layout đang được gán: hệ thống chặn (BR-003; VAL-002).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-001 | Quyền: HQ Admin và HQ Curriculum quản lý layout của Brand được phân quyền. Centre Director và giáo viên không sửa, không gán layout. |
| BR-002 | Nguồn layout: bên triển khai dựng sẵn layout cho từng Brand theo mẫu portfolio Brand đang dùng (logo, màu, ảnh bìa, font, mascot hoặc hình nền). HQ không tải file layout lên hệ thống. Layout mới đưa vào ở trạng thái Chờ duyệt. |
| BR-003 | Bật, tắt: chỉ layout đang bật mới có trong danh sách chọn khi gán. Layout đang được gán ở bất kỳ cấp nào thì không tắt được; HQ phải bỏ gán trước. Tắt layout không ảnh hưởng portfolio đã tạo. |
| BR-004 | Log: mọi thao tác đặt tên, bật, tắt, duyệt, từ chối, gán, bỏ gán đều được ghi kèm người thực hiện và thời điểm. |

#### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | Lưu layout khi tên trống. | Hệ thống chặn lưu và đánh dấu trường Tên layout. |
| VAL-002 | Tắt layout đang được gán. | Hệ thống chặn và báo “Layout đang được gán. Bỏ gán trước khi tắt.” |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-116: UI-US-001 - Danh sách layout theo Brand | https://bba-sms-crm.lovable.app/learning/setup?tab=layouts |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Brand / Approval status / Active (bộ lọc) | Chọn | Không | Tất cả | FR-002 | Lọc danh sách. |
| Bảng layout | Bảng | — | — | FR-001 | Cột Brand, Layout name, Approval status, Active, Assigned to, Actions. |
| Layout name | Nhập | Có | Tên bên triển khai đặt | FR-003;VAL-001 | Đổi tên layout. |
| Active | Công tắc | — | Bật | FR-003;BR-003;VAL-002 | Bật hoặc tắt layout. |
| History | Tab | — | Mới nhất trước | FR-004;BR-004 | Thao tác, người thực hiện, thời điểm. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-001 | Lưu layout: Brand, tên, trạng thái duyệt, trạng thái bật/tắt, người duyệt, ngày duyệt. |
| DATA-002 | Lưu log: layout, thao tác, giá trị cũ, giá trị mới, người thực hiện, thời điểm. |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-001 | Small Wonder có 2 layout Đã duyệt, Learning Vision có 1 layout Chờ duyệt | HQ lọc Brand = Small Wonder | Bảng có 2 dòng của Small Wonder với tên, trạng thái duyệt, bật/tắt và số nơi đang gán | FR-001;FR-002;DATA-001 |
| AC-002 | — | HQ đổi tên layout thành “Small Wonder Classic 2027” và Lưu | Danh sách hiện tên mới; log ghi tên cũ, tên mới, người sửa, thời điểm | FR-003;FR-004;BR-004;DATA-002 |
| AC-003 | — | HQ xóa trống tên layout và Lưu | Hệ thống chặn lưu và đánh dấu trường Tên layout | VAL-001 |
| AC-004 | Layout “Small Wonder Bilingual” chưa được gán ở đâu | HQ tắt layout | Layout chuyển sang Inactive; không còn trong danh sách chọn khi gán | FR-003;BR-003 |
| AC-005 | Layout “Small Wonder Classic” đang gán cho Centre Tampines | HQ tắt layout | Hệ thống chặn và báo layout đang được gán | BR-003;VAL-002 |
| AC-006 | Centre Director mở Portfolio layouts | CD tìm thao tác đổi tên, bật, tắt, gán | Màn hình không hiển thị các thao tác này | BR-001 |

#### Dependencies (Phụ thuộc)

Brand (Administration › Organisation); bộ layout bên triển khai dựng theo mẫu đã được BBA chốt.

### 6.2 BBA-116: US-002 - Duyệt layout

#### User Story

Là HQ Curriculum, tôi muốn duyệt layout bên triển khai dựng sẵn trước khi đưa vào dùng, để portfolio gửi phụ huynh đúng thiết kế của Brand.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-005 | Hệ thống hiển thị các layout Chờ duyệt cho người duyệt. |
| FR-006 | Hệ thống cho phép duyệt hoặc từ chối layout Chờ duyệt. |

#### Functional Flow - Main (Luồng chính)

1. HQ Curriculum mở danh sách layout, lọc trạng thái Chờ duyệt (FR-005).
2. HQ Curriculum mở layout, kiểm tra các loại trang rồi chọn Duyệt (FR-006; BR-005).
3. Layout chuyển sang Đã duyệt, lưu người duyệt và ngày duyệt; hệ thống ghi log (FR-006; BR-004; BR-006).

#### Functional Flow - Alternative (Luồng thay thế)

1. HQ Curriculum chọn Từ chối, nhập lý do; layout chuyển sang Từ chối và không gán được. Bên triển khai chỉnh layout rồi đưa lại ở trạng thái Chờ duyệt (FR-006; BR-007; VAL-003).

#### Functional Flow - Exception (Luồng ngoại lệ)

1. Từ chối mà không nhập lý do: hệ thống chặn (VAL-003).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-005 | Người duyệt: HQ Curriculum duyệt layout một bước. |
| BR-006 | Chỉ layout Đã duyệt và đang bật mới gán được. Layout Chờ duyệt hoặc Từ chối không có trong danh sách chọn khi gán. |
| BR-007 | Từ chối: bắt buộc nhập lý do. Layout bị từ chối được bên triển khai chỉnh và đưa lại ở trạng thái Chờ duyệt. |

#### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-003 | Từ chối layout khi chưa nhập lý do. | Hệ thống chặn và yêu cầu nhập lý do. |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-116: UI-US-002 - Duyệt layout | https://bba-sms-crm.lovable.app/learning/setup?tab=layouts |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Approve | Thao tác | — | Chỉ hiện với layout Chờ duyệt | FR-006;BR-005 | Duyệt layout. |
| Reject | Thao tác | — | Chỉ hiện với layout Chờ duyệt | FR-006;BR-007 | Mở hộp thoại nhập lý do. |
| Reason | Nhập | Có khi từ chối | — | BR-007;VAL-003 | Lý do từ chối. |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-007 | Bên triển khai đưa vào layout “Learning Vision Spiral” | HQ Curriculum mở danh sách | Layout ở trạng thái Chờ duyệt; không có trong danh sách chọn khi gán | FR-005;BR-002;BR-006 |
| AC-008 | Như AC-007 | HQ Curriculum Priya chọn Duyệt ngày 13/12/2026 | Layout Đã duyệt, người duyệt Priya, ngày 13/12/2026; layout có trong danh sách chọn khi gán | FR-006;BR-005;BR-006 |
| AC-009 | Như AC-007 | HQ Curriculum chọn Từ chối, nhập lý do “Sai màu viền” | Layout ở trạng thái Từ chối, lưu lý do; không gán được | FR-006;BR-007 |
| AC-010 | Như AC-007 | HQ Curriculum chọn Từ chối mà không nhập lý do | Hệ thống chặn và yêu cầu nhập lý do | VAL-003 |

#### Dependencies (Phụ thuộc)

US-001.

### 6.3 BBA-116: US-003 - Gán layout

#### User Story

Là HQ Curriculum, tôi muốn gán layout cho Brand, Centre hoặc từng lớp, để mỗi lớp dùng đúng layout khi làm portfolio.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-007 | Hệ thống cho phép gán, đổi, bỏ gán layout ở cấp Brand, Centre và lớp. |
| FR-008 | Hệ thống hiển thị layout đang áp dụng cho từng lớp và cấp gán mà lớp đang lấy theo. |

#### Functional Flow - Main (Luồng chính)

1. HQ mở tab Assignments, chọn cấp gán (Brand, Centre hoặc lớp) và đối tượng (FR-007).
2. HQ chọn layout trong danh sách layout Đã duyệt, đang bật của Brand rồi Lưu (FR-007; BR-006; BR-008).
3. Hệ thống lưu, cập nhật layout áp dụng cho các lớp và ghi log (FR-008; BR-004; BR-009).

#### Functional Flow - Alternative (Luồng thay thế)

1. HQ đổi layout ở một cấp; portfolio đã tạo giữ layout cũ, portfolio tạo sau dùng layout mới (FR-007; BR-010).
2. HQ bỏ gán ở cấp lớp; lớp quay về dùng layout của cấp lớn hơn (FR-007; BR-009).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-008 | Cấp gán: Brand, Centre, lớp. Mỗi đối tượng ở mỗi cấp gán tối đa một layout. Chỉ chọn được layout của cùng Brand (BR-006). |
| BR-009 | Ưu tiên: cấp nhỏ hơn được ưu tiên. Lớp dùng layout gán cho lớp; không có thì dùng layout gán cho Centre; không có thì dùng layout gán cho Brand. |
| BR-010 | Đổi layout: chỉ áp dụng cho portfolio tạo sau thời điểm đổi. Portfolio đã tạo giữ layout lúc tạo. |
| BR-011 | Kỳ của portfolio: theo các mốc công bố báo cáo tiến bộ trong lịch công bố của Centre (BBA-117). Mỗi kỳ công bố, portfolio của trẻ dùng layout đang áp dụng cho lớp tại thời điểm tạo. |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-116: UI-US-003 - Gán layout | https://bba-sms-crm.lovable.app/learning/setup?tab=layouts |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Level | Chọn | Có | Brand | FR-007;BR-008 | Brand, Centre hoặc Class. |
| Target | Chọn | Có | — | FR-007;BR-008 | Brand, Centre hoặc lớp được chọn. |
| Layout | Chọn | Có | — | FR-007;BR-006 | Chỉ liệt kê layout Đã duyệt, đang bật của Brand. |
| Bảng layout áp dụng | Bảng | — | — | FR-008;BR-009 | Cột Class, Centre, Layout, Inherited from (Brand / Centre / Class). |
| Remove | Thao tác | — | — | FR-007;BR-009 | Bỏ gán; lớp quay về cấp lớn hơn. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-003 | Lưu phép gán: cấp, đối tượng, layout, người gán, thời điểm gán. Portfolio lưu layout tại thời điểm tạo. |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-011 | Small Wonder có các Centre Tampines, Bukit Timah | HQ gán “Small Wonder Classic” cho Brand Small Wonder | Mọi lớp của Tampines và Bukit Timah dùng Small Wonder Classic, cột Inherited from là Brand | FR-007;FR-008;BR-008;BR-009 |
| AC-012 | Như AC-011 | HQ gán “Small Wonder Bilingual” cho Centre Bukit Timah | Các lớp của Bukit Timah dùng Small Wonder Bilingual (Inherited from: Centre); lớp của Tampines vẫn dùng Small Wonder Classic | BR-009 |
| AC-013 | Như AC-012 | HQ gán “Small Wonder Classic” cho lớp K2 Sunbeams ở Bukit Timah | K2 Sunbeams dùng Small Wonder Classic (Inherited from: Class); các lớp khác của Bukit Timah vẫn dùng Small Wonder Bilingual | BR-009;DATA-003 |
| AC-014 | Như AC-013 | HQ bỏ gán ở lớp K2 Sunbeams | K2 Sunbeams quay về dùng Small Wonder Bilingual của Centre | FR-007;BR-009 |
| AC-015 | Lớp Meadow đã có portfolio kỳ Term 1 dùng Small Wonder Classic | HQ đổi layout của Brand sang “Small Wonder 2027” | Portfolio Term 1 của Meadow giữ Small Wonder Classic; portfolio tạo sau dùng Small Wonder 2027 | BR-010 |
| AC-016 | Lịch công bố Tampines 2026 loại Termly có 4 kỳ | Giáo viên tạo portfolio cho trẻ lớp K2 Sunbeams | Portfolio gắn với kỳ công bố hiện tại (ví dụ Term 3) và dùng layout đang áp dụng cho lớp | BR-011 |
| AC-017 | Layout “Learning Vision Spiral” đang Chờ duyệt | HQ mở danh sách chọn layout khi gán cho Learning Vision | Layout không có trong danh sách | BR-006 |
| AC-018 | HQ Priya gán Small Wonder Bilingual cho Bukit Timah lúc 10:00 ngày 13/12/2026 | HQ mở History | Log có dòng Gán · Bukit Timah · Small Wonder Bilingual · Priya · 10:00 | BR-004;DATA-002 |

#### Dependencies (Phụ thuộc)

US-001; US-002; Centre, lớp (Administration › Organisation); lịch công bố báo cáo (BBA-117); màn Portfolios.

## 7. Phụ lục

### Phụ lục A. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRS này |
|---|---|
| Layout | Bộ thiết kế portfolio của một Brand do bên triển khai dựng theo mẫu Brand đang dùng: các loại trang, logo, màu, ảnh bìa, font, mascot hoặc hình nền. |
| Cấp gán | Brand, Centre hoặc lớp được gán layout. Cấp nhỏ hơn được ưu tiên. |
| Layout áp dụng | Layout lớp đang dùng khi tạo portfolio, xác định theo thứ tự ưu tiên lớp, Centre, Brand. |
| Kỳ của portfolio | Kỳ công bố báo cáo tiến bộ trong lịch công bố của Centre (BBA-117). |
