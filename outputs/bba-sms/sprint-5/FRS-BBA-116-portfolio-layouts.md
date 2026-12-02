# Functional Requirements Specification — Portfolio Layouts – CRUD

**Dự án:** Busy Bees Asia SMS · **Module:** SMS — Learning › Learning setup · **Tính năng:** BBA-116 Portfolio layouts – CRUD  
**Mã tài liệu:** FRS-3.4.4.04_Portfolio_Layouts · **Sprint:** 5 · **Phiên bản:** 0.4 · **Trạng thái:** BẢN NHÁP CHỜ XÁC NHẬN · **Ngày:** 02/12/2026  
**Người soạn:** Business Analysis · **Người review:** HaiNguyen · **Người duyệt:** BBA

## 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 01/12/2026 | Business Analysis | Khởi tạo |  |

**Mức sẵn sàng:** Đã đặc tả User Story, FR, quy tắc, kiểm tra, dữ liệu, tiêu chí nghiệm thu.

## 2. Mục đích và bối cảnh

Tài liệu đặc tả Portfolio layout trên SMS ở phase 1: HQ Admin và HQ Curriculum import các layout đang dùng trên Taidii, duyệt và publish; tạo và quản lý cấu hình layout theo brand, portfolio của trẻ thuộc brand dùng layout đã cấu hình; hệ thống lưu log.

## 3. Phạm vi và ranh giới phase

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Xem danh sách layout theo brand; import layout từ Taidii; duyệt, publish layout; tạo, xem, sửa, xóa cấu hình layout theo brand; log của layout và cấu hình. | Thiết kế layout trên hệ thống (phase 1 chỉ import, TĐ KH); chọn layout theo từng lớp (SRS LRN BR-LRN-006); áp dụng layout khi khởi tạo portfolio của trẻ (chỉ là quy tắc BR-005, không là chức năng của tài liệu này); làm, duyệt, publish portfolio của trẻ cho phụ huynh (SRS LRN 6.1); checklist template (BBA-114); lịch phát hành (BBA-117). |

## 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| HQ Admin, HQ Curriculum | Theo brand. | Import, duyệt, publish layout; tạo, quản lý cấu hình layout theo brand. |
| Centre Director | Centre của mình. | Khởi tạo portfolio mỗi học kỳ từ layout của brand ; không sửa layout, cấu hình. |
| Giáo viên | Lớp được phân công. | Làm portfolio của trẻ theo layout của brand (SRS LRN 6.1); không sửa layout (SRS LRN BR-LRN-001). |

## 5. Tổng quan tính năng và phân rã chức năng

| Module | Tính năng | Mô tả | User Story |
|---|---|---|---|
| Learning setup | Quản lý, import và duyệt layout | Danh sách layout theo brand; import từ Taidii; duyệt, publish. | BBA-116: US-001 |
| Learning setup | Cấu hình portfolio của trẻ theo brand | Tạo cấu hình: brand, layout Đã publish của brand; quản lý thông tin cấu hình. | BBA-116: US-002 |
| Learning setup | Log | Log của layout và cấu hình layout theo brand. | BBA-116: US-003 |

## 6. Yêu cầu chức năng theo User Story

### 6.1 BBA-116: US-001 - Quản lý, import và duyệt Portfolio layout

#### User Story

Là HQ Curriculum, tôi muốn xem danh sách layout của từng brand, import các layout đang dùng và duyệt chúng trên SMS, để chỉ layout đã duyệt được dùng cho portfolio.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Hệ thống phải cho chọn brand và hiển thị danh sách layout của brand: tên, mô tả, trạng thái, ngày duyệt. |
| FR-002 | Hệ thống phải cho HQ Admin, HQ Curriculum import layout vào brand; layout mới import ở trạng thái Chờ duyệt (Scope BA; TĐ KH). |
| FR-003 | Hệ thống phải cho HQ Admin, HQ Curriculum duyệt layout Chờ duyệt; layout được duyệt chuyển sang Đã publish và lưu ngày duyệt (Scope BA; TĐ KH; Prototype). |

