**[FRS] Duyệt ảnh bài cập nhật lớp và gỡ ảnh khi trẻ rời centre (BBA-211, BBA-212)**

Dự án: Busy Bees Asia CRM / SMS     Module: Learning › Class updates, Gallery

==Tính năng: Duyệt, bỏ từng ảnh, trả lại bài cập nhật lớp; gỡ ảnh của trẻ khỏi album phụ huynh khi trẻ thôi học hoặc tốt nghiệp==

Mã tài liệu: FRS-S7_BBA-211_BBA-212

==Phiên bản: 0.2     Trạng thái: Chờ xác nhận     Ngày: 30/12/2026==

Người soạn: Business Analysis     Người duyệt: Hai Nguyen     Xác nhận: BBA

# 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 23/12/2026 | Business Analysis | Tạo tài liệu cho BBA-211, BBA-212. | Chờ xác nhận |
| ==0.2== | ==30/12/2026== | Business Analysis | ==BBA-211 cập nhật theo prototype: duyệt ngay ở danh sách Class updates; bộ lọc Class, Posted by, Status; hiển thị loại bài, trẻ được gắn, Post content, album ảnh sẽ vào; bỏ được từng ảnh của bài đã đăng; hoạt động không tạo album. Bỏ: màn Waiting for review riêng, khối History. BBA-212 không đổi.== | Chờ xác nhận |

# 2. Mục tiêu và bối cảnh

Khi centre bật duyệt ảnh, bài cập nhật lớp có ảnh hoặc video phải được Centre Director hoặc người được giao quyền duyệt trước khi phụ huynh xem được. Người duyệt bỏ được từng ảnh không phù hợp, hoặc trả lại bài kèm nhận xét để giáo viên sửa và gửi lại. Khi trẻ thôi học hoặc tốt nghiệp, hệ thống gỡ ảnh của trẻ khỏi album phụ huynh theo chính sách lưu ảnh và giữ bản ghi nội bộ.

# 3. Phạm vi

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| **Duyệt ảnh (BBA-211), trên web, tại màn Class updates:** ==danh sách bài cập nhật; xem bài, bỏ từng ảnh, duyệt, trả lại kèm nhận xét; bỏ từng ảnh của bài đã đăng; giáo viên sửa và gửi lại bài bị trả lại.==<br>**Gỡ ảnh khi trẻ rời centre (BBA-212):** áp dụng chính sách lưu ảnh khi trẻ thôi học hoặc tốt nghiệp; giữ ảnh nội bộ; lịch sử xử lý. | Bật, tắt duyệt ảnh của centre (BBA-237).<br>==Tạo, sửa, xóa bài trên web; danh mục hoạt động (Activity tags).==<br>Tạo bài cập nhật trên Teacher App (BBA-235); duyệt trên CD App (BBA-236).<br>Màn hình cài đặt chính sách lưu ảnh (OQ-001).<br>Thu hồi bài đã đăng; tải ảnh, watermark, thích bài đăng (BBA-180). |

# 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| Centre Director | Centre của mình. | ==Xem, bỏ từng ảnh, duyệt, trả lại bài cập nhật.== |
| Người được giao quyền duyệt ảnh | Centre được giao, trong thời hạn được giao. | Như Centre Director đối với bài cập nhật. |
| Teacher, Senior Teacher | ==Bài của lớp mình phụ trách.== | ==Xem bài và trạng thái; xem nhận xét, sửa và gửi lại bài của mình khi bị trả lại.== |
| ==HQ Admin, HQ Curriculum== | Mọi centre. | ==Chỉ xem bài cập nhật.== |
| Nhân viên có quyền xem Gallery | Centre được phân quyền. | Xem ảnh nội bộ và lịch sử gỡ ảnh của trẻ đã rời centre. |
| Hệ thống | Mọi centre. | Đăng bài đã duyệt, đưa ảnh vào album, gỡ ảnh theo chính sách, ghi lịch sử. |

# 5. Tổng quan và phân rã tính năng

