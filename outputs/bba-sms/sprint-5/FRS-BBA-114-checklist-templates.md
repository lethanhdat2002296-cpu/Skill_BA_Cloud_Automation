# Functional Requirements Specification — Checklist Templates – CRUD

**Dự án:** Busy Bees Asia SMS · **Module:** SMS — Learning › Learning setup · **Tính năng:** BBA-114 Checklist templates – CRUD  
**Mã tài liệu:** FRS-3.4.4.01_Checklist_Templates · **Sprint:** 5 · **Phiên bản:** 0.4 · **Trạng thái:** BẢN NHÁP CHỜ XÁC NHẬN · **Ngày:** 05/12/2026  
**Người soạn:** Business Analysis · **Người review:** HaiNguyen · **Người duyệt:** BBA

## 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 01/12/2026 | Business Analysis | Khởi tạo |  |

**Mức sẵn sàng:** Bản nháp đã có User Story, yêu cầu chức năng, quy tắc nghiệp vụ, quy tắc kiểm tra, yêu cầu dữ liệu và tiêu chí nghiệm thu.

## 2. Mục đích và bối cảnh

Tài liệu đặc tả việc quản lý checklist template trên SMS: HQ Admin, HQ Curriculum xem danh sách template; thêm mới bằng import theo file mẫu, quản lý objective của template, xóa; publish template với ngày hiệu lực; template chỉ được dùng sau khi publish và đến ngày hiệu lực; khai báo Centre áp dụng template, thêm hoặc bỏ Centre sau khi publish; hệ thống lưu phiên bản và log.

## 3. Phạm vi và ranh giới phase

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Danh sách template theo Brand, Level, Language, Year; thêm mới bằng import theo file mẫu hoặc copy sang năm sau; xóa template Draft; publish với ngày hiệu lực, thay thế bản chờ hiệu lực, cảnh báo khi đã có báo cáo trong kỳ; quản lý objective của template; khai báo Centre áp dụng template, thêm hoặc bỏ Centre sau khi publish; tự động chép Centre áp dụng sang bản nháp; phiên bản; log. | Thang chấm (BBA-115); portfolio layout (BBA-116); lịch báo cáo (BBA-117); năm học và kỳ (Learning setup › Academic year & terms); chấm báo cáo tiến bộ (SRS LRN 5.1). Sửa domain, sub-domain trực tiếp trên màn hình (domain, sub-domain chỉ thay đổi qua import). |

## 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| HQ Admin, HQ Curriculum | Theo brand. | Import, xóa, publish template; sửa objective; khai báo Centre áp dụng (SRS LRN BR-LRN-001). |
| Centre Director, giáo viên | Centre, lớp của mình. | Dùng template đang áp dụng khi chấm báo cáo; không sửa được (SRS LRN BR-LRN-001). |

## 5. Tổng quan tính năng và phân rã chức năng

| Module | Tính năng | Mô tả | User Story |
|---|---|---|---|
| Learning setup | Danh sách checklist template | Lọc theo Brand, Level, Language, Year, trạng thái. | BBA-114: US-001 |
| Learning setup | Thêm, xóa và publish template | Import theo file mẫu; copy sang năm sau; xóa Draft; publish với ngày hiệu lực. | BBA-114: US-002 |
| Learning setup | Quản lý objective của template | Xem objective theo domain; thêm, sửa, xóa, đổi thứ tự objective trên Draft; sửa template đang áp dụng bằng bản nháp mới. | BBA-114: US-003 |
| Learning setup | Áp dụng template cho Centre | Chọn Centre áp dụng; thêm hoặc bỏ Centre sau khi publish, không tạo phiên bản mới. | BBA-114: US-004 |
| Learning setup | Phiên bản và log | Phiên bản; thao tác, người thực hiện, thời điểm. | BBA-114: US-005 |

## 6. Yêu cầu chức năng theo User Story

### 6.1 BBA-114: US-001 - Danh sách checklist template

#### User Story

Là HQ Curriculum, tôi muốn xem danh sách checklist template theo brand, level, ngôn ngữ, năm, để biết template nào đang dùng, chờ hiệu lực và còn ở bản nháp.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Hệ thống phải hiển thị danh sách template: Brand, Level, Language, Year, phiên bản, trạng thái (Draft, Scheduled, Published, Expired), số objective. |
| FR-002 | Hệ thống phải cho lọc theo Brand, Level, Language, Year, trạng thái và tìm theo tên template. |

#### Functional Flow - Main (Luồng chính)

