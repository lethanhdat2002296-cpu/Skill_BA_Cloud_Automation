**[FRS] Danh mục Holiday theo Country, Brand, Centre**

Dự án: Busy Bees Asia CRM / SMS     Module: Administration › Danh mục Holiday
Tính năng: Danh mục Holiday: Import / Create / Edit / Delete / View (nguồn ngày nghỉ lễ cho BBA-156 · 2.4.1.01 Calendar views)

Mã tài liệu: FRS_Holiday_Country_Brand_Centre
Phiên bản: 0.1     Trạng thái: Chờ xác nhận     Ngày: 15/12/2026

Người soạn: Business Analysis     Người duyệt: Hai Nguyen     Xác nhận: BBA

# 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 15/12/2026 | Business Analysis | Tạo tài liệu theo trao đổi nội bộ ngày 15/12/2026: tách cấu hình Holiday khỏi lịch thành danh mục riêng. | Chờ xác nhận |

# 2. Mục tiêu và bối cảnh

Theo SRS, danh sách ngày nghỉ lễ quốc gia nằm trong Shared lists và được nhập từ Excel (SRS Administration 4.3); ngày nghỉ của centre quản lý trên lịch (BR-ADM-034); lịch tự tạo ngày nghỉ lễ từ danh sách HQ Admin đặt theo country (SRS Daily Operations 3.1).

Theo trao đổi ngày 15/12/2026, Holiday có cấu hình riêng: một danh mục chứa Holiday của Country, Brand và Centre, với các chức năng Import, Create, Edit, Delete, View. Danh mục là nguồn ngày nghỉ lễ hiển thị trên Visit calendar (FRS-S6-06) và là ngày loại trừ Slot khi Visit Slot Schedule bật Exclude public holidays (BBA-63).

# 3. Phạm vi

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Xem danh sách, chi tiết và lịch sử Holiday; lọc theo năm, cấp áp dụng, country, brand, centre. Tạo, sửa, xoá Holiday cấp Country, Brand, Centre. Nhập Holiday từ Excel theo mẫu, kiểm tra từng dòng, xác nhận trước khi lưu. Kiểm tra Slot visit bị ảnh hưởng khi tạo, sửa, nhập Holiday và xử lý giữ hoặc huỷ Slot. | Hiển thị Holiday trên Visit calendar (FRS-S6-06). Cấu hình Visit Slot Schedule và tuỳ chọn Exclude public holidays (BBA-63). Huỷ Slot thủ công (BBA-65). Sự kiện của centre, kể cả Centre closure (FRS-S6-06 US-002). Xuất danh mục. Tự lặp Holiday hằng năm. |

## Các item liên quan

| Mã item / Tính năng | Tên yêu cầu | Liên quan tới danh mục Holiday |
|---|---|---|
| BBA-156 · 2.4.1.01 | Calendar views (Day/Week/Month/Agenda) | Lịch hiển thị ngày nghỉ lễ lấy từ danh mục này. |
| BBA-63 · 2.8.2.01 | Slot schedules (Visit slot setting) – CRUD | Schedule bật Exclude public holidays thì ngày Holiday không sinh Slot còn trống (BR-004 của BBA-63). |
| BBA-65 · 2.8.2.03 | Cancel a generated slot | Trạng thái Slot Pending approve, Canceled. |

# 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| HQ Admin | Mọi country, brand, centre. | Xem, tạo, sửa, xoá, nhập Holiday mọi cấp. |
| Centre Director, Centre Admin | Centre của mình. | Xem Holiday áp cho centre của mình; tạo, sửa, xoá, nhập Holiday cấp Centre cho centre của mình. |
| Người dùng có quyền xem lịch | Centre được phân quyền. | Xem Holiday áp cho các centre trong phạm vi. |
| Hệ thống | Danh mục Holiday, Slot visit, lịch. | Kiểm tra dữ liệu; tìm Slot bị ảnh hưởng; huỷ Slot theo lựa chọn; gửi thông báo; ghi lịch sử. |

# 5. Tổng quan và phân rã tính năng

| **Module** | **Tính năng** | **Mô tả** | **User Story** |
|---|---|---|---|
| **Danh mục Holiday** | Xem danh mục | Danh sách, bộ lọc, chi tiết, lịch sử. | US-001 |
| **Danh mục Holiday** | Tạo và sửa Holiday | Nhập thông tin Holiday theo cấp; kiểm tra trùng; xử lý Slot bị ảnh hưởng. | US-002 |
| **Danh mục Holiday** | Xoá Holiday | Xoá Holiday chưa diễn ra, có xác nhận. | US-003 |
| **Danh mục Holiday** | Nhập từ Excel | Tải mẫu, tải file, xem lỗi từng dòng, xác nhận. | US-004 |

