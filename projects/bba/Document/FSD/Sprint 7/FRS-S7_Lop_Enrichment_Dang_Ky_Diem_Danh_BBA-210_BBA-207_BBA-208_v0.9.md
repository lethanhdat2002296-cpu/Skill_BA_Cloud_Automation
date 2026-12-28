**[FRS] Lớp Enrichment, đăng ký cho trẻ và điểm danh (BBA-210, BBA-207, BBA-208)**

Dự án: Busy Bees Asia CRM / SMS     Module: Learning › Enrichment

Tính năng: Quản lý lớp Enrichment; đăng ký trẻ vào lớp; điểm danh Enrichment theo buổi

Mã tài liệu: FRS-S7_BBA-210_BBA-207_BBA-208

==Phiên bản: 0.9     Trạng thái: Chờ xác nhận     Ngày: 28/12/2026==

Người soạn: Business Analysis     Người duyệt: Hai Nguyen     Xác nhận: BBA

# 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 23/12/2026 | Business Analysis | Tạo tài liệu cho BBA-210, BBA-207, BBA-208. | Chờ xác nhận |
| 0.2 | 23/12/2026 | Business Analysis | Chuyển BBA-210 từ danh mục khóa sang quản lý lớp theo centre và học kỳ: lịch học, số buổi, học phí theo buổi, đóng lớp, lịch sử chung. BBA-207: đăng ký tại lớp, thêm nhập danh sách, giới hạn sĩ số, cảnh báo trẻ sắp rời centre, tổng số buổi đã học. BBA-208: thêm Trial, Make-up, điểm danh hàng loạt với bốn trạng thái. Bỏ: danh mục khóa dùng chung, Provider, Levels trên form, trạng thái Inactive, chọn khóa và khoản phí khi thêm trẻ, OQ-002. | Chờ xác nhận |
| 0.3 | 24/12/2026 | Business Analysis | Cập nhật theo góp ý trên Doc và prototype. Public Holiday không có buổi; bắt buộc nhập học phí; HQ Enrichment team được điểm danh, giáo viên chỉ sửa điểm danh trong giờ học; nhập danh sách bỏ qua dòng lỗi và chặn dòng sai tên lớp; hôm nay tính theo giờ của centre. Bỏ: Programme, level, Next session, sửa khoản phí và số buổi mỗi tuần, cách tính theo học kỳ và theo gói, quy tắc tự đổi trạng thái đăng ký, hiển thị trong hồ sơ trẻ. | Chờ xác nhận |
| 0.4 | 28/12/2026 | Business Analysis | Mô tả lại các màn theo giao diện mới. Lớp: chọn Centre và tự lấy Brand, thêm phòng học, ngày bắt đầu và ngày kết thúc, tùy chọn bỏ qua Public Holiday; buổi trùng ngày lễ tự dời sang ngày học kế tiếp. Phí: chọn cách tính phí và khoản phí của Fees & Payments (BBA-84), giá tự hiển thị. Đăng ký: gắn khoản phí của lớp. Điểm danh: hiển thị dị ứng của trẻ. Bỏ: ô Brand trên form, ô nhập học phí mỗi buổi, bảng Charges by child (chuyển sang BBA-209), OQ-010, OQ-013, OQ-019. | Chờ xác nhận |
| 0.5 | 28/12/2026 | Business Analysis | Người dùng tự nhập ngày bắt đầu, ngày kết thúc và số buổi; hệ thống xếp lịch theo các giá trị đã nhập. Thêm Level: mỗi lớp chọn một level hoặc All levels; giá lấy theo level; lớp một level chỉ nhận trẻ cùng level. Không hiển thị ngày tra giá. Bỏ: điền sẵn ngày theo học kỳ, gợi ý số buổi, quy tắc mỗi trẻ giữ khoản phí riêng, Fee item trong chi tiết đăng ký của trẻ. | Chờ xác nhận |
| 0.6 | 28/12/2026 | Business Analysis | Thêm: không cho hai lớp dùng cùng phòng học trùng ngày và giờ, kèm gợi ý ngày bắt đầu còn trống; cột Classroom và Sessions ở danh sách lớp; khóa Fee item khi lớp đã có đăng ký hoặc điểm danh. Sửa: chỉ còn hai cách tính phí Per session và Per month; điểm danh là căn cứ tính phí của lớp Per session. Bỏ: Per term, Per package, OQ-024, OQ-025. | Chờ xác nhận |
| 0.7 | 28/12/2026 | Business Analysis | Đối chiếu với prototype. Thêm: lịch sử chung giữ đủ các dòng của lớp đã xóa; trẻ đang tạm nghỉ không có trong danh sách của buổi; điểm danh các buổi đã qua của lớp đã đóng. Sửa: khoản phí chọn theo nhóm Enrichment, không giới hạn đơn vị; lớp đã có đăng ký hoặc điểm danh thì giữ khoản phí, kể cả khi khoản phí bị ngừng. Bỏ: cách tính phí (Price model). | Chờ xác nhận |
| 0.8 | 28/12/2026 | Business Analysis | Viết lại theo prototype mới nhất. Điểm danh dùng cùng kết quả với điểm danh ở centre: Not Marked, Present, Absent, On leave; trẻ có đơn nghỉ đã duyệt tự là On leave; chỉ Present tính vào tổng số buổi đã học. Danh sách của buổi có cả trẻ đang tạm nghỉ, thêm cột Status của trẻ. Thêm: buổi trở về Not taken khi có trẻ được thêm muộn; thông báo khi Save mà không có thay đổi; xóa Level khi đổi Centre. Bỏ: Trial, Make-up. | Chờ xác nhận |
| ==0.9== | ==28/12/2026== | ==Business Analysis== | ==Điểm danh lưu được cho từng trẻ, không cần đủ cả buổi. Hết giờ học, giáo viên chỉ điểm danh được trẻ còn thiếu, mỗi trẻ một lần; trẻ đã điểm danh bị khóa. HQ sửa được mọi lúc và phải nhập lý do. Trẻ đang tạm nghỉ vẫn hiển thị nhưng không bắt buộc điểm danh. Thêm: số trẻ đã điểm danh của buổi. Bỏ: chặn lưu khi còn trẻ chưa điểm danh; lý do khi bổ sung trẻ chưa điểm danh.== | ==Chờ xác nhận== |

# 2. Mục tiêu và bối cảnh

HQ Enrichment team quản lý lớp Enrichment của từng centre theo học kỳ: lịch học, giáo viên, phòng học, sĩ số, khoản phí; đăng ký trẻ vào lớp. Enrichment Trainer điểm danh trẻ theo từng buổi của lớp mình phụ trách. Điểm danh Enrichment lưu riêng, không tính vào điểm danh của centre.

# 3. Phạm vi

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| **Lớp Enrichment (BBA-210):** xem, tìm kiếm, lọc, tạo, sửa, đóng, xóa lớp; xếp lịch học; chặn trùng phòng học; chọn khoản phí; lịch sử từng lớp và lịch sử chung.<br>**Đăng ký trẻ (BBA-207):** thêm từng trẻ, nhập danh sách trẻ, sửa, kết thúc đăng ký; trạng thái của trẻ trong lớp.<br>**Điểm danh (BBA-208):** chọn buổi theo tháng, điểm danh Present / Absent / On leave từng trẻ hoặc hàng loạt, sửa điểm danh, tổng số buổi đã học, lịch sử. | Nhận trẻ ngoài lớp vào học thử; xếp lịch bù, đếm và trừ số buổi cần bù.<br>Hiển thị lớp Enrichment trong hồ sơ trẻ (BBA-67).<br>Tính học phí theo trẻ, tạo khoản phí theo kỳ và chuyển sang tạo hóa đơn (BBA-209).<br>Tạo khoản phí và đặt giá (BBA-84).<br>Khai báo năm học và học kỳ.<br>Người dùng tự dời một buổi; xuất danh sách; đăng ký từ Parents App; duyệt yêu cầu đăng ký. |

# 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| HQ Enrichment team | Mọi lớp Enrichment. | Xem, tạo, sửa, đóng, xóa lớp; thêm, nhập, sửa, kết thúc đăng ký của trẻ; điểm danh và sửa điểm danh. |
| HQ Admin | Mọi lớp Enrichment. | Mọi quyền của HQ Enrichment team. |
| Enrichment Trainer | Lớp Enrichment được giao. | ==Xem lớp và đăng ký; điểm danh lớp mình; sửa điểm danh trong giờ học; sau giờ học điểm danh các trẻ còn thiếu.== |
| Người dùng chỉ có quyền xem | Mọi lớp Enrichment. | Xem lớp, đăng ký, điểm danh, lịch sử. |
| Hệ thống | Mọi lớp và đăng ký Enrichment. | Xếp lịch học, đóng lớp sau buổi cuối, tính tổng số buổi đã học, ghi lịch sử. |

# 5. Tổng quan và phân rã tính năng

| **Module** | **Tính năng** | **Mô tả** | **User Story** |
|---|---|---|---|
| **Lớp Enrichment** | Xem lớp Enrichment | Danh sách, tìm kiếm, lọc, tổng quan, lịch sử. | US-001 |
| Lớp Enrichment | Tạo, sửa, đóng, xóa lớp | Thông tin lớp, học kỳ, lịch học, số buổi, sĩ số, khoản phí. | US-002 |
| **Đăng ký Enrichment** | Đăng ký trẻ vào lớp | Thêm, nhập danh sách, sửa, kết thúc đăng ký; trạng thái của trẻ trong lớp. | US-003 |
| **Điểm danh Enrichment** | Điểm danh theo buổi | Chọn buổi, điểm danh, sửa điểm danh, tổng số buổi đã học, lịch sử. | US-004 |

# 6. Yêu cầu chức năng theo User Story

## 6.1 BBA-210: US-001 - Xem lớp Enrichment

### User Story

Là HQ Enrichment team, tôi muốn xem các lớp Enrichment của từng centre theo học kỳ, để biết lớp nào đang học, lịch nào, ai dạy, có bao nhiêu trẻ và dùng khoản phí nào.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-001 | Xem danh sách lớp Enrichment; tìm kiếm, lọc danh sách. |
| FR-002 | Xem tổng quan và lịch sử thay đổi của một lớp. |
| FR-003 | Xem lịch sử chung của các lớp Enrichment. |

### Functional Flow - Main

1\. Người dùng mở Learning › Enrichment, tab Courses. Hệ thống hiển thị danh sách lớp (FR-001, BR-001, BR-002).
2\. Người dùng tìm kiếm hoặc lọc danh sách (FR-001).
3\. Người dùng chọn một lớp. Hệ thống mở lớp với các tab Overview, Students, Attendance, History (FR-002).

### Functional Flow - Alternative

1\. Người dùng mở tab History ở màn danh sách để xem lịch sử chung (FR-003, BR-003).

### Functional Flow - Exceptions

