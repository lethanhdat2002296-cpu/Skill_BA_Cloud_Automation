**[FRS] Lớp Enrichment, đăng ký cho trẻ và điểm danh (BBA-210, BBA-207, BBA-208)**

Dự án: Busy Bees Asia CRM / SMS     Module: Learning › Enrichment

==Tính năng: Quản lý lớp Enrichment; đăng ký trẻ vào lớp; điểm danh Enrichment theo buổi==

Mã tài liệu: FRS-S7_BBA-210_BBA-207_BBA-208

==Phiên bản: 0.2     Trạng thái: Chờ xác nhận     Ngày: 23/12/2026==

Người soạn: Business Analysis     Người duyệt: Hai Nguyen     Xác nhận: BBA

# 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 23/12/2026 | Business Analysis | Tạo tài liệu cho BBA-210, BBA-207, BBA-208. | Chờ xác nhận |
| ==0.2== | ==23/12/2026== | ==Business Analysis== | ==Chuyển BBA-210 từ danh mục khóa sang quản lý lớp theo centre và học kỳ: lịch học, số buổi, học phí theo buổi, đóng lớp, lịch sử chung. BBA-207: đăng ký tại lớp, thêm nhập danh sách, giới hạn sĩ số, cảnh báo trẻ sắp rời centre, tổng số buổi đã học. BBA-208: thêm Trial, Make-up, điểm danh hàng loạt với bốn trạng thái. Bỏ: danh mục khóa dùng chung, Provider, Levels trên form, trạng thái Inactive, chọn khóa và khoản phí khi thêm trẻ, OQ-002.== | ==Chờ xác nhận== |

# 2. Mục tiêu và bối cảnh

==HQ Enrichment team quản lý lớp Enrichment của từng centre theo học kỳ: lịch học, giáo viên, sĩ số, học phí; đăng ký trẻ vào lớp. Enrichment Trainer điểm danh trẻ theo từng buổi của lớp mình phụ trách. Điểm danh Enrichment lưu riêng, không tính vào điểm danh của centre. Hồ sơ trẻ hiển thị các lớp Enrichment trẻ đã và đang học.==

# 3. Phạm vi

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| **Lớp Enrichment (BBA-210):** ==xem, tìm kiếm, lọc, tạo, sửa, đóng, xóa lớp; tính số buổi theo học kỳ; học phí theo trẻ; lịch sử từng lớp và lịch sử chung.==<br>**Đăng ký trẻ (BBA-207):** ==thêm từng trẻ, nhập danh sách trẻ, sửa, kết thúc đăng ký; trạng thái đăng ký; hiển thị trong hồ sơ trẻ.==<br>**Điểm danh (BBA-208):** ==chọn buổi theo tháng, điểm danh Present / Absent / Trial / Make-up từng trẻ hoặc hàng loạt, sửa điểm danh, tổng số buổi đã học, lịch sử.== | ==Nhận trẻ ngoài lớp vào học thử; xếp lịch bù, đếm và trừ số buổi cần bù (OQ-001).==<br>==Tạo khoản phí theo kỳ và chuyển sang tạo hóa đơn (BBA-209).==<br>==Khai báo năm học và học kỳ.==<br>==Dời một buổi; xuất danh sách; đăng ký từ Parents App.== |

# 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| HQ Enrichment team | ==Mọi lớp Enrichment.== | ==Xem, tạo, sửa, đóng, xóa lớp; thêm, nhập, sửa, kết thúc đăng ký của trẻ; xem điểm danh.== |
| HQ Admin | ==Mọi lớp Enrichment.== | Mọi quyền của HQ Enrichment team; điểm danh và sửa điểm danh. |
| Enrichment Trainer | Lớp Enrichment được giao. | ==Xem lớp và đăng ký; điểm danh và sửa điểm danh của lớp mình.== |
| ==Người dùng chỉ có quyền xem== | ==Mọi lớp Enrichment.== | ==Xem lớp, đăng ký, điểm danh, lịch sử.== |
| Hệ thống | Mọi lớp và đăng ký Enrichment. | ==Tính lịch và số buổi, cập nhật trạng thái lớp và đăng ký, tính tổng số buổi đã học, ghi lịch sử.== |

# 5. Tổng quan và phân rã tính năng

| **Module** | **Tính năng** | **Mô tả** | **User Story** |
|---|---|---|---|
| **Lớp Enrichment** | ==Xem lớp Enrichment== | ==Danh sách, tìm kiếm, lọc, tổng quan, học phí theo trẻ, lịch sử.== | US-001 |
| ==Lớp Enrichment== | ==Tạo, sửa, đóng, xóa lớp== | ==Thông tin lớp, học kỳ, lịch học, số buổi, sĩ số, học phí.== | US-002 |
| **Đăng ký Enrichment** | ==Đăng ký trẻ vào lớp== | ==Thêm, nhập danh sách, sửa, kết thúc đăng ký; trạng thái đăng ký; hiển thị trong hồ sơ trẻ.== | US-003 |
| **Điểm danh Enrichment** | ==Điểm danh theo buổi== | ==Chọn buổi, điểm danh, sửa điểm danh, tổng số buổi đã học, lịch sử.== | US-004 |

# 6. Yêu cầu chức năng theo User Story

## 6.1 BBA-210: US-001 - ==Xem lớp Enrichment==

### User Story

==Là HQ Enrichment team, tôi muốn xem các lớp Enrichment của từng centre theo học kỳ, để biết lớp nào đang học, lịch nào, ai dạy, có bao nhiêu trẻ và học phí của từng trẻ.==

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-001 | ==Xem danh sách lớp Enrichment; tìm kiếm, lọc danh sách.== |
| FR-002 | ==Xem tổng quan và lịch sử thay đổi của một lớp.== |
| FR-018 | ==Xem học phí theo trẻ của lớp theo kỳ xem.== |
| FR-019 | ==Xem lịch sử chung của các lớp Enrichment.== |

### Functional Flow - Main

1\. ==Người dùng mở Learning › Enrichment, tab Courses. Hệ thống hiển thị danh sách lớp (FR-001, BR-001, BR-002).==
2\. Người dùng tìm kiếm hoặc lọc danh sách (FR-001).
3\. ==Người dùng chọn một lớp. Hệ thống mở lớp với các tab Overview, Students, Attendance, History (FR-002, BR-019).==
4\. ==Người dùng xem học phí theo trẻ trong tab Overview (FR-018, BR-025).==

### Functional Flow - Alternative

1\. ==Người dùng mở tab History ở màn danh sách để xem lịch sử chung (FR-019, BR-024).==

### Functional Flow - Exceptions

