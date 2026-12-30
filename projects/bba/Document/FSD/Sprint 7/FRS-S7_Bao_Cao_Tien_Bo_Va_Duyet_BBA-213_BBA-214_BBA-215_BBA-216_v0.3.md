**[FRS] Báo cáo tiến bộ và duyệt của Centre Director (BBA-213, BBA-214, BBA-215, BBA-216)**

Dự án: Busy Bees Asia CRM / SMS     Module: Learning › Progress reports

==Tính năng: Tạo báo cáo của lớp theo kỳ, chọn giáo viên chấm, chấm mục tiêu, viết tổng kết, nộp cho Centre Director, duyệt, trả lại để sửa==

Mã tài liệu: FRS-S7_BBA-213_BBA-214_BBA-215_BBA-216

==Phiên bản: 0.3     Trạng thái: Chờ xác nhận     Ngày: 30/12/2026==

Người soạn: Business Analysis     Người duyệt: Hai Nguyen     Xác nhận: BBA

# 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 23/12/2026 | Business Analysis | Tạo tài liệu cho BBA-213, BBA-214, BBA-215, BBA-216. | Chờ xác nhận |
| 0.2 | 30/12/2026 | Business Analysis | Viết lại theo prototype và góp ý của BA tới 30/12: báo cáo tạo theo lớp và kỳ; nhiều giáo viên, phân công theo lĩnh vực; mỗi báo cáo của trẻ theo một ngôn ngữ; chấm, nộp, duyệt hàng loạt; sáu trạng thái mới; ngày phát hành là ngày cuối kỳ. Bỏ: Skip kèm lý do; trạng thái Part-way, Ready to send, Scheduled; báo cáo các kỳ trước trong báo cáo của trẻ; hai tổng kết Anh, Trung trong một báo cáo; OQ-003. | Chờ xác nhận |
| ==0.3== | ==30/12/2026== | ==Business Analysis== | ==Cập nhật theo prototype chiều 30/12: duyệt, trả lại nằm trong menu ⋯ của từng trẻ và của lớp; Centre Director lưu phần sửa mà chưa cần duyệt; mức điểm bắt buộc có Remarks; thêm Child status; ngày phát hành riêng theo tài liệu nội bộ Phát hành báo cáo; thêm chữ ký của người nộp; thêm OQ-008, OQ-009, OQ-010; giáo viên của lớp xem được báo cáo các kỳ trước của trẻ (BR-LRN-027 của SRS Learning); giáo viên thêm vào để chấm phụ, không phân công theo lĩnh vực. Bỏ: tab Report approvals, Approve all, phân công theo lĩnh vực, xóa báo cáo của lớp, chọn và đổi ngôn ngữ của báo cáo, OQ-005.== | ==Chờ xác nhận== |

# 2. Mục tiêu và bối cảnh

==Mỗi kỳ báo cáo, giáo viên chủ nhiệm hoặc HQ Admin tạo báo cáo cho lớp. Các giáo viên được chọn cùng chấm mục tiêu của từng trẻ theo checklist và thang điểm của centre, viết tổng kết rồi nộp cho Centre Director. Centre Director duyệt hoặc trả lại kèm nhận xét. Báo cáo đã duyệt tới phụ huynh vào ngày phát hành; mặc định là ngày cuối của kỳ.==

# 3. Phạm vi

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| **BBA-213:** ==danh sách báo cáo, tạo báo cáo của lớp, chọn giáo viên chấm, chấm từng trẻ và chấm hàng loạt, nhận xét, tổng kết, lưu nháp, lịch sử.==<br>**BBA-214:** ==nộp từng báo cáo và nộp hàng loạt.==<br>**BBA-215:** ==sửa, duyệt từng báo cáo và duyệt hàng loạt trong báo cáo của lớp, công bố theo ngày phát hành.==<br>**BBA-216:** ==trả lại kèm nhận xét, sửa và nộp lại.== | ==Checklist, thang điểm, lịch phát hành (BBA-114, BBA-115, BBA-117).==<br>==Đặt ngày phát hành riêng cho centre, lớp (tài liệu nội bộ Phát hành báo cáo).==<br>==Khai báo năm học và học kỳ.==<br>==Chấm báo cáo trên Teacher App, duyệt trên CD App.==<br>==Nhắc giáo viên chưa nộp; tạo PDF; màn hình xem của phụ huynh.==<br>==Thu hồi báo cáo đã công bố; xuất dữ liệu thô; portfolio.== |

# 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| Giáo viên chủ nhiệm (Homeroom teacher) | Báo cáo của lớp mình và báo cáo mình được chọn. | ==Tạo báo cáo; thêm, bỏ giáo viên chấm; chấm, nhận xét, viết tổng kết; nộp báo cáo; xem báo cáo các kỳ trước của trẻ trong lớp mình.== |
| Giáo viên khác của báo cáo (Teacher) | Báo cáo của lớp mình và báo cáo mình được chọn. | ==Chấm phụ: chấm, nhận xét, viết tổng kết cho mọi trẻ của báo cáo; lưu nháp; xem báo cáo các kỳ trước của trẻ trong lớp mình.== |
| Centre Director | Báo cáo của centre mình. | Xem, sửa, duyệt, trả lại báo cáo đã nộp. |
| HQ Admin | Mọi báo cáo. | Mọi quyền của giáo viên chủ nhiệm, chấm mọi lĩnh vực; không duyệt, không trả lại. |
| HQ Curriculum | Mọi báo cáo. | Chỉ xem. |
| Hệ thống | Mọi báo cáo. | Lấy kỳ, checklist, thang điểm; cập nhật trạng thái; công bố vào ngày phát hành; gửi thông báo; ghi lịch sử. |

# 5. Tổng quan và phân rã tính năng

| **Module** | **Tính năng** | **Mô tả** | **User Story** |
|---|---|---|---|
| **Progress reports** | Tạo và quản lý báo cáo của lớp | ==Danh sách, tạo, chọn giáo viên chấm, lịch sử.== | US-001 |
| Progress reports | Chấm mục tiêu và viết tổng kết | ==Chấm từng trẻ, chấm hàng loạt, tổng kết, lưu nháp.== | US-002 |
| Progress reports | Nộp cho Centre Director | Kiểm tra đủ nội dung, nộp từng báo cáo hoặc hàng loạt. | US-003 |
| Progress reports | ==Duyệt và công bố== | ==Sửa, duyệt từng báo cáo hoặc hàng loạt, công bố.== | US-004 |
| Progress reports | Trả lại và nộp lại | Trả lại kèm nhận xét; giáo viên sửa và nộp lại. | US-005 |

# 6. Yêu cầu chức năng theo User Story

## 6.1 BBA-213: US-001 - Tạo và quản lý báo cáo của lớp

### User Story

==Là giáo viên chủ nhiệm, tôi muốn tạo báo cáo cho lớp trong mỗi kỳ và thêm giáo viên cùng chấm khi lớp đông, để mọi trẻ của lớp có báo cáo đúng kỳ.==

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-001 | Xem danh sách báo cáo của các lớp; tìm kiếm, lọc danh sách. |
| FR-002 | Tạo báo cáo cho một lớp trong một kỳ báo cáo. |
| FR-003 | Mở báo cáo của lớp để xem danh sách trẻ, trạng thái, tiến độ và lịch sử. |
| FR-004 | ==Thêm, bỏ giáo viên chấm của báo cáo.== |
| FR-005 | ==Xem báo cáo các kỳ trước của một trẻ.== |

### Functional Flow - Main

1\. Người dùng mở Learning › Progress reports. Hệ thống hiển thị danh sách báo cáo trong phạm vi xem (FR-001, BR-001, BR-002).
2\. Giáo viên chủ nhiệm hoặc HQ Admin chọn Create report, chọn brand, centre, lớp, năm học, kỳ báo cáo và giáo viên (FR-002, BR-003, BR-004).
3\. Hệ thống hiển thị checklist và thang điểm sẽ dùng cho lớp (BR-005).
4\. ==Người dùng chọn Save. Hệ thống tạo báo cáo; mỗi trẻ đủ điều kiện có một báo cáo Not started (FR-002, BR-006, BR-008, BR-009).==
5\. Người dùng mở báo cáo của lớp. Hệ thống hiển thị danh sách trẻ (FR-003, BR-006, BR-008).

### Functional Flow - Alternative

