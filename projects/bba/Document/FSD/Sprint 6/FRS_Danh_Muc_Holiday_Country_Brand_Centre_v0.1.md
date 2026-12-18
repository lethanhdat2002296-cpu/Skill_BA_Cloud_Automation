**[FRS] Danh mục Holiday theo Country, Brand, Centre**

Dự án: Busy Bees Asia CRM / SMS     Module: Administration › Danh mục Holiday
Tính năng: ==Danh mục Holiday: Create / Edit / Copy to next year / Delete / View== (nguồn ngày nghỉ lễ cho BBA-156 · 2.4.1.01 Calendar views)

Mã tài liệu: FRS_Holiday_Country_Brand_Centre
Phiên bản: 0.1     Trạng thái: Chờ xác nhận     Ngày: 15/12/2026

Người soạn: Business Analysis     Người duyệt: Hai Nguyen     Xác nhận: BBA

# 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 15/12/2026 | Business Analysis | Tạo tài liệu theo trao đổi nội bộ ngày 15/12/2026: tách cấu hình Holiday khỏi lịch thành danh mục riêng. | Chờ xác nhận |

# 2. Mục tiêu và bối cảnh

Theo SRS, danh sách ngày nghỉ lễ quốc gia nằm trong Shared lists và được nhập từ Excel (SRS Administration 4.3); ngày nghỉ của centre quản lý trên lịch (BR-ADM-034); lịch tự tạo ngày nghỉ lễ từ danh sách HQ Admin đặt theo country (SRS Daily Operations 3.1).

Theo trao đổi ngày 15/12/2026, Holiday có cấu hình riêng: một danh mục chứa Holiday của Country, Brand và Centre, ==với các chức năng Create, Edit, Copy to next year, Delete, View.== Danh mục là nguồn ngày nghỉ lễ hiển thị trên Visit calendar (FRS-S6-06) và là ngày loại trừ Slot khi Visit Slot Schedule bật Exclude public holidays (BBA-63).

Theo trao đổi ngày 16/12/2026, Holiday là ngày nghỉ: không tổ chức sự kiện nào trong ngày Holiday. Slot visit và sự kiện đã có trong ngày Holiday bị huỷ khi lưu Holiday, người dùng không chọn giữ hay dời. Holiday cho năm sau được tạo bằng chức năng Sao chép sang năm sau.

# 3. Phạm vi

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Xem danh sách, chi tiết và lịch sử Holiday; lọc theo năm, cấp áp dụng, country, brand, centre. Tạo, sửa, xoá Holiday cấp Country, Brand, Centre. Sao chép Holiday sang năm sau, sửa ngày trước khi lưu. ==Hiển thị Slot visit và sự kiện bị ảnh hưởng khi tạo, sửa, sao chép Holiday; khi lưu, huỷ các Slot, sự kiện này và Visit đã đặt trên Slot bị huỷ.== | Hiển thị Holiday trên Visit calendar (FRS-S6-06). Cấu hình Visit Slot Schedule và tuỳ chọn Exclude public holidays (BBA-63). Huỷ Slot thủ công (BBA-65). Tạo, sửa sự kiện của centre (FRS-S6-06). Xuất danh mục. Holiday tự lặp lại hằng năm. Thông báo cho người tạo Slot visit, người đặt visit và người tạo sự kiện bị huỷ. ==Nhập Holiday từ Excel. Hiển thị Holiday trên Parents App.== |

## Các item liên quan

| Mã item / Tính năng | Tên yêu cầu | Liên quan tới danh mục Holiday |
|---|---|---|
| BBA-156 · 2.4.1.01 | Calendar views (Day/Week/Month/Agenda) | Lịch hiển thị ngày nghỉ lễ lấy từ danh mục này. |
| BBA-63 · 2.8.2.01 | Slot schedules (Visit slot setting) – CRUD | ==Schedule bật Exclude public holidays thì không sinh Slot vào ngày Holiday (BR-004 của BBA-63); tắt thì sinh Slot bình thường. Slot đã sinh trong khoảng Holiday bị huỷ khi lưu Holiday.== |
| BBA-65 · 2.8.2.03 | Cancel a generated slot | Trạng thái Slot Pending approve, Canceled. |

# 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| HQ Admin | Mọi country, brand, centre. | ==Xem, tạo, sửa, sao chép, xoá Holiday mọi cấp.== |
| Centre Director, Centre Admin | Centre của mình. | ==Xem Holiday áp cho centre của mình.== |
| Người dùng có quyền xem lịch | Centre được phân quyền. | Xem Holiday áp cho các centre trong phạm vi. |
| Hệ thống | Danh mục Holiday, Slot visit, lịch. | Kiểm tra dữ liệu; ==tìm Slot và sự kiện bị ảnh hưởng; huỷ Slot, Visit đã đặt trên Slot đó và sự kiện bị ảnh hưởng khi lưu Holiday;== ghi lịch sử. |

# 5. Tổng quan và phân rã tính năng