1. HQ Curriculum mở Learning › Setup › Checklist templates (FR-001; BR-001).
2. HQ Curriculum lọc theo Brand, Level, Language, Year (FR-002; BR-002).
3. Hệ thống hiển thị template, trạng thái, phiên bản và số objective (FR-001).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-001 | Checklist template do HQ Admin, HQ Curriculum thiết lập theo brand; Centre và giáo viên không sửa được (SRS LRN BR-LRN-001). |
| BR-002 | Mỗi template thuộc một brand, một level, một ngôn ngữ, một năm. Tiếng Trung, tiếng Mã Lai là template riêng với domain và objective riêng, không phải bản dịch tiếng Anh (SRS LRN BR-LRN-003; Prototype; Curriculum Workflows). |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-114: UI-US-001 - Danh sách checklist template | https://bba-sms-crm.lovable.app/learning/setup?tab=checklists |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Brand / Level / Language / Year / Trạng thái | Bộ lọc | Không | — | FR-002;BR-002 | Language: English, Chinese, Malay. |
| Tìm kiếm | Nhập | Không | — | FR-002 | Theo tên template. |
| Trạng thái, phiên bản, số objective | Hiển thị | — | — | FR-001 | Ví dụ Published · v3 · 15 objectives. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-001 | Lưu template: Brand, Level, Language, Year, phiên bản, trạng thái; domain, sub-domain, objective, thứ tự (SRS LRN 2.1). |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-001 | Small Wonder · N2 · English · 2026 có v3 Published, 15 objective | HQ lọc đúng bộ lọc đó | hiện Published · v3 · 15 objectives | FR-001;FR-002;DATA-001 |
| AC-002 | N2 có template English, Chinese, Malay | HQ đổi Language sang Chinese | hiện template tiếng Trung riêng | FR-002;BR-002 |
| AC-003 | Centre Director mở Checklist templates | CD tìm thao tác import, sửa, xóa, publish | không có thao tác này | BR-001 |

#### Dependencies (Phụ thuộc)

Brand, level (SMS).

### 6.2 BBA-114: US-002 - Thêm, xóa và publish template

#### User Story

Là HQ Curriculum, tôi muốn thêm template bằng file import theo mẫu hoặc copy sang năm sau, xóa bản nháp, rồi publish với ngày hiệu lực, để chỉ template đã publish và đến ngày hiệu lực mới được dùng khi chấm.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-003 | Hệ thống cho tải file mẫu và import template: chọn Brand, Level, Language, Year; mỗi dòng của file gồm Domain, Sub-domain (tùy chọn), Objective; tùy chọn lấy thứ tự theo file. Nếu template của Brand, Level, Language, Year đã chọn đang có Draft, hệ thống hỏi xác nhận rồi ghi đè Draft đó; nếu chưa có Draft, hệ thống tạo Draft mới. Import không làm thay đổi bản Scheduled hoặc Published (Scope BA; SRS LRN 2.1; Prototype). |
| FR-004 | Hệ thống cho tạo template Draft của năm học kế tiếp từ template đang có: cùng brand, level, ngôn ngữ, đủ domain, objective và thứ tự (Plane BBA-114; Prototype). |
| FR-005 | Hệ thống phải cho xóa template ở trạng thái Draft (Scope BA). |
| FR-006 | Khi tạo một Draft (import, copy sang năm sau hoặc Edit as a new draft) cho Brand, Level, Language đã có template, hệ thống tự động chép danh sách Centre áp dụng của template gần nhất sang Draft để HQ không phải chọn lại. HQ có thể sửa danh sách này trước khi publish (Scope BA). |
| FR-007 | Hệ thống phải cho publish Draft. HQ phải nhập ngày hiệu lực (Effective from), không có giá trị mặc định. Nếu ngày hiệu lực là hôm nay, template chuyển sang Published và áp dụng ngay. Nếu ngày hiệu lực ở tương lai, template chuyển sang Scheduled và tự chuyển sang Published vào ngày hiệu lực (Prototype; Scope BA). |
| FR-008 | Trước khi hoàn tất publish, hệ thống kiểm tra và thông báo cho HQ trong các trường hợp:<br>• Đang có bản Scheduled khác: hỏi có thay thế bản Scheduled đó không.<br>• Template đang áp dụng đã có báo cáo được nộp trong kỳ báo cáo đang mở: thông báo số báo cáo đã nộp và yêu cầu xác nhận.<br>• Chưa có báo cáo nào được nộp trong kỳ: publish không cần cảnh báo thêm (Scope BA). |

#### Functional Flow - Main (Luồng chính)