1\. ==Giáo viên chủ nhiệm hoặc HQ Admin chọn Assign teachers, thêm hoặc bỏ giáo viên chấm của báo cáo (FR-004, BR-004, BR-007).==
2\. Người dùng mở tab History của báo cáo (FR-003, BR-010).
3\. ==Giáo viên chọn Past reports ở menu ⋯ của trẻ. Hệ thống hiển thị báo cáo các kỳ trước của trẻ, chỉ xem (FR-005, BR-011).==

### Functional Flow - Exceptions

1\. Thiếu trường bắt buộc. Hệ thống không lưu và báo lỗi tại trường (VAL-001).
2\. Lớp thiếu checklist hoặc thang điểm. Hệ thống không tạo báo cáo và nêu phần thiếu (VAL-002).
3\. Năm học chưa có lịch phát hành hoặc không còn kỳ nào chọn được. Hệ thống nêu lý do ở ô chọn kỳ (VAL-003).
4\. Kỳ vừa có báo cáo hoặc vừa Released trong lúc form đang mở. Hệ thống không lưu và báo lỗi (VAL-004).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-001 | ==Phạm vi xem và quyền theo mục 4. Giáo viên thấy báo cáo của lớp mình và báo cáo mình được chọn, và báo cáo các kỳ trước của trẻ theo BR-011; Centre Director thấy báo cáo của centre mình; HQ Admin, HQ Curriculum thấy mọi báo cáo. Chỉ giáo viên chủ nhiệm và HQ Admin tạo báo cáo và thêm, bỏ giáo viên chấm.== |
| BR-002 | ==Mỗi dòng của danh sách là báo cáo của một lớp trong một kỳ. Mỗi tháng, học kỳ hoặc nửa năm là một báo cáo riêng, không gộp. Danh sách mặc định xếp báo cáo tạo sau lên trước; với Centre Director, lớp có báo cáo Submitted xếp trước. Phân trang 20 / 50 / 100 dòng.== |
| BR-003 | Kỳ báo cáo lấy từ lịch phát hành (Release calendar, BBA-117) của centre trong năm học đã chọn: theo tháng, theo học kỳ hoặc theo nửa năm. Chỉ chọn được kỳ đang Held và lớp chưa có báo cáo; kỳ đã có báo cáo hiển thị mờ kèm “Đã có báo cáo”; kỳ Released không hiển thị. Ví dụ: Odyssey Orchard phát hành theo tháng thì ô chọn có các tháng, không có học kỳ. |
| BR-004 | Mỗi báo cáo có ít nhất một giáo viên. Hệ thống chọn sẵn các giáo viên của lớp; người dùng thêm giáo viên khác của centre hoặc bỏ bớt. |
| BR-005 | Lớp phải có checklist và thang điểm thì mới tạo được báo cáo. Checklist là phiên bản đã công bố mới nhất theo brand, level, năm học, có gán cho centre và có hiệu lực không muộn hơn ngày cuối kỳ (BBA-114). Thang điểm là thang của centre; centre không có thang riêng thì dùng thang chung của brand (BBA-115). |
| BR-006 | ==Chỉ trẻ đã học ở centre đủ 3 tháng tính tới ngày đầu kỳ mới có báo cáo. Trẻ chưa đủ không hiển thị trong danh sách trẻ và không tính vào các con số. Số tháng là một cài đặt, mặc định 3. Cách tính đang chờ chốt ở OQ-008.== |
| BR-007 | ==Lớp đông trẻ thì thêm giáo viên vào báo cáo để chấm phụ. Chỉ cần chọn danh sách giáo viên chấm, không cài đặt từng lĩnh vực cho từng giáo viên. Mọi giáo viên của báo cáo chấm được mọi trẻ, mọi lĩnh vực và mọi ngôn ngữ; các giáo viên tự chia việc với nhau. Bỏ một giáo viên khỏi báo cáo thì phần người đó đã chấm được giữ nguyên.== |
| BR-008 | Báo cáo của mỗi trẻ có một trong sáu trạng thái:<br>+ **Not started:** chưa có nội dung.<br>+ **Draft:** đã có nội dung, chưa nộp.<br>+ **Submitted:** đã nộp, chờ Centre Director duyệt.<br>+ **Returned:** bị trả lại để sửa.<br>+ **Approved:** đã duyệt, chờ ngày phát hành.<br>+ **Published:** phụ huynh đã xem được. |
| BR-009 | ==Báo cáo của lớp đã tạo thì không xóa được, kể cả khi chưa có nội dung.== |
| BR-010 | ==Lịch sử của báo cáo gồm các lần tạo, thêm hoặc bỏ giáo viên, lưu nháp, chấm hàng loạt, nộp, nộp lại, sửa khi duyệt, trả lại, duyệt, công bố. Dòng mới nhất hiển thị trước.== |
| BR-011 | ==Giáo viên hiện tại của lớp, gồm cả giáo viên mới nhận lớp, xem được mọi báo cáo các kỳ trước của trẻ trong lớp, kể cả báo cáo do giáo viên khác viết hoặc ở lớp cũ của trẻ. Báo cáo các kỳ trước mở từ Past reports chỉ xem, không sửa.== |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | Thiếu trường bắt buộc của form Create report, hoặc Assign teachers không còn giáo viên nào. | Không lưu. Hiển thị dưới trường: “Trường này là bắt buộc.” |
| VAL-002 | Lớp không có checklist hoặc thang điểm theo BR-005. | Không tạo báo cáo. Hiển thị: “Chưa có bảng kiểm đã phát hành và có hiệu lực đúng phạm vi.”, “Chưa có thang đánh giá cho cơ sở hoặc thương hiệu này.” hoặc “Thiếu cả bảng kiểm có hiệu lực và thang đánh giá phù hợp.” |
| VAL-003 | Năm học chưa có lịch phát hành, hoặc không còn kỳ nào chọn được. | Hiển thị trong ô Term / Month: “Năm học này chưa có lịch phát hành” hoặc “Không có kỳ nào tạo được báo cáo”. |
| VAL-004 | Khi Save, kỳ đã có báo cáo của lớp hoặc đã chuyển sang Released. | Không lưu. Hiển thị dưới Term / Month: “Lớp này đã có báo cáo cho kỳ này.” hoặc “Kỳ này đã phát hành. Báo cáo chỉ được xem.” |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-213: UI-US-001-01 - Progress reports | ==Learning › Progress reports, tab All reports: https://prototypeweb-six.vercel.app/index.html?sprint=7&tab=reports7== |
| BBA-213: UI-US-001-02 - Create report | Nút Create report ở màn danh sách |
| BBA-213: UI-US-001-03 - Class report | Chọn tên lớp, hoặc ⋯ › View; tab Child list, History |
| BBA-213: UI-US-001-04 - Assign teachers | ⋯ › Assign teachers ở trang báo cáo của lớp |
| ==BBA-213: UI-US-001-05 - Past reports== | ==⋯ của trẻ › Past reports ở trang báo cáo của lớp== |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| **Màn Progress reports** |  |  |  |  |  |
| Tìm kiếm | Ô tìm kiếm | — | Trống | FR-001 | Tìm theo brand, centre, lớp, giáo viên. |
| Bộ lọc Brand / Centre / Class / Teacher / Academic year | Chọn | — | All | FR-001 | Các bộ lọc áp dụng đồng thời. Chọn Brand thì danh sách Centre chỉ còn centre của brand đó; chọn Centre thì Class và Teacher chỉ còn của centre đó. |
| Bảng báo cáo | Bảng | — | Theo BR-002 | BR-002; BR-006; BR-008 | Cột: Centre (kèm brand), Class (kèm level), Teacher, Term / Month, Children, Not started, Draft, Submitted, Returned, Approved, Published, Created by, Created on, Actions. Children là số trẻ có báo cáo; sáu cột trạng thái là số báo cáo ở từng trạng thái. |
| Actions | Menu | — | — | BR-001; BR-009 | ==View. Không có Delete.== |
| Create report | Nút | — | Hiện với giáo viên chủ nhiệm, HQ Admin | BR-001 | Mở form tạo báo cáo. |
| **Form Create report** |  |  |  |  |  |
| Brand / Centre / Class | Chọn | Có | Trống | BR-001; VAL-001 | Mỗi lựa chọn lọc danh sách kế tiếp. Giáo viên chủ nhiệm chỉ thấy lớp của mình. |
| Academic year | Chọn | Có | Năm hiện tại | VAL-001 | Các năm học của centre. |
| Term / Month | Chọn | Có | Kỳ gần nhất đã bắt đầu và còn chọn được | BR-003; VAL-001; VAL-003; VAL-004 | Tên kỳ kèm ngày đầu, ngày cuối. |
| Teachers | Chọn nhiều, có tìm kiếm | Có | Giáo viên của lớp | BR-004; VAL-001 | Chọn trong giáo viên của centre; bỏ được từng người. |
| Checklist, Rating scale | Text | — | Hiện khi đã chọn kỳ | BR-005; VAL-002 | Tên và phiên bản checklist theo từng ngôn ngữ, tên thang điểm; hoặc phần còn thiếu. |
| Cancel / Save | Nút | — | — | FR-002 | Cancel đóng form, không lưu; Save tạo báo cáo. |
| **Màn Class report** |  |  |  |  |  |
| Tiêu đề | Text | — | — | FR-003 | ==Tên lớp và kỳ; centre, level, loại kỳ, ngày đầu và ngày cuối kỳ; ngày phát hành theo BR-023 (kèm giờ khi có đặt riêng), hoặc nhãn Released.== |
| Số báo cáo theo trạng thái | Text | — | — | BR-006; BR-008 | Sáu số, mỗi số là số trẻ ở một trạng thái. |
| Bảng Child list | Bảng | — | Tên trẻ A–Z | FR-003; BR-006 | ==Cột: ô chọn, Child, Child status, Report language (kèm tên checklist), Objectives (đã chấm / tổng), Status, Last edited by, Actions. Child status là trạng thái của trẻ trong lớp (BBA-67), chỉ hiển thị. Dưới Status: Submitted có ngày nộp và tên Centre Director, riêng Centre Director thấy tên người nộp; Returned có nhận xét; Approved có ngày phụ huynh xem được. Tìm theo tên trẻ; lọc theo Report language, Status.== |
| ⋯ của lớp | Menu | — | Hiện với người có thao tác | BR-001 | ==Mark whole class theo từng ngôn ngữ, Submit whole class, Assign teachers; Centre Director chỉ có Approve whole class. Khi đã chọn trẻ, các lệnh đổi thành “selected” kèm số trẻ.== |
| ==⋯ của từng trẻ== | ==Menu== | — | ==Theo quyền và trạng thái== | ==BR-011; BR-014; BR-019; BR-022== | ==Giáo viên, HQ Admin: View; Mark report khi chấm được; Submit report khi đủ nội dung. Giáo viên có thêm Past reports. Centre Director với báo cáo Submitted: Edit, Approve, Send back; báo cáo khác: View.== |
| ==Past reports== | ==Danh sách== | — | ==Mới nhất trước== | ==FR-005; BR-011== | ==Mỗi dòng là một kỳ: Term / Month, Class, Report language, Status, Last edited by. Chọn một dòng để mở báo cáo, chỉ xem. Trẻ chưa có báo cáo kỳ trước thì danh sách trống.== |
| History | Bảng | — | Mới nhất trước | BR-010 | Cột: When, Child, Action, Details, By. Tìm kiếm; lọc theo Action. |
| **Form Assign teachers** |  |  |  |  |  |
| Teachers | Chọn nhiều, có tìm kiếm | Có | ==Giáo viên của báo cáo== | ==BR-004; BR-007; VAL-001== | ==Thêm hoặc bỏ giáo viên của centre.== |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-001 | ==Lưu báo cáo của lớp: lớp, năm học, kỳ báo cáo, các giáo viên chấm, người tạo, ngày tạo. Ghi lịch sử theo BR-010: người thực hiện, thời điểm, giá trị cũ, giá trị mới.== |
| DATA-002 | Đọc lịch phát hành (BBA-117), checklist (BBA-114), thang điểm (BBA-115), năm học và học kỳ, danh sách trẻ và giáo viên của lớp, ngày trẻ vào centre. |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-001 | Lớp Explorers ở Odyssey Orchard có báo cáo tháng 11/2026 và tháng 12/2026. | HQ Admin mở Progress reports và tìm “Explorers”. | Có hai dòng riêng, mỗi dòng một tháng; dòng tạo sau ở trên; mỗi dòng có số báo cáo theo từng trạng thái. | FR-001; BR-002 |
| AC-002 | Priya là giáo viên chủ nhiệm lớp Sunbeams; Mei là giáo viên khác của Sunbeams. | Priya, Mei, HQ Curriculum và Centre Director lần lượt mở Progress reports. | Priya có Create report; ba người còn lại không có. Priya và Mei không thấy báo cáo của lớp mình không dạy và không được chọn; Centre Director chỉ thấy báo cáo của centre mình. | FR-001; BR-001 |
| AC-003 | Small Wonder Tampines phát hành theo học kỳ, năm 2027; Term 1 từ 04/01/2027 tới 12/03/2027, đang Held; Sunbeams chưa có báo cáo Term 1. | Priya tạo báo cáo cho Sunbeams, năm 2027, Term 1, giữ hai giáo viên được chọn sẵn và Save. | Danh sách có một dòng Sunbeams, Term 1 · 2027, Teacher là Priya, Mei; mọi báo cáo của trẻ là Not started; lịch sử có dòng tạo. | FR-002; BR-003; BR-004; BR-008; DATA-001 |
| AC-004 | Odyssey Orchard phát hành theo tháng; tháng 01/2027 đã có báo cáo của Explorers, tháng 12/2026 là Released. | HQ Admin mở Create report, chọn Explorers, năm 2027 rồi năm 2026. | Năm 2027: ô Term / Month có các tháng, không có học kỳ; tháng 1 hiển thị mờ kèm “Đã có báo cáo”. Năm 2026: không có tháng 12. | BR-003 |
| AC-005 | Lớp Stars có checklist N2, centre không có thang điểm riêng, brand có thang chung. | HQ Admin chọn Stars và một kỳ ở form Create report. | Form hiển thị tên, phiên bản checklist và tên thang điểm chung của brand; Save tạo được báo cáo. | BR-005; DATA-002 |
| AC-006 | Kỳ bắt đầu 04/01/2027. Ryan vào centre 01/10/2026, Toby vào centre 02/11/2026, cùng lớp Daisies. | Giáo viên chủ nhiệm mở báo cáo của Daisies. | Danh sách trẻ có Ryan, không có Toby; Toby không được tính ở cột Children và ở các con số. | FR-003; BR-006 |
| AC-007 | ==Báo cáo của Sunbeams có Priya; lớp có 20 trẻ. Mei là giáo viên cùng centre.== | ==Priya mở Assign teachers, thêm Mei và Save.== | ==Teacher của báo cáo là Priya, Mei; Mei thấy báo cáo của Sunbeams và chấm được mọi trẻ; lịch sử có người thêm, thời điểm.== | ==FR-004; BR-004; BR-007; DATA-001== |
| AC-008 | ==Báo cáo của Sunbeams có Priya và Mei; Mei đã chấm 3 trẻ.== | ==Priya mở Assign teachers, bỏ Mei và Save.== | ==Teacher của báo cáo còn Priya; điểm của 3 trẻ Mei đã chấm giữ nguyên.== | ==FR-004; BR-007== |
| AC-009 | ==Báo cáo của Acorns có 5 trẻ, đều Not started.== | ==Giáo viên chủ nhiệm và HQ Admin mở menu ⋯ của báo cáo.== | ==Menu chỉ có View, không có Delete.== | BR-009 |
| AC-010 | Báo cáo của Honeycombs đã được tạo, lưu nháp, nộp và trả lại. | Giáo viên chủ nhiệm mở tab History. | Có đủ các dòng, lần trả lại ở trên cùng; mỗi dòng có thời điểm, trẻ, người thực hiện. | FR-003; BR-010 |
| AC-011 | ==Kỳ trước Ethan học lớp Sunbeams, báo cáo do Priya viết. Kỳ này Ethan chuyển sang Honeycombs; Chloe là giáo viên mới của Honeycombs và không dạy Sunbeams.== | ==Chloe mở báo cáo của Honeycombs, chọn Past reports ở menu ⋯ của Ethan và mở báo cáo kỳ trước.== | ==Danh sách có báo cáo kỳ trước ở Sunbeams; Chloe xem được nội dung, không có Edit. Chloe vẫn không thấy báo cáo của các trẻ khác ở Sunbeams.== | ==FR-005; BR-001; BR-011== |
| AC-012 | Form Create report đang mở; ở lần khác, form Assign teachers đang mở. | Người dùng để trống mọi trường và Save; ở lần khác, bỏ hết giáo viên và Save. | Không lưu; “Trường này là bắt buộc.” hiển thị dưới từng trường trống. | VAL-001 |
| AC-013 | Lớp K2 có thang điểm nhưng chưa có checklist công bố cho năm học. | HQ Admin chọn lớp, kỳ và Save. | Không tạo báo cáo; hiển thị “Chưa có bảng kiểm đã phát hành và có hiệu lực đúng phạm vi.” | BR-005; VAL-002 |
| AC-014 | Centre có lịch phát hành cho năm 2026, chưa có cho năm 2027; mọi kỳ còn Held của 2026 đã có báo cáo của lớp. | HQ Admin chọn lớp, năm 2027 rồi năm 2026. | Term / Month lần lượt hiển thị “Năm học này chưa có lịch phát hành” và “Không có kỳ nào tạo được báo cáo”. | VAL-003 |
| AC-015 | Priya đang mở form Create report cho Sunbeams, Term 1; HQ Admin vừa tạo báo cáo cho cùng lớp và kỳ. | Priya chọn Save. | Không lưu; hiển thị “Lớp này đã có báo cáo cho kỳ này.” | VAL-004 |

