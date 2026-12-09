# Functional Requirements Specification — Checklist Templates – CRUD

**Dự án:** Busy Bees Asia SMS · **Module:** SMS — Learning › Learning setup · **Tính năng:** BBA-114 Checklist templates – CRUD  
**Mã tài liệu:** FRS-3.4.4.01_Checklist_Templates · **Sprint:** 5 · **Phiên bản:** 0.4 · **Trạng thái:** BẢN NHÁP CHỜ XÁC NHẬN · **Ngày:** 09/12/2026  
**Người soạn:** Business Analysis · **Người review:** HaiNguyen · **Người duyệt:** BBA

## 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 01/12/2026 | Business Analysis | Khởi tạo |  |

**Mức sẵn sàng:** Bản nháp đã có User Story, yêu cầu chức năng, quy tắc nghiệp vụ, quy tắc kiểm tra, yêu cầu dữ liệu và tiêu chí nghiệm thu.

## 2. Mục đích và bối cảnh

Tài liệu đặc tả việc quản lý checklist template trên SMS: HQ Admin, HQ Curriculum xem danh sách template; thêm mới bằng import theo file mẫu hoặc tạo thủ công; xóa template Draft hoặc Scheduled; publish template với ngày hiệu lực; quản lý domain, sub-domain, objective của template và copy template sang năm sau; quản lý Centre áp dụng template; hệ thống lưu Version và log.

## 3. Phạm vi và ranh giới phase

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Danh sách template, lọc theo Brand, Level, Language, Year, trạng thái; thêm mới bằng import theo file mẫu hoặc tạo thủ công; kiểm tra trùng bản nháp; publish với ngày hiệu lực, có thể có nhiều bản chờ hiệu lực; xóa template Draft hoặc Scheduled; thêm, sửa, xóa domain, sub-domain, objective; điều chỉnh thứ tự; copy sang năm sau kèm Centre áp dụng; sửa template Scheduled (chuyển về Draft); thêm, xóa Centre áp dụng; Version; log. | Thang chấm (BBA-115); portfolio layout (BBA-116); lịch báo cáo (BBA-117); năm học và kỳ (Learning setup › Academic year & terms); chấm báo cáo tiến bộ. |

## 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| HQ Admin, HQ Curriculum | Theo brand. | Tạo, import, publish, xóa template; quản lý domain, sub-domain, objective; quản lý Centre áp dụng. |
| Centre Director, giáo viên | Centre, lớp của mình. | Dùng template đang áp dụng khi chấm báo cáo; không sửa được. |

## 5. Tổng quan tính năng và phân rã chức năng

| Module | Tính năng | Mô tả | User Story |
|---|---|---|---|
| Learning setup | Danh sách, publish và xóa template | Lọc danh sách Version; publish với ngày hiệu lực; xóa Version Draft hoặc Scheduled. | BBA-114: US-001 |
| Learning setup | Tạo và soạn nội dung template | Tạo Version Draft bằng import, nhập thủ công, Copy to next year, Edit as a new draft hoặc sửa Version Scheduled; thêm, sửa, xóa, sắp xếp domain, sub-domain, objective. | BBA-114: US-002 |
| Learning setup | Quản lý Centre áp dụng của template | Xem, thêm, xóa Centre áp dụng; không xóa Centre đã có lớp chấm điểm. | BBA-114: US-003 |
| Learning setup | Version và log | Version; thao tác, người thực hiện, thời điểm. | BBA-114: US-004 |

## 6. Yêu cầu chức năng theo User Story

### 6.1 BBA-114: US-001 - Danh sách, publish và xóa template

#### User Story

Là HQ Curriculum, tôi muốn xem danh sách các Version của checklist template, publish Version đã soạn xong và xóa Version không còn dùng, để chỉ Version đã publish và đến ngày hiệu lực mới được dùng để báo cáo.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Hệ thống phải hiển thị danh sách Version của các template. Mỗi dòng là một Version: Brand, Level, Language, Year, Version, trạng thái (Draft, Scheduled, Published, Expired). |
| FR-002 | Hệ thống phải cho lọc theo Brand, Level, Language, Year, trạng thái. |
| FR-003 | HQ publish một Version ở trạng thái Draft với ngày hiệu lực. Ngày hiệu lực là hôm nay thì Version chuyển sang Published; ngày ở tương lai thì chuyển sang Scheduled. |
| FR-004 | HQ xóa một Version ở trạng thái Draft hoặc Scheduled sau khi xác nhận. Xóa không cần duyệt. |

