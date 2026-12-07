# Functional Requirements Specification — Checklist Templates – CRUD

**Dự án:** Busy Bees Asia SMS · **Module:** SMS — Learning › Learning setup · **Tính năng:** BBA-114 Checklist templates – CRUD  
**Mã tài liệu:** FRS-3.4.4.01_Checklist_Templates · **Sprint:** 5 · **Phiên bản:** 0.4 · **Trạng thái:** BẢN NHÁP CHỜ XÁC NHẬN · **Ngày:** 07/12/2026  
**Người soạn:** Business Analysis · **Người review:** HaiNguyen · **Người duyệt:** BBA

## 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 01/12/2026 | Business Analysis | Khởi tạo |  |

**Mức sẵn sàng:** Bản nháp đã có User Story, yêu cầu chức năng, quy tắc nghiệp vụ, quy tắc kiểm tra, yêu cầu dữ liệu và tiêu chí nghiệm thu.

## 2. Mục đích và bối cảnh

Tài liệu đặc tả việc quản lý checklist template trên SMS: HQ Admin, HQ Curriculum xem danh sách template; thêm mới bằng import theo file mẫu, xóa template sau khi được duyệt; publish template với ngày hiệu lực; quản lý domain, sub-domain, objective của template và copy template sang năm sau; khai báo Centre áp dụng template; hệ thống lưu phiên bản và log.

## 3. Phạm vi và ranh giới phase

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Danh sách template, lọc theo Brand, Level, Language, Year, trạng thái; thêm mới bằng import theo file mẫu; publish với ngày hiệu lực, thay thế bản chờ hiệu lực, cảnh báo khi đã có báo cáo trong kỳ; xóa template Draft hoặc Scheduled qua bước duyệt; thêm, sửa, xóa domain, sub-domain, objective; điều chỉnh thứ tự; copy sang năm sau kèm Centre áp dụng; khai báo Centre áp dụng template, thêm hoặc bỏ Centre; tự động chép Centre áp dụng sang bản nháp; phiên bản; log. | Thang chấm (BBA-115); portfolio layout (BBA-116); lịch báo cáo (BBA-117); năm học và kỳ (Learning setup › Academic year & terms); chấm báo cáo tiến bộ (SRS LRN 5.1). |

## 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| HQ Admin, HQ Curriculum | Theo brand. | Import, publish template; gửi yêu cầu xóa template; quản lý domain, sub-domain, objective; khai báo Centre áp dụng (SRS LRN BR-LRN-001). |
| Người duyệt | Theo brand. | Duyệt hoặc từ chối yêu cầu xóa template. |
| Centre Director, giáo viên | Centre, lớp của mình. | Dùng template đang áp dụng khi chấm báo cáo; không sửa được (SRS LRN BR-LRN-001). |

## 5. Tổng quan tính năng và phân rã chức năng

| Module | Tính năng | Mô tả | User Story |
|---|---|---|---|
| Learning setup | Danh sách, import, publish và xóa template | Lọc danh sách; import theo file mẫu; publish với ngày hiệu lực; xóa Draft hoặc Scheduled qua bước duyệt. | BBA-114: US-001 |
| Learning setup | Quản lý domain, sub-domain, objective | Thêm, sửa, xóa domain, sub-domain, objective; điều chỉnh thứ tự; copy sang năm sau. | BBA-114: US-002 |
| Learning setup | Áp dụng template cho Centre | Thêm hoặc xóa Centre áp dụng; không xóa Centre đã có lớp chấm điểm. | BBA-114: US-003 |
| Learning setup | Phiên bản và log | Phiên bản; thao tác, người thực hiện, thời điểm. | BBA-114: US-004 |

## 6. Yêu cầu chức năng theo User Story

### 6.1 BBA-114: US-001 - Danh sách, import, publish và xóa template

#### User Story