## 6.2 BBA-213: US-002 - Chấm mục tiêu và viết tổng kết

### User Story

Là giáo viên của báo cáo, tôi muốn chấm từng trẻ hoặc cả lớp trong nhiều lần, để hoàn thành báo cáo mà không mất nội dung đã làm.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-006 | ==Chấm từng mục tiêu theo Rating scale và ghi Remarks. Remarks chỉ bắt buộc khi Rating scale đặt mức điểm đó là bắt buộc nhập Remarks.== |
| FR-007 | Viết nhận xét theo lĩnh vực và tổng kết. |
| FR-008 | ==Tự hiển thị báo cáo theo ngôn ngữ tương ứng của từng trẻ.== |
| FR-009 | Chấm hàng loạt cho cả lớp hoặc các trẻ đã chọn. |
| FR-010 | Lưu nháp và làm tiếp sau. |

### Functional Flow - Main

1\. ==Giáo viên mở báo cáo của một trẻ. Hệ thống tự hiển thị checklist theo ngôn ngữ tương ứng của trẻ và thang điểm; giáo viên chọn Edit để chấm (FR-008, BR-012, BR-013, BR-014).==
2\. Giáo viên chọn mức điểm cho từng mục tiêu, ghi Remarks khi cần (FR-006, BR-013, BR-014).
3\. Giáo viên viết nhận xét theo lĩnh vực và tổng kết (FR-007, BR-015).
4\. Giáo viên chọn Save draft. Hệ thống lưu; báo cáo Not started chuyển sang Draft (FR-010, BR-008).