| **Module** | **Tính năng** | **Mô tả** | **User Story** |
|---|---|---|---|
| **Class updates** | Duyệt bài cập nhật | ==Xem danh sách và nội dung bài, bỏ từng ảnh, duyệt để đăng cho phụ huynh.== | US-001 |
| Class updates | Trả lại và gửi lại | Trả lại bài kèm nhận xét; giáo viên sửa và gửi lại. | US-002 |
| **Gallery** | Gỡ ảnh khi trẻ rời centre | Gỡ ảnh của trẻ khỏi album phụ huynh theo chính sách lưu ảnh. | US-003 |

# 6. Yêu cầu chức năng theo User Story

## 6.1 BBA-211: US-001 - Duyệt bài cập nhật có ảnh

### User Story

Là Centre Director, tôi muốn xem từng ảnh của bài cập nhật và duyệt trước khi đăng, để phụ huynh chỉ thấy ảnh phù hợp.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-001 | ==Xem danh sách bài cập nhật; tìm kiếm; lọc theo lớp, người đăng, trạng thái.== |
| FR-002 | ==Xem nội dung bài: loại bài, lớp, người đăng, trạng thái, người xem, trẻ được gắn, Caption, Post content, ghi chú riêng, album, ảnh, video.== |
| FR-003 | ==Bỏ từng ảnh, video khỏi bài trước khi duyệt.== |
| FR-004 | ==Duyệt bài để đăng cho phụ huynh.== |
| FR-005 | ==Bỏ từng ảnh, video của bài đã đăng.== |

### Functional Flow - Main

1\. ==Người duyệt mở Learning › Class updates. Hệ thống hiển thị danh sách bài cập nhật của centre (FR-001, BR-001, BR-002).==
2\. ==Người duyệt chọn Approve ở menu ⋯ của bài Waiting for review. Hệ thống mở form Review update với nội dung bài và các album ảnh sẽ vào (FR-002, BR-005).==
3\. ==Người duyệt xem từng ảnh, video rồi chọn Approve trong form. Hệ thống đăng bài, đưa ảnh vào album và thông báo cho phụ huynh (FR-004, BR-004, BR-005).==

### Functional Flow - Alternative

1\. ==Người duyệt chọn Remove photo ở một ảnh rồi chọn Approve. Hệ thống đăng bài với các ảnh còn lại (FR-003, BR-003).==
2\. ==Người duyệt mở bài Posted, chọn Remove photo ở một ảnh rồi chọn Save. Phụ huynh không còn thấy ảnh đó (FR-005, BR-003).==
3\. ==Centre tắt duyệt ảnh. Bài được đăng ngay (BR-001).==

### Functional Flow - Exceptions