| **Module** | **Tính năng** | **Mô tả** | **User Story** |
|---|---|---|---|
| **Danh mục Holiday** | Xem danh mục | Danh sách, bộ lọc, chi tiết, lịch sử. | US-001 |
| **Danh mục Holiday** | Tạo và sửa Holiday | Nhập thông tin Holiday theo cấp; kiểm tra trùng; huỷ Slot và sự kiện bị ảnh hưởng. | US-002 |
| **Danh mục Holiday** | Sao chép sang năm sau | Chọn Holiday, xem trước và sửa ngày năm sau, lưu. | US-003 |
| **Danh mục Holiday** | Xoá Holiday | Xoá Holiday chưa diễn ra, có xác nhận. | US-004 |

# 6. Yêu cầu chức năng theo User Story

## 6.1 Holiday: US-001 - Xem danh mục Holiday

### User Story

Là HQ Admin hoặc Centre Director, tôi muốn xem danh sách Holiday theo năm, cấp áp dụng, country, brand và centre, để biết centre nào nghỉ ngày nào.

### Functional Requirements
| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Hệ thống phải hiển thị danh sách Holiday với: tên, từ ngày, đến ngày, số ngày, ==cấp áp dụng, áp dụng cho, người và thời điểm cập nhật cuối.== |
| FR-002 | Hệ thống phải cho lọc theo năm, cấp áp dụng, country, brand, centre và tìm theo tên. |
| FR-003 | Hệ thống phải cho mở chi tiết Holiday, gồm danh sách centre áp dụng và lịch sử thay đổi. |

### Functional Flow - Main
1\. Người dùng mở Administration › Danh mục Holiday. Hệ thống hiển thị Holiday của năm hiện tại trong phạm vi người dùng, sắp theo từ ngày tăng dần (FR-001, BR-001).

2\. Người dùng chọn bộ lọc hoặc nhập tên. Hệ thống tải lại danh sách theo bộ lọc (FR-002, BR-002).

3\. Người dùng chọn một Holiday. Hệ thống mở chi tiết: thông tin Holiday, các centre áp dụng, lịch sử thay đổi (FR-003, DATA-001).

### Functional Flow - Alternative
1\. Lọc theo một centre. Hệ thống hiển thị mọi Holiday áp cho centre đó, gồm Holiday cấp Country, Brand và Centre (FR-002, BR-002).

2\. Centre Director hoặc Centre Admin mở danh mục. ==Hệ thống chỉ hiển thị Holiday áp cho centre của mình, không có nút Tạo mới, Sửa, Xoá, Sao chép sang năm sau (BR-001, BR-003).==

### Functional Flow - Exceptions
1\. Không có Holiday khớp bộ lọc. Hệ thống hiển thị danh sách trống với thông báo (VAL-001).

### Business Rules
| BR ID | Quy tắc |
|---|---|
| BR-001 | HQ Admin xem mọi Holiday. Centre Director, Centre Admin và người dùng có quyền xem lịch chỉ xem Holiday áp cho centre trong phạm vi của mình. |
| BR-002 | Holiday áp cho một centre gồm: Holiday cấp Country của country chứa centre, Holiday cấp Brand của brand chứa centre trong cùng country, và Holiday cấp Centre của centre đó. Các cấp cộng dồn, không ghi đè nhau. |

### Validation Rules
| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | Không có Holiday khớp bộ lọc. | Hiển thị "Không có Holiday phù hợp với bộ lọc." |

### UI References
| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| Holiday: UI-US-001-01 - Danh mục Holiday | Chưa có prototype. Tham chiếu Shared lists (SRS Administration 4.3, prototype organisation/features). |

### UI Components / Field Specification
| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Năm | Chọn một | — | Năm hiện tại | FR-002 | Lọc Holiday có ngày trong năm. |
| Cấp áp dụng | Chọn nhiều | — | Tất cả | FR-002 | Country, Brand, Centre. |
| Country / Brand / Centre | Chọn | — | Tất cả trong phạm vi | BR-001, BR-002 | Brand lọc theo country; centre lọc theo brand. |
| Tìm theo tên | Ô tìm kiếm | — | Trống | FR-002 | Tìm gần đúng, không phân biệt hoa thường. |
| Bảng Holiday | Bảng | — | Sắp theo từ ngày tăng dần | FR-001 | Cột: Chọn, Tên, Từ ngày, Đến ngày, Số ngày, ==Cấp áp dụng, Áp dụng cho, Cập nhật cuối, Thao tác.== |
| Thao tác | Nút | — | Theo quyền | BR-003 | ==Xem; Sửa, Xoá chỉ có với HQ Admin.== |
| ==Tạo mới / Sao chép sang năm sau== | Nút | — | ==Chỉ hiện với HQ Admin== | BR-003 | ==Mở US-002, US-003.== |

### Data and Audit
| ID | Yêu cầu |
|---|---|
| DATA-001 | Đọc Holiday: tên, cấp áp dụng, country, brand, ==danh sách centre, từ ngày, đến ngày, ghi chú, người tạo, người cập nhật==, thời điểm; lịch sử thay đổi. |