1\. Không có lớp khớp tìm kiếm, bộ lọc. Hệ thống hiển thị danh sách trống (VAL-001).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-001 | HQ Enrichment team và HQ Admin tạo, sửa, đóng, xóa lớp. Giáo viên chỉ xem lớp được giao cho mình. Người dùng chỉ có quyền xem thấy mọi lớp, không có thao tác. |
| BR-002 | Mỗi dòng của danh sách là một lớp tại một centre trong một học kỳ. Danh sách mặc định sắp xếp theo tên lớp A–Z; chọn tiêu đề cột để sắp xếp theo cột đó. Phân trang 20 / 50 / 100 dòng. |
| BR-003 | Lịch sử của một lớp gồm thay đổi của lớp, đăng ký và điểm danh. Lịch sử chung gồm mọi lớp trong phạm vi xem và giữ đủ các dòng của lớp đã xóa; trainer phụ trách lớp lúc xóa vẫn xem được các dòng này. Dòng mới nhất hiển thị trước. |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | Không có dữ liệu khớp tìm kiếm, bộ lọc. | Hiển thị danh sách trống với thông báo “Không có kết quả phù hợp.” |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-210: UI-US-001-01 - Enrichment courses | Learning › Enrichment, tab Courses: https://prototypeweb-six.vercel.app/index.html?sprint=7&tab=enrichment |
| BBA-210: UI-US-001-02 - Course overview | Chọn tên lớp, hoặc ⋯ › View; tab Overview |
| BBA-210: UI-US-001-03 - Enrichment history | Tab History ở màn danh sách, hoặc tab History của lớp |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| **Màn Enrichment courses** |  |  |  |  |  |
| Tìm kiếm | Ô tìm kiếm | — | Trống | FR-001 | Tìm theo tên lớp, trainer, centre, brand, phòng học. |
| Bộ lọc Brand / Centre / Term / Status / Level | Chọn | — | All | FR-001 | Các bộ lọc áp dụng đồng thời. Chọn Brand thì danh sách Centre chỉ còn centre của brand đó. Đổi Brand hoặc Centre thì Term trở về All. |
| Bảng lớp | Bảng | — | Theo BR-002 | BR-002 | Cột: Class name, Centre (kèm brand), Classroom, Term, Weekdays, From, To, Trainer, Sessions, Students, Status, Actions. Sessions là tổng số buổi của lớp, bằng số ở Overview. Lớp không có phòng học thì Classroom hiển thị “—”. |
| Total | Text | — | Số lớp khớp bộ lọc | FR-001 | Tổng số lớp trong danh sách. |
| Actions | Menu | — | Theo quyền và trạng thái lớp | BR-001; BR-011 | View, Close class, Delete. Close class chỉ có ở lớp Active. |
| Create course | Nút | — | Hiện khi có quyền | BR-001 | Mở form tạo lớp ở US-002. |
| **Màn Course overview** |  |  |  |  |  |
| All courses | Liên kết | — | — | FR-001 | Trở lại danh sách, giữ tìm kiếm và bộ lọc đang chọn. |
| Tiêu đề | Text | — | — | FR-002 | Tên lớp; centre và học kỳ; trạng thái Active / Closed. |
| Tab | Tab | — | Overview | FR-002 | Overview, Students, Attendance, History. |
| Edit | Nút | — | Tab Overview của lớp Active | BR-001; BR-011 | Mở form sửa lớp ở US-002. |
| Class details | Bảng | — | — | FR-002 | Class name, Course type, Brand, Centre, Level, Classroom, Trainer, Description. |
| Schedule and fees | Bảng | — | — | FR-002; BR-010 | Term, Start date, End date, Weekdays, From, To, Sessions, Students (số trẻ / sĩ số tối đa), Fee item, giá. Start date, End date là ngày của lớp. Buổi cuối sau End date thì dưới Sessions có dòng Last session. Dưới giá có nguồn giá: Centre hoặc Brand. |
| **Màn Enrichment history** |  |  |  |  |  |
| History | Bảng | — | Mới nhất trước | FR-002; FR-003; BR-003 | Cột: When, Centre, Class name, Record, Action, Details, By. Tìm kiếm; lọc theo Action. Lịch sử chung có thêm bộ lọc Brand, Centre, Term. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-001 | Đọc lớp Enrichment theo DATA-002, đăng ký theo DATA-003, điểm danh theo DATA-004 và lịch sử của ba loại dữ liệu này. |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-001 | Small Wonder Tampines có ba lớp Speech & Drama, Mandarin Explorers, Art Studio. | HQ Enrichment team mở tab Courses. | Danh sách hiển thị theo thứ tự Art Studio, Mandarin Explorers, Speech & Drama, đủ các cột ở Bảng lớp. | FR-001; BR-002 |
| AC-002 | Mandarin Explorers có phòng học Language room. | HQ Enrichment team tìm “language”. | Danh sách có Mandarin Explorers. | FR-001 |
| AC-003 | Swimming có 20 buổi, phòng Partner pool. Art Studio có 10 buổi, không nhập phòng học. | HQ Enrichment team mở tab Courses, sau đó mở lớp Swimming. | Dòng Swimming có Classroom là Partner pool, Sessions là 20; dòng Art Studio có Classroom là “—”, Sessions là 10; Overview của Swimming có Sessions là 20. | FR-001; FR-002 |
| AC-004 | Mandarin Explorers có lớp ở Small Wonder Tampines và Small Wonder Bukit Timah; đang lọc Term 1 · 2027. | HQ Enrichment team lọc Centre = Small Wonder Tampines. | Danh sách chỉ còn lớp ở Small Wonder Tampines; Term trở về All. | FR-001 |
| AC-005 | Mandarin Explorers học thứ Ba 15:30–16:15, phòng Studio 1, Start date 04/01/2027, End date 12/03/2027, dùng khoản phí Mandarin tuition. | HQ Enrichment team mở lớp Mandarin Explorers. | Tab Overview hiển thị đủ các trường ở Class details, Schedule and fees; Classroom là Studio 1; không có bảng học phí theo trẻ. | FR-002; DATA-001 |
| AC-006 | Trainer của Swimming là Daniel Wong. | HQ Enrichment team đổi Trainer thành Mei Ling Chua, Save rồi mở tab History của Swimming. | Dòng trên cùng là lần sửa Trainer: người sửa, thời điểm, Daniel Wong → Mei Ling Chua. | FR-002; BR-003 |
| AC-007 | HQ Enrichment team đã tạo, sửa rồi xóa lớp Creative Movement; trainer của lớp lúc xóa là Rachel Lee. | HQ Enrichment team, rồi Rachel Lee mở tab History ở màn danh sách. | Cả hai thấy đủ các dòng tạo, sửa và xóa của Creative Movement, dòng xóa ở trên cùng, đủ thời điểm, người thực hiện. | FR-003; BR-003 |
| AC-008 | Người dùng chỉ có quyền xem. | Người dùng mở tab Courses và một lớp Active. | Thấy mọi lớp; không có Create course, Edit, Close class, Delete. | BR-001 |
| AC-009 | Mei Ling Chua được giao Mandarin Explorers, không được giao Speech & Drama. | Mei Ling Chua mở tab Courses. | Có Mandarin Explorers; không có Speech & Drama. | BR-001 |
| AC-010 | Không lớp nào có tên, trainer, centre hoặc brand chứa “abc”. | HQ Enrichment team tìm “abc”. | Danh sách trống, hiển thị “Không có kết quả phù hợp.” | VAL-001 |

## 6.2 BBA-210: US-002 - Tạo, sửa, đóng, xóa lớp Enrichment

### User Story

Là HQ Enrichment team, tôi muốn tạo và quản lý lớp Enrichment theo centre và học kỳ, để có đúng lịch học, số buổi, sĩ số và khoản phí khi đăng ký trẻ và điểm danh.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-004 | Tạo lớp Enrichment. |
| FR-005 | Xếp lịch học theo ngày bắt đầu, ngày kết thúc, thứ học, số buổi và Public Holiday. |
| FR-006 | Không cho hai lớp dùng cùng phòng học vào cùng ngày và giờ. |
| FR-007 | Chọn khoản phí; hiển thị giá. |
| FR-008 | Sửa thông tin của lớp đang Active. |
| FR-009 | Đóng lớp. |
| FR-010 | Xóa lớp chưa được sử dụng. |

### Functional Flow - Main

1\. Người dùng chọn Create course (FR-004, BR-001).
2\. Người dùng nhập tên lớp, chọn centre, level, trainer, phòng học, học kỳ, sĩ số, thứ học, giờ học (BR-004, BR-005).
3\. Người dùng nhập ngày bắt đầu, ngày kết thúc, số buổi; giữ hoặc tắt tùy chọn bỏ qua Public Holiday (BR-006, BR-007).
4\. Hệ thống xếp lịch học và hiển thị ngày của buổi cuối (FR-005, BR-006, BR-007).
5\. Người dùng chọn khoản phí. Hệ thống hiển thị giá (FR-007, BR-009, BR-010).
6\. Người dùng chọn Save. Hệ thống kiểm tra trùng phòng học, lưu lớp với trạng thái Active, mở lớp và ghi lịch sử (FR-004, FR-006, BR-008, BR-011).

### Functional Flow - Alternative

1\. Người dùng chọn Edit, sửa thông tin rồi chọn Save. Hệ thống lưu và ghi lịch sử (FR-008, BR-012).
2\. Người dùng chọn Close class và xác nhận. Hệ thống đóng lớp (FR-009, BR-013, BR-015).
3\. Người dùng chọn Delete và xác nhận. Hệ thống xóa lớp (FR-010, BR-014).
4\. Có buổi sau ngày kết thúc. Hệ thống hiển thị các ngày đó và vẫn cho lưu (BR-006, BR-007, VAL-014).
5\. Khoản phí chưa có giá hiệu lực. Hệ thống cảnh báo và vẫn cho lưu (BR-010, VAL-015).
6\. Người dùng chọn Cancel. Hệ thống không thay đổi dữ liệu (FR-004, FR-008, FR-009, FR-010).

### Functional Flow - Exceptions

