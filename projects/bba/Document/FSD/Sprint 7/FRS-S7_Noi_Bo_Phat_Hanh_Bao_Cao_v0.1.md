**[FRS nội bộ] Phát hành báo cáo tiến bộ (Release reports)**

Dự án: Busy Bees Asia CRM / SMS     Module: Learning › Progress reports

Tính năng: Đặt ngày giờ phụ huynh xem được báo cáo tiến bộ cho các centre và lớp được chọn; xem, sửa, xóa cấu hình phát hành

Mã tài liệu: FRS-S7_Release_Reports

Phiên bản: 0.1     Trạng thái: Nội bộ, chờ xác nhận     Ngày: 30/12/2026

Người soạn: Business Analysis     Người duyệt: Hai Nguyen     Xác nhận: Nội bộ

# 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 30/12/2026 | Business Analysis | Tạo tài liệu nội bộ cho chức năng Phát hành báo cáo. | Chờ xác nhận |

# 2. Mục tiêu và bối cảnh

Mặc định, phụ huynh xem được báo cáo đã duyệt vào ngày cuối của kỳ theo Release calendar. Chức năng này cho HQ Admin đặt ngày giờ khác cho từng centre hoặc từng lớp, sớm hơn hoặc muộn hơn. Centre và lớp không được đặt riêng vẫn theo Release calendar.

Tài liệu dùng nội bộ, chưa gắn mã BBA và không thuộc BBA-213, BBA-214, BBA-215, BBA-216.

# 3. Phạm vi

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Xem danh sách và chi tiết cấu hình phát hành.<br>Đặt ngày giờ phát hành theo centre, lớp, kỳ.<br>Sửa, xóa cấu hình.<br>Áp ngày giờ phát hành cho báo cáo đã duyệt. | Release calendar (BBA-117).<br>Chấm, nộp, duyệt, trả lại báo cáo (BBA-213, BBA-214, BBA-215, BBA-216).<br>Thu hồi báo cáo đã công bố.<br>Màn hình xem của phụ huynh. |

# 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| HQ Admin | Mọi centre. | Xem, đặt, sửa, xóa cấu hình phát hành. |
| Centre Director | Cấu hình có centre mình. | Chỉ xem. |
| HQ Curriculum | Mọi centre. | Chỉ xem. |
| Giáo viên | Lớp mình. | Không thấy tab Release reports; chỉ thấy ngày phát hành ở trang báo cáo của lớp. |
| Hệ thống | Mọi báo cáo. | Công bố báo cáo đã duyệt theo ngày giờ phát hành, ghi lịch sử. |

# 5. Tổng quan và phân rã tính năng

| **Module** | **Tính năng** | **Mô tả** | **User Story** |
|---|---|---|---|
| **Release reports** | Đặt ngày phát hành | Chọn centre, lớp, kỳ, ngày, giờ; công bố báo cáo đã duyệt theo ngày giờ đó. | US-001 |
| Release reports | Xem cấu hình phát hành | Danh sách, tìm kiếm, lọc, chi tiết, lịch sử. | US-002 |
| Release reports | Sửa, xóa cấu hình phát hành | Đổi cấu hình; xóa để lớp theo lại Release calendar. | US-003 |

# 6. Yêu cầu chức năng theo User Story

## 6.1 US-001 - Đặt ngày phát hành

### User Story

Là HQ Admin, tôi muốn đặt ngày giờ phát hành riêng cho các centre và lớp, để phụ huynh nhận báo cáo đúng thời điểm trường muốn.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-001 | Đặt ngày giờ phát hành cho các centre, lớp và kỳ được chọn. |
| FR-002 | Cho biết số báo cáo bị ảnh hưởng trước khi lưu. |
| FR-003 | Công bố báo cáo đã duyệt theo ngày giờ phát hành. |

### Functional Flow - Main

1\. HQ Admin mở Learning › Progress reports, tab Release reports và chọn Set release date (FR-001, BR-001).
2\. HQ Admin chọn centre, lớp, kỳ, ngày và giờ (FR-001, BR-002, BR-003).
3\. Hệ thống hiển thị số báo cáo của lớp, số báo cáo đã duyệt, chưa duyệt và đã công bố thuộc cấu hình (FR-002, BR-007).
4\. HQ Admin chọn Save. Hệ thống lưu cấu hình (FR-001, BR-005).
5\. Tới ngày giờ phát hành, hệ thống công bố các báo cáo đã duyệt cho phụ huynh (FR-003, BR-004, BR-006).