1\. ==Không có lớp khớp tìm kiếm, bộ lọc. Hệ thống hiển thị danh sách trống (VAL-001).==

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-001 | ==HQ Enrichment team và HQ Admin tạo, sửa, đóng, xóa lớp. Enrichment Trainer chỉ xem lớp được giao cho mình. Người dùng chỉ có quyền xem thấy mọi lớp, không có thao tác.== |
| BR-002 | ==Mỗi dòng của danh sách là một lớp tại một centre trong một học kỳ. Danh sách sắp xếp theo tên lớp A–Z, phân trang 20 / 50 / 100 dòng.== |
| BR-019 | Buổi tới là buổi gần nhất của lớp có giờ bắt đầu sau thời điểm xem. |
| BR-024 | ==Lịch sử của một lớp gồm thay đổi của lớp, đăng ký và điểm danh. Lịch sử chung gồm mọi lớp trong phạm vi xem, kể cả lớp đã xóa. Dòng mới nhất hiển thị trước.== |
| BR-025 | ==Học phí theo trẻ = số buổi đã xếp của lớp trong khoảng đăng ký của trẻ và trong tháng xem × học phí mỗi buổi. Buổi trùng Public holiday, buổi trẻ vắng hoặc tạm nghỉ vẫn được tính. Kết quả điểm danh không làm đổi số tiền. Lớp chưa có học phí thì không có số tiền.== |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | Không có dữ liệu khớp tìm kiếm, bộ lọc. | Hiển thị danh sách trống với thông báo “Không có kết quả phù hợp.” |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-210: UI-US-001-01 - Enrichment courses |  |
| ==BBA-210: UI-US-001-02 - Course overview== |  |
| ==BBA-210: UI-US-001-03 - Enrichment history== |  |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Tìm kiếm | Ô tìm kiếm | — | Trống | FR-001 | ==Tìm theo tên lớp, trainer, centre, brand.== |
| ==Bộ lọc Brand / Centre / Term / Status / Price model / Level== | ==Chọn== | — | ==All== | FR-001 | ==Các bộ lọc áp dụng đồng thời. Chọn Brand thì danh sách Centre chỉ còn centre của brand đó. Đổi Brand hoặc Centre thì Term trở về All.== |
| ==Bảng lớp== | ==Bảng== | — | ==Theo BR-002== | BR-002 | ==Cột: Class name, Centre (kèm brand), Term, Weekdays, From, To, Trainer, Students, Status, Actions.== |
| ==Actions== | ==Menu== | — | ==Theo quyền và trạng thái lớp== | ==BR-001; BR-003== | ==View, Close class, Delete. Close class chỉ có ở lớp Active.== |
| ==Create course / Edit== | ==Nút== | — | ==Hiện khi có quyền== | BR-001 | ==Create course ở màn danh sách; Edit ở tab Overview của lớp Active. Mở chức năng ở US-002.== |
| ==Class details== | ==Bảng== | — | — | FR-002 | ==Class name, Course type, Brand, Centre, Trainer, Description.== |
| ==Schedule and fees== | ==Bảng== | — | — | ==FR-002; BR-019== | ==Term, Term dates, Weekdays, From, To, Sessions, Next session, Students (số trẻ / sĩ số tối đa), Price model, Fee per session. Không có buổi tới thì hiển thị “—”.== |
| ==Charges by child== | ==Bảng== | — | ==Tháng hiện tại== | ==FR-018; BR-025== | ==Chọn tháng xem. Cột: Child, Start date, End date, Sessions charged, Calculation, Amount.== |
| ==History== | ==Bảng== | — | ==Mới nhất trước== | ==FR-002; FR-019; BR-024== | ==Cột: When, Centre, Class name, Record, Action, Details, By. Lọc theo Action.== |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-001 | ==Đọc lớp Enrichment theo DATA-002, đăng ký theo DATA-003, điểm danh theo DATA-004 và lịch sử của ba loại dữ liệu này.== |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-001 | ==Small Wonder Tampines có ba lớp Speech & Drama, Mandarin Explorers, Art Studio.== | ==HQ Enrichment team mở tab Courses.== | ==Danh sách hiển thị theo thứ tự Art Studio, Mandarin Explorers, Speech & Drama, đủ các cột ở Bảng lớp.== | FR-001; BR-002 |
| AC-002 | ==Mandarin Explorers có lớp ở Small Wonder Tampines và Small Wonder Bukit Timah; đang lọc Term 1 · 2027.== | ==HQ Enrichment team lọc Centre = Small Wonder Tampines.== | ==Danh sách chỉ còn lớp ở Small Wonder Tampines; Term trở về All.== | FR-001 |
| AC-003 | ==Không lớp nào có tên, trainer, centre hoặc brand chứa “abc”.== | HQ Enrichment team tìm “abc”. | Danh sách trống, hiển thị “Không có kết quả phù hợp.” | VAL-001 |
| AC-004 | ==Mandarin Explorers học thứ Ba 15:30–16:15. Thời điểm xem là 13/01/2027 09:00.== | ==HQ Enrichment team mở lớp Mandarin Explorers.== | ==Tab Overview hiển thị đủ các trường ở Class details, Schedule and fees; Next session là 19/01/2027 15:30.== | ==FR-002; BR-019; DATA-001== |
| AC-005 | ==Người dùng chỉ có quyền xem.== | ==Người dùng mở tab Courses và một lớp Active.== | ==Thấy mọi lớp; không có Create course, Edit, Close class, Delete.== | BR-001 |
| AC-040 | ==Mei Ling Chua được giao Mandarin Explorers, không được giao Speech & Drama.== | ==Mei Ling Chua mở tab Courses.== | ==Có Mandarin Explorers; không có Speech & Drama.== | BR-001 |
| AC-041 | ==Mandarin Explorers học thứ Ba, học phí mỗi buổi SGD 35. Ethan có Start date 05/01/2027 và Absent buổi 12/01/2027.== | ==HQ Enrichment team xem Charges by child tháng 01/2027.== | ==Dòng của Ethan: 4 buổi, 4 × 35, SGD 140.00.== | ==FR-018; BR-025== |
| AC-042 | ==Swimming học thứ Tư, có Rayyan đang học, chưa có học phí mỗi buổi.== | ==HQ Enrichment team xem Charges by child tháng 01/2027.== | ==Dòng của Rayyan có số buổi và không có số tiền; không hiển thị 0.== | BR-025 |
| AC-043 | ==HQ Enrichment team đã tạo, sửa rồi xóa lớp Creative Movement.== | ==HQ Enrichment team mở tab History ở màn danh sách.== | ==Có dòng xóa của Creative Movement ở trên cùng, đủ thời điểm, người thực hiện.== | ==FR-019; BR-024== |

## 6.2 BBA-210: US-002 - ==Tạo, sửa, đóng, xóa lớp Enrichment==

### User Story

==Là HQ Enrichment team, tôi muốn tạo và quản lý lớp Enrichment theo centre và học kỳ, để có đúng lịch học, số buổi, sĩ số và học phí khi đăng ký trẻ và điểm danh.==

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-003 | ==Tạo lớp Enrichment.== |
| FR-004 | ==Sửa thông tin của lớp đang Active.== |
| FR-005 | ==Xóa lớp chưa được sử dụng.== |
| FR-020 | ==Tính số buổi học theo học kỳ và thứ học; cho sửa số buổi.== |
| FR-021 | ==Đóng lớp.== |

### Functional Flow - Main

1\. Người dùng chọn Create course (FR-003, BR-001).
2\. ==Người dùng nhập thông tin lớp, chọn brand, centre, trainer, học kỳ, thứ học, giờ học, sĩ số, học phí (BR-004, BR-026).==
3\. ==Hệ thống tính số buổi và hiển thị ngày của buổi cuối (FR-020, BR-027).==
4\. ==Người dùng giữ hoặc sửa số buổi rồi chọn Save (BR-028).==
5\. ==Hệ thống lưu lớp với trạng thái Active, mở lớp và ghi lịch sử (FR-003, BR-003).==

### Functional Flow - Alternative

1\. ==Người dùng chọn Edit, sửa thông tin rồi chọn Save. Hệ thống lưu và ghi lịch sử (FR-004, BR-005).==
2\. ==Người dùng chọn Close class và xác nhận. Hệ thống đóng lớp (FR-021, BR-029).==
3\. ==Người dùng chọn Delete và xác nhận. Hệ thống xóa lớp (FR-005, BR-006).==
4\. ==Số buổi vượt ngày cuối học kỳ. Hệ thống cảnh báo và vẫn cho lưu (BR-028, VAL-019).==
5\. ==Người dùng chọn Cancel. Hệ thống không thay đổi dữ liệu (FR-003, FR-004, FR-005, FR-021).==

### Functional Flow - Exceptions