### Acceptance Criteria
| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-001 | Có Holiday 01/1 cấp Country Singapore, Holiday 15/3 cấp Brand Small Wonder (Singapore) và Holiday 10/4 cấp Centre Small Wonder Tampines. | Lọc Centre = Small Wonder Tampines. | Danh sách hiển thị cả 3 Holiday với đủ các cột. | FR-001, FR-002, BR-002 |
| AC-002 | Như AC-001. | Lọc Centre = một centre Learning Vision ở Singapore. | Danh sách chỉ hiển thị Holiday 01/1. | FR-002, BR-002 |
| AC-003 | Centre Director centre Small Wonder Tampines. | Mở danh mục. | ==Thấy Holiday 01/1, 15/3 và 10/4 áp cho centre mình; không có nút Tạo mới, Sửa, Xoá, Sao chép sang năm sau.== | BR-001, BR-003 |
| AC-004 | Không có Holiday nào có tên chứa "abc". | Tìm tên "abc". | Danh sách trống, hiển thị "Không có Holiday phù hợp với bộ lọc." | VAL-001 |
| AC-005 | Holiday đã được sửa tên 2 lần. | Mở chi tiết. | Lịch sử hiển thị 2 lần sửa với giá trị cũ, giá trị mới, người sửa, thời điểm. | FR-003, DATA-001 |

## 6.2 Holiday: US-002 - Tạo và sửa Holiday

### User Story

Là HQ Admin, tôi muốn tạo và sửa Holiday cho country, brand hoặc centre, để lịch và việc sinh Slot tham quan dùng đúng ngày nghỉ.

### Functional Requirements
| FR ID | Yêu cầu chức năng |
|---|---|
| FR-004 | Hệ thống phải cho tạo Holiday với tên, cấp áp dụng, country, brand, ==centre, từ ngày, đến ngày và ghi chú.== |
| FR-005 | Hệ thống phải cho sửa Holiday. |
| FR-006 | Khi tạo Holiday, hoặc sửa ngày hay phạm vi áp dụng, hệ thống phải hiển thị danh sách Slot visit và danh sách sự kiện bị ảnh hưởng trước khi lưu. |
| FR-007 | Hệ thống phải huỷ các Slot visit và sự kiện bị ảnh hưởng khi lưu Holiday. |

### Functional Flow - Main
1\. Người dùng chọn Tạo mới, nhập tên, chọn cấp áp dụng và đối tượng áp dụng ==(country, brand hoặc centre), từ ngày, đến ngày, ghi chú (FR-004, BR-003).==

2\. Hệ thống kiểm tra trường bắt buộc, ngày và trùng lặp ==(BR-004, BR-005, VAL-002 đến VAL-005).==

3\. Hệ thống tìm Slot visit và sự kiện bị ảnh hưởng. Có thì hiển thị hai danh sách: Slot (centre, ngày giờ, loại visit, host, trạng thái) và sự kiện (centre, sự kiện, loại, ngày giờ, người tạo), kèm dòng "Các Slot và sự kiện dưới đây sẽ bị huỷ khi lưu Holiday."; không có thì không hiển thị (FR-006, BR-006, BR-009).

4\. Người dùng lưu. ==Hệ thống lưu Holiday, chuyển các Slot bị ảnh hưởng sang Canceled, chuyển Visit đã đặt trên các Slot này sang Cancelled, chuyển các sự kiện== bị ảnh hưởng sang Đã hủy, ghi lịch sử và hiển thị Holiday trên lịch của các centre áp dụng (FR-007, BR-006, BR-007, BR-010, DATA-002).

### Functional Flow - Alternative
1\. Sửa Holiday chưa diễn ra. Người dùng mở Holiday, sửa trường cần đổi. Nếu đổi ngày hoặc phạm vi áp dụng, hệ thống kiểm tra lại Slot và sự kiện bị ảnh hưởng theo bước 3, 4; chỉ hiển thị Slot và sự kiện mới bị trùng (FR-005, FR-006, BR-009). Slot và sự kiện đã huỷ trước đó giữ trạng thái huỷ (BR-008).

2\. Sửa Holiday đã hoặc đang diễn ra. Hệ thống khoá các trường ngày và phạm vi áp dụng; ==chỉ cho sửa tên, ghi chú (FR-005, BR-005).==

3\. Có Holiday khác tên trong cùng ngày, cùng đối tượng áp dụng. Hệ thống hiển thị cảnh báo kèm tên Holiday đó và vẫn cho lưu (BR-004).

4\. Sự kiện nhiều ngày chỉ trùng một phần với Holiday. Sự kiện có trong danh sách bị ảnh hưởng và bị huỷ cả sự kiện khi lưu (BR-009, BR-010).