1. HQ Curriculum tải file mẫu, điền và import, chọn Brand, Level, Language, Year (FR-003; BR-003; VAL-001).
2. Hệ thống tạo template Draft; nếu Brand, Level, Language đã có template thì chép Centre áp dụng sang Draft (FR-003; FR-006; BR-004; BR-012).
3. HQ Curriculum chỉnh objective trên Draft nếu cần (US-003).
4. HQ Curriculum chọn Publish và nhập ngày hiệu lực (FR-007; BR-009; VAL-004).
5. Hệ thống kiểm tra Centre áp dụng và các cảnh báo trước khi publish (FR-008; BR-011; BR-012; VAL-003).
6. Hệ thống chuyển template sang Published nếu ngày hiệu lực là hôm nay, hoặc sang Scheduled nếu ngày hiệu lực ở tương lai (FR-007; BR-008; BR-010).

#### Functional Flow - Alternative (Luồng thay thế)

1. Import khi template đang có Draft: hệ thống hỏi xác nhận; HQ xác nhận thì objective của Draft được thay bằng nội dung file (FR-003; BR-006).
2. Template đang có bản Scheduled: import tạo hoặc ghi đè Draft riêng, không đụng tới bản Scheduled; Draft này được xóa (FR-003; FR-005; BR-006; BR-007).
3. Copy sang năm sau: HQ Curriculum chọn template nguồn, hệ thống tạo Draft của năm kế tiếp, HQ nhập ngày hiệu lực khi publish (FR-004; VAL-002; BR-009).
4. Xóa template Draft: template không còn trong danh sách (FR-005; BR-007).
5. Publish khi đang có bản Scheduled: HQ chọn thay thế thì bản Scheduled cũ bị bỏ, Draft trở thành Scheduled mới (FR-008; BR-008).

#### Functional Flow - Exception (Luồng ngoại lệ)

1. File có dòng thiếu Domain hoặc Objective, hoặc sai cột so với file mẫu: báo lỗi theo từng dòng, không tạo template (VAL-001).
2. Năm đích đã có template cùng brand, level, ngôn ngữ: không tạo bản copy (VAL-002).
3. Publish mà chưa có Centre áp dụng: không hoàn tất publish (VAL-003).
4. Thiếu ngày hiệu lực hoặc ngày hiệu lực trước hôm nay: không publish (VAL-004).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-003 | File import phải theo file mẫu: mỗi dòng một objective, gồm Domain, Sub-domain (tùy chọn), Objective. |
| BR-004 | Template mới import, mới copy hoặc đang sửa ở trạng thái Draft; Draft chưa được dùng để chấm. |
| BR-005 | Chỉ template Published được dùng để chấm; template Published áp dụng cho mọi lớp của level ở các Centre áp dụng (US-004). Template Draft và Scheduled không được dùng. |
| BR-006 | Mỗi template (Brand, Level, Language, Year) có tối đa một Draft tại một thời điểm. Import ghi đè đúng Draft đó; không tạo thêm Draft thứ hai (Scope BA). |
| BR-007 | Chỉ xóa được template Draft; template Scheduled, Published và Expired không có thao tác xóa (Scope BA: xóa nếu có). |
| BR-008 | Mỗi template có tối đa một Draft, tối đa một Scheduled và đúng một Published đang áp dụng; các bản Expired được giữ để tra cứu và không sửa, không xóa. Bản Scheduled không sửa được; muốn thay đổi thì tạo Draft mới và publish để thay thế (Scope BA). |
| BR-009 | Ngày hiệu lực do HQ nhập khi publish, không có giá trị mặc định, kể cả template copy từ năm trước, và không được trước hôm nay (Scope BA; Prototype). |
| BR-010 | Vào ngày hiệu lực, hệ thống tự chuyển bản Scheduled sang Published và bản Published cũ sang Expired. Template publish lần đầu với ngày hiệu lực ở tương lai chưa được dùng cho đến ngày đó; trường hợp này xem như tạo mới và không hiển thị cảnh báo ở màn Progress reports (Scope BA). |
| BR-011 | Báo cáo đã bắt đầu giữ phiên bản đã dùng để chấm; ngày hiệu lực có thể rơi vào bất kỳ ngày nào, kể cả trong kỳ nhập báo cáo. Báo cáo chưa bắt đầu dùng bản Published tại thời điểm bắt đầu (SRS LRN BR-LRN-004; Scope BA). |
| BR-012 | Danh sách Centre áp dụng của Draft được chép từ template gần nhất cùng Brand, Level, Language; Draft có danh sách riêng, sửa Draft không đổi danh sách của bản đang áp dụng (Scope BA). |

#### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | Dòng thiếu Domain hoặc Objective, hoặc file sai cột so với file mẫu. | Báo lỗi theo từng dòng, không tạo template (SRS LRN 2.1). |
| VAL-002 | Năm đích đã có template cùng brand, level, ngôn ngữ. | Không tạo bản copy, báo năm đích đã có template (Prototype: one template per brand and level). |
| VAL-003 | Publish template chưa có Centre áp dụng nào. | Cảnh báo “Chọn ít nhất một Centre áp dụng”; không hoàn tất publish cho đến khi chọn Centre (Scope BA). |
| VAL-004 | Publish thiếu ngày hiệu lực, hoặc ngày hiệu lực trước hôm nay. | Không publish; báo “Chọn ngày hiệu lực từ hôm nay trở đi” (BR-009). |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-114: UI-US-002 - Thêm, xóa và publish template | https://bba-sms-crm.lovable.app/learning/setup?tab=checklists |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Import from Excel | Hộp thoại | — | — | FR-003;BR-003;VAL-001 | Download sample file; tải file; The file sets the order outright; xác nhận ghi đè khi đang có Draft. |
| Copy into next year | Thao tác | — | — | FR-004;VAL-002 | Tạo Draft năm kế tiếp. |
| Xóa template | Thao tác | — | Chỉ ở Draft | FR-005;BR-007 | Xóa Draft. |
| Publish this checklist | Hộp thoại | Effective from: Có | Effective from để trống; chỉ ở Draft | FR-006;FR-007;FR-008;BR-009;VAL-003;VAL-004 | Chọn ngày hiệu lực; danh sách Centre áp dụng được chép sẵn từ template trước; hiện thông báo thay thế bản Scheduled hoặc đã có báo cáo trong kỳ. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-002 | Mỗi lần publish lưu phiên bản: số phiên bản, ngày hiệu lực, trạng thái, số objective, người publish. Bản nháp chưa có số phiên bản (SRS LRN 2.1; Prototype). |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-004 | — | HQ import file 15 dòng cho Small Wonder · N2 · English · 2027 | có template Draft với 15 objective theo domain | FR-003;BR-003;BR-004 |
| AC-005 | File có dòng 5 thiếu Objective | HQ import | báo lỗi dòng 5, không tạo template | VAL-001 |
| AC-006 | Draft N2 · English · 2027 có 15 objective | HQ import file 12 dòng cho N2 · English · 2027 và xác nhận ghi đè | Draft có 12 objective theo file; không có Draft thứ hai | FR-003;BR-006 |
| AC-007 | Small Wonder · N2 · English · 2026 có 15 objective, 2027 chưa có template | HQ chọn Copy into next year | có template 2027 · Draft · 15 objective cùng thứ tự; chưa có ngày hiệu lực | FR-004;BR-004;BR-009 |
| AC-008 | 2027 đã có template N2 · English | HQ chọn Copy into next year từ 2026 | không tạo bản copy, báo năm đích đã có template | VAL-002 |
| AC-009 | Draft 2027 vừa import | giáo viên chấm báo cáo | báo cáo không dùng Draft | BR-004;BR-005 |
| AC-010 | N2 · English · 2026 v3 Published áp dụng cho Tampines và Bukit Timah; HQ import Draft mới cho N2 · English | HQ mở Publish của Draft | danh sách Centre áp dụng đã có sẵn Tampines và Bukit Timah, HQ không phải chọn lại | FR-006;BR-012 |
| AC-011 | Draft N2 · English · 2027, chưa có Centre áp dụng nào | HQ publish với ngày hiệu lực 04/01/2027 mà chưa chọn Centre | cảnh báo “Chọn ít nhất một Centre áp dụng”; không publish | VAL-003 |
| AC-012 | Draft N2 · English · 2027 có Centre áp dụng; chưa có bản N2 · English nào đang áp dụng | HQ publish với ngày hiệu lực 04/01/2027 | template ở trạng thái Scheduled, chưa lớp nào dùng; đến 04/01/2027 chuyển sang Published; màn Progress reports không hiện cảnh báo | FR-007;BR-005;BR-008;BR-010 |
| AC-013 | Draft N2 · English · 2027 | HQ publish mà để trống ngày hiệu lực, hoặc chọn ngày hôm qua | không publish; báo chọn ngày hiệu lực từ hôm nay trở đi | BR-009;VAL-004 |
| AC-014 | Draft N2 · English · 2027 có Centre áp dụng | HQ publish với ngày hiệu lực là hôm nay | template chuyển sang Published và áp dụng ngay cho lớp N2 ở các Centre áp dụng | FR-007;BR-005 |
| AC-015 | v3 Published N2 · English; kỳ nhập báo cáo đang mở; chưa có báo cáo nào được nộp | HQ publish Draft với ngày hiệu lực là hôm nay | publish không cần cảnh báo thêm; v4 thay v3, v3 chuyển sang Expired | FR-008;BR-010;BR-011 |
| AC-016 | v3 Published N2 · English; kỳ nhập báo cáo đang mở; đã có 4 báo cáo được nộp | HQ publish Draft với ngày hiệu lực là hôm nay | hệ thống thông báo “Đã có 4 báo cáo được nộp trong kỳ này” và yêu cầu xác nhận; xác nhận thì publish; 4 báo cáo giữ v3, báo cáo chưa bắt đầu dùng v4 | FR-008;BR-011 |
| AC-017 | v3 Published; v4 đang Scheduled ngày 01/03/2027; HQ có Draft mới | HQ publish Draft với ngày hiệu lực 15/03/2027 | hệ thống hỏi thay thế bản Scheduled ngày 01/03/2027; đồng ý thì Draft thành v5 Scheduled ngày 15/03/2027, v4 bị bỏ | FR-008;BR-008 |
| AC-018 | v4 đang Scheduled ngày 01/03/2027 | HQ import file mới cho N2 · English | tạo Draft riêng, bản Scheduled v4 giữ nguyên; HQ xóa Draft này được | FR-003;FR-005;BR-006;BR-007;BR-008 |
| AC-019 | v4 Scheduled ngày 01/03/2027 | đến 00:00 ngày 01/03/2027 giờ Centre | v4 chuyển sang Published, v3 chuyển sang Expired | BR-010 |
| AC-020 | Template Draft 2027 | HQ xóa template | template không còn trong danh sách | FR-005;BR-007 |
| AC-021 | Template Published, Scheduled hoặc Expired | HQ tìm thao tác xóa | không có thao tác xóa | BR-007 |