1\. Thiếu trường bắt buộc hoặc giá trị không hợp lệ. Hệ thống không lưu và báo lỗi tại trường (VAL-002, VAL-004, VAL-005, VAL-006, VAL-008).
2\. Trùng tên lớp trong cùng centre và học kỳ. Hệ thống không lưu và báo lỗi (VAL-003).
3\. Ngày bắt đầu hoặc ngày kết thúc không hợp lệ. Hệ thống không lưu và báo lỗi (VAL-009, VAL-010).
4\. Sĩ số mới thấp hơn số chỗ đã đăng ký. Hệ thống không lưu và báo lỗi (VAL-007).
5\. Không có ngày học nào giữa ngày bắt đầu và ngày kết thúc. Hệ thống không lưu và báo lỗi (VAL-011).
6\. Số buổi mới làm mất buổi đã điểm danh hoặc kết thúc trước ngày bắt đầu của một trẻ. Hệ thống không lưu và báo lỗi (VAL-012).
7\. Phòng học đã có lớp khác vào cùng ngày và giờ. Hệ thống không lưu, báo lớp đang dùng phòng và gợi ý ngày còn trống (VAL-013).
8\. Lớp đã được sử dụng. Hệ thống không xóa và báo lỗi (VAL-016).
9\. Người dùng chọn Save nhưng không sửa gì. Hệ thống không lưu và hiển thị thông báo (VAL-017).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-004 | Học kỳ lấy từ năm học của centre; centre không có năm học riêng thì dùng năm học chung của brand. Form tạo không hiển thị học kỳ đã kết thúc. |
| BR-005 | Mỗi lớp chọn một level, hoặc chọn All levels khi lớp áp dụng cho mọi level. Danh sách level được cấu hình, mặc định gồm 6 level: Infant Care, Playgroup, Pre-Nursery, Nursery, K1, K2. Form chỉ hiển thị All levels và các level mà centre đã chọn cung cấp. |
| BR-006 | Người dùng nhập ngày bắt đầu, ngày kết thúc và số buổi. Ngày bắt đầu và ngày kết thúc nằm trong cùng học kỳ đã chọn. Hệ thống xếp lịch từ ngày bắt đầu, theo các thứ đã chọn, cho đủ số buổi đã nhập. Ví dụ: lớp học thứ Hai, bắt đầu 08/12, nhập 3 buổi thì học các ngày 14/12, 21/12, 28/12. Số buổi nhiều hơn số ngày học tới ngày kết thúc thì các buổi còn lại xếp tiếp sau ngày kết thúc. Mỗi ngày học có một buổi, các ngày học cùng một khung giờ. |
| BR-007 | Tùy chọn Exclude public holidays được bật sẵn. Buổi trùng Public Holiday của nước nơi có centre tự dời sang ngày học kế tiếp, kể cả khi vượt ngày kết thúc; số buổi không đổi. Ví dụ: lớp học thứ Hai, Tư, Sáu từ 31/08 tới 11/09, nhập 6 buổi, nghỉ lễ 02/09 thì vẫn có 6 buổi, buổi cuối là 14/09. Tắt tùy chọn thì lớp vẫn học vào ngày lễ. |
| BR-008 | Trong cùng centre, hai lớp không dùng cùng một phòng học khi trùng ngày và giờ chồng nhau. Hệ thống so theo ngày của từng buổi, kể cả buổi dời vì ngày lễ; khi sửa lớp chỉ so các buổi sau hôm nay. Ví dụ: phòng A đã có lớp thứ Ba, thứ Năm 09:00–10:00. Lớp mới cùng thời gian học 09:30–10:30 ở phòng A thì không lưu được; học 10:00–11:00 hoặc đổi sang phòng B thì lưu được. Phòng trống lại từ sau buổi cuối của lớp đang dùng, hoặc khi lớp đó đóng hay bị xóa. Không nhập phòng học thì không kiểm tra. |
| BR-009 | Khoản phí tạo ở Fees & Payments (BBA-84); form lớp chỉ chọn khoản phí, không nhập số tiền. Danh sách chỉ có khoản phí đang Active, thuộc nhóm Enrichment, của centre đó hoặc dùng chung (Global). Lớp tính phí theo đơn vị của khoản phí đã chọn. Đổi centre mà khoản phí không còn khớp thì hệ thống xóa khoản phí đã chọn. |
| BR-010 | Hệ thống hiển thị giá đang có hiệu lực của khoản phí, chưa gồm thuế, theo tiền tệ của nước. Giá lấy theo level của lớp; lớp All levels thì lấy theo level của từng trẻ. Có cả giá của centre và giá của brand thì dùng giá của centre. Màn hình không hiển thị ngày tra giá. Giá khác nhau giữa các trẻ, do lớp All levels có giá riêng theo level hoặc do giá đặt riêng theo loại chương trình, quốc tịch, thì hiển thị “Varies by child”. Chưa có giá hiệu lực thì hiển thị “No effective price”. |
| BR-011 | Lớp có trạng thái Active hoặc Closed. Lớp mới tạo là Active. Lớp tự chuyển Closed sau ngày của buổi học cuối cùng. |
| BR-012 | Lớp đã có đăng ký hoặc điểm danh thì khóa Centre, Level, Term, Start date, Fee item; HQ Enrichment team và HQ Admin vẫn sửa được các trường còn lại. Finance ngừng khoản phí thì lớp vẫn giữ khoản phí đó, không đổi được và không thêm được trẻ mới. Khi đổi thứ học, giờ học hoặc tùy chọn ngày lễ, lịch mới áp dụng từ ngày kế tiếp. Ví dụ: ngày 13/01 đổi từ thứ Ba sang thứ Năm thì các buổi thứ Ba đã qua giữ nguyên, từ 14/01 lớp học thứ Năm. |
| BR-013 | Đóng lớp có hiệu lực ngay; ngày đóng là ngày học cuối và không có buổi sau; đăng ký của các trẻ trong lớp kết thúc theo lớp. Điểm danh đã ghi được giữ nguyên. Với lớp Closed, không sửa lớp, không thêm, nhập, sửa, kết thúc đăng ký. Các buổi đã qua của lớp vẫn điểm danh và sửa điểm danh theo BR-025. |
| BR-014 | Chỉ xóa được lớp chưa từng có đăng ký và chưa có điểm danh. |
| BR-015 | “Hôm nay” và giờ học tính theo giờ địa phương của nước nơi có centre. |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-002 | Thiếu trường bắt buộc của form lớp. | Không lưu. Hiển thị dưới trường: “Trường này là bắt buộc.” |
| VAL-003 | Đã có lớp cùng tên, cùng centre và cùng học kỳ, không phân biệt chữ hoa, chữ thường. Khi sửa, không so với chính lớp đang sửa. | Không lưu. Hiển thị: “Lớp này đã có ở centre và học kỳ này.” |
| VAL-004 | Centre, Level hoặc Trainer không có trong danh sách. | Không lưu. Hiển thị dưới trường: “Chọn một giá trị trong danh sách.” |
| VAL-005 | Khoản phí không có trong danh sách ở BR-009. | Không lưu. Hiển thị dưới Fee item: “Chọn một khoản phí hợp lệ.” |
| VAL-006 | Capacity hoặc Number of sessions không phải số nguyên từ 1 trở lên. | Không lưu. Hiển thị: “Nhập số nguyên từ 1 trở lên.” |
| VAL-007 | Capacity thấp hơn số chỗ đã đăng ký tại một thời điểm bất kỳ của lớp. | Không lưu. Hiển thị: “Sĩ số không được thấp hơn số trẻ đã đăng ký.” |
| VAL-008 | Giờ kết thúc không sau giờ bắt đầu. | Không lưu. Hiển thị: “Giờ kết thúc phải sau giờ bắt đầu.” |
| VAL-009 | Ngày bắt đầu ngoài học kỳ đã chọn, hoặc không sau ngày tạo lớp. | Không lưu. Hiển thị dưới Start date: “Ngày bắt đầu phải trong học kỳ đã chọn.” hoặc “Ngày bắt đầu phải sau ngày tạo lớp.” |
| VAL-010 | Ngày kết thúc ngoài học kỳ đã chọn, hoặc trước ngày bắt đầu. | Không lưu. Hiển thị dưới End date: “Ngày kết thúc phải trong học kỳ đã chọn.” hoặc “Ngày kết thúc không được trước ngày bắt đầu.” |
| VAL-011 | Không có ngày nào giữa ngày bắt đầu và ngày kết thúc trùng thứ học đã chọn. | Không lưu. Hiển thị: “Không còn buổi nào. Chọn học kỳ hoặc thứ học khác.” |
| VAL-012 | Buổi cuối mới trước một buổi đã điểm danh, hoặc trước ngày bắt đầu của một trẻ trong lớp. | Không lưu. Hiển thị: “Phải giữ mọi buổi đã điểm danh.” hoặc “Buổi cuối không được trước ngày bắt đầu của trẻ trong lớp.” |
| VAL-013 | Phòng học đã có lớp khác theo BR-008. | Không lưu. Hiển thị dưới Classroom: “Phòng này đã có lớp {tên} vào {ngày}, {giờ}. Chọn phòng, ngày hoặc giờ khác.” Khi tạo lớp mà còn ngày trống trước End date thì hiển thị: “… Chọn phòng hoặc giờ khác, hoặc bắt đầu từ {ngày}.” |
| VAL-014 | Có buổi trùng ngày lễ được dời, hoặc có buổi sau ngày kết thúc. | Vẫn cho lưu. Dưới số buổi hiển thị: “Ngày lễ được bỏ qua: {các ngày}.” và “{m} buổi sau {ngày kết thúc} ({các ngày}).” Trên bốn ngày thì hiển thị ba ngày đầu và ngày cuối. |
| VAL-015 | Khoản phí chưa có giá hiệu lực cho centre. | Cảnh báo, vẫn cho lưu. Hiển thị dưới Fee item: “Kiểm tra ngày áp dụng và điều kiện của giá trong bảng giá.” kèm liên kết View price book. |
| VAL-016 | Xóa lớp đã có đăng ký hoặc điểm danh. | Không xóa. Hiển thị: “Lớp đã được sử dụng, không xóa được. Đóng lớp để ngừng dùng.” |
| VAL-017 | Save khi sửa lớp, đăng ký hoặc điểm danh mà không có giá trị nào thay đổi. | Đóng form, không lưu, không ghi lịch sử. Hiển thị: “Không có thay đổi để lưu.” |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-210: UI-US-002-01 - Create / Edit course | Nút Create course ở màn danh sách; nút Edit ở tab Overview |
| BBA-210: UI-US-002-02 - Close class | ⋯ › Close class ở màn danh sách |
| BBA-210: UI-US-002-03 - Delete course | ⋯ › Delete ở màn danh sách |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| **Form Create / Edit course** |  |  |  |  |  |
| Class name | Văn bản | Có | Trống | VAL-002; VAL-003 | Tối đa 150 ký tự; bỏ khoảng trắng ở hai đầu. |
| Course type | Chọn | Có | Enrichment | VAL-002 | Hiện có một giá trị: Enrichment. |
| Centre | Chọn, có tìm kiếm | Có | Trống | BR-012; VAL-002; VAL-004 | Chọn một centre; hệ thống tự lấy Brand, nước và tiền tệ theo centre. |
| Level | Chọn, có tìm kiếm | Có | Trống | BR-005; BR-010; BR-012; VAL-002; VAL-004 | Chọn All levels hoặc một level ở BR-005. Chưa chọn Centre thì chưa có danh sách. Đổi Centre mà centre mới không có level đã chọn thì hệ thống xóa level đó. Đổi Level thì hiển thị lại giá. |
| Trainer | Chọn, có tìm kiếm | Có | Trống | VAL-002; VAL-004 | Chọn một người trong danh sách giáo viên. |
| Classroom | Chọn, có tìm kiếm | Không | Trống | BR-008; VAL-013 | Tối đa 100 ký tự. Chọn từ các phòng đã dùng ở centre đó, hoặc gõ tên phòng mới. |
| Description | Văn bản nhiều dòng | Không | Trống | — | Mô tả lớp. |
| Term | Chọn | Có | Học kỳ đầu tiên chưa kết thúc | BR-004; BR-012; VAL-002 | Tên học kỳ kèm ngày đầu, ngày cuối. Không có học kỳ thì hiển thị “Không có học kỳ.” |
| Capacity | Số | Có | 12 | VAL-002; VAL-006; VAL-007 | Sĩ số tối đa. |
| Weekdays | Chọn nhiều, có tìm kiếm | Có | Trống | VAL-002; VAL-011 | Các thứ học trong tuần; bỏ được từng thứ đã chọn. Đổi lịch học của lớp tại đây. |
| Start time / End time | Giờ | Có | Trống | VAL-002; VAL-008 | Khung giờ dùng chung cho mọi ngày học. |
| Start date | Ngày | Có | Trống | BR-006; BR-012; VAL-002; VAL-009 | Ngày lớp bắt đầu, trong học kỳ đã chọn. |
| End date | Ngày | Có | Trống | BR-006; VAL-002; VAL-010 | Ngày lớp kết thúc, trong học kỳ đã chọn. |
| Exclude public holidays | Checkbox | — | Bật | BR-007 | Bật: dời buổi trùng ngày lễ. Tắt: vẫn học vào ngày lễ. |
| Number of sessions | Số | Có | Trống | BR-006; VAL-002; VAL-006; VAL-012; VAL-014 | Người dùng nhập. Dưới ô hiển thị ngày lễ được bỏ qua, ngày của buổi cuối hoặc các buổi sau End date. |
| Fee item | Chọn, có tìm kiếm | Có | Trống | BR-009; BR-012; VAL-002; VAL-005 | Tìm theo tên hoặc mã; mỗi khoản phí hiển thị kèm mã và đơn vị. Chưa chọn Centre thì ô tắt và hiển thị “Select a centre first”. Không có khoản phí khớp thì hiển thị “No fee item for this centre”. Chỉ đọc khi lớp đã có đăng ký hoặc điểm danh; khoản phí bị ngừng thì hiển thị thông báo ở VAL-019 dưới ô. |
| Fee per {đơn vị} | Text | — | Theo khoản phí đã chọn | BR-010; VAL-015 | Chỉ đọc. Tên trường theo đơn vị của khoản phí, ví dụ Fee per session, Fee per month, Fee per term. Chưa chọn khoản phí thì hiển thị Fee. |
| **Hộp Close class, Delete course** |  |  |  |  |  |
| Close class | Hộp xác nhận | — | Hiện ở lớp Active | FR-009; BR-013 | Class name, Centre, Last day là hôm nay; ghi chú đóng lớp sẽ kết thúc các đăng ký và giữ điểm danh đã ghi; nút Cancel, Confirm. |
| Delete course | Hộp xác nhận | — | — | BR-014; VAL-016 | Hiển thị “Xóa lớp này?”, Class name, Centre; nút Cancel, Delete. |
| Cancel / Save | Nút | — | — | FR-004; FR-008 | Cancel đóng form, không lưu; Save lưu lớp. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-002 | Lưu lớp: Class name, Course type, Brand, Centre, Level, Trainer, Classroom, Description, Term, Start date, End date, Capacity, Weekdays, Start time, End time, Exclude public holidays, các ngày lễ được bỏ qua, Number of sessions, mã khoản phí, ngày tạo lớp, ngày của các buổi, trạng thái, ngày đóng. Ghi lịch sử mỗi lần tạo, sửa, đóng, xóa: người thực hiện, thời điểm, giá trị cũ, giá trị mới. |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-011 | Chưa có lớp Swimming. Term 1 · 2027 từ 04/01/2027 tới 12/03/2027. Học kỳ không có Public Holiday trùng thứ Hai, thứ Tư. Hôm nay là 23/12/2026. | HQ Enrichment team tạo lớp Swimming ở Small Wonder Tampines, level K1, phòng Partner pool, Term 1 · 2027, thứ Hai và thứ Tư, 14:45–15:45, Start date 04/01/2027, End date 12/03/2027, Number of sessions 20, khoản phí Swimming Enrichment và Save. | Lớp có 20 buổi, buổi cuối là 10/03/2027; lớp là Active, Capacity 12, Brand là Small Wonder; lịch sử có dòng tạo với người tạo và thời điểm. | FR-004; FR-005; BR-006; BR-011; DATA-002 |
| AC-012 | Small Wonder Tampines đã có lớp dùng phòng Drama studio. | HQ Enrichment team tạo lớp ở centre này và mở gợi ý của Classroom; sau đó gõ “Hall 2” và Save. | Gợi ý có Drama studio; lớp được lưu với phòng Hall 2. | FR-004 |
| AC-013 | Học kỳ từ 01/12/2026 tới 31/12/2026. Hôm nay là thứ Hai 07/12/2026. | HQ Enrichment team mở form tạo lớp, chọn học kỳ và thứ Hai; sau đó nhập Start date 08/12/2026, End date 31/12/2026, Number of sessions 3. | Trước khi nhập, ba trường này trống. Sau khi nhập, lịch học là 14/12, 21/12, 28/12/2026. | FR-005; BR-006 |
| AC-014 | Form tạo Swimming như AC-011. | HQ Enrichment team nhập Number of sessions 8. | Ngày của buổi cuối là 27/01/2027. | FR-005; BR-006 |
| AC-015 | Term 1 · 2027 từ 04/01/2027 tới 12/03/2027; Public Holiday duy nhất trùng thứ Hai hoặc thứ Tư là 08/02/2027. Hôm nay là 23/12/2026. | HQ Enrichment team tạo lớp học thứ Hai và thứ Tư, Start date 04/01/2027, End date 12/03/2027, nhập 20 buổi; sau đó tắt Exclude public holidays. | Khi bật: 20 buổi, không có buổi 08/02/2027, buổi cuối là 15/03/2027. Khi tắt: 20 buổi, có buổi 08/02/2027, buổi cuối là 10/03/2027. | FR-005; BR-007; VAL-014 |
| AC-016 | Small Wonder Tampines có lớp Ballet ở phòng Studio 1, thứ Ba và thứ Năm, 09:00–10:00, từ 05/01/2027 tới 28/01/2027. | HQ Enrichment team tạo lớp Yoga ở Studio 1, thứ Ba và thứ Năm, Start date 05/01/2027, End date 28/01/2027, 8 buổi, giờ 09:30–10:30; sau đó đổi giờ thành 10:00–11:00. | Lần đầu không lưu, báo phòng đã có lớp Ballet vào 05/01/2027, 09:00–10:00. Sau khi đổi giờ thì lưu được. | FR-006; BR-008; VAL-013 |
| AC-017 | Khoản phí Mandarin tuition, đơn vị Session, có giá của brand Small Wonder là SGD 32 và giá của Small Wonder Tampines là SGD 30. | HQ Enrichment team tạo lớp ở Small Wonder Tampines và chọn khoản phí này. | Fee per session hiển thị SGD 30.00, không sửa được; không hiển thị ngày tra giá. | FR-007; BR-010 |
| AC-018 | Các khoản phí Global: Mandarin tuition (nhóm Enrichment, Session, Active), Art club (nhóm Enrichment, Session, Inactive), Monthly club (nhóm Enrichment, Month, Active), Drama term (nhóm Enrichment, Term, Active), School uniform (nhóm Resource, Item, Active). | HQ Enrichment team mở danh sách Fee item, chọn Mandarin tuition; sau đó đổi thành Monthly club. | Danh sách có Mandarin tuition, Monthly club, Drama term; không có Art club, School uniform. Tên trường giá đổi từ Fee per session thành Fee per month. | FR-007; BR-009 |
| AC-019 | Mandarin Explorers học thứ Ba, đã có đăng ký. Hôm nay là 13/01/2027. | HQ Enrichment team mở tab Overview, chọn Edit, đổi Weekdays thành thứ Năm và Save. | Centre, Level, Term, Start date, Fee item chỉ đọc; các buổi 05/01, 12/01/2027 giữ nguyên; buổi kế tiếp là 14/01/2027. | FR-008; BR-012 |
| AC-020 | Form Edit của Swimming đang mở, Description đã sửa. | HQ Enrichment team chọn Cancel. | Description của Swimming không đổi; lịch sử không có dòng mới. | FR-008; DATA-002 |
| AC-021 | Lớp Mandarin Explorers đã có đăng ký; Finance đã chuyển khoản phí của lớp sang Inactive. | HQ Enrichment team mở Edit, đổi Trainer và Save. | Fee item vẫn là khoản phí cũ và chỉ đọc; hiển thị “Khoản phí của lớp đã ngừng áp dụng nên không thêm được trẻ.”; Trainer mới được lưu. | FR-008; BR-012 |
| AC-022 | Art Studio là Active, có 3 trẻ đang học và đã có điểm danh. | HQ Enrichment team chọn Close class và xác nhận ngày 26/02/2027. | Art Studio là Closed; không có buổi sau 26/02/2027; điểm danh đã ghi còn nguyên; không có Edit, Add child, Import. | FR-009; BR-013 |
| AC-023 | Swimming chưa có đăng ký và chưa có điểm danh. | HQ Enrichment team chọn Delete và xác nhận. | Swimming không còn trong danh sách; lịch sử chung có dòng xóa. | FR-010; BR-014 |
| AC-024 | Hôm nay là 23/12/2026. Centre có Term 4 · 2026 kết thúc 11/12/2026 và Term 1 · 2027. | HQ Enrichment team mở danh sách Term khi tạo lớp. | Không có Term 4 · 2026; có Term 1 · 2027. | BR-004 |
| AC-025 | Khoản phí Music & movement ở Small Wonder Tampines có giá K1 là SGD 24, giá Nursery là SGD 22. | HQ Enrichment team tạo lớp ở centre này, chọn khoản phí này với Level K1, sau đó đổi thành Nursery, rồi đổi thành All levels. | Fee per session hiển thị SGD 24.00, sau đó SGD 22.00, cuối cùng là “Varies by child”. | BR-005; BR-010 |
| AC-026 | Small Wonder Tampines chỉ cung cấp Nursery, K1, K2. | HQ Enrichment team tạo lớp, chọn centre này và mở danh sách Level. | Danh sách có All levels, Nursery, K1, K2; chỉ chọn được một giá trị. | BR-005 |
| AC-027 | Small Wonder Tampines có level Nursery, K1, K2; Small Wonder Mountbatten không có Nursery. Form tạo lớp đang chọn Small Wonder Tampines, Level là Nursery. | HQ Enrichment team đổi Centre thành Small Wonder Mountbatten. | Level trở về trống; danh sách Level chỉ có All levels và các level của Small Wonder Mountbatten. | BR-005 |
| AC-028 | Form tạo Swimming như AC-011. | HQ Enrichment team nhập Number of sessions 22, Save rồi mở lại lớp. | Hiển thị 2 buổi sau 12/03/2027: 15/03/2027, 17/03/2027; lớp được lưu với 22 buổi; End date vẫn là 12/03/2027; Overview có Last session 17/03/2027. | BR-006; VAL-014 |
| AC-029 | Form ở AC-028 đang có Number of sessions 22, chưa lưu. | HQ Enrichment team chọn thêm thứ Sáu. | Number of sessions vẫn là 22; buổi cuối là 22/02/2027; không còn dòng buổi sau End date. | BR-006 |
| AC-030 | Hôm nay là 24/08/2026. Học kỳ có Public Holiday duy nhất là 02/09/2026. | HQ Enrichment team tạo lớp học thứ Hai, thứ Tư, thứ Sáu, Start date 31/08/2026, End date 11/09/2026, nhập 6 buổi. | Lớp có 6 buổi; buổi cuối là 14/09/2026; hiển thị ngày lễ được bỏ qua 02/09/2026; lưu được. | BR-007; VAL-014 |
| AC-031 | Như AC-016, giờ học của Yoga là 09:30–10:30. | HQ Enrichment team đổi Classroom thành Studio 2 và Save; ở lần tạo khác, để trống Classroom và Save. | Cả hai lần đều lưu được. | BR-008 |
| AC-032 | Term 1 · 2027 từ 04/01/2027 tới 12/03/2027. Lớp Ballet ở Studio 1 học thứ Ba, 09:00–10:00, End date 26/01/2027, có 2 buổi 05/01 và 12/01/2027. | HQ Enrichment team tạo lớp Yoga ở Studio 1, thứ Ba, 09:00–10:00, Start date 05/01/2027, End date 09/03/2027, 4 buổi; sau đó đổi Start date theo ngày được gợi ý. | Lần đầu không lưu, gợi ý bắt đầu từ 13/01/2027. Sau khi đổi thì lưu được; buổi đầu là 19/01/2027. | BR-008; VAL-013 |
| AC-033 | Khoản phí Dance club có giá riêng theo quốc tịch. | HQ Enrichment team chọn khoản phí này trên form tạo lớp. | Fee per session hiển thị “Varies by child”; lưu được. | BR-010 |
| AC-034 | Khoản phí Junior science chỉ có giá từ 01/02/2027. Hôm nay là 23/12/2026. | HQ Enrichment team chọn khoản phí này và Save. | Fee per session hiển thị “No effective price” kèm cảnh báo ở VAL-015; lớp vẫn được lưu. | BR-010; VAL-015 |
| AC-035 | Swimming có buổi cuối ngày 17/03/2027. | Xem trạng thái lớp ngày 17/03/2027 và ngày 18/03/2027. | Ngày 17/03/2027 là Active; ngày 18/03/2027 là Closed. | BR-011 |
| AC-036 | Mandarin Explorers có một đăng ký đã kết thúc. | HQ Enrichment team chọn Delete và xác nhận. | Lớp không bị xóa; hiển thị thông báo ở VAL-016. | BR-014; VAL-016 |
| AC-037 | Centre ở Singapore. Thời điểm hiện tại là 00:30 ngày 13/01/2027 ở Singapore, 23:30 ngày 12/01/2027 ở Việt Nam. | HQ Enrichment team ở Việt Nam chọn Close class. | Last day là 13/01/2027. | BR-015 |
| AC-038 | Form Create course đang mở. | HQ Enrichment team để trống Class name, Centre, Level, Trainer, Weekdays, Start date, End date, Number of sessions, Fee item và chọn Save. | Không lưu; “Trường này là bắt buộc.” hiển thị dưới từng trường trống. | VAL-002 |
| AC-039 | Small Wonder Tampines có lớp Swimming ở Term 1 · 2027. | HQ Enrichment team tạo lớp “swimming” ở cùng centre, cùng học kỳ; sau đó đổi Centre thành Small Wonder Bukit Timah. | Lần đầu không lưu, hiển thị “Lớp này đã có ở centre và học kỳ này.”; sau khi đổi Centre thì lưu được. | VAL-003 |
| AC-040 | Form Create course đã nhập đủ các trường khác. | HQ Enrichment team nhập Centre “abc”, Trainer “abc” và Save. | Không lưu; “Chọn một giá trị trong danh sách.” hiển thị dưới hai trường. | VAL-004 |
| AC-041 | Form Create course đã chọn Small Wonder Tampines. | HQ Enrichment team gõ Fee item “zzz” và Save. | Không lưu; hiển thị “Chọn một khoản phí hợp lệ.” | VAL-005 |
| AC-042 | Form Create course đã nhập đủ các trường khác. | HQ Enrichment team nhập Capacity 0, Number of sessions 0 và Save. | Không lưu; “Nhập số nguyên từ 1 trở lên.” hiển thị dưới hai trường. | VAL-006 |
| AC-043 | Mandarin Explorers có 5 trẻ đang học. | HQ Enrichment team sửa Capacity thành 4 và Save. | Không lưu; hiển thị “Sĩ số không được thấp hơn số trẻ đã đăng ký.” | VAL-007 |
| AC-044 | Form Create course đã nhập đủ các trường khác. | HQ Enrichment team nhập Start time 15:30, End time 15:30 và Save. | Không lưu; hiển thị “Giờ kết thúc phải sau giờ bắt đầu.” | VAL-008 |
| AC-045 | Term 1 · 2027 từ 04/01/2027 tới 12/03/2027. Hôm nay là 23/12/2026. | HQ Enrichment team nhập Start date 15/03/2027 và Save. | Không lưu; hiển thị “Ngày bắt đầu phải trong học kỳ đã chọn.” | VAL-009 |
| AC-046 | Term 1 · 2027 từ 04/01/2027 tới 12/03/2027; Start date là 01/02/2027. | HQ Enrichment team nhập End date 30/04/2027, sau đó nhập 05/01/2027. | Lần đầu hiển thị “Ngày kết thúc phải trong học kỳ đã chọn.”; lần sau hiển thị “Ngày kết thúc không được trước ngày bắt đầu.”; không lưu được. | VAL-010 |
| AC-047 | Học kỳ kết thúc thứ Năm 31/12/2026. Hôm nay là thứ Hai 28/12/2026. | HQ Enrichment team tạo lớp học thứ Hai, Start date 29/12/2026, End date 31/12/2026, nhập 1 buổi. | Không lưu; hiển thị “Không còn buổi nào. Chọn học kỳ hoặc thứ học khác.” | VAL-011 |
| AC-048 | Mandarin Explorers có 10 buổi từ 05/01/2027, đã điểm danh buổi 12/01/2027; Amira có Start date 26/01/2027. | HQ Enrichment team sửa Number of sessions thành 1, sau đó thành 3. | Cả hai lần không lưu; lần đầu hiển thị “Phải giữ mọi buổi đã điểm danh.”, lần sau hiển thị “Buổi cuối không được trước ngày bắt đầu của trẻ trong lớp.” | VAL-012 |
| AC-049 | Form Edit của Swimming đang mở, chưa sửa gì. | HQ Enrichment team chọn Save. | Form đóng, hiển thị “Không có thay đổi để lưu.”; lịch sử của lớp không có dòng mới. | VAL-017 |