#### Functional Flow - Main (Luồng chính)

1. HQ Curriculum mở Learning › Setup › Checklist templates và lọc danh sách (FR-001; FR-002; BR-001; BR-002).
2. HQ Curriculum chọn một Version ở trạng thái Draft đã soạn nội dung (US-002) và đã có Centre áp dụng (US-003), chọn Publish và nhập ngày hiệu lực (FR-003; BR-005; VAL-001; VAL-002; VAL-003).
3. Hệ thống chuyển Version sang Published hoặc Scheduled theo ngày hiệu lực (FR-003; BR-004; BR-006).

#### Functional Flow - Alternative (Luồng thay thế)

1. Publish khi template đang có Version Scheduled khác: Version vừa publish trở thành một Version Scheduled nữa với ngày hiệu lực riêng (BR-004; BR-006).
2. Xóa: HQ chọn Xóa trên Version ở trạng thái Draft hoặc Scheduled và xác nhận; Version đó không còn trong danh sách (FR-004; BR-007).

#### Functional Flow - Exception (Luồng ngoại lệ)

1. Publish mà chưa có Centre áp dụng: không hoàn tất publish (VAL-001).
2. Thiếu ngày hiệu lực hoặc ngày hiệu lực trước hôm nay: không publish (VAL-002).
3. Ngày hiệu lực trùng ngày hiệu lực của một bản Scheduled khác: không publish (VAL-003).
4. Version Published hoặc Expired: không có thao tác xóa (BR-007).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-001 | Checklist template do HQ Admin, HQ Curriculum thiết lập theo brand; Centre và giáo viên không sửa được. |
| BR-002 | Mỗi template thuộc một Brand, một Level, một Language, một Year. Tiếng Trung, tiếng Mã Lai là template riêng với domain và objective riêng, không phải bản dịch tiếng Anh. |
| BR-003 | Chỉ Version Published được dùng để báo cáo; Version Published áp dụng cho mọi lớp của level ở các Centre áp dụng (US-003). Version Draft và Scheduled không được dùng. |
| BR-004 | Mỗi template (Brand, Level, Language, Year) có tối đa một Version Draft, không giới hạn số Version Scheduled và đúng một Version Published đang áp dụng. Version Expired chỉ để tra cứu, không sửa, không xóa. |
| BR-005 | Ngày hiệu lực do HQ nhập khi publish, không có giá trị ngày mặc định, kể cả template copy từ năm trước, và không được trước hôm nay. |
| BR-006 | Vào ngày hiệu lực, Version Scheduled có ngày hiệu lực đó chuyển sang Published, Version Published trước đó chuyển sang Expired. |
| BR-007 | Chỉ xóa được Version ở trạng thái Draft hoặc Scheduled. Version Published và Expired không xóa được. |

#### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | Publish template chưa có Centre áp dụng nào. | Cảnh báo “Chọn ít nhất một Centre áp dụng”; không hoàn tất publish cho đến khi chọn Centre. |
| VAL-002 | Publish thiếu ngày hiệu lực, hoặc ngày hiệu lực trước hôm nay. | Không publish; báo “Chọn ngày hiệu lực từ hôm nay trở đi”. |
| VAL-003 | Publish với ngày hiệu lực trùng ngày hiệu lực của một bản Scheduled khác của cùng template. | Không publish; báo “Ngày hiệu lực đã có bản chờ hiệu lực khác”. |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-114: UI-US-001 - Danh sách, publish và xóa template | https://bba-sms-crm.lovable.app/learning/setup?tab=checklists |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Brand / Level / Language / Year / Trạng thái | Bộ lọc | Không | — | FR-002;BR-002 | Language: English, Chinese, Malay. |
| Trạng thái, Version | Hiển thị | — | — | FR-001 | Ví dụ Published · v3. |
| Publish this checklist | Hộp thoại | Effective from: Có | Effective from để trống; chỉ ở Draft | FR-003;BR-005;VAL-001;VAL-002;VAL-003 | Chọn ngày hiệu lực. |
| Xóa Version | Thao tác | — | Chỉ ở Draft hoặc Scheduled | FR-004;BR-007 | Hỏi xác nhận rồi xóa. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-001 | Lưu template: Brand, Level, Language, Year, Version, trạng thái; domain, sub-domain, objective, thứ tự. |
| DATA-002 | Mỗi bản lưu Version, trạng thái, ngày hiệu lực, số objective, người tạo, người publish. |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-001 | Small Wonder · N2 · English · 2026 có v3 Published | HQ lọc đúng bộ lọc đó | hiện Published · v3 | FR-001;FR-002;DATA-001 |
| AC-002 | N2 có template English, Chinese, Malay | HQ đổi Language sang Chinese | hiện template tiếng Trung riêng | FR-002;BR-002 |
| AC-003 | Centre Director mở Checklist templates | CD tìm thao tác tạo, import, sửa, xóa, publish | không có thao tác này | BR-001 |
| AC-004 | N2 · English · 2026 v3 Published áp dụng cho Tampines; HQ import Draft v4 | HQ mở Publish của v4 | Draft v4 chưa có Centre áp dụng; HQ phải chọn Centre trước khi publish | BR-011;VAL-001 |
| AC-005 | Draft N2 · English · 2027 v1 có Centre áp dụng; chưa có bản N2 · English nào đang áp dụng | HQ publish với ngày hiệu lực 04/01/2027 | template ở trạng thái Scheduled, chưa lớp nào dùng; đến 04/01/2027 chuyển sang Published | FR-003;BR-003;BR-004;BR-006 |
| AC-006 | Draft N2 · English · 2027 | HQ publish mà để trống ngày hiệu lực, hoặc chọn ngày hôm qua | không publish; báo chọn ngày hiệu lực từ hôm nay trở đi | BR-005;VAL-002 |
| AC-007 | v3 Published; v4 Scheduled ngày 01/03/2027; HQ có Draft v5 | HQ publish Draft với ngày hiệu lực 01/06/2027 | v5 Scheduled ngày 01/06/2027; v4 vẫn Scheduled ngày 01/03/2027 | FR-003;BR-004 |
| AC-008 | v4 Scheduled ngày 01/03/2027, v5 Scheduled ngày 01/06/2027 | đến 00:00 ngày 01/03/2027 rồi 00:00 ngày 01/06/2027 giờ Centre | v4 chuyển sang Published, v3 chuyển sang Expired; đến 01/06/2027 v5 chuyển sang Published, v4 chuyển sang Expired | BR-006;BR-012 |
| AC-009 | v4 Scheduled ngày 01/03/2027 | HQ publish Draft với ngày hiệu lực 01/03/2027 | không publish; báo ngày hiệu lực đã có bản chờ hiệu lực khác | VAL-003 |
| AC-010 | N2 · English · 2027 có Draft v5 | HQ chọn Xóa và xác nhận, sau đó import file mới | v5 không còn trong danh sách; bản nháp mới là v6 | FR-004;BR-012;BR-007 |
| AC-011 | v3 Published; v4 Scheduled ngày 01/03/2027 | ngày 20/02/2027 HQ xóa v4 và xác nhận | v4 không còn trong danh sách; v3 tiếp tục là Published sau ngày 01/03/2027 | FR-004;BR-007 |
| AC-012 | Template Published hoặc Expired | HQ tìm thao tác xóa | không có thao tác xóa | BR-007 |

#### Dependencies (Phụ thuộc)

Năm học (Learning setup › Academic year & terms); báo cáo tiến bộ; US-003. US-002.

### 6.2 BBA-114: US-002 - Tạo và soạn nội dung template

#### User Story