1\. ==Thiếu trường bắt buộc hoặc giá trị không hợp lệ. Hệ thống không lưu và báo lỗi tại trường (VAL-002, VAL-012, VAL-013, VAL-014, VAL-015).==
2\. ==Trùng tên lớp trong cùng centre và học kỳ. Hệ thống không lưu và báo lỗi (VAL-003).==
3\. ==Sĩ số mới thấp hơn số chỗ đã đăng ký. Hệ thống không lưu và báo lỗi (VAL-016).==
4\. ==Không còn buổi nào trong học kỳ. Hệ thống không lưu và báo lỗi (VAL-017).==
5\. ==Số buổi mới làm mất buổi đã điểm danh hoặc kết thúc trước ngày bắt đầu của một trẻ. Hệ thống không lưu và báo lỗi (VAL-018).==
6\. ==Lớp đã được sử dụng. Hệ thống không xóa và báo lỗi (VAL-004).==

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-003 | ==Lớp có trạng thái Active hoặc Closed. Lớp mới là Active. Lớp tự chuyển Closed sau ngày muộn hơn giữa ngày cuối học kỳ và ngày của buổi cuối đã lưu.== |
| BR-004 | ==Price model của lớp mới cố định là Per session. Lớp đã có trước đó giữ cách tính phí đã lưu. Học phí mỗi buổi lưu ở lớp, theo tiền tệ của centre (SGD hoặc MYR), được để trống; để trống không có nghĩa là 0.== |
| BR-005 | ==Lớp đã có đăng ký hoặc điểm danh thì không đổi được Brand, Centre, Term. Khi đổi thứ học hoặc giờ học của lớp này, lịch mới áp dụng từ ngày kế tiếp; các buổi tới hết ngày sửa giữ lịch cũ.== |
| BR-006 | ==Chỉ xóa được lớp chưa từng có đăng ký, kể cả đăng ký đã kết thúc, và chưa có điểm danh. Lớp đã xóa vẫn có trong lịch sử chung.== |
| BR-026 | ==Học kỳ lấy từ năm học của centre; centre không có năm học riêng thì dùng năm học chung của brand. Form tạo không hiển thị học kỳ đã kết thúc trước hôm nay và chọn sẵn học kỳ đầu tiên có ngày kết thúc sau hôm nay.== |
| BR-027 | ==Số buổi gợi ý là số ngày trùng thứ học, từ ngày muộn hơn giữa ngày đầu học kỳ và ngày sau ngày tạo lớp, tới hết ngày cuối học kỳ. Ngày trùng Public holiday vẫn được tính. Mỗi ngày học có một buổi, các ngày dùng chung một khung giờ.== |
| BR-028 | ==Người dùng chưa nhập số buổi thì hệ thống tính lại khi đổi học kỳ hoặc thứ học. Đã nhập thì giữ số đã nhập và tính lại ngày của các buổi. Số buổi ít hơn gợi ý thì lấy các buổi đầu tiên; nhiều hơn thì xếp tiếp theo các thứ học sau ngày cuối học kỳ. Ngày cuối học kỳ không đổi.== |
| BR-029 | ==Đóng lớp có hiệu lực ngay; ngày đóng là ngày học cuối và không có buổi sau ngày này. Điểm danh đã ghi được giữ nguyên. Lớp Closed chỉ xem: không sửa lớp, không thêm, nhập, sửa, kết thúc đăng ký.== |
| BR-030 | ==Programme của lớp mới là tên lớp; đổi tên lớp thì Programme đổi theo. Lớp đã có Programme riêng giữ nguyên Programme đó.== |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-002 | ==Thiếu trường bắt buộc của form lớp.== | Không lưu. Hiển thị dưới trường: “Trường này là bắt buộc.” |
| VAL-003 | ==Đã có lớp cùng tên, cùng centre và cùng học kỳ, không phân biệt chữ hoa, chữ thường. Khi sửa, không so với chính lớp đang sửa.== | ==Không lưu. Hiển thị: “Lớp này đã có ở centre và học kỳ này.”== |
| VAL-004 | ==Xóa lớp đã có đăng ký hoặc điểm danh.== | ==Không xóa. Hiển thị: “Lớp đã được sử dụng, không xóa được. Đóng lớp để ngừng dùng.”== |
| VAL-012 | ==Brand, Centre hoặc Trainer không có trong danh sách; Centre không thuộc Brand đã chọn.== | ==Không lưu. Hiển thị dưới trường: “Chọn một giá trị trong danh sách.” hoặc “Chọn centre thuộc brand này.”== |
| VAL-013 | ==Giờ kết thúc không sau giờ bắt đầu.== | ==Không lưu. Hiển thị: “Giờ kết thúc phải sau giờ bắt đầu.”== |
| VAL-014 | ==Học phí mỗi buổi có nhập nhưng không lớn hơn 0 hoặc có hơn hai chữ số thập phân.== | ==Không lưu. Hiển thị: “Nhập số tiền lớn hơn 0, tối đa hai chữ số thập phân.”== |
| VAL-015 | ==Capacity hoặc Number of sessions không phải số nguyên từ 1 trở lên.== | ==Không lưu. Hiển thị: “Nhập số nguyên từ 1 trở lên.”== |
| VAL-016 | ==Capacity thấp hơn số chỗ đã đăng ký tại một thời điểm bất kỳ của lớp.== | ==Không lưu. Hiển thị: “Sĩ số không được thấp hơn số trẻ đã đăng ký.”== |
| VAL-017 | ==Không có ngày nào trong học kỳ trùng thứ học đã chọn.== | ==Không lưu. Hiển thị: “Không còn buổi nào. Chọn học kỳ hoặc thứ học khác.”== |
| VAL-018 | ==Buổi cuối mới trước một buổi đã điểm danh, hoặc trước ngày bắt đầu của một trẻ trong lớp.== | ==Không lưu. Hiển thị: “Phải giữ mọi buổi đã điểm danh.” hoặc “Buổi cuối không được trước ngày bắt đầu của trẻ trong lớp.”== |
| VAL-019 | ==Có buổi sau ngày cuối học kỳ.== | ==Cảnh báo, vẫn cho lưu. Hiển thị: “{n} buổi trong học kỳ. {m} buổi sau {ngày cuối học kỳ}: {các ngày}.” Trên bốn ngày thì hiển thị ba ngày đầu và ngày cuối.== |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-210: UI-US-002-01 - Create / Edit course |  |
| ==BBA-210: UI-US-002-02 - Close class== |  |
| ==BBA-210: UI-US-002-03 - Delete course== |  |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| ==Class name== | ==Văn bản== | ==Có== | ==Trống== | ==VAL-002; VAL-003== | ==Tối đa 150 ký tự; bỏ khoảng trắng ở hai đầu.== |
| ==Course type== | ==Chọn== | ==Có== | ==Enrichment== | VAL-002 | ==Hiện có một giá trị: Enrichment.== |
| ==Brand== | ==Chọn, có tìm kiếm== | ==Có== | ==Trống== | ==VAL-002; VAL-012; BR-005== | ==Đổi Brand thì xóa Centre đã chọn.== |
| ==Centre== | ==Chọn, có tìm kiếm== | ==Có== | ==Trống== | ==VAL-002; VAL-012; BR-005== | ==Danh sách centre của Brand đã chọn.== |
| ==Trainer== | ==Chọn, có tìm kiếm== | ==Có== | ==Trống== | ==VAL-002; VAL-012== | ==Chọn một người trong danh sách giáo viên.== |
| Description | Văn bản nhiều dòng | Không | Trống | — | ==Mô tả lớp.== |
| Price model | ==Text== | — | ==Per session== | BR-004 | ==Chỉ đọc.== |
| ==Fee per session== | ==Số tiền== | ==Không== | ==Trống== | ==VAL-014; BR-004== | ==Hiển thị SGD hoặc MYR theo Centre.== |
| ==Term== | ==Chọn== | ==Có== | ==Theo BR-026== | ==VAL-002; BR-005; BR-026== | ==Tên học kỳ kèm ngày đầu, ngày cuối. Không có học kỳ thì hiển thị “Không có học kỳ.”== |
| ==Capacity== | ==Số== | ==Có== | ==12== | ==VAL-002; VAL-015; VAL-016== | ==Sĩ số tối đa.== |
| ==Weekdays== | ==Chọn nhiều, có tìm kiếm== | ==Có== | ==Trống== | ==VAL-002; VAL-017== | ==Các thứ học trong tuần; bỏ được từng thứ đã chọn.== |
| ==Start time / End time== | ==Giờ== | ==Có== | ==Trống== | ==VAL-002; VAL-013== | ==Khung giờ dùng chung cho mọi ngày học.== |
| ==Number of sessions== | ==Số== | ==Có== | ==Theo BR-027== | ==VAL-002; VAL-015; VAL-018; VAL-019; BR-028== | ==Dưới ô hiển thị số buổi trong học kỳ và ngày của buổi cuối, hoặc cảnh báo.== |
| ==Close class== | ==Hộp xác nhận== | — | ==Hiện ở lớp Active== | ==FR-021; BR-029== | ==Class name, Centre, Last day là hôm nay; nút Cancel, Confirm.== |
| Delete course | Hộp xác nhận | — | — | BR-006; VAL-004 | ==Hiển thị “Xóa lớp này?”, Class name, Centre; nút Cancel, Delete.== |
| Cancel / Save | Nút | — | — | FR-003; FR-004 | ==Cancel đóng form, không lưu; Save lưu lớp.== |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-002 | ==Lưu lớp: Class name, Course type, Programme, Brand, Centre, Trainer, Description, Price model, Fee per session, Term, Capacity, Weekdays, Start time, End time, Number of sessions, ngày tạo lớp, ngày của các buổi, trạng thái, ngày đóng. Ghi lịch sử mỗi lần tạo, sửa, đóng, xóa: người thực hiện, thời điểm, giá trị cũ, giá trị mới.== |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-006 | ==Chưa có lớp Swimming. Term 1 · 2027 từ 04/01/2027 tới 12/03/2027. Hôm nay là 23/12/2026.== | ==HQ Enrichment team tạo lớp Swimming ở Small Wonder Tampines, Term 1 · 2027, thứ Hai và thứ Tư, 14:45–15:45, Fee per session 50 và Save.== | ==Number of sessions gợi ý 20; lớp Swimming là Active, Capacity 12; Programme là Swimming; lịch sử có dòng tạo với người tạo và thời điểm.== | ==FR-003; FR-020; BR-003; BR-027; BR-030; DATA-002== |
| AC-007 | Form Create course đang mở. | ==HQ Enrichment team để trống Class name, Trainer, Weekdays và chọn Save.== | Không lưu; “Trường này là bắt buộc.” hiển thị dưới ba trường. | VAL-002 |
| AC-008 | ==Small Wonder Tampines có lớp Swimming ở Term 1 · 2027.== | ==HQ Enrichment team tạo lớp “swimming” ở cùng centre, cùng học kỳ; sau đó đổi Centre thành Small Wonder Bukit Timah.== | ==Lần đầu không lưu, hiển thị “Lớp này đã có ở centre và học kỳ này.”; sau khi đổi Centre thì lưu được.== | VAL-003 |
| AC-009 | ==Mandarin Explorers học thứ Ba, đã có đăng ký. Hôm nay là 13/01/2027.== | ==HQ Enrichment team mở Edit, đổi Weekdays thành thứ Năm và Save.== | ==Brand, Centre, Term chỉ đọc; các buổi 05/01, 12/01/2027 giữ nguyên; buổi kế tiếp là 14/01/2027.== | ==FR-004; BR-005== |
| AC-010 | ==Swimming chưa có đăng ký và chưa có điểm danh.== | HQ Enrichment team chọn Delete và xác nhận. | ==Swimming không còn trong danh sách; lịch sử chung có dòng xóa.== | FR-005; BR-006 |
| AC-011 | Mandarin Explorers có một đăng ký đã kết thúc. | HQ Enrichment team chọn Delete và xác nhận. | ==Lớp không bị xóa; hiển thị thông báo ở VAL-004.== | BR-006; VAL-004 |
| AC-012 | Form Edit của Swimming đang mở, Description đã sửa. | HQ Enrichment team chọn Cancel. | Description của Swimming không đổi; lịch sử không có dòng mới. | FR-004; DATA-002 |
| AC-044 | ==Form Create course đã chọn Brand Small Wonder, Centre Small Wonder Tampines.== | ==HQ Enrichment team đổi Brand thành Agape.== | ==Centre trống; danh sách Centre chỉ có centre của Agape.== | VAL-012 |
| AC-045 | ==Hôm nay là 23/12/2026. Centre có Term 4 · 2026 kết thúc 11/12/2026 và Term 1 · 2027.== | ==HQ Enrichment team mở danh sách Term khi tạo lớp.== | ==Không có Term 4 · 2026; Term 1 · 2027 được chọn sẵn.== | BR-026 |
| AC-046 | ==HQ Enrichment team đã tạo Swimming; hệ thống có một lớp cũ lưu cách tính Per term.== | ==HQ Enrichment team mở Edit của từng lớp.== | ==Swimming hiển thị Per session, lớp cũ hiển thị Per term; cả hai chỉ đọc.== | BR-004 |
| AC-047 | ==Học kỳ từ 01/12/2026 tới 31/12/2026. Hôm nay là thứ Hai 07/12/2026.== | ==HQ Enrichment team tạo lớp học thứ Hai.== | ==Number of sessions gợi ý 3: 14/12, 21/12, 28/12/2026.== | ==FR-020; BR-027== |
| AC-048 | ==Form tạo Swimming như AC-006, gợi ý 20 buổi.== | ==HQ Enrichment team nhập Number of sessions 8.== | ==Ngày của buổi cuối là 27/01/2027.== | ==FR-020; BR-028== |
| AC-049 | ==Form tạo Swimming như AC-006, gợi ý 20 buổi.== | ==HQ Enrichment team nhập Number of sessions 22, Save rồi mở lại lớp.== | ==Cảnh báo 2 buổi sau 12/03/2027: 15/03/2027, 17/03/2027; lớp được lưu với 22 buổi; ngày cuối học kỳ vẫn là 12/03/2027.== | ==BR-028; VAL-019== |
| AC-050 | ==Form ở AC-049 đang có Number of sessions 22, chưa lưu.== | ==HQ Enrichment team chọn thêm thứ Sáu.== | ==Number of sessions vẫn là 22; buổi cuối là 22/02/2027; không còn cảnh báo.== | BR-028 |
| AC-051 | ==Mandarin Explorers có 10 buổi từ 05/01/2027, đã điểm danh buổi 12/01/2027; Amira có Start date 26/01/2027.== | ==HQ Enrichment team sửa Number of sessions thành 1, sau đó thành 3.== | ==Cả hai lần không lưu; lần đầu hiển thị “Phải giữ mọi buổi đã điểm danh.”, lần sau hiển thị “Buổi cuối không được trước ngày bắt đầu của trẻ trong lớp.”== | VAL-018 |
| AC-052 | ==Art Studio là Active, có 3 trẻ đang học và đã có điểm danh.== | ==HQ Enrichment team chọn Close class và xác nhận ngày 26/02/2027.== | ==Art Studio là Closed; không có buổi sau 26/02/2027; điểm danh đã ghi còn nguyên; không có Edit, Add child, Import.== | ==FR-021; BR-029== |
| AC-053 | ==Swimming có 22 buổi, buổi cuối 17/03/2027; học kỳ kết thúc 12/03/2027.== | ==Xem trạng thái lớp ngày 17/03/2027 và ngày 18/03/2027.== | ==Ngày 17/03/2027 là Active; ngày 18/03/2027 là Closed.== | BR-003 |
| AC-054 | ==Form Create course đã nhập đủ các trường khác.== | ==HQ Enrichment team nhập Start time 15:30, End time 15:30 và Save.== | ==Không lưu; hiển thị “Giờ kết thúc phải sau giờ bắt đầu.”== | VAL-013 |
| AC-055 | ==Form Create course đã nhập đủ các trường khác.== | ==HQ Enrichment team nhập Fee per session 0 và Save; sau đó để trống và Save.== | ==Lần đầu không lưu, hiển thị thông báo ở VAL-014; lần sau lưu được, học phí của lớp trống.== | ==VAL-014; BR-004== |
| AC-056 | ==Form Create course đã nhập đủ các trường khác.== | ==HQ Enrichment team nhập Capacity 0 và Save.== | ==Không lưu; hiển thị “Nhập số nguyên từ 1 trở lên.”== | VAL-015 |
| AC-057 | ==Mandarin Explorers có 5 trẻ đang học.== | ==HQ Enrichment team sửa Capacity thành 4 và Save.== | ==Không lưu; hiển thị “Sĩ số không được thấp hơn số trẻ đã đăng ký.”== | VAL-016 |
| AC-058 | ==Học kỳ kết thúc thứ Năm 31/12/2026. Hôm nay là thứ Hai 28/12/2026.== | ==HQ Enrichment team tạo lớp học thứ Hai trong học kỳ này.== | ==Không lưu; hiển thị “Không còn buổi nào. Chọn học kỳ hoặc thứ học khác.”== | VAL-017 |