### Functional Flow - Exceptions
1\. ==Thiếu trường bắt buộc, ngày không hợp lệ hoặc trùng Holiday. Hệ thống không lưu và báo lỗi tại trường (VAL-002 đến VAL-005).==

### Business Rules
| BR ID | Quy tắc |
|---|---|
| BR-003 | ==Chỉ HQ Admin được tạo, sửa, sao chép và xoá Holiday ở mọi cấp. Centre Director, Centre Admin và người dùng khác chỉ xem Holiday theo BR-001.== |
| BR-004 | Trùng lặp: không có hai Holiday cùng tên (không phân biệt hoa thường), cùng cấp, cùng đối tượng áp dụng mà khoảng ngày giao nhau. Holiday khác tên trong cùng ngày được lưu kèm cảnh báo. |
| BR-005 | Đến ngày không trước từ ngày; đến ngày để trống thì bằng từ ngày. ==Khi tạo hoặc sửa Holiday, từ ngày không trước ngày hiện tại.== Holiday chưa diễn ra sửa được mọi trường; ==Holiday đã hoặc đang diễn ra chỉ sửa tên, ghi chú.== |
| BR-006 | Slot bị ảnh hưởng là Slot visit Available hoặc Booked của các centre áp dụng (BR-002), có ngày trong khoảng Holiday (không xét Slot Pending approve, Canceled). Khi lưu Holiday, các Slot này chuyển Canceled; ==Visit đã đặt trên Slot Booked bị huỷ chuyển Cancelled.== Người dùng không có lựa chọn giữ Slot. Không gửi thông báo cho người tạo Slot hoặc người đặt visit trong phase này. |
| BR-007 | ==Holiday hiển thị trên lịch của các centre áp dụng. Visit Slot Schedule bật Exclude public holidays không sinh Slot vào ngày Holiday; Schedule tắt Exclude public holidays sinh Slot bình thường, kể cả vào ngày Holiday (BBA-63). Khi lưu Holiday, Slot đã sinh trong khoảng Holiday bị huỷ theo BR-006, không phụ thuộc tuỳ chọn Exclude public holidays.== Không tạo sự kiện mới hoặc đổi ngày sự kiện vào ngày Holiday của centre (FRS-S6-06). |
| BR-008 | ==Slot, Visit và sự kiện đã huỷ do Holiday== không được khôi phục, kể cả khi Holiday đổi ngày, đổi phạm vi áp dụng hoặc bị xoá. |
| BR-009 | Holiday là ngày nghỉ, không tổ chức sự kiện nào trong ngày Holiday. Sự kiện bị ảnh hưởng là sự kiện chưa hủy (Event, PTC, Learning journey, Staff training, Other) của các centre áp dụng (BR-002), có ngày giao với khoảng Holiday, kể cả sự kiện nhiều ngày chỉ trùng một phần. Hệ thống kiểm tra khi tạo Holiday và khi sửa ngày hoặc phạm vi áp dụng; khi sửa chỉ hiển thị Slot và sự kiện mới bị trùng. |
| BR-010 | Khi lưu Holiday, mọi sự kiện bị ảnh hưởng chuyển Đã hủy theo FRS-S6-06 với lý do "Trùng Holiday <tên Holiday>"; sự kiện nhiều ngày bị huỷ cả sự kiện. Người dùng không có lựa chọn giữ hoặc dời sự kiện. Không gửi thông báo cho người tạo sự kiện trong phase này. |

### Validation Rules
| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-002 | Thiếu tên, cấp áp dụng, country, từ ngày; thiếu brand khi cấp Brand; thiếu centre khi cấp Centre. | Không lưu. Hiển thị "Vui lòng nhập <tên trường>." dưới trường thiếu. |
| VAL-003 | Đến ngày trước từ ngày. | Không lưu. Hiển thị "Đến ngày phải bằng hoặc sau Từ ngày." |
| VAL-004 | ==Từ ngày trước ngày hiện tại khi tạo mới hoặc khi sửa.== | ==Không lưu. Hiển thị "Không tạo hoặc dời Holiday về ngày đã qua."== |
| VAL-005 | Trùng Holiday theo BR-004. | Không lưu. Hiển thị "Holiday này đã tồn tại." |

### UI References
| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| Holiday: UI-US-002-01 - Tạo / sửa Holiday | Chưa có prototype. |