### Functional Flow - Alternative

1\. HQ Admin chọn All centres hoặc All classes. Cấu hình áp dụng cả cho centre, lớp tạo sau (BR-002).
2\. Ngày giờ đã chọn đã qua. Hệ thống công bố ngay các báo cáo đã duyệt khi lưu (FR-003, BR-006).
3\. HQ Admin chọn Cancel. Hệ thống không lưu (FR-001).

### Functional Flow - Exceptions

1\. Thiếu trường bắt buộc. Hệ thống không lưu và báo lỗi tại trường (VAL-001).
2\. Lớp đã có cấu hình khác cho cùng kỳ. Hệ thống không lưu và nêu lớp, kỳ bị trùng (VAL-002).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-001 | Chỉ HQ Admin đặt, sửa, xóa cấu hình. HQ Curriculum xem mọi cấu hình; Centre Director xem cấu hình có centre mình. Giáo viên không thấy tab Release reports. |
| BR-002 | Mỗi cấu hình chọn một, nhiều hoặc tất cả centre; và một, nhiều hoặc tất cả lớp của các centre đó. Chọn All centres hoặc All classes thì centre, lớp tạo sau cũng theo cấu hình. |
| BR-003 | Mỗi cấu hình chọn một hoặc nhiều kỳ. Danh sách kỳ lấy từ Release calendar của các lớp đã chọn (tháng, học kỳ hoặc nửa năm), trong năm học hiện tại và năm kế tiếp, không gồm kỳ đã Released. |
| BR-004 | Lớp và kỳ có cấu hình thì theo ngày giờ của cấu hình, kể cả khi sớm hoặc muộn hơn ngày cuối kỳ. Lớp và kỳ không có cấu hình thì theo Release calendar: ngày cuối kỳ, hoặc sớm hơn khi HQ chuyển kỳ sang Released. |
| BR-005 | Mỗi lớp trong một kỳ chỉ có một cấu hình. |
| BR-006 | Chỉ báo cáo đã duyệt (Approved) được công bố. Duyệt trước giờ phát hành thì báo cáo là Approved và tự thành Published khi tới giờ; duyệt từ giờ phát hành trở đi thì là Published ngay. Đặt ngày giờ đã qua thì báo cáo Approved thành Published ngay khi lưu. Ví dụ: đặt 25/01/2027, 18:00; báo cáo duyệt ngày 20/01 tới phụ huynh lúc 18:00 ngày 25/01; báo cáo duyệt ngày 26/01 tới phụ huynh ngay. |
| BR-007 | Báo cáo đã Published không bị thu lại khi đặt, sửa hoặc xóa cấu hình. |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | Thiếu Centres, Classes, Term / Month, Release date hoặc Time. | Không lưu. Hiển thị dưới trường: “Trường này là bắt buộc.” |
| VAL-002 | Một lớp đã có cấu hình khác cho cùng kỳ. | Không lưu. Hiển thị dưới Classes: “{Tên lớp} đã có ngày phát hành cho {kỳ}. Hãy sửa cấu hình đó.” |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| UI-US-001-01 - Set release date | Nút Set release date ở tab Release reports: https://prototypeweb-six.vercel.app/index.html?sprint=7&tab=reports7 |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Centres | Chọn nhiều, có tìm kiếm | Có | Trống | VAL-001; BR-002 | Có lựa chọn All centres. Đổi centre thì bỏ các lớp không thuộc centre đã chọn. |
| Classes | Chọn nhiều, có tìm kiếm | Có | Trống; mở khi đã chọn centre | VAL-001; VAL-002; BR-002 | Có lựa chọn All classes. Tên lớp kèm level hoặc centre. |
| Term / Month | Chọn nhiều, có tìm kiếm | Có | Trống; mở khi đã chọn lớp | VAL-001; BR-003 | Các kỳ của những lớp đã chọn. |
| Release date | Ngày | Có | Trống | VAL-001; BR-006 | Chọn được ngày đã qua. |
| Time | Giờ | Có | 18:00 | VAL-001 | Giờ phụ huynh bắt đầu xem được báo cáo. |
| Báo cáo bị ảnh hưởng | Text | — | Hiện khi đã chọn đủ | FR-002; BR-006; BR-007 | Số báo cáo lớp thuộc cấu hình; số báo cáo đã duyệt gửi ngay hoặc gửi vào ngày đã đặt; số chưa duyệt; số đã công bố và không đổi. Chưa có báo cáo thì hiển thị “Chưa có báo cáo nào được tạo cho lựa chọn này.” |
| Cancel / Save | Nút | — | — | FR-001 | Cancel không lưu; Save lưu cấu hình. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-001 | Lưu cấu hình: các centre hoặc All centres, các lớp hoặc All classes, các kỳ, ngày, giờ, người tạo, ngày tạo. Lịch sử của báo cáo ghi lần công bố và nguồn là cấu hình phát hành hay Release calendar. |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-001 | Người dùng lần lượt là HQ Admin, HQ Curriculum, Centre Director, giáo viên chủ nhiệm. | Mở Learning › Progress reports. | HQ Admin có tab Release reports và Set release date. HQ Curriculum, Centre Director có tab, không có Set release date; Centre Director chỉ thấy cấu hình có centre mình. Giáo viên không có tab. | BR-001 |
| AC-002 | Kỳ tháng 1/2027 của Odyssey Orchard kết thúc 31/01/2027; lớp Explorers có 2 báo cáo Approved, 4 báo cáo Submitted; lớp Voyagers chưa có cấu hình. | Ngày 20/01/2027, HQ Admin chọn Odyssey Orchard, Explorers, tháng 1, 25/01/2027, 18:00 và Save. | Trước khi lưu, form cho biết 2 báo cáo gửi ngày 25/01/2027, 18:00 và 4 báo cáo chưa duyệt. Sau khi lưu, ngày phát hành ở trang lớp Explorers là 25/01/2027, 18:00; lớp Voyagers vẫn là 31/01/2027. | FR-001; FR-002; BR-004; DATA-001 |
| AC-003 | Như AC-002, cấu hình đã lưu. | Tới 18:00 ngày 25/01/2027; sau đó Centre Director duyệt thêm một báo cáo ngày 26/01/2027. | 2 báo cáo thành Published lúc 18:00 ngày 25/01; báo cáo duyệt ngày 26/01 là Published ngay; các báo cáo chưa duyệt không tới phụ huynh. | FR-003; BR-006 |
| AC-004 | Kỳ kết thúc 31/01/2027; lớp Explorers có cấu hình 05/02/2027, 18:00 và 1 báo cáo Approved. | Phụ huynh mở app ngày 01/02/2027. | Chưa thấy báo cáo; báo cáo vẫn Approved. | BR-004 |
| AC-005 | Small Wonder Tampines có cấu hình All classes cho Term 1 · 2027. | Centre tạo thêm lớp Tulips và báo cáo Term 1 của lớp. | Ngày phát hành của Tulips theo cấu hình. | BR-002 |
| AC-006 | Lớp Explorers phát hành theo tháng; tháng 12/2026 là Released, tháng 1/2027 là Held. | HQ Admin chọn lớp Explorers ở form. | Term / Month có tháng 1/2027, không có tháng 12/2026. | BR-003 |
| AC-007 | Lớp có 1 báo cáo Published và 1 báo cáo Approved. | HQ Admin đặt ngày phát hành là hôm qua và Save. | Báo cáo Approved thành Published ngay; báo cáo Published không đổi. | FR-003; BR-006; BR-007 |
| AC-008 | Form Set release date đang mở. | HQ Admin để trống mọi trường và Save. | Không lưu; “Trường này là bắt buộc.” hiển thị dưới từng trường trống. | VAL-001 |
| AC-009 | Explorers đã có cấu hình cho tháng 1/2027. | HQ Admin đặt cấu hình mới cho Odyssey Orchard, All classes, tháng 1/2027 và Save. | Không lưu; hiển thị Explorers đã có ngày phát hành cho tháng 1/2027. | BR-005; VAL-002 |