## 6.3 BBA-207: US-003 - Đăng ký trẻ vào lớp Enrichment

### User Story

Là HQ Enrichment team, tôi muốn thêm trẻ vào lớp Enrichment và kết thúc khi trẻ thôi học lớp, để biết lớp có những trẻ nào, từ ngày nào và mỗi trẻ đã học bao nhiêu buổi.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-011 | Xem danh sách đăng ký của lớp; tìm kiếm, lọc danh sách. |
| FR-012 | Thêm một trẻ vào lớp với ngày bắt đầu. |
| FR-013 | Nhập danh sách trẻ vào lớp từ file hoặc dán dòng. |
| FR-014 | Sửa ngày bắt đầu, ngày kết thúc của đăng ký. |
| FR-015 | Kết thúc đăng ký của trẻ. |
| FR-016 | Xem lịch sử của đăng ký. |

### Functional Flow - Main

1\. Người dùng mở lớp, tab Students. Hệ thống hiển thị danh sách đăng ký của lớp (FR-011, BR-016, BR-017).
2\. Người dùng chọn Add child, chọn trẻ và ngày bắt đầu rồi chọn Save (FR-012, BR-018, BR-019).
3\. Hệ thống kiểm tra trùng và sĩ số (BR-020, BR-021, VAL-022).
4\. Hệ thống lưu đăng ký, hiển thị trẻ trong danh sách của lớp và ghi lịch sử (FR-016, BR-023).