### UI Components / Field Specification
| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Tên Holiday | Văn bản, tối đa 100 ký tự | Có | Trống | VAL-002, VAL-005 | — |
| Cấp áp dụng | Chọn một | Có | Country | VAL-002, BR-003 | ==Country, Brand, Centre.== |
| Country | Chọn một | Có | Country của người dùng | VAL-002 | Danh sách country trong phạm vi. |
| Brand | Chọn một | Khi cấp Brand | — | VAL-002 | Brand thuộc country đã chọn. Cấp Centre: dùng để lọc centre, không bắt buộc. |
| Centre | Chọn nhiều | Khi cấp Centre | — | ==VAL-002== | Centre thuộc country (và brand nếu đã chọn) trong phạm vi người dùng. |
| Từ ngày | Ngày | Có | — | VAL-002, VAL-004 | Định dạng DD/MM/YYYY. |
| Đến ngày | Ngày | Không | Bằng từ ngày | VAL-003 | — |
| Ghi chú | Văn bản nhiều dòng, tối đa 500 ký tự | Không | Trống | — | — |
| Slot bị ảnh hưởng | Danh sách, chỉ xem | — | Ẩn khi không có Slot | FR-006, BR-006 | Centre, ngày giờ, loại visit, host, trạng thái. Không có lựa chọn giữ Slot. |
| Sự kiện bị ảnh hưởng | Danh sách, chỉ xem | — | Ẩn khi không có sự kiện | FR-006, BR-009, BR-010 | Centre, sự kiện, loại, ngày giờ, người tạo. Không có lựa chọn giữ hoặc dời. |
| Ghi chú huỷ | Dòng chữ | — | Hiện khi có Slot hoặc sự kiện bị ảnh hưởng | FR-007 | "Các Slot và sự kiện dưới đây sẽ bị huỷ khi lưu Holiday." |

### Data and Audit
| ID | Yêu cầu |
|---|---|
| DATA-002 | Lưu Holiday: tên, cấp áp dụng, country, brand, ==danh sách centre, từ ngày, đến ngày, ghi chú, người tạo, người sửa==, thời điểm. Ghi lịch sử mỗi lần tạo, sửa với giá trị cũ và mới. ==Ghi nhận danh sách Slot, Visit và sự kiện bị huỷ, người lưu, thời điểm. Với mỗi Slot, Visit, sự kiện bị huỷ do Holiday, lưu Holiday gây huỷ.== |

### Acceptance Criteria
| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-006 | HQ Admin. Không có Slot visit ngày 01/1 ở Singapore. | Tạo Holiday "New Year's Day" 01/1 cấp Country Singapore và lưu. | Holiday được lưu, không hiển thị Slot bị ảnh hưởng; lịch mọi centre Singapore hiển thị ngày 01/1 là Holiday. | FR-004, BR-002, BR-007, DATA-002 |
| AC-007 | Centre Small Wonder Tampines có 2 Slot visit Available và 1 Slot Booked ngày 10/4. | HQ Admin tạo Holiday 10/4 cấp Centre Small Wonder Tampines. | Danh sách hiển thị 3 Slot bị ảnh hưởng và dòng "Các Slot và sự kiện dưới đây sẽ bị huỷ khi lưu Holiday."; không có lựa chọn giữ Slot. | FR-006, BR-006 |
| AC-008 | Như AC-007. | Lưu. | ==Holiday được lưu; 3 Slot chuyển Canceled; Visit đã đặt trên Slot Booked chuyển Cancelled.== | FR-007, BR-006, DATA-002 |
| AC-009 | Centre Small Wonder Tampines có 1 Slot Pending approve ngày 10/4. | HQ Admin tạo Holiday 10/4 cấp Centre Small Wonder Tampines và lưu. | Slot không có trong danh sách bị ảnh hưởng và giữ Pending approve. | BR-006 |
| AC-010 | Holiday 10/4 cấp Centre Small Wonder Tampines đã làm huỷ 2 Slot ngày 10/4. Centre có 1 Slot visit Available ngày 11/4. | Sửa Holiday thành 10/4 đến 11/4 và lưu. | Danh sách Slot bị ảnh hưởng chỉ hiển thị Slot ngày 11/4; sau khi lưu, Slot ngày 11/4 chuyển Canceled; 2 Slot ngày 10/4 giữ Canceled. | FR-006, BR-006, BR-008 |
| AC-011 | Đã có Holiday "New Year's Day" 01/1 cấp Country Singapore. | Tạo thêm "new year's day" 01/1 cấp Country Singapore. | Không lưu; hiển thị "Holiday này đã tồn tại." | BR-004, VAL-005 |
| AC-012 | ==Hôm nay 15/12. Holiday 10/4 năm sau chưa diễn ra.== | ==Sửa Từ ngày thành 10/12 và lưu.== | ==Không lưu; hiển thị "Không tạo hoặc dời Holiday về ngày đã qua."== | ==BR-005, VAL-004== |
| AC-013 | Holiday 01/1 đã qua. | Mở Sửa. | Từ ngày, đến ngày, cấp và đối tượng áp dụng bị khoá; ==sửa được tên, ghi chú.== | FR-005, BR-005 |
| AC-014 | Hôm nay 15/12. | Tạo Holiday từ ngày 10/12. | ==Không lưu; hiển thị "Không tạo hoặc dời Holiday về ngày đã qua."== | BR-005, VAL-004 |
| AC-015 | ==Đã có Holiday 10/4 cấp Centre Small Wonder Tampines. Schedule A của centre bật Exclude public holidays, Schedule B tắt.== | ==Hệ thống sinh Slot tháng 4 từ hai Schedule.== | ==Schedule A không có Slot ngày 10/4. Schedule B có Slot ngày 10/4.== | ==BR-007== |
| AC-016 | HQ Admin đang tạo Holiday cấp Brand. | Để trống Brand, nhập Đến ngày 01/1 và Từ ngày 05/1, rồi lưu. | Không lưu; hiển thị "Vui lòng nhập Brand." và "Đến ngày phải bằng hoặc sau Từ ngày." | VAL-002, VAL-003 |
| AC-017 | Centre Small Wonder Tampines có Event "Year-end concert" ngày 20/12. | HQ Admin tạo Holiday 20/12 cấp Country Singapore và lưu. | Trước khi lưu, danh sách sự kiện bị ảnh hưởng hiển thị Event 20/12, không có lựa chọn Giữ hoặc Dời. Sau khi lưu, Event chuyển Đã hủy với lý do "Trùng Holiday <tên Holiday>". | FR-006, FR-007, BR-009, BR-010 |
| AC-018 | Centre Small Wonder Tampines có Learning journey từ 19/12 đến 21/12. | HQ Admin tạo Holiday 20/12 cấp Country Singapore và lưu. | Learning journey có trong danh sách bị ảnh hưởng; sau khi lưu, cả sự kiện 19/12 đến 21/12 chuyển Đã hủy. | BR-009, BR-010 |
| AC-019 | Holiday 20/12 đã làm huỷ Event 20/12. Centre có Event khác ngày 21/12. | Sửa Holiday thành 20/12 đến 21/12 và lưu. | Danh sách chỉ hiển thị Event 21/12; sau khi lưu, Event 21/12 chuyển Đã hủy; Event 20/12 giữ Đã hủy. | BR-008, BR-009 |