Là HQ Curriculum, tôi muốn xem danh sách checklist template, thêm template bằng file import, publish và xóa template không còn dùng, để chỉ template đã publish và đến ngày hiệu lực mới được dùng để báo cáo.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Hệ thống phải hiển thị danh sách template: Brand, Level, Language, Year, phiên bản, trạng thái (Draft, Scheduled, Published, Expired), số objective. |
| FR-002 | Hệ thống phải cho lọc theo Brand, Level, Language, Year, trạng thái. |
| FR-003 | Hệ thống cho tải file mẫu và import template: chọn Brand, Level, Language, Year; Nếu template của Brand, Level, Language, Year đã chọn đang có Draft, hệ thống hỏi xác nhận rồi ghi đè Draft đó; nếu chưa có Draft, hệ thống tạo Draft mới. Import không làm thay đổi bản Scheduled hoặc Published. |
| FR-004 | Khi tạo một Draft (import, copy sang năm sau hoặc Edit as a new draft) cho Brand, Level, Language đã có template, hệ thống tự động chép danh sách Centre áp dụng của template gần nhất sang Draft để HQ không phải chọn lại. HQ có thể sửa danh sách này trước khi publish. |
| FR-005 | Hệ thống phải cho publish Draft. HQ phải nhập ngày hiệu lực (Effective from), không có giá trị mặc định. Nếu ngày hiệu lực là hôm nay, template chuyển sang Published và áp dụng ngay. Nếu ngày hiệu lực ở tương lai, template chuyển sang Scheduled và tự chuyển sang Published vào ngày hiệu lực (Prototype; Scope BA). |
| FR-006 | Trước khi hoàn tất publish, hệ thống kiểm tra và thông báo cho HQ trong các trường hợp:<br>• Đang có bản Scheduled khác: hỏi có thay thế bản Scheduled đó không.<br>• Template đang áp dụng đã có báo cáo được nộp trong kỳ báo cáo đang mở: thông báo số báo cáo đã nộp và yêu cầu xác nhận.<br>• Chưa có báo cáo nào được nộp trong kỳ: publish không cần cảnh báo thêm (Scope BA). |
| FR-007 | Hệ thống cho HQ gửi yêu cầu xóa template ở trạng thái Draft hoặc Scheduled. Yêu cầu phải được người duyệt duyệt thì template mới bị xóa; từ chối thì template giữ nguyên (Scope BA). |
| FR-008 | Với template Scheduled, yêu cầu xóa chỉ có hiệu lực khi được duyệt trước ngày hiệu lực. Đến ngày hiệu lực mà yêu cầu chưa được duyệt, yêu cầu hết hiệu lực, template chuyển sang Published như bình thường; người duyệt duyệt sau thời điểm đó không có hiệu lực (Scope BA). |

#### Functional Flow - Main (Luồng chính)

1. HQ Curriculum mở Learning › Setup › Checklist templates và lọc theo Brand, Level, Language, Year, trạng thái (FR-001; FR-002; BR-001; BR-002).
2. HQ Curriculum tải file mẫu, điền và import, chọn Brand, Level, Language, Year (FR-003; BR-003; VAL-001).
3. Hệ thống tạo template Draft; nếu Brand, Level, Language đã có template thì chép Centre áp dụng sang Draft (FR-003; FR-004; BR-004; BR-011).
4. HQ Curriculum chỉnh domain, sub-domain, objective trên Draft nếu cần (US-002).
5. HQ Curriculum chọn Publish và nhập ngày hiệu lực (FR-005; BR-008; VAL-003).
6. Hệ thống kiểm tra Centre áp dụng, nội dung template và các cảnh báo trước khi publish (FR-006; BR-010; VAL-002; VAL-004).
7. Hệ thống chuyển template sang Published nếu ngày hiệu lực là hôm nay, hoặc sang Scheduled nếu ngày hiệu lực ở tương lai (FR-005; BR-007; BR-009).

#### Functional Flow - Alternative (Luồng thay thế)

1. Import khi template đang có Draft: hệ thống hỏi xác nhận; HQ xác nhận thì objective của Draft được thay bằng nội dung file (FR-003; BR-006).
2. Template đang có bản Scheduled: import tạo hoặc ghi đè Draft riêng, không đụng tới bản Scheduled (FR-003; BR-006).
3. Publish khi đang có bản Scheduled: HQ chọn thay thế thì bản Scheduled cũ bị bỏ, Draft trở thành Scheduled mới (FR-006; BR-007).
4. Xóa template: HQ chọn Xóa trên template Draft hoặc Scheduled; hệ thống tạo yêu cầu xóa ở trạng thái Chờ duyệt. Người duyệt duyệt thì template không còn trong danh sách; từ chối thì template giữ nguyên (FR-007; BR-012).
5. Yêu cầu xóa template Scheduled chưa được duyệt đến ngày hiệu lực: yêu cầu hết hiệu lực, template chuyển sang Published (FR-008; BR-013).

#### Functional Flow - Exception (Luồng ngoại lệ)