1\. Bỏ ảnh, video cuối cùng của bài. Hệ thống không cho bỏ (VAL-001).
2\. Trẻ được gắn không còn media consent còn hiệu lực. Hệ thống không cho duyệt (VAL-002).
3\. ==Bài Tagged children only không còn trẻ được gắn sau khi bỏ ảnh. Hệ thống không lưu (VAL-003).==
4\. ==Bài đã được người khác xử lý. Hệ thống không lưu và hiển thị trạng thái mới nhất (VAL-004).==

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-001 | ==Centre bật duyệt ảnh: bài ở trạng thái Waiting for review và phụ huynh chưa thấy cho tới khi bài được duyệt. Centre tắt duyệt ảnh: bài được đăng ngay, không cần duyệt.== |
| BR-002 | ==Người duyệt là Centre Director của centre hoặc nhân viên được giao quyền Review class update photos còn hiệu lực. Chỉ cần một người duyệt. Các vai trò khác không có Approve, Send back, Remove photo.== |
| BR-003 | ==Người duyệt bỏ được từng ảnh, video của bài Waiting for review và bài Posted. Ảnh, video bị bỏ không vào album, phụ huynh không thấy; trong bài trên web, ảnh đó có nhãn Removed. Bài phải còn ít nhất một ảnh hoặc video.== |
| BR-004 | Bài đã duyệt có trạng thái Posted; thời điểm đăng là thời điểm duyệt. Phụ huynh thuộc nhóm người xem của bài nhận thông báo trong ứng dụng. |
| BR-005 | ==Khi bài là Posted, mỗi ảnh, video vào: album đã chọn; album của lớp; album của từng trẻ được gắn trong ảnh; album của từng lĩnh vực được gắn. Hoạt động không tạo album. Bài Tagged children only thì ảnh chỉ hiển thị cho phụ huynh của trẻ được gắn, ở mọi album.== |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | Bỏ ảnh hoặc video cuối cùng của bài. | ==Không bỏ. Bài Waiting for review hiển thị: “Bài phải còn ít nhất một ảnh hoặc video. Trả lại bài nếu không ảnh nào phù hợp.” Bài Posted hiển thị: “Cần giữ lại ít nhất một ảnh hoặc video.”== |
| VAL-002 | Trẻ được gắn không có media consent còn hiệu lực tại lúc duyệt. | Không duyệt. Hiển thị: “{Tên trẻ} không có media consent. Trả lại bài để giáo viên sửa.” |
| VAL-003 | ==Bài Tagged children only không còn trẻ được gắn trong các ảnh còn lại khi Approve hoặc Save.== | ==Không lưu. Hiển thị: “Giữ ít nhất một trẻ được gắn.”== |
| VAL-004 | ==Bài đã được người khác xử lý hoặc sửa từ khi mở.== | Không lưu. Hiển thị: “Bài này đã được xử lý.” và trạng thái mới nhất. |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| ==BBA-211: UI-US-001-01 - Class updates== | ==Learning › Class updates: https://prototypeweb-six.vercel.app/index.html?sprint=7&tab=moderation== |
| BBA-211: UI-US-001-02 - Review update | ==⋯ › Approve ở bài Waiting for review== |
| ==BBA-211: UI-US-001-03 - Class update== | ==⋯ › View, hoặc chọn tên bài== |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| **Màn Class updates** |  |  |  |  |  |
| ==Tìm kiếm== | ==Ô tìm kiếm== | — | Trống | FR-001 | ==Tìm theo Caption, Post content, người đăng, tên trẻ được gắn.== |
| ==Bộ lọc Class / Posted by / Status== | Chọn | — | All | FR-001 | ==Các bộ lọc áp dụng đồng thời. Status gồm Waiting for review, Posted, Sent back. Nút Clear filters bỏ mọi bộ lọc.== |
| ==Bảng bài cập nhật== | ==Bảng== | — | ==Bài cập nhật gần nhất hiển thị trước== | FR-001; BR-002 | ==Cột: Post content (Caption và nội dung bài), Class, Posted by, Created on, Updated, Media (số ảnh, video), Children (số trẻ được gắn), Status, Actions. Created on là lúc giáo viên gửi bài. Phân trang 20 / 50 / 100 dòng.== |
| ==⋯ của bài== | ==Menu== | — | ==Theo quyền và trạng thái== | BR-002; BR-007 | ==Người duyệt: Approve ở bài Waiting for review. Người đăng: Edit ở bài Sent back. Mọi người xem được bài: View.== |
| **Form Review update, Class update** |  |  |  |  |  |
| ==Thông tin bài== | Text | — | ==Chỉ đọc== | FR-002 | ==Class, Posted by kèm thời điểm, Status, Post type (Class update hoặc Event update), Audience, Tagged children, Caption, Post content, Album, ghi chú riêng của từng trẻ. Tagged children gồm trẻ được gắn ở bài và ở ảnh, mỗi trẻ một lần.== |
| ==Albums after posting== | Danh sách | — | ==Bài Posted: Albums== | BR-005 | ==Các album ảnh sẽ vào, kèm số ảnh, video của từng album; đổi theo ảnh bị bỏ.== |
| Ảnh, video | Lưới ảnh | — | — | FR-002; BR-003 | ==Mỗi ảnh có tên trẻ được gắn, lĩnh vực, hoạt động, nút Full screen. Ảnh đã bỏ có nhãn Removed.== |
| ==Remove photo== | Nút trên ảnh | — | ==Hiện với người duyệt ở bài Waiting for review, Posted== | FR-003; FR-005; VAL-001 | ==Đánh dấu bỏ ảnh; chọn Undo để giữ lại trước khi Approve hoặc Save.== |
| Approve | Nút | — | ==Hiện ở bài Waiting for review== | FR-004; VAL-002; VAL-003; VAL-004 | ==Đăng bài với các ảnh còn lại.== |
| Send back | Nút | — | ==Hiện ở bài Waiting for review== | US-002 | Mở hộp nhập nhận xét. |
| ==Save== | Nút | — | ==Hiện với người duyệt ở bài Posted== | FR-005; VAL-003; VAL-004 | ==Lưu các ảnh bị bỏ của bài đã đăng.== |
| ==Cancel== | Nút | — | — | — | ==Đóng form, không lưu.== |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-001 | ==Lưu trên bài: người duyệt, thời điểm duyệt, ảnh, video bị bỏ, người bỏ, thời điểm bỏ, trạng thái cũ, trạng thái mới. Dữ liệu này không sửa, xóa được.== |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-001 | ==Small Wonder Tampines bật duyệt ảnh. Farah gửi bài của lớp Sunbeams có 3 ảnh.== | ==Phụ huynh lớp Sunbeams mở Parents App; Centre Director mở Class updates, lọc Status là Waiting for review.== | ==Phụ huynh không thấy bài. Centre Director thấy bài với Media là 3, Status là Waiting for review, menu ⋯ có Approve.== | FR-001; BR-001 |
| AC-002 | Centre khác tắt duyệt ảnh. | Teacher gửi bài có ảnh. | ==Bài là Posted ngay; menu ⋯ của bài không có Approve.== | BR-001 |
| AC-003 | Senior Teacher Sarah được giao quyền Review class update photos tới 31/01/2027. | ==Sarah mở Class updates ngày 31/01/2027 và ngày 01/02/2027.== | ==Ngày 31/01/2027 Sarah thấy và duyệt được bài; ngày 01/02/2027 không duyệt được, hiển thị “Quyền duyệt bài cập nhật của bạn đã hết hạn.”== | BR-002 |
| AC-004 | ==Bài của lớp Sunbeams có 3 ảnh, cả 3 ảnh gắn Ethan và Noah, lĩnh vực Literacy, hoạt động “Story time”, album “Water Play Week”.== | ==Centre Director mở form Review update và chọn Approve lúc 15:00 ngày 12/01/2027.== | ==Bài là Posted, thời điểm đăng 15:00 ngày 12/01/2027; phụ huynh nhận thông báo; 3 ảnh có trong “Water Play Week”, album của Sunbeams, của Ethan, của Noah và của Literacy; không có album “Story time”.== | FR-002; FR-004; BR-004; BR-005 |
| AC-005 | ==Bài Waiting for review có 3 ảnh.== | ==Centre Director chọn Remove photo ở ảnh thứ 2 rồi chọn Approve.== | ==Phụ huynh thấy 2 ảnh; ảnh thứ 2 không có trong album; trong bài trên web, ảnh thứ 2 có nhãn Removed.== | FR-003; BR-003; DATA-001 |
| AC-006 | ==Bài Posted có 2 ảnh.== | ==Centre Director mở bài, chọn Remove photo ở ảnh thứ 1 rồi chọn Save.== | ==Bài vẫn là Posted; phụ huynh chỉ còn thấy ảnh thứ 2; ảnh thứ 1 không còn trong album.== | FR-005; BR-003 |
| AC-007 | ==Một bài Waiting for review và một bài Posted, mỗi bài có 1 ảnh.== | ==Centre Director chọn Remove photo ở ảnh của từng bài.== | ==Ảnh không bị bỏ; hiển thị thông báo tương ứng ở VAL-001.== | BR-003; VAL-001 |
| AC-008 | Bài gắn Mia. Phụ huynh của Mia đã rút media consent sau khi giáo viên gửi bài. | Centre Director chọn Approve. | Không duyệt; hiển thị “Mia không có media consent. Trả lại bài để giáo viên sửa.” | VAL-002 |
| AC-009 | ==Bài Tagged children only có 2 ảnh; chỉ ảnh thứ 1 gắn Ethan, ảnh thứ 2 không gắn trẻ nào.== | ==Centre Director bỏ ảnh thứ 1 rồi chọn Approve.== | ==Không lưu; hiển thị “Giữ ít nhất một trẻ được gắn.”; bài vẫn là Waiting for review.== | VAL-003 |
| AC-010 | Centre Director và Sarah cùng mở một bài; Sarah đã duyệt. | Centre Director chọn Approve. | Không lưu; hiển thị “Bài này đã được xử lý.” và trạng thái Posted. | VAL-004 |
| AC-011 | ==Bài Event update, 2 ảnh. Ethan được gắn ở bài và ở ảnh 1; Noah chỉ được gắn ở ảnh 2.== | ==HQ Admin mở bài.== | ==Post type là Event update; Tagged children là Ethan, Noah, mỗi trẻ một lần; không có Approve, Send back, Remove photo.== | FR-002; BR-002 |