Là HQ Curriculum, tôi muốn tạo Version mới của template bằng import, nhập thủ công, Copy to next year hoặc Edit as a new draft, rồi thêm, sửa, xóa và sắp xếp domain, sub-domain, objective, để mọi lớp của level dùng đúng bộ objective khi chấm.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-005 | HQ tải file mẫu, chọn Brand, Level, Language, Year rồi import file để tạo Version mới ở trạng thái Draft. |
| FR-006 | HQ tạo thủ công: trên màn Tạo template, chọn Brand, Level, Language, Year, nhập domain, sub-domain, objective rồi lưu thành Version mới ở trạng thái Draft. |
| FR-007 | Trước khi tạo Version Draft bằng bất kỳ cách nào, hệ thống kiểm tra trùng theo BR-010. Nếu trùng, hệ thống cảnh báo và không tạo. |
| FR-008 | Hệ thống phải hiển thị nội dung (domain, sub-domain, objective) của Version đang mở. |
| FR-009 | Trên Draft, hệ thống cho thêm, sửa, xóa domain, sub-domain, objective và điều chỉnh thứ tự objective trong domain, sub-domain. |
| FR-010 | Hệ thống cho copy template sang năm học kế tiếp: chép toàn bộ domain, sub-domain, objective, thứ tự và Centre áp dụng của template đó sang một template mới của năm kế tiếp, ở trạng thái Draft. |
| FR-011 | Version Published không sửa trực tiếp. Edit as a new draft tạo bản sao của Version Published đó (domain, sub-domain, objective, thứ tự và Centre áp dụng) thành Version Draft mới cùng Brand, Level, Language, Year để HQ sửa thay vì import file mới; có kiểm tra trùng theo BR-010. |
| FR-012 | HQ sửa được Version Scheduled. Khi HQ bắt đầu sửa, hệ thống hỏi xác nhận rồi chuyển Version đó về Draft theo BR-016. |

#### Functional Flow - Main (Luồng chính)

1. HQ Curriculum chọn Tạo template, rồi import file theo file mẫu (FR-005; BR-008; VAL-004) hoặc nhập thủ công trên màn Tạo template (FR-006).
2. Hệ thống kiểm tra trùng (FR-007; BR-010; VAL-005), cấp Version (BR-012) và tạo Version ở trạng thái Draft chưa có Centre áp dụng (BR-009; BR-011).
3. HQ Curriculum mở màn Objectives của Version Draft, thêm, sửa, xóa domain, sub-domain, objective và điều chỉnh thứ tự (FR-008; FR-009; BR-013; VAL-006).
4. HQ Curriculum chọn Centre áp dụng (US-003) rồi publish (US-001).

#### Functional Flow - Alternative (Luồng thay thế)

1. Copy sang năm sau: HQ chọn Copy to next year trên template nguồn; hệ thống tạo Draft của năm kế tiếp với đủ domain, sub-domain, objective, thứ tự và Centre áp dụng (FR-010; BR-011; VAL-007).
2. Version Scheduled: HQ chọn sửa và xác nhận; Version chuyển về Draft, giữ số Version và Centre áp dụng, bỏ ngày hiệu lực (FR-012; BR-016; VAL-005).
3. Version Published: HQ chọn Edit as a new draft; hệ thống kiểm tra trùng, cấp Version mới và tạo Version Draft là bản sao, kể cả Centre áp dụng (FR-011; BR-010; BR-011; BR-012; VAL-005).

#### Functional Flow - Exception (Luồng ngoại lệ)