## 6.3 BBA-207: US-003 - ==Đăng ký trẻ vào lớp Enrichment==

### User Story

==Là HQ Enrichment team, tôi muốn thêm trẻ vào lớp Enrichment và kết thúc khi trẻ thôi học lớp, để biết trẻ học lớp nào, từ ngày nào và đã học bao nhiêu buổi.==

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-006 | ==Xem danh sách đăng ký của lớp; tìm kiếm, lọc danh sách.== |
| FR-007 | ==Thêm một trẻ vào lớp với ngày bắt đầu.== |
| FR-008 | Sửa ngày bắt đầu, ngày kết thúc, khoản phí, số buổi mỗi tuần của đăng ký. |
| FR-009 | Kết thúc đăng ký của trẻ. |
| FR-010 | Tự động cập nhật trạng thái đăng ký theo ngày, theo lớp và theo tình trạng của trẻ ở centre. |
| FR-011 | Hiển thị các đăng ký của trẻ trong tab Enrichment của hồ sơ trẻ. |
| FR-012 | Xem lịch sử của đăng ký. |
| FR-022 | ==Nhập danh sách trẻ vào lớp từ file hoặc dán dòng.== |

### Functional Flow - Main

1\. ==Người dùng mở lớp, tab Students. Hệ thống hiển thị danh sách đăng ký của lớp (FR-006).==
2\. ==Người dùng chọn Add child, chọn trẻ và ngày bắt đầu rồi chọn Save (FR-007, BR-008, BR-031).==
3\. ==Hệ thống kiểm tra trùng và sĩ số, gán khoản phí và số buổi mỗi tuần (BR-010, BR-032).==
4\. Hệ thống lưu đăng ký, đặt trạng thái và ghi lịch sử (FR-010, FR-012, BR-011).
5\. Đăng ký hiển thị trong tab Enrichment của hồ sơ trẻ (FR-011, BR-016).

### Functional Flow - Alternative

1\. ==Người dùng chọn Import, tải file hoặc dán dòng, xem trước rồi chọn Import. Hệ thống thêm mọi trẻ trong danh sách (FR-022, BR-033).==
2\. Người dùng chọn Edit, sửa đăng ký rồi chọn Save. Hệ thống lưu và ghi lịch sử (FR-008, FR-012).
3\. Người dùng chọn End enrolment, nhập ngày kết thúc và xác nhận. Hệ thống kết thúc đăng ký (FR-009, BR-012).
4\. ==Trẻ thôi học hoặc tạm nghỉ ở centre, lớp đóng hoặc hết thời hạn. Hệ thống cập nhật đăng ký (FR-010, BR-013, BR-014, BR-015).==
5\. ==Trẻ có ngày rời centre từ hôm nay trở đi. Hệ thống cảnh báo và vẫn cho lưu (VAL-023).==

### Functional Flow - Exceptions