## 6.2 BBA-211: US-002 - Trả lại bài cập nhật và gửi lại

### User Story

Là Centre Director, tôi muốn trả lại bài chưa phù hợp kèm nhận xét, để giáo viên biết phải sửa gì và gửi lại.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-006 | Trả lại bài cập nhật kèm nhận xét. |
| FR-007 | Giáo viên xem nhận xét của bài bị trả lại. |
| FR-008 | Giáo viên sửa bài bị trả lại và gửi duyệt lại. |

### Functional Flow - Main

1\. ==Người duyệt chọn Send back trong form Review update, nhập nhận xét và xác nhận. Hệ thống chuyển bài sang Sent back và thông báo cho giáo viên (FR-006, BR-006).==
2\. Giáo viên mở bài Sent back, xem nhận xét, tên người trả lại và thời điểm (FR-007).
3\. ==Giáo viên chọn Edit, sửa bài rồi chọn Resubmit. Bài về Waiting for review (FR-008, BR-007).==

### Functional Flow - Alternative

1\. Người duyệt chọn Cancel trong hộp nhập nhận xét. Bài giữ nguyên trạng thái (FR-006).

### Functional Flow - Exceptions

1\. Chưa nhập nhận xét. Hệ thống không trả lại bài (VAL-005).
2\. Bài đã được người khác xử lý. Hệ thống không lưu (VAL-004).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-006 | ==Trả lại áp cho cả bài và bắt buộc có nhận xét. Ảnh đang đánh dấu bỏ trong form vẫn được giữ trong bài để giáo viên sửa. Bài bị trả lại không hiển thị cho phụ huynh.== |
| BR-007 | ==Chỉ người đăng sửa và gửi lại bài Sent back, trên web hoặc Teacher App (BBA-235). Bài gửi lại được duyệt như bài mới.== |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-005 | Trả lại nhưng chưa nhập nhận xét. | Không trả lại. Hiển thị: “Nhập nhận xét để giáo viên biết cần sửa gì.” |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-211: UI-US-002-01 - Send back | ==Nút Send back trong form Review update== |
| ==BBA-211: UI-US-002-02 - Edit update== | ==⋯ › Edit ở bài Sent back== |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Comment | Văn bản nhiều dòng | Có | Trống | VAL-005 | Nhận xét gửi giáo viên. |
| Cancel / Send back | Nút | — | — | FR-006 | Cancel đóng hộp, không lưu; Send back trả lại bài. |
| Nhận xét của người duyệt | Khối thông tin | — | ==Hiện ở đầu bài Sent back== | FR-007 | Nhận xét, tên người trả lại, thời điểm. |
| Form sửa bài | Form | — | Nội dung đã gửi | FR-008; BR-007 | ==Sửa ảnh, trẻ được gắn, lĩnh vực, hoạt động, album, người xem, Caption, Post content, ghi chú riêng của trẻ. Trên web chỉ thêm được ảnh; video thêm từ Teacher App.== |
| Resubmit | Nút | — | Hiện khi bài Sent back | FR-008 | Gửi duyệt lại. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-002 | Lưu mỗi lần trả lại và gửi lại: người thực hiện, thời điểm, nhận xét, nội dung bài trước và sau khi sửa. |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-012 | Bài của Farah đang Waiting for review. | ==Centre Director mở form Review update, đánh dấu bỏ ảnh 2, chọn Send back, nhập “Ảnh 2 lộ bảng tên của trẻ” và xác nhận.== | ==Bài là Sent back, còn đủ ảnh; Farah nhận thông báo; phụ huynh không thấy bài.== | FR-006; BR-006 |
| AC-013 | Hộp Send back đang mở, chưa có nhận xét. | Centre Director chọn Send back. | Bài vẫn là Waiting for review; hiển thị thông báo ở VAL-005. | VAL-005 |
| AC-014 | Bài của Farah là Sent back. | Farah mở bài. | Hiển thị nhận xét, tên Centre Director và thời điểm trả lại. | FR-007 |
| AC-015 | Bài của Farah là Sent back. | Farah thay ảnh 2 và chọn Resubmit. | ==Bài về Waiting for review; Centre Director thấy ảnh 2 mới và duyệt được bài.== | FR-008; BR-007; DATA-002 |
| AC-016 | Bài của Farah là Sent back. | Giáo viên khác cùng lớp mở bài. | Không có nút sửa, Resubmit. | BR-007 |