# 6. Yêu cầu chức năng theo User Story

## 6.1 Holiday: US-001 - Xem danh mục Holiday

### User Story

Là HQ Admin hoặc Centre Director, tôi muốn xem danh sách Holiday theo năm, cấp áp dụng, country, brand và centre, để biết centre nào nghỉ ngày nào.

### Functional Requirements
| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Hệ thống phải hiển thị danh sách Holiday với: tên, từ ngày, đến ngày, số ngày, cấp áp dụng, áp dụng cho, hiển thị cho phụ huynh, người và thời điểm cập nhật cuối. |
| FR-002 | Hệ thống phải cho lọc theo năm, cấp áp dụng, country, brand, centre và tìm theo tên. |
| FR-003 | Hệ thống phải cho mở chi tiết Holiday, gồm danh sách centre áp dụng và lịch sử thay đổi. |

### Functional Flow - Main
1\. Người dùng mở Administration › Danh mục Holiday. Hệ thống hiển thị Holiday của năm hiện tại trong phạm vi người dùng, sắp theo từ ngày tăng dần (FR-001, BR-001).

2\. Người dùng chọn bộ lọc hoặc nhập tên. Hệ thống tải lại danh sách theo bộ lọc (FR-002, BR-002).

3\. Người dùng chọn một Holiday. Hệ thống mở chi tiết: thông tin Holiday, các centre áp dụng, lịch sử thay đổi (FR-003, DATA-001).

### Functional Flow - Alternative
1\. Lọc theo một centre. Hệ thống hiển thị mọi Holiday áp cho centre đó, gồm Holiday cấp Country, Brand và Centre (FR-002, BR-002).

2\. Centre Director hoặc Centre Admin mở danh mục. Hệ thống chỉ hiển thị Holiday áp cho centre của mình; nút Sửa và Xoá chỉ có ở Holiday cấp Centre của centre mình (BR-001, BR-003).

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
| Bảng Holiday | Bảng | — | Sắp theo từ ngày tăng dần | FR-001 | Cột: Tên, Từ ngày, Đến ngày, Số ngày, Cấp áp dụng, Áp dụng cho, Hiển thị cho phụ huynh, Cập nhật cuối, Thao tác. |
| Thao tác | Nút | — | Theo quyền | BR-003 | Xem, Sửa, Xoá. |
| Tạo mới / Nhập Excel | Nút | — | Theo quyền | BR-003 | Mở US-002, US-004. |

### Data and Audit
| ID | Yêu cầu |
|---|---|
| DATA-001 | Đọc Holiday: tên, cấp áp dụng, country, brand, danh sách centre, từ ngày, đến ngày, hiển thị cho phụ huynh, ghi chú, người tạo, người cập nhật, thời điểm; lịch sử thay đổi. |

### Acceptance Criteria
| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-001 | Có Holiday 01/1 cấp Country Singapore, Holiday 15/3 cấp Brand Small Wonder (Singapore) và Holiday 10/4 cấp Centre Small Wonder Tampines. | Lọc Centre = Small Wonder Tampines. | Danh sách hiển thị cả 3 Holiday với đủ các cột. | FR-001, FR-002, BR-002 |
| AC-002 | Như AC-001. | Lọc Centre = một centre Learning Vision ở Singapore. | Danh sách chỉ hiển thị Holiday 01/1. | FR-002, BR-002 |
| AC-003 | Centre Director centre Small Wonder Tampines. | Mở danh mục. | Chỉ thấy Holiday áp cho centre mình; Holiday 01/1 và 15/3 không có nút Sửa, Xoá; Holiday 10/4 có. | BR-001, BR-003 |
| AC-004 | Không có Holiday nào có tên chứa "abc". | Tìm tên "abc". | Danh sách trống, hiển thị "Không có Holiday phù hợp với bộ lọc." | VAL-001 |
| AC-005 | Holiday đã được sửa tên 2 lần. | Mở chi tiết. | Lịch sử hiển thị 2 lần sửa với giá trị cũ, giá trị mới, người sửa, thời điểm. | FR-003, DATA-001 |

## 6.2 Holiday: US-002 - Tạo và sửa Holiday

### User Story

Là HQ Admin, tôi muốn tạo và sửa Holiday cho country, brand hoặc centre, để lịch và việc sinh Slot tham quan dùng đúng ngày nghỉ.

