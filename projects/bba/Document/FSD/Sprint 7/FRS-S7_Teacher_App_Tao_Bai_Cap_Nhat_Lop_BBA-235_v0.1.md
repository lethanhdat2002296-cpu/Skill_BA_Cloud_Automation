**[FRS] Teacher App: tạo bài cập nhật lớp (BBA-235)**

Dự án: Busy Bees Asia CRM / SMS     Module: Teacher App › Class updates

Tính năng: Tạo một bài cập nhật lớp với nhiều ảnh, gắn trẻ, chú thích chung và chú thích riêng, chọn người xem; gửi duyệt hoặc đăng; sửa bài bị trả lại

Mã tài liệu: FRS-S7_BBA-235

Phiên bản: 0.1     Trạng thái: Chờ xác nhận     Ngày: 23/12/2026

Người soạn: Business Analysis     Người duyệt: Hai Nguyen     Xác nhận: BBA

# 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 23/12/2026 | Business Analysis | Tạo tài liệu cho BBA-235. | Chờ xác nhận |

# 2. Mục tiêu và bối cảnh

Giáo viên chọn ảnh một lần, gắn trẻ, viết chú thích và gửi trong một lượt trên Teacher App. Bài được gửi duyệt khi centre bật duyệt ảnh, hoặc đăng ngay khi centre không bật. Bài đã đăng hiển thị trên bảng tin và ảnh vào đúng album.

# 3. Phạm vi

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| **Teacher App:** tạo bài cập nhật của một lớp với nhiều ảnh, video; gắn trẻ có media consent; tag; chú thích chung, chú thích riêng cho trẻ; chọn người xem; chọn album; xem lại trước khi gửi; đăng hoặc gửi duyệt; xem trạng thái; sửa và gửi lại bài bị trả lại. | Duyệt, bỏ ảnh, trả lại bài (BBA-211, BBA-236); bật, tắt duyệt ảnh (BBA-237).<br>Bài cho sự kiện của nhiều lớp (OQ-001).<br>Thu hồi bài đã đăng; bình luận của phụ huynh.<br>Tải ảnh, watermark, thích bài đăng (BBA-180). |

# 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| Teacher, Senior Teacher | Lớp được phân công. | Tạo bài, đăng hoặc gửi duyệt, sửa và gửi lại bài của mình. |
| Phụ huynh | Lớp và trẻ của mình. | Xem bài đã đăng trên Parents App. |
| Hệ thống | Mọi centre. | Kiểm tra media consent, chuyển bài đi duyệt hoặc đăng, đưa ảnh vào album. |

# 5. Tổng quan và phân rã tính năng

| **Module** | **Tính năng** | **Mô tả** | **User Story** |
|---|---|---|---|
| **Class updates** | Soạn bài cập nhật | Chọn lớp, ảnh, trẻ, tag, chú thích, người xem, album. | US-001 |
| Class updates | Xem lại, đăng hoặc gửi duyệt | Xem lại bài; đăng ngay hoặc gửi duyệt theo cài đặt của centre. | US-002 |
| Class updates | Theo dõi và sửa bài bị trả lại | Xem trạng thái bài, nhận xét; sửa và gửi lại. | US-003 |

# 6. Yêu cầu chức năng theo User Story

## 6.1 BBA-235: US-001 - Soạn bài cập nhật lớp

### User Story

Là Teacher, tôi muốn chọn nhiều ảnh một lần, gắn trẻ và viết chú thích, để gửi khoảnh khắc của lớp cho phụ huynh nhanh.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-001 | Chọn lớp cho bài cập nhật. |
| FR-002 | Thêm nhiều ảnh, video từ camera hoặc thư viện của thiết bị; bỏ ảnh, video đã chọn. |
| FR-003 | Gắn trẻ cho cả bài và cho từng ảnh. |
| FR-004 | Gắn tag lĩnh vực học tập và hoạt động. |
| FR-005 | Viết chú thích chung và chú thích riêng cho từng trẻ. |
| FR-006 | Chọn người xem của bài. |
| FR-007 | Chọn album đã có hoặc tạo album mới của lớp. |

### Functional Flow - Main

1\. Giáo viên chọn Post a moment và chọn lớp (FR-001, BR-001).
2\. Giáo viên chụp hoặc chọn nhiều ảnh, video (FR-002, BR-002).
3\. Giáo viên gắn trẻ, tag lĩnh vực học tập và hoạt động (FR-003, FR-004, BR-003, BR-004, BR-005).
4\. Giáo viên viết chú thích chung, chọn người xem rồi chọn Next (FR-005, FR-006, BR-007).