1. File có dòng thiếu Domain, Sub-domain hoặc Objective, hoặc sai cột so với file mẫu: báo lỗi theo từng dòng, không tạo template (VAL-004).
2. Template đã có Version Draft: không tạo thêm Version Draft, kể cả bằng Edit as a new draft hoặc sửa Version Scheduled (VAL-005).
3. Thao tác làm template không còn domain, sub-domain hoặc objective nào: không lưu (VAL-006).
4. Năm đích đã có template cùng brand, level, ngôn ngữ: không tạo bản copy (VAL-007).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-008 | File import phải theo file mẫu: mỗi dòng một objective, gồm Domain, Sub-domain, Objective. |
| BR-009 | Version mới import, mới tạo thủ công, mới copy, mới tạo bằng Edit as a new draft hoặc đang sửa ở trạng thái Draft; Version Draft chưa được dùng để lên báo cáo. |
| BR-010 | Mỗi Version được xác định bằng Brand, Level, Language, Year, số Version và trạng thái. Hệ thống không cho tạo Version Draft (import, tạo thủ công, Edit as a new draft, chuyển Scheduled về Draft) khi cùng Brand, Level, Language, Year đã có một Version ở trạng thái Draft. |
| BR-011 | Copy to next year và Edit as a new draft chép cả danh sách Centre áp dụng sang Draft mới. Draft tạo bằng import hoặc tạo thủ công chưa có Centre áp dụng; HQ chọn Centre trước khi publish. |
| BR-012 | Số Version là số thứ tự (v1, v2, v3…) trong cùng Brand, Level, Language, Year. Hệ thống cấp số Version khi tạo Version Draft, bằng số lớn nhất đã cấp cộng 1. Số Version giữ nguyên khi publish, khi chuyển Scheduled về Draft và khi Scheduled chuyển sang Published. Số đã cấp không dùng lại, kể cả khi Version đó bị xóa. Template mới tạo bằng Copy to next year bắt đầu từ v1 của Year mới. |
| BR-013 | Nội dung của mỗi template trên hệ thống (không phải file import) phải có ít nhất một domain, một sub-domain và một objective, dù template được tạo bằng import, tạo thủ công, copy hay sửa trên Draft. |
| BR-014 | Báo cáo đã bắt đầu chấm giữ Version tại thời điểm bắt đầu chấm. Cách cấp số Version theo BR-012. |
| BR-015 | Mọi lớp của level ở các Centre áp dụng dùng chung một bộ objective của template; objective không khác nhau theo từng lớp. |
| BR-016 | Khi Version Scheduled chuyển về Draft: ngày hiệu lực bị xóa; số Version và danh sách Centre áp dụng giữ nguyên. Chỉ chuyển được khi cùng Brand, Level, Language, Year chưa có Version Draft khác (BR-010). |

#### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-004 | Dòng thiếu Domain, Sub-domain hoặc Objective, hoặc file sai cột so với file mẫu. | Báo lỗi theo từng dòng, không tạo template. |
| VAL-005 | Tạo Version Draft khi cùng Brand, Level, Language, Year đã có Version Draft. | Không tạo; báo “Template đã có bản nháp {Version}. Sửa hoặc xóa bản nháp đó trước.” |
| VAL-006 | Lưu hoặc publish template không còn domain, sub-domain hoặc objective nào. | Không lưu; báo “Template cần ít nhất một domain, một sub-domain và một objective” (BR-013). |
| VAL-007 | Năm đích đã có template cùng brand, level, ngôn ngữ. | Không tạo bản copy, báo năm đích đã có template. |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-114: UI-US-002 - Tạo và soạn nội dung template | https://bba-sms-crm.lovable.app/learning/setup?tab=checklists |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Import from Excel | Hộp thoại | — | — | FR-005;FR-007;BR-008;VAL-004;VAL-005 | Download sample file; tải file; The file sets the order outright. |
| Tạo template | Màn hình | Brand, Level, Language, Year: Có | — | FR-006;FR-007;BR-013;VAL-005;VAL-006 | Chọn Brand, Level, Language, Year; thêm domain, sub-domain, objective; Lưu nháp. |
| Objectives | Danh sách | — | Theo domain | FR-008 | Domain, sub-domain, số objective; objective có số thứ tự. |
| Thêm / Sửa / Xóa domain, sub-domain, objective; ↑ / ↓ | Thao tác | — | Ở Draft; ở Scheduled thì chuyển về Draft trước | FR-009;FR-012;BR-013;VAL-006 | Thêm, sửa, xóa từng domain, sub-domain, objective; điều chỉnh thứ tự objective. |
| Edit as a new draft | Thao tác | — | Chỉ ở Published | FR-011;BR-010;VAL-005 | Tạo bản sao thành Draft mới, Version mới, giữ Centre áp dụng. |
| Copy to next year | Thao tác | — | — | FR-010;VAL-007 | Tạo Draft năm kế tiếp, chép cả Centre áp dụng. |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-013 | N2 · English · 2027 chưa có bản nào | HQ import file 15 dòng cho Small Wonder · N2 · English · 2027 | có template Draft v1 với 15 objective theo domain | FR-005;BR-008;BR-009;BR-012 |
| AC-014 | File có dòng 5 thiếu Sub-domain | HQ import | báo lỗi dòng 5, không tạo template | VAL-004 |
| AC-015 | N2 · Chinese · 2027 chưa có bản nào | HQ tạo thủ công với domain Literacy, sub-domain Reading, objective “Reads simple words” rồi Lưu nháp | có template Draft v1 với 1 domain, 1 sub-domain, 1 objective | FR-006;BR-009;BR-012;BR-013 |
| AC-016 | N2 · English · 2027 đang có Draft v2 | HQ import file mới cho N2 · English · 2027 | không tạo; báo template đã có bản nháp v2 | FR-007;BR-010;VAL-005 |
| AC-017 | Draft 2027 vừa import | giáo viên làm báo cáo | báo cáo không dùng Draft | BR-009;BR-003 |
| AC-018 | Small Wonder · N2 · English · 2026 v3 có 4 domain, 15 objective | HQ mở màn Objectives | hiện Literacy 5, Numeracy 4, Motor Skills 3, Social-Emotional 3, objective có số thứ tự | FR-008 |
| AC-019 | Draft N2 · English · 2027 | HQ đổi tên domain Literacy thành Language & Literacy, thêm sub-domain Reading và objective “Reads simple words” | Draft lưu domain mới tên, sub-domain Reading và objective mới | FR-009 |
| AC-020 | Draft N2 · English · 2027 | HQ thêm objective “Counts to 30” vào Numeracy và chuyển nó lên đầu | Numeracy có 5 objective, “Counts to 30” ở vị trí 1 | FR-009 |
| AC-021 | Draft chỉ còn 1 domain, 1 sub-domain, 1 objective | HQ xóa objective cuối cùng và lưu | không lưu; báo template cần ít nhất một domain, một sub-domain và một objective | BR-013;VAL-006 |
| AC-022 | Small Wonder · N2 · English · 2026 có 15 objective, áp dụng cho Tampines và Bukit Timah; 2027 chưa có template | HQ chọn Copy to next year | có template 2027 · Draft v1 · 15 objective cùng thứ tự, Centre áp dụng Tampines và Bukit Timah | FR-010;BR-011;BR-012 |
| AC-023 | 2027 đã có template N2 · English | HQ chọn Copy to next year từ 2026 | không tạo bản copy, báo năm đích đã có template | VAL-007 |
| AC-024 | N2 · English · 2026 v3 Published, 15 objective, áp dụng cho Tampines; chưa có Draft | HQ chọn Edit as a new draft trên v3 | có Draft v4 với 15 objective cùng thứ tự, Centre áp dụng Tampines; v3 vẫn Published và không sửa trực tiếp được | FR-011;BR-011;BR-012 |
| AC-025 | N2 · English · 2026 v3 Published; đang có Draft v4 | HQ chọn Edit as a new draft trên v3 | không tạo; báo template đã có bản nháp v4 | FR-011;BR-010;VAL-005 |
| AC-026 | v4 Scheduled ngày 01/03/2027, áp dụng cho Tampines; chưa có Draft | HQ sửa objective của v4 và xác nhận chuyển về Draft | v4 ở trạng thái Draft, ngày hiệu lực trống, Version vẫn là v4, Centre áp dụng vẫn là Tampines | FR-012;BR-016 |
| AC-027 | v4 Scheduled; đang có Draft v5 | HQ chọn sửa v4 | không chuyển; báo template đã có bản nháp v5; v4 giữ Scheduled | BR-010;BR-016;VAL-005 |
| AC-028 | v3 Published; lớp Sunbeams đã bắt đầu chấm 1 báo cáo theo v3 | v4 chuyển sang Published | báo cáo của Sunbeams vẫn theo v3; mọi lớp của level dùng chung bộ objective theo từng Version | BR-014;BR-015 |

#### Dependencies (Phụ thuộc)

US-001; US-003.

### 6.3 BBA-114: US-003 - Quản lý Centre áp dụng của template

#### User Story

