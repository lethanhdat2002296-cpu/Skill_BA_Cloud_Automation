**[FRS] Teacher App: tạo bài cập nhật lớp (BBA-235)**

Dự án: Busy Bees Asia CRM / SMS     Module: Teacher App › Class updates

Tính năng: Tạo bài Class hoặc Event với nhiều ảnh, video; gắn trẻ; viết nội dung chung và ghi chú riêng cho từng trẻ; chọn người xem, album; gửi duyệt hoặc đăng; sửa bài bị trả lại

Mã tài liệu: FRS-S7_BBA-235

==Phiên bản: 0.3     Trạng thái: Chờ xác nhận     Ngày: 30/12/2026==

Người soạn: Business Analysis     Người duyệt: Hai Nguyen     Xác nhận: BBA

# 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 23/12/2026 | Business Analysis | Tạo tài liệu cho BBA-235. | Chờ xác nhận |
| 0.2 | 30/12/2026 | Business Analysis | Cập nhật theo prototype và góp ý của BA ngày 30/12: thêm loại bài Event cho nhiều lớp; đổi lớp ở đầu màn hình; chụp ảnh, quay video trong ứng dụng; giới hạn dung lượng tệp theo brand; lĩnh vực lấy từ checklist của lớp; hoạt động và album thuộc lớp; thêm Post content, ghi chú cho từng trẻ; quy tắc ảnh vào album. Bỏ: OQ-001, OQ-002, OQ-004 đã có câu trả lời. | Chờ xác nhận |
| ==0.3== | 30/12/2026 | Business Analysis | ==Sửa theo comment và bản BA chỉnh tay: giáo viên chỉ chọn lớp mình phụ trách; đổi loại bài hoặc đổi lớp thì reset để chọn lại; làm rõ cài đặt duyệt ảnh không nằm trên app; chọn album là bắt buộc; hoạt động không tạo album. Bỏ: hỏi xác nhận khi đổi lớp, phần câu hỏi mở.== | Chờ xác nhận |

# 2. Mục tiêu và bối cảnh

Giáo viên chụp hoặc chọn ảnh, video một lần, gắn trẻ, viết nội dung và gửi trong một lượt trên Teacher App, cho một lớp (Class) hoặc cho sự kiện của nhiều lớp (Event). Bài được gửi duyệt khi centre bật duyệt ảnh, hoặc đăng ngay khi centre không bật. Bài đã đăng hiển thị trên bảng tin và ảnh vào đúng album.

# 3. Phạm vi

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| **Teacher App:** tạo bài Class của một lớp, bài Event của nhiều lớp với nhiều ảnh, video; gắn trẻ có media consent; lĩnh vực học tập, hoạt động; nội dung chung, ghi chú riêng cho trẻ; chọn người xem; chọn album; xem lại trước khi gửi; đăng hoặc gửi duyệt; xem trạng thái; sửa và gửi lại bài bị trả lại. | Duyệt, bỏ ảnh, trả lại bài (BBA-211, BBA-236); bật, tắt duyệt ảnh (BBA-237).<br>==Tạo, sửa, xóa bài trên web; màn hình cài đặt giới hạn dung lượng tệp.==<br>Thu hồi bài đã đăng; bình luận của phụ huynh.<br>Tải ảnh, watermark, thích bài đăng (BBA-180). |

# 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| Teacher, Senior Teacher | Lớp được phân công. | Tạo bài, đăng hoặc gửi duyệt, sửa và gửi lại bài của mình. |
| Phụ huynh | Lớp và trẻ của mình. | Xem bài đã đăng trên Parents App. |
| Hệ thống | Mọi centre. | Kiểm tra media consent, chuyển bài đi duyệt hoặc đăng, đưa ảnh vào album khi bài được đăng. |

# 5. Tổng quan và phân rã tính năng

| **Module** | **Tính năng** | **Mô tả** | **User Story** |
|---|---|---|---|
| **Class updates** | Soạn bài cập nhật | Chọn loại bài, lớp, ảnh, video, trẻ, lĩnh vực, hoạt động, nội dung, ghi chú cho trẻ, người xem, album. | US-001 |
| Class updates | Xem lại, đăng hoặc gửi duyệt | Xem lại bài; đăng ngay hoặc gửi duyệt theo cài đặt của centre. | US-002 |
| Class updates | Theo dõi và sửa bài bị trả lại | Xem trạng thái bài, nhận xét; sửa và gửi lại. | US-003 |