### Functional Flow - Alternative

1\. Giáo viên mở một ảnh và đổi trẻ, tag của riêng ảnh đó (FR-003, BR-004).
2\. Giáo viên viết chú thích riêng cho một trẻ (FR-005, BR-006).
3\. Giáo viên chọn album đã có hoặc nhập tên album mới (FR-007, BR-008).
4\. Giáo viên bỏ một ảnh đã chọn (FR-002).

### Functional Flow - Exceptions

1\. Trẻ không có media consent. Tên trẻ bị mờ, không chọn được, kèm lý do (VAL-001).
2\. Video dài hơn giới hạn, hoặc tệp chỉ có âm thanh. Hệ thống không thêm tệp (VAL-002).
3\. Chưa có ảnh hoặc video; hoặc chọn người xem là trẻ được gắn nhưng chưa gắn trẻ. Hệ thống không cho đi tiếp (VAL-003, VAL-004).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-001 | Giáo viên chỉ chọn được lớp mình được phân công. Một bài thuộc một lớp. |
| BR-002 | Bài chỉ gồm ảnh và video. Độ dài tối đa của video là một cài đặt, mặc định 2 phút. |
| BR-003 | Chỉ gắn được trẻ của lớp đã chọn có media consent còn hiệu lực. Gắn trẻ là không bắt buộc. |
| BR-004 | Trẻ, tag gắn cho cả bài áp cho mọi ảnh; giáo viên đổi được cho từng ảnh. |
| BR-005 | Lĩnh vực học tập chọn từ danh sách của brand, giáo viên không thêm được. Tag hoạt động chọn từ danh sách hoặc thêm mới. |
| BR-006 | Chú thích riêng chỉ viết cho trẻ được gắn trong bài và chỉ phụ huynh của trẻ đó đọc được. |
| BR-007 | Người xem là một trong hai giá trị: Whole class (mọi phụ huynh của lớp) hoặc Tagged children only (phụ huynh của trẻ được gắn). Mặc định Whole class. |
| BR-008 | Album thuộc về lớp, không thuộc về giáo viên. |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | Chọn trẻ không có media consent còn hiệu lực. | Không chọn được. Hiển thị dưới tên trẻ: “Chưa có media consent.” |
| VAL-002 | Video dài hơn giới hạn; tệp chỉ có âm thanh. | Không thêm tệp. Hiển thị: “Video tối đa {giới hạn}.” hoặc “Chỉ thêm được ảnh và video.” |
| VAL-003 | Chưa có ảnh hoặc video. | Không đi tiếp. Hiển thị: “Thêm ít nhất một ảnh hoặc video.” |
| VAL-004 | Người xem là Tagged children only nhưng chưa gắn trẻ nào. | Không đi tiếp. Hiển thị: “Gắn ít nhất một trẻ.” |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-235: UI-US-001-01 - Post a moment |  |
| BBA-235: UI-US-001-02 - Tag children |  |
| BBA-235: UI-US-001-03 - Edit one photo |  |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Class | Chọn | Có | Lớp duy nhất nếu giáo viên có một lớp; ngược lại trống | BR-001 | Đổi lớp thì xóa trẻ đã gắn, hỏi xác nhận trước. |
| Photos and videos | Chọn nhiều tệp | Có | Trống | VAL-002; VAL-003 | Take photo, Pick from library; mỗi tệp có nút bỏ. |
| Tag children | Chọn nhiều | Có khi người xem là Tagged children only | Trống | VAL-001; VAL-004 | Danh sách trẻ của lớp; trẻ không có media consent bị mờ. |
| Learning domain | Chọn nhiều | Không | Trống | BR-005 | Danh sách của brand. |
| Activity | Chọn nhiều, thêm mới | Không | Trống | BR-005 | Tag dùng nhiều hiển thị trước. |
| Caption | Văn bản nhiều dòng | Không | Trống | FR-005 | Chú thích chung của bài. |
| Line for one child | Văn bản | Không | Trống | BR-006 | Hiển thị theo từng trẻ được gắn. |
| Audience | Chọn một | Có | Whole class | BR-007; VAL-004 | Whole class hoặc Tagged children only. |
| Album | Chọn hoặc nhập tên mới | Không | Trống | BR-008 | Album của lớp. |
| Next | Nút | — | — | VAL-003; VAL-004 | Mở màn xem lại (US-002). |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-001 | Lưu bài: lớp, ảnh, video, trẻ và tag theo từng ảnh, chú thích chung, chú thích riêng theo trẻ, người xem, album, người tạo, thời điểm. |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-001 | Farah được phân công lớp Sunbeams, không được phân công Honeycombs. | Farah mở danh sách Class. | Có Sunbeams, không có Honeycombs. | FR-001; BR-001 |
| AC-002 | Farah đã chọn lớp Sunbeams. | Farah chọn 5 ảnh từ thư viện rồi bỏ 1 ảnh. | Bài còn 4 ảnh. | FR-002 |
| AC-003 | Mia không có media consent; Ethan có media consent còn hiệu lực. | Farah mở Tag children. | Chọn được Ethan; Mia bị mờ, có dòng “Chưa có media consent.” | FR-003; BR-003; VAL-001 |
| AC-004 | Bài có 4 ảnh, gắn Ethan và Noah cho cả bài. | Farah bỏ Noah ở ảnh thứ 3. | Ảnh thứ 3 chỉ gắn Ethan; 3 ảnh còn lại gắn Ethan và Noah. | FR-003; BR-004 |
| AC-005 | Danh sách của brand có Literacy, Numeracy. | Farah mở Learning domain và Activity. | Chọn được Literacy, Numeracy, không thêm được lĩnh vực mới; thêm được tag hoạt động “Water play”. | FR-004; BR-005 |
| AC-006 | Bài gắn Ethan và Noah; Farah viết chú thích riêng cho Ethan; bài đã đăng. | Phụ huynh của Ethan và phụ huynh của Noah mở bài. | Phụ huynh của Ethan đọc được chú thích riêng; phụ huynh của Noah không thấy. | FR-005; BR-006; DATA-001 |
| AC-007 | Bài đã đăng, người xem là Tagged children only, gắn Ethan. | Phụ huynh của Noah cùng lớp mở bảng tin. | Không thấy bài. | FR-006; BR-007 |
| AC-008 | Người xem là Tagged children only, chưa gắn trẻ. | Farah chọn Next. | Không đi tiếp; hiển thị “Gắn ít nhất một trẻ.” | VAL-004 |
| AC-009 | Bài chưa có ảnh, video. | Farah chọn Next. | Không đi tiếp; hiển thị “Thêm ít nhất một ảnh hoặc video.” | VAL-003 |
| AC-010 | Giới hạn video là 2 phút. | Farah chọn video dài 2 phút 30 giây. | Video không được thêm; hiển thị “Video tối đa 2 phút.” | BR-002; VAL-002 |
| AC-011 | Farah tạo album “Water Play Week” cho lớp Sunbeams. | Giáo viên khác của lớp Sunbeams mở danh sách Album. | Có “Water Play Week”. | FR-007; BR-008 |