### Functional Flow - Alternative

1\. Giáo viên chọn Mark whole class, hoặc chọn các trẻ rồi chọn Mark selected, chọn mức điểm chung, viết tổng kết chung và lưu (FR-009, BR-016).
2\. Kỳ đã Released. Hệ thống chỉ cho sửa báo cáo Returned; các báo cáo khác của giáo viên chỉ xem (BR-017).

### Functional Flow - Exceptions

1\. Lưu nhưng không có thay đổi. Hệ thống không lưu và hiển thị thông báo (VAL-005).
2\. Chấm hàng loạt chỉ điền chỗ trống nhưng các trẻ đã có đủ nội dung. Hệ thống không lưu và báo lỗi (VAL-006).
3\. Không có báo cáo nào chấm được. Hệ thống nêu lý do (VAL-007).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-012 | ==Báo cáo của mỗi trẻ theo ngôn ngữ tương ứng của trẻ và tự hiển thị checklist của ngôn ngữ đó. Giáo viên không chọn và không đổi ngôn ngữ trong báo cáo. Checklist mỗi ngôn ngữ là bộ mục tiêu riêng, không phải bản dịch. Nơi lấy ngôn ngữ của trẻ đang chờ chốt ở OQ-009.== |
| BR-013 | ==Mức điểm chỉ gồm các mức của thang điểm. Mục tiêu chưa chọn mức là chưa chấm. Remarks chỉ bắt buộc khi Rating scale (BBA-115) đặt mức điểm đó là bắt buộc nhập Remarks; các mức khác nhập hay không tùy giáo viên. Thiếu Remarks bắt buộc thì vẫn lưu nháp được, không nộp và không duyệt được. Báo cáo đã có nội dung giữ phiên bản checklist và thang điểm lúc bắt đầu chấm.== |
| BR-014 | ==Giáo viên của báo cáo và HQ Admin chấm, nhận xét, viết tổng kết được ở mọi phần của báo cáo chưa nộp hoặc bị trả lại. Giáo viên của lớp không được chọn vào báo cáo thì chỉ xem. Hai người cùng sửa một báo cáo thì mỗi lần lưu chỉ ghi phần người đó đã đổi, giữ phần người kia đã lưu.== |
| BR-015 | ==Mỗi báo cáo có một tổng kết, viết theo ngôn ngữ của báo cáo. Ô nhập không giới hạn ký tự và hiển thị số ký tự đã nhập. Nhận xét theo lĩnh vực không bắt buộc.== |
| BR-016 | ==Chấm hàng loạt làm theo từng ngôn ngữ, áp cho các báo cáo Not started, Draft, Returned. Mỗi mục tiêu chọn một mức chung hoặc giữ No change; tổng kết chung không bắt buộc. Mặc định chỉ điền chỗ còn trống; bỏ tùy chọn này thì thay cả phần đã có. Chấm lại hàng loạt được nhiều lần. Form nêu các mức điểm cần Remarks. Viết riêng, gồm cả Remarks, thì mở báo cáo của từng trẻ.== |
| BR-017 | Kỳ Released thì không tạo, không chấm báo cáo mới của kỳ; chỉ xử lý tiếp báo cáo Submitted hoặc Returned. Các báo cáo khác chỉ xem. |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-005 | Lưu nháp, chấm hàng loạt hoặc Assign teachers mà không có giá trị nào thay đổi. | Không lưu, không ghi lịch sử. Hiển thị: “Không có thay đổi để lưu.” |
| VAL-006 | Chấm hàng loạt đang bật chỉ điền chỗ trống, mọi trẻ đã có mức điểm và tổng kết đang nhập. | Không lưu. Hiển thị: “Các trẻ này đã có mức điểm hoặc tổng kết. Bỏ tích “Chỉ điền chỗ còn trống” để thay.” |
| VAL-007 | Chọn chấm hàng loạt khi không có báo cáo nào ở trạng thái chấm được. | Không mở form chấm. Hiển thị: “Hiện không có báo cáo nào chấm được. Báo cáo chờ duyệt, đã duyệt hoặc đã xuất bản chỉ xem. Báo cáo bị trả về thì chấm lại được.” |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-213: UI-US-002-01 - Mark report | Chọn tên trẻ › Edit, hoặc ⋯ › Mark report |
| BBA-213: UI-US-002-02 - Mark the class | ⋯ của lớp › Mark whole class, Mark selected |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| **Báo cáo của trẻ** |  |  |  |  |  |
| Thông tin báo cáo | Text | — | Chỉ đọc | BR-012 | Tên trẻ và kỳ, trạng thái, Class, Teacher, Term / Month, Checklist template, Rating scale. |
| Report language | ==Text== | — | ==Theo ngôn ngữ của trẻ== | FR-008; BR-012 | ==Chỉ hiển thị, không chọn được.== |
| Bảng mục tiêu | Bảng | — | Mỗi lĩnh vực một bảng | FR-006; BR-014 | ==Cột: Sub-domain, Objective, Rating, Remarks.== |
| Rating | Chọn | Có khi nộp | Chưa chọn | BR-013 | Các mức của thang điểm. |
| Remarks | Văn bản | ==Có khi Rating scale đặt bắt buộc== | Trống | ==BR-013; VAL-008== | ==Ghi chú của giáo viên cho mục tiêu. Chọn mức điểm được đặt bắt buộc nhập Remarks thì ô hiển thị “Bắt buộc ghi chú”.== |
| Domain comment | Văn bản nhiều dòng | Không | Trống | FR-007; BR-014 | Nhận xét theo lĩnh vực. |
| Summary | Văn bản nhiều dòng | Có khi nộp | Trống | FR-007; BR-015 | Tên ô kèm ngôn ngữ, ví dụ Summary (English); có số ký tự; ô tự giãn theo nội dung. |
| Edit | Nút | — | Hiện khi có quyền và báo cáo chấm được | BR-014; BR-017 | Chuyển từ xem sang sửa. |
| Save draft | Nút | — | — | FR-010; VAL-005 | Lưu nội dung đã nhập. |
| **Form Mark the class** |  |  |  |  |  |
| Thông tin chung | Text | — | Chỉ đọc | BR-016 | Class, Term / Month, Rating scale, số trẻ và tên trẻ được chấm. |
| Chỉ điền chỗ còn trống | Checkbox | — | Bật khi còn trẻ chưa đủ nội dung | BR-016; VAL-006 | Bỏ chọn thì thay cả phần đã có. |
| Rating for the class | Chọn | Không | No change, hoặc mức mà mọi trẻ đang có | BR-014; BR-016 | ==Bảng theo lĩnh vực: Sub-domain, Objective, Already rated (số trẻ đã chấm / tổng), Rating for the class.== |
| Summary for the class | Văn bản nhiều dòng | Không | Trống, hoặc tổng kết mà mọi trẻ đang có | BR-015; BR-016 | Hiển thị số trẻ đã có tổng kết. |
| Cancel / Save draft | Nút | — | — | FR-009 | Cancel không lưu; Save draft lưu cho các trẻ và cho biết số báo cáo đã lưu. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-003 | ==Lưu theo trẻ và kỳ báo cáo: ngôn ngữ, phiên bản checklist, thang điểm, mức điểm, Remarks, nhận xét theo lĩnh vực, tổng kết. Lưu trạng thái, người sửa cuối, thời điểm.== |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-016 | Báo cáo tiếng Anh của Ethan có 20 mục tiêu, Not started; thang điểm có Beginning, Developing, Proficient. | Giáo viên chủ nhiệm chọn Edit, chấm 5 mục tiêu, ghi Remarks cho một mục tiêu và Save draft. | Ô Rating chỉ có ba mức của thang; báo cáo là Draft, Objectives là 5 / 20; Last edited by là giáo viên chủ nhiệm. | FR-006; FR-010; BR-008; BR-013; DATA-003 |
| AC-017 | Báo cáo của Ethan bắt đầu chấm với checklist v3; HQ công bố v4 trong kỳ. | Giáo viên mở lại báo cáo của Ethan. | Báo cáo vẫn theo mục tiêu của v3. | BR-013 |
| AC-018 | ==Rating scale đặt Not taught yet là bắt buộc nhập Remarks; Developing không đặt.== | ==Giáo viên chọn Developing cho mục tiêu 3, Not taught yet cho mục tiêu 4, để trống Remarks ở cả hai và Save draft; sau đó chủ nhiệm nộp báo cáo.== | ==Chỉ ô Remarks của mục tiêu 4 hiển thị “Bắt buộc ghi chú”. Save draft lưu được. Nộp thì không thực hiện, hiển thị “Còn thiếu 1 ghi chú bắt buộc.”; chọn vào thì tới ô Remarks của mục tiêu 4.== | ==FR-006; BR-013; BR-018; VAL-008== |
| AC-019 | ==Báo cáo của Sunbeams có Priya là giáo viên chủ nhiệm và Mei chấm phụ. Kim là giáo viên của Sunbeams, không được chọn vào báo cáo.== | ==Priya, Mei, Kim và HQ Admin lần lượt mở báo cáo của Ethan.== | ==Priya, Mei và HQ Admin sửa được mọi lĩnh vực và tổng kết; Kim chỉ xem.== | ==BR-007; BR-014== |
| AC-020 | ==Priya và Mei cùng mở báo cáo của Ethan để sửa.== | ==Mei chấm Numeracy và Save draft; sau đó Priya chấm Literacy và Save draft.== | ==Báo cáo có cả điểm Numeracy của Mei và điểm Literacy của Priya; Last edited by là Priya.== | ==FR-006; FR-010; BR-014== |
| AC-021 | Giáo viên chủ nhiệm nhập tổng kết dài 4.000 ký tự, để trống nhận xét theo lĩnh vực. | Giáo viên chọn Save draft rồi mở lại báo cáo. | Tổng kết còn đủ; số ký tự hiển thị là 4.000. | FR-007; FR-010; BR-015 |
| AC-022 | ==Ngôn ngữ của Mia là tiếng Trung, của Noah là tiếng Anh. Lớp có checklist tiếng Anh và tiếng Trung.== | ==Giáo viên mở báo cáo của Mia và của Noah.== | ==Báo cáo của Mia tự hiển thị checklist tiếng Trung, Report language là Chinese; báo cáo của Noah tự hiển thị checklist tiếng Anh, Report language là English.== | ==FR-008; BR-012== |
| AC-023 | ==Báo cáo của Noah là Draft, Report language là English.== | ==Giáo viên chủ nhiệm và HQ Admin chọn Edit.== | ==Report language chỉ hiển thị, không có lựa chọn ngôn ngữ khác.== | ==BR-012; DATA-003== |
| AC-024 | Lớp có 4 báo cáo tiếng Anh chấm được: 3 trẻ đã có mức điểm ở mục tiêu 1, 1 trẻ chưa có. | Giáo viên chọn Mark whole class tiếng Anh, chọn Developing cho mục tiêu 1, giữ tùy chọn chỉ điền chỗ còn trống và lưu. | Chỉ trẻ chưa chấm nhận Developing; 3 trẻ kia giữ mức điểm cũ; các mục tiêu No change không đổi. | FR-009; BR-016 |
| AC-025 | Như AC-024. | Giáo viên chọn 2 trẻ, chọn Mark selected, chọn Proficient cho mục tiêu 1, bỏ tùy chọn chỉ điền chỗ còn trống, nhập tổng kết và lưu. | 2 trẻ có Proficient và cùng tổng kết; 2 trẻ còn lại không đổi; lịch sử của 2 trẻ có dòng chấm hàng loạt. | FR-009; BR-010; BR-016 |
| AC-026 | Kỳ Term 3 là Released; lớp có 1 báo cáo Draft, 1 báo cáo Returned, 1 báo cáo Published. | Giáo viên chủ nhiệm mở từng báo cáo. | Chỉ báo cáo Returned có Edit; hai báo cáo kia chỉ xem. | BR-017 |
| AC-027 | Báo cáo của Ethan đang mở để sửa. | Giáo viên chọn Save draft khi chưa sửa gì. | Không lưu; hiển thị “Không có thay đổi để lưu.”; lịch sử không có dòng mới. | VAL-005 |
| AC-028 | Mọi trẻ tiếng Anh của lớp đã có mức điểm ở mục tiêu 1. | Giáo viên chấm hàng loạt mục tiêu 1 với mức khác, giữ tùy chọn chỉ điền chỗ còn trống và lưu. | Không lưu; hiển thị thông báo ở VAL-006. | VAL-006 |
| AC-029 | Mọi báo cáo của lớp là Submitted hoặc Published. | Giáo viên chọn Mark whole class. | Không mở form chấm; hiển thị thông báo ở VAL-007. | VAL-007 |