## 6.3 BBA-212: US-003 - Gỡ ảnh của trẻ khi trẻ rời centre

### User Story

Là HQ Admin, tôi muốn ảnh của trẻ đã thôi học hoặc tốt nghiệp được gỡ khỏi album phụ huynh theo chính sách lưu ảnh, để tuân thủ quy định bảo vệ dữ liệu cá nhân.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-009 | Xác định ngày gỡ ảnh khi trẻ thôi học hoặc tốt nghiệp. |
| FR-010 | Gỡ ảnh của trẻ khỏi album phụ huynh vào ngày gỡ ảnh. |
| FR-011 | Giữ ảnh và tag gốc để nhân viên có quyền xem nội bộ. |
| FR-012 | Xem lịch sử gỡ ảnh của trẻ. |

### Functional Flow - Main

1\. Trẻ có trạng thái Withdrawn hoặc Graduated. Hệ thống tính ngày gỡ ảnh theo chính sách lưu ảnh (FR-009, BR-008, BR-009).
2\. Tới ngày gỡ ảnh, hệ thống gỡ tag của trẻ và ẩn ảnh khỏi album phụ huynh (FR-010, BR-010).
3\. Hệ thống ghi lịch sử: trẻ, lý do, ngày gỡ, số ảnh đã gỡ tag, số ảnh đã ẩn (FR-012, BR-012).