## 6.2 BBA-235: US-002 - Xem lại, đăng hoặc gửi duyệt

### User Story

Là Teacher, tôi muốn xem lại bài trước khi gửi và biết ai sẽ duyệt, để phụ huynh nhận đúng nội dung.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-008 | Xem lại bài trước khi gửi. |
| FR-009 | Đăng bài ngay khi centre không bật duyệt ảnh. |
| FR-010 | Gửi duyệt khi centre bật duyệt ảnh. |
| FR-011 | Hiển thị bài trên bảng tin và đưa ảnh vào album khi bài được đăng. |

### Functional Flow - Main

1\. Hệ thống hiển thị màn xem lại: ảnh, chú thích, người xem, số trẻ được gắn, album (FR-008).
2\. Centre bật duyệt ảnh: giáo viên chọn Send for review; bài chờ duyệt (FR-010, BR-009).
3\. Bài được duyệt: hệ thống đăng bài trên bảng tin và đưa ảnh vào album (FR-011, BR-010, BR-011).

### Functional Flow - Alternative

1\. Centre không bật duyệt ảnh: giáo viên chọn Post; bài được đăng ngay (FR-009, BR-009).
2\. Giáo viên chọn Back để sửa bài (FR-008).

### Functional Flow - Exceptions

1\. Gửi không thành công. Hệ thống giữ nội dung bài và cho gửi lại (VAL-005).
2\. Trẻ được gắn mất media consent trước khi gửi. Hệ thống không gửi và chỉ ra trẻ đó (VAL-006).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-009 | Cài đặt duyệt ảnh của centre tại lúc gửi quyết định nút hiển thị: Send for review khi bật, Post khi tắt. Bài gửi duyệt có trạng thái Waiting for review và phụ huynh chưa thấy. |
| BR-010 | Bài đã đăng có trạng thái Posted, hiển thị trên bảng tin của người xem đã chọn; phụ huynh thuộc nhóm người xem nhận thông báo trong ứng dụng. |
| BR-011 | Ảnh của bài Posted được đưa vào album của lớp, album của từng trẻ được gắn trong ảnh, album theo tag và album đã chọn. Bài có người xem là Tagged children only thì ảnh không hiển thị cho phụ huynh khác trong album của lớp. |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-005 | Mất kết nối hoặc lỗi khi gửi. | Không gửi. Giữ nội dung bài. Hiển thị: “Chưa gửi được. Thử lại.” |
| VAL-006 | Trẻ được gắn không còn media consent tại lúc gửi. | Không gửi. Hiển thị: “{Tên trẻ} không còn media consent. Bỏ trẻ khỏi bài để gửi.” |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-235: UI-US-002-01 - Review before posting |  |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Xem lại bài | Màn hình | — | — | FR-008 | Ảnh, video, chú thích chung, chú thích riêng, người xem, số trẻ được gắn, album ảnh sẽ vào. |
| Người duyệt | Text | — | Hiện khi centre bật duyệt ảnh | BR-009 | Tên hoặc vai trò người duyệt. |
| Back | Nút | — | — | FR-008 | Quay lại sửa, giữ nội dung đã nhập. |
| Post / Send for review | Nút | — | Theo cài đặt của centre | BR-009; VAL-005; VAL-006 | Đăng bài hoặc gửi duyệt. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-002 | Lưu trạng thái bài, thời điểm gửi, thời điểm đăng, người xem, album ảnh đã vào. Ghi lịch sử: tạo, gửi duyệt, đăng. |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-012 | Bài có 4 ảnh, gắn 2 trẻ, người xem Whole class. | Farah chọn Next. | Màn xem lại hiển thị 4 ảnh, chú thích, Whole class, 2 trẻ được gắn và các album. | FR-008 |
| AC-013 | Small Wonder Tampines bật duyệt ảnh. | Farah mở màn xem lại và gửi bài. | Nút là Send for review, có tên người duyệt; bài là Waiting for review; phụ huynh chưa thấy bài. | FR-010; BR-009; DATA-002 |
| AC-014 | Centre không bật duyệt ảnh. | Farah chọn Post. | Bài là Posted; phụ huynh của lớp thấy bài và nhận thông báo. | FR-009; FR-011; BR-009; BR-010 |
| AC-015 | Bài Whole class đã đăng: ảnh 1 gắn Ethan, ảnh 2 không gắn trẻ, tag Water play. | Mở các album. | Album lớp Sunbeams và album Water play có 2 ảnh; album của Ethan chỉ có ảnh 1. | FR-011; BR-011 |
| AC-016 | Bài Tagged children only đã đăng, gắn Ethan. | Phụ huynh của Noah mở album của lớp. | Không thấy ảnh của bài. | BR-011 |
| AC-017 | Thiết bị mất kết nối. | Farah chọn Post. | Hiển thị “Chưa gửi được. Thử lại.”; ảnh, chú thích, trẻ được gắn còn nguyên. | VAL-005 |
| AC-018 | Phụ huynh của Ethan rút media consent khi Farah đang soạn bài. | Farah chọn Post. | Không gửi; hiển thị “Ethan không còn media consent. Bỏ trẻ khỏi bài để gửi.” | VAL-006 |