1\. Thiếu trường bắt buộc hoặc giá trị không hợp lệ. Hệ thống không lưu và báo lỗi tại trường (VAL-005, VAL-006, VAL-007).
2\. ==Trẻ không đủ điều kiện, ngày bắt đầu không hợp lệ, trẻ đã có trong lớp hoặc lớp hết chỗ. Hệ thống không lưu và báo lỗi (VAL-008, VAL-020, VAL-021, VAL-022).==
3\. ==Danh sách nhập có dòng lỗi hoặc file không đọc được. Hệ thống không nhập dòng nào (VAL-024, VAL-025).==
4\. Không có đăng ký khớp tìm kiếm, bộ lọc. Hệ thống hiển thị danh sách trống (VAL-001).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-007 | ==Một đăng ký gắn một trẻ với một lớp. Một trẻ học được nhiều lớp cùng lúc. Trẻ học lại lớp cũ sau ngày kết thúc thì tạo đăng ký mới; đăng ký cũ giữ nguyên.== |
| BR-008 | ==Chỉ thêm được trẻ cùng brand, cùng centre với lớp, có level nằm trong các level áp dụng của lớp và chưa rời centre trước hôm nay. Lớp mới áp dụng cho mọi level.== |
| BR-009 | ==Chỉ thêm, nhập, sửa, kết thúc đăng ký khi lớp Active. Đăng ký đã Withdrawn hoặc Finished chỉ xem. Thêm trẻ có hiệu lực ngay, không qua bước duyệt.== |
| BR-010 | ==Khi thêm trẻ, hệ thống gán khoản phí mặc định của lớp và số buổi mỗi tuần bằng số thứ học của lớp. Form thêm không hiển thị hai giá trị này; form sửa cho thay đổi.== |
| BR-011 | ==Trạng thái đăng ký: Not start (chưa tới ngày bắt đầu); Inprocess (đang học); Temporary withdrawal (trẻ đang tạm nghỉ ở centre); Withdrawn (đã qua ngày kết thúc đăng ký hoặc ngày rời centre); Finished (đã qua ngày đóng lớp hoặc thời hạn của lớp).== |
| BR-012 | ==Kết thúc đăng ký phải có ngày kết thúc. Ngày cuối có hiệu lực là ngày sớm nhất trong: ngày kết thúc đã nhập, ngày rời centre, ngày đóng lớp, thời hạn của lớp. Trẻ còn được học vào đúng ngày cuối. Sau ngày kết thúc đã nhập, đăng ký có trạng thái Withdrawn, lý do “Removed from the class”. Điểm danh đã ghi được giữ nguyên.== |
| BR-013 | Trẻ thôi học ở centre thì mọi đăng ký chưa kết thúc của trẻ có ngày kết thúc là ngày học cuối ở centre; sau ngày này trạng thái là Withdrawn, lý do “Left the school”. |
| BR-014 | Trong thời gian trẻ tạm nghỉ ở centre, đăng ký đang học có trạng thái Temporary withdrawal; trẻ đi học lại thì về Inprocess. |
| BR-015 | ==Lớp bị đóng thì đăng ký chưa kết thúc của lớp có ngày kết thúc là ngày đóng lớp, trạng thái Finished, lý do “Class closed”. Lớp hết thời hạn thì đăng ký có trạng thái Finished, lý do “Term ended”. Thời hạn của lớp là ngày muộn hơn giữa ngày cuối học kỳ và ngày của buổi cuối.== |
| BR-016 | ==Chỉ HQ Enrichment team và HQ Admin thêm, nhập, sửa, kết thúc đăng ký, tại tab Students của lớp. Hồ sơ trẻ chỉ hiển thị.== |
| BR-031 | ==Ngày bắt đầu nằm trong thời hạn của lớp, không sau ngày rời centre của trẻ, và từ ngày bắt đầu tới ngày cuối có ít nhất một buổi. Ngày bắt đầu không cần trùng thứ học; trẻ học từ buổi đầu tiên kể từ ngày đó.== |
| BR-032 | ==Trẻ Not start, Inprocess, Temporary withdrawal đều chiếm một chỗ. Số trẻ chiếm chỗ không vượt sĩ số tối đa tại mọi thời điểm trong khoảng đăng ký.== |
| BR-033 | ==Danh sách nhập có ba cột theo thứ tự Child ID, Class name, Start date. Mọi dòng được nhập vào lớp đang mở, kể cả khi Class name trong file khác tên lớp. Mỗi dòng được kiểm tra như khi thêm từng trẻ; sĩ số tính cả các dòng hợp lệ phía trên. Chỉ nhập khi mọi dòng hợp lệ.== |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-005 | ==Thiếu Child hoặc Start date khi thêm; thiếu Start date, Fee item hoặc Sessions per week khi sửa; thiếu End date khi kết thúc đăng ký.== | Không lưu. Hiển thị dưới trường: “Trường này là bắt buộc.” |
| VAL-006 | Ngày kết thúc trước ngày bắt đầu. | Không lưu. Hiển thị: “Ngày kết thúc không được trước ngày bắt đầu.” |
| VAL-007 | Số buổi mỗi tuần không phải số nguyên từ 1 trở lên. | Không lưu. Hiển thị: “Nhập số nguyên từ 1 trở lên.” |
| VAL-008 | ==Khoảng đăng ký trùng ít nhất một ngày với một đăng ký khác của cùng trẻ trong cùng lớp, kể cả ngày kết thúc của đăng ký đó.== | Không lưu. Hiển thị: “Trẻ đã có trong lớp này.” |
| VAL-020 | ==Trẻ không đủ điều kiện ở BR-008.== | ==Không lưu. Hiển thị: “Kiểm tra centre, brand và level của trẻ.”== |
| VAL-021 | ==Ngày bắt đầu hoặc ngày kết thúc ngoài thời hạn của lớp; ngày bắt đầu sau ngày rời centre; không có buổi nào trong khoảng đăng ký.== | ==Không lưu. Hiển thị theo lỗi: “Chọn ngày trong thời hạn của lớp.”, “Ngày bắt đầu không được sau ngày học cuối của trẻ ở centre.”, “Không có buổi học nào trong khoảng ngày này.”== |
| VAL-022 | ==Số trẻ chiếm chỗ vượt sĩ số tối đa.== | ==Không lưu. Hiển thị: “Lớp không còn chỗ trong khoảng ngày này.”== |
| VAL-023 | ==Trẻ có ngày rời centre từ hôm nay trở đi.== | ==Cảnh báo, vẫn cho lưu. Hiển thị: “{Tên trẻ} sẽ rời centre ngày {ngày}. Chỉ thêm trẻ nếu gia đình vẫn muốn cho trẻ học tới ngày đó.”== |
| VAL-024 | ==Dòng nhập có mã trẻ không tồn tại, mã trẻ lặp trong danh sách, thiếu Class name, Start date sai định dạng YYYY-MM-DD, hoặc vi phạm VAL-008, VAL-020, VAL-021, VAL-022.== | ==Đánh dấu dòng lỗi. Hiển thị theo lỗi: “Không tìm thấy mã trẻ.”, “Mã trẻ bị lặp.”, “Thiếu tên lớp.”, “Dùng định dạng YYYY-MM-DD.” hoặc thông báo của VAL tương ứng.== |
| VAL-025 | ==Danh sách không có dòng nào hoặc còn dòng lỗi; file không đọc được.== | ==Không nhập dòng nào. Hiển thị: “Sửa các dòng lỗi trước khi nhập.” hoặc “Không đọc được file. Dùng file CSV, TXT hoặc XLSX.”== |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| ==BBA-207: UI-US-003-01 - Class students== |  |
| BBA-207: UI-US-003-02 - Add child / Edit enrolment |  |
| BBA-207: UI-US-003-03 - End enrolment |  |
| ==BBA-207: UI-US-003-04 - Import students== |  |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| ==Students (số trẻ / sĩ số)== | ==Text== | — | — | BR-032 | ==Số trẻ chiếm chỗ trên sĩ số tối đa. Bảng có cả đăng ký đã kết thúc nên số dòng nhiều hơn số trẻ chiếm chỗ.== |
| Tìm kiếm | Ô tìm kiếm | — | Trống | FR-006 | ==Tìm theo tên trẻ, mã trẻ.== |
| ==Bộ lọc Status== | ==Chọn== | — | ==All== | FR-006 | ==Lọc theo năm trạng thái ở BR-011.== |
| Bảng đăng ký | Bảng | — | Tên trẻ A–Z | FR-006; BR-011 | ==Cột: Child name (kèm mã trẻ), Main class, Start date, End date, Sessions attended in class, Status, Actions. Trạng thái Withdrawn, Finished hiển thị kèm lý do.== |
| ==Actions== | ==Menu== | — | ==Theo quyền và trạng thái== | ==BR-009; BR-016== | ==View, Edit, End enrolment. Đăng ký đã kết thúc chỉ có View.== |
| ==Enrolment details== | ==Màn hình chi tiết== | — | — | ==FR-012; BR-010== | ==Child ID, Main class, Home centre, Programme, Class, Schedule, Start date, End date, Status, Reason, Fee item, Sessions per week; lịch sử.== |
| ==Class name / Centre== | ==Text== | — | ==Lớp đang mở== | FR-007 | ==Chỉ đọc.== |
| Child | Chọn, có tìm kiếm | Có | Trống | ==VAL-005; VAL-020; BR-008== | Chỉ đọc khi sửa. |
| Start date | Ngày | Có | ==Hôm nay, hoặc ngày của buổi đầu nếu lớp chưa bắt đầu== | ==VAL-005; VAL-021; BR-031== | Ngày bắt đầu học. |
| End date | Ngày | Có khi kết thúc đăng ký | Trống | ==VAL-005; VAL-006; VAL-021; BR-012== | ==Ngày học cuối. Không có trên form thêm.== |
| Fee item | Chọn | Có | ==Theo BR-010== | VAL-005; BR-010 | ==Khoản phí áp cho đăng ký. Chỉ có trên form sửa.== |
| Sessions per week | Số | Có | ==Theo BR-010== | ==VAL-005; VAL-007; BR-010== | ==Số buổi mỗi tuần của trẻ. Chỉ có trên form sửa.== |
| End enrolment | Hộp xác nhận | — | Hiện khi đăng ký chưa kết thúc | FR-009; BR-012 | ==Tên trẻ, lớp, End date; nút Cancel, Confirm.== |
| ==Download CSV template== | ==Liên kết== | — | — | BR-033 | ==File mẫu có ba cột ở BR-033.== |
| ==File / Paste rows== | ==Tải file, văn bản nhiều dòng== | ==Có một trong hai== | ==Trống== | ==VAL-024; VAL-025== | ==Nhận CSV, TXT, XLSX (trang tính đầu tiên) hoặc dán dòng.== |
| ==Preview== | ==Bảng== | — | ==Hiện khi có dữ liệu== | ==VAL-023; VAL-024== | ==Cột: Child ID, Child, Start date, Result. Result là Ready, cảnh báo hoặc lỗi của dòng.== |
| ==Import== | ==Nút== | — | ==Tắt khi còn dòng lỗi== | ==FR-022; VAL-025== | ==Nhập mọi dòng vào lớp.== |
| History | Danh sách | — | Mới nhất trước | FR-012 | ==Thêm, nhập, sửa, kết thúc, người thực hiện, thời điểm.== |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-003 | ==Lưu đăng ký theo mã trẻ và mã lớp: ngày bắt đầu, ngày kết thúc, khoản phí, số buổi mỗi tuần, trạng thái, lý do rời lớp. Ghi lịch sử mỗi lần thêm, nhập, sửa, kết thúc, kể cả thay đổi do hệ thống: người thực hiện, thời điểm, giá trị cũ, giá trị mới.== |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-013 | ==Ethan học K1 ở Small Wonder Tampines. Mandarin Explorers ở centre này học thứ Ba 15:30–16:15, Active. Hôm nay là 04/01/2027.== | ==HQ Enrichment team thêm Ethan vào lớp, Start date 05/01/2027 và Save.== | Danh sách có đăng ký của Ethan với Status Not start; tab Enrichment trong hồ sơ của Ethan có Mandarin Explorers; lịch sử có dòng thêm đăng ký. | FR-006; FR-007; FR-011; FR-012; BR-011; DATA-003 |
| AC-014 | Đăng ký của Ethan có Start date 05/01/2027, Status Not start. | Tới ngày 05/01/2027. | Status là Inprocess. | FR-010; BR-011 |
| AC-015 | Ethan đang học Mandarin Explorers. | HQ Enrichment team thêm Ethan vào lớp Speech & Drama. | Ethan có hai đăng ký, cả hai hiển thị trong hồ sơ trẻ. | BR-007; FR-011 |
| AC-016 | ==Hana học ở Small Wonder Bukit Timah; Chloe học Nursery ở Small Wonder Tampines. Swimming là lớp mới ở Small Wonder Tampines.== | ==HQ Enrichment team mở danh sách Child của lớp Swimming.== | ==Có Chloe; không có Hana.== | BR-008 |
| AC-017 | ==Swimming học thứ Hai và thứ Tư.== | ==HQ Enrichment team thêm Rayyan vào Swimming rồi mở chi tiết đăng ký.== | ==Form thêm chỉ có Child, Start date; chi tiết hiển thị khoản phí mặc định của lớp và Sessions per week 2.== | BR-010 |
| AC-018 | ==Form Add child đang mở, đã chọn trẻ.== | HQ Enrichment team để trống Start date và chọn Save. | Không lưu; “Trường này là bắt buộc.” hiển thị dưới Start date. | VAL-005 |
| AC-019 | ==Form Edit enrolment đang mở.== | HQ Enrichment team nhập Sessions per week là 0 và chọn Save. | Không lưu; hiển thị “Nhập số nguyên từ 1 trở lên.” | VAL-007 |
| AC-020 | ==Ethan có đăng ký trong lớp Mandarin Explorers, End date 26/01/2027.== | ==HQ Enrichment team nhập danh sách có Ethan với Start date 2027-01-26.== | ==Dòng của Ethan báo “Trẻ đã có trong lớp này.”; không nhập được.== | VAL-008 |
| AC-021 | Đăng ký của Ethan có Sessions per week 1. | HQ Enrichment team sửa thành 2 và Save. | ==Chi tiết đăng ký hiển thị 2; lịch sử có dòng sửa với giá trị cũ 1, giá trị mới 2.== | FR-008; FR-012 |
| AC-022 | Đăng ký của Ethan bắt đầu 05/01/2027 và đã có điểm danh. | HQ Enrichment team chọn End enrolment, End date 26/01/2027 và xác nhận. | Tới hết 26/01/2027 Status là Inprocess; từ 27/01/2027 là Withdrawn, lý do “Removed from the class”; điểm danh đã ghi còn nguyên. | FR-009; BR-012 |
| AC-023 | Đăng ký của Ethan bắt đầu 05/01/2027. | HQ Enrichment team kết thúc đăng ký với End date 04/01/2027. | Không lưu; hiển thị “Ngày kết thúc không được trước ngày bắt đầu.” | VAL-006 |
| AC-024 | Ethan đã rời lớp Mandarin Explorers ngày 26/01/2027. | HQ Enrichment team thêm Ethan vào lại lớp này, Start date 02/03/2027. | Có đăng ký mới; đăng ký cũ giữ End date 26/01/2027. | BR-007 |
| AC-025 | Noah học hai lớp Enrichment; ngày học cuối ở centre là 29/01/2027. | Qua ngày 29/01/2027. | Cả hai đăng ký có End date 29/01/2027, Status Withdrawn, lý do “Left the school”. | FR-010; BR-013 |
| AC-026 | Noah đã thôi học ở centre. | HQ Enrichment team tìm Noah trong Add child. | Không có Noah trong danh sách chọn. | BR-008 |
| AC-027 | Rayyan đang học Swimming và tạm nghỉ ở centre từ 08/02/2027 tới 19/02/2027. | Xem đăng ký của Rayyan ngày 10/02/2027 và ngày 22/02/2027. | Ngày 10/02/2027 Status là Temporary withdrawal; ngày 22/02/2027 là Inprocess. | BR-014 |
| AC-028 | Lớp Art Studio có 3 trẻ đang học, bị đóng ngày 26/02/2027. | ==Xem đăng ký của 3 trẻ từ ngày 27/02/2027.== | Cả 3 đăng ký có End date 26/02/2027, Status Finished, lý do “Class closed”. | BR-015 |
| AC-029 | Teacher mở tab Enrichment trong hồ sơ của Ethan. | ==Teacher xem các lớp của Ethan.== | ==Tab chỉ hiển thị; không có Add child, Import, Edit, End enrolment.== | BR-016 |
| AC-059 | ==Sophia có ngày rời centre 31/01/2027. Hôm nay là 04/01/2027.== | ==HQ Enrichment team thêm Sophia vào Mandarin Explorers với Start date 02/02/2027; sau đó đổi thành 05/01/2027.== | ==Khi chọn Sophia, hiển thị cảnh báo ở VAL-023; Start date 02/02/2027 không lưu, hiển thị “Ngày bắt đầu không được sau ngày học cuối của trẻ ở centre.”; Start date 05/01/2027 lưu được.== | ==BR-031; VAL-021; VAL-023== |
| AC-060 | ==Mandarin Explorers học thứ Ba, buổi cuối 09/03/2027, thời hạn 12/03/2027.== | ==HQ Enrichment team thêm Amira với Start date 05/04/2027; sau đó đổi thành 10/03/2027.== | ==Cả hai lần không lưu; lần đầu hiển thị “Chọn ngày trong thời hạn của lớp.”, lần sau hiển thị “Không có buổi học nào trong khoảng ngày này.”== | ==BR-031; VAL-021== |
| AC-061 | ==Mandarin Explorers học thứ Ba. Hôm nay là 04/01/2027.== | ==HQ Enrichment team thêm Zara với Start date thứ Tư 06/01/2027.== | ==Lưu được; buổi đầu tiên có Zara là 12/01/2027.== | BR-031 |
| AC-062 | ==Swimming có Capacity 3, có Ethan và Noah Inprocess, Rayyan Temporary withdrawal.== | ==HQ Enrichment team thêm Amira.== | ==Không lưu; hiển thị “Lớp không còn chỗ trong khoảng ngày này.”== | ==BR-032; VAL-022== |
| AC-063 | ==Mandarin Explorers · A đang mở. File có 2 trẻ hợp lệ, cột Class name ghi “Mandarin Explorers · B”.== | ==HQ Enrichment team chọn Import.== | ==Cả 2 trẻ vào Mandarin Explorers · A; lịch sử có 2 dòng nhập.== | ==FR-022; BR-033== |
| AC-064 | ==Lớp chỉ còn 1 chỗ. File có 2 trẻ đủ điều kiện.== | ==HQ Enrichment team tải file lên.== | ==Dòng thứ hai báo “Lớp không còn chỗ trong khoảng ngày này.”; nút Import tắt; không trẻ nào được nhập.== | ==BR-033; VAL-024; VAL-025== |
| AC-065 | ==File có dòng 1 mã trẻ không tồn tại, dòng 2 và dòng 3 cùng một mã trẻ hợp lệ, dòng 4 có Start date 05/01/2027.== | ==HQ Enrichment team tải file lên.== | ==Dòng 1 báo “Không tìm thấy mã trẻ.”; dòng 3 báo “Mã trẻ bị lặp.”; dòng 4 báo “Dùng định dạng YYYY-MM-DD.”; nút Import tắt.== | ==VAL-024; VAL-025== |
| AC-066 | ==Form Import đang mở.== | ==HQ Enrichment team tải lên một file PDF.== | ==Không có dòng nào được đọc; hiển thị “Không đọc được file. Dùng file CSV, TXT hoặc XLSX.”== | VAL-025 |
| AC-067 | ==File có một dòng hợp lệ của Sophia, trẻ có ngày rời centre 31/01/2027.== | ==HQ Enrichment team tải file lên và chọn Import.== | ==Dòng có cảnh báo ở VAL-023; nhập được.== | ==VAL-023; BR-033== |
| AC-068 | ==Mandarin Explorers có thời hạn 12/03/2027, Ethan đang học.== | ==Xem đăng ký của Ethan ngày 13/03/2027.== | ==Status là Finished, lý do “Term ended”; Actions chỉ có View.== | ==BR-009; BR-015== |
| AC-069 | ==Hana học ở Small Wonder Bukit Timah.== | ==HQ Enrichment team nhập danh sách có Hana vào lớp của Small Wonder Tampines.== | ==Dòng của Hana báo “Kiểm tra centre, brand và level của trẻ.”; nút Import tắt.== | ==VAL-020; VAL-024== |