# 6. Yêu cầu chức năng theo User Story

## 6.1 BBA-235: US-001 - Soạn bài cập nhật lớp

### User Story

Là Teacher, tôi muốn chụp hoặc chọn nhiều ảnh, video một lần, gắn trẻ và viết nội dung, để gửi khoảnh khắc của lớp hoặc sự kiện cho phụ huynh trong một lượt.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-001 | Chọn loại bài Class hoặc Event và lớp của bài. |
| FR-002 | Chụp ảnh, quay video trong ứng dụng hoặc chọn nhiều ảnh, video từ thư viện; bỏ ảnh, video đã chọn. |
| FR-003 | Gắn trẻ cho cả bài và cho từng ảnh. |
| FR-004 | Gắn lĩnh vực học tập và hoạt động cho cả bài và cho từng ảnh. |
| FR-005 | Viết Caption, Post content chung và ghi chú riêng cho từng trẻ được gắn. |
| FR-006 | Chọn người xem của bài. |
| FR-007 | Chọn album đã có hoặc tạo album mới của lớp. |

### Functional Flow - Main

1\. ==Giáo viên đứng ở lớp cần đăng và chọn Post a moment. Loại bài mặc định là Class, lớp mặc định là lớp đang đứng (FR-001, BR-001).==
2\. Giáo viên chụp ảnh, quay video hoặc chọn từ thư viện (FR-002, BR-002).
3\. Giáo viên viết Caption, Post content (FR-005).
4\. Giáo viên gắn trẻ, lĩnh vực học tập và hoạt động (FR-003, FR-004, BR-003, BR-004, BR-005).
5\. Giáo viên viết ghi chú cho từng trẻ được gắn khi cần (FR-005, BR-006).
6\. Giáo viên chọn người xem, album rồi chọn Next (FR-006, FR-007, BR-007, BR-008).

### Functional Flow - Alternative

1\. Giáo viên chọn loại Event và chọn nhiều lớp mình phụ trách (FR-001, BR-001).
2\. ==Giáo viên đổi loại bài hoặc đổi lớp. Hệ thống reset các phần đã chọn theo lớp để giáo viên chọn lại (FR-001, BR-009).==
3\. Giáo viên mở một ảnh và đổi trẻ, lĩnh vực, hoạt động của riêng ảnh đó (FR-003, FR-004, BR-004).
4\. ==Giáo viên thêm hoạt động mới, hoặc thêm album mới cho lớp (FR-004, FR-007, BR-005, BR-008).==
5\. Giáo viên bỏ một ảnh, video đã chọn (FR-002).

### Functional Flow - Exceptions