## 6.3 BBA-214: US-003 - Nộp báo cáo cho Centre Director

### User Story

Là giáo viên chủ nhiệm, tôi muốn nộp từng báo cáo hoặc cả lớp cho Centre Director, để báo cáo được duyệt đúng kỳ.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-011 | ==Kiểm tra báo cáo đủ nội dung và có chữ ký trước khi nộp.== |
| FR-012 | Nộp báo cáo của một trẻ. |
| FR-013 | Nộp hàng loạt cho cả lớp hoặc các trẻ đã chọn. |

### Functional Flow - Main

1\. ==Giáo viên chủ nhiệm mở báo cáo của trẻ, ký tên ở ô Signature và chọn Submit report. Hệ thống kiểm tra đủ nội dung và chữ ký (FR-011, BR-018, BR-019).==
2\. Giáo viên chủ nhiệm xác nhận. Hệ thống chuyển báo cáo sang Submitted và thông báo cho Centre Director (FR-012, BR-020).

### Functional Flow - Alternative

1\. ==Giáo viên chủ nhiệm chọn Submit whole class, hoặc chọn các trẻ rồi chọn Submit selected. Hệ thống liệt kê báo cáo đủ và chưa đủ; giáo viên ký tên một lần rồi nộp các báo cáo đủ (FR-013, BR-021).==
2\. Giáo viên chủ nhiệm chọn Cancel ở hộp xác nhận. Báo cáo giữ nguyên trạng thái (FR-012, FR-013).