### Functional Flow - Alternative

1\. Nhân viên có quyền mở Gallery nội bộ và xem ảnh của trẻ đã rời centre, kèm tag gốc (FR-011, BR-011).
2\. Trẻ học lại trước ngày gỡ ảnh. Hệ thống không gỡ ảnh (BR-009).

### Functional Flow - Exceptions

1\. Gỡ ảnh bị lỗi giữa chừng. Hệ thống chạy lại phần chưa xong và ghi lịch sử lần lỗi (BR-012).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-008 | Quy tắc áp cho trẻ có trạng thái Withdrawn (thôi học) hoặc Graduated (tốt nghiệp). Trẻ tạm nghỉ và trẻ chuyển centre không bị gỡ ảnh. |
| BR-009 | Phụ huynh còn thấy ảnh tới hết ngày rời centre cộng số tháng lưu ảnh trong chính sách; ngày gỡ ảnh là ngày tiếp theo. 0 tháng là gỡ vào ngày sau ngày rời centre. Ngày rời centre là ngày học cuối hoặc ngày tốt nghiệp. Trẻ học lại trước ngày gỡ ảnh thì không gỡ. |
| BR-010 | Vào ngày gỡ ảnh: album riêng của trẻ không còn hiển thị cho phụ huynh; ảnh chỉ gắn trẻ này bị ẩn với mọi phụ huynh; ảnh gắn nhiều trẻ được gỡ tag của trẻ này và vẫn hiển thị cho phụ huynh khác. |
| BR-011 | Ảnh, tag gốc và bài cập nhật vẫn lưu nội bộ, chỉ nhân viên có quyền xem được. |
| BR-012 | Mỗi lần xử lý được ghi lịch sử, gồm cả lần lỗi và lần chạy lại. Lịch sử chỉ xem, không sửa, xóa. |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| — | Không có: hệ thống tự xử lý. | — |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-212: UI-US-003-01 - Lịch sử gỡ ảnh của trẻ |  |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Nhãn trẻ đã rời centre | Nhãn trên album nội bộ | — | Withdrawn hoặc Graduated | BR-011 | Hiển thị kèm ngày rời centre và ngày gỡ ảnh. |
| Lịch sử gỡ ảnh | Danh sách | — | Mới nhất trước | FR-012; BR-012 | Tên trẻ, lý do, ngày rời centre, ngày gỡ, số ảnh gỡ tag, số ảnh ẩn, kết quả. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-003 | Lưu theo từng trẻ: ngày rời centre, chính sách đã áp, ngày gỡ ảnh, danh sách ảnh đã gỡ tag hoặc ẩn, tag gốc, kết quả xử lý. |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-017 | Chính sách lưu ảnh là 3 tháng. Noah thôi học, ngày học cuối 29/01/2027. | Phụ huynh của Noah mở Gallery ngày 29/04/2027 và ngày 30/04/2027. | Ngày 29/04/2027 còn thấy album của Noah; ngày 30/04/2027 không còn. | FR-009; FR-010; BR-009 |
| AC-018 | Chính sách lưu ảnh là 0 tháng. Rayyan tốt nghiệp ngày 18/12/2026. | Phụ huynh của Rayyan mở Gallery ngày 19/12/2026. | Không còn album của Rayyan. | BR-008; BR-009 |
| AC-019 | Ảnh A chỉ gắn Noah; ảnh B gắn Noah và Ethan. Tới ngày gỡ ảnh của Noah. | Phụ huynh của Ethan mở Gallery. | Không thấy ảnh A; thấy ảnh B, không có tag Noah. | BR-010 |
| AC-020 | Ảnh của Noah đã được gỡ khỏi album phụ huynh. | Nhân viên có quyền mở Gallery nội bộ. | Thấy ảnh A và ảnh B với tag gốc Noah. | FR-011; BR-011 |
| AC-021 | Zara tạm nghỉ từ 08/02/2027 tới 19/02/2027. | Phụ huynh của Zara mở Gallery trong thời gian tạm nghỉ. | Album của Zara vẫn hiển thị. | BR-008 |
| AC-022 | Noah học lại từ 01/03/2027, trước ngày gỡ ảnh. | Tới ngày gỡ ảnh đã tính trước đó. | Ảnh của Noah không bị gỡ. | BR-009 |
| AC-023 | Hệ thống đã gỡ 12 ảnh của Noah: 4 ảnh ẩn, 8 ảnh gỡ tag. | Người dùng mở lịch sử gỡ ảnh. | Có dòng của Noah: lý do Withdrawn, ngày rời centre, ngày gỡ, 4 ảnh ẩn, 8 ảnh gỡ tag. | FR-012; BR-012; DATA-003 |