## 6.4 BBA-208: US-004 - ==Điểm danh Enrichment theo buổi==

### User Story

==Là Enrichment Trainer, tôi muốn điểm danh trẻ theo từng buổi của lớp mình và biết mỗi trẻ đã học bao nhiêu buổi, để theo dõi việc học của trẻ ở lớp Enrichment.==

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-013 | ==Chọn buổi của lớp theo tháng và xem danh sách trẻ của buổi.== |
| FR-014 | ==Điểm danh Present, Absent, Trial hoặc Make-up cho từng trẻ của buổi.== |
| FR-015 | ==Điểm danh hàng loạt cả buổi với một trong bốn trạng thái (Mark all as).== |
| FR-016 | Sửa điểm danh đã lưu. |
| FR-017 | Xem lịch sử điểm danh của buổi. |
| FR-023 | ==Hiển thị tổng số buổi đã học của từng trẻ trong lớp.== |

### Functional Flow - Main

1\. ==Enrichment Trainer mở lớp, tab Attendance, chọn tháng và buổi. Hệ thống hiển thị danh sách trẻ của buổi (FR-013, BR-017, BR-018, BR-020).==
2\. ==Enrichment Trainer chọn Take attendance, chọn Mark all as Present, đổi từng trẻ vắng thành Absent rồi chọn Save (FR-014, FR-015, BR-021).==
3\. ==Hệ thống lưu điểm danh vào luồng Enrichment, cập nhật tổng số buổi đã học và ghi lịch sử (FR-017, FR-023, BR-022, BR-034).==

