**[FRS] ==Danh mục Public holiday==**

Dự án: Busy Bees Asia CRM / SMS     Module: ==Administration › Danh mục Public holiday==

Tính năng: ==Danh mục Public holiday: Create / Edit / Copy to next year / Delete / View (nguồn ngày nghỉ lễ cho BBA-156 · 2.4.1.01 Calendar views)==

Mã tài liệu: ==FRS_Public_Holiday==

Phiên bản: 0.1     Trạng thái: Chờ xác nhận     Ngày: 15/12/2026

Người soạn: Business Analysis     Người duyệt: Hai Nguyen     Xác nhận: BBA

# 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 15/12/2026 | Business Analysis | Tạo tài liệu theo trao đổi nội bộ ngày 15/12/2026: tách cấu hình Holiday khỏi lịch thành danh mục riêng. | Chờ xác nhận |

# 2. Mục tiêu và bối cảnh

Theo SRS, danh sách ngày nghỉ lễ quốc gia nằm trong Shared lists và được nhập từ Excel (SRS Administration 4.3); ngày nghỉ của centre quản lý trên lịch (BR-ADM-034); lịch tự tạo ngày nghỉ lễ từ danh sách HQ Admin đặt theo country (SRS Daily Operations 3.1).

==Theo trao đổi ngày 15/12/2026 và góp ý trên prototype, ngày nghỉ lễ có cấu hình riêng là danh mục Public holiday, với các chức năng Create, Edit, Copy to next year, Delete, View. Public holiday chỉ cấu hình ở cấp Country; một Public holiday áp cho một hoặc nhiều country.== Danh mục là nguồn ngày nghỉ lễ hiển thị trên Visit calendar (FRS-S6-06) và là ngày loại trừ Slot khi Visit Slot Schedule bật Exclude public holidays (BBA-63).

==Public holiday là ngày nghỉ lễ của quốc gia, ví dụ Tết Dương lịch, Tết Nguyên đán. Ngày nghỉ riêng của brand hoặc centre, ví dụ centre nghỉ ngày 20/11, không khai báo trong danh mục này; người dùng tạo ngày đó dưới dạng sự kiện trên lịch (FRS-S6-06).==

==Khi lưu Public holiday, Slot visit trong ngày Public holiday bị huỷ, người dùng không chọn giữ hay dời. Sự kiện trong ngày Public holiday được hiển thị để người dùng biết và giữ nguyên, không bị huỷ; sự kiện được phép tạo trùng ngày Public holiday (FRS-S6-06).== Public holiday cho năm sau được tạo bằng chức năng Sao chép sang năm sau.

# 3. Phạm vi

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| ==Xem danh sách, chi tiết và lịch sử Public holiday; lọc theo năm, country. Tạo, sửa, xoá Public holiday áp cho một hoặc nhiều country. Sao chép Public holiday sang năm sau, sửa ngày trước khi lưu. Hiển thị Slot visit và sự kiện trùng ngày khi tạo, sửa, sao chép Public holiday; khi lưu, huỷ các Slot này và Visit đã đặt trên Slot bị huỷ; sự kiện giữ nguyên.== | ==Hiển thị Public holiday trên Visit calendar (FRS-S6-06). Cấu hình Visit Slot Schedule và tuỳ chọn Exclude public holidays (BBA-63). Huỷ Slot thủ công (BBA-65). Tạo, sửa, huỷ sự kiện của centre, gồm ngày nghỉ riêng của brand, centre (FRS-S6-06). Ngày nghỉ cấp Brand, Centre. Xuất danh mục. Public holiday tự lặp lại hằng năm. Thông báo cho người tạo Slot visit và người đặt visit bị huỷ. Nhập Public holiday từ Excel. Hiển thị Public holiday trên Parents App.== |

## Các item liên quan

| Mã item / Tính năng | Tên yêu cầu | ==Liên quan tới danh mục Public holiday== |
|---|---|---|
| BBA-156 · 2.4.1.01 | Calendar views (Day/Week/Month/Agenda) | Lịch hiển thị ngày nghỉ lễ lấy từ danh mục này. |
| BBA-63 · 2.8.2.01 | Slot schedules (Visit slot setting) – CRUD | ==Schedule bật Exclude public holidays thì không sinh Slot vào ngày Public holiday (BR-004 của BBA-63); tắt thì sinh Slot bình thường. Slot đã sinh trong khoảng Public holiday bị huỷ khi lưu Public holiday.== |
| BBA-65 · 2.8.2.03 | Cancel a generated slot | Trạng thái Slot Pending approve, Canceled. |