## 6.3 Holiday: US-003 - Sao chép Holiday sang năm sau

### User Story

Là HQ Admin, tôi muốn sao chép các Holiday đã có sang năm sau và sửa ngày của những Holiday đổi ngày theo năm, để không phải tạo lại từng Holiday.

### Functional Requirements
| FR ID | Yêu cầu chức năng |
|---|---|
| FR-008 | Hệ thống phải cho chọn một hoặc nhiều Holiday trong danh mục và sao chép sang năm sau. |
| FR-009 | Hệ thống phải hiển thị xem trước các Holiday sẽ tạo, cho sửa từ ngày, đến ngày và bỏ chọn từng dòng trước khi lưu. |

### Functional Flow - Main
1\. Người dùng lọc theo năm, chọn các Holiday cần sao chép và chọn "Sao chép sang năm sau" (FR-008, BR-011).

2\. Hệ thống hiển thị xem trước, mỗi dòng gồm: tên, cấp áp dụng, áp dụng cho, ngày nguồn, từ ngày mới, đến ngày mới, trạng thái Hợp lệ / Lỗi và lý do lỗi (FR-009, BR-012, BR-013).

3\. Người dùng sửa ngày của các Holiday đổi ngày theo năm (ví dụ Holiday theo âm lịch) và bỏ chọn dòng không cần. Hệ thống kiểm tra lại dòng vừa sửa (FR-009, BR-013, VAL-007).

4\. Hệ thống hiển thị Slot visit và sự kiện bị ảnh hưởng của các dòng hợp lệ đang chọn (FR-006, BR-006, BR-009).

5\. Người dùng lưu. Hệ thống tạo Holiday cho các dòng hợp lệ đang chọn, huỷ Slot và sự kiện bị ảnh hưởng, ghi lịch sử và hiển thị kết quả: số Holiday đã tạo, số dòng bỏ qua (FR-007, BR-013, BR-010, DATA-003).

### Functional Flow - Alternative
1\. Người dùng chọn Huỷ ở màn xem trước. Hệ thống đóng màn xem trước, không tạo Holiday nào.

2\. Holiday nguồn có từ ngày hoặc đến ngày là 29/02. Ngày mới tương ứng để trống, dòng ở trạng thái Lỗi tới khi người dùng nhập ngày (BR-012, VAL-007).

### Functional Flow - Exceptions
1\. Chưa chọn Holiday nào. Nút "Sao chép sang năm sau" bị khoá (VAL-006).

2\. Không còn dòng hợp lệ nào đang chọn. Nút Lưu bị khoá (VAL-007).

### Business Rules
| BR ID | Quy tắc |
|---|---|
| BR-011 | ==Chỉ HQ Admin sao chép Holiday; chọn được mọi Holiday, kể cả Holiday đã qua.== |
| BR-012 | Holiday sao chép ==giữ tên, cấp áp dụng, country, brand, centre, ghi chú của Holiday nguồn.== Từ ngày, đến ngày mới là cùng ngày, tháng của năm kế tiếp; ngày 29/02 để trống. Holiday sao chép là Holiday mới, độc lập với Holiday nguồn. |
| BR-013 | Mỗi dòng được kiểm tra như khi tạo thủ công (BR-003, BR-004, BR-005); dòng trùng Holiday đã có là dòng lỗi. Dòng lỗi hoặc bỏ chọn không được tạo; các dòng hợp lệ đang chọn vẫn được tạo. Slot và sự kiện bị ảnh hưởng xử lý như khi tạo thủ công (BR-006, BR-009, BR-010). |