### Functional Requirements
| FR ID | Yêu cầu chức năng |
|---|---|
| FR-004 | Hệ thống phải cho tạo Holiday với tên, cấp áp dụng, country, brand, centre, từ ngày, đến ngày, hiển thị cho phụ huynh và ghi chú. |
| FR-005 | Hệ thống phải cho sửa Holiday chưa diễn ra ở mọi trường; Holiday đã hoặc đang diễn ra chỉ sửa tên, ghi chú, hiển thị cho phụ huynh. |
| FR-006 | Khi tạo Holiday, hoặc sửa ngày hay phạm vi áp dụng, hệ thống phải kiểm tra Slot visit bị ảnh hưởng, hiển thị danh sách và hỏi giữ hay huỷ Slot khi lưu. |
| FR-011 | ==Khi người dùng lưu Holiday đã sửa ngày hoặc phạm vi áp dụng, hoặc xoá Holiday, hệ thống phải hiển thị danh sách Slot chờ khôi phục và cho người dùng chọn Slot cần khôi phục.== |

### Functional Flow - Main
1\. Người dùng chọn Tạo mới, nhập tên, chọn cấp áp dụng và đối tượng áp dụng (country, brand hoặc centre), từ ngày, đến ngày, hiển thị cho phụ huynh, ghi chú (FR-004, BR-003).

2\. Hệ thống kiểm tra trường bắt buộc, ngày và trùng lặp (BR-004, BR-005, VAL-002 đến VAL-006).

3\. Hệ thống tìm Slot visit bị ảnh hưởng. Có Slot thì hiển thị danh sách (centre, ngày giờ, loại visit, host, trạng thái); không có thì không hiển thị (FR-006, BR-006).

4\. Người dùng lưu. Nếu có Slot bị ảnh hưởng, hệ thống hiển thị "Bạn có muốn giữ các slot visit này lại không?" (FR-006, BR-006).

5\. Hệ thống lưu Holiday, ghi lịch sử và hiển thị Holiday trên lịch của các centre áp dụng (BR-007, DATA-002).

### Functional Flow - Alternative
1\. Chọn Không giữ Slot. Hệ thống chuyển các Slot bị ảnh hưởng sang Canceled, lưu Holiday và thông báo cho người tạo Slot visit và người tạo Holiday (BR-006).

2\. Chọn Có giữ Slot. Hệ thống giữ nguyên Slot và lưu Holiday; Holiday và Slot cùng hiển thị trong ngày (BR-006).

3\. Sửa Holiday chưa diễn ra. Người dùng mở Holiday, sửa trường cần đổi. Nếu đổi ngày hoặc phạm vi áp dụng, hệ thống kiểm tra lại Slot bị ảnh hưởng theo bước 3, 4 (FR-005, FR-006). ==Nếu Holiday trước đó đã làm huỷ Slot và các Slot này không còn trong khoảng ngày hoặc phạm vi mới, khi lưu hệ thống hiển thị danh sách Slot chờ khôi phục (FR-011, BR-013, BR-014).==

4\. Sửa Holiday đã hoặc đang diễn ra. Hệ thống khoá các trường ngày và phạm vi áp dụng; chỉ cho sửa tên, ghi chú, hiển thị cho phụ huynh (FR-005, BR-005).

5\. Có Holiday khác tên trong cùng ngày, cùng đối tượng áp dụng. Hệ thống hiển thị cảnh báo kèm tên Holiday đó và vẫn cho lưu (BR-004).

### Functional Flow - Exceptions
1\. Thiếu trường bắt buộc, ngày không hợp lệ, trùng Holiday hoặc người dùng không có quyền với cấp hay centre đã chọn. Hệ thống không lưu và báo lỗi tại trường (VAL-002 đến VAL-006).