#### Dependencies (Phụ thuộc)

US-001; US-004; năm học (Learning setup › Academic year & terms); báo cáo tiến bộ (SRS LRN 5.1).

### 6.3 BBA-114: US-003 - Quản lý objective của template

#### User Story

Là HQ Curriculum, tôi muốn xem và chỉnh objective của từng template theo domain, để mọi lớp của level dùng đúng bộ objective khi chấm.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-009 | Hệ thống phải hiển thị objective của template theo domain, sub-domain nếu có, có số thứ tự và số objective của từng domain (SRS LRN 2.1; Prototype). |
| FR-010 | Trên Draft, hệ thống cho thêm, sửa, xóa objective và đổi thứ tự objective trong domain. Domain, sub-domain không sửa trên màn hình; muốn thay đổi domain, sub-domain thì import lại file để ghi đè Draft (FR-003) (Prototype: Edit goal, Delete goal, ↑ ↓, Add; Hướng dẫn màn hình bước 16, 18). |
| FR-011 | Template Published hoặc Scheduled không sửa trực tiếp. HQ chọn “Edit as a new draft” để tạo Draft từ phiên bản mới nhất; phiên bản đang áp dụng vẫn được dùng trong lúc sửa; publish Draft thì tạo phiên bản mới (SRS LRN 2.1, BR-LRN-004; Prototype). |

#### Functional Flow - Main (Luồng chính)

1. HQ Curriculum mở template, tab Objectives (FR-009).
2. Template Published hoặc Scheduled: HQ chọn Edit as a new draft (FR-011; BR-006; VAL-005).
3. HQ thêm, sửa, xóa hoặc đổi thứ tự objective trong domain (FR-010).
4. HQ publish Draft (FR-007); hệ thống tạo phiên bản mới (BR-013).

#### Functional Flow - Alternative (Luồng thay thế)

1. Cần đổi domain hoặc sub-domain: HQ import lại file cho template đó và xác nhận ghi đè Draft (FR-010; FR-003).

#### Functional Flow - Exception (Luồng ngoại lệ)

1. Template đã có Draft: không tạo thêm bản nháp bằng Edit as a new draft (VAL-005).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-013 | Phiên bản chỉ được tạo và đánh số khi publish. Báo cáo đã bắt đầu giữ phiên bản đã dùng để chấm (SRS LRN BR-LRN-004; Prototype Hướng dẫn màn hình bước 15). |
| BR-014 | Mọi lớp của level ở các Centre áp dụng dùng chung một bộ objective của template; objective không khác nhau theo từng lớp (SRS LRN BR-LRN-004). |

#### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-005 | Chọn Edit as a new draft khi template đã có Draft. | Không tạo Draft mới; báo template đang có bản nháp và mở bản nháp đó (BR-006). |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-114: UI-US-003 - Quản lý objective của template | https://bba-sms-crm.lovable.app/learning/setup?tab=checklists |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Objectives | Danh sách | — | Theo domain | FR-009 | Domain, số objective; objective có số thứ tự trong domain. |
| Edit goal / Delete goal / ↑ ↓ / Add a learning goal | Thao tác | — | Chỉ ở Draft | FR-010 | Sửa, xóa, đổi thứ tự, thêm objective trong domain. |
| Edit as a new draft | Thao tác | — | Chỉ ở Published hoặc Scheduled | FR-011;BR-006;VAL-005 | Tạo Draft từ phiên bản mới nhất. |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-022 | Small Wonder · N2 · English · 2026 v3 có 4 domain, 15 objective | HQ mở tab Objectives | hiện Literacy 5, Numeracy 4, Motor Skills 3, Social-Emotional 3, objective có số thứ tự | FR-009 |
| AC-023 | Draft N2 · English · 2027 | HQ thêm objective “Counts to 30” vào Numeracy và chuyển nó lên đầu | Numeracy có 5 objective, “Counts to 30” ở vị trí 1 | FR-010 |
| AC-024 | Draft N2 · English · 2027 | HQ tìm thao tác sửa tên domain Literacy | không có thao tác sửa domain; đổi domain bằng import lại file | FR-010 |
| AC-025 | v3 Published, lớp Sunbeams đã chấm 1 báo cáo theo v3 | HQ chọn Edit as a new draft, sửa rồi publish | có v4; báo cáo đã chấm vẫn theo v3; trong lúc sửa các lớp vẫn dùng v3 | FR-011;BR-013;BR-014 |
| AC-026 | N2 · English · 2026 đã có Draft | HQ chọn Edit as a new draft trên v3 | không tạo Draft mới; mở bản nháp đang có | VAL-005 |

#### Dependencies (Phụ thuộc)

US-002.

### 6.4 BBA-114: US-004 - Áp dụng template cho Centre

#### User Story

Là HQ Curriculum, tôi muốn khai báo template được áp dụng cho Centre nào, và thêm hoặc bỏ Centre khi template đã publish, để không phải tạo phiên bản mới chỉ vì đổi Centre.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-012 | Màn template có tab “Centre áp dụng” hiển thị các Centre đang áp dụng, các lớp của level ở từng Centre, và số báo cáo đã chấm theo từng phiên bản (Prototype: Where this is used; Scope BA). |
| FR-013 | Hệ thống cho HQ sửa Centre áp dụng: chọn Toàn Brand hoặc chọn từng Centre; thêm hoặc bỏ Centre bất cứ lúc nào, kể cả khi template đã publish. Sửa Centre áp dụng không tạo phiên bản mới (Scope BA). |
| FR-014 | Khi thêm Centre, hệ thống kiểm tra Centre có thuộc Brand của template không và Centre đã có template nào cùng Level, Language, Year chưa; không đạt thì không thêm (Scope BA). |
| FR-015 | Khi bỏ Centre trong kỳ nhập báo cáo đang mở, hệ thống cảnh báo: số báo cáo chưa bắt đầu sẽ không bắt đầu được và số báo cáo đang làm giữ nguyên phiên bản; HQ xác nhận mới lưu (Scope BA). |

#### Functional Flow - Main (Luồng chính)

1. HQ Curriculum mở template, tab Centre áp dụng (FR-012).
2. HQ chọn Sửa Centre áp dụng, đánh dấu thêm Centre hoặc bỏ đánh dấu Centre (FR-013).
3. Hệ thống kiểm tra Centre thêm vào và cảnh báo khi bỏ Centre trong kỳ nhập báo cáo (FR-014; FR-015; VAL-006; VAL-007).
4. HQ chọn Lưu; hệ thống cập nhật Centre áp dụng và ghi log (VAL-008; BR-018; BR-020).

#### Functional Flow - Alternative (Luồng thay thế)

1. HQ chọn Toàn Brand: mọi Centre của Brand áp dụng template (FR-013).
2. Thêm Centre khi template đang áp dụng: lớp của level ở Centre mới dùng ngay phiên bản Published (BR-016).

#### Functional Flow - Exception (Luồng ngoại lệ)