# 7. Câu hỏi mở

| OQ | Người chốt | Câu hỏi | Bản nháp đang viết theo |
|---|---|---|---|
| OQ-001 | BBA | Chính sách lưu ảnh: giữ bao nhiêu tháng sau khi trẻ rời centre, đặt theo country hay brand, ai đặt và ở màn hình nào? | Chính sách có sẵn một giá trị là số tháng, 0 là gỡ ngay. |
| OQ-002 | BBA | Ảnh chụp chung vẫn hiển thị cho phụ huynh khác dù có mặt trẻ đã rời centre. Có chấp nhận không? | Giữ ảnh, chỉ gỡ tag. |
| OQ-003 | BBA | Có báo trước cho phụ huynh để tải ảnh trước ngày gỡ không? | Không thông báo. |
| OQ-004 | BBA | Trẻ học lại sau khi đã gỡ ảnh thì có khôi phục ảnh cũ không? | Chưa có quy tắc. |
| OQ-005 | BBA | Người có quyền duyệt được duyệt bài do chính mình đăng không? | Chưa chặn. |
| OQ-006 | Hai Nguyen | Xác nhận các quy tắc do BA đề xuất: thời điểm đăng là thời điểm duyệt; bài phải còn ít nhất một ảnh hoặc video; kiểm tra lại media consent khi duyệt; chỉ người đăng sửa bài bị trả lại; trẻ chuyển centre không bị gỡ ảnh. | Như BR-004, BR-007, BR-008, VAL-001, VAL-002. |

# 8. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRS này |
|---|---|
| Bài cập nhật lớp (Class update) | ==Bài đăng ảnh, video gửi tới phụ huynh: Class update cho một lớp, Event update cho sự kiện của một hoặc nhiều lớp.== |
| Waiting for review / Sent back / Posted | Bài đang chờ duyệt / bị trả lại / đã đăng cho phụ huynh. |
| Media consent | Đồng ý của phụ huynh cho dùng ảnh của trẻ, còn hiệu lực. |
| Album phụ huynh | Album ảnh hiển thị trên Parents App. |
| Chính sách lưu ảnh | Số tháng ảnh của trẻ còn hiển thị cho phụ huynh sau khi trẻ rời centre. |