### Business Rules
| BR ID | Quy tắc |
|---|---|
| BR-003 | HQ Admin tạo, sửa Holiday mọi cấp. Centre Director và Centre Admin chỉ tạo, sửa Holiday cấp Centre cho centre của mình. |
| BR-004 | Trùng lặp: không có hai Holiday cùng tên (không phân biệt hoa thường), cùng cấp, cùng đối tượng áp dụng mà khoảng ngày giao nhau. Holiday khác tên trong cùng ngày được lưu kèm cảnh báo. |
| BR-005 | Đến ngày không trước từ ngày; đến ngày để trống thì bằng từ ngày. Không tạo Holiday có từ ngày trước ngày hiện tại. Holiday đã hoặc đang diễn ra không đổi ngày và phạm vi áp dụng. |
| BR-006 | ==Slot bị ảnh hưởng là Slot visit đang hiển thị trên lịch (theo FRS-S6-06) của các centre áp dụng (BR-002), có ngày trong khoảng Holiday; Slot Pending approve hoặc Canceled không hiển thị trên lịch nên không được kiểm tra.== Chọn Không: Slot chuyển Canceled, người tạo Slot visit và người tạo Holiday nhận thông báo. Chọn Có: Slot giữ nguyên. Cùng cách xử lý với sự kiện trên lịch (FRS-S6-06, US-002). |
| BR-007 | Holiday hiển thị trên lịch của các centre áp dụng; hiển thị trong Parents App khi bật Hiển thị cho phụ huynh. Schedule bật Exclude public holidays không sinh Slot còn trống trong ngày Holiday (BBA-63). |
| BR-013 | ==Slot chờ khôi phục là Slot đã chuyển Canceled do chính Holiday này (không gồm Slot huỷ thủ công theo BBA-65) và nay không còn nằm trong khoảng ngày hoặc phạm vi áp dụng của Holiday. Slot chỉ được khôi phục khi: giờ của Slot chưa qua; Visit Slot Schedule sinh ra Slot vẫn Active; ngày của Slot không bị Holiday hoặc sự kiện khác loại trừ; không có Slot khác trùng giờ (BBA-63). Slot không đủ điều kiện vẫn hiển thị trong danh sách, bị khoá và kèm lý do.== |
| BR-014 | ==Khôi phục là chuyển Slot từ Canceled về Available, giữ nguyên mã Slot, ngày giờ, host và loại visit; không tạo Slot mới. Danh sách mặc định không chọn Slot nào; chỉ Slot người dùng chọn được khôi phục. Người tạo Slot visit nhận thông báo; lịch sử Slot ghi lần khôi phục và Holiday liên quan.== |

### Validation Rules
| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-002 | Thiếu tên, cấp áp dụng, country, từ ngày; thiếu brand khi cấp Brand; thiếu centre khi cấp Centre. | Không lưu. Hiển thị "Vui lòng nhập <tên trường>." dưới trường thiếu. |
| VAL-003 | Đến ngày trước từ ngày. | Không lưu. Hiển thị "Đến ngày phải bằng hoặc sau Từ ngày." |
| VAL-004 | Từ ngày trước ngày hiện tại khi tạo mới. | Không lưu. Hiển thị "Không tạo Holiday cho ngày đã qua." |
| VAL-005 | Trùng Holiday theo BR-004. | Không lưu. Hiển thị "Holiday này đã tồn tại." |
| VAL-006 | Người dùng không có quyền với cấp hoặc centre đã chọn. | Không lưu. Hiển thị "Bạn không có quyền tạo Holiday cho phạm vi này." |

### UI References
| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| Holiday: UI-US-002-01 - Tạo / sửa Holiday | Chưa có prototype. |

### UI Components / Field Specification
| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Tên Holiday | Văn bản, tối đa 100 ký tự | Có | Trống | VAL-002, VAL-005 | — |
| Cấp áp dụng | Chọn một | Có | Country | VAL-002, BR-003 | Country, Brand, Centre. Centre Director chỉ có Centre. |
| Country | Chọn một | Có | Country của người dùng | VAL-002 | Danh sách country trong phạm vi. |
| Brand | Chọn một | Khi cấp Brand | — | VAL-002 | Brand thuộc country đã chọn. Cấp Centre: dùng để lọc centre, không bắt buộc. |
| Centre | Chọn nhiều | Khi cấp Centre | — | VAL-002, VAL-006 | Centre thuộc country (và brand nếu đã chọn) trong phạm vi người dùng. |
| Từ ngày | Ngày | Có | — | VAL-002, VAL-004 | Định dạng DD/MM/YYYY. |
| Đến ngày | Ngày | Không | Bằng từ ngày | VAL-003 | — |
| Hiển thị cho phụ huynh | Công tắc | — | Bật | BR-007 | Bật: Holiday hiển thị trong Parents App. |
| Ghi chú | Văn bản nhiều dòng, tối đa 500 ký tự | Không | Trống | — | — |
| Slot bị ảnh hưởng | Danh sách | — | Ẩn khi không có Slot | FR-006, BR-006 | Centre, ngày giờ, loại visit, host, trạng thái. |
| ==Slot chờ khôi phục== | ==Danh sách có ô chọn== | — | ==Ẩn khi không có Slot; mặc định không chọn== | ==FR-011, BR-013== | ==Centre, ngày giờ, loại visit, host; Slot không đủ điều kiện bị khoá kèm lý do.== |
| Thông báo giữ Slot | Hộp thoại, nút Có / Không | — | — | BR-006 | "Bạn có muốn giữ các slot visit này lại không?" |

### Data and Audit
| ID | Yêu cầu |
|---|---|
| DATA-002 | Lưu Holiday: tên, cấp áp dụng, country, brand, danh sách centre, từ ngày, đến ngày, hiển thị cho phụ huynh, ghi chú, người tạo, người sửa, thời điểm. Ghi lịch sử mỗi lần tạo, sửa với giá trị cũ và mới. Ghi nhận lựa chọn giữ hoặc huỷ Slot, danh sách Slot bị huỷ, người chọn, thời điểm. ==Với mỗi Slot bị huỷ do Holiday, lưu Holiday gây huỷ. Ghi nhận lần khôi phục Slot: Slot, Holiday liên quan, người chọn, thời điểm.== |