1. File có dòng thiếu Domain hoặc Objective, hoặc sai cột so với file mẫu: báo lỗi theo từng dòng, không tạo template (VAL-001).
2. Publish mà chưa có Centre áp dụng: không hoàn tất publish (VAL-002).
3. Thiếu ngày hiệu lực hoặc ngày hiệu lực trước hôm nay: không publish (VAL-003).
4. Template Published hoặc Expired: không có thao tác xóa (BR-012).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-001 | Checklist template do HQ Admin, HQ Curriculum thiết lập theo brand; Centre và giáo viên không sửa được (SRS LRN BR-LRN-001). |
| BR-002 | Mỗi template thuộc một brand, một level, một ngôn ngữ, một năm. Tiếng Trung, tiếng Mã Lai là template riêng với domain và objective riêng, không phải bản dịch tiếng Anh. |
| BR-003 | File import phải theo file mẫu: mỗi dòng một objective, gồm Domain, Sub-domain (tùy chọn), Objective. |
| BR-004 | Template mới import, mới copy hoặc đang sửa ở trạng thái Draft; Draft chưa được dùng để lên báo cáo. |
| BR-005 | Chỉ template Published được dùng để báo cáo; template Published áp dụng cho mọi lớp của level ở các Centre áp dụng (US-003). Template Draft và Scheduled không được dùng. |
| BR-006 | Mỗi template (Brand, Level, Language, Year) có tối đa một Draft tại một thời điểm. Import ghi đè đúng Draft đó; không tạo thêm Draft thứ hai (Scope BA). |
| BR-007 | Mỗi template có tối đa một Draft, tối đa một Scheduled và đúng một Published đang áp dụng; các bản Expired được giữ để tra cứu và không sửa, không xóa. Bản Scheduled không sửa được; muốn thay đổi thì tạo Draft mới và publish để thay thế (Scope BA). |
| BR-008 | Ngày hiệu lực do HQ nhập khi publish, không có giá trị mặc định, kể cả template copy từ năm trước, và không được trước hôm nay (Scope BA; Prototype). |
| BR-009 | Vào ngày hiệu lực, hệ thống tự chuyển bản Scheduled sang Published và bản Published cũ sang Expired. Template publish lần đầu với ngày hiệu lực ở tương lai chưa được dùng cho đến ngày đó; trường hợp này xem như tạo mới và không hiển thị cảnh báo ở màn Progress reports (Scope BA). |
| BR-010 | Báo cáo đã bắt đầu giữ phiên bản đã dùng để chấm; ngày hiệu lực có thể rơi vào bất kỳ ngày nào, kể cả trong kỳ nhập báo cáo. Báo cáo chưa bắt đầu dùng bản Published tại thời điểm bắt đầu (SRS LRN BR-LRN-004; Scope BA). |
| BR-011 | Danh sách Centre áp dụng của Draft được chép từ template gần nhất cùng Brand, Level, Language; Draft có danh sách riêng, sửa Draft không đổi danh sách của bản đang áp dụng (Scope BA). |
| BR-012 | Chỉ xóa được template Draft hoặc Scheduled; template Published và Expired không có thao tác xóa. Mọi yêu cầu xóa phải được duyệt mới có hiệu lực; trong lúc chờ duyệt, template giữ nguyên trạng thái (Scope BA). |
| BR-013 | Yêu cầu xóa template Scheduled phải được duyệt trước ngày hiệu lực. Nếu đến ngày hiệu lực mà chưa được duyệt, yêu cầu hết hiệu lực và người duyệt không duyệt được nữa (Scope BA). |

#### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | Dòng thiếu Domain hoặc Objective, hoặc file sai cột so với file mẫu. | Báo lỗi theo từng dòng, không tạo template (SRS LRN 2.1). |
| VAL-002 | Publish template chưa có Centre áp dụng nào. | Cảnh báo “Chọn ít nhất một Centre áp dụng”; không hoàn tất publish cho đến khi chọn Centre (Scope BA). |
| VAL-003 | Publish thiếu ngày hiệu lực, hoặc ngày hiệu lực trước hôm nay. | Không publish; báo “Chọn ngày hiệu lực từ hôm nay trở đi”. |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-114: UI-US-001 - Danh sách, import, publish và xóa template | https://bba-sms-crm.lovable.app/learning/setup?tab=checklists |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Brand / Level / Language / Year / Trạng thái | Bộ lọc | Không | — | FR-002;BR-002 | Language: English, Chinese, Malay. |
| Trạng thái, phiên bản, số objective | Hiển thị | — | — | FR-001 | Ví dụ Published · v3 · 15 objectives. |
| Import from Excel | Hộp thoại | — | — | FR-003;BR-003;VAL-001 | Download sample file; tải file; The file sets the order outright; xác nhận ghi đè khi đang có Draft. |
| Publish this checklist | Hộp thoại | Effective from: Có | Effective from để trống; chỉ ở Draft | FR-004;FR-005;FR-006;BR-008;VAL-002;VAL-003 | Chọn ngày hiệu lực; danh sách Centre áp dụng được chép sẵn từ template trước; hiện thông báo thay thế bản Scheduled hoặc đã có báo cáo trong kỳ. |
| Xóa template | Thao tác | — | Chỉ ở Draft hoặc Scheduled | FR-007;BR-012 | Tạo yêu cầu xóa ở trạng thái Chờ duyệt. |
| Duyệt / Từ chối yêu cầu xóa | Thao tác | — | Với người duyệt | FR-007;FR-008;BR-013 | Duyệt thì xóa template; từ chối thì giữ nguyên. Không duyệt được sau ngày hiệu lực của template Scheduled. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-001 | Lưu template: Brand, Level, Language, Year, phiên bản, trạng thái; domain, sub-domain, objective, thứ tự (SRS LRN 2.1). |
| DATA-002 | Mỗi lần publish lưu phiên bản: số phiên bản, ngày hiệu lực, trạng thái, số objective, người publish. Bản nháp chưa có số phiên bản (SRS LRN 2.1; Prototype). |
| DATA-003 | Lưu yêu cầu xóa: template, người gửi, thời điểm gửi, trạng thái (Chờ duyệt, Đã duyệt, Từ chối, Hết hiệu lực), người duyệt, thời điểm duyệt (Scope BA). |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-001 | Small Wonder · N2 · English · 2026 có v3 Published, 15 objective | HQ lọc đúng bộ lọc đó | hiện Published · v3 · 15 objectives | FR-001;FR-002;DATA-001 |
| AC-002 | N2 có template English, Chinese, Malay | HQ đổi Language sang Chinese | hiện template tiếng Trung riêng | FR-002;BR-002 |
| AC-003 | Centre Director mở Checklist templates | CD tìm thao tác import, sửa, xóa, publish | không có thao tác này | BR-001 |
| AC-004 | — | HQ import file 15 dòng cho Small Wonder · N2 · English · 2027 | có template Draft với 15 objective theo domain | FR-003;BR-003;BR-004 |
| AC-005 | File có dòng 5 thiếu Objective | HQ import | báo lỗi dòng 5, không tạo template | VAL-001 |
| AC-006 | Draft N2 · English · 2027 có 15 objective | HQ import file 12 dòng cho N2 · English · 2027 và xác nhận ghi đè | Draft có 12 objective theo file; không có Draft thứ hai | FR-003;BR-006 |
| AC-007 | Draft 2027 vừa import | giáo viên làm báo cáo | báo cáo không dùng Draft | BR-004;BR-005 |
| AC-008 | N2 · English · 2026 v3 Published áp dụng cho Tampines và Bukit Timah; HQ import Draft mới cho N2 · English | HQ mở Publish của Draft | danh sách Centre áp dụng đã có sẵn Tampines và Bukit Timah | FR-004;BR-011 |
| AC-009 | Draft N2 · English · 2027, chưa có Centre áp dụng nào | HQ publish với ngày hiệu lực 04/01/2027 mà chưa chọn Centre | cảnh báo “Chọn ít nhất một Centre áp dụng”; không publish | VAL-002 |
| AC-010 | Draft N2 · English · 2027 có Centre áp dụng; chưa có bản N2 · English nào đang áp dụng | HQ publish với ngày hiệu lực 04/01/2027 | template ở trạng thái Scheduled, chưa lớp nào dùng; đến 04/01/2027 chuyển sang Published; màn Progress reports không hiện cảnh báo | FR-005;BR-005;BR-007;BR-009 |
| AC-011 | Draft N2 · English · 2027 | HQ publish mà để trống ngày hiệu lực, hoặc chọn ngày hôm qua | không publish; báo chọn ngày hiệu lực từ hôm nay trở đi | BR-008;VAL-003 |
| AC-012 | v3 Published N2 · English; kỳ nhập báo cáo đang mở; đã có 4 báo cáo được nộp | HQ publish Draft với ngày hiệu lực là hôm nay | hệ thống thông báo “Đã có 4 báo cáo được nộp trong kỳ này” và yêu cầu xác nhận; xác nhận thì publish; 4 báo cáo giữ v3, báo cáo chưa bắt đầu dùng v4 | FR-006;BR-010 |
| AC-013 | v3 Published; v4 đang Scheduled ngày 01/03/2027; HQ có Draft mới | HQ publish Draft với ngày hiệu lực 15/03/2027 | hệ thống hỏi thay thế bản Scheduled ngày 01/03/2027; đồng ý thì Draft thành v5 Scheduled ngày 15/03/2027, v4 bị bỏ | FR-006;BR-007 |
| AC-014 | v4 Scheduled ngày 01/03/2027 | đến 00:00 ngày 01/03/2027 giờ Centre | v4 chuyển sang Published, v3 chuyển sang Expired | BR-009 |
| AC-015 | Template Draft N2 · English · 2027 | HQ chọn Xóa, người duyệt duyệt yêu cầu | template không còn trong danh sách; log có gửi yêu cầu và duyệt | FR-007;BR-012;DATA-003 |
| AC-016 | Template Draft N2 · English · 2027 có yêu cầu xóa đang chờ duyệt | người duyệt từ chối | template giữ nguyên trạng thái Draft | FR-007;BR-012 |
| AC-017 | v4 Scheduled ngày 01/03/2027; HQ gửi yêu cầu xóa ngày 20/02/2027 | người duyệt duyệt ngày 25/02/2027 | v4 bị xóa; v3 tiếp tục là Published sau ngày 01/03/2027 | FR-008;BR-013 |
| AC-018 | v4 Scheduled ngày 01/03/2027; yêu cầu xóa gửi ngày 20/02/2027 chưa được duyệt | đến ngày 01/03/2027 và người duyệt chọn duyệt ngày 02/03/2027 | yêu cầu đã hết hiệu lực từ 01/03/2027; v4 là Published; thao tác duyệt không có hiệu lực | FR-008;BR-013;DATA-003 |
| AC-019 | Template Published hoặc Expired | HQ tìm thao tác xóa | không có thao tác xóa | BR-012 |