1. Centre không thuộc Brand của template: không thêm (VAL-006).
2. Centre đã có template khác cùng Level, Language, Year: không thêm (VAL-007).
3. Bỏ hết Centre: không lưu (VAL-008).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-015 | Chỉ Centre thuộc Brand của template được áp dụng template. Mỗi Centre chỉ dùng một template cho mỗi Level, Language, Year (Scope BA). |
| BR-016 | Thêm Centre: mọi lớp của level ở Centre mới dùng ngay phiên bản đang publish (Scope BA). |
| BR-017 | Bỏ Centre: báo cáo đã chấm hoặc đang chấm ở Centre đó giữ nguyên template và phiên bản; báo cáo chưa bắt đầu không bắt đầu được. Trong kỳ nhập báo cáo đang mở, việc bỏ Centre phải được xác nhận sau cảnh báo (Scope BA). |
| BR-018 | Thay đổi Centre áp dụng không tạo phiên bản mới; hệ thống chỉ ghi log. Tài liệu tách việc chọn Centre khỏi bước publish, khác SRS LRN 2.1 Publish template và AC-LRN-001 (Scope BA 04/12/2026). |
| BR-019 | Kỳ nhập báo cáo đang mở là khoảng từ ngày bắt đầu nhập đến ngày kết thúc nhập của kỳ báo cáo (SRS LRN BR-LRN-005). |

#### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-006 | Thêm Centre không thuộc Brand của template. | Không thêm; báo Centre không thuộc Brand này (Scope BA). |
| VAL-007 | Thêm Centre đã có template khác cùng Level, Language, Year. | Không thêm; báo tên template Centre đang dùng (Scope BA). |
| VAL-008 | Lưu Centre áp dụng khi không còn Centre nào được chọn. | Cảnh báo “Chọn ít nhất một Centre áp dụng”; không lưu (Scope BA). |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-114: UI-US-004 - Áp dụng template cho Centre | https://bba-sms-crm.lovable.app/learning/setup?tab=checklists |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Tab Centre áp dụng | Danh sách | — | — | FR-012 | Centre, lớp của level ở từng Centre; báo cáo đã chấm theo phiên bản. |
| Sửa Centre áp dụng | Hộp thoại | Có, ít nhất 1 Centre | Centre đang áp dụng được chọn sẵn | FR-013;FR-014;FR-015;BR-015;BR-016;BR-017;VAL-006;VAL-007;VAL-008 | Toàn Brand hoặc Centre được chọn; danh sách Centre của Brand kèm số lớp của level; cảnh báo ảnh hưởng khi bỏ Centre trong kỳ nhập báo cáo. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-003 | Lưu Centre áp dụng của template: template, Centre, người thay đổi, thời điểm (Scope BA). |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-027 | N2 · English · 2026 v3 áp dụng cho Tampines, Mountbatten | HQ mở Sửa Centre áp dụng, thêm Damansara rồi Lưu | Damansara áp dụng ngay v3; template vẫn là v3; log có dòng thêm Damansara | FR-013;BR-016;BR-018;DATA-003 |
| AC-028 | Template thuộc Small Wonder; Odyssey Marina không thuộc Small Wonder | HQ thêm Odyssey Marina | không thêm; báo Centre không thuộc Brand này | FR-014;BR-015;VAL-006 |
| AC-029 | Tampines đã áp dụng template N2 · English · 2026 khác | HQ thêm Tampines vào template N2 · English · 2026 này | không thêm; báo tên template Tampines đang dùng | FR-014;BR-015;VAL-007 |
| AC-030 | Kỳ nhập báo cáo đang mở; Mountbatten có 2 báo cáo chưa bắt đầu và 1 báo cáo đang làm theo v3 | HQ bỏ Mountbatten rồi Lưu | hệ thống cảnh báo “2 báo cáo chưa bắt đầu sẽ không bắt đầu được; 1 báo cáo đang làm giữ v3”; HQ xác nhận thì lưu | FR-015;BR-017;BR-019 |
| AC-031 | Lớp Willows ở Mountbatten đang chấm báo cáo theo v3 | HQ bỏ Mountbatten rồi Lưu | báo cáo đang chấm của Willows giữ v3; báo cáo mới của Mountbatten không dùng template này | FR-013;BR-017 |
| AC-032 | Template chỉ áp dụng cho Tampines | HQ bỏ Tampines rồi Lưu | cảnh báo “Chọn ít nhất một Centre áp dụng”; không lưu | VAL-008 |
| AC-033 | N2 · English · 2026 v3 áp dụng cho 2 Centre | HQ mở tab Centre áp dụng | hiện 2 Centre, lớp N2 của từng Centre và số báo cáo đã chấm theo v3 | FR-012 |

#### Dependencies (Phụ thuộc)

US-002; Centre, lớp (SMS); báo cáo tiến bộ (SRS LRN 5.1); lịch báo cáo (BBA-117).

### 6.5 BBA-114: US-005 - Phiên bản và log

#### User Story