### Acceptance Criteria
| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-006 | HQ Admin. Không có Slot visit ngày 01/1 ở Singapore. | Tạo Holiday "New Year's Day" 01/1 cấp Country Singapore và lưu. | Holiday được lưu, không hiển thị Slot bị ảnh hưởng; lịch mọi centre Singapore hiển thị ngày 01/1 là Holiday. | FR-004, BR-002, BR-007, DATA-002 |
| AC-007 | Centre Small Wonder Tampines có 2 Slot visit Available ngày 10/4. | HQ Admin tạo Holiday 10/4 cấp Centre Small Wonder Tampines. | Danh sách hiển thị 2 Slot bị ảnh hưởng; khi lưu, hiển thị "Bạn có muốn giữ các slot visit này lại không?". | FR-006, BR-006 |
| AC-008 | Như AC-007. | Chọn Không. | Holiday được lưu; 2 Slot chuyển Canceled; người tạo Slot visit và người tạo Holiday nhận thông báo. | BR-006, DATA-002 |
| AC-009 | Như AC-007. | Chọn Có. | Holiday được lưu; 2 Slot giữ Available; lịch ngày 10/4 hiển thị Holiday và 2 Slot. | BR-006 |
| AC-027 | ==Holiday 10/4 đến 11/4 cấp Centre Small Wonder Tampines đã làm huỷ 2 Slot ngày 10/4, các Slot còn đủ điều kiện.== | ==Sửa Holiday thành 11/4 và lưu.== | ==Danh sách Slot chờ khôi phục hiển thị 2 Slot ngày 10/4, chưa chọn. Chọn 1 Slot: Slot đó về Available, Slot còn lại giữ Canceled; người tạo Slot visit nhận thông báo.== | FR-011, BR-013, BR-014, DATA-002 |
| AC-010 | Đã có Holiday "New Year's Day" 01/1 cấp Country Singapore. | Tạo thêm "new year's day" 01/1 cấp Country Singapore. | Không lưu; hiển thị "Holiday này đã tồn tại." | BR-004, VAL-005 |
| AC-011 | Centre Director centre Small Wonder Tampines. | Chọn cấp áp dụng. | Chỉ có cấp Centre và chỉ chọn được centre Small Wonder Tampines. | BR-003, VAL-006 |
| AC-012 | Holiday 01/1 đã qua. | Mở Sửa. | Từ ngày, đến ngày, cấp và đối tượng áp dụng bị khoá; sửa được tên, ghi chú, hiển thị cho phụ huynh. | FR-005, BR-005 |
| AC-013 | Hôm nay 15/12. | Tạo Holiday từ ngày 10/12. | Không lưu; hiển thị "Không tạo Holiday cho ngày đã qua." | BR-005, VAL-004 |
| AC-014 | Holiday tắt Hiển thị cho phụ huynh. | Phụ huynh centre áp dụng mở lịch Parents App. | Holiday không hiển thị. | BR-007 |
| AC-025 | HQ Admin đang tạo Holiday cấp Brand. | Để trống Brand, nhập Đến ngày 01/1 và Từ ngày 05/1, rồi lưu. | Không lưu; hiển thị "Vui lòng nhập Brand." và "Đến ngày phải bằng hoặc sau Từ ngày." | VAL-002, VAL-003 |

## 6.3 Holiday: US-003 - Xoá Holiday

### User Story

Là HQ Admin, tôi muốn xoá Holiday tạo nhầm khi chưa tới ngày, để lịch không hiển thị ngày nghỉ sai.

### Functional Requirements
| FR ID | Yêu cầu chức năng |
|---|---|
| FR-007 | Hệ thống phải cho xoá Holiday chưa diễn ra sau khi người dùng xác nhận. |

### Functional Flow - Main
1\. Người dùng chọn Xoá ở một Holiday chưa diễn ra. Hệ thống hiển thị "Bạn có chắc muốn xoá Holiday <tên>?" (FR-007, BR-008). ==Nếu Holiday đã làm huỷ Slot, hộp thoại hiển thị thêm danh sách Slot chờ khôi phục để người dùng chọn (FR-011, BR-009).==

2\. Người dùng xác nhận. Hệ thống xoá Holiday khỏi danh mục và khỏi lịch các centre áp dụng, ==khôi phục các Slot đã chọn,== ghi lịch sử (BR-008, BR-009, DATA-003).