### Functional Flow - Exceptions

1\. ==Báo cáo còn thiếu nội dung hoặc chưa ký. Hệ thống không nộp và chỉ ra phần thiếu (VAL-008).==
2\. Nộp hàng loạt khi chưa báo cáo nào đủ. Hệ thống không nộp và nêu lý do (VAL-009).
3\. Báo cáo đã được người khác xử lý. Hệ thống không lưu và hiển thị trạng thái mới nhất (VAL-010).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-018 | ==Báo cáo đủ điều kiện nộp khi mọi mục tiêu có mức điểm, mọi Remarks bắt buộc theo Rating scale đã được nhập, có tổng kết và có chữ ký của người nộp. Người nộp ký bằng cách nhập họ tên đầy đủ vào ô Signature. Nhận xét theo lĩnh vực không bắt buộc. Lưu nháp không cần chữ ký.== |
| BR-019 | ==Chỉ giáo viên chủ nhiệm của lớp và HQ Admin nộp báo cáo, khi báo cáo đủ điều kiện theo BR-018. Lớp có nhiều giáo viên chủ nhiệm thì người nào cũng nộp được.== |
| BR-020 | Báo cáo Submitted chỉ xem đối với giáo viên và HQ Admin. Centre Director của centre nhận thông báo trong hệ thống. |
| BR-021 | ==Nộp hàng loạt chỉ nộp báo cáo đủ điều kiện ở trạng thái Draft, Returned. Người nộp ký một lần trong hộp Submit reports, chữ ký áp cho mọi báo cáo được nộp. Báo cáo chưa đủ giữ nguyên và hiển thị phần thiếu. Centre Director nhận một thông báo nêu lớp, kỳ và số báo cáo.== |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-008 | Nộp hoặc duyệt báo cáo còn thiếu nội dung theo BR-018. | ==Không thực hiện. Hiển thị: “Còn {n} mục tiêu chưa chấm.”, “Còn thiếu {n} ghi chú bắt buộc.”, “Thiếu tổng kết.”, “Ký tên trước khi nộp báo cáo.” theo phần thiếu; chọn vào thì tới đúng chỗ thiếu.== |
| VAL-009 | Nộp hàng loạt nhưng không có báo cáo nào đủ điều kiện. | Không nộp. Hiển thị: “Chưa có báo cáo nào đủ để nộp.” |
| VAL-010 | Báo cáo đã đổi trạng thái từ khi mở. | Không lưu. Hiển thị: “Báo cáo này đã được xử lý.” và trạng thái mới nhất. |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-214: UI-US-003-01 - Submit report | Nút Submit report trong báo cáo của trẻ; ⋯ › Submit report |
| BBA-214: UI-US-003-02 - Submit reports | ⋯ của lớp › Submit whole class, Submit selected |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| ==Signature== | ==Văn bản== | ==Có khi nộp== | ==Trống; hiện với người được nộp== | ==BR-018; VAL-008== | ==Ở cuối báo cáo, nhập họ tên đầy đủ để ký.== |
| Submit report | Nút + hộp xác nhận | — | Hiện với người được nộp theo BR-019 | FR-012; VAL-008 | Hộp xác nhận nêu tên trẻ, kỳ, tên Centre Director; nút Cancel, Submit. Nội dung vừa nhập được lưu cùng lúc nộp. |
| Phần còn thiếu | Danh sách liên kết | — | Hiện khi còn thiếu | VAL-008 | Chọn để tới đúng chỗ thiếu. |
| Hộp Submit reports | Bảng | — | — | FR-013; BR-021; VAL-009 | ==Nêu lớp, kỳ, Centre Director. Cột: Child, Report language, Status, Result. Result là Submitted hoặc phần còn thiếu. Có ô Signature, bắt buộc. Nút Submit kèm số báo cáo sẽ nộp.== |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-004 | ==Lưu mỗi lần nộp và nộp lại: người nộp, chữ ký, thời điểm, nội dung báo cáo lúc nộp.== |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-030 | Báo cáo của Ethan là Draft, đủ 20 / 20 mục tiêu và tổng kết, không có Remarks. | ==Giáo viên chủ nhiệm nhập họ tên ở Signature, chọn Submit report và xác nhận.== | ==Trạng thái là Submitted; báo cáo có chữ ký và thời điểm nộp; Centre Director nhận thông báo; giáo viên chỉ xem được báo cáo.== | FR-011; FR-012; BR-018; BR-020; DATA-004 |
| AC-031 | Sunbeams có Priya là giáo viên chủ nhiệm và Mei. | Priya và Mei mở báo cáo Draft của Ethan để sửa. | Priya có Submit report; Mei chỉ có Save draft. | BR-019 |
| AC-032 | Lớp có 5 báo cáo: 2 Draft đủ nội dung, 1 Returned đủ nội dung, 1 Draft thiếu 5 mục tiêu và tổng kết, 1 Not started. | ==Giáo viên chủ nhiệm chọn Submit whole class, ký tên một lần và xác nhận.== | ==Hộp xác nhận nêu 3 báo cáo sẽ nộp và phần thiếu của 2 báo cáo còn lại. 3 báo cáo thành Submitted và có cùng chữ ký, 2 báo cáo kia không đổi; Centre Director nhận một thông báo.== | FR-013; BR-021 |
| AC-033 | ==Báo cáo của Noah còn 2 mục tiêu chưa chấm, chưa có tổng kết, chưa ký.== | Giáo viên chủ nhiệm chọn Submit report. | ==Không nộp; hiển thị “Còn 2 mục tiêu chưa chấm.”, “Thiếu tổng kết.” và “Ký tên trước khi nộp báo cáo.”; chọn dòng đầu thì tới mục tiêu chưa chấm.== | FR-011; VAL-008 |
| AC-034 | Mọi báo cáo chấm được của lớp còn thiếu tổng kết. | Giáo viên chủ nhiệm chọn Submit whole class. | Không nộp; hiển thị “Chưa có báo cáo nào đủ để nộp.” | VAL-009 |
| AC-035 | Hai giáo viên chủ nhiệm cùng mở báo cáo của Ethan; một người đã nộp. | Người còn lại chọn Save draft. | Không lưu; hiển thị “Báo cáo này đã được xử lý.” và trạng thái Submitted. | VAL-010 |

## 6.4 BBA-215: US-004 - Duyệt và công bố báo cáo

### User Story

==Là Centre Director, tôi muốn xem và duyệt các báo cáo đã nộp ngay trong báo cáo của lớp, để phụ huynh nhận báo cáo đúng ngày phát hành.==

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-014 | ==Xem các báo cáo đã nộp trong báo cáo của lớp.== |
| FR-015 | ==Sửa nội dung báo cáo đã nộp và lưu mà chưa cần quyết định.== |
| FR-016 | Duyệt báo cáo của một trẻ. |
| FR-017 | ==Duyệt hàng loạt cho cả lớp hoặc các trẻ đã chọn.== |
| FR-018 | Công bố báo cáo đã duyệt cho phụ huynh theo ngày phát hành. |

### Functional Flow - Main

1\. ==Centre Director mở Progress reports; lớp có báo cáo Submitted ở trên. Centre Director mở báo cáo của lớp (FR-014, BR-002, BR-022).==
2\. ==Centre Director chọn Edit ở menu ⋯ của trẻ để xem nội dung, hoặc chọn Approve ngay, rồi xác nhận (FR-016, BR-022).==
3\. Hệ thống chuyển báo cáo sang Approved hoặc Published theo ngày phát hành (FR-018, BR-023).
4\. Tới ngày phát hành, hệ thống chuyển báo cáo Approved sang Published và thông báo cho phụ huynh (FR-018, BR-023, BR-025).

### Functional Flow - Alternative

1\. ==Centre Director sửa nội dung rồi chọn Save changes. Hệ thống lưu; báo cáo vẫn Submitted (FR-015, BR-024).==
2\. ==Centre Director sửa nội dung rồi chọn Approve. Hệ thống lưu phần đã sửa và duyệt (FR-015, FR-016, BR-024).==
3\. ==Centre Director chọn Approve whole class, hoặc chọn các trẻ rồi chọn Approve selected. Hệ thống duyệt các báo cáo đủ nội dung (FR-017, BR-026).==