# 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| HQ Admin | ==Mọi country.== | ==Xem, tạo, sửa, sao chép, xoá Public holiday.== |
| Centre Director, Centre Admin | Centre của mình. | ==Xem Public holiday của country chứa centre của mình.== |
| Người dùng có quyền xem lịch | Centre được phân quyền. | ==Xem Public holiday của các country chứa centre trong phạm vi.== |
| Hệ thống | ==Danh mục Public holiday, Slot visit, sự kiện, lịch.== | ==Kiểm tra dữ liệu; tìm Slot và sự kiện trùng ngày; huỷ Slot và Visit đã đặt trên Slot đó khi lưu Public holiday; ghi lịch sử.== |

# 5. Tổng quan và phân rã tính năng

| **Module** | **Tính năng** | **Mô tả** | **User Story** |
|---|---|---|---|
| **==Danh mục Public holiday==** | Xem danh mục | Danh sách, bộ lọc, chi tiết, lịch sử. | US-001 |
| **==Danh mục Public holiday==** | ==Tạo và sửa Public holiday== | ==Nhập thông tin và các country áp dụng; kiểm tra trùng; huỷ Slot bị ảnh hưởng; hiển thị sự kiện trùng ngày.== | US-002 |
| **==Danh mục Public holiday==** | Sao chép sang năm sau | ==Chọn Public holiday, xem trước và sửa ngày năm sau, lưu.== | US-003 |
| **==Danh mục Public holiday==** | ==Xoá Public holiday== | ==Xoá Public holiday chưa diễn ra, có xác nhận.== | US-004 |

# 6. Yêu cầu chức năng theo User Story

## 6.1 ==Public holiday==: US-001 - ==Xem danh mục Public holiday==

### User Story

==Là HQ Admin hoặc Centre Director, tôi muốn xem danh sách Public holiday theo năm và country, để biết centre nào nghỉ ngày nào.==

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | ==Hệ thống phải hiển thị danh sách Public holiday với: tên, từ ngày, đến ngày, số ngày, country áp dụng, người và thời điểm cập nhật cuối.== |
| FR-002 | ==Hệ thống phải cho lọc theo năm, country và tìm theo tên.== |
| FR-003 | ==Hệ thống phải cho mở chi tiết Public holiday, gồm các country áp dụng và lịch sử thay đổi.== |

### Functional Flow - Main

1\. ==Người dùng mở Administration › Danh mục Public holiday. Hệ thống hiển thị Public holiday của năm hiện tại trong phạm vi người dùng, sắp theo từ ngày tăng dần (FR-001, BR-001).==

2\. Người dùng chọn bộ lọc hoặc nhập tên. Hệ thống tải lại danh sách theo bộ lọc (FR-002, BR-002).

3\. ==Người dùng chọn một Public holiday. Hệ thống mở chi tiết: thông tin Public holiday, các country áp dụng, lịch sử thay đổi (FR-003, DATA-001).==

### Functional Flow - Alternative

1\. ==Lọc theo một country. Hệ thống hiển thị mọi Public holiday có country đó trong danh sách country áp dụng (FR-002, BR-002).==

2\. ==Centre Director hoặc Centre Admin mở danh mục. Hệ thống chỉ hiển thị Public holiday của country chứa centre của mình, không có nút Tạo mới, Sửa, Xoá, Sao chép sang năm sau (BR-001, BR-003).==

### Functional Flow - Exceptions