### Validation Rules
| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-006 | Chưa chọn Holiday nào trong danh mục. | Khoá nút "Sao chép sang năm sau". |
| VAL-007 | Dòng vi phạm BR-013, hoặc thiếu từ ngày; không còn dòng hợp lệ nào đang chọn. | ==Đánh dấu dòng lỗi với lý do theo mục 8.1.== Khoá nút Lưu khi không còn dòng hợp lệ nào đang chọn. |

### UI References
| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| Holiday: UI-US-003-01 - Sao chép sang năm sau | Chưa có prototype. |

### UI Components / Field Specification
| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Chọn | Hộp chọn trên từng dòng của bảng Holiday | — | ==Không chọn; chỉ hiện với HQ Admin== | BR-011 | Chọn Holiday để sao chép. |
| Sao chép sang năm sau | Nút | — | Khoá khi chưa chọn Holiday | FR-008, VAL-006 | Mở màn xem trước. |
| Bảng xem trước | Bảng | — | Mọi dòng được chọn | FR-009, VAL-007 | Cột: Chọn, Tên, Cấp áp dụng, Áp dụng cho, Ngày nguồn, Từ ngày mới, Đến ngày mới, Trạng thái, Lý do lỗi. |
| Từ ngày mới / Đến ngày mới | Ngày | Từ ngày mới: Có | Cùng ngày, tháng năm kế tiếp | BR-012, VAL-007 | Sửa được trên từng dòng; DD/MM/YYYY. |
| Slot và sự kiện bị ảnh hưởng | Danh sách, chỉ xem | — | Ẩn khi không có | FR-006, BR-006, BR-009 | Như US-002. |
| Lưu / Huỷ | Nút | — | Lưu khoá khi không còn dòng hợp lệ nào đang chọn | VAL-007 | Tạo Holiday / đóng không lưu. |

### Data and Audit
| ID | Yêu cầu |
|---|---|
| DATA-003 | Ghi lần sao chép: người thực hiện, thời điểm, số Holiday đã tạo, số dòng bỏ qua. Mỗi Holiday tạo bằng sao chép ghi lịch sử như DATA-002, kèm Holiday nguồn. |

### Acceptance Criteria
| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-020 | Năm 2026 có "New Year's Day" 01/01/2026 và "Christmas Day" 25/12/2026 cấp Country Singapore. | HQ Admin chọn cả hai, chọn "Sao chép sang năm sau". | Xem trước có 2 dòng Hợp lệ với ngày mới 01/01/2027 và 25/12/2027. | FR-008, FR-009, BR-012 |
| AC-021 | Năm 2026 có "Chinese New Year" 17/02/2026 đến 18/02/2026 cấp Country Singapore. | Sao chép sang năm sau, sửa ngày mới thành 06/02/2027 đến 07/02/2027 và lưu. | Holiday mới được tạo với ngày 06/02/2027 đến 07/02/2027; Holiday 2026 giữ nguyên. | FR-009, BR-012, DATA-003 |
| AC-022 | Như AC-020; năm 2027 đã có "New Year's Day" 01/01/2027 cấp Country Singapore. | Sao chép, rồi lưu. | Dòng New Year's Day lỗi "Holiday đã tồn tại"; chỉ Christmas Day 2027 được tạo; kết quả ghi 1 đã tạo, 1 bỏ qua. | BR-013, VAL-007, DATA-003 |
| AC-023 | ==Hôm nay 18/12/2026. Có Holiday "National Day" 09/08/2026 cấp Country Singapore đã qua.== | ==HQ Admin chọn Holiday này và chọn "Sao chép sang năm sau".== | ==Holiday chọn được; xem trước có 1 dòng Hợp lệ với ngày mới 09/08/2027.== | ==FR-008, BR-011, BR-012== |
| AC-024 | Holiday nguồn từ ngày 29/02/2028. | Sao chép sang năm sau. | Từ ngày mới để trống; dòng lỗi "Thiếu Từ ngày" tới khi người dùng nhập ngày. | BR-012, VAL-007 |
| AC-025 | Như AC-020; centre Small Wonder Tampines có 1 Slot Available ngày 25/12/2027. | Sao chép, rồi lưu. | Xem trước hiển thị Slot 25/12/2027 bị ảnh hưởng; sau khi lưu, Slot chuyển Canceled. | BR-013, BR-006 |
| AC-026 | HQ Admin mở danh mục, chưa chọn Holiday nào. | Xem nút "Sao chép sang năm sau". | Nút bị khoá; chọn 1 Holiday thì nút mở. | FR-008, VAL-006 |

## 6.4 Holiday: US-004 - Xoá Holiday

### User Story