## 6.2 US-002 - Xem cấu hình phát hành

### User Story

Là HQ Admin, tôi muốn xem các cấu hình phát hành và trạng thái, để biết lớp nào có ngày phát hành riêng.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-004 | Xem danh sách cấu hình phát hành; tìm kiếm, lọc danh sách. |
| FR-005 | Xem chi tiết và lịch sử của một cấu hình. |

### Functional Flow - Main

1\. Người dùng mở tab Release reports. Hệ thống hiển thị danh sách cấu hình (FR-004, BR-001, BR-008).
2\. Người dùng chọn View ở menu ⋯. Hệ thống hiển thị chi tiết, số báo cáo bị ảnh hưởng và lịch sử (FR-005).

### Functional Flow - Alternative

1\. Người dùng tìm kiếm hoặc lọc theo centre, trạng thái (FR-004).

### Functional Flow - Exceptions

1\. Không có cấu hình khớp tìm kiếm, bộ lọc. Hệ thống hiển thị danh sách trống (VAL-003).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-008 | Cấu hình là Scheduled khi chưa tới ngày giờ phát hành, là Released khi đã tới hoặc đã qua. Danh sách xếp ngày phát hành muộn nhất lên trước. Phân trang 20 / 50 / 100 dòng. |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-003 | Không có cấu hình khớp tìm kiếm, bộ lọc. | Hiển thị danh sách trống với thông báo “Không có kết quả phù hợp.” |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| UI-US-002-01 - Release reports | Learning › Progress reports, tab Release reports |
| UI-US-002-02 - Release setup | ⋯ › View |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Ghi chú đầu trang | Text | — | — | BR-004 | “Lớp không có cấu hình ở đây thì theo Lịch phát hành: phụ huynh thấy báo cáo đã duyệt vào ngày cuối kỳ.” |
| Tìm kiếm | Ô tìm kiếm | — | Trống | FR-004 | Tìm theo centre, lớp, kỳ. |
| Bộ lọc Centre / Status | Chọn | — | All | FR-004; BR-008 | Status gồm Scheduled, Released. Centre Director không có bộ lọc Centre. |
| Bảng cấu hình | Bảng | — | Theo BR-008 | FR-004; BR-008 | Cột: Centres, Classes, Term / Month, Release date, Status, Created by, Created on, Actions. |
| Actions | Menu | — | Theo quyền | BR-001 | HQ Admin: View, Edit, Delete. Vai trò khác: View. |
| Release setup | Hộp chi tiết | — | Chỉ đọc | FR-005 | Trạng thái, Centres, Classes, Term / Month, Release date, số báo cáo bị ảnh hưởng, Change log. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-002 | Đọc cấu hình ở DATA-001, Release calendar (BBA-117), trạng thái báo cáo của các lớp thuộc cấu hình (BBA-213, BBA-214, BBA-215, BBA-216). |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-010 | Có cấu hình của Agape Little Uni ngày 28/01/2027, 18:00 và của Small Wonder Bukit Timah ngày 16/01/2027, 18:00. Hôm nay là 20/01/2027. | HQ Admin mở Release reports; sau đó lọc Status = Scheduled. | Lần đầu có hai dòng, Agape Little Uni ở trên và là Scheduled, Small Wonder Bukit Timah là Released. Sau khi lọc còn Agape Little Uni. | FR-004; BR-008; DATA-002 |
| AC-011 | Cấu hình của Agape Little Uni đã được sửa giờ một lần. | HQ Admin chọn View. | Hiển thị đủ thông tin cấu hình, số báo cáo bị ảnh hưởng; Change log có lần tạo và lần sửa. | FR-005 |
| AC-012 | Không có cấu hình nào của lớp “Tulips”. | HQ Admin tìm “Tulips”. | Danh sách trống, hiển thị “Không có kết quả phù hợp.” | VAL-003 |