1\. ==Không có Public holiday khớp bộ lọc. Hệ thống hiển thị danh sách trống với thông báo (VAL-001).==

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-001 | ==HQ Admin xem mọi Public holiday. Centre Director, Centre Admin và người dùng có quyền xem lịch chỉ xem Public holiday của country chứa centre trong phạm vi của mình.== |
| BR-002 | ==Public holiday chỉ cấu hình ở cấp Country. Một Public holiday áp cho một hoặc nhiều country và áp cho mọi centre thuộc các country đó. Không có Public holiday cấp Brand hoặc Centre; ngày nghỉ riêng của brand, centre tạo dưới dạng sự kiện trên lịch (FRS-S6-06).== |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | ==Không có Public holiday khớp bộ lọc.== | ==Hiển thị "Không có Public holiday phù hợp với bộ lọc."== |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| ==Public holiday==: UI-US-001-01 - ==Danh mục Public holiday== | ==Chưa có prototype. Tham chiếu Shared lists (SRS Administration 4.3, prototype organisation/features); prototype sprint 6, tab holidays.== |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Năm | Chọn một | — | Năm hiện tại | FR-002 | ==Lọc Public holiday có ngày trong năm.== |
| ==Country== | ==Chọn nhiều== | — | Tất cả trong phạm vi | BR-001, BR-002 | ==Lọc Public holiday áp cho country đã chọn.== |
| Tìm theo tên | Ô tìm kiếm | — | Trống | FR-002 | Tìm gần đúng, không phân biệt hoa thường. |
| ==Bảng Public holiday== | Bảng | — | Sắp theo từ ngày tăng dần | FR-001 | ==Cột: Chọn, Tên, Từ ngày, Đến ngày, Số ngày, Country áp dụng, Cập nhật cuối, Thao tác.== |
| Thao tác | Nút | — | Theo quyền | BR-003 | Xem; Sửa, Xoá chỉ có với HQ Admin. |
| Tạo mới / Sao chép sang năm sau | Nút | — | Chỉ hiện với HQ Admin | BR-003 | Mở US-002, US-003. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-001 | ==Đọc Public holiday: tên, danh sách country áp dụng, từ ngày, đến ngày, ghi chú, người tạo, người cập nhật, thời điểm; lịch sử thay đổi.== |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-001 | ==Có "New Year's Day" 01/1 áp cho Singapore và Malaysia, "National Day" 09/8 áp cho Singapore, "Merdeka Day" 31/8 áp cho Malaysia.== | ==Lọc Country = Singapore.== | ==Danh sách hiển thị New Year's Day và National Day với đủ các cột; không có Merdeka Day.== | FR-001, FR-002, BR-002 |
| AC-002 | ==Như AC-001. Centre Director centre Small Wonder Tampines (Singapore).== | Mở danh mục. | ==Thấy New Year's Day và National Day; không thấy Merdeka Day; không có nút Tạo mới, Sửa, Xoá, Sao chép sang năm sau.== | BR-001, BR-003 |
| AC-003 | ==Không có Public holiday nào có tên chứa "abc".== | Tìm tên "abc". | ==Danh sách trống, hiển thị "Không có Public holiday phù hợp với bộ lọc."== | VAL-001 |
| AC-004 | ==Public holiday đã được sửa tên 2 lần.== | Mở chi tiết. | Lịch sử hiển thị 2 lần sửa với giá trị cũ, giá trị mới, người sửa, thời điểm. | FR-003, DATA-001 |

## 6.2 ==Public holiday==: US-002 - ==Tạo và sửa Public holiday==

### User Story

==Là HQ Admin, tôi muốn tạo và sửa Public holiday cho một hoặc nhiều country, để lịch và việc sinh Slot tham quan dùng đúng ngày nghỉ lễ.==

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-004 | ==Hệ thống phải cho tạo Public holiday với tên, các country áp dụng, từ ngày, đến ngày và ghi chú.== |
| FR-005 | ==Hệ thống phải cho sửa Public holiday.== |
| FR-006 | ==Khi tạo Public holiday, hoặc sửa ngày hay country áp dụng, hệ thống phải hiển thị danh sách Slot visit bị ảnh hưởng và danh sách sự kiện trùng ngày trước khi lưu.== |
| FR-007 | ==Hệ thống phải huỷ các Slot visit bị ảnh hưởng khi lưu Public holiday.== |

### Functional Flow - Main

1\. ==Người dùng chọn Tạo mới, nhập tên, chọn một hoặc nhiều country, từ ngày, đến ngày, ghi chú (FR-004, BR-002, BR-003).==

2\. Hệ thống kiểm tra trường bắt buộc, ngày và trùng lặp (BR-004, BR-005, VAL-002 đến VAL-005).

3\. ==Hệ thống tìm Slot visit bị ảnh hưởng và sự kiện trùng ngày. Có thì hiển thị hai danh sách: Slot (centre, ngày giờ, loại visit, host, trạng thái) kèm dòng "Các Slot dưới đây sẽ bị huỷ khi lưu Public holiday.", và sự kiện (centre, sự kiện, loại, ngày giờ, người tạo) kèm dòng "Các sự kiện dưới đây trùng Public holiday và được giữ nguyên."; không có thì không hiển thị (FR-006, BR-006, BR-009).==

4\. ==Người dùng lưu. Hệ thống lưu Public holiday, chuyển các Slot bị ảnh hưởng sang Canceled, chuyển Visit đã đặt trên các Slot này sang Cancelled, giữ nguyên các sự kiện trùng ngày, ghi lịch sử và hiển thị Public holiday trên lịch của các centre thuộc country áp dụng (FR-007, BR-006, BR-007, BR-009, DATA-002).==

### Functional Flow - Alternative

1\. ==Sửa Public holiday chưa diễn ra. Người dùng mở Public holiday, sửa trường cần đổi. Nếu đổi ngày hoặc country áp dụng, hệ thống kiểm tra lại Slot và sự kiện theo bước 3, 4; chỉ hiển thị Slot và sự kiện mới bị trùng (FR-005, FR-006, BR-009). Slot đã huỷ trước đó giữ trạng thái huỷ (BR-008).==

2\. ==Sửa Public holiday đã hoặc đang diễn ra. Hệ thống khoá các trường ngày và country áp dụng; chỉ cho sửa tên, ghi chú (FR-005, BR-005).==

3\. ==Có Public holiday khác tên trong cùng ngày, có chung ít nhất một country. Hệ thống hiển thị cảnh báo kèm tên Public holiday đó và vẫn cho lưu (BR-004).==