### Functional Flow - Alternative

1\. Người dùng chọn Import, tải file hoặc dán dòng, xem trước rồi chọn Import. Hệ thống thêm các trẻ ở dòng hợp lệ, bỏ qua dòng lỗi (FR-013, BR-022).
2\. Người dùng chọn Edit, sửa đăng ký rồi chọn Save. Hệ thống lưu và ghi lịch sử (FR-014, FR-016).
3\. Người dùng chọn End enrolment, nhập ngày kết thúc và xác nhận. Hệ thống kết thúc đăng ký (FR-015, BR-024).
4\. Trẻ có ngày rời centre từ hôm nay trở đi. Hệ thống cảnh báo và vẫn cho lưu (VAL-024).

### Functional Flow - Exceptions

1\. Thiếu trường bắt buộc hoặc giá trị không hợp lệ. Hệ thống không lưu và báo lỗi tại trường (VAL-018, VAL-027).
2\. Trẻ không đủ điều kiện, ngày bắt đầu không hợp lệ, trẻ đã có trong lớp hoặc lớp hết chỗ. Hệ thống không lưu và báo lỗi (VAL-020, VAL-021, VAL-022, VAL-023).
3\. Dòng nhập có lỗi. Hệ thống báo lỗi tại dòng và không nhập dòng đó (VAL-025).
4\. Danh sách không có dòng hợp lệ hoặc file không đọc được. Hệ thống không nhập dòng nào (VAL-026).
5\. Khoản phí của lớp không còn hợp lệ. Hệ thống không thêm, không nhập trẻ và báo lỗi (VAL-019).
6\. Không có đăng ký khớp tìm kiếm, bộ lọc. Hệ thống hiển thị danh sách trống (VAL-001).
7\. Người dùng chọn Save nhưng không sửa gì. Hệ thống không lưu và hiển thị thông báo (VAL-017).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-016 | Chỉ HQ Enrichment team và HQ Admin thêm, nhập, sửa, kết thúc đăng ký, tại tab Students của lớp. |
| BR-017 | Chỉ thêm, nhập, sửa, kết thúc đăng ký khi lớp Active. Trẻ đã nghỉ lớp hoặc đã học xong lớp chỉ xem được, menu chỉ còn View. Thêm trẻ có hiệu lực ngay, không qua bước duyệt. |
| BR-018 | Chỉ thêm được trẻ cùng brand, cùng centre với lớp và chưa rời centre. Lớp chọn một level thì trẻ phải cùng level với lớp. Lớp chọn All levels thì nhận trẻ ở mọi level. |
| BR-019 | Ngày bắt đầu nằm trong thời gian học của lớp và không sau ngày rời centre của trẻ. Ngày bắt đầu không cần trùng thứ học: lớp học thứ Ba, trẻ bắt đầu thứ Tư 06/01 thì buổi đầu tiên của trẻ là thứ Ba 12/01. |
| BR-020 | Trẻ chưa bắt đầu, đang học hoặc tạm nghỉ đều giữ một chỗ. Số trẻ giữ chỗ không vượt sĩ số tối đa vào bất kỳ ngày nào. Ví dụ: lớp tối đa 12 có 10 trẻ đang học, 1 trẻ tạm nghỉ, 1 trẻ tuần sau bắt đầu thì lớp đã hết chỗ. |
| BR-021 | Một trẻ học được nhiều lớp cùng lúc. Trẻ đã nghỉ một lớp vẫn thêm lại được vào lớp đó, với ngày bắt đầu sau ngày kết thúc cũ. Lần học trước giữ nguyên trong danh sách. |
| BR-022 | Danh sách nhập có ba cột theo thứ tự Child ID, Class name, Start date. Class name phải trùng tên lớp đang mở, không phân biệt chữ hoa, chữ thường. Mỗi dòng được kiểm tra như khi thêm từng trẻ; sĩ số tính cả các dòng hợp lệ phía trên. Dòng hợp lệ được nhập, dòng lỗi không được nhập. Ví dụ: file có 10 dòng, 1 dòng sai thì nhập 9 dòng. |
| BR-023 | Trạng thái của trẻ trong lớp gồm: Not start, Inprocess, Withdrawn, Temporary withdrawal, Finished. Withdrawn là trẻ đã rút khỏi lớp. |
| BR-024 | End date là ngày học cuối của trẻ trong lớp này, do người dùng nhập khi trẻ nghỉ lớp. Trẻ còn học trong ngày đó; từ ngày sau, trẻ có trạng thái Withdrawn. Ví dụ: End date 26/01 thì trẻ còn học buổi 26/01 và không còn trong buổi 02/02. Trẻ không có End date thì học tới buổi cuối của lớp hoặc tới ngày đóng lớp. Điểm danh đã ghi được giữ nguyên. |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-018 | Thiếu Child hoặc Start date khi thêm; thiếu Start date khi sửa; thiếu End date khi kết thúc đăng ký. | Không lưu. Hiển thị dưới trường: “Trường này là bắt buộc.” |
| VAL-019 | Khoản phí của lớp không còn trong danh sách ở BR-009 khi thêm hoặc nhập trẻ. | Không lưu. Lớp chưa có đăng ký và điểm danh thì hiển thị: “Chọn một khoản phí đang hoạt động cho lớp trước khi thêm trẻ.” Lớp đã có đăng ký hoặc điểm danh thì hiển thị: “Khoản phí của lớp đã ngừng áp dụng nên không thêm được trẻ.” |
| VAL-020 | Trẻ không đủ điều kiện ở BR-018. | Không lưu. Hiển thị: “Kiểm tra centre, brand và level của trẻ.” |
| VAL-021 | Ngày bắt đầu hoặc ngày kết thúc ngoài thời gian học của lớp; ngày bắt đầu sau ngày rời centre; không có buổi nào từ ngày bắt đầu tới ngày kết thúc hoặc ngày rời centre của trẻ. | Không lưu. Hiển thị theo lỗi: “Chọn ngày trong thời gian học của lớp.”, “Ngày bắt đầu không được sau ngày học cuối của trẻ ở centre.”, “Không có buổi học nào trong khoảng ngày này.” |
| VAL-022 | Khoảng đăng ký trùng ít nhất một ngày với một đăng ký khác của cùng trẻ trong cùng lớp, kể cả ngày kết thúc của đăng ký đó. | Không lưu. Hiển thị: “Trẻ đã có trong lớp này.” |
| VAL-023 | Số trẻ giữ chỗ vượt sĩ số tối đa. | Không lưu. Hiển thị: “Lớp không còn chỗ trong khoảng ngày này.” |
| VAL-024 | Trẻ có ngày rời centre từ hôm nay trở đi. | Cảnh báo, vẫn cho lưu. Hiển thị: “{Tên trẻ} sẽ rời centre ngày {ngày}. Chỉ thêm trẻ nếu gia đình vẫn muốn cho trẻ học tới ngày đó.” |
| VAL-025 | Dòng nhập có mã trẻ không tồn tại, mã trẻ lặp trong danh sách, thiếu Class name, Class name khác tên lớp đang mở, Start date sai định dạng YYYY-MM-DD, hoặc vi phạm VAL-020, VAL-021, VAL-022, VAL-023. | Không nhập dòng đó. Hiển thị tại dòng theo lỗi: “Không tìm thấy mã trẻ.”, “Mã trẻ bị lặp.”, “Thiếu tên lớp.”, “Tên lớp không trùng với lớp đang mở.”, “Dùng định dạng YYYY-MM-DD.” hoặc thông báo của VAL tương ứng. |
| VAL-026 | Danh sách không có dòng hợp lệ; file không đọc được. | Nút Import tắt, không nhập dòng nào. Hiển thị: “Không có dòng hợp lệ để nhập.” hoặc “Không đọc được file. Dùng file CSV, TXT hoặc XLSX.” |
| VAL-027 | Ngày kết thúc trước ngày bắt đầu. | Không lưu. Hiển thị: “Ngày kết thúc không được trước ngày bắt đầu.” |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-207: UI-US-003-01 - Class students | Tab Students của lớp |
| BBA-207: UI-US-003-02 - Add child / Edit enrolment | Nút Add child; ⋯ › Edit |
| BBA-207: UI-US-003-03 - End enrolment | ⋯ › End enrolment |
| BBA-207: UI-US-003-04 - Import students | Nút Import |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| **Tab Students** |  |  |  |  |  |
| Students (số trẻ / sĩ số) | Text | — | — | BR-020 | Số trẻ giữ chỗ trên sĩ số tối đa. Bảng có cả trẻ đã nghỉ lớp nên số dòng nhiều hơn số trẻ giữ chỗ. |
| Add child / Import | Nút | — | Lớp Active, có quyền | BR-016; BR-017 | Mở form Add child hoặc Import students. |
| Tìm kiếm | Ô tìm kiếm | — | Trống | FR-011 | Tìm theo tên trẻ, mã trẻ. |
| Bộ lọc Status | Chọn | — | All | FR-011 | Lọc theo năm trạng thái ở BR-023. |
| Bảng đăng ký | Bảng | — | Tên trẻ A–Z | FR-011; BR-023 | Cột: Child name (kèm mã trẻ), Main class, Start date, End date, Sessions attended in class, Status, Actions. |
| Actions | Menu | — | Theo quyền và trạng thái | BR-016; BR-017 | View, Edit, End enrolment. Trẻ đã nghỉ lớp hoặc học xong chỉ có View. |
| Enrolment details | Hộp chi tiết | — | — | FR-016 | Mở khi chọn tên trẻ hoặc ⋯ › View: Child ID, Main class, Home centre, Class, Schedule, Start date, End date, Status; Change log; nút Close, Edit. |
| **Form Add child, Edit enrolment, End enrolment** |  |  |  |  |  |
| Class name / Centre | Text | — | Lớp đang mở | FR-012 | Chỉ đọc. |
| Child | Chọn, có tìm kiếm | Có | Trống | BR-018; VAL-018; VAL-020 | Chỉ đọc khi sửa. |
| Start date | Ngày | Có | Hôm nay, hoặc ngày của buổi đầu nếu lớp chưa bắt đầu | BR-019; VAL-018; VAL-021 | Ngày trẻ bắt đầu học lớp này. |
| End date | Ngày | Có khi kết thúc đăng ký | Trống | BR-024; VAL-018; VAL-021; VAL-027 | Ngày học cuối của trẻ trong lớp. Không có trên form thêm. |
| End enrolment | Hộp xác nhận | — | Hiện khi đăng ký chưa kết thúc | FR-015; BR-024 | Tên trẻ, lớp, End date; nút Cancel, Confirm. |
| **Form Import students** |  |  |  |  |  |
| Download CSV template | Liên kết | — | — | BR-022 | File mẫu có ba cột ở BR-022. |
| File / Paste rows | Tải file, văn bản nhiều dòng | Có một trong hai | Trống | VAL-025; VAL-026 | Nhận CSV, TXT, XLSX (trang tính đầu tiên) hoặc dán dòng. |
| Preview | Bảng | — | Hiện khi có dữ liệu | VAL-024; VAL-025 | Cột: Child ID, Child, Start date, Result. Result là Ready, cảnh báo hoặc lỗi của dòng. |
| Import | Nút | — | Tắt khi không có dòng hợp lệ | FR-013; VAL-026 | Nhập các dòng hợp lệ vào lớp. |
| History | Danh sách | — | Mới nhất trước | FR-016 | Thêm, nhập, sửa, kết thúc, người thực hiện, thời điểm. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-003 | Lưu đăng ký theo mã trẻ và mã lớp: ngày bắt đầu, ngày kết thúc, trạng thái. Ghi lịch sử mỗi lần thêm, nhập, sửa, kết thúc: người thực hiện, thời điểm, giá trị cũ, giá trị mới. |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-050 | Ethan học K1 ở Small Wonder Tampines. Mandarin Explorers ở centre này học thứ Ba 15:30–16:15, Active. Hôm nay là 04/01/2027. | HQ Enrichment team thêm Ethan vào lớp, Start date 05/01/2027 và Save. | Tab Students có Ethan với Start date 05/01/2027; ⋯ › View của Ethan có dòng lịch sử thêm đăng ký. | FR-011; FR-012; FR-016; DATA-003 |
| AC-051 | Lớp có trẻ đang học và trẻ đã rút khỏi lớp. | HQ Enrichment team mở bộ lọc Status, chọn Withdrawn. | Bộ lọc có đủ năm trạng thái ở BR-023; danh sách chỉ còn trẻ đã rút khỏi lớp. | FR-011; BR-023 |
| AC-052 | Mandarin Explorers · A đang mở, còn đủ chỗ. File có 10 dòng: 9 dòng hợp lệ, 1 dòng có Class name “Mandarin Explorers · B”. | HQ Enrichment team tải file lên và chọn Import. | Dòng sai báo “Tên lớp không trùng với lớp đang mở.”; 9 trẻ được thêm vào lớp; lịch sử có 9 dòng nhập. | FR-013; BR-022; VAL-025 |
| AC-053 | Đăng ký của Ethan có Start date 05/01/2027. | HQ Enrichment team chọn Edit, sửa Start date thành 12/01/2027 và Save. | Form chỉ có Start date, End date; Start date là 12/01/2027; lịch sử có giá trị cũ 05/01/2027, giá trị mới 12/01/2027. | FR-014; FR-016 |
| AC-054 | Đăng ký của Ethan bắt đầu 05/01/2027 và đã có điểm danh. Mandarin Explorers học thứ Ba. | HQ Enrichment team chọn End enrolment, End date 26/01/2027 và xác nhận. | Buổi 26/01/2027 còn Ethan, buổi 02/02/2027 không còn; từ 27/01/2027 Status là Withdrawn; điểm danh đã ghi còn nguyên. | FR-015; BR-023; BR-024 |
| AC-055 | Lớp đã có trẻ; khoản phí của lớp đã bị Finance chuyển sang Inactive. | HQ Enrichment team thêm một trẻ vào lớp. | Không lưu; hiển thị “Khoản phí của lớp đã ngừng áp dụng nên không thêm được trẻ.” | BR-012; VAL-019 |
| AC-056 | Enrichment Trainer của lớp, rồi người dùng chỉ có quyền xem mở tab Students của một lớp Active. | Hai người dùng xem danh sách trẻ. | Cả hai không có Add child, Import, Edit, End enrolment. | BR-016 |
| AC-057 | Ethan đã rút khỏi lớp Mandarin Explorers ngày 26/01/2027. Hôm nay là 27/01/2027. | HQ Enrichment team mở menu ⋯ ở dòng của Ethan. | Menu chỉ có View. | BR-017 |
| AC-058 | Hana học K1 ở Small Wonder Bukit Timah; ở Small Wonder Tampines, Chloe học Nursery, Ethan học K1. Swimming là lớp K1 ở Small Wonder Tampines. | HQ Enrichment team mở danh sách Child của lớp Swimming. | Có Ethan; không có Hana, không có Chloe. | BR-018 |
| AC-059 | Art club là lớp All levels ở Small Wonder Tampines. Chloe học Nursery, Ethan học K1 ở centre này. | HQ Enrichment team thêm Chloe, sau đó nhập danh sách có Ethan. | Cả hai trẻ được thêm vào lớp. | BR-018 |
| AC-060 | Noah đã thôi học ở centre. | HQ Enrichment team tìm Noah trong Add child. | Không có Noah trong danh sách chọn. | BR-018 |
| AC-061 | Sophia có ngày rời centre 31/01/2027. Hôm nay là 04/01/2027. | HQ Enrichment team thêm Sophia vào Mandarin Explorers với Start date 02/02/2027; sau đó đổi thành 05/01/2027. | Khi chọn Sophia, hiển thị cảnh báo ở VAL-024; Start date 02/02/2027 không lưu, hiển thị “Ngày bắt đầu không được sau ngày học cuối của trẻ ở centre.”; Start date 05/01/2027 lưu được. | BR-019; VAL-021; VAL-024 |
| AC-062 | Mandarin Explorers có buổi cuối ngày 09/03/2027. | HQ Enrichment team thêm Amira với Start date 10/03/2027. | Không lưu; hiển thị “Chọn ngày trong thời gian học của lớp.” | BR-019; VAL-021 |
| AC-063 | Mandarin Explorers học thứ Ba. Hôm nay là 04/01/2027. | HQ Enrichment team thêm Zara với Start date thứ Tư 06/01/2027. | Lưu được; buổi đầu tiên có Zara là 12/01/2027. | BR-019 |
| AC-064 | Swimming có Capacity 3, có Ethan và Noah đang học, Rayyan tuần sau bắt đầu. | HQ Enrichment team thêm Amira, Start date sau ngày bắt đầu của Rayyan. | Không lưu; hiển thị “Lớp không còn chỗ trong khoảng ngày này.” | BR-020; VAL-023 |
| AC-065 | Ethan đang học Mandarin Explorers. | HQ Enrichment team thêm Ethan vào lớp Speech & Drama. | Tab Students của cả hai lớp đều có Ethan. | BR-021 |
| AC-066 | Ethan đã rời lớp Mandarin Explorers ngày 26/01/2027. | HQ Enrichment team thêm Ethan vào lại lớp này, Start date 02/03/2027. | Ethan có thêm một dòng mới; dòng cũ giữ End date 26/01/2027. | BR-021 |
| AC-067 | Lớp chỉ còn 1 chỗ. File có 2 trẻ đủ điều kiện. | HQ Enrichment team tải file lên và chọn Import. | Dòng thứ hai báo “Lớp không còn chỗ trong khoảng ngày này.”; chỉ trẻ ở dòng thứ nhất được thêm. | BR-022; VAL-025 |
| AC-068 | File có một dòng hợp lệ của Sophia, trẻ có ngày rời centre 31/01/2027. | HQ Enrichment team tải file lên và chọn Import. | Dòng có cảnh báo ở VAL-024; nhập được. | BR-022; VAL-024 |
| AC-069 | Form Add child đã chọn trẻ; form End enrolment của Ethan đang mở. | HQ Enrichment team để trống Start date ở form thứ nhất, End date ở form thứ hai và chọn Save, Confirm. | Cả hai không lưu; “Trường này là bắt buộc.” hiển thị dưới trường trống. | VAL-018 |
| AC-070 | Lớp K1 ở Small Wonder Tampines. Hana học K1 ở Small Wonder Bukit Timah; Chloe học Nursery ở Small Wonder Tampines. | HQ Enrichment team nhập danh sách có Hana và Chloe vào lớp này. | Dòng của Hana và dòng của Chloe báo “Kiểm tra centre, brand và level của trẻ.” và không được nhập. | VAL-020; VAL-025 |
| AC-071 | Mandarin Explorers học thứ Ba. Sophia có ngày rời centre 31/01/2027. | HQ Enrichment team thêm Sophia với Start date thứ Tư 27/01/2027. | Không lưu; hiển thị “Không có buổi học nào trong khoảng ngày này.” | VAL-021 |
| AC-072 | Ethan có đăng ký trong lớp Mandarin Explorers, End date 26/01/2027. | HQ Enrichment team nhập danh sách có Ethan với Start date 2027-01-26. | Dòng của Ethan báo “Trẻ đã có trong lớp này.” và không được nhập. | VAL-022 |
| AC-073 | File có dòng 1 mã trẻ không tồn tại, dòng 2 thiếu Class name, dòng 3 có Start date 05/01/2027. | HQ Enrichment team tải file lên. | Ba dòng lần lượt báo “Không tìm thấy mã trẻ.”, “Thiếu tên lớp.”, “Dùng định dạng YYYY-MM-DD.”; hiển thị “Không có dòng hợp lệ để nhập.”; nút Import tắt. | VAL-025; VAL-026 |
| AC-074 | File có hai dòng cùng một mã trẻ hợp lệ. | HQ Enrichment team tải file lên và chọn Import. | Dòng thứ hai báo “Mã trẻ bị lặp.”; trẻ được thêm một lần theo dòng thứ nhất. | VAL-025 |
| AC-075 | Form Import đang mở. | HQ Enrichment team tải lên một file PDF. | Không có dòng nào được đọc; hiển thị “Không đọc được file. Dùng file CSV, TXT hoặc XLSX.” | VAL-026 |
| AC-076 | Đăng ký của Ethan bắt đầu 05/01/2027. | HQ Enrichment team kết thúc đăng ký với End date 04/01/2027. | Không lưu; hiển thị “Ngày kết thúc không được trước ngày bắt đầu.” | VAL-027 |