#### Dependencies (Phụ thuộc)

Năm học (Learning setup › Academic year & terms); báo cáo tiến bộ (SRS LRN 5.1); US-003.

### 6.2 BBA-114: US-002 - Quản lý domain, sub-domain, objective

#### User Story

Là HQ Curriculum, tôi muốn thêm, sửa, xóa domain, sub-domain, objective của từng template, điều chỉnh thứ tự và copy template sang năm sau, để mọi lớp của level dùng đúng bộ objective khi chấm.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-009 | Hệ thống phải hiển thị objective của template theo domain, sub-domain nếu có, có số thứ tự và số objective của từng domain (SRS LRN 2.1; Prototype). |
| FR-010 | Trên Draft, hệ thống cho thêm, sửa, xóa domain, sub-domain và objective (Scope BA). |
| FR-011 | Trên Draft, hệ thống cho điều chỉnh thứ tự objective trong domain, sub-domain (SRS LRN 2.1 Reorder objectives; Prototype; Scope BA). |
| FR-012 | Hệ thống cho copy template sang năm học kế tiếp: chép toàn bộ domain, sub-domain, objective, thứ tự và Centre áp dụng của template đó sang một template mới của năm kế tiếp, ở trạng thái Draft (Plane BBA-114; Prototype; Scope BA). |
| FR-013 | Template Published hoặc Scheduled không sửa trực tiếp. HQ chọn “Edit as a new draft” để tạo Draft từ phiên bản mới nhất; phiên bản đang áp dụng vẫn được dùng trong lúc sửa; publish Draft thì tạo phiên bản mới (SRS LRN 2.1, BR-LRN-004; Prototype). |

#### Functional Flow - Main (Luồng chính)

1. HQ Curriculum mở template, tab Objectives (FR-009).
2. Template Published hoặc Scheduled: HQ chọn Edit as a new draft (FR-013; BR-006; VAL-006).
3. HQ thêm, sửa hoặc xóa domain, sub-domain, objective và điều chỉnh thứ tự (FR-010; FR-011; BR-014; VAL-004).
4. HQ publish Draft (FR-005); hệ thống tạo phiên bản mới (BR-015).

#### Functional Flow - Alternative (Luồng thay thế)

1. Copy sang năm sau: HQ chọn Copy into next year trên template nguồn; hệ thống tạo Draft của năm kế tiếp với đủ domain, sub-domain, objective, thứ tự và Centre áp dụng (FR-012; VAL-005).

#### Functional Flow - Exception (Luồng ngoại lệ)

1. Thao tác làm template không còn domain, sub-domain hoặc objective nào: không lưu (VAL-004).
2. Template đã có Draft: không tạo thêm bản nháp bằng Edit as a new draft (VAL-006).
3. Năm đích đã có template cùng brand, level, ngôn ngữ: không tạo bản copy (VAL-005).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-014 | Mỗi template phải có ít nhất một domain, một sub-domain và một objective (Scope BA). |
| BR-015 | Phiên bản chỉ được tạo và đánh số khi publish. Báo cáo đã bắt đầu giữ phiên bản đã dùng để chấm (SRS LRN BR-LRN-004; Prototype Hướng dẫn màn hình bước 15). |
| BR-016 | Mọi lớp của level ở các Centre áp dụng dùng chung một bộ objective của template; objective không khác nhau theo từng lớp (SRS LRN BR-LRN-004). |

#### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-004 | Lưu hoặc publish template không còn domain, sub-domain hoặc objective nào. | Không lưu; báo “Template cần ít nhất một domain, một sub-domain và một objective” (BR-014). |
| VAL-005 | Năm đích đã có template cùng brand, level, ngôn ngữ. | Không tạo bản copy, báo năm đích đã có template (Prototype: one template per brand and level). |
| VAL-006 | Chọn Edit as a new draft khi template đã có Draft. | Không tạo Draft mới; báo template đang có bản nháp và mở bản nháp đó (BR-006). |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-114: UI-US-002 - Quản lý domain, sub-domain, objective | https://bba-sms-crm.lovable.app/learning/setup?tab=checklists |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Objectives | Danh sách | — | Theo domain | FR-009 | Domain, sub-domain, số objective; objective có số thứ tự. |
| Thêm / Sửa / Xóa domain, sub-domain, objective | Thao tác | — | Chỉ ở Draft | FR-010;BR-014;VAL-004 | Thêm, sửa, xóa từng domain, sub-domain, objective. |
| ↑ / ↓ | Thao tác | — | Chỉ ở Draft | FR-011 | Điều chỉnh thứ tự objective. |
| Copy into next year | Thao tác | — | — | FR-012;VAL-005 | Tạo Draft năm kế tiếp, chép cả Centre áp dụng. |
| Edit as a new draft | Thao tác | — | Chỉ ở Published hoặc Scheduled | FR-013;BR-006;VAL-006 | Tạo Draft từ phiên bản mới nhất. |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-020 | Small Wonder · N2 · English · 2026 v3 có 4 domain, 15 objective | HQ mở tab Objectives | hiện Literacy 5, Numeracy 4, Motor Skills 3, Social-Emotional 3, objective có số thứ tự | FR-009 |
| AC-021 | Draft N2 · English · 2027 | HQ đổi tên domain Literacy thành Language & Literacy, thêm sub-domain Reading và objective “Reads simple words” | Draft lưu domain mới tên, sub-domain Reading và objective mới | FR-010 |
| AC-022 | Draft N2 · English · 2027 | HQ thêm objective “Counts to 30” vào Numeracy và chuyển nó lên đầu | Numeracy có 5 objective, “Counts to 30” ở vị trí 1 | FR-011 |
| AC-023 | Draft chỉ còn 1 domain, 1 sub-domain, 1 objective | HQ xóa objective cuối cùng và lưu | không lưu; báo template cần ít nhất một domain, một sub-domain và một objective | BR-014;VAL-004 |
| AC-024 | Small Wonder · N2 · English · 2026 có 15 objective, áp dụng cho Tampines và Bukit Timah; 2027 chưa có template | HQ chọn Copy into next year | có template 2027 · Draft · 15 objective cùng thứ tự, Centre áp dụng Tampines và Bukit Timah | FR-012;BR-004 |
| AC-025 | 2027 đã có template N2 · English | HQ chọn Copy into next year từ 2026 | không tạo bản copy, báo năm đích đã có template | VAL-005 |
| AC-026 | v3 Published, lớp Sunbeams đã chấm 1 báo cáo theo v3 | HQ chọn Edit as a new draft, sửa rồi publish | có v4; báo cáo đã chấm vẫn theo v3; trong lúc sửa các lớp vẫn dùng v3 | FR-013;BR-015;BR-016 |
| AC-027 | N2 · English · 2026 đã có Draft | HQ chọn Edit as a new draft trên v3 | không tạo Draft mới; mở bản nháp đang có | VAL-006 |

#### Dependencies (Phụ thuộc)

US-001.

### 6.3 BBA-114: US-003 - Áp dụng template cho Centre

#### User Story

Là HQ Curriculum, tôi muốn khai báo template được áp dụng cho Centre nào, thêm hoặc xóa Centre áp dụng, để không phải tạo phiên bản mới chỉ vì đổi Centre.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-014 | Màn template có tab “Centre áp dụng” hiển thị các Centre đang áp dụng, các lớp của level ở từng Centre, và số báo cáo đã chấm theo từng phiên bản (Prototype: Where this is used; Scope BA). |
| FR-015 | Hệ thống cho HQ thêm hoặc xóa Centre áp dụng: chọn Toàn Brand hoặc chọn từng Centre. Sửa Centre áp dụng không tạo phiên bản mới (Scope BA). |
| FR-016 | Khi xóa Centre khỏi template Published, hệ thống kiểm tra Centre đó đã có lớp chấm điểm theo template chưa. Chưa có thì cho xóa; đã có thì không cho xóa (Scope BA). |

#### Functional Flow - Main (Luồng chính)

1. HQ Curriculum mở template, tab Centre áp dụng (FR-014).
2. HQ chọn Sửa Centre áp dụng, thêm hoặc bỏ chọn Centre (FR-015).
3. Khi bỏ chọn Centre của template Published, hệ thống kiểm tra lớp chấm điểm (FR-016; BR-018; VAL-007).
4. HQ chọn Lưu; hệ thống cập nhật Centre áp dụng và ghi log (VAL-008; BR-019; BR-020).

#### Functional Flow - Alternative (Luồng thay thế)

