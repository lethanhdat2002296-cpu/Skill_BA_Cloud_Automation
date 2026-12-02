# Functional Requirements Specification — Portfolio Layouts – CRUD

**Dự án:** Busy Bees Asia SMS · **Module:** SMS — Learning › Learning setup · **Tính năng:** BBA-116 Portfolio layouts – CRUD  
**Mã tài liệu:** FRD-3.4.4.04_Portfolio_Layouts · **Sprint:** 5 · **Phiên bản:** 0.3 · **Trạng thái:** BẢN NHÁP CHỜ XÁC NHẬN · **Ngày:** 02/12/2026  
**Người soạn:** Business Analysis · **Người review:** HaiNguyen · **Người duyệt:** BBA

## 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 01/12/2026 | Business Analysis | Khởi tạo |  |
| 0.2 | 02/12/2026 | Business Analysis | Viết lại theo scope BA review, prototype và tài liệu tra qua Let Quill. |  |
| 0.3 | 02/12/2026 | Business Analysis | Viết lại theo scope BA chốt và trao đổi với khách hàng: phase 1 import layout từ Taidii và duyệt, publish; quản lý Class; portfolio của lớp chỉ dùng layout đã publish; lưu log. |  |

**Mức sẵn sàng:** Đã đặc tả User Story, FR, quy tắc, kiểm tra, dữ liệu, tiêu chí nghiệm thu; còn câu hỏi mở ở mục 7.

## 2. Mục đích và bối cảnh

Tài liệu đặc tả Portfolio layout trên SMS ở phase 1: HQ Admin và HQ Curriculum import các layout đang dùng trên Taidii, duyệt và publish; quản lý thông tin Class; giáo viên tạo portfolio cho lớp với layout đã publish; hệ thống lưu log của layout và Class (Scope BA; TĐ KH; Plane BBA-116).

## 3. Phạm vi và ranh giới phase

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Xem danh sách layout theo brand; import layout từ Taidii; duyệt, publish layout; tạo, sửa, xoá Class; tạo, sửa, xoá portfolio của lớp với layout đã publish; log của layout và Class. | Thiết kế layout trên hệ thống (phase 1 chỉ import, TĐ KH); làm nội dung, duyệt, publish portfolio của trẻ cho phụ huynh (SRS LRN 6.1); checklist template (BBA-114); lịch phát hành (BBA-117). |

## 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| HQ Admin, HQ Curriculum | Theo brand. | Import, duyệt, publish layout; quản lý Class (TĐ KH; Scope BA; SRS LRN BR-LRN-001). |
| Giáo viên | Lớp được phân công. | Tạo, sửa, xoá portfolio của lớp, chỉ chọn layout đã publish (Scope BA; TĐ KH); không sửa layout (SRS LRN BR-LRN-001). |

## 5. Tổng quan tính năng và phân rã chức năng

| Module | Tính năng | Mô tả | User Story |
|---|---|---|---|
| Learning setup | Quản lý Portfolio layout | Danh sách layout theo brand; phase 1 chỉ import. | BBA-116: US-001 |
| Learning setup | Import và duyệt layout | Import layout từ Taidii; duyệt, publish. | BBA-116: US-002 |
| Learning setup | Quản lý Class | Tạo, sửa, xoá Class; layout của lớp. | BBA-116: US-003 |
| Learning | Portfolio của lớp | Giáo viên tạo, sửa, xoá portfolio với layout đã publish. | BBA-116: US-004 |
| Learning setup | Log | Log của layout và Class. | BBA-116: US-005 |

## 6. Yêu cầu chức năng theo User Story

### 6.1 BBA-116: US-001 - Quản lý Portfolio layout

#### User Story

Là HQ Curriculum, tôi muốn xem danh sách Portfolio layout của từng brand, để biết các layout đang có và trạng thái của chúng.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Hệ thống phải cho chọn brand và hiển thị danh sách layout của brand: tên, mô tả, trạng thái, ngày duyệt (Prototype; SRS LRN 2.1). |

#### Functional Flow - Main (Luồng chính)