### Functional Flow - Exceptions

1\. Nội dung bị thiếu sau khi sửa. Hệ thống không duyệt và chỉ ra phần thiếu (VAL-008).
2\. Báo cáo không còn Submitted. Hệ thống không lưu và hiển thị trạng thái mới nhất (VAL-010).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-022 | ==Chỉ Centre Director của centre duyệt và trả lại báo cáo, một cấp duyệt. Hai thao tác này nằm ở menu ⋯ của từng trẻ và trong báo cáo đang mở; không có màn hình duyệt riêng. Các vai trò khác chỉ xem báo cáo Submitted.== |
| BR-023 | ==Ngày phát hành mặc định là ngày cuối của kỳ báo cáo. Lớp có ngày phát hành riêng cho kỳ (tài liệu nội bộ Phát hành báo cáo) thì theo ngày giờ đó. Duyệt trước ngày phát hành thì báo cáo là Approved và tự thành Published khi tới ngày đó. Duyệt từ ngày phát hành trở đi thì báo cáo là Published ngay. Lớp không có ngày riêng mà HQ chuyển kỳ sang Released sớm hơn (BBA-117) thì báo cáo Approved của kỳ thành Published ngay. Ví dụ: kỳ tháng 1 từ 01/01 tới 31/01 có ngày phát hành 31/01; duyệt ngày 29/01 là Approved, duyệt ngày 31/01 là Published.== |
| BR-024 | ==Centre Director sửa được mọi phần của báo cáo Submitted. Save changes lưu phần sửa và giữ trạng thái Submitted; Approve, Send back cũng lưu phần vừa sửa. Báo cáo Approved, Published không sửa được. Hệ thống ghi người sửa cuối, gồm cả Centre Director.== |
| BR-025 | Phụ huynh chỉ thấy báo cáo Published và nhận thông báo trong ứng dụng khi báo cáo được công bố. Mức điểm được đặt không hiển thị cho phụ huynh ở thang điểm (BBA-115) thì không hiển thị. |
| BR-026 | ==Duyệt hàng loạt làm ở menu ⋯ của báo cáo lớp, cho cả lớp hoặc các trẻ đã chọn. Báo cáo thiếu nội dung không được duyệt và giữ trạng thái Submitted. Trạng thái sau khi duyệt của từng báo cáo theo BR-023.== |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| ==BBA-215: UI-US-004-01 - Edit, Approve== | ==⋯ của trẻ › Edit, Approve ở trang báo cáo của lớp== |
| ==BBA-215: UI-US-004-02 - Approve reports== | ==⋯ của lớp › Approve whole class, Approve selected== |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| **Báo cáo đang duyệt** |  |  |  |  |  |
| Nội dung báo cáo | Form | — | Nội dung đã nộp | ==FR-014; FR-015; BR-024== | ==Như báo cáo của trẻ ở US-002, thêm chữ ký của người nộp, Sent by, Last edited by, trạng thái Held hoặc Released của kỳ.== |
| Thông báo ngày phát hành | Text | — | Theo BR-023 | BR-023 | ==“Duyệt xong báo cáo được công bố ngay cho phụ huynh.” hoặc ngày, giờ phụ huynh xem được báo cáo.== |
| ==Save changes== | ==Nút== | — | — | ==FR-015; BR-024; VAL-005== | ==Lưu phần đã sửa, giữ trạng thái Submitted.== |
| Approve | Nút + hộp xác nhận | — | — | FR-016; VAL-008; VAL-010 | ==Hộp xác nhận nêu tên trẻ, kỳ, trạng thái sau khi duyệt; nút Cancel, Approve. Có ở menu ⋯ của trẻ và trong báo cáo đang mở.== |
| Send back | Nút | — | — | US-005 | ==Mở hộp nhập nhận xét. Có ở menu ⋯ của trẻ và trong báo cáo đang mở.== |
| **Hộp Approve reports** |  |  |  |  |  |
| Danh sách báo cáo | Bảng | — | — | FR-017; BR-026 | Cột: Child, Class, Term / Month, Result. Result là Approved, Published hoặc phần còn thiếu. Nút Approve kèm số báo cáo sẽ duyệt. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-005 | Lưu người duyệt, thời điểm duyệt, thời điểm công bố, nội dung Centre Director đã sửa (giá trị cũ, giá trị mới). |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-036 | ==Lớp Blossoms có 2 báo cáo Submitted; lớp Acorns tạo sau và không có báo cáo Submitted.== | ==Centre Director mở Progress reports, mở Blossoms và menu ⋯ của một báo cáo Submitted.== | ==Blossoms ở trên Acorns; menu có Edit, Approve, Send back; dưới trạng thái có người nộp và ngày nộp.== | ==FR-014; BR-002; BR-022== |
| AC-037 | Người dùng là giáo viên chủ nhiệm, HQ Admin hoặc HQ Curriculum. | ==Mở báo cáo của lớp và menu ⋯ của một báo cáo Submitted.== | ==Xem được báo cáo; không có Approve, Send back.== | BR-022 |
| AC-038 | Kỳ tháng 1 từ 01/01/2027 tới 31/01/2027; báo cáo của Orla là Submitted. | Centre Director duyệt ngày 29/01/2027. | Báo cáo là Approved, phụ huynh chưa thấy. Ngày 31/01/2027 báo cáo thành Published và phụ huynh nhận thông báo. | FR-016; FR-018; BR-023; BR-025; DATA-005 |
| AC-039 | Như AC-038. | Centre Director duyệt ngày 31/01/2027. | Báo cáo là Published ngay; phụ huynh nhận thông báo. | FR-018; BR-023 |
| AC-040 | Kỳ có 3 báo cáo Approved, 1 báo cáo Submitted, chưa tới ngày phát hành. | HQ chuyển kỳ sang Released. | 3 báo cáo thành Published; báo cáo Submitted không đổi và Centre Director vẫn duyệt được. | BR-017; BR-023 |
| AC-041 | Báo cáo của Ethan là Submitted. | Centre Director đổi mục tiêu 2 từ Beginning thành Developing rồi duyệt. | Báo cáo lưu Developing; Last edited by là Centre Director; lịch sử có giá trị cũ, giá trị mới; báo cáo không còn sửa được. | FR-015; BR-024; DATA-005 |
| AC-042 | ==Báo cáo của Mia là Submitted.== | ==Centre Director chọn Edit, sửa tổng kết và chọn Save changes.== | ==Tổng kết mới được lưu; báo cáo vẫn Submitted; Last edited by là Centre Director; lịch sử có dòng sửa.== | ==FR-015; BR-024== |
| AC-043 | ==Kỳ tháng 1 kết thúc 31/01/2027; lớp Explorers có ngày phát hành riêng 25/01/2027, 18:00; lớp Voyagers không có.== | ==Centre Director duyệt báo cáo của hai lớp ngày 26/01/2027.== | ==Báo cáo của Explorers là Published ngay; báo cáo của Voyagers là Approved, tới 31/01/2027 thành Published.== | ==FR-018; BR-023== |
| AC-044 | ==Lớp có 9 báo cáo Submitted, trong đó 1 báo cáo thiếu tổng kết.== | ==Centre Director chọn Approve whole class và xác nhận.== | Hộp xác nhận nêu 8 báo cáo sẽ duyệt và phần thiếu của 1 báo cáo; 8 báo cáo được duyệt, 1 báo cáo vẫn Submitted. | FR-017; BR-026 |
| AC-045 | Thang điểm có mức Not taught yet đặt không hiển thị cho phụ huynh; báo cáo Published của Ethan có một mục tiêu ở mức này. | Phụ huynh của Ethan xem báo cáo. | Mức Not taught yet không hiển thị. | BR-025 |
| AC-046 | Centre Director đang xem báo cáo của Noah và xóa nội dung tổng kết. | Centre Director chọn Approve. | Không duyệt; hiển thị “Thiếu tổng kết.” | VAL-008 |
| AC-047 | Centre Director mở báo cáo ở hai cửa sổ và đã trả lại ở cửa sổ thứ nhất. | Centre Director chọn Approve ở cửa sổ thứ hai. | Không lưu; hiển thị “Báo cáo này đã được xử lý.” và trạng thái Returned. | VAL-010 |

## 6.5 BBA-216: US-005 - Trả lại báo cáo và nộp lại

### User Story