1\. Trẻ không có media consent. Tên trẻ bị mờ, không chọn được, kèm lý do (VAL-001).
2\. Video dài quá giới hạn, tệp quá dung lượng, hoặc tệp không phải ảnh, video. Hệ thống không thêm tệp (VAL-002).
3\. Chưa có ảnh hoặc video; hoặc chọn người xem là trẻ được gắn nhưng chưa gắn trẻ. Hệ thống không cho đi tiếp (VAL-003, VAL-004).
4\. ==Bài Event chưa chọn lớp nào, hoặc bài chưa chọn album. Hệ thống không cho đi tiếp (VAL-005).==
5\. Ứng dụng không mở được camera. Hệ thống cho dùng camera của điện thoại hoặc chọn từ thư viện (FR-002, BR-002).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-001 | ==Giáo viên chỉ chọn được lớp mình phụ trách, với cả bài Class và bài Event. Bài Class chọn một lớp; bài Event chọn một hoặc nhiều lớp.== |
| BR-002 | Bài chỉ gồm ảnh và video, chụp hoặc quay trong ứng dụng, hoặc chọn từ thư viện. Video dài tối đa 2 phút; đang quay tới 2 phút thì tự dừng. Dung lượng tối đa của tệp đặt theo brand, đề xuất 200 MB cho một video và 20 MB cho một ảnh. |
| BR-003 | Chỉ gắn được trẻ của các lớp đã chọn có media consent còn hiệu lực. Bài Event hiển thị trẻ theo từng lớp. Gắn trẻ là không bắt buộc. |
| BR-004 | Trẻ, lĩnh vực, hoạt động gắn cho cả bài áp cho mọi ảnh, video; giáo viên đổi được cho từng ảnh, video. |
| BR-005 | Lĩnh vực học tập lấy từ các lĩnh vực (Domain) của checklist đang dùng cho level của lớp đã chọn (BBA-114); giáo viên không thêm được. Hoạt động do giáo viên chọn hoặc tự thêm. |
| BR-006 | Ghi chú riêng viết cho từng trẻ được gắn, không bắt buộc. Chỉ phụ huynh của trẻ đó đọc được. |
| BR-007 | Người xem là một trong hai giá trị. Whole class: mọi phụ huynh của lớp; với bài Event là All selected classes, mọi phụ huynh của các lớp đã chọn. Tagged children only: phụ huynh của trẻ được gắn. Mặc định Whole class. |
| BR-008 | Album thuộc về lớp, không thuộc về giáo viên. Album mới tạo ở bài Event thuộc về mọi lớp đã chọn. Chọn album bắt buộc. |
| BR-009 | ==Đổi loại bài hoặc đổi lớp thì trẻ, ghi chú, lĩnh vực, hoạt động và album đã chọn được reset để giáo viên chọn lại. Ảnh, video, Caption và Post content giữ nguyên.== |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | Chọn trẻ không có media consent còn hiệu lực. | Không chọn được. Hiển thị dưới tên trẻ: “Chưa có media consent.” |
| VAL-002 | Video dài hơn giới hạn; ảnh hoặc video vượt dung lượng của brand; tệp không phải ảnh, video. | Không thêm tệp. Hiển thị: “Video tối đa 2 phút.”, “Ảnh tối đa {n} MB.”, “Video tối đa {n} MB.” hoặc “Chỉ thêm được ảnh và video.” |
| VAL-003 | Chưa có ảnh hoặc video. | Không đi tiếp. Hiển thị: “Thêm ít nhất một ảnh hoặc video.” |
| VAL-004 | Người xem là Tagged children only nhưng chưa gắn trẻ nào. | Không đi tiếp. Hiển thị: “Gắn ít nhất một trẻ.” |
| VAL-005 | ==Bài Event chưa chọn lớp nào, hoặc bài chưa chọn album.== | ==Không đi tiếp. Hiển thị: “Chọn một lớp.” hoặc “Chọn một album.”== |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-235: UI-US-001-01 - Post a moment | Class updates › Post a moment: https://prototypeweb-six.vercel.app/parents.html?doc=mobi-235 |
| BBA-235: UI-US-001-02 - Camera | Nút Take photo or video |
| BBA-235: UI-US-001-03 - Edit media | Nút Edit dưới một ảnh, video |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Type | Chọn một | Có | Class | BR-001; BR-009 | ==Class hoặc Event. Đổi loại bài thì reset theo BR-009.== |
| Class / Classes | Chọn; chọn nhiều khi là Event | Có | Lớp đang đứng | BR-001; BR-009; VAL-005 | ==Danh sách chỉ có các lớp giáo viên phụ trách.== |
| Photos and videos | Chọn nhiều tệp | Có | Trống | VAL-002; VAL-003 | Take photo or video mở camera trong ứng dụng, chụp hoặc quay được nhiều lần; Pick from library chọn nhiều tệp. Hiển thị giới hạn thời lượng, dung lượng. Mỗi tệp có nút Edit, Remove. |
| Tag children | Chọn nhiều | Có khi người xem là Tagged children only | Trống | VAL-001; VAL-004 | Danh sách trẻ của các lớp đã chọn, chia theo lớp khi là Event; trẻ không có media consent bị mờ. |
| Learning domain | Chọn nhiều | Không | Trống | BR-005 | Lĩnh vực trong checklist của level. |
| Activity | Chọn nhiều, thêm mới | Không | Trống | BR-005 | ==Chọn trong danh sách; ô nhập và nút Add để thêm mới.== |
| Caption | Văn bản | Không | Trống | FR-005 | Tiêu đề của bài. |
| Post content | Văn bản nhiều dòng | Không | Trống | FR-005 | Nội dung chung của bài. |
| Note for each tagged child | Văn bản nhiều dòng | Không | Trống | BR-006 | Mỗi trẻ được gắn có một ô riêng. |
| Audience | Chọn một | Có | Whole class | BR-007; VAL-004 | Hai lựa chọn theo BR-007, kèm dòng cho biết phụ huynh nào thấy bài. |
| Class album | Chọn hoặc nhập tên mới | Có | Trống | BR-008; VAL-005 | Album của các lớp đã chọn; ô nhập và nút Add để thêm album mới. |
| Next | Nút | — | — | VAL-003; VAL-004; VAL-005 | Mở màn xem lại (US-002). |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-001 | ==Lưu bài: loại bài, các lớp, ảnh, video, trẻ, lĩnh vực, hoạt động theo từng ảnh, Caption, Post content, ghi chú riêng theo trẻ, người xem, album, người tạo, thời điểm. Lưu album mới theo lớp. Đọc giới hạn dung lượng theo brand và lĩnh vực từ checklist (BBA-114).== |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-001 | Farah phụ trách Sunbeams và Daisies, không phụ trách Honeycombs; đang đứng ở Sunbeams. | Farah chọn Post a moment. | Type là Class, Class là Sunbeams; danh sách có Sunbeams, Daisies, không có Honeycombs. | FR-001; BR-001 |
| AC-002 | Như AC-001. | Farah chọn Type là Event, chọn Sunbeams và Daisies. | Chọn được cả hai lớp; danh sách trẻ chia theo Sunbeams và Daisies; người xem mặc định là All selected classes. | FR-001; BR-001; BR-003; BR-007 |
| AC-003 | ==Bài Event có Sunbeams và Daisies, 2 ảnh, Caption, gắn Ethan và Mia, có ghi chú, lĩnh vực, hoạt động và album.== | ==Farah đổi Type về Class, lớp Sunbeams.== | ==Trẻ, ghi chú, lĩnh vực, hoạt động và album trống để chọn lại; 2 ảnh và Caption còn nguyên.== | BR-009 |
| AC-004 | Farah đang soạn bài của Sunbeams. | Farah chụp 1 ảnh, quay 1 video, chọn 4 ảnh từ thư viện rồi bỏ 1 ảnh. | Bài có 4 ảnh và 1 video. | FR-002; BR-002 |
| AC-005 | Mia không có media consent; Ethan có media consent còn hiệu lực. | Farah mở Tag children. | Chọn được Ethan; Mia bị mờ, có dòng “Chưa có media consent.” | FR-003; BR-003; VAL-001 |
| AC-006 | Bài có 4 ảnh, gắn Ethan và Noah cho cả bài. | Farah bỏ Noah ở ảnh thứ 3. | Ảnh thứ 3 chỉ gắn Ethan; 3 ảnh còn lại gắn Ethan và Noah. | FR-003; BR-004 |
| AC-007 | ==Checklist của level N2 có Literacy, Numeracy; Sunbeams là lớp N2.== | ==Farah soạn bài cho Sunbeams, mở Learning domain, chọn hoạt động “Story time” và thêm hoạt động “Water play”.== | ==Learning domain có Literacy, Numeracy, không thêm được lĩnh vực mới; bài có hai hoạt động “Story time” và “Water play”.== | FR-004; BR-005 |
| AC-008 | Bài gắn Ethan và Noah; Farah viết ghi chú cho Ethan, để trống ghi chú của Noah; bài đã đăng. | Phụ huynh của Ethan và phụ huynh của Noah mở bài. | Cả hai đọc được Caption và Post content; chỉ phụ huynh của Ethan đọc được ghi chú của Ethan. | FR-005; BR-006; DATA-001 |
| AC-009 | Bài đã đăng, người xem là Tagged children only, gắn Ethan. | Phụ huynh của Noah cùng lớp mở bảng tin. | Không thấy bài. | FR-006; BR-007 |
| AC-010 | Người xem là Tagged children only, chưa gắn trẻ. | Farah chọn Next. | Không đi tiếp; hiển thị “Gắn ít nhất một trẻ.” | VAL-004 |
| AC-011 | Bài chưa có ảnh, video. | Farah chọn Next. | Không đi tiếp; hiển thị “Thêm ít nhất một ảnh hoặc video.” | VAL-003 |
| AC-012 | Giới hạn của brand là video 200 MB, ảnh 20 MB. | Farah chọn một video dài 2 phút 30 giây, một video 250 MB, một ảnh 25 MB và một tệp âm thanh. | Không tệp nào được thêm; hiển thị thông báo tương ứng ở VAL-002. | BR-002; VAL-002 |
| AC-013 | Farah đang quay video trong ứng dụng. | Video đạt 2 phút. | Video tự dừng và được thêm vào bài. | FR-002; BR-002 |
| AC-014 | ==Bài thứ nhất có Type là Event, chưa chọn lớp; bài thứ hai đủ thông tin, chưa chọn album.== | ==Farah chọn Next ở từng bài.== | ==Không đi tiếp; lần lượt hiển thị “Chọn một lớp.” và “Chọn một album.”== | BR-008; VAL-005 |
| AC-015 | Farah tạo album “Water Play Week” cho lớp Sunbeams. | Giáo viên khác của lớp Sunbeams mở danh sách Album. | Có “Water Play Week”. | FR-007; BR-008 |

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