1. HQ Curriculum mở Learning › Setup › Portfolio layouts và chọn brand (FR-001).
2. Hệ thống hiển thị danh sách layout của brand (FR-001; BR-002).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-001 | Layout do HQ Admin và HQ Curriculum quản lý theo brand; Centre và giáo viên không sửa được (TĐ KH; SRS LRN BR-LRN-001). |
| BR-002 | Phase 1 không thiết kế layout trên hệ thống; layout có trong danh sách chỉ qua import (TĐ KH; Scope BA). |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-116: UI-US-001 - Quản lý Portfolio layout | https://bba-sms-crm.lovable.app/learning/setup?tab=layouts |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Brand | Chọn | Có | Brand đầu tiên | FR-001;BR-001 | Brand của layout. |
| Thẻ layout | Danh sách | — | Layout của brand | FR-001;BR-002 | Tên, mô tả, trạng thái, ngày duyệt. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-001 | Lưu layout theo brand: tên, mô tả, trạng thái, ngày duyệt (Prototype; SRS LRN 2.1). |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-001 | Small Wonder có 3 layout: Milestone book, Term journal, Bilingual double page | HQ chọn brand Small Wonder | hiện 3 layout với tên, mô tả, trạng thái, ngày duyệt | FR-001;DATA-001 |
| AC-002 | HQ mở Portfolio layouts | HQ tìm thao tác thiết kế layout mới | không có thao tác này; chỉ có import | BR-002 |
| AC-003 | Centre Director mở Portfolio layouts | CD tìm thao tác import, duyệt | không có thao tác này | BR-001 |

#### Dependencies (Phụ thuộc)

Brand (Organisation, SMS).

### 6.2 BBA-116: US-002 - Import và duyệt Portfolio layout

#### User Story

Là HQ Curriculum, tôi muốn import các layout đang dùng trên Taidii và duyệt chúng, để các trường chọn được layout đã publish.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-002 | Hệ thống phải cho HQ Admin, HQ Curriculum import layout vào brand; layout mới import ở trạng thái Chờ duyệt (Scope BA; TĐ KH). |
| FR-003 | Hệ thống phải cho HQ Admin, HQ Curriculum duyệt layout Chờ duyệt; layout được duyệt chuyển sang Đã publish và lưu ngày duyệt (Scope BA; TĐ KH; Prototype). |

#### Functional Flow - Main (Luồng chính)

1. HQ Curriculum chọn brand và import layout (FR-002; BR-003).
2. Hệ thống thêm layout vào danh sách với trạng thái Chờ duyệt (FR-002).
3. HQ Curriculum duyệt layout (FR-003).
4. Hệ thống chuyển layout sang Đã publish, lưu ngày duyệt (FR-003; BR-004).

#### Functional Flow - Exception (Luồng ngoại lệ)

1. File import không đúng định dạng: không import, báo lỗi (VAL-001).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-003 | Phase 1 import các layout mà khách hàng đang dùng trên Taidii (TĐ KH). Định dạng file import: OQ-01. |
| BR-004 | Chỉ layout Đã publish được chọn khi tạo portfolio và khi gán cho Class (TĐ KH; Scope BA). |

#### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | File import không đúng định dạng. | Không import, báo lỗi (OQ-01). |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-116: UI-US-002 - Import và duyệt Portfolio layout | https://bba-sms-crm.lovable.app/learning/setup?tab=layouts |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Import | Thao tác | — | — | FR-002;VAL-001 | Import layout vào brand đang chọn. |
| Duyệt | Thao tác | — | Chỉ hiện với layout Chờ duyệt | FR-003 | Publish layout. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-002 | Trạng thái layout: Chờ duyệt, Đã publish (Scope BA; TĐ KH). |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-004 | Small Wonder có 3 layout Đã publish | HQ import layout Monthly journal | danh sách có 4 layout; Monthly journal ở trạng thái Chờ duyệt | FR-002;BR-003;DATA-002 |
| AC-005 | Monthly journal Chờ duyệt | HQ duyệt Monthly journal ngày 02/12/2026 | Monthly journal Đã publish, ngày duyệt 02/12/2026 | FR-003;BR-004 |
| AC-006 | Monthly journal Chờ duyệt | giáo viên tạo portfolio và mở danh sách layout | không có Monthly journal | BR-004 |
| AC-007 | HQ chọn file sai định dạng | HQ import | không import, báo lỗi | VAL-001 |

#### Dependencies (Phụ thuộc)

US-001.

### 6.3 BBA-116: US-003 - Quản lý Class

#### User Story

Là HQ Curriculum, tôi muốn tạo, sửa, xoá Class và gán layout cho lớp, để biết mỗi lớp dùng layout nào trong năm học.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-004 | Hệ thống phải hiển thị danh sách Class theo năm học của brand: lớp, Centre, level, layout (Prototype). |
| FR-005 | Hệ thống phải cho tạo, sửa, xoá Class: lớp, Centre, level, layout; layout chọn từ danh sách Đã publish của brand; lớp chưa gán layout hiện “Choose a layout” (Scope BA; Prototype). |

#### Functional Flow - Main (Luồng chính)