### Functional Flow - Alternative

1\. ==Enrichment Trainer chọn trạng thái cho từng trẻ, không dùng Mark all as (FR-014).==
2\. ==Enrichment Trainer chọn Trial hoặc Make-up cho trẻ trong danh sách (FR-014, BR-035).==
3\. ==Enrichment Trainer chọn Edit attendance ở buổi đã điểm danh, sửa, nhập lý do rồi chọn Save (FR-016, BR-023).==
4\. ==Enrichment Trainer chọn Cancel. Điểm danh giữ nguyên (FR-014, FR-016).==

### Functional Flow - Exceptions

1\. Còn trẻ chưa được điểm danh. Hệ thống không lưu và báo lỗi (VAL-009).
2\. Thiếu lý do khi sửa điểm danh. Hệ thống không lưu và báo lỗi (VAL-010).
3\. Buổi chưa tới ngày học. Hệ thống không cho điểm danh (VAL-011).
4\. ==Tháng không có buổi hoặc buổi không có trẻ. Hệ thống hiển thị thông báo, không có thao tác điểm danh (VAL-026).==

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-017 | ==Enrichment Trainer của lớp và HQ Admin điểm danh, sửa điểm danh. HQ Enrichment team và người dùng chỉ có quyền xem không có thao tác điểm danh. Buổi mở điểm danh từ đầu ngày học, không chờ tới giờ bắt đầu.== |
| BR-018 | ==Buổi của lớp lấy theo lịch đã lưu của lớp ở BR-005, BR-027, BR-028, BR-029. Buổi trùng Public holiday vẫn có trong danh sách.== |
| BR-020 | ==Danh sách trẻ của buổi gồm trẻ có ngày bắt đầu không sau ngày học, chưa qua ngày cuối và không tạm nghỉ ở centre vào ngày học.== |
| BR-021 | ==Mỗi trẻ trong buổi có một trạng thái Present, Absent, Trial hoặc Make-up. Buổi có đủ kết quả của mọi trẻ trong danh sách là Taken; còn lại là Not taken.== |
| BR-022 | Điểm danh Enrichment lưu trong luồng Enrichment riêng, không tính vào điểm danh của centre. |
| BR-023 | Sửa điểm danh đã lưu phải có lý do. |
| BR-034 | ==Tổng số buổi đã học của trẻ = số buổi đã lưu có kết quả Present, Trial hoặc Make-up của trẻ trong lớp, tính tới hôm nay. Absent và chưa điểm danh không được tính. Tổng không phụ thuộc tháng đang xem, giống nhau ở tab Students và tab Attendance. Sửa kết quả thì tổng tính lại theo giá trị mới.== |
| BR-035 | ==Trial và Make-up là nhãn điểm danh của trẻ đã có trong danh sách của buổi. Đổi nhãn không làm đổi học phí và không tạo hay trừ số buổi cần bù.== |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-009 | ==Còn trẻ chưa có trạng thái điểm danh.== | Không lưu. Hiển thị: “Còn {n} trẻ chưa điểm danh.” |
| VAL-010 | Sửa điểm danh nhưng chưa nhập lý do. | Không lưu. Hiển thị: “Nhập lý do sửa điểm danh.” |
| VAL-011 | Buổi có ngày học sau hôm nay. | Không mở điểm danh. Hiển thị: “Chưa tới ngày học của buổi này.” |
| VAL-026 | ==Tháng đang chọn không có buổi; buổi đang chọn không có trẻ.== | ==Không có thao tác điểm danh. Hiển thị: “Không có buổi học trong tháng này.” hoặc “Không có trẻ trong buổi này.”== |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| ==BBA-208: UI-US-004-01 - Class attendance== |  |
| BBA-208: UI-US-004-02 - Session register |  |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| ==Month== | ==Chọn tháng== | — | ==Tháng hiện tại== | ==FR-013; VAL-026== | ==Lọc danh sách buổi.== |
| ==Session== | ==Chọn== | — | ==Buổi gần nhất không sau hôm nay trong tháng; không có thì buổi đầu tháng== | ==FR-013; BR-018== | ==Ngày và khung giờ của buổi.== |
| ==Trạng thái buổi== | ==Nhãn== | — | ==Not taken== | BR-021 | ==Not taken hoặc Taken.== |
| ==Bảng trẻ của buổi== | ==Bảng== | — | ==Tên trẻ A–Z== | ==BR-020; BR-034== | ==Cột: Child name, Main class, Sessions attended in class, Attendance.== |
| ==Take attendance / Edit attendance== | ==Nút== | — | ==Theo quyền, ngày học và trạng thái buổi== | ==BR-017; VAL-011== | ==Mở form điểm danh của buổi. Edit attendance hiện khi buổi Taken.== |
| ==Attendance== | ==Chọn một== | ==Có== | ==Not taken== | ==VAL-009; BR-021== | ==Present, Absent, Trial, Make-up. Not taken không lưu được.== |
| ==Mark all as== | ==Chọn một== | — | ==Trống== | FR-015 | ==Đặt một trạng thái cho mọi trẻ của buổi đang mở; đổi lại được từng trẻ trước khi lưu.== |
| ==Reason for change== | ==Văn bản== | ==Có khi sửa== | ==Trống== | ==VAL-010; BR-023== | ==Lý do sửa điểm danh.== |
| ==Cancel / Save== | ==Nút== | — | — | ==FR-014; FR-016== | ==Cancel không lưu; Save lưu điểm danh.== |
| History | Danh sách | — | Mới nhất trước | FR-017 | ==Ở tab History của lớp: người điểm danh, người sửa, thời điểm, giá trị cũ, giá trị mới, lý do.== |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-004 | ==Lưu điểm danh theo mã lớp, mã buổi và mã đăng ký của trẻ trong luồng Enrichment: Present / Absent / Trial / Make-up, người điểm danh, thời điểm. Ghi lịch sử mỗi lần sửa: người sửa, thời điểm, giá trị cũ, giá trị mới, lý do.== |
| DATA-005 | ==Đọc từ lớp ở DATA-002: centre, trainer, ngày và giờ của các buổi, trạng thái Active / Closed, ngày đóng lớp.== |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-030 | ==Lớp Mandarin Explorers học thứ Ba 15:30–16:15. Hôm nay là 13/01/2027.== | ==Mei Ling Chua mở tab Attendance, tháng 01/2027.== | ==Session có 4 buổi: 05/01, 12/01, 19/01, 26/01/2027, giờ 15:30–16:15; buổi 12/01/2027 được chọn sẵn.== | ==FR-013; BR-018; DATA-005== |
| AC-031 | ==Mandarin Explorers có buổi 12/01/2027 đã qua.== | ==HQ Enrichment team, rồi HQ Admin mở buổi này.== | ==HQ Enrichment team chỉ xem; HQ Admin có nút Take attendance.== | BR-017 |
| AC-032 | ==Buổi 12/01/2027 có 4 trẻ, chưa điểm danh.== | ==Mei Ling Chua chọn Mark all as Present, đổi Noah thành Absent và Save.== | ==Buổi là Taken; 3 trẻ Present, Noah Absent; tổng số buổi đã học của 3 trẻ tăng 1, của Noah không đổi; buổi 05/01/2027 không đổi; lịch sử có người điểm danh và thời điểm.== | ==FR-014; FR-015; FR-017; FR-023; BR-021; DATA-004== |
| AC-033 | Buổi 19/01/2027 có 4 trẻ; hôm nay là 19/01/2027. | Mei Ling Chua điểm danh 3 trẻ rồi chọn Save. | Không lưu; hiển thị “Còn 1 trẻ chưa điểm danh.” | VAL-009 |
| AC-034 | Ethan có End date 26/01/2027; Amira có Start date 26/01/2027; Zara có Start date 02/02/2027. | Mở buổi 26/01/2027. | Danh sách có Ethan, Amira; không có Zara. | BR-020 |
| AC-035 | Rayyan học Swimming thứ Tư và tạm nghỉ ở centre từ 08/02/2027 tới 19/02/2027. | Mở buổi 10/02/2027 và buổi 24/02/2027. | Buổi 10/02/2027 không có Rayyan; buổi 24/02/2027 có Rayyan. | BR-020 |
| AC-036 | Ethan có mặt ở centre ngày 12/01/2027 và Absent ở buổi Mandarin Explorers cùng ngày. | Xem điểm danh của centre ngày 12/01/2027. | Ethan có mặt; dữ liệu điểm danh của centre không đổi. | BR-022 |
| AC-037 | Buổi 12/01/2027 đã lưu, Noah là Absent. | Mei Ling Chua đổi Noah thành Present, nhập lý do “Ghi nhầm” và Save. | Noah là Present; lịch sử có người sửa, thời điểm, Absent → Present, “Ghi nhầm”. | FR-016; FR-017; BR-023; DATA-004 |
| AC-038 | Buổi 12/01/2027 đã lưu. | Mei Ling Chua đổi Noah thành Present, để trống lý do và Save. | Không lưu; hiển thị “Nhập lý do sửa điểm danh.” | VAL-010 |
| AC-039 | Hôm nay là 13/01/2027. | ==Mei Ling Chua, rồi HQ Admin chọn buổi 19/01/2027.== | ==Cả hai không điểm danh được; hiển thị “Chưa tới ngày học của buổi này.”== | VAL-011 |
| AC-070 | ==Amira có 4 buổi đã lưu trong lớp: Present, Trial, Make-up, Absent.== | ==Mở tab Students và tab Attendance.== | ==Tổng số buổi đã học của Amira là 3 ở cả hai tab.== | ==FR-023; BR-034== |
| AC-071 | ==Buổi 12/01/2027 đã lưu, Amira là Make-up, tổng số buổi đã học là 3; học phí tháng 01/2027 của Amira là SGD 140.00.== | ==Mei Ling Chua đổi Amira thành Absent, nhập lý do và Save.== | ==Tổng số buổi đã học là 2; học phí tháng 01/2027 vẫn là SGD 140.00.== | ==BR-034; BR-035== |
| AC-072 | ==Swimming học thứ Hai và thứ Tư; ngày 10/02/2027 được khai là Public holiday.== | ==Người dùng mở tab Attendance, tháng 02/2027.== | ==Session có buổi 10/02/2027.== | BR-018 |
| AC-073 | ==Swimming bắt đầu từ 04/01/2027.== | ==Người dùng chọn tháng 12/2026.== | ==Hiển thị “Không có buổi học trong tháng này.”; không có Take attendance.== | VAL-026 |