## 6.3 US-003 - Sửa, xóa cấu hình phát hành

### User Story

Là HQ Admin, tôi muốn đổi hoặc bỏ ngày phát hành đã đặt, để điều chỉnh khi kế hoạch của trường thay đổi.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-006 | Sửa cấu hình phát hành. |
| FR-007 | Xóa cấu hình phát hành. |

### Functional Flow - Main

1\. HQ Admin chọn Edit, đổi centre, lớp, kỳ, ngày hoặc giờ rồi chọn Save. Hệ thống kiểm tra như khi đặt mới, lưu và ghi lịch sử (FR-006, BR-005, BR-007).

### Functional Flow - Alternative

1\. HQ Admin chọn Delete và xác nhận. Hệ thống xóa cấu hình; các lớp theo lại Release calendar (FR-007, BR-009).
2\. HQ Admin chọn Cancel. Cấu hình giữ nguyên (FR-006, FR-007).

### Functional Flow - Exceptions

1\. Save nhưng không sửa gì. Hệ thống không lưu và hiển thị thông báo (VAL-004).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-009 | Xóa cấu hình thì các lớp theo lại Release calendar. Báo cáo Approved của kỳ đã qua ngày cuối thành Published ngay; kỳ chưa kết thúc thì chờ tới ngày cuối kỳ. |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-004 | Save khi sửa mà không có giá trị nào thay đổi. | Không lưu, không ghi lịch sử. Hiển thị: “Không có thay đổi để lưu.” |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| UI-US-003-01 - Edit release date | ⋯ › Edit |
| UI-US-003-02 - Delete release setup | ⋯ › Delete |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Form Edit release date | Form | — | Giá trị đang lưu | FR-006; VAL-001; VAL-002; VAL-004 | Các trường như US-001. |
| Hộp Delete release setup | Hộp xác nhận | — | — | FR-007; BR-007; BR-009 | Nêu centre, lớp, kỳ, ngày phát hành và “Các lớp này theo lại Lịch phát hành. Báo cáo đã xuất bản thì phụ huynh vẫn thấy.”; nút Cancel, Delete. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-003 | Ghi lịch sử mỗi lần tạo, sửa: người thực hiện, thời điểm, giá trị cũ, giá trị mới. Lưu người xóa và thời điểm xóa. |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-013 | Cấu hình của Explorers là 25/01/2027, 18:00, đã có 1 báo cáo Published. Hôm nay là 26/01/2027. | HQ Admin đổi ngày thành 28/01/2027 và Save. | Cấu hình là Scheduled; báo cáo Published vẫn hiển thị cho phụ huynh; Change log có ngày cũ, ngày mới, người sửa. | FR-006; BR-007; BR-008; DATA-003 |
| AC-014 | Explorers có cấu hình 05/02/2027 cho kỳ kết thúc 31/01/2027 và 1 báo cáo Approved. | HQ Admin xóa cấu hình ngày 20/01/2027; ở lần khác, xóa ngày 02/02/2027. | Lần đầu báo cáo giữ Approved và chờ tới 31/01/2027. Lần sau báo cáo là Published ngay. | FR-007; BR-009 |
| AC-015 | Form Edit release date đang mở. | HQ Admin chọn Save khi chưa sửa gì. | Không lưu; hiển thị “Không có thay đổi để lưu.” | VAL-004 |