1. HQ Curriculum mở danh sách Class của năm học (FR-004).
2. HQ Curriculum tạo Class mới hoặc sửa Class: nhập lớp, Centre, level, chọn layout (FR-005; BR-004; BR-005).
3. Hệ thống lưu Class (FR-005).

#### Functional Flow - Alternative (Luồng thay thế)

1. HQ Curriculum xoá Class chưa có portfolio: Class không còn trong danh sách (FR-005; BR-006).

#### Functional Flow - Exception (Luồng ngoại lệ)

1. Class đã có portfolio: không xoá được (BR-006; VAL-002).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-005 | Layout chọn theo từng lớp (Prototype; TĐ KH: các trường chọn layout đã publish). SRS LRN BR-LRN-006 ghi mọi lớp của brand dùng cùng layout; tài liệu này theo scope BA chốt 02/12/2026. |
| BR-006 | Class đã có portfolio không bị xoá (SRS GEN BR-GEN-005). |

#### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-002 | Xoá Class đã có portfolio. | Không xoá (SRS GEN BR-GEN-005). |
| VAL-003 | Lưu Class thiếu lớp, Centre hoặc level. | Không lưu, báo trường bắt buộc. |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-116: UI-US-003 - Quản lý Class | https://bba-sms-crm.lovable.app/learning/setup?tab=layouts |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Lớp | Văn bản | Có | — | FR-005;VAL-003 | Tên lớp. |
| Centre | Chọn | Có | — | FR-005;VAL-003 | Centre của brand. |
| Level | Chọn | Có | — | FR-005;VAL-003 | Level của lớp. |
| Layout | Chọn | Không | “Choose a layout” | FR-005;BR-004;BR-005 | Layout Đã publish của brand. |
| Thêm / Sửa / Xoá | Thao tác | — | — | FR-005;BR-006;VAL-002 | Quản lý Class. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-003 | Lưu Class theo năm học: lớp, Centre, level, layout (Prototype). |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-008 | Năm 2026 Small Wonder có lớp Sunbeams (N2, Small Wonder Tampines) dùng Milestone book | HQ mở danh sách Class 2026 | hiện Sunbeams với Centre, level, layout | FR-004;DATA-003 |
| AC-009 | Lớp Willows (N2, Small Wonder Mountbatten) chưa gán layout | HQ chọn Term journal | Willows dùng Term journal; danh sách chọn chỉ có layout Đã publish | FR-005;BR-004;BR-005 |
| AC-010 | — | HQ tạo Class Rimba, Centre Small Wonder Damansara, level N1 | Rimba có trong danh sách Class 2026, layout “Choose a layout” | FR-005;DATA-003 |
| AC-011 | Class Sunbeams đã có portfolio | HQ xoá Sunbeams | không xoá được | BR-006;VAL-002 |
| AC-012 | — | HQ lưu Class không có level | không lưu, báo trường bắt buộc | VAL-003 |

#### Dependencies (Phụ thuộc)

US-002; Centre, level, năm học (SMS).

### 6.4 BBA-116: US-004 - Tạo portfolio cho lớp

#### User Story

Là giáo viên, tôi muốn tạo, sửa, xoá portfolio của lớp với layout đã publish, để làm portfolio theo mẫu HQ đã duyệt.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-006 | Hệ thống phải cho giáo viên tạo, sửa, xoá portfolio của lớp được phân công; khi tạo, giáo viên chọn layout trong danh sách Đã publish của brand (Scope BA; TĐ KH). |

#### Functional Flow - Main (Luồng chính)

1. Giáo viên mở lớp được phân công và chọn tạo portfolio (FR-006).
2. Giáo viên chọn layout trong danh sách Đã publish (FR-006; BR-004).
3. Hệ thống tạo portfolio theo layout đã chọn (FR-006).

#### Functional Flow - Alternative (Luồng thay thế)

1. Giáo viên sửa hoặc xoá portfolio của lớp (FR-006).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-007 | Giáo viên chỉ chọn layout Đã publish, không tự thiết kế layout (TĐ KH; SRS LRN BR-LRN-001). |
| BR-008 | Portfolio chỉ tạo, sửa trên web; Parents App và app của nhân viên chỉ xem (SRS LRN BR-LRN-032). |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-116: UI-US-004 - Tạo portfolio cho lớp | https://bba-sms-crm.lovable.app/learning/setup?tab=layouts |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Layout | Chọn | Có | — | FR-006;BR-004;BR-007 | Layout Đã publish của brand. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-004 | Portfolio lưu lớp và layout đã chọn (SRS LRN 6.1; Scope BA). |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-013 | Small Wonder có Milestone book, Term journal Đã publish và Monthly journal Chờ duyệt | giáo viên lớp Sunbeams tạo portfolio | danh sách layout chỉ có Milestone book và Term journal | FR-006;BR-004;BR-007 |
| AC-014 | Giáo viên tạo portfolio lớp Sunbeams với Milestone book | giáo viên lưu | portfolio của Sunbeams dùng Milestone book | FR-006;DATA-004 |
| AC-015 | Giáo viên mở portfolio trên app | giáo viên tìm thao tác sửa | chỉ xem được | BR-008 |