# 7. Câu hỏi mở

| OQ | Người chốt | Câu hỏi | Bản nháp đang viết theo |
|---|---|---|---|
| OQ-001 | BBA / Hai Nguyen | ==Make-up hiện chỉ là nhãn điểm danh. Có làm phần đếm số buổi cần bù, xếp lịch bù và trừ buổi đã bù không?== | ==Không làm; chỉ có nhãn Make-up.== |
| OQ-003 | BBA | ==Số buổi mỗi tuần không quyết định trẻ học thứ nào: trẻ có trong danh sách của mọi buổi. Có bỏ Sessions per week và Fee item ở form sửa đăng ký không?== | ==Giữ hai trường ở form sửa.== |
| OQ-004 | BBA | ==Lớp mới nhận mọi level vì form không có trường level. Có cần giới hạn level cho từng lớp không?== | ==Lớp mới nhận mọi level; lớp cũ chặn trẻ khác level.== |
| OQ-005 | BBA | ==Xác nhận trẻ của centre khác không được học lớp Enrichment của centre này.== | ==Chỉ nhận trẻ cùng centre, cùng brand.== |
| OQ-006 | BBA | ==Xác nhận trẻ còn được học vào đúng ngày kết thúc.== | Còn: ngày kết thúc là ngày học cuối. |
| OQ-007 | BBA | ==Xác nhận buổi trùng Public holiday vẫn diễn ra và vẫn tính phí.== | ==Buổi vẫn có trong lịch, là buổi tới và được tính phí.== |
| OQ-008 | BBA | Trẻ chuyển sang Graduated thì đăng ký Enrichment kết thúc ngày nào? | Chưa có quy tắc. |
| OQ-009 | Hai Nguyen | ==Xác nhận: lớp có trạng thái Active / Closed; không có Provider; chặn trùng theo tên lớp, centre và học kỳ; chỉ xóa lớp chưa sử dụng; không điểm danh trước ngày học.== | ==Như BR-003, BR-006, VAL-003, VAL-011.== |
| OQ-010 | ==BBA== | ==Lịch vượt ngày cuối học kỳ: có giữ cảnh báo, vẫn cho lưu và vẫn tính phí các buổi vượt không?== | ==Cảnh báo, cho lưu, có tính phí.== |
| OQ-011 | ==BBA== | ==Khi giảm số buổi, thời hạn của lớp và của đăng ký có rút về ngày của buổi cuối không?== | ==Không rút; thời hạn vẫn tới ngày cuối học kỳ.== |
| OQ-012 | ==BBA== | ==Có bắt buộc nhập học phí mỗi buổi khi tạo lớp không?== | ==Không bắt buộc.== |
| OQ-013 | ==BBA== | ==Có giữ cách tính theo học kỳ và theo gói cho lớp cũ không?== | ==Giữ; chỉ đọc. Lớp mới chỉ có Per session.== |
| OQ-014 | ==BBA== | ==Trial và Make-up có tính vào tổng số buổi đã học không? Có miễn phí hoặc thu thêm cho hai loại này không?== | ==Có tính vào tổng; học phí không đổi.== |
| OQ-015 | ==BBA== | ==Khi nhập danh sách, tên lớp trong file khác lớp đang mở: có chặn không?== | ==Không chặn; nhập vào lớp đang mở.== |
| OQ-016 | ==Hai Nguyen== | ==Yêu cầu đăng ký đang chờ đã có trong dữ liệu xử lý thế nào khi không còn bảng chờ xác nhận? Lớp còn yêu cầu chờ có được xóa không?== | ==FRS này không có yêu cầu chờ. Lớp còn yêu cầu chờ thì không xóa được.== |
| OQ-017 | ==Hai Nguyen== | ==“Hôm nay” tính theo múi giờ nào khi lọc học kỳ, đóng lớp, mở điểm danh?== | ==Theo múi giờ của centre.== |
| OQ-018 | ==BBA== | ==Programme có phải là tên lớp không, hay là một danh mục chương trình riêng?== | ==Programme của lớp mới là tên lớp (BR-030).== |
| OQ-019 | ==BBA== | ==Học phí theo trẻ có tính buổi trẻ vắng và buổi trẻ tạm nghỉ ở centre không?== | ==Có tính; theo số buổi đã xếp (BR-025).== |

# 8. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRS này |
|---|---|
| ==Lớp Enrichment (Course / Class)== | ==Lớp ngoại khóa của một centre trong một học kỳ, có thứ học, giờ học, trainer, sĩ số và học phí. Trên màn hình, danh sách lớp nằm ở tab Courses.== |
| ==Programme== | ==Tên chương trình hiển thị trong hồ sơ trẻ; với lớp mới là tên lớp.== |
| Đăng ký (Enrolment) | Việc một trẻ học một lớp Enrichment từ ngày bắt đầu tới ngày kết thúc. |
| Buổi (Session) | Một lần học của lớp vào một ngày cụ thể. |
| ==Thời hạn của lớp== | ==Ngày muộn hơn giữa ngày cuối học kỳ và ngày của buổi cuối đã lưu.== |
| ==Main class== | ==Lớp chính của trẻ ở centre.== |
| Khoản phí (Fee item) | ==Khoản phí gắn với đăng ký; với lớp mới là học phí của lớp.== |
| ==Trial / Make-up== | ==Học thử / học bù: nhãn điểm danh, được tính là một buổi đã học.== |
| Luồng Enrichment | Dữ liệu điểm danh Enrichment, tách khỏi điểm danh của centre. |