#### Functional Flow - Main (Luồng chính)

1. HQ Curriculum mở Learning › Setup › Portfolio layouts và chọn brand (FR-001).
2. Hệ thống hiển thị danh sách layout của brand (FR-001; BR-002).
3. HQ Curriculum import layout (FR-002; BR-003).
4. Hệ thống thêm layout với trạng thái Chờ duyệt (FR-002).
5. HQ Curriculum duyệt layout (FR-003).
6. Hệ thống chuyển layout sang Đã publish, lưu ngày duyệt (FR-003; BR-004).

#### Functional Flow - Exception (Luồng ngoại lệ)

1. File import không đúng định dạng: không import, báo lỗi (VAL-001).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-001 | Portfolio Layout do HQ Admin và HQ Curriculum quản lý theo brand; Centre và giáo viên không sửa được. |
| BR-002 | Phase 1 Layout có trong danh sách chỉ qua import. |
| BR-003 | Phase 1 import các layout mà khách hàng tự design ; mỗi brand có layout riêng. Định dạng file import cho mỗi Brand. |
| BR-004 | Chỉ layout Đã publish được chọn trong cấu hình layout theo brand . |

#### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | File import không đúng định dạng. | Không import, báo lỗi. |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-116: UI-US-001 - Quản lý, import và duyệt Portfolio layout | https://bba-sms-crm.lovable.app/learning/setup?tab=layouts |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Brand | Chọn | Có | Brand đầu tiên | FR-001;BR-001 | Brand của layout. |
| Thẻ layout | Danh sách | — | Layout của brand | FR-001;BR-002 | Tên, mô tả, trạng thái, ngày duyệt. |
| Import | Thao tác | — | — | FR-002;VAL-001 | Import layout vào brand đang chọn. |
| Duyệt | Thao tác | — | Chỉ hiện với layout Chờ duyệt | FR-003 | Publish layout. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-001 | Lưu layout theo brand: tên, mô tả, trạng thái (Chờ duyệt, Đã publish), ngày duyệt . |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-001 | Small Wonder có 3 layout: Milestone book, Term journal, Bilingual double page | HQ chọn brand Small Wonder | hiện 3 layout với tên, mô tả, trạng thái, ngày duyệt | FR-001;DATA-001 |
| AC-002 | HQ mở Portfolio layouts | HQ tìm thao tác thiết kế layout mới | không có thao tác này; chỉ có import | BR-002 |
| AC-003 | Centre Director mở Portfolio layouts | CD tìm thao tác import, duyệt | không có thao tác này | BR-001 |
| AC-004 | Small Wonder có 3 layout Đã publish | HQ import layout Monthly journal | danh sách có 4 layout; Monthly journal ở trạng thái Chờ duyệt | FR-002;BR-003;DATA-001 |
| AC-005 | Monthly journal Chờ duyệt | HQ duyệt Monthly journal ngày 02/12/2026 | Monthly journal Đã publish, ngày duyệt 02/12/2026 | FR-003;BR-004 |
| AC-006 | HQ chọn file sai định dạng | HQ import | không import, báo lỗi | VAL-001 |

#### Dependencies (Phụ thuộc)

Brand (Organisation, SMS).

### 6.2 BBA-116: US-002 - Cấu hình portfolio của trẻ theo brand

#### User Story

Là HQ Curriculum, tôi muốn tạo và quản lý cấu hình layout Portfolio theo brand để tất cả trẻ thuộc cùng một brand sử dụng chung một layout .

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-004 | Hệ thống phải cho HQ Admin, HQ Curriculum tạo cấu hình layout theo brand: chọn brand, rồi chọn layout trong danh sách Đã publish của brand đó (Scope BA; TĐ KH). |
| FR-005 | Hệ thống phải hiển thị danh sách cấu hình layout theo brand: brand, layout, người tạo, ngày tạo; cho xem, sửa layout, xóa cấu hình (Scope BA). |