# 7. Câu hỏi mở

| OQ | Người chốt | Câu hỏi | Bản nháp đang viết theo |
|---|---|---|---|
| OQ-001 | Hai Nguyen | Centre Director có được đặt ngày phát hành cho centre mình không? | Không; chỉ HQ Admin. |
| OQ-002 | Hai Nguyen | Centre đã có cấu hình All classes, một lớp cần ngày khác: chặn trùng, hay cấu hình của riêng lớp đó được ưu tiên? | Chặn trùng theo BR-005; HQ Admin sửa cấu hình cũ. |
| OQ-003 | Hai Nguyen | Có báo trước cho Centre Director khi HQ đặt, đổi ngày phát hành không? | Không thông báo. |

# 8. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRS này |
|---|---|
| Cấu hình phát hành (Release setup) | Ngày giờ phát hành đặt riêng cho các centre, lớp và kỳ. |
| Release calendar (Lịch phát hành) | Lịch các kỳ báo cáo của centre theo tháng, học kỳ hoặc nửa năm (BBA-117). |
| Ngày phát hành | Ngày giờ phụ huynh bắt đầu xem được báo cáo đã duyệt. |
| Scheduled / Released | Cấu hình chưa tới giờ phát hành / đã tới giờ phát hành. |
| Approved / Published | Báo cáo đã duyệt, chờ phát hành / đã công bố cho phụ huynh. |