## 6.3 BBA-235: US-003 - Theo dõi và sửa bài bị trả lại

### User Story

Là Teacher, tôi muốn thấy bài nào bị trả lại và vì sao, để sửa và gửi lại ngay trên điện thoại.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-012 | Xem danh sách bài của lớp và trạng thái; lọc theo lớp, trạng thái. |
| FR-013 | Xem nhận xét của bài bị trả lại. |
| FR-014 | Sửa bài bị trả lại và gửi lại. |

### Functional Flow - Main

1\. Giáo viên mở Class updates và xem trạng thái các bài (FR-012, BR-012).
2\. Giáo viên mở bài Sent back và đọc nhận xét, tên người trả lại, thời điểm (FR-013).
3\. Giáo viên sửa ảnh, trẻ được gắn, tag hoặc chú thích rồi chọn Resubmit. Bài về Waiting for review (FR-014, BR-013).

### Functional Flow - Alternative

1\. Giáo viên lọc danh sách theo lớp hoặc trạng thái (FR-012).

### Functional Flow - Exceptions

1\. Bài sửa chưa đủ điều kiện gửi. Hệ thống báo lỗi như khi tạo bài (VAL-001 đến VAL-006).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-012 | Bài có một trong ba trạng thái: Waiting for review, Sent back, Posted. Giáo viên thấy bài của các lớp mình được phân công. |
| BR-013 | Chỉ người đăng sửa được bài Sent back. Bài Waiting for review, Posted chỉ xem. |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| — | Dùng VAL-001 đến VAL-006. | — |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-235: UI-US-003-01 - Class updates |  |
| BBA-235: UI-US-003-02 - Sent-back update |  |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Bộ lọc Class / Status | Chọn | — | All | FR-012 | Lọc danh sách. |
| Danh sách bài | Danh sách | — | Mới nhất trước | BR-012 | Ảnh, chú thích, lớp, người đăng, ngày, trạng thái. |
| Nhận xét của người duyệt | Khối thông tin | — | Hiện khi bài Sent back | FR-013 | Nhận xét, tên người trả lại, thời điểm. |
| Resubmit | Nút | — | Hiện với người đăng khi bài Sent back | FR-014; BR-013 | Gửi duyệt lại. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-003 | Ghi lịch sử mỗi lần sửa và gửi lại: người thực hiện, thời điểm, nội dung trước và sau. |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-019 | Farah có 1 bài Sent back, 1 bài Waiting for review, 2 bài Posted. | Farah lọc Status = Sent back. | Danh sách còn 1 bài. | FR-012; BR-012 |
| AC-020 | Bài của Farah bị trả lại với nhận xét “Ảnh 2 lộ bảng tên của trẻ”. | Farah mở bài. | Hiển thị nhận xét, tên người trả lại, thời điểm. | FR-013 |
| AC-021 | Bài của Farah là Sent back. | Farah thay ảnh 2 và chọn Resubmit. | Bài là Waiting for review; lịch sử có lần gửi lại. | FR-014; BR-013; DATA-003 |
| AC-022 | Bài của Farah là Waiting for review. | Farah mở bài. | Bài chỉ xem; không có nút sửa, Resubmit. | BR-013 |