1. HQ chọn Toàn Brand: mọi Centre của Brand áp dụng template (FR-015).
2. Thêm Centre khi template đang áp dụng: lớp của level ở Centre mới dùng ngay phiên bản Published (BR-017).

#### Functional Flow - Exception (Luồng ngoại lệ)

1. Centre đã có lớp chấm điểm theo template Published: không xóa (VAL-007).
2. Bỏ hết Centre: không lưu (VAL-008).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-017 | Thêm Centre: mọi lớp của level ở Centre mới dùng ngay phiên bản đang publish (Scope BA). |
| BR-018 | Xóa Centre khỏi template Published chỉ được khi Centre đó chưa có lớp chấm điểm theo template. Lớp chấm điểm là lớp đã có ít nhất một báo cáo bắt đầu chấm theo template (trạng thái khác Not started). Template Draft hoặc Scheduled thì xóa Centre không cần kiểm tra (Scope BA). |
| BR-019 | Thay đổi Centre áp dụng không tạo phiên bản mới; hệ thống chỉ ghi log. Tài liệu tách việc chọn Centre khỏi bước publish, khác SRS LRN 2.1 Publish template và AC-LRN-001 (Scope BA 04/12/2026). |
| BR-020 | Template phải còn ít nhất một Centre áp dụng (Scope BA). |

#### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-007 | Xóa Centre đã có lớp chấm điểm theo template Published. | Không xóa; báo “Centre đã có lớp chấm điểm theo template này” (BR-018). |
| VAL-008 | Lưu Centre áp dụng khi không còn Centre nào được chọn. | Cảnh báo “Chọn ít nhất một Centre áp dụng”; không lưu (BR-020). |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-114: UI-US-003 - Áp dụng template cho Centre | https://bba-sms-crm.lovable.app/learning/setup?tab=checklists |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Tab Centre áp dụng | Danh sách | — | — | FR-014 | Centre, lớp của level ở từng Centre; báo cáo đã chấm theo phiên bản. |
| Sửa Centre áp dụng | Hộp thoại | Có, ít nhất 1 Centre | Centre đang áp dụng được chọn sẵn | FR-015;FR-016;BR-017;BR-018;VAL-007;VAL-008 | Toàn Brand hoặc Centre được chọn; danh sách Centre của Brand kèm số lớp của level; Centre đã có lớp chấm điểm không bỏ chọn được. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-004 | Lưu Centre áp dụng của template: template, Centre, người thay đổi, thời điểm (Scope BA). |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-028 | N2 · English · 2026 v3 áp dụng cho Tampines, Mountbatten | HQ mở Sửa Centre áp dụng, thêm Damansara rồi Lưu | Damansara áp dụng ngay v3; template vẫn là v3; log có dòng thêm Damansara | FR-015;BR-017;BR-019;DATA-004 |
| AC-029 | v3 Published áp dụng cho Tampines, Mountbatten; lớp Willows ở Mountbatten đã bắt đầu chấm 1 báo cáo theo v3 | HQ bỏ Mountbatten rồi Lưu | không xóa; báo Centre đã có lớp chấm điểm theo template này | FR-016;BR-018;VAL-007 |
| AC-030 | v3 Published áp dụng cho Tampines, Damansara; Damansara chưa có báo cáo nào bắt đầu chấm theo v3 | HQ bỏ Damansara rồi Lưu | Damansara bị xóa khỏi Centre áp dụng; log có dòng xóa Damansara | FR-016;BR-018 |
| AC-031 | Template chỉ áp dụng cho Tampines | HQ bỏ Tampines rồi Lưu | cảnh báo “Chọn ít nhất một Centre áp dụng”; không lưu | BR-020;VAL-008 |
| AC-032 | N2 · English · 2026 v3 áp dụng cho 2 Centre | HQ mở tab Centre áp dụng | hiện 2 Centre, lớp N2 của từng Centre và số báo cáo đã chấm theo v3 | FR-014 |

#### Dependencies (Phụ thuộc)

US-001; Centre, lớp (SMS); báo cáo tiến bộ (SRS LRN 5.1).

### 6.4 BBA-114: US-004 - Phiên bản và log

#### User Story

Là HQ Curriculum, tôi muốn xem phiên bản và log của template, để biết ai đã import, sửa, xóa, publish, đổi Centre áp dụng và khi nào.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-017 | Hệ thống phải hiển thị danh sách phiên bản của template: phiên bản, ngày hiệu lực, trạng thái, số objective, người publish (SRS LRN 2.1; Prototype). |
| FR-018 | Hệ thống phải lưu và hiển thị log của template: thao tác (import, copy, sửa, publish, thêm Centre, xóa Centre, gửi yêu cầu xóa, duyệt, từ chối, yêu cầu hết hiệu lực), người thực hiện, thời điểm (Scope BA; SRS LRN 2.1: Template versions, who, when). |