Là HQ Curriculum, tôi muốn xem phiên bản và log của template, để biết ai đã import, sửa, xóa, publish, đổi Centre áp dụng và khi nào.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-016 | Hệ thống phải hiển thị danh sách phiên bản của template: phiên bản, ngày hiệu lực, trạng thái, số objective, người publish (SRS LRN 2.1; Prototype). |
| FR-017 | Hệ thống phải lưu và hiển thị log của template: thao tác (import, copy, sửa, xóa, publish, thêm Centre, bỏ Centre), người thực hiện, thời điểm (Scope BA; SRS LRN 2.1: Template versions, who, when). |

#### Functional Flow - Main (Luồng chính)

1. HQ Curriculum mở một template và xem Versions (FR-016).
2. HQ Curriculum mở log; hệ thống hiển thị các lần thao tác, mới nhất trước (FR-017; BR-020).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-020 | Mỗi lần import, copy, sửa, xóa, publish, thêm hoặc bỏ Centre được ghi log với thao tác, người thực hiện, thời điểm (Scope BA; SRS LRN 2.1). |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-114: UI-US-005 - Phiên bản và log | https://bba-sms-crm.lovable.app/learning/setup?tab=checklists |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Versions | Danh sách | — | — | FR-016 | Phiên bản, Effective date, trạng thái, số objective, người publish. |
| Log | Danh sách | — | Mới nhất trước | FR-017;BR-020 | Thao tác, người thực hiện, thời điểm. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-004 | Lưu log: template, thao tác, người thực hiện, thời điểm (Scope BA). |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-034 | HQ Priya publish v3 với ngày hiệu lực 06/01/2026 | HQ mở Versions | có dòng v3 · Effective 06/01/2026 · Published · 15 objectives · Priya Nair | FR-016;DATA-002 |
| AC-035 | HQ Priya import lúc 10:00, publish lúc 11:00 và thêm Damansara lúc 14:00 ngày 02/12/2026 | HQ mở log của template | có dòng Import, Priya, 10:00; Publish, Priya, 11:00; Thêm Centre Damansara, Priya, 14:00 | FR-017;BR-020;DATA-004 |

#### Dependencies (Phụ thuộc)

US-002; US-004.

## 7. Phụ lục

### Phụ lục A. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRS này |
|---|---|
| Checklist template | Bộ domain, objective của một brand, level, ngôn ngữ, năm (SRS LRN BR-LRN-003; Prototype). |
| Draft / Scheduled / Published / Expired | Draft: đang chuẩn bị, chưa được dùng. Scheduled: đã publish, chờ đến ngày hiệu lực, chưa được dùng. Published: đang áp dụng. Expired: đã bị bản mới thay, chỉ để tra cứu (SRS LRN 2.1; Scope BA). |
| File mẫu | File import có các cột Domain, Sub-domain (tùy chọn), Objective; mỗi dòng một objective (Prototype). |
| Centre áp dụng | Các Centre có lớp của level dùng template; khai báo riêng, không tạo phiên bản (Scope BA). |

### Phụ lục B. Nguồn tham chiếu

| Tên viết tắt | Tài liệu | Ghi chú |
|---|---|---|
| SRS LRN | BBA-SMS-SRS-Learning v0.1 (14/10/2026): 2.1 Learning setup (View template list, Filter, Create, Edit, Import template from Excel, Reorder objectives, Publish template, View history), 5.1 Progress reports, BR-LRN-001, BR-LRN-003, BR-LRN-004, BR-LRN-005 | Nguồn chính. |
| Scope BA | Scope BBA-114 do BA chốt ngày 02/12/2026, 04/12/2026 và 05/12/2026 | Quản lý danh sách; thêm mới bằng import theo mẫu, xóa; quản lý objective; publish có ngày hiệu lực; áp dụng template cho Centre tách khỏi publish; lưu log. |
| Plane | Mô tả task BBA-114 trên Plane | Checklist templates per brand/level: domains, objectives, sequence; copy from previous year. |
| Prototype | Learning › Setup › Checklist templates: https://bba-sms-crm.lovable.app/learning/setup?tab=checklists (xem ngày 04/12/2026), gồm Hướng dẫn màn hình bước 14 đến 21; Learning › Progress reports | One template per brand and level; Import from Excel; Copy into next year; Edit as a new draft; Edit goal, Delete goal, ↑ ↓, Add; Where this is used; Publish (Effective from). |
| Curriculum Workflows | Quy trình chương trình học: Từ mục tiêu đến báo cáo phụ huynh, mục “English and Chinese are not translations of each other” (tra qua Let Quill) | Mỗi ngôn ngữ có checklist và domain riêng. |