4\. ==Sự kiện nhiều ngày chỉ trùng một phần với Public holiday. Sự kiện có trong danh sách sự kiện trùng ngày và được giữ nguyên khi lưu (BR-009).==

### Functional Flow - Exceptions

1\. ==Thiếu trường bắt buộc, ngày không hợp lệ hoặc trùng Public holiday. Hệ thống không lưu và báo lỗi tại trường (VAL-002 đến VAL-005).==

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-003 | ==Chỉ HQ Admin được tạo, sửa, sao chép và xoá Public holiday. Centre Director, Centre Admin và người dùng khác chỉ xem Public holiday theo BR-001.== |
| BR-004 | ==Trùng lặp: không có hai Public holiday cùng tên (không phân biệt hoa thường), có chung ít nhất một country áp dụng mà khoảng ngày giao nhau. Public holiday cùng tên, cùng ngày nhưng không chung country được lưu. Public holiday khác tên trong cùng ngày, có chung country được lưu kèm cảnh báo.== |
| BR-005 | ==Đến ngày không trước từ ngày; đến ngày để trống thì bằng từ ngày. Khi tạo hoặc sửa Public holiday, từ ngày không trước ngày hiện tại. Public holiday chưa diễn ra sửa được mọi trường; Public holiday đã hoặc đang diễn ra chỉ sửa tên, ghi chú.== |
| BR-006 | ==Slot bị ảnh hưởng là Slot visit Available hoặc Booked của các centre thuộc country áp dụng (BR-002), có ngày trong khoảng Public holiday (không xét Slot Pending approve, Canceled). Khi lưu Public holiday, các Slot này chuyển Canceled; Visit đã đặt trên Slot Booked bị huỷ chuyển Cancelled. Người dùng không có lựa chọn giữ Slot. Không gửi thông báo cho người tạo Slot hoặc người đặt visit trong phase này.== |
| BR-007 | ==Public holiday hiển thị trên lịch của các centre thuộc country áp dụng. Visit Slot Schedule bật Exclude public holidays không sinh Slot vào ngày Public holiday; Schedule tắt Exclude public holidays sinh Slot bình thường, kể cả vào ngày Public holiday (BBA-63). Khi lưu Public holiday, Slot đã sinh trong khoảng Public holiday bị huỷ theo BR-006, không phụ thuộc tuỳ chọn Exclude public holidays.== |
| BR-008 | ==Slot và Visit đã huỷ do Public holiday không được khôi phục, kể cả khi Public holiday đổi ngày, đổi country áp dụng hoặc bị xoá.== |
| BR-009 | ==Sự kiện trùng ngày là sự kiện chưa hủy (Event, PTC, Learning journey, Staff training, Other) của các centre thuộc country áp dụng, có ngày giao với khoảng Public holiday, kể cả sự kiện nhiều ngày chỉ trùng một phần. Hệ thống hiển thị các sự kiện này khi tạo Public holiday và khi sửa ngày hoặc country áp dụng; khi sửa chỉ hiển thị sự kiện mới bị trùng. Lưu Public holiday không huỷ, không dời sự kiện; sự kiện được tạo trùng ngày Public holiday (FRS-S6-06).== |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-002 | ==Thiếu tên, country, từ ngày.== | Không lưu. Hiển thị "Vui lòng nhập <tên trường>." dưới trường thiếu. |
| VAL-003 | Đến ngày trước từ ngày. | Không lưu. Hiển thị "Đến ngày phải bằng hoặc sau Từ ngày." |
| VAL-004 | Từ ngày trước ngày hiện tại khi tạo mới hoặc khi sửa. | ==Không lưu. Hiển thị "Không tạo hoặc dời Public holiday về ngày đã qua."== |
| VAL-005 | ==Trùng Public holiday theo BR-004.== | ==Không lưu. Hiển thị "Public holiday này đã tồn tại."== |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| ==Public holiday==: UI-US-002-01 - ==Tạo / sửa Public holiday== | Chưa có prototype. |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| ==Tên Public holiday== | Văn bản, tối đa 100 ký tự | Có | Trống | VAL-002, VAL-005 | — |
| Country | ==Chọn nhiều== | Có | Country của người dùng | ==VAL-002, BR-002== | ==Danh sách country; chọn một hoặc nhiều country.== |
| Từ ngày | Ngày | Có | — | VAL-002, VAL-004 | Định dạng DD/MM/YYYY. |
| Đến ngày | Ngày | Không | Bằng từ ngày | VAL-003 | — |
| Ghi chú | Văn bản nhiều dòng, tối đa 500 ký tự | Không | Trống | — | — |
| Slot bị ảnh hưởng | Danh sách, chỉ xem | — | Ẩn khi không có Slot | FR-006, BR-006 | ==Centre, ngày giờ, loại visit, host, trạng thái. Dòng "Các Slot dưới đây sẽ bị huỷ khi lưu Public holiday." Không có lựa chọn giữ Slot.== |
| ==Sự kiện trùng ngày== | Danh sách, chỉ xem | — | Ẩn khi không có sự kiện | ==FR-006, BR-009== | ==Centre, sự kiện, loại, ngày giờ, người tạo. Dòng "Các sự kiện dưới đây trùng Public holiday và được giữ nguyên."== |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-002 | ==Lưu Public holiday: tên, danh sách country áp dụng, từ ngày, đến ngày, ghi chú, người tạo, người sửa, thời điểm. Ghi lịch sử mỗi lần tạo, sửa với giá trị cũ và mới. Ghi nhận danh sách Slot, Visit bị huỷ, người lưu, thời điểm. Với mỗi Slot, Visit bị huỷ do Public holiday, lưu Public holiday gây huỷ.== |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-005 | HQ Admin. Không có Slot visit ngày 01/1 ở Singapore. | ==Tạo Public holiday "New Year's Day" 01/1 áp cho Singapore và lưu.== | ==Public holiday được lưu, không hiển thị Slot bị ảnh hưởng; lịch mọi centre Singapore hiển thị ngày 01/1 là Public holiday.== | FR-004, BR-002, BR-007, DATA-002 |
| AC-006 | Centre Small Wonder Tampines có 2 Slot visit Available và 1 Slot Booked ngày 10/4. | ==HQ Admin tạo Public holiday 10/4 áp cho Singapore.== | ==Danh sách hiển thị 3 Slot bị ảnh hưởng và dòng "Các Slot dưới đây sẽ bị huỷ khi lưu Public holiday."; không có lựa chọn giữ Slot.== | FR-006, BR-006 |
| AC-007 | ==Như AC-006.== | Lưu. | ==Public holiday được lưu; 3 Slot chuyển Canceled; Visit đã đặt trên Slot Booked chuyển Cancelled.== | FR-007, BR-006, DATA-002 |
| AC-008 | Centre Small Wonder Tampines có 1 Slot Pending approve ngày 10/4. | ==HQ Admin tạo Public holiday 10/4 áp cho Singapore và lưu.== | Slot không có trong danh sách bị ảnh hưởng và giữ Pending approve. | BR-006 |
| AC-009 | ==Public holiday 10/4 áp cho Singapore đã làm huỷ 2 Slot ngày 10/4 của centre Small Wonder Tampines. Centre có 1 Slot visit Available ngày 11/4.== | ==Sửa Public holiday thành 10/4 đến 11/4 và lưu.== | Danh sách Slot bị ảnh hưởng chỉ hiển thị Slot ngày 11/4; sau khi lưu, Slot ngày 11/4 chuyển Canceled; 2 Slot ngày 10/4 giữ Canceled. | FR-006, BR-006, BR-008 |
| AC-010 | ==Đã có "New Year's Day" 01/1 áp cho Singapore và Malaysia.== | ==Tạo thêm "new year's day" 01/1 áp cho Malaysia.== | ==Không lưu; hiển thị "Public holiday này đã tồn tại."== | BR-004, VAL-005 |
| AC-011 | ==Đã có "New Year's Day" 01/1 áp cho Singapore.== | ==Tạo "New Year's Day" 01/1 áp cho Malaysia và lưu.== | ==Public holiday được lưu vì không chung country với Public holiday đã có.== | ==BR-004== |
| AC-012 | ==Hôm nay 15/12. Public holiday 10/4 năm sau chưa diễn ra.== | Sửa Từ ngày thành 10/12 và lưu. | ==Không lưu; hiển thị "Không tạo hoặc dời Public holiday về ngày đã qua."== | BR-005, VAL-004 |
| AC-013 | ==Public holiday 01/1 đã qua.== | Mở Sửa. | ==Từ ngày, đến ngày và country áp dụng bị khoá; sửa được tên, ghi chú.== | FR-005, BR-005 |
| AC-014 | Hôm nay 15/12. | ==Tạo Public holiday từ ngày 10/12.== | ==Không lưu; hiển thị "Không tạo hoặc dời Public holiday về ngày đã qua."== | BR-005, VAL-004 |
| AC-015 | ==Đã có Public holiday 10/4 áp cho Singapore. Schedule A của centre Small Wonder Tampines bật Exclude public holidays, Schedule B tắt.== | Hệ thống sinh Slot tháng 4 từ hai Schedule. | Schedule A không có Slot ngày 10/4. Schedule B có Slot ngày 10/4. | BR-007 |
| AC-016 | ==HQ Admin đang tạo Public holiday.== | ==Để trống Country, nhập Đến ngày 01/1 và Từ ngày 05/1, rồi lưu.== | ==Không lưu; hiển thị "Vui lòng nhập Country." và "Đến ngày phải bằng hoặc sau Từ ngày."== | VAL-002, VAL-003 |
| AC-017 | Centre Small Wonder Tampines có Event "Year-end concert" ngày 20/12. | ==HQ Admin tạo Public holiday 20/12 áp cho Singapore và lưu.== | ==Trước khi lưu, danh sách sự kiện trùng ngày hiển thị Event 20/12 và dòng "Các sự kiện dưới đây trùng Public holiday và được giữ nguyên." Sau khi lưu, Event giữ nguyên trạng thái và ngày giờ.== | ==FR-006, BR-009== |
| AC-018 | Centre Small Wonder Tampines có Learning journey từ 19/12 đến 21/12. | ==HQ Admin tạo Public holiday 20/12 áp cho Singapore và lưu.== | ==Learning journey có trong danh sách sự kiện trùng ngày; sau khi lưu, Learning journey giữ nguyên từ 19/12 đến 21/12.== | ==BR-009== |
| AC-019 | ==Đã có "Christmas Day" 25/12 áp cho Singapore.== | ==Tạo "Christmas" 25/12 áp cho Singapore và lưu.== | ==Hệ thống hiển thị cảnh báo kèm tên "Christmas Day"; Public holiday mới vẫn được lưu.== | ==BR-004== |