#### Functional Flow - Main (Luồng chính)

1. HQ Curriculum mở một template và xem Versions (FR-017).
2. HQ Curriculum mở log; hệ thống hiển thị các lần thao tác, mới nhất trước (FR-018; BR-021).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-021 | Mỗi lần import, copy, sửa, publish, thêm hoặc xóa Centre, gửi yêu cầu xóa, duyệt, từ chối hoặc yêu cầu hết hiệu lực được ghi log với thao tác, người thực hiện, thời điểm (Scope BA; SRS LRN 2.1). |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-114: UI-US-004 - Phiên bản và log | https://bba-sms-crm.lovable.app/learning/setup?tab=checklists |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Versions | Danh sách | — | — | FR-017 | Phiên bản, Effective date, trạng thái, số objective, người publish. |
| Log | Danh sách | — | Mới nhất trước | FR-018;BR-021 | Thao tác, người thực hiện, thời điểm. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-005 | Lưu log: template, thao tác, người thực hiện, thời điểm (Scope BA). |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-033 | HQ Priya publish v3 với ngày hiệu lực 06/01/2026 | HQ mở Versions | có dòng v3 · Effective 06/01/2026 · Published · 15 objectives · Priya Nair | FR-017;DATA-002 |
| AC-034 | HQ Priya import lúc 10:00, publish lúc 11:00 và thêm Damansara lúc 14:00 ngày 02/12/2026 | HQ mở log của template | có dòng Import, Priya, 10:00; Publish, Priya, 11:00; Thêm Centre Damansara, Priya, 14:00 | FR-018;BR-021;DATA-005 |

#### Dependencies (Phụ thuộc)

US-001; US-003.

## 7. Phụ lục

### Phụ lục A. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRS này |
|---|---|
| Checklist template | Bộ domain, sub-domain, objective của một brand, level, ngôn ngữ, năm (SRS LRN BR-LRN-003; Prototype). |
| Draft / Scheduled / Published / Expired | Draft: đang chuẩn bị, chưa được dùng. Scheduled: đã publish, chờ đến ngày hiệu lực, chưa được dùng. Published: đang áp dụng. Expired: đã bị bản mới thay, chỉ để tra cứu (SRS LRN 2.1; Scope BA). |
| File mẫu | File import có các cột Domain, Sub-domain (tùy chọn), Objective; mỗi dòng một objective (Prototype). |
| Centre áp dụng | Các Centre có lớp của level dùng template; khai báo riêng, không tạo phiên bản (Scope BA). |
| Yêu cầu xóa | Yêu cầu xóa template Draft hoặc Scheduled, chỉ có hiệu lực sau khi được duyệt (Scope BA). |
| Lớp chấm điểm | Lớp đã có ít nhất một báo cáo bắt đầu chấm theo template (Scope BA). |

### Phụ lục B. Nguồn tham chiếu

| Tên viết tắt | Tài liệu | Ghi chú |
|---|---|---|
| SRS LRN | BBA-SMS-SRS-Learning v0.1 (14/10/2026): 2.1 Learning setup (View template list, Filter, Create, Edit, Import template from Excel, Reorder objectives, Publish template, View history), 5.1 Progress reports, BR-LRN-001, BR-LRN-003, BR-LRN-004, BR-LRN-005 | Nguồn chính. |
| Scope BA | Scope BBA-114 do BA chốt ngày 02/12/2026, 04/12/2026, 05/12/2026 và 07/12/2026 | Quản lý danh sách; thêm mới bằng import theo mẫu, xóa; quản lý objective; publish có ngày hiệu lực; áp dụng template cho Centre tách khỏi publish; lưu log. Xóa template Draft hoặc Scheduled phải được duyệt; sửa domain, sub-domain, objective; copy sang năm sau kèm Centre áp dụng; không xóa Centre đã có lớp chấm điểm. |
| Plane | Mô tả task BBA-114 trên Plane | Checklist templates per brand/level: domains, objectives, sequence; copy from previous year. |
| Prototype | Learning › Setup › Checklist templates: https://bba-sms-crm.lovable.app/learning/setup?tab=checklists (xem ngày 04/12/2026), gồm Hướng dẫn màn hình bước 14 đến 21; Learning › Progress reports | One template per brand and level; Import from Excel; Copy into next year; Edit as a new draft; Edit goal, Delete goal, ↑ ↓, Add; Where this is used; Publish (Effective from). |
| Curriculum Workflows | Quy trình chương trình học: Từ mục tiêu đến báo cáo phụ huynh, mục “English and Chinese are not translations of each other” (tra qua Let Quill) | Mỗi ngôn ngữ có checklist và domain riêng. |