## 6.4 BBA-208: US-004 - Điểm danh Enrichment theo buổi

### User Story

Là Enrichment Trainer, tôi muốn điểm danh trẻ theo từng buổi của lớp mình và biết mỗi trẻ đã học bao nhiêu buổi, để theo dõi việc học của trẻ ở lớp Enrichment.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-017 | Chọn buổi của lớp theo tháng và xem danh sách trẻ của buổi. |
| FR-018 | ==Điểm danh Present, Absent hoặc On leave cho từng trẻ của buổi; lưu được khi còn trẻ chưa điểm danh.== |
| FR-019 | Điểm danh hàng loạt cả buổi với một kết quả Present, Absent hoặc On leave (Mark all as). |
| FR-020 | Tự điền On leave cho trẻ có đơn nghỉ đã duyệt vào ngày của buổi. |
| FR-021 | Sửa điểm danh đã lưu. |
| FR-022 | Xem lịch sử điểm danh của buổi. |
| FR-023 | Hiển thị tổng số buổi đã học của từng trẻ trong lớp. |

### Functional Flow - Main

1\. Enrichment Trainer mở lớp, tab Attendance, chọn tháng và buổi. Hệ thống hiển thị danh sách trẻ của buổi, trạng thái của trẻ trong lớp; trẻ có đơn nghỉ đã duyệt là On leave (FR-017, FR-020, BR-025, BR-026, BR-027, BR-029).
2\. Enrichment Trainer chọn Take attendance, chọn Mark all as Present, đổi từng trẻ vắng thành Absent rồi chọn Save (FR-018, FR-019, BR-028, BR-030).
3\. Hệ thống lưu điểm danh vào luồng Enrichment, cập nhật tổng số buổi đã học và ghi lịch sử (FR-022, FR-023, BR-032, BR-033).