#### Functional Flow - Main (Luồng chính)

1. HQ Curriculum mở danh sách cấu hình layout theo brand và chọn tạo cấu hình (FR-005; FR-004).
2. HQ Curriculum chọn brand (FR-004; BR-005).
3. Hệ thống chỉ hiện layout Đã publish của brand đã chọn; HQ Curriculum chọn layout (FR-004; BR-004).
4. Hệ thống lưu cấu hình, hiển thị trong danh sách (FR-005; DATA-002).

#### Functional Flow - Alternative (Luồng thay thế)

1. HQ Curriculum sửa cấu hình: đổi sang layout Đã publish khác của cùng brand (FR-005; BR-004).
2. HQ Curriculum xóa cấu hình: cấu hình không còn trong danh sách (FR-005).

#### Functional Flow - Exception (Luồng ngoại lệ)

1. Brand đã có cấu hình: không tạo cấu hình thứ hai (BR-005; VAL-002).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-005 | Mỗi brand chỉ được áp dụng 1 Layout; mọi lớp, mọi trẻ thuộc brand dùng chung 1 layout theo brand, không chọn layout theo từng lớp . |

#### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-002 | Tạo cấu hình cho brand đã có cấu hình. | Không lưu, báo brand đã có cấu hình . |
| VAL-003 | Lưu cấu hình thiếu brand hoặc layout. | Không lưu, báo trường bắt buộc. |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-116: UI-US-002 - Cấu hình layout theo brand | https://bba-sms-crm.lovable.app/learning/setup?tab=layouts |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Brand | Chọn | Có | — | FR-004;BR-005;VAL-002;VAL-003 | Brand áp dụng. |
| Layout | Chọn | Có | Trống đến khi chọn brand | FR-004;BR-004;VAL-003 | Layout Đã publish của brand đã chọn. |
| Danh sách cấu hình | Danh sách | — | — | FR-005 | Brand, layout, người tạo, ngày tạo; Xem, Sửa, Xóa. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-002 | Lưu cấu hình layout theo brand: brand, layout, người tạo, ngày tạo (Scope BA). |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-007 | Small Wonder có Milestone book, Term journal Đã publish và Monthly journal Chờ duyệt | HQ tạo cấu hình, chọn brand Small Wonder | danh sách layout chỉ có Milestone book và Term journal | FR-004;BR-004 |
| AC-008 | Small Wonder chưa có cấu hình | HQ tạo cấu hình Small Wonder – Milestone book | cấu hình hiện trong danh sách với brand, layout, người tạo, ngày tạo | FR-004;FR-005;DATA-002 |
| AC-009 | Small Wonder đã có cấu hình Milestone book | HQ tạo thêm cấu hình cho Small Wonder | không lưu, báo brand đã có cấu hình | BR-005;VAL-002 |
| AC-010 | Small Wonder có cấu hình Milestone book | HQ sửa cấu hình sang Term journal | cấu hình của Small Wonder dùng Term journal | FR-005;BR-004 |
| AC-011 | Small Wonder có cấu hình Milestone book | HQ xóa cấu hình | cấu hình không còn trong danh sách | FR-005 |
| AC-012 | — | HQ lưu cấu hình chưa chọn layout | không lưu, báo trường bắt buộc | VAL-003 |

#### Dependencies (Phụ thuộc)

US-001; Brand (Organisation, SMS).

### 6.3 BBA-116: US-003 - Log của layout và cấu hình layout theo brand

#### User Story

Là HQ Curriculum, tôi muốn xem log của layout và cấu hình layout theo brand, để biết ai đã thao tác gì và khi nào.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-006 | Hệ thống phải lưu và hiển thị log của layout (import, duyệt) và của cấu hình layout theo brand (tạo, sửa, xóa): thao tác, người thực hiện, thời điểm (Scope BA; SRS LRN 2.1: View history). |

#### Functional Flow - Main (Luồng chính)