### Functional Flow - Alternative
1\. Người dùng chọn Huỷ ở hộp thoại xác nhận. Hệ thống đóng hộp thoại, không xoá.

### Functional Flow - Exceptions
1\. Holiday đã hoặc đang diễn ra. Hệ thống không hiển thị nút Xoá (VAL-007).

### Business Rules
| BR ID | Quy tắc |
|---|---|
| BR-008 | Chỉ xoá Holiday có từ ngày sau ngày hiện tại; quyền xoá theo BR-003. Holiday bị xoá không còn trên danh mục và lịch, vẫn còn trong lịch sử. |
| BR-009 | ==Khi xoá Holiday đã làm huỷ Slot, mọi Slot đó trở thành Slot chờ khôi phục và được xử lý theo BR-013, BR-014.== |

### Validation Rules
| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-007 | Holiday có từ ngày bằng hoặc trước ngày hiện tại. | Không hiển thị nút Xoá. |

### UI References
| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| Holiday: UI-US-003-01 - Xác nhận xoá Holiday | Chưa có prototype. |

### UI Components / Field Specification
| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Xoá | Nút | — | Ẩn với Holiday đã hoặc đang diễn ra | BR-008, VAL-007 | Mở hộp thoại xác nhận. |
| Xác nhận xoá | Hộp thoại, nút Xoá / Huỷ | — | — | FR-007 | "Bạn có chắc muốn xoá Holiday <tên>?" ==Kèm danh sách Slot chờ khôi phục nếu có (BR-009).== |

### Data and Audit
| ID | Yêu cầu |
|---|---|
| DATA-003 | Ghi lịch sử xoá: Holiday, người xoá, thời điểm. ==Ghi nhận Slot được khôi phục khi xoá như DATA-002.== |

### Acceptance Criteria
| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-015 | Holiday 10/4 chưa diễn ra. | HQ Admin chọn Xoá, xác nhận. | Holiday không còn trên danh mục và lịch; lịch sử ghi lần xoá. | FR-007, BR-008, DATA-003 |
| AC-016 | Holiday 01/1 đã qua. | Mở danh mục. | Holiday 01/1 không có nút Xoá. | BR-008, VAL-007 |
| AC-017 | Holiday 10/4 đã làm 2 Slot chuyển Canceled. | ==Xoá Holiday 10/4, chọn khôi phục cả 2 Slot, xác nhận.== | ==Holiday bị xoá; 2 Slot về Available, giữ nguyên mã Slot; người tạo Slot visit nhận thông báo.== | ==FR-011, BR-009, BR-014== |
| AC-028 | ==Như AC-017, nhưng giờ của 1 Slot đã qua.== | ==Xoá Holiday 10/4.== | ==Slot đã qua giờ hiển thị bị khoá với lý do "Giờ của Slot đã qua"; chỉ chọn được Slot còn lại.== | BR-013 |

## 6.4 Holiday: US-004 - Nhập Holiday từ Excel

### User Story

Là HQ Admin, tôi muốn nhập nhiều Holiday từ file Excel, để khai báo ngày nghỉ cả năm cho các country, brand, centre một lần.

### Functional Requirements
| FR ID | Yêu cầu chức năng |
|---|---|
| FR-008 | Hệ thống phải cho tải file mẫu Excel gồm sheet Holiday, Hướng dẫn và Danh mục country, brand, centre trong phạm vi người dùng. |
| FR-009 | Hệ thống phải đọc file tải lên, kiểm tra từng dòng và hiển thị xem trước: số dòng hợp lệ, số dòng lỗi, lý do lỗi theo dòng, Slot bị ảnh hưởng của các dòng hợp lệ. |
| FR-010 | Hệ thống phải chỉ lưu các dòng hợp lệ sau khi người dùng xác nhận, và cho tải file lỗi. |

### Functional Flow - Main
1\. Người dùng chọn Nhập Excel, tải file mẫu (FR-008).

2\. Người dùng điền file và tải lên. Hệ thống kiểm tra mẫu và từng dòng (FR-009, BR-010, BR-011).

3\. Hệ thống hiển thị xem trước: tổng dòng, dòng hợp lệ, dòng lỗi kèm lý do, danh sách Slot bị ảnh hưởng (FR-009, BR-006).

4\. Người dùng xác nhận nhập. Nếu có Slot bị ảnh hưởng, hệ thống hỏi "Bạn có muốn giữ các slot visit này lại không?" một lần cho cả file (FR-010, BR-006, BR-012).

5\. Hệ thống lưu các dòng hợp lệ, ghi lịch sử và hiển thị kết quả: số Holiday đã tạo, số dòng bỏ qua (FR-010, DATA-004).