Là HQ Curriculum, tôi muốn xem, thêm và xóa Centre áp dụng của template, để không phải tạo Version mới chỉ vì đổi Centre.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-013 | Trong màn Objectives của một template, tab “Centre áp dụng” hiển thị danh sách Centre đang áp dụng template. |
| FR-014 | Hệ thống cho HQ thêm hoặc xóa Centre áp dụng: chọn Toàn Brand hoặc chọn từng Centre. Sửa Centre áp dụng không tạo Version mới. |
| FR-015 | Thêm Centre: HQ chọn một hoặc nhiều Centre của Brand chưa có trong danh sách rồi lưu. |
| FR-016 | Xóa Centre: HQ chọn xóa một Centre khỏi danh sách và xác nhận. Hệ thống kiểm tra theo BR-018. |

#### Functional Flow - Main (Luồng chính)

1. HQ Curriculum mở template, tab Centre áp dụng (FR-013).
2. HQ chọn Thêm Centre, chọn Centre rồi Lưu (FR-014; FR-015; BR-017).
3. HQ chọn Xóa trên một Centre và xác nhận; hệ thống kiểm tra lớp chấm điểm nếu template đang Published (FR-016; BR-018; VAL-008).
4. Hệ thống cập nhật Centre áp dụng và ghi log (VAL-009; BR-019; BR-020).

#### Functional Flow - Alternative (Luồng thay thế)

1. HQ chọn Toàn Brand: mọi Centre của Brand áp dụng template (FR-014).

#### Functional Flow - Exception (Luồng ngoại lệ)

1. Centre đã có lớp chấm điểm theo template Published: không xóa (VAL-008).
2. Bỏ hết Centre: không lưu (VAL-009).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-017 | Thêm Centre: mọi lớp của level ở Centre mới dùng ngay Version đang publish. |
| BR-018 | Xóa Centre khỏi template Published chỉ được khi Centre đó chưa có lớp chấm điểm theo template. Lớp chấm điểm là lớp đã có ít nhất một báo cáo bắt đầu chấm theo template. Template Draft hoặc Scheduled thì xóa Centre không cần kiểm tra. |
| BR-019 | Thay đổi Centre áp dụng không tạo Version mới; hệ thống chỉ ghi log. Tài liệu tách việc chọn Centre khỏi bước publish. |
| BR-020 | Template phải còn ít nhất một Centre áp dụng. |

#### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-008 | Xóa Centre đã có lớp chấm điểm theo template Published. | Không xóa; báo “Centre đã có lớp chấm điểm theo template này” (BR-018). |
| VAL-009 | Lưu Centre áp dụng khi không còn Centre nào được chọn. | Cảnh báo “Chọn ít nhất một Centre áp dụng”; không lưu (BR-020). |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-114: UI-US-003 - Quản lý Centre áp dụng của template | https://bba-sms-crm.lovable.app/learning/setup?tab=checklists |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Tab Centre áp dụng | Danh sách | — | Trong màn Objectives của template | FR-013 | Centre đang áp dụng; các lớp của level ở từng Centre; số báo cáo đã chấm theo từng Version. |
| Thêm Centre | Hộp thoại | Có, ít nhất 1 Centre | — | FR-014;FR-015;BR-017 | Toàn Brand hoặc chọn từng Centre của Brand chưa có trong danh sách. |
| Xóa Centre | Thao tác | — | Trên từng dòng Centre | FR-016;BR-018;VAL-008;VAL-009 | Hỏi xác nhận; Centre đã có lớp chấm điểm theo template Published thì không xóa được. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-003 | Lưu Centre áp dụng của template: template, Centre, người thay đổi, thời điểm. |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-029 | N2 · English · 2026 v3 áp dụng cho 2 Centre | HQ mở tab Centre áp dụng trong màn Objectives của v3 | hiện 2 Centre, lớp N2 của từng Centre và số báo cáo đã chấm theo v3 | FR-013 |
| AC-030 | N2 · English · 2026 v3 áp dụng cho Tampines, Mountbatten | HQ chọn Thêm Centre, chọn Damansara rồi Lưu | Damansara áp dụng ngay v3; template vẫn là v3; log có dòng thêm Damansara | FR-014;FR-015;BR-017;BR-019;DATA-003 |
| AC-031 | v3 Published áp dụng cho Tampines, Mountbatten; lớp Willows ở Mountbatten đã bắt đầu chấm 1 báo cáo theo v3 | HQ chọn Xóa trên Mountbatten và xác nhận | không xóa; báo Centre đã có lớp chấm điểm theo template này | FR-016;BR-018;VAL-008 |
| AC-032 | v3 Published áp dụng cho Tampines, Damansara; Damansara chưa có báo cáo nào bắt đầu chấm theo v3 | HQ chọn Xóa trên Damansara và xác nhận | Damansara bị xóa khỏi Centre áp dụng; log có dòng xóa Damansara | FR-016;BR-018 |
| AC-033 | Template chỉ áp dụng cho Tampines | HQ xóa Tampines | cảnh báo “Chọn ít nhất một Centre áp dụng”; không lưu | BR-020;VAL-009 |