## 6.3 ==Public holiday==: US-003 - ==Sao chép Public holiday sang năm sau==

### User Story

==Là HQ Admin, tôi muốn sao chép các Public holiday đã có sang năm sau và sửa ngày của những Public holiday đổi ngày theo năm, để không phải tạo lại từng Public holiday.==

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-008 | ==Hệ thống phải cho chọn một hoặc nhiều Public holiday trong danh mục và sao chép sang năm sau.== |
| FR-009 | ==Hệ thống phải hiển thị xem trước các Public holiday sẽ tạo, cho sửa từ ngày, đến ngày và bỏ chọn từng dòng trước khi lưu.== |

### Functional Flow - Main

1\. ==Người dùng lọc theo năm, chọn các Public holiday cần sao chép và chọn "Sao chép sang năm sau" (FR-008, BR-010).==

2\. ==Hệ thống hiển thị xem trước, mỗi dòng gồm: tên, country áp dụng, ngày nguồn, từ ngày mới, đến ngày mới, trạng thái Hợp lệ / Lỗi và lý do lỗi (FR-009, BR-011, BR-012).==

3\. ==Người dùng sửa ngày của các Public holiday đổi ngày theo năm (ví dụ Public holiday theo âm lịch) và bỏ chọn dòng không cần. Hệ thống kiểm tra lại dòng vừa sửa (FR-009, BR-012, VAL-007).==