Là Centre Director, tôi muốn trả lại báo cáo kèm nhận xét, để giáo viên sửa đúng chỗ và nộp lại.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-019 | Trả lại báo cáo kèm nhận xét. |
| FR-020 | Giáo viên xem nhận xét của báo cáo bị trả lại. |
| FR-021 | Giáo viên sửa và nộp lại báo cáo. |

### Functional Flow - Main

1\. ==Centre Director chọn Send back ở menu ⋯ của trẻ hoặc trong báo cáo đang mở, nhập nhận xét và xác nhận. Báo cáo là Returned; người nộp nhận thông báo (FR-019, BR-027).==
2\. Giáo viên mở báo cáo, xem nhận xét, người trả lại, thời điểm (FR-020, BR-027).
3\. Giáo viên sửa, giáo viên chủ nhiệm nộp lại. Báo cáo về Submitted (FR-021, BR-028).

### Functional Flow - Alternative

1\. Centre Director chọn Cancel ở hộp nhập nhận xét. Báo cáo giữ nguyên trạng thái (FR-019).

### Functional Flow - Exceptions

1\. Chưa nhập nhận xét. Hệ thống không trả lại (VAL-011).
2\. Nộp lại khi còn thiếu nội dung. Hệ thống không nộp (VAL-008).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-027 | ==Trả lại báo cáo bắt buộc có nhận xét. Nội dung Centre Director vừa sửa được lưu cùng nhận xét. Báo cáo Returned mở lại cho các giáo viên của báo cáo sửa, kể cả khi kỳ đã Released.== |
| BR-028 | ==Nộp lại theo BR-018, BR-019 và phải ký lại. Báo cáo giữ trạng thái Returned và nhận xét tới khi được nộp lại, kể cả khi giáo viên đã lưu nháp. Nhận xét của mọi lần trả lại được giữ trong lịch sử.== |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-011 | Trả lại nhưng chưa nhập nhận xét. | Không trả lại. Hiển thị: “Nhập nhận xét để giáo viên biết cần sửa gì.” |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-216: UI-US-005-01 - Send back | ==⋯ của trẻ › Send back, hoặc nút Send back trong báo cáo đang mở== |
| BBA-216: UI-US-005-02 - Returned report | Báo cáo của trẻ ở trạng thái Returned |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Comment | Văn bản nhiều dòng | Có | Trống | VAL-011 | Nhận xét gửi giáo viên. |
| Cancel / Send back | Nút | — | — | FR-019 | Cancel đóng hộp, không trả lại; Send back trả lại báo cáo. |
| Nhận xét của Centre Director | Khối thông tin | — | Hiện ở đầu báo cáo khi Returned | FR-020; BR-028 | Nhận xét, tên người trả lại, thời điểm. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-006 | Lưu mỗi lần trả lại: người trả lại, thời điểm, nhận xét. |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-048 | Báo cáo của Noah là Submitted, do Priya nộp. | Centre Director chọn Send back, nhập “Bổ sung ví dụ cho phần Numeracy” và xác nhận. | Trạng thái là Returned; Priya nhận thông báo; nhận xét, tên Centre Director, thời điểm hiển thị ở đầu báo cáo. | FR-019; FR-020; BR-027; DATA-006 |
| AC-049 | Báo cáo của Noah là Returned. | Mei sửa phần Numeracy và Save draft; sau đó Priya nộp lại. | Sau khi Mei lưu, báo cáo vẫn Returned và còn nhận xét. Sau khi Priya nộp, báo cáo là Submitted; lịch sử có lần trả lại và lần nộp lại. | FR-021; BR-028 |
| AC-050 | Hộp Send back đang mở, chưa có nhận xét. | Centre Director chọn Send back. | Báo cáo vẫn Submitted; hiển thị “Nhập nhận xét để giáo viên biết cần sửa gì.” | VAL-011 |

# 7. Câu hỏi mở

| OQ | Người chốt | Câu hỏi | Bản nháp đang viết theo |
|---|---|---|---|
| OQ-001 | BBA | Tổng kết có giới hạn ký tự không, nếu có thì bao nhiêu? WBS yêu cầu có giới hạn, SRS Learning ghi không giới hạn. | Không giới hạn; có số ký tự. |
| OQ-002 | Hai Nguyen | BBA-117 quy định kỳ Held thì phụ huynh không thấy báo cáo, kể cả báo cáo đã Published. Tài liệu này công bố tự động vào ngày cuối kỳ. BBA-117 có sửa theo không? | ==Ngày cuối kỳ, hoặc ngày đặt riêng, là ngày phát hành; không cần HQ chuyển kỳ sang Released.== |
| OQ-004 | BBA | WBS yêu cầu tổng kết cả tiếng Anh và tiếng Trung cho mỗi trẻ. Mỗi trẻ chỉ cần một báo cáo theo một ngôn ngữ, đúng không? | Mỗi trẻ một báo cáo, một ngôn ngữ, một tổng kết. |
| OQ-006 | BBA | Trẻ thôi học hoặc chuyển lớp giữa kỳ thì báo cáo xử lý thế nào? | Chưa có quy tắc. |
| OQ-007 | Hai Nguyen | SRS Learning để duyệt cả lớp một lần ngoài phạm vi Phase 1; prototype đã có duyệt hàng loạt. Có làm trong Sprint 7 không? | Có duyệt hàng loạt. |
| OQ-008 | ==BBA== | ==Xác định trẻ đã học ở centre ít nhất 3 tháng bằng cách nào?==<br>==a) Tính từ ngày nào: Start date đầu tiên của trẻ ở centre trên Enrolment tab (BBA-67), hay ngày đăng ký?==<br>==b) Tính tới ngày nào: ngày đầu kỳ, ngày tạo báo cáo, hay ngày cuối kỳ?==<br>==c) Trẻ chuyển từ centre khác cùng brand, học lại, hoặc có thời gian tạm nghỉ thì tính thế nào?==<br>==d) Trẻ chưa đủ 3 tháng thì ẩn khỏi danh sách, hay hiển thị kèm lý do?== | ==Tính từ Start date đầu tiên ở centre tới ngày đầu kỳ, không trừ thời gian tạm nghỉ; trẻ chưa đủ thì ẩn. Ví dụ: kỳ bắt đầu 04/01/2027 thì trẻ có Start date từ 04/10/2026 trở về trước có báo cáo.== |
| OQ-009 | ==BBA== | ==Hệ thống lấy ngôn ngữ của trẻ ở đâu để hiển thị đúng báo cáo?==<br>==a) Lưu ở hồ sơ trẻ, ở lớp hay nơi khác? Tài liệu hồ sơ trẻ (BBA-66, BBA-67) chưa có thông tin này.==<br>==b) Trẻ chưa có thông tin ngôn ngữ thì dùng ngôn ngữ nào?== | ==Ngôn ngữ có sẵn theo từng trẻ; giáo viên không chọn trong báo cáo.== |
| OQ-010 | ==BBA== | ==Chữ ký trên báo cáo:==<br>==a) Nhập họ tên để ký, hay vẽ hoặc tải ảnh chữ ký?==<br>==b) Centre Director có ký khi duyệt không?==<br>==c) Chữ ký có hiển thị trên báo cáo phụ huynh xem không?== | ==Người nộp nhập họ tên để ký; Centre Director không ký; chưa quy định hiển thị cho phụ huynh.== |

# 8. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRS này |
|---|---|
| Báo cáo của lớp | Báo cáo của một lớp trong một kỳ, gồm báo cáo của từng trẻ. |
| Kỳ báo cáo (Term / Month) | Tháng, học kỳ hoặc nửa năm, theo lịch phát hành của centre. |
| Ngày phát hành (Release date) | ==Ngày phụ huynh bắt đầu xem được báo cáo đã duyệt: ngày cuối của kỳ, hoặc ngày đặt riêng cho lớp.== |
| Held / Released | Kỳ còn mở để làm báo cáo / kỳ HQ đã đóng và mở cho phụ huynh. |
| Not started / Draft | Chưa có nội dung / đã có nội dung, chưa nộp. |
| Submitted / Returned | Chờ Centre Director duyệt / bị trả lại để sửa. |
| Approved / Published | Đã duyệt, chờ ngày phát hành / đã công bố cho phụ huynh. |
| Remarks | ==Ghi chú của giáo viên cạnh từng mục tiêu, chỉ bắt buộc khi Rating scale đặt mức điểm đó là bắt buộc nhập Remarks.== |