### Functional Flow - Alternative
1\. Tải file lỗi. Người dùng chọn Tải file lỗi; hệ thống trả file đã tải lên, thêm cột Lỗi ở các dòng lỗi (FR-010).

2\. Huỷ nhập ở bước xem trước. Hệ thống không lưu dòng nào.

### Functional Flow - Exceptions
1\. File không đúng định dạng hoặc không đúng mẫu. Hệ thống không đọc file và báo lỗi (VAL-008).

2\. File không có dòng dữ liệu, hoặc không có dòng hợp lệ. Hệ thống không cho xác nhận nhập (VAL-009).

### Business Rules
| BR ID | Quy tắc |
|---|---|
| BR-010 | File .xlsx theo mẫu; hệ thống chỉ đọc sheet Holiday, dòng 1 là tiêu đề, dòng trống được bỏ qua; tối đa 1.000 dòng dữ liệu mỗi lần. |
| BR-011 | Mỗi dòng được kiểm tra như khi tạo thủ công (BR-003, BR-004, BR-005) và không trùng với dòng khác trong cùng file. Country, Brand, Centre phải khớp tên trong sheet Danh mục. |
| BR-012 | Nhập chỉ tạo Holiday mới, không sửa Holiday đã có; dòng trùng Holiday đã có là dòng lỗi. Dòng lỗi bị bỏ qua, các dòng hợp lệ vẫn được lưu. |

### Validation Rules
| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-008 | File không phải .xlsx, thiếu sheet Holiday hoặc sai tiêu đề cột. | Hiển thị "File không đúng mẫu. Vui lòng tải file mẫu mới." |
| VAL-009 | File không có dòng dữ liệu, hoặc mọi dòng đều lỗi; quá 1.000 dòng. | Không cho xác nhận nhập. Hiển thị lý do. |
| VAL-010 | Dòng vi phạm BR-011, BR-012. | Đánh dấu dòng lỗi với lý do theo mục 8.2. |

### UI References
| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| Holiday: UI-US-004-01 - Nhập Holiday từ Excel | Chưa có prototype. Mẫu file: mục 8.1. |

### UI Components / Field Specification
| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Tải file mẫu | Nút | — | — | FR-008 | Tải file mẫu với sheet Danh mục theo phạm vi người dùng. |
| Chọn file | Tải tệp | Có | — | VAL-008 | Chỉ nhận .xlsx. |
| Kết quả kiểm tra | Bảng | — | — | FR-009, VAL-010 | Số dòng, tên Holiday, ngày, cấp, áp dụng cho, trạng thái Hợp lệ / Lỗi, lý do lỗi. |
| Slot bị ảnh hưởng | Danh sách | — | Ẩn khi không có Slot | BR-006 | Centre, ngày giờ, loại visit, host, trạng thái. |
| Tải file lỗi | Nút | — | Chỉ hiện khi có dòng lỗi | FR-010 | Trả file kèm cột Lỗi. |
| Xác nhận nhập / Huỷ | Nút | — | Xác nhận khoá khi không có dòng hợp lệ | FR-010, VAL-009 | Lưu dòng hợp lệ / đóng không lưu. |

### Data and Audit
| ID | Yêu cầu |
|---|---|
| DATA-004 | Ghi lần nhập: tên file, người nhập, thời điểm, số dòng, số Holiday đã tạo, số dòng lỗi; mỗi Holiday tạo từ file ghi lịch sử như DATA-002. |

### Acceptance Criteria
| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-018 | HQ Admin. | Chọn Tải file mẫu. | File có 3 sheet Holiday, Hướng dẫn, Danh mục; sheet Danh mục liệt kê country, brand, centre trong phạm vi. | FR-008 |
| AC-019 | File có 4 dòng hợp lệ, 1 dòng thiếu Từ ngày. | Tải file lên. | Xem trước hiển thị 4 dòng hợp lệ, 1 dòng lỗi "Thiếu Từ ngày". | FR-009, BR-011, VAL-010 |
| AC-020 | Như AC-019, không có Slot bị ảnh hưởng. | Xác nhận nhập. | 4 Holiday được tạo; dòng lỗi bị bỏ qua; kết quả ghi 4 đã tạo, 1 bỏ qua. | FR-010, BR-012, DATA-004 |
| AC-021 | File có dòng trùng Holiday đã có. | Tải file lên. | Dòng đó lỗi "Holiday đã tồn tại". | BR-012, VAL-010 |
| AC-022 | File .csv hoặc thiếu sheet Holiday. | Tải file lên. | Hiển thị "File không đúng mẫu. Vui lòng tải file mẫu mới." | VAL-008 |
| AC-023 | Các dòng hợp lệ có 3 Slot bị ảnh hưởng. | Xác nhận nhập, chọn Không. | Holiday được tạo; 3 Slot chuyển Canceled; người tạo Slot visit và người nhập nhận thông báo. | BR-006 |
| AC-024 | Centre Director centre Small Wonder Tampines. | Nhập file có dòng cấp Country. | Dòng đó lỗi "Không có quyền với phạm vi này". | BR-003, BR-011 |
| AC-026 | File có 1.200 dòng dữ liệu, hoặc mọi dòng đều lỗi. | Tải file lên. | Nút Xác nhận nhập bị khoá; hiển thị lý do. | BR-010, VAL-009 |