1\. Hệ thống hiển thị màn xem lại: loại bài, lớp, ảnh, video, nội dung, ghi chú cho trẻ, người xem, số trẻ được gắn, các album ảnh sẽ vào (FR-008, BR-012).
2\. Centre bật duyệt ảnh: giáo viên chọn Send for review; bài chờ duyệt (FR-010, BR-010).
3\. Bài được duyệt: hệ thống đăng bài trên bảng tin và đưa ảnh vào album (FR-011, BR-011, BR-012).

### Functional Flow - Alternative

1\. Centre không bật duyệt ảnh: giáo viên chọn Post; bài được đăng ngay (FR-009, BR-010).
2\. Giáo viên chọn Back để sửa bài (FR-008).

### Functional Flow - Exceptions

1\. Gửi không thành công. Hệ thống giữ nội dung bài và cho gửi lại (VAL-006).
2\. Trẻ được gắn mất media consent trước khi gửi. Hệ thống không gửi và chỉ ra trẻ đó (VAL-007).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-010 | ==Teacher App không có chỗ bật, tắt duyệt ảnh; cài đặt này của centre nằm trên web (BBA-237) và app chỉ làm theo. Centre bật duyệt ảnh: nút là Send for review, bài là Waiting for review và phụ huynh chưa thấy. Centre tắt duyệt ảnh: nút là Post, bài được đăng ngay.== |
| BR-011 | Bài đã đăng có trạng thái Posted, hiển thị trên bảng tin của người xem đã chọn; phụ huynh thuộc nhóm người xem nhận thông báo trong ứng dụng. Bài Event hiển thị cho phụ huynh theo lớp của con. |
| BR-012 | ==Khi bài là Posted, mỗi ảnh, video vào: album đã chọn; album của lớp; album của từng trẻ được gắn trong ảnh; album của từng lĩnh vực được gắn. Hoạt động không tạo album. Ví dụ: bài Class có 5 ảnh, gắn 10 trẻ, 5 lĩnh vực, chọn 1 album thì cả 5 ảnh có trong album đã chọn, album của lớp, album của mỗi trẻ (10 album) và của mỗi lĩnh vực (5 album). Bài chờ duyệt hoặc bị trả lại chưa vào album. Bài Tagged children only thì ảnh chỉ hiển thị cho phụ huynh của trẻ được gắn, ở mọi album.== |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-006 | Mất kết nối hoặc lỗi khi gửi. | Không gửi. Giữ nội dung bài. Hiển thị: “Chưa gửi được. Thử lại.” |
| VAL-007 | Trẻ được gắn không còn media consent tại lúc gửi. | Không gửi. Hiển thị: “{Tên trẻ} không còn media consent. Bỏ trẻ khỏi bài để gửi.” |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-235: UI-US-002-01 - Review before posting | Nút Next ở Post a moment |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Xem lại bài | Màn hình | — | — | FR-008 | ==Loại bài, lớp, Caption, Post content; ảnh, video kèm trẻ, lĩnh vực, hoạt động; ghi chú cho trẻ; người xem, số trẻ được gắn, các album ảnh sẽ vào kèm số ảnh, video của từng album.== |
| Người duyệt | Text | — | Hiện khi centre bật duyệt ảnh | BR-010 | Centre Director hoặc người được giao quyền duyệt. |
| Back | Nút | — | — | FR-008 | Quay lại sửa, giữ nội dung đã nhập. |
| Post / Send for review | Nút | — | Theo cài đặt của centre | BR-010; VAL-006; VAL-007 | Đăng bài hoặc gửi duyệt. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-002 | Lưu trạng thái bài, thời điểm gửi, thời điểm đăng, người xem, album ảnh đã vào. Ghi lịch sử: tạo, gửi duyệt, đăng. |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-016 | Bài có 4 ảnh, gắn 2 trẻ, người xem Whole class. | Farah chọn Next. | Màn xem lại hiển thị 4 ảnh, nội dung, ghi chú cho trẻ, Whole class, 2 trẻ được gắn và các album. | FR-008 |
| AC-017 | Small Wonder Tampines bật duyệt ảnh. | Farah mở màn xem lại và gửi bài. | Nút là Send for review, có dòng cho biết ai duyệt; bài là Waiting for review; phụ huynh chưa thấy bài. | FR-010; BR-010; DATA-002 |
| AC-018 | Centre không bật duyệt ảnh. | Farah chọn Post. | Bài là Posted; phụ huynh của lớp thấy bài và nhận thông báo. | FR-009; FR-011; BR-010; BR-011 |
| AC-019 | Bài Class của Sunbeams có 5 ảnh, gắn 10 trẻ, 5 lĩnh vực cho cả bài, chọn album “Water Play Week”; bài đang chờ duyệt. | Centre Director duyệt bài. | ==Trước khi duyệt, không album nào có ảnh của bài. Sau khi duyệt, 5 ảnh có trong “Water Play Week”, album của Sunbeams, album của từng trẻ và của từng lĩnh vực; không có album theo hoạt động.== | FR-011; BR-012 |
| AC-020 | Bài đã đăng có ảnh 1 gắn Ethan, ảnh 2 gắn Noah. | Mở album của Ethan và của Noah. | Album của Ethan chỉ có ảnh 1; album của Noah chỉ có ảnh 2. | BR-004; BR-012 |
| AC-021 | Bài Event của Sunbeams và Daisies đã đăng, người xem All selected classes. | Phụ huynh của Sunbeams, Daisies và Honeycombs mở bảng tin. | Phụ huynh của Sunbeams và Daisies thấy bài; phụ huynh của Honeycombs không thấy. | FR-011; BR-007; BR-011 |
| AC-022 | Bài Tagged children only đã đăng, gắn Ethan. | Phụ huynh của Noah mở album của lớp. | Không thấy ảnh của bài. | BR-012 |
| AC-023 | Thiết bị mất kết nối. | Farah chọn Post. | Hiển thị “Chưa gửi được. Thử lại.”; ảnh, nội dung, trẻ được gắn còn nguyên. | VAL-006 |
| AC-024 | Phụ huynh của Ethan rút media consent khi Farah đang soạn bài. | Farah chọn Post. | Không gửi; hiển thị “Ethan không còn media consent. Bỏ trẻ khỏi bài để gửi.” | VAL-007 |