# 7. Câu hỏi mở

| OQ | Người chốt | Câu hỏi | Bản nháp đang viết theo |
|---|---|---|---|
| OQ-001 | BBA | Bài cho sự kiện gồm nhiều lớp (Event update) có làm trong Sprint 7 không? Mô tả BBA-235 chỉ nêu bài của một lớp. | Không làm; một bài thuộc một lớp. |
| OQ-002 | BBA | Giáo viên được chọn chỉ phụ huynh của trẻ được gắn xem bài, hay cả lớp luôn thấy? | Có hai lựa chọn, mặc định cả lớp. |
| OQ-003 | BBA | Ai được đăng bài: Teacher, Centre Director, HQ? BBA chưa trả lời ở BBA-545. | Teacher, Senior Teacher của lớp. |
| OQ-004 | BBA | Giới hạn video là 2 phút hay 90 giây (prototype)? Đặt theo brand ở đâu? | Mặc định 2 phút. |
| OQ-005 | BBA | Một bài tối đa bao nhiêu ảnh, mỗi tệp tối đa bao nhiêu MB? | Chưa có giới hạn. |
| OQ-006 | BBA | Consent template nào là media consent? | Media consent có kết quả Agreed và còn hiệu lực. |
| OQ-007 | Hai Nguyen | Xác nhận các quy tắc do BA đề xuất: chú thích chung không bắt buộc; kiểm tra lại media consent khi gửi; giữ nội dung khi gửi lỗi. | Như mục UI của US-001, VAL-005, VAL-006. |

# 8. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRS này |
|---|---|
| Bài cập nhật lớp (Class update) | Bài đăng ảnh, video của một lớp gửi tới phụ huynh; trên Teacher App tạo bằng Post a moment. |
| Media consent | Đồng ý của phụ huynh cho dùng ảnh của trẻ, còn hiệu lực. |
| Chú thích riêng | Dòng chú thích dành cho một trẻ, chỉ phụ huynh của trẻ đó đọc được. |
| Người xem (Audience) | Nhóm phụ huynh thấy bài: Whole class hoặc Tagged children only. |
| Bảng tin (Feed) | Danh sách bài đã đăng trên Parents App và Teacher App. |