Là HQ Admin, tôi muốn xoá Holiday tạo nhầm khi chưa tới ngày, để lịch không hiển thị ngày nghỉ sai.

### Functional Requirements
| FR ID | Yêu cầu chức năng |
|---|---|
| FR-010 | Hệ thống phải cho xoá Holiday sau khi người dùng xác nhận. |

### Functional Flow - Main
1\. Người dùng chọn Xoá ở một Holiday chưa diễn ra. Hệ thống hiển thị "Bạn có chắc muốn xoá Holiday <tên>?" (FR-010, BR-014).

2\. Người dùng xác nhận. Hệ thống xoá Holiday khỏi danh mục và khỏi lịch các centre áp dụng và ghi lịch sử. Slot và sự kiện đã huỷ do Holiday giữ trạng thái huỷ (BR-014, BR-015, DATA-004).

### Functional Flow - Alternative
1\. Người dùng chọn Huỷ ở hộp thoại xác nhận. Hệ thống đóng hộp thoại, không xoá.

### Functional Flow - Exceptions
1\. Holiday đã hoặc đang diễn ra. Hệ thống không hiển thị nút Xoá (VAL-008).

### Business Rules
| BR ID | Quy tắc |
|---|---|
| BR-014 | Holiday chỉ xoá khi có từ ngày sau ngày hiện tại. Quyền xoá theo BR-003. Holiday bị xoá không còn trên danh mục và lịch, vẫn còn trong lịch sử. |
| BR-015 | Khi xoá Holiday, Slot và sự kiện đã huỷ do Holiday giữ trạng thái huỷ, không được khôi phục (BR-008). |

### Validation Rules
| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-008 | Holiday có từ ngày bằng hoặc trước ngày hiện tại. | Không hiển thị nút Xoá. |

### UI References
| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| Holiday: UI-US-004-01 - Xác nhận xoá Holiday | Chưa có prototype. |

### UI Components / Field Specification
| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Xoá | Nút | — | Ẩn với Holiday đã hoặc đang diễn ra | BR-014, VAL-008 | Mở hộp thoại xác nhận. |
| Xác nhận xoá | Hộp thoại, nút Xoá / Huỷ | — | — | FR-010 | "Bạn có chắc muốn xoá Holiday <tên>?" |

### Data and Audit
| ID | Yêu cầu |
|---|---|
| DATA-004 | Ghi lịch sử xoá: Holiday, người xoá, thời điểm. |

### Acceptance Criteria
| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-027 | Holiday 10/4 chưa diễn ra. | HQ Admin chọn Xoá, xác nhận. | Holiday không còn trên danh mục và lịch; lịch sử ghi lần xoá. | FR-010, BR-014, DATA-004 |
| AC-028 | Holiday 01/1 đã qua. | Mở danh mục. | Holiday 01/1 không có nút Xoá. | BR-014, VAL-008 |
| AC-029 | Holiday 10/4 đã làm 2 Slot chuyển Canceled và 1 Event chuyển Đã hủy. | Xoá Holiday 10/4, xác nhận. | Holiday bị xoá; hộp thoại không hiển thị lựa chọn khôi phục; 2 Slot giữ Canceled, Event giữ Đã hủy. | FR-010, BR-015, BR-008 |

# 7. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRS này |
|---|---|
| Holiday | Ngày hoặc khoảng ngày nghỉ khai báo trong danh mục, áp cho một country, một brand hoặc một số centre; không tổ chức sự kiện nào trong ngày Holiday. ==Holiday cấp Centre cùng ý nghĩa với Centre closure.== |
| Cấp áp dụng | Country, Brand hoặc Centre. |
| Áp dụng cộng dồn | Centre nhận Holiday của cả ba cấp chứa nó (BR-002). |
| Slot bị ảnh hưởng | Slot visit Available hoặc Booked của centre áp dụng, có ngày trong khoảng Holiday; bị huỷ khi lưu Holiday; ==Visit đã đặt trên Slot đó chuyển Cancelled== (BR-006). |
| Sự kiện bị ảnh hưởng | Sự kiện chưa hủy của centre áp dụng, có ngày trùng khoảng Holiday; bị huỷ khi lưu Holiday (BR-009, BR-010). |
| Sao chép sang năm sau | Tạo Holiday mới cho năm kế tiếp từ các Holiday đã chọn, sửa được ngày trước khi lưu (BR-012). |

# 8. Phụ lục

## 8.1 ==Lỗi khi sao chép==

| Lỗi | Điều kiện |
|---|---|
| ==Thiếu Từ ngày== | ==Từ ngày mới trống (ví dụ Holiday nguồn ngày 29/02).== |
| Sai định dạng ngày | ==Từ ngày mới hoặc Đến ngày mới không theo DD/MM/YYYY.== |
| Đến ngày trước Từ ngày | Vi phạm BR-005. |
| Ngày đã qua | ==Từ ngày mới trước ngày hiện tại.== |
| Holiday đã tồn tại | ==Trùng Holiday đã có (BR-004).== |