### Functional Flow - Alternative

1\. ==Enrichment Trainer chỉ chọn kết quả cho một hoặc vài trẻ rồi chọn Save. Các trẻ còn lại vẫn là Not Marked (FR-018, BR-028).==
2\. Trẻ có đơn nghỉ đã duyệt vẫn tới học. Enrichment Trainer đổi On leave thành Present (FR-018, BR-029).
3\. Trong giờ học, Enrichment Trainer chọn Edit attendance ở buổi đã điểm danh, sửa, nhập lý do rồi chọn Save (FR-021, BR-031).
4\. Sau giờ học, HQ Enrichment team hoặc HQ Admin sửa điểm danh theo cùng các bước (FR-021, BR-025).
5\. ==Hết giờ học mà còn trẻ chưa điểm danh, hoặc có trẻ được thêm muộn. Enrichment Trainer điểm danh các trẻ đó; trẻ đã điểm danh chỉ xem (FR-018, BR-025, BR-028).==
6\. Enrichment Trainer chọn Cancel. Điểm danh giữ nguyên (FR-018, FR-021).

### Functional Flow - Exceptions

1\. ==Người dùng chọn Save khi chưa điểm danh trẻ nào. Hệ thống không lưu và báo lỗi (VAL-030).==
2\. Thiếu lý do khi sửa điểm danh. Hệ thống không lưu và báo lỗi (VAL-031).
3\. ==Người dùng đổi kết quả đã lưu về Not Marked. Hệ thống không lưu và báo lỗi (VAL-032).==
4\. Buổi chưa tới ngày học. Hệ thống không cho điểm danh (VAL-029).
5\. Enrichment Trainer sửa điểm danh sau giờ học. Hệ thống không lưu và báo lỗi (VAL-033).
6\. Tháng không có buổi hoặc buổi không có trẻ. Hệ thống hiển thị thông báo, không có thao tác điểm danh (VAL-028).
7\. Người dùng chọn Save nhưng không sửa gì. Hệ thống không lưu và hiển thị thông báo (VAL-017).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-025 | ==Enrichment Trainer điểm danh lớp từ đầu ngày học. Trong giờ học, Enrichment Trainer điểm danh và sửa được mọi trẻ. Hết giờ học, Enrichment Trainer chỉ điểm danh được các trẻ chưa có kết quả, mỗi trẻ một lần; trẻ đã có kết quả thì chỉ xem. Ví dụ: buổi có 4 trẻ, trong giờ đã điểm danh 2 trẻ; hết giờ thì giáo viên chỉ điểm danh được 2 trẻ còn lại. HQ Enrichment team và HQ Admin điểm danh, sửa điểm danh của mọi lớp, kể cả sau giờ học. Người dùng chỉ có quyền xem không điểm danh.== |
| BR-026 | Buổi của lớp lấy theo lịch đã lưu của lớp ở BR-006, BR-007, BR-012, BR-013. Lớp bật Exclude public holidays không có buổi vào ngày lễ; buổi được dời hiển thị ở ngày mới. |
| BR-027 | ==Danh sách điểm danh của một buổi gồm các trẻ có trong lớp vào ngày của buổi đó, theo ngày bắt đầu của từng trẻ. Ví dụ: buổi 24/12 lớp có 3 trẻ; ngày 30/12 thêm 1 trẻ bắt đầu học 31/12 thì buổi 31/12 có 4 trẻ, mở lại buổi 24/12 vẫn là 3 trẻ. Trẻ đang tạm nghỉ ở centre vẫn có trong danh sách, với Status là Temporary withdrawal, nhưng không bắt buộc điểm danh. Trẻ Withdrawn không có trong các buổi sau ngày rút khỏi lớp. Status là trạng thái của trẻ trong lớp vào ngày của buổi, theo BR-023.== |
| BR-028 | ==Mỗi trẻ trong buổi có một kết quả điểm danh: Not Marked, Present, Absent hoặc On leave, cùng tên với điểm danh ở centre. Not Marked là chưa điểm danh. Nhãn Taken hoặc Not taken của buổi nằm cạnh ô chọn Session ở tab Attendance: đã lưu đủ kết quả của mọi trẻ là Taken, còn thiếu là Not taken; trẻ đang tạm nghỉ không tính vào điều kiện này. Khi mới điểm danh một phần, cạnh nhãn có số trẻ đã điểm danh trên số trẻ phải điểm danh, ví dụ 2 / 4. Thêm trẻ vào lớp với ngày bắt đầu trước một buổi đã điểm danh thì buổi đó trở về Not taken, kết quả đã lưu của các trẻ khác giữ nguyên.== |
| BR-029 | ==Present là trẻ có mặt; Absent là trẻ vắng; On leave là trẻ nghỉ có phép. Trẻ có đơn nghỉ đã duyệt vào ngày của buổi thì hệ thống tự điền On leave; người điểm danh đổi được sang kết quả khác trước khi lưu. Chọn Save thì On leave tự điền được lưu cùng các trẻ khác. Đơn nghỉ được duyệt sau khi đã lưu điểm danh thì kết quả đã lưu giữ nguyên.== |
| BR-030 | ==Mark all as đặt một kết quả cho mọi trẻ của buổi, trừ: trẻ có đơn nghỉ đã duyệt là On leave; trẻ đang tạm nghỉ giữ nguyên; trẻ bị khóa theo BR-025 giữ nguyên. Ví dụ: buổi có 9 trẻ, 2 trẻ có đơn nghỉ, 1 trẻ tạm nghỉ; chọn Present thì 6 trẻ là Present, 2 trẻ là On leave, trẻ tạm nghỉ vẫn là Not Marked.== |
| BR-031 | ==Sửa kết quả đã lưu của một trẻ phải có lý do, kể cả khi HQ Enrichment team hoặc HQ Admin sửa. Điểm danh lần đầu cho trẻ chưa có kết quả thì không cần lý do. Kết quả đã lưu không đổi về Not Marked được.== |
| BR-032 | Điểm danh Enrichment lưu trong luồng Enrichment riêng, không tính vào điểm danh của centre. |
| BR-033 | Tổng số buổi đã học của trẻ = số buổi đã lưu có kết quả Present của trẻ trong lớp, tính tới hôm nay. Absent, On leave và Not Marked không được tính. Tổng không phụ thuộc tháng đang xem, giống nhau ở tab Students và tab Attendance. Sửa kết quả thì tổng tính lại theo giá trị mới. |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-028 | Tháng đang chọn không có buổi; buổi đang chọn không có trẻ. | Không có thao tác điểm danh. Hiển thị: “Không có buổi học trong tháng này.” hoặc “Không có trẻ trong buổi này.” |
| VAL-029 | Buổi có ngày học sau hôm nay. | Không mở điểm danh. Hiển thị: “Chưa tới ngày học của buổi này.” |
| VAL-030 | ==Save khi chưa điểm danh trẻ nào và buổi chưa có kết quả nào được lưu.== | ==Không lưu. Hiển thị: “Điểm danh ít nhất một trẻ.”== |
| VAL-031 | ==Sửa kết quả đã lưu nhưng chưa nhập lý do.== | Không lưu. Hiển thị: “Nhập lý do sửa điểm danh.” |
| VAL-032 | ==Đổi kết quả đã lưu của một trẻ về Not Marked.== | ==Không lưu. Hiển thị dưới trẻ đó: “Chọn một giá trị trong danh sách.”== |
| VAL-033 | ==Enrichment Trainer lưu thay đổi của kết quả đã lưu sau giờ kết thúc buổi học.== | Không lưu. Hiển thị: “Đã hết giờ học. Liên hệ HQ để sửa điểm danh.” |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-208: UI-US-004-01 - Class attendance | Tab Attendance của lớp |
| BBA-208: UI-US-004-02 - Session register | Nút Take attendance hoặc Edit attendance |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| **Tab Attendance** |  |  |  |  |  |
| Month | Chọn tháng | — | Tháng hiện tại | FR-017; VAL-028 | Lọc danh sách buổi. |
| Session | Chọn | — | Buổi gần nhất không sau hôm nay trong tháng; không có thì buổi đầu tháng | FR-017; BR-026 | Ngày và khung giờ của buổi. |
| Trạng thái buổi | Nhãn | — | Not taken | BR-028 | ==Not taken hoặc Taken, nằm cạnh ô Session. Khi mới điểm danh một phần thì có thêm số trẻ đã điểm danh, ví dụ 2 / 4.== |
| Bảng trẻ của buổi | Bảng | — | Tên trẻ A–Z | FR-020; BR-027; BR-028; BR-033 | Cột: Child name (kèm dị ứng của trẻ, chữ đỏ), Main class, Status, Sessions attended in class, Attendance. Trẻ chưa có kết quả thì Attendance là Not Marked, hoặc On leave khi có đơn nghỉ đã duyệt. |
| Take attendance / Edit attendance | Nút | — | Theo quyền, ngày học và trạng thái buổi | BR-025; VAL-029 | Mở form điểm danh của buổi. Take attendance hiện khi buổi Not taken, Edit attendance hiện khi buổi Taken. Edit attendance ẩn với Enrichment Trainer sau giờ học. |
| **Form Session register** |  |  |  |  |  |
| Class / Session | Text | — | Buổi đang chọn | FR-018 | Tên lớp; ngày và khung giờ. Chỉ đọc. |
| Students | Bảng | — | Tên trẻ A–Z | FR-018 | Số trẻ của buổi; Child name (kèm dị ứng), Main class, Status, Attendance. |
| Attendance | Chọn một | — | ==Kết quả đã lưu; Not Marked; On leave khi có đơn nghỉ đã duyệt== | ==BR-025; BR-028; BR-029; VAL-030; VAL-032== | ==Not Marked, Present, Absent, On leave. Chọn cho từng trẻ; trẻ để Not Marked thì điểm danh sau. Chỉ đọc với Enrichment Trainer khi đã hết giờ học và trẻ đã có kết quả.== |
| Mark all as | Chọn một | — | Trống | FR-019; BR-030 | Present, Absent, On leave. Đặt một kết quả theo BR-030; đổi lại được từng trẻ trước khi lưu. |
| Reason for change | Văn bản nhiều dòng | ==Có khi sửa kết quả đã lưu== | Trống | BR-031; VAL-031 | ==Lý do sửa điểm danh. Hiện khi buổi có kết quả đã lưu mà người dùng sửa được.== |
| Cancel / Save | Nút | — | — | FR-018; FR-021 | Cancel không lưu; Save lưu điểm danh. |
| History | Danh sách | — | Mới nhất trước | FR-022 | Ở tab History của lớp: người điểm danh, người sửa, thời điểm, giá trị cũ, giá trị mới, lý do. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-004 | Lưu điểm danh theo mã lớp, mã buổi và mã đăng ký của trẻ trong luồng Enrichment: Present / Absent / On leave, người điểm danh, thời điểm. Ghi lịch sử mỗi lần sửa: người sửa, thời điểm, giá trị cũ, giá trị mới, lý do. |
| DATA-005 | Đọc từ lớp ở DATA-002: centre, trainer, ngày và giờ của các buổi, trạng thái Active / Closed, ngày đóng lớp. Đọc đơn nghỉ đã duyệt và thời gian tạm nghỉ của trẻ ở centre. |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-077 | Lớp Mandarin Explorers học thứ Ba 15:30–16:15. Hôm nay là 13/01/2027. | Mei Ling Chua mở tab Attendance, tháng 01/2027. | Session có 4 buổi: 05/01, 12/01, 19/01, 26/01/2027, giờ 15:30–16:15; buổi 12/01/2027 được chọn sẵn. | FR-017; BR-026; DATA-005 |
| AC-078 | Ethan học lớp Mandarin Explorers và có dị ứng sữa trong hồ sơ. | Mei Ling Chua mở một buổi có Ethan và form điểm danh của buổi đó. | Dưới tên Ethan hiển thị dị ứng sữa ở cả hai nơi. | FR-017; FR-018 |
| AC-079 | Buổi 12/01/2027 có 4 trẻ, chưa điểm danh. | Mei Ling Chua chọn Mark all as Present, đổi Noah thành Absent và Save. | Buổi là Taken; 3 trẻ Present, Noah Absent; tổng số buổi đã học của 3 trẻ tăng 1, của Noah không đổi; buổi 05/01/2027 không đổi; lịch sử có người điểm danh và thời điểm. | FR-018; FR-019; FR-022; FR-023; BR-028; DATA-004 |
| AC-080 | ==Buổi 19/01/2027 học 15:30–16:15, có 4 trẻ, chưa điểm danh. Thời điểm hiện tại là 15:40 cùng ngày.== | ==Mei Ling Chua chỉ chọn Ethan là Present rồi Save.== | ==Ethan là Present, tổng số buổi đã học của Ethan tăng 1; 3 trẻ còn lại là Not Marked; buổi là Not taken, 1 / 4 và vẫn có Take attendance.== | ==FR-018; BR-028== |
| AC-081 | Buổi 19/01/2027 có 4 trẻ, chưa điểm danh; Grace có đơn nghỉ đã duyệt ngày 19/01/2027. | Mei Ling Chua mở buổi, chọn Take attendance, chọn Mark all as Present rồi Save. | Trước khi điểm danh, Grace là On leave, 3 trẻ còn lại là Not Marked, buổi là Not taken. Sau khi lưu, 3 trẻ là Present, Grace là On leave, buổi là Taken; tổng số buổi đã học của Grace không đổi. | FR-019; FR-020; BR-028; BR-029; BR-030; BR-033 |
| AC-082 | Buổi 12/01/2027 học 15:30–16:15, đã lưu, Noah là Absent. Thời điểm hiện tại là 16:00 cùng ngày. | Mei Ling Chua đổi Noah thành Present, nhập lý do “Ghi nhầm” và Save. | Noah là Present; lịch sử có người sửa, thời điểm, Absent → Present, “Ghi nhầm”. | FR-021; FR-022; BR-031; DATA-004 |
| AC-083 | Buổi 12/01/2027 học 15:30–16:15, đã lưu điểm danh. Thời điểm hiện tại là 16:16 cùng ngày. | Mei Ling Chua, rồi HQ Enrichment team mở buổi này. | Mei Ling Chua không có Edit attendance; HQ Enrichment team có Edit attendance và sửa được. | FR-021; BR-025 |
| AC-084 | Amira có 4 buổi đã lưu trong lớp: Present, Present, Absent, On leave. | Mở tab Students và tab Attendance. | Tổng số buổi đã học của Amira là 2 ở cả hai tab. | FR-023; BR-033 |
| AC-085 | Art Studio đã đóng ngày 26/02/2027, còn buổi 19/02/2027 chưa điểm danh. Hôm nay là 01/03/2027. | Enrichment Trainer của lớp điểm danh đủ trẻ và Save, sau đó mở lại buổi; HQ Admin mở cùng buổi. | Điểm danh được lưu, buổi là Taken; Enrichment Trainer không có Edit attendance; HQ Admin có Edit attendance và sửa được. | BR-013; BR-025 |
| AC-086 | ==Mandarin Explorers học thứ Ba, buổi 19/01/2027 có 4 trẻ. Rayyan tạm nghỉ ở centre từ 18/01/2027 tới 24/01/2027. Hôm nay là 19/01/2027.== | ==Mei Ling Chua mở buổi 19/01/2027, chọn Mark all as Present và Save; sau đó mở buổi 26/01/2027.== | ==Buổi 19/01/2027 có Rayyan với Status là Temporary withdrawal, Attendance là Not Marked; 3 trẻ còn lại là Present; buổi là Taken. Buổi 26/01/2027 có Rayyan với Status là Inprocess.== | ==BR-023; BR-027; BR-028; BR-030== |
| AC-087 | Ethan rút khỏi Mandarin Explorers, End date 26/01/2027. | Mở buổi 26/01/2027 và buổi 02/02/2027. | Buổi 26/01/2027 có Ethan; buổi 02/02/2027 không có Ethan. | BR-024; BR-027 |
| AC-088 | Mandarin Explorers có buổi 12/01/2027 đã qua, chưa điểm danh. | HQ Enrichment team, HQ Admin, rồi người dùng chỉ có quyền xem mở buổi này. | HQ Enrichment team và HQ Admin có Take attendance; người dùng chỉ có quyền xem thì không. | BR-025 |
| AC-089 | Buổi 12/01/2027 học 15:30–16:15, chưa điểm danh. Thời điểm hiện tại là 17:00 cùng ngày. | Mei Ling Chua chọn Take attendance, điểm danh đủ trẻ và Save, sau đó mở lại buổi. | Điểm danh được lưu, buổi là Taken; Mei Ling Chua không có Edit attendance. | BR-025 |
| AC-090 | ==Buổi 12/01/2027 học 15:30–16:15, có 4 trẻ; trong giờ học Mei Ling Chua đã lưu Ethan là Present, Noah là Absent. Thời điểm hiện tại là 17:00 cùng ngày.== | ==Mei Ling Chua chọn Take attendance, chọn Mark all as Present và Save, sau đó mở lại buổi.== | ==Ethan và Noah chỉ đọc và giữ kết quả cũ; 2 trẻ còn lại là Present; buổi là Taken; Mei Ling Chua không có Edit attendance.== | ==BR-025; BR-030== |
| AC-091 | ==Như AC-090, trước khi Mei Ling Chua điểm danh bổ sung.== | ==HQ Enrichment team mở buổi, đổi Noah thành Present, chọn kết quả cho 2 trẻ còn lại, để trống lý do và Save; sau đó nhập lý do và Save.== | ==Lần đầu không lưu, hiển thị “Nhập lý do sửa điểm danh.” Lần sau lưu được; lịch sử có Absent → Present của Noah, lý do, người sửa và thời điểm.== | ==BR-025; BR-031; VAL-031== |
| AC-092 | ==Buổi 12/01/2027 học 15:30–16:15, đã lưu, 3 trẻ là Present. Ngày 13/01/2027, HQ Enrichment team thêm Zara vào lớp với Start date 12/01/2027.== | ==Mei Ling Chua mở buổi 12/01/2027, chọn Take attendance, chọn Zara là Present và Save.== | ==Trước khi lưu: buổi là Not taken, 3 / 4; Zara là Not Marked và chọn được; 3 trẻ kia là Present và chỉ đọc; không có ô Reason for change. Sau khi lưu: Zara là Present, buổi là Taken.== | ==BR-025; BR-028; BR-031== |
| AC-093 | Swimming học thứ Hai và thứ Tư, bật Exclude public holidays; End date 12/03/2027; ngày 08/02/2027 là Public Holiday khi tạo lớp. | Người dùng mở tab Attendance, tháng 02/2027, sau đó tháng 03/2027. | Tháng 02/2027 không có buổi 08/02/2027; tháng 03/2027 có buổi 15/03/2027. | BR-026 |
| AC-094 | Lớp học thứ Năm, buổi 24/12/2026 có 3 trẻ. Ngày 30/12/2026 lớp thêm 1 trẻ có Start date 31/12/2026. | Mở buổi 31/12/2026, sau đó mở lại buổi 24/12/2026. | Buổi 31/12/2026 có 4 trẻ; buổi 24/12/2026 có 3 trẻ. | BR-027 |
| AC-095 | Như AC-081; Grace vẫn tới học ngày 19/01/2027. | Mei Ling Chua đổi Grace từ On leave thành Present, điểm danh các trẻ còn lại và Save. | Grace là Present; tổng số buổi đã học của Grace tăng 1. | BR-029; BR-033 |
| AC-096 | Ethan có mặt ở centre ngày 12/01/2027 và Absent ở buổi Mandarin Explorers cùng ngày. | Xem điểm danh của centre ngày 12/01/2027. | Ethan có mặt; dữ liệu điểm danh của centre không đổi. | BR-032 |
| AC-097 | Buổi 12/01/2027 đã lưu, Amira là Present, tổng số buổi đã học là 3. | HQ Admin đổi Amira thành Absent, nhập lý do và Save. | Tổng số buổi đã học là 2; lịch học của lớp không đổi. | BR-033 |
| AC-098 | Buổi 12/01/2027 đã lưu. | HQ Admin chọn Edit attendance, nhập lý do, không đổi kết quả của trẻ nào và Save. | Form đóng, hiển thị “Không có thay đổi để lưu.”; lịch sử không có dòng mới. | VAL-017 |
| AC-099 | Swimming bắt đầu từ 04/01/2027. | Người dùng chọn tháng 12/2026. | Hiển thị “Không có buổi học trong tháng này.”; không có Take attendance. | VAL-028 |
| AC-100 | Mandarin Explorers có buổi 05/01/2027; mọi trẻ của lớp bắt đầu từ 12/01/2027. | Mei Ling Chua chọn buổi 05/01/2027. | Hiển thị “Không có trẻ trong buổi này.”; không có Take attendance. | VAL-028 |
| AC-101 | Hôm nay là 13/01/2027. | Mei Ling Chua, rồi HQ Admin chọn buổi 19/01/2027. | Cả hai không điểm danh được; hiển thị “Chưa tới ngày học của buổi này.” | VAL-029 |
| AC-102 | ==Buổi 19/01/2027 chưa có kết quả nào được lưu, không trẻ nào có đơn nghỉ.== | ==Mei Ling Chua chọn Take attendance, không chọn trẻ nào và Save.== | ==Không lưu; hiển thị “Điểm danh ít nhất một trẻ.”== | VAL-030 |
| AC-103 | Buổi 12/01/2027 đã lưu, đang trong giờ học. | Mei Ling Chua đổi Noah thành Present, để trống lý do và Save. | Không lưu; hiển thị “Nhập lý do sửa điểm danh.” | VAL-031 |
| AC-104 | ==Buổi 12/01/2027 đã lưu, Noah là Absent, đang trong giờ học.== | ==Mei Ling Chua đổi Noah về Not Marked, nhập lý do và Save.== | ==Không lưu; hiển thị “Chọn một giá trị trong danh sách.” dưới Noah.== | VAL-032 |
| AC-105 | ==Mei Ling Chua mở form Edit attendance lúc 16:10 của buổi học 15:30–16:15, đổi Noah từ Absent thành Present.== | Mei Ling Chua chọn Save lúc 16:16. | Không lưu; hiển thị “Đã hết giờ học. Liên hệ HQ để sửa điểm danh.” | VAL-033 |