4\. ==Hệ thống hiển thị Slot visit bị ảnh hưởng và sự kiện trùng ngày của các dòng hợp lệ đang chọn (FR-006, BR-006, BR-009).==

5\. ==Người dùng lưu. Hệ thống tạo Public holiday cho các dòng hợp lệ đang chọn, huỷ Slot bị ảnh hưởng, giữ nguyên sự kiện, ghi lịch sử và hiển thị kết quả: số Public holiday đã tạo, số dòng bỏ qua (FR-007, BR-012, DATA-003).==

### Functional Flow - Alternative

1\. ==Người dùng chọn Huỷ ở màn xem trước. Hệ thống đóng màn xem trước, không tạo Public holiday nào.==

2\. ==Public holiday nguồn có từ ngày hoặc đến ngày là 29/02. Ngày mới tương ứng để trống, dòng ở trạng thái Lỗi tới khi người dùng nhập ngày (BR-011, VAL-007).==

### Functional Flow - Exceptions

1\. ==Chưa chọn Public holiday nào. Nút "Sao chép sang năm sau" bị khoá (VAL-006).==

2\. Không còn dòng hợp lệ nào đang chọn. Nút Lưu bị khoá (VAL-007).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-010 | ==Chỉ HQ Admin sao chép Public holiday; chọn được mọi Public holiday, kể cả Public holiday đã qua.== |
| BR-011 | ==Public holiday sao chép giữ tên, các country áp dụng, ghi chú của Public holiday nguồn. Từ ngày, đến ngày mới là cùng ngày, tháng của năm kế tiếp; ngày 29/02 để trống. Public holiday sao chép là Public holiday mới, độc lập với Public holiday nguồn.== |
| BR-012 | ==Mỗi dòng được kiểm tra như khi tạo thủ công (BR-003, BR-004, BR-005); dòng trùng Public holiday đã có là dòng lỗi. Dòng lỗi hoặc bỏ chọn không được tạo; các dòng hợp lệ đang chọn vẫn được tạo. Slot bị ảnh hưởng và sự kiện trùng ngày xử lý như khi tạo thủ công (BR-006, BR-009).== |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-006 | ==Chưa chọn Public holiday nào trong danh mục.== | Khoá nút "Sao chép sang năm sau". |
| VAL-007 | Dòng vi phạm BR-012, hoặc thiếu từ ngày; không còn dòng hợp lệ nào đang chọn. | Đánh dấu dòng lỗi với lý do theo mục 8.1. Khoá nút Lưu khi không còn dòng hợp lệ nào đang chọn. |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| ==Public holiday==: UI-US-003-01 - Sao chép sang năm sau | Chưa có prototype. |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Chọn | ==Hộp chọn trên từng dòng của bảng Public holiday== | — | Không chọn; chỉ hiện với HQ Admin | BR-010 | ==Chọn Public holiday để sao chép.== |
| Sao chép sang năm sau | Nút | — | ==Khoá khi chưa chọn Public holiday== | FR-008, VAL-006 | Mở màn xem trước. |
| Bảng xem trước | Bảng | — | Mọi dòng được chọn | FR-009, VAL-007 | ==Cột: Chọn, Tên, Country áp dụng, Ngày nguồn, Từ ngày mới, Đến ngày mới, Trạng thái, Lý do lỗi.== |
| Từ ngày mới / Đến ngày mới | Ngày | Từ ngày mới: Có | Cùng ngày, tháng năm kế tiếp | BR-011, VAL-007 | Sửa được trên từng dòng; DD/MM/YYYY. |
| ==Slot bị ảnh hưởng và sự kiện trùng ngày== | Danh sách, chỉ xem | — | Ẩn khi không có | FR-006, BR-006, BR-009 | Như US-002. |
| Lưu / Huỷ | Nút | — | Lưu khoá khi không còn dòng hợp lệ nào đang chọn | VAL-007 | ==Tạo Public holiday / đóng không lưu.== |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-003 | ==Ghi lần sao chép: người thực hiện, thời điểm, số Public holiday đã tạo, số dòng bỏ qua. Mỗi Public holiday tạo bằng sao chép ghi lịch sử như DATA-002, kèm Public holiday nguồn.== |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-020 | ==Năm 2026 có "New Year's Day" 01/01/2026 và "Christmas Day" 25/12/2026 áp cho Singapore.== | HQ Admin chọn cả hai, chọn "Sao chép sang năm sau". | Xem trước có 2 dòng Hợp lệ với ngày mới 01/01/2027 và 25/12/2027. | FR-008, FR-009, BR-011 |
| AC-021 | ==Năm 2026 có "Chinese New Year" 17/02/2026 đến 18/02/2026 áp cho Singapore và Malaysia.== | Sao chép sang năm sau, sửa ngày mới thành 06/02/2027 đến 07/02/2027 và lưu. | ==Public holiday mới được tạo với ngày 06/02/2027 đến 07/02/2027, áp cho Singapore và Malaysia; Public holiday 2026 giữ nguyên.== | FR-009, BR-011, DATA-003 |
| AC-022 | ==Như AC-020; năm 2027 đã có "New Year's Day" 01/01/2027 áp cho Singapore.== | Sao chép, rồi lưu. | ==Dòng New Year's Day lỗi "Public holiday đã tồn tại"; chỉ Christmas Day 2027 được tạo; kết quả ghi 1 đã tạo, 1 bỏ qua.== | BR-012, VAL-007, DATA-003 |
| AC-023 | ==Hôm nay 18/12/2026. Có Public holiday "National Day" 09/08/2026 áp cho Singapore đã qua.== | ==HQ Admin chọn Public holiday này và chọn "Sao chép sang năm sau".== | ==Public holiday chọn được; xem trước có 1 dòng Hợp lệ với ngày mới 09/08/2027.== | FR-008, BR-010, BR-011 |
| AC-024 | ==Public holiday nguồn từ ngày 29/02/2028.== | Sao chép sang năm sau. | Từ ngày mới để trống; dòng lỗi "Thiếu Từ ngày" tới khi người dùng nhập ngày. | BR-011, VAL-007 |
| AC-025 | ==Như AC-020; centre Small Wonder Tampines có 1 Slot Available và 1 Event ngày 25/12/2027.== | Sao chép, rồi lưu. | ==Xem trước hiển thị Slot 25/12/2027 bị ảnh hưởng và Event 25/12/2027 trùng ngày; sau khi lưu, Slot chuyển Canceled, Event giữ nguyên.== | ==BR-012, BR-006, BR-009== |
| AC-026 | ==HQ Admin mở danh mục, chưa chọn Public holiday nào.== | Xem nút "Sao chép sang năm sau". | ==Nút bị khoá; chọn 1 Public holiday thì nút mở.== | FR-008, VAL-006 |