# 7. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRS này |
|---|---|
| Holiday | Ngày hoặc khoảng ngày nghỉ khai báo trong danh mục, áp cho một country, một brand hoặc một số centre. ==Holiday cấp Centre cùng ý nghĩa với Centre closure; quyền quản lý cấp Centre theo quy tắc cũ của Centre closure (BR-OPS-036).== |
| Cấp áp dụng | Country, Brand hoặc Centre. |
| Áp dụng cộng dồn | Centre nhận Holiday của cả ba cấp chứa nó (BR-002). |
| ==Slot chờ khôi phục== | ==Slot đã bị huỷ do Holiday, nay không còn trùng sau khi Holiday đổi ngày, đổi phạm vi hoặc bị xoá (BR-013).== |
| Slot bị ảnh hưởng | ==Slot visit đang hiển thị trên lịch của centre áp dụng, có ngày trong khoảng Holiday (BR-006).== |

# 8. Phụ lục

## 8.1 Mẫu Excel nhập Holiday

File `Mau_Nhap_Holiday.xlsx` gồm 3 sheet: **Holiday** (dữ liệu nhập), **Hướng dẫn**, **Danh mục** (country, brand, centre trong phạm vi người dùng, sinh lúc tải mẫu).

| Cột | Tiêu đề | Bắt buộc | Định dạng / Giá trị | Ghi chú |
|---|---|---|---|---|
| A | STT | Không | Số | Chỉ để tham chiếu dòng. |
| B | Tên Holiday | Có | Văn bản, tối đa 100 ký tự | — |
| C | Từ ngày | Có | DD/MM/YYYY | Không trước ngày nhập. |
| D | Đến ngày | Không | DD/MM/YYYY | Trống thì bằng Từ ngày. |
| E | Cấp áp dụng | Có | Country / Brand / Centre | Chọn từ danh sách. |
| F | Country | Có | Tên trong sheet Danh mục | — |
| G | Brand | Khi cấp Brand | Tên trong sheet Danh mục | Cấp Centre: điền thì phải khớp brand của centre. |
| H | Centre | Khi cấp Centre | Tên trong sheet Danh mục; nhiều centre cách nhau dấu ";" | — |
| I | Hiển thị cho phụ huynh | Không | Có / Không | Trống thì là Có. |
| J | Ghi chú | Không | Văn bản, tối đa 500 ký tự | — |

Ví dụ dữ liệu:

| STT | Tên Holiday | Từ ngày | Đến ngày | Cấp áp dụng | Country | Brand | Centre | Hiển thị cho phụ huynh | Ghi chú |
|---|---|---|---|---|---|---|---|---|---|
| 1 | New Year's Day | 01/01/2027 | 01/01/2027 | Country | Singapore | | | Có | |
| 2 | New Year's Day | 01/01/2027 | | Country | Malaysia | | | Có | |
| 3 | Ngày nghỉ của brand (ví dụ) | 15/03/2027 | 15/03/2027 | Brand | Singapore | Small Wonder | | Không | |
| 4 | Ngày nghỉ của centre (ví dụ) | 10/04/2027 | 11/04/2027 | Centre | Singapore | Small Wonder | Small Wonder Tampines | Có | |

## 8.2 Lỗi khi nhập

| Lỗi | Điều kiện |
|---|---|
| Thiếu <tên cột> | Cột bắt buộc trống theo cấp áp dụng. |
| Sai định dạng ngày | Từ ngày hoặc Đến ngày không theo DD/MM/YYYY. |
| Đến ngày trước Từ ngày | Vi phạm BR-005. |
| Ngày đã qua | Từ ngày trước ngày nhập. |
| Cấp áp dụng không hợp lệ | Khác Country, Brand, Centre. |
| Không tìm thấy country / brand / centre | Tên không có trong sheet Danh mục, hoặc brand, centre không thuộc country đã ghi. |
| Không có quyền với phạm vi này | Vi phạm BR-003. |
| Holiday đã tồn tại | Trùng Holiday đã có (BR-004, BR-012). |
| Trùng dòng <số> | Trùng một dòng khác trong file. |