# 7. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRS này |
|---|---|
| Lớp Enrichment (Course / Class) | Lớp ngoại khóa của một centre trong một học kỳ, cho một level hoặc mọi level, có thứ học, giờ học, trainer, phòng học, sĩ số và khoản phí. Trên màn hình, danh sách lớp nằm ở tab Courses. |
| Đăng ký (Enrolment) | Việc một trẻ học một lớp Enrichment từ ngày bắt đầu tới ngày kết thúc. |
| Buổi (Session) | Một lần học của lớp vào một ngày cụ thể. |
| Thời gian học của lớp | Từ ngày bắt đầu của lớp tới ngày của buổi cuối đã lưu. |
| Giáo viên | Enrichment Trainer phụ trách lớp. |
| Khoản phí (Fee item) | Khoản thu do Finance tạo ở Fees & Payments, có mã, nhóm, đơn vị và giá theo ngày hiệu lực. |
| Main class | Lớp chính của trẻ ở centre. |
| Not Marked / Present / Absent / On leave | Chưa điểm danh / có mặt / vắng / nghỉ có phép theo đơn nghỉ đã duyệt. |
| Taken / Not taken | ==Buổi đã lưu đủ kết quả của mọi trẻ, không tính trẻ đang tạm nghỉ / buổi còn trẻ chưa có kết quả.== |
| Luồng Enrichment | Dữ liệu điểm danh Enrichment, tách khỏi điểm danh của centre. |