#### Dependencies (Phụ thuộc)

US-002; US-003; portfolio của trẻ (SRS LRN 6.1).

### 6.5 BBA-116: US-005 - Log của layout và Class

#### User Story

Là HQ Curriculum, tôi muốn xem log của layout và Class, để biết ai đã thao tác gì và khi nào.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-007 | Hệ thống phải lưu và hiển thị log của layout (import, duyệt) và của Class (tạo, sửa, xoá): thao tác, người thực hiện, thời điểm (Scope BA; SRS LRN 2.1: View history). |

#### Functional Flow - Main (Luồng chính)

1. HQ Curriculum mở log của một layout hoặc một Class (FR-007).
2. Hệ thống hiển thị các lần thao tác, mới nhất trước (FR-007; BR-009).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-009 | Mỗi lần import, duyệt layout và tạo, sửa, xoá Class được ghi log với thao tác, người thực hiện, thời điểm (Scope BA; SRS LRN 2.1). |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-116: UI-US-005 - Log của layout và Class | https://bba-sms-crm.lovable.app/learning/setup?tab=layouts |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Log | Danh sách | — | Mới nhất trước | FR-007;BR-009 | Thao tác, người thực hiện, thời điểm. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-005 | Lưu log: đối tượng (layout hoặc Class), thao tác, người thực hiện, thời điểm (Scope BA). |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-016 | HQ Priya duyệt Monthly journal lúc 10:00 ngày 02/12/2026 | HQ mở log của Monthly journal | có dòng Duyệt, Priya, 02/12/2026 10:00 | FR-007;BR-009;DATA-005 |
| AC-017 | HQ Priya đổi layout của Willows sang Term journal lúc 11:00 ngày 02/12/2026 | HQ mở log của Willows | có dòng Sửa, Priya, 02/12/2026 11:00 | FR-007;BR-009;DATA-005 |

#### Dependencies (Phụ thuộc)

US-002; US-003.

## 7. Câu hỏi mở

| Mã câu hỏi | Quyết định cần có | Người quyết định | Ưu tiên | Quyết định của BBA |
|---|---|---|---|---|
| OQ-01 | Định dạng file import layout từ Taidii là gì, gồm những thông tin nào? | BBA / HQ Curriculum | Cao |  |

## 8. Phụ lục

### Phụ lục A. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRD này |
|---|---|
| Portfolio layout | Mẫu trình bày portfolio của một brand (SRS LRN 2.1). |
| Đã publish | Layout đã được HQ Admin hoặc HQ Curriculum duyệt; chỉ layout này được chọn (TĐ KH). |
| Taidii | Hệ thống khách hàng đang dùng; nguồn layout import ở phase 1 (TĐ KH). |

### Phụ lục B. Nguồn tham chiếu

| Tên viết tắt | Tài liệu | Ghi chú |
|---|---|---|
| SRS LRN | BBA-SMS-SRS-Learning v0.1 (14/10/2026): 2.1 Learning setup (Manage portfolio layouts, View history), 6.1 Portfolios, BR-LRN-001, BR-LRN-006, BR-LRN-032 | Nguồn chính. |
| SRS GEN | BBA-SMS-SRS-00-General-Requirements v0.1: BR-GEN-005 | Bản ghi đã dùng không xoá. |
| TĐ KH | Trao đổi với khách hàng ngày 02/12/2026 về Portfolio layout | “HQ Admin + Curriculum team sẽ design layout và publish, các trường sẽ chỉ được chọn layout được publish từ HQ Admin và Curriculum”; “Phase 1 import lại các layout mà Taidii đang dùng”. |
| Scope BA | Scope BBA-116 do BA chốt ngày 02/12/2026 | Quản lý layout (phase 1 chỉ import); quản lý Class; import và duyệt layout; tạo, sửa, xoá portfolio của lớp chỉ với layout đã publish; lưu log. |
| Plane | Mô tả task BBA-116 trên Plane | “Portfolio layouts – CRUD”; layout templates for portfolios per brand. |
| Prototype | Learning › Setup › Portfolio layouts: https://bba-sms-crm.lovable.app/learning/setup?tab=layouts (xem ngày 02/12/2026) | Danh sách layout đã duyệt theo brand; bảng Classes · 2026: lớp, Centre, level, layout. |