## 6.4 ==Public holiday==: US-004 - ==Xoá Public holiday==

### User Story

==Là HQ Admin, tôi muốn xoá Public holiday tạo nhầm khi chưa tới ngày, để lịch không hiển thị ngày nghỉ sai.==

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-010 | ==Hệ thống phải cho xoá Public holiday sau khi người dùng xác nhận.== |

### Functional Flow - Main

1\. ==Người dùng chọn Xoá ở một Public holiday chưa diễn ra. Hệ thống hiển thị "Bạn có chắc muốn xoá Public holiday <tên>?" (FR-010, BR-013).==

2\. ==Người dùng xác nhận. Hệ thống xoá Public holiday khỏi danh mục và khỏi lịch các centre thuộc country áp dụng và ghi lịch sử. Slot đã huỷ do Public holiday giữ trạng thái huỷ (BR-013, BR-014, DATA-004).==

### Functional Flow - Alternative

1\. Người dùng chọn Huỷ ở hộp thoại xác nhận. Hệ thống đóng hộp thoại, không xoá.

### Functional Flow - Exceptions

1\. ==Public holiday đã hoặc đang diễn ra. Hệ thống không hiển thị nút Xoá (VAL-008).==

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-013 | ==Public holiday chỉ xoá khi có từ ngày sau ngày hiện tại. Quyền xoá theo BR-003. Public holiday bị xoá không còn trên danh mục và lịch, vẫn còn trong lịch sử.== |
| BR-014 | ==Khi xoá Public holiday, Slot và Visit đã huỷ do Public holiday giữ trạng thái huỷ, không được khôi phục (BR-008).== |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-008 | ==Public holiday có từ ngày bằng hoặc trước ngày hiện tại.== | Không hiển thị nút Xoá. |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| ==Public holiday==: UI-US-004-01 - ==Xác nhận xoá Public holiday== | Chưa có prototype. |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Xoá | Nút | — | ==Ẩn với Public holiday đã hoặc đang diễn ra== | BR-013, VAL-008 | Mở hộp thoại xác nhận. |
| Xác nhận xoá | Hộp thoại, nút Xoá / Huỷ | — | — | FR-010 | =="Bạn có chắc muốn xoá Public holiday <tên>?"== |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-004 | ==Ghi lịch sử xoá: Public holiday, người xoá, thời điểm.== |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-027 | ==Public holiday 10/4 chưa diễn ra.== | HQ Admin chọn Xoá, xác nhận. | ==Public holiday không còn trên danh mục và lịch; lịch sử ghi lần xoá.== | FR-010, BR-013, DATA-004 |
| AC-028 | ==Public holiday 01/1 đã qua.== | Mở danh mục. | ==Public holiday 01/1 không có nút Xoá.== | BR-013, VAL-008 |
| AC-029 | ==Public holiday 10/4 đã làm 2 Slot chuyển Canceled.== | ==Xoá Public holiday 10/4, xác nhận.== | ==Public holiday bị xoá; hộp thoại không hiển thị lựa chọn khôi phục; 2 Slot giữ Canceled.== | FR-010, BR-014, BR-008 |