## 6.3 BBA-235: US-003 - Theo dõi và sửa bài bị trả lại

### User Story

Là Teacher, tôi muốn thấy bài nào bị trả lại và vì sao, để sửa và gửi lại ngay trên điện thoại.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-012 | Xem danh sách bài của lớp đang đứng và trạng thái; đổi lớp, lọc theo trạng thái. |
| FR-013 | Xem nhận xét của bài bị trả lại. |
| FR-014 | Sửa bài bị trả lại và gửi lại. |

### Functional Flow - Main

1\. Giáo viên mở Class updates và xem trạng thái các bài; bài bị trả lại có thông báo ở đầu danh sách (FR-012, BR-013).
2\. Giáo viên mở bài Sent back và đọc nhận xét, tên người trả lại, thời điểm (FR-013).
3\. Giáo viên chọn Edit and resubmit, sửa bài, xem lại rồi chọn Resubmit. Bài về Waiting for review (FR-014, BR-014).

### Functional Flow - Alternative

1\. Giáo viên đổi lớp ở đầu màn hình hoặc lọc theo trạng thái (FR-012).

### Functional Flow - Exceptions

1\. Bài sửa chưa đủ điều kiện gửi. Hệ thống báo lỗi như khi tạo bài (VAL-001 đến VAL-007).
2\. Bài không còn Sent back khi gửi lại. Hệ thống không lưu và báo lỗi (VAL-008).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-013 | Bài có một trong ba trạng thái: Waiting for review, Sent back, Posted. Giáo viên thấy bài của các lớp mình phụ trách, gồm bài của giáo viên khác. Bài Event hiển thị ở mọi lớp của bài. |
| BR-014 | Chỉ người đăng sửa được bài Sent back. Trên Teacher App, bài Waiting for review, Posted chỉ xem. |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-008 | Gửi lại bài không còn ở trạng thái Sent back. | Không lưu. Hiển thị: “Bài này đã được xử lý.” và trạng thái mới nhất. |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-235: UI-US-003-01 - Class updates | Mục Class updates ở thanh dưới |
| BBA-235: UI-US-003-02 - Sent-back update | View update ở bài Sent back |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Đổi lớp | Chọn | — | Lớp đầu tiên của giáo viên | FR-012; BR-001 | Ở đầu màn hình, hiện khi giáo viên có nhiều lớp; danh sách và bài mới theo lớp đang chọn. |
| Bộ lọc Status | Chọn | — | All statuses | FR-012 | Waiting for review, Sent back, Posted. |
| Thông báo bài bị trả lại | Khối thông tin | — | Hiện khi giáo viên có bài Sent back | FR-013 | Nêu bài và nhận xét; nút View mở bài. |
| Danh sách bài | Danh sách | — | Mới nhất trước | BR-013 | Ảnh, loại bài khi là Event, Caption, Post content, lớp, người đăng, thời điểm, trạng thái. |
| Nhận xét của người duyệt | Khối thông tin | — | Hiện khi bài Sent back | FR-013 | Nhận xét, tên người trả lại, thời điểm. |
| Edit and resubmit / Resubmit | Nút | — | Hiện với người đăng khi bài Sent back | FR-014; BR-014; VAL-008 | Mở form với nội dung đã gửi; Resubmit gửi duyệt lại. |
| History | Danh sách | — | Mới nhất trước | FR-013 | Các lần tạo, gửi, trả lại, gửi lại, đăng; người thực hiện, thời điểm, nội dung thay đổi. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-003 | Ghi lịch sử mỗi lần sửa và gửi lại: người thực hiện, thời điểm, nội dung trước và sau. |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-025 | Farah phụ trách Sunbeams và Daisies. Sunbeams có 1 bài Sent back, 1 bài Waiting for review; Daisies có 2 bài Posted. | Farah mở Class updates ở Sunbeams, lọc Status = Sent back; sau đó đổi sang Daisies và bỏ lọc. | Lần đầu có 1 bài và thông báo bài bị trả lại ở đầu danh sách. Lần sau có 2 bài Posted của Daisies. | FR-012; BR-013 |
| AC-026 | Bài của Farah bị trả lại với nhận xét “Ảnh 2 lộ bảng tên của trẻ”. | Farah mở bài. | Hiển thị nhận xét, tên người trả lại, thời điểm. | FR-013 |
| AC-027 | Bài của Farah là Sent back. | Farah thay ảnh 2 và chọn Resubmit. | Bài là Waiting for review; lịch sử có lần gửi lại. | FR-014; BR-014; DATA-003 |
| AC-028 | Bài của Farah là Waiting for review. | Farah mở bài. | Bài chỉ xem; không có nút sửa, Resubmit. | BR-014 |
| AC-029 | Bài của Farah là Sent back, đang mở trên hai thiết bị; Farah đã gửi lại ở thiết bị thứ nhất. | Farah chọn Resubmit ở thiết bị thứ hai. | Không lưu; hiển thị “Bài này đã được xử lý.” và trạng thái Waiting for review. | VAL-008 |

# 7. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRS này |
|---|---|
| Bài cập nhật (Class / Event) | Bài đăng ảnh, video gửi tới phụ huynh: Class cho một lớp, Event cho sự kiện của một hoặc nhiều lớp. Trên Teacher App tạo bằng Post a moment. |
| Media consent | Đồng ý của phụ huynh cho dùng ảnh của trẻ, còn hiệu lực. |
| Ghi chú riêng | Nội dung viết cho một trẻ được gắn, chỉ phụ huynh của trẻ đó đọc được. |
| Người xem (Audience) | Nhóm phụ huynh thấy bài: Whole class (All selected classes với bài Event) hoặc Tagged children only. |
| Bảng tin (Feed) | Danh sách bài đã đăng trên Parents App và Teacher App. |