1. HQ Curriculum mở log của một layout hoặc một cấu hình (FR-006).
2. Hệ thống hiển thị các lần thao tác, mới nhất trước (FR-006; BR-006).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-006 | Mỗi lần import, duyệt layout và tạo, sửa, xóa cấu hình layout theo brand được ghi log với thao tác, người thực hiện, thời điểm (Scope BA; SRS LRN 2.1). |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-116: UI-US-003 - Log của layout và cấu hình layout theo brand | https://bba-sms-crm.lovable.app/learning/setup?tab=layouts |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Log | Danh sách | — | Mới nhất trước | FR-006;BR-006 | Thao tác, người thực hiện, thời điểm. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-003 | Lưu log: đối tượng (layout hoặc cấu hình layout theo brand), thao tác, người thực hiện, thời điểm (Scope BA). |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-013 | HQ Priya duyệt Monthly journal lúc 10:00 ngày 02/12/2026 | HQ mở log của Monthly journal | có dòng Duyệt, Priya, 02/12/2026 10:00 | FR-006;BR-006;DATA-003 |
| AC-014 | HQ Priya sửa cấu hình của Small Wonder sang Term journal lúc 11:00 ngày 02/12/2026 | HQ mở log của cấu hình | có dòng Sửa, Priya, 02/12/2026 11:00 | FR-006;BR-006;DATA-003 |
| AC-015 | HQ Priya xóa cấu hình của Small Wonder lúc 14:00 ngày 02/12/2026 | HQ mở log cấu hình của Small Wonder | có dòng Xóa, Priya, 02/12/2026 14:00 | FR-006;BR-006;DATA-003 |

#### Dependencies (Phụ thuộc)

US-001; US-002.

## 7. Phụ lục

### Phụ lục A. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRS này |
|---|---|
| Portfolio layout | Mẫu trình bày portfolio của một brand (SRS LRN 2.1). |
| Đã publish | Layout đã được HQ Admin hoặc HQ Curriculum duyệt; chỉ layout này được chọn (TĐ KH). |
| Cấu hình layout theo brand | Thông tin gắn một brand với một layout Đã publish của brand (Scope BA; SRS LRN BR-LRN-006). |
| Taidii | Hệ thống khách hàng đang dùng; nguồn layout import ở phase 1 (TĐ KH). |

### Phụ lục B. Nguồn tham chiếu

| Tên viết tắt | Tài liệu | Ghi chú |
|---|---|---|
| SRS LRN | BBA-SMS-SRS-Learning v0.1 (14/10/2026): 2.1 Learning setup (Manage portfolio layouts, View history), 6.1 Portfolios, BR-LRN-001, BR-LRN-006 | Nguồn chính. |
| TĐ KH | Trao đổi với khách hàng ngày 02/12/2026 về Portfolio layout | “HQ Admin + Curriculum team sẽ design layout và publish, các trường sẽ chỉ được chọn layout được publish từ HQ Admin và Curriculum”; “Phase 1 import lại các layout mà Taidii đang dùng”. |
| Scope BA | Scope BBA-116 do BA chốt ngày 02/12/2026 | Quản lý, import và duyệt layout (phase 1 chỉ import); cấu hình layout theo brand (brand, layout đã publish của brand), tạo và quản lý thông tin cấu hình; lưu log. |
| Mẫu Taidii | Portfolio mẫu đang dùng trên Taidii của 5 brand: The Schoolhouse, Brighton, Small Wonder, Odyssey, Agape (thư mục Drive BA cung cấp ngày 02/12/2026) | Mỗi brand có layout riêng; là các layout import ở phase 1. |
| Plane | Mô tả task BBA-116 trên Plane | “Portfolio layouts – CRUD”; layout templates for portfolios per brand. |
| Prototype | Learning › Setup › Portfolio layouts: https://bba-sms-crm.lovable.app/learning/setup?tab=layouts (xem ngày 02/12/2026) | Danh sách layout đã duyệt theo brand: tên, mô tả, ngày duyệt. |