# 7. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRS này |
|---|---|
| ==Public holiday== | ==Ngày hoặc khoảng ngày nghỉ lễ của quốc gia (ví dụ Tết Dương lịch, Tết Nguyên đán) khai báo trong danh mục, áp cho một hoặc nhiều country. Ngày nghỉ riêng của brand, centre không phải Public holiday mà là sự kiện (FRS-S6-06).== |
| ==Country áp dụng== | ==Các country mà Public holiday áp cho; mọi centre thuộc các country này nhận Public holiday (BR-002).== |
| ==Slot bị ảnh hưởng== | ==Slot visit Available hoặc Booked của centre thuộc country áp dụng, có ngày trong khoảng Public holiday; bị huỷ khi lưu Public holiday; Visit đã đặt trên Slot đó chuyển Cancelled (BR-006).== |
| ==Sự kiện trùng ngày== | ==Sự kiện chưa hủy của centre thuộc country áp dụng, có ngày trùng khoảng Public holiday; được hiển thị khi tạo, sửa Public holiday và giữ nguyên khi lưu (BR-009).== |
| Sao chép sang năm sau | ==Tạo Public holiday mới cho năm kế tiếp từ các Public holiday đã chọn, sửa được ngày trước khi lưu (BR-011).== |

# 8. Phụ lục

## 8.1 Lỗi khi sao chép

| Lỗi | Điều kiện |
|---|---|
| Thiếu Từ ngày | ==Từ ngày mới trống (ví dụ Public holiday nguồn ngày 29/02).== |
| Sai định dạng ngày | Từ ngày mới hoặc Đến ngày mới không theo DD/MM/YYYY. |
| Đến ngày trước Từ ngày | Vi phạm BR-005. |
| Ngày đã qua | Từ ngày mới trước ngày hiện tại. |
| ==Public holiday đã tồn tại== | ==Trùng Public holiday đã có (BR-004).== |