#### Dependencies (Phụ thuộc)

US-001; Centre, lớp (SMS); báo cáo tiến bộ.

### 6.4 BBA-114: US-004 - Version và log

#### User Story

Là HQ Curriculum, tôi muốn xem các Version và log của template, để biết ai đã tạo, import, sửa, xóa, publish, đổi Centre áp dụng và khi nào.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-017 | Hệ thống phải hiển thị danh sách Version của template: Version, ngày hiệu lực, trạng thái, số objective, người publish. |
| FR-018 | Hệ thống phải lưu và hiển thị log của template: thao tác (tạo thủ công, import, copy, Edit as a new draft, sửa, publish, chuyển Scheduled về Draft, xóa template, thêm Centre, xóa Centre), người thực hiện, thời điểm. |

#### Functional Flow - Main (Luồng chính)

1. HQ Curriculum mở một template và xem Versions (FR-017).
2. HQ Curriculum mở log; hệ thống hiển thị các lần thao tác, mới nhất trước (FR-018; BR-021).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-021 | Mỗi lần tạo thủ công, import, copy, Edit as a new draft, sửa, publish, chuyển Scheduled về Draft, xóa template, thêm hoặc xóa Centre được ghi log với thao tác, người thực hiện, thời điểm. |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-114: UI-US-004 - Version và log | https://bba-sms-crm.lovable.app/learning/setup?tab=checklists |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Versions | Danh sách | — | — | FR-017 | Version, Effective date, trạng thái, số objective, người publish. |
| Log | Danh sách | — | Mới nhất trước | FR-018;BR-021 | Thao tác, người thực hiện, thời điểm. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-004 | Lưu log: template, thao tác, người thực hiện, thời điểm. |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-034 | HQ Priya publish v3 với ngày hiệu lực 06/01/2026 | HQ mở Versions | có dòng v3 · Effective 06/01/2026 · Published · 15 objectives · Priya Nair | FR-017;DATA-002 |
| AC-035 | HQ Priya import lúc 10:00, publish lúc 11:00 và thêm Damansara lúc 14:00 ngày 02/12/2026 | HQ mở log của template | có dòng Import, Priya, 10:00; Publish, Priya, 11:00; Thêm Centre Damansara, Priya, 14:00 | FR-018;BR-021;DATA-004 |

#### Dependencies (Phụ thuộc)

US-001; US-003.

## 7. Phụ lục

### Phụ lục A. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRS này |
|---|---|
| Checklist template | Bộ checklist của một Brand, Level, Language, Year. Một template có nhiều Version. |
| Draft / Scheduled / Published / Expired | Draft: đang chuẩn bị, chưa được dùng. Scheduled: đã publish, chờ đến ngày hiệu lực, chưa được dùng. Published: đang áp dụng. Expired: đã bị bản mới thay, chỉ để tra cứu. |
| Version | Một bản của template, có số Version (v1, v2, v3…) và trạng thái riêng; mỗi dòng trong danh sách Checklist templates là một Version. Số Version cấp khi tạo Version Draft (BR-012). |
| File mẫu | File import có các cột Domain, Sub-domain, Objective; mỗi dòng một objective. |
| Centre áp dụng | Các Centre có lớp của level dùng template; khai báo riêng, không tạo Version. |
| Lớp chấm điểm | Lớp đã có ít nhất một báo cáo bắt đầu chấm theo template. |
