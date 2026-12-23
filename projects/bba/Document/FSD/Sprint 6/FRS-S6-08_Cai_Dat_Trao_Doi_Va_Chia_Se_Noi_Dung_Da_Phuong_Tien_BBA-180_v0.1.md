**[FRS-S6-08] Cài đặt trao đổi và chia sẻ nội dung đa phương tiện**

Dự án: Busy Bees Asia SMS     Module: Parent communication › Communication settings & events
Tính năng: BBA-180 · 3.8.4.01 Communication settings (media sharing, centre & country)

Mã tài liệu: FRS-S6-08_BBA-180
Phiên bản: 0.1     Trạng thái: Chờ xác nhận     Ngày: 14/12/2026

Người soạn: Business Analysis     Người duyệt: Hai Nguyen     Xác nhận: BBA

# 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 14/12/2026 | Business Analysis | Tạo tài liệu | Chờ xác nhận |

# 2. Mục tiêu và bối cảnh

==Mỗi country và centre của BBA có cách chia sẻ nội dung với phụ huynh khác nhau. BBA-180 cho HQ Admin cấu hình trên web bốn cài đặt riêng: cho phép tải ảnh, cho phép thích bài đăng, thời hạn hiệu lực của link và watermark trên ảnh tải về. Tải ảnh, thích bài đăng và thời hạn hiệu lực link đặt ở cấp Country hoặc Centre; Watermark đặt ở cấp Country, Brand hoặc Centre. Cấp cụ thể hơn được ưu tiên: Centre, Brand (chỉ Watermark), Country, Default. Đặt lại đối tượng đã có cài đặt thì giá trị mới ghi đè giá trị cũ. Cài đặt tải ảnh và thích bài đăng áp cho bài đăng từ ngày bật; khi tắt, chức năng không dùng được trên mọi bài đăng. Khi không cần cài đặt riêng, Remove đưa centre về cấp trên kế tiếp, Restore to default đưa centre về giá trị mặc định của hệ thống. Mọi thay đổi được ghi trong Change log.==

==Trên Parents App, phụ huynh tự cài đặt cho tài khoản của mình: nhận thông báo qua App, qua Email hoặc cả hai, loại thông báo muốn nhận và nhận thông báo trong khoảng thời gian.==

# 3. Phạm vi

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| ==**Web:** bốn cài đặt riêng, đặt ở cấp Country hoặc Centre, riêng Watermark có thêm cấp Brand: cho phép tải ảnh, cho phép thích bài đăng (áp cho bài đăng từ ngày bật), thời hạn hiệu lực của link theo giờ hoặc ngày, watermark là ảnh PNG trên ảnh tải về; danh sách cài đặt có tìm kiếm, lọc, xuất; xem chi tiết; cập nhật giá trị mặc định; xem trước centre bị ảnh hưởng (See impact); bỏ cài đặt riêng của centre (Remove); khôi phục cài đặt của một hoặc nhiều centre về mặc định (Restore to default); lịch sử thay đổi của từng dòng (Change log). Parents **App:** phụ huynh bật / tắt nhận thông báo qua App, qua Email hoặc cả hai; bật / tắt từng loại thông báo; bật / tắt nhận thông báo trong khoảng thời gian với một hoặc nhiều khung giờ tự chọn.== | ==Người được đăng bài và duyệt bài trước khi đăng. Giới hạn video và tệp đính kèm. Danh mục announcement, inquiry. Giờ hoạt động, trả lời tự động ngoài giờ. Cảnh báo School Admin. Đăng class update, Gallery, announcement, message. Phân quyền vai trò (Roles & permissions). Màn cài đặt trên Centre Director App. Cài đặt web ở cấp khác Country và Centre, trừ cấp Brand của Watermark.== |

# 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| HQ Admin | Mọi country, centre. | ==Xem, đặt, Remove và Restore to default mọi cài đặt trao đổi trên web; cập nhật giá trị mặc định; xem lịch sử thay đổi.== |
| Centre Director | Centre của mình. | ==Xem cài đặt của centre; đặt lại, Remove, Restore to default cài đặt cấp Centre khi được cấp quyền (BR-012).== |
| Parent (Parents App) | Tài khoản của mình. | Tải ảnh, thích bài đăng theo cài đặt của centre; mở link được chia sẻ trong thời hạn hiệu lực; bật / tắt cài đặt cá nhân trên Parents App. |
| Teacher | Lớp của mình. | Mở link được chia sẻ trong thời hạn hiệu lực. |
| Hệ thống | Mọi centre. | Áp cài đặt cho từng bài đăng và từng link theo centre, thêm watermark vào ảnh tải về, áp cài đặt của phụ huynh cho Parents App, ghi lịch sử. |

# 5. Tổng quan và phân rã tính năng

| Module | Tính năng | Mô tả | User Story |
|---|---|---|---|
| **Communication settings** | Cho phép tải ảnh | ==Bật / tắt tải ảnh ở cấp Country hoặc Centre; áp cho bài đăng từ ngày bật; Remove, Restore to default; lịch sử thay đổi.== | US-001 · BBA-180  |
| **Communication settings** | Thời hạn hiệu lực link | ==Thời hạn theo giờ hoặc ngày cho mọi link nhà trường chia sẻ, đặt ở cấp Country hoặc Centre; Remove, Restore to default; lịch sử thay đổi.== | US-002 · BBA-180  |
| **Communication settings** | Watermark trên ảnh tải về | ==Bật / tắt watermark là ảnh PNG trên ảnh tải về từ bài đăng và từ link tải về được chia sẻ, ở cấp Country, Brand hoặc Centre; tải lên ảnh watermark và xem trước; Remove, Restore to default; lịch sử thay đổi.== | US-003 · BBA-180  |
| **Communication settings** | Cho phép thích bài đăng | ==Bật / tắt thích bài đăng ở cấp Country hoặc Centre; áp cho bài đăng từ ngày bật; Remove, Restore to default; lịch sử thay đổi.== | US-004 · BBA-180  |
| **Parents App** | Nhận thông báo | ==Phụ huynh bật / tắt riêng nhận thông báo qua App và qua Email; bật được một hoặc cả hai.== | US-005 · BBA-180  |
| **Parents App** | ==Loại thông báo== | ==Phụ huynh bật / tắt từng loại thông báo: Routines, Fees, Messages, Announcements, Surveys & Consents, Approvals.== | US-006 · BBA-180  |
| **Parents App** | Nhận thông báo trong khoảng thời gian | Phụ huynh thêm một hoặc nhiều khung giờ tự chọn để thông báo không hiển thị trên màn hình điện thoại. | US-007 · BBA-180 |

# 6. Yêu cầu chức năng theo User Story

## 6.1 BBA-180: US-001 - Cài đặt cho phép tải ảnh

### User Story

Là HQ Admin, tôi muốn bật / tắt việc phụ huynh tải ảnh của bài đăng cho cả country hoặc cho từng centre, để ảnh được tải về đúng quy định của từng nơi.

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Xem danh sách cài đặt Cho phép tải ảnh của các centre; tìm kiếm, lọc và xuất danh sách. |
| FR-002 | ==Đặt, đặt lại cài đặt Cho phép tải ảnh ở cấp Country hoặc Centre; xem trước các centre bị ảnh hưởng (See impact).== |
| FR-003 | Xem chi tiết cài đặt Cho phép tải ảnh của một centre. |
| FR-004 | Cập nhật giá trị mặc định của cài đặt Cho phép tải ảnh. |
| FR-005 | ==Xem lịch sử thay đổi của cài đặt Cho phép tải ảnh theo từng dòng (Change log).== |
| FR-006 | ==Khôi phục cài đặt Cho phép tải ảnh của một hoặc nhiều centre về giá trị mặc định (Restore to default), hoặc bỏ cài đặt riêng của centre để centre theo cấp trên kế tiếp (Remove).== |

### Functional Flow - Main

1\. ==HQ Admin mở Settings › Communication › Cho phép tải ảnh. Hệ thống hiển thị giá trị của từng centre và cấp áp dụng (Set at) (FR-001).==
2\. ==HQ Admin chọn Set value, chọn cấp áp dụng (Country hoặc Centre), chọn một hoặc nhiều đối tượng của cấp đó hoặc bật All. HQ Admin bật / tắt công tắc. Với cấp Country, HQ Admin có thể chọn See impact để xem trước các centre bị ảnh hưởng. HQ Admin chọn Save; hệ thống hiển thị bước xác nhận; HQ Admin chọn Confirm (FR-002, BR-001, BR-005, BR-008).==
3\. ==Hệ thống lưu giá trị cho các đối tượng đã chọn, ghi đè giá trị cũ nếu có. Centre chuyển từ Tắt sang Bật thì ngày bật là ngày lưu. Hệ thống ghi lịch sử (FR-002, BR-002, BR-009, BR-004).==
4\. ==HQ Admin chọn Change log ở một dòng. Hệ thống hiển thị các lần thay đổi của dòng đó, mới nhất trước (FR-005, BR-004).==

### Functional Flow - Alternative

1\. ==HQ Admin chọn cấp Country và một country. Hệ thống áp giá trị cho mọi centre của country đó, trừ centre có cài đặt cấp Centre (FR-002, BR-001, BR-005).==
2\. Phụ huynh mở bài đăng có ngày đăng từ ngày bật trở đi khi cài đặt của centre đang bật. Parents App hiển thị chức năng tải ảnh (BR-002).
3\. Phụ huynh mở bài đăng có ngày đăng trước ngày bật, hoặc cài đặt của centre đang tắt. Parents App không hiển thị chức năng tải ảnh (BR-002).
4\. ==HQ Admin chọn Restore to default ở một dòng, hoặc chọn nhiều dòng rồi chọn Restore to default. Hệ thống hiển thị hộp xác nhận gồm giá trị mặc định và các centre bị ảnh hưởng. HQ Admin xác nhận; các centre đã chọn dùng giá trị mặc định, dòng vẫn trong danh sách với cấp Default; hệ thống ghi Change log (FR-006, BR-003, BR-004).==
5\. ==HQ Admin chọn Cancel ở hộp xác nhận. Hệ thống đóng hộp xác nhận, không thay đổi cài đặt (FR-006).==
6\. HQ Admin tìm kiếm, lọc theo country, centre, cấp áp dụng hoặc chọn Export để xuất danh sách (FR-001, BR-006).
7\. HQ Admin chọn tên centre hoặc View ở một dòng. Hệ thống hiển thị chi tiết cài đặt của centre (FR-003).
8\. HQ Admin chọn Update ở dòng All other centres, chọn giá trị mới và chọn Save. Hệ thống hiển thị số centre bị ảnh hưởng; HQ Admin chọn Confirm. Hệ thống lưu giá trị mặc định và ghi lịch sử (FR-004, BR-007, BR-008).
9\. ==HQ Admin đặt lại một country hoặc centre đã có cài đặt. Hệ thống ghi đè giá trị cũ, không tạo thêm bản ghi, và ghi giá trị cũ, giá trị mới vào Change log (FR-002, BR-009, BR-004).==
10\. ==HQ Admin chọn Remove ở dòng có cài đặt cấp Centre. Hệ thống hiển thị hộp xác nhận; HQ Admin xác nhận. Hệ thống bỏ cài đặt riêng, centre theo cấp trên kế tiếp (Country hoặc Default); hệ thống ghi Change log (FR-006, BR-011, BR-004).==

### Functional Flow - Exceptions

1\. ==Chưa chọn cấp áp dụng, chưa chọn đối tượng và chưa bật All, hoặc người dùng không có quyền với đối tượng đã chọn. Hệ thống không lưu và báo lỗi (VAL-001).==
2\. ==Người dùng không có quyền Remove hoặc Restore to default cài đặt của centre đã chọn. Hệ thống không thay đổi và báo lỗi (VAL-002).==
3\. Cài đặt bị người khác thay đổi trong lúc đang sửa. Hệ thống không lưu và báo lỗi (BR-010).
4\. Cập nhật giá trị mặc định nhưng giá trị không đổi. Hệ thống không lưu và báo lỗi (VAL-003).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-001 | ==Cài đặt web đặt ở cấp Country hoặc Centre; riêng Watermark có thêm cấp Brand (BR-023). Mỗi lần đặt chọn một cấp, rồi chọn một hoặc nhiều đối tượng của cấp đó, hoặc bật All để chọn mọi đối tượng của cấp đó trong phạm vi người dùng. Đặt ở cấp Country: giá trị áp cho mọi centre của country, trừ centre có cài đặt ở cấp cụ thể hơn (BR-005). Đặt ở cấp Centre: giá trị chỉ áp cho các centre đã chọn.== |
| BR-002 | ==Khi bật, phụ huynh tải được ảnh của bài đăng có ngày đăng từ ngày bật trở đi; bài đăng trước ngày bật không tải được. Khi tắt, phụ huynh không tải được ảnh của mọi bài đăng. Ngày bật của centre là ngày giá trị đang áp cho centre chuyển từ Tắt sang Bật, tính theo múi giờ của centre. Khi centre đang Bật mà đặt lại giá trị Bật, hoặc đổi cấp áp dụng (đặt ở cấp khác, Remove, Restore to default) mà giá trị vẫn là Bật, ngày bật giữ nguyên. Điều kiện này áp cho cả ảnh tải từ link tải về (BR-015).== |
| BR-003 | ==Khi khôi phục về mặc định, hệ thống hỏi xác nhận trước, hiển thị giá trị mặc định và các centre bị ảnh hưởng. Sau khi khôi phục, centre dùng giá trị mặc định hiện tại (ban đầu: không cho tải ảnh), bỏ qua cài đặt cấp Country đang có; dòng của centre vẫn trong danh sách với cấp áp dụng Default. Khi country chứa centre được đặt lại sau đó, centre theo giá trị mới của cấp đó. Change log ghi lại lần khôi phục này.== |
| BR-004 | ==Mỗi lần đặt, đặt lại, Remove, Restore to default hoặc cập nhật giá trị mặc định được ghi trong Change log gồm: thời điểm (When), thao tác (Activity), giá trị và cấp áp dụng trước (From), giá trị và cấp áp dụng sau (To), ghi chú (Note), người đổi (By). Activity là Setting khi đặt hoặc đặt lại; là Update khi cập nhật giá trị mặc định, Remove hoặc Restore to default. Note ghi “Follows the level above” khi Remove, “Restored to default” khi Restore to default. Cài đặt cấp Country (và cấp Brand của Watermark) ghi một dòng cho từng centre bị đổi. Cập nhật giá trị mặc định ghi một dòng kèm số centre bị ảnh hưởng và danh sách centre. Change log mở từ từng dòng của danh sách; Change log của một centre gồm mọi thay đổi có ảnh hưởng tới centre đó, kể cả thay đổi của giá trị mặc định. Change log chỉ xem, không sửa, không xoá.== |
| BR-005 | ==Thứ tự ưu tiên: Centre, Brand (chỉ Watermark), Country, Default. Centre dùng giá trị của cấp cụ thể nhất đang có. Cài đặt ở nhiều cấp được tồn tại cùng lúc: country đã có cài đặt vẫn đặt riêng được cho centre, và ngược lại. Đặt hoặc đặt lại ở một cấp không làm thay đổi centre đang có cài đặt ở cấp cụ thể hơn.== |
| BR-006 | ==Danh sách có một dòng cho mỗi centre, kèm giá trị đang áp và cấp áp dụng (Set at): Default, Country, Brand (chỉ Watermark) hoặc Centre; với cấp Country và Brand hiển thị kèm tên, ví dụ “Country: Singapore”. Dòng All other centres hiển thị giá trị mặc định. Dòng của centre luôn có trong danh sách, kể cả sau khi Remove hoặc Restore to default. Thao tác theo cấp áp dụng: Default có View, Change log; Country và Brand có thêm Restore to default cho riêng centre đó; Centre có thêm Remove và Restore to default. Dòng cấp Default không chọn được để khôi phục hàng loạt. Để đổi cài đặt cấp Country hoặc Brand, người dùng đặt lại ở cấp đó (BR-009).== |
| BR-007 | ==Chỉ HQ Admin cập nhật được giá trị mặc định. Giá trị mặc định chỉ áp cho centre có cấp áp dụng là Default, gồm centre chưa có cài đặt ở cấp nào và centre đã Restore to default; centre đang theo cấp Country, Brand hoặc Centre giữ nguyên khi đổi giá trị mặc định. Mỗi lần đổi được ghi lịch sử gồm giá trị cũ, giá trị mới và các centre bị ảnh hưởng.== |
| BR-008 | ==Khi đặt ở cấp Country hoặc Brand, form có See impact: hiển thị số centre và danh sách centre sẽ đổi giá trị, giá trị hiện tại và giá trị sau khi lưu; See impact không lưu dữ liệu. Centre có cài đặt ở cấp cụ thể hơn không nằm trong danh sách; centre đã Restore to default có nằm trong danh sách. Trước khi lưu cài đặt hoặc cập nhật giá trị mặc định, hệ thống hiển thị bước xác nhận. Với cài đặt: mỗi centre bị ảnh hưởng một dòng gồm country, centre, giá trị hiện tại, giá trị sau khi lưu. Với giá trị mặc định: giá trị cũ, giá trị mới, số centre bị ảnh hưởng, danh sách centre và câu “Cài đặt cấp Country và Centre giữ nguyên.” (với Watermark: “Cài đặt cấp Country, Brand và Centre giữ nguyên.”) Người dùng chọn Confirm để lưu hoặc Back để quay lại sửa.== |
| BR-009 | ==Đối tượng đã có cài đặt vẫn chọn được khi đặt giá trị. Mỗi đối tượng chỉ có một bản ghi cho mỗi cài đặt; đặt lại thì giá trị mới ghi đè giá trị cũ, không tạo bản ghi mới, và giá trị cũ được lưu trong Change log (BR-004). Danh sách không có thao tác sửa riêng; sửa cài đặt là đặt lại cùng cấp, cùng đối tượng.== |
| BR-010 | Cài đặt bị người khác thay đổi trong lúc đang sửa thì hệ thống không lưu, tải lại giá trị mới nhất và báo “Cài đặt vừa được thay đổi ở nơi khác. Xem lại giá trị mới nhất và thử lại.” |
| BR-011 | ==Remove chỉ có ở centre có cài đặt cấp Centre. Hệ thống hỏi xác nhận trước; sau khi xác nhận, hệ thống bỏ cài đặt riêng và centre theo cấp trên kế tiếp đang có: Brand (chỉ Watermark), Country, rồi Default. Remove khác Restore to default: Restore to default đưa centre thẳng về giá trị mặc định, bỏ qua cài đặt cấp Country và Brand đang có.== |
| BR-012 | ==HQ Admin đặt, đặt lại, Remove, Restore to default ở mọi cấp và cập nhật giá trị mặc định. Centre Director được cấp quyền chỉ đặt lại, Remove và Restore to default cài đặt cấp Centre đã có của centre mình; không đặt mới, không đặt ở cấp Country hoặc Brand, không Restore to default centre đang theo cấp Country hoặc Brand, không cập nhật giá trị mặc định.== |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | ==Chưa chọn cấp áp dụng; chưa chọn đối tượng và chưa bật All; người dùng không có quyền với đối tượng đã chọn.== | ==Không lưu. Hiển thị dưới trường Cấp áp dụng / Đối tượng áp dụng: “Chọn cấp áp dụng.”; “Chọn ít nhất một mục hoặc bật All.”; “Bạn không có quyền với một số mục đã chọn.”== |
| VAL-002 | ==Remove hoặc Restore to default cài đặt của centre mà người dùng không có quyền.== | Không xoá. Hiển thị “Bạn không có quyền xóa cài đặt của centre này.”  |
| VAL-003 | ==Cập nhật giá trị mặc định nhưng giá trị không đổi (với Watermark: cả trạng thái và ảnh watermark không đổi).== | Không lưu. Hiển thị “Chọn giá trị khác để cập nhật mặc định.”  |
|  |  |   |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-180: UI-US-001-01 - Settings › Communication › Cho phép tải ảnh |  |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| ==Set value== | ==Nút trên danh sách== | — | — | FR-002; BR-001; BR-012 | ==Mở form đặt giá trị: Cấp áp dụng, All, Đối tượng áp dụng và giá trị của cài đặt.== |
| ==Cấp áp dụng== | Chọn | Có | Trống | VAL-001; BR-001 | ==Country hoặc Centre. Đổi cấp thì danh sách Đối tượng áp dụng đổi theo.== |
| All | Công tắc | — | Tắt | BR-001 | ==Bật thì áp cho mọi đối tượng của cấp đã chọn trong phạm vi người dùng; không chọn được Đối tượng áp dụng.== |
| ==Đối tượng áp dụng== | Chọn nhiều, có tìm kiếm và Select all | Có khi chưa bật All | Trống | VAL-001; BR-001; BR-009 | ==Danh sách country, centre theo cấp đã chọn, trong phạm vi người dùng. Đối tượng đã có cài đặt vẫn chọn được; lưu thì ghi đè.== |
| ==See impact== | ==Nút trong form Set value== | — | ==Hiện khi cấp áp dụng là Country== | BR-008 | ==Hiển thị số centre và danh sách centre sẽ đổi giá trị: Centre, From, To. Chưa lưu.== |
| Cho phép tải ảnh | Công tắc | — | Bật | BR-002 | Bật thì áp cho bài đăng từ ngày bật; tắt thì áp cho mọi bài đăng. |
| ==Change log== | ==Nút trên từng dòng, gồm dòng All other centres== | — | — | FR-005; BR-004 | ==Mở danh sách các lần thay đổi của dòng, mới nhất trước: When, Activity, From, To, Note, By.== |
| Restore to default | Mục trong menu của dòng; nút khi chọn nhiều dòng | — | ==Hiện khi cấp áp dụng khác Default== | FR-006; BR-003; VAL-002 | Mở hộp xác nhận gồm giá trị mặc định, số centre bị ảnh hưởng và danh sách centre, với nút Cancel, Restore to default.  |
| ==Remove== | ==Nút trên dòng + hộp xác nhận== | — | ==Chỉ hiện khi cấp áp dụng là Centre== | FR-006; BR-011; VAL-002 | ==Bỏ cài đặt riêng; centre theo cấp trên kế tiếp. Nút Cancel, Remove.== |
| Tìm kiếm, bộ lọc Country / Centre / Level, Export | Ô tìm kiếm; chọn; nút | — | All countries; All centres; All levels | BR-006 | Lọc danh sách; Export tải danh sách đang hiển thị. |
| All other centres | Dòng mặc định, nút Update | — | Giá trị mặc định | BR-007; VAL-003 | Update mở hộp cập nhật giá trị mặc định. |
| View | Tên centre; mục trong menu của dòng | — | — | BR-006 | Mở chi tiết: Country, Centre, giá trị, cấp áp dụng, người đặt, thời điểm cập nhật. |
| Bước xác nhận | Hộp xác nhận | — | — | BR-008 | Nút Back, Confirm. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-001 | ==Lưu cài đặt Cho phép tải ảnh theo cấp áp dụng và đối tượng (country, centre): giá trị, người đổi, thời điểm. Lưu ngày bật theo từng centre (BR-002). Lưu trạng thái đã Restore to default của centre (BR-003). Khi Remove, bỏ bản ghi cấp Centre (BR-011). Ghi lịch sử theo BR-004. Lưu giá trị mặc định: giá trị, người đổi, thời điểm; ghi lịch sử theo BR-007.== |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-001 | ==Country Singapore có centre C1, C2, C3; không centre nào có cài đặt cấp Centre.== | ==HQ Admin chọn cấp Country, chọn Singapore, tắt Cho phép tải ảnh và lưu.== | ==C1, C2, C3 hiển thị Tắt, cấp Country: Singapore; lịch sử có dòng thay đổi của từng centre.== | FR-002; BR-001; BR-004; DATA-001  |
| AC-002 | ==C1, C2, C3 đang Tắt theo cài đặt cấp Country Singapore.== | ==HQ Admin chọn cấp Centre, chọn C1, bật Cho phép tải ảnh và lưu ngày 21/12/2026.== | ==C1 hiển thị Bật, cấp Centre, ngày bật 21/12/2026; C2, C3 giữ Tắt, cấp Country.== | ==FR-001; FR-002; BR-001; BR-002; BR-005== |
| AC-003 | C1 bật ngày 21/12/2026. C1 có bài đăng ngày 19/12, 20/12, 21/12, 22/12. | Phụ huynh của C1 mở từng bài đăng ngày 22/12. | Bài 21/12, 22/12 có chức năng tải ảnh; bài 19/12, 20/12 không có. | BR-002 |
| AC-004 | Như AC-003; ngày 25/12/2026 C1 tắt. | Phụ huynh của C1 mở bài 21/12 và 22/12 ngày 26/12. | Không bài nào có chức năng tải ảnh. | BR-002 |
| AC-005 | ==HQ Admin chưa chọn cấp áp dụng.== | Lưu cài đặt. | ==Không lưu; hiển thị lỗi dưới trường Cấp áp dụng.== | VAL-001  |
| AC-006 | Cài đặt của C1 đã đổi 2 lần. | ==Mở Change log của C1.== | Hiển thị 2 dòng, mới nhất trước; không có nút sửa, xoá. | FR-005; BR-004  |
| AC-007 | ==C1 có Cho phép tải ảnh = Bật ở cấp Centre; giá trị mặc định Tắt.== | HQ Admin chọn Restore to default ở dòng C1 và xác nhận. | ==Dòng C1 vẫn trong danh sách, hiển thị Tắt, cấp Default; phụ huynh của C1 không tải được ảnh của mọi bài đăng; Change log có dòng Update, Note “Restored to default”.== | FR-006; BR-003; BR-004; DATA-001  |
| AC-008 | C1, C2 có cài đặt do HQ Admin đặt. | HQ Admin chọn dòng C1, C2, chọn Restore to default rồi chọn Cancel; sau đó chọn Restore to default lại và xác nhận. | ==Lần chọn Cancel: không thay đổi. Lần xác nhận: dòng C1, C2 hiển thị giá trị mặc định, cấp Default.== | FR-006; BR-003  |
| AC-009 | Centre Director của C1 không được cấp quyền cài đặt cấp centre. | Chọn Restore to default ở dòng C1 và xác nhận. | Không xoá; hiển thị “Bạn không có quyền xóa cài đặt của centre này.” | VAL-002 |
| AC-010 | C1 có cài đặt cấp Centre; C2, C3 theo cài đặt cấp Country Singapore. | HQ Admin lọc Level = Centre, rồi chọn Export. | Danh sách chỉ còn dòng C1; file tải về có các dòng đang hiển thị. | FR-001; BR-006 |
| AC-011 | C1 bật Cho phép tải ảnh ngày 21/12/2026 do HQ Admin đặt. | HQ Admin chọn tên C1. | Chi tiết hiển thị Country Singapore, Centre C1, Bật, cấp Centre, ngày bật 21/12/2026, người đặt và thời điểm cập nhật. | FR-003; BR-006 |
| AC-012 | C1 đang Tắt. | ==HQ Admin chọn cấp Centre, chọn C1, bật công tắc và chọn Save; chọn Back; chọn Save lại rồi chọn Confirm.== | Bước xác nhận hiển thị Singapore, C1, giá trị cũ Tắt, giá trị mới Bật; Back quay lại hộp chỉnh; Confirm lưu C1 Bật. | FR-002; BR-008  |
| AC-013 | Giá trị mặc định Tắt; C1 có cài đặt cấp Centre; C2, C3 không có cài đặt. | HQ Admin chọn Update ở dòng All other centres, chọn Bật, chọn Save rồi Confirm. | Bước xác nhận hiển thị 2 centre bị ảnh hưởng: C2, C3; sau khi lưu C2, C3 hiển thị Bật, cấp Default; C1 giữ nguyên. | FR-004; BR-007; BR-008 |
| AC-014 | Giá trị mặc định Tắt. | HQ Admin cập nhật giá trị mặc định, giữ Tắt và chọn Save. | Không lưu; hiển thị “Chọn giá trị khác để cập nhật mặc định.” | VAL-003 |
| AC-015 | ==Giá trị mặc định Tắt. Singapore có cài đặt cấp Country Tắt; C1 có cài đặt cấp Centre Bật; C2 đã Restore to default; C3 theo cấp Country.== | ==HQ Admin chọn cấp Country, chọn Singapore, chọn Bật, chọn See impact; sau đó chọn Save rồi Confirm.== | ==See impact hiển thị 2 centre: C2, C3, từ Tắt sang Bật, chưa lưu. Sau khi lưu: C2, C3 Bật, cấp Country; C1 giữ Bật, cấp Centre.== | BR-005; BR-008; BR-003  |
| AC-016 | Hai HQ Admin cùng mở sửa cài đặt của C1; người thứ nhất lưu trước. | Người thứ hai chọn Confirm. | Không lưu; hiển thị “Cài đặt vừa được thay đổi ở nơi khác. Xem lại giá trị mới nhất và thử lại.” | BR-010 |
| AC-017 | ==C1 có cài đặt cấp Centre Bật do HQ Admin đặt ngày 21/12/2026.== | ==HQ Admin chọn cấp Centre, chọn C1, chọn Tắt, chọn Save rồi Confirm ngày 23/12.== | ==Danh sách vẫn có một dòng C1, giá trị Tắt, cấp Centre; Change log có dòng Setting, From Bật (Centre), To Tắt (Centre).== | FR-002; BR-009; BR-004  |
| AC-018 | ==Giá trị mặc định Bật; Singapore có cài đặt cấp Country Tắt; C1 thuộc Singapore, có cài đặt cấp Centre Bật.== | ==HQ Admin chọn Remove ở dòng C1 và xác nhận.== | ==C1 hiển thị Tắt, cấp Country: Singapore, không theo giá trị mặc định; Change log có dòng Update, Note “Follows the level above”.== | FR-006; BR-011; BR-004  |
| AC-019 | ==Singapore có cài đặt cấp Country Tắt, đang áp cho C1, C2, C3.== | ==HQ Admin chọn cấp Country, chọn Singapore, chọn Bật, chọn Save rồi Confirm.== | ==Bước xác nhận có ba dòng C1, C2, C3; sau khi lưu cả ba centre hiển thị giá trị mới, cấp Country; lịch sử có một dòng cho từng centre.== | BR-009; BR-008; BR-004  |
| AC-020 | ==C1 có cài đặt cấp Centre Bật, ngày bật 21/12/2026; C1 có bài đăng ngày 22/12.== | ==HQ Admin đặt lại C1 với giá trị Bật ngày 25/12/2026.== | ==Ngày bật của C1 vẫn là 21/12/2026; phụ huynh vẫn tải được ảnh của bài 22/12.== | BR-002; BR-009  |
| AC-021 | ==Centre Director của C1 được cấp quyền cài đặt cấp centre; Singapore có cài đặt cấp Country.== | ==Centre Director mở danh sách.== | ==Không có nút Set value, không có nút Update ở dòng All other centres; dòng C1 chỉ có View và Change log.== | BR-012; BR-006  |

## 6.2 BBA-180: US-002 - Cài đặt thời hạn hiệu lực link

### User Story

Là HQ Admin, tôi muốn đặt thời hạn hiệu lực cho link nhà trường chia sẻ, cho cả country hoặc cho từng centre, để link ảnh và bài đăng chỉ mở được trong thời gian cho phép.

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-007 | Xem danh sách thời hạn hiệu lực link của các centre; tìm kiếm, lọc và xuất danh sách. |
| FR-008 | ==Đặt, đặt lại thời hạn hiệu lực link ở cấp Country hoặc Centre; xem trước các centre bị ảnh hưởng (See impact).== |
| FR-009 | Xem chi tiết thời hạn hiệu lực link của một centre. |
| FR-010 | Cập nhật giá trị mặc định của thời hạn hiệu lực link. |
| FR-011 | Chia sẻ link tới phụ huynh hoặc giáo viên; xem các link đã chia sẻ và thời điểm hết hạn. |
| FR-012 | ==Xem lịch sử thay đổi của thời hạn hiệu lực link theo từng dòng (Change log).== |
| FR-013 | ==Khôi phục thời hạn hiệu lực link của một hoặc nhiều centre về giá trị mặc định (Restore to default), hoặc bỏ cài đặt riêng của centre để centre theo cấp trên kế tiếp (Remove).== |

### Functional Flow - Main

1\. ==HQ Admin mở Settings › Communication › Thời hạn hiệu lực link. Hệ thống hiển thị giá trị của từng centre và cấp áp dụng (Set at) (FR-007).==
2\. ==HQ Admin chọn Set value, chọn cấp áp dụng (Country hoặc Centre), chọn một hoặc nhiều đối tượng của cấp đó hoặc bật All. HQ Admin nhập số, chọn đơn vị Giờ hoặc Ngày. Với cấp Country, HQ Admin có thể chọn See impact để xem trước các centre bị ảnh hưởng. HQ Admin chọn Save; hệ thống hiển thị bước xác nhận; HQ Admin chọn Confirm (FR-008, BR-001, BR-005, BR-013, BR-008).==
3\. ==Hệ thống lưu giá trị cho các đối tượng đã chọn, ghi đè giá trị cũ nếu có, và ghi lịch sử (FR-008, BR-009, BR-004).==
4\. Nhân viên centre chia sẻ link tới phụ huynh hoặc giáo viên. Hệ thống tạo link và ghi thời điểm hết hạn bằng thời điểm chia sẻ cộng thời hạn đang đặt của centre (FR-011, BR-014).
5\. ==Người nhận mở link còn hạn. Hệ thống mở nội dung của link. Với link tải về, người nhận chọn Tải xuống; hệ thống kiểm tra Cho phép tải ảnh của centre tại thời điểm đó và trả bản ảnh có watermark theo cài đặt Watermark của centre (FR-011, BR-014, BR-015, BR-019).==

### Functional Flow - Alternative

1\. Người nhận mở link đã hết hạn. Hệ thống hiển thị “Link đã hết hạn.” (FR-011, BR-014).
2\. ==Centre tắt Cho phép tải ảnh khi link tải về còn hạn. Người nhận vẫn mở được nội dung của link; hệ thống ẩn nút Tải xuống và hiển thị “Centre hiện không cho phép tải ảnh.” Thời điểm hết hạn của link giữ nguyên (BR-015, BR-002).==
3\. HQ Admin đổi thời hạn. Link đã chia sẻ giữ thời điểm hết hạn cũ; link chia sẻ sau thời điểm lưu dùng thời hạn mới (FR-008, BR-016).
4\. ==HQ Admin chọn Change log ở một dòng. Hệ thống hiển thị các lần thay đổi của dòng đó, mới nhất trước (FR-012, BR-004).==
5\. ==HQ Admin chọn Restore to default ở một dòng, hoặc chọn nhiều dòng rồi chọn Restore to default. Hệ thống hiển thị hộp xác nhận gồm giá trị mặc định và các centre bị ảnh hưởng. HQ Admin xác nhận; các centre đã chọn dùng giá trị mặc định, dòng vẫn trong danh sách với cấp Default; hệ thống ghi Change log; link đã chia sẻ giữ thời điểm hết hạn đã ghi (FR-013, BR-018, BR-004, BR-016).==
6\. ==HQ Admin chọn Cancel ở hộp xác nhận. Hệ thống đóng hộp xác nhận, không thay đổi cài đặt (FR-013).==
7\. HQ Admin tìm kiếm, lọc theo country, centre, cấp áp dụng hoặc chọn Export để xuất danh sách (FR-007, BR-006).
8\. HQ Admin chọn tên centre hoặc View ở một dòng. Hệ thống hiển thị chi tiết cài đặt của centre (FR-009).
9\. HQ Admin chọn Update ở dòng All other centres, chọn giá trị mới và chọn Save. Hệ thống hiển thị số centre bị ảnh hưởng; HQ Admin chọn Confirm. Hệ thống lưu giá trị mặc định và ghi lịch sử (FR-010, BR-007, BR-008).
10\. ==HQ Admin đặt lại một country hoặc centre đã có cài đặt. Hệ thống ghi đè giá trị cũ, không tạo thêm bản ghi, và ghi giá trị cũ, giá trị mới vào Change log (FR-008, BR-009, BR-004).==
11\. ==HQ Admin chọn Remove ở dòng có cài đặt cấp Centre. Hệ thống hiển thị hộp xác nhận; HQ Admin xác nhận. Hệ thống bỏ cài đặt riêng, centre theo cấp trên kế tiếp (Country hoặc Default); hệ thống ghi Change log (FR-013, BR-011, BR-004).==

### Functional Flow - Exceptions

1\. Thời hạn trống hoặc không phải số nguyên dương. Hệ thống không lưu và báo lỗi (VAL-004).
2\. ==Chưa chọn cấp áp dụng, chưa chọn đối tượng và chưa bật All, hoặc người dùng không có quyền với đối tượng đã chọn. Hệ thống không lưu và báo lỗi (VAL-001).==
3\. ==Người dùng không có quyền Remove hoặc Restore to default cài đặt của centre đã chọn. Hệ thống không thay đổi và báo lỗi (VAL-002).==
4\. Cài đặt bị người khác thay đổi trong lúc đang sửa. Hệ thống không lưu và báo lỗi (BR-010).
5\. Cập nhật giá trị mặc định nhưng giá trị không đổi. Hệ thống không lưu và báo lỗi (VAL-003).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-013 | ==Thời hạn hiệu lực link nhập theo số giờ hoặc số ngày; người cấu hình chọn đơn vị. Thời hạn áp cho mọi link nhà trường chia sẻ: link tải về, link bài đăng và các link chia sẻ khác. Ảnh tải từ link tải về có watermark theo cài đặt Watermark của centre sở hữu nội dung (BR-019).== |
| BR-014 | Thời hạn bắt đầu tính khi nhà trường chia sẻ link tới phụ huynh hoặc giáo viên. Thời điểm hết hạn bằng thời điểm chia sẻ cộng thời hạn của centre sở hữu nội dung tại thời điểm chia sẻ. Mỗi lần chia sẻ tạo một link mới với thời điểm hết hạn riêng. Từ thời điểm hết hạn, link không mở được. |
| BR-015 | ==Thời điểm hết hạn của link tải về cố định từ lúc chia sẻ; bật / tắt Cho phép tải ảnh không kéo dài và không tính lại thời hạn. Mỗi lần người nhận chọn Tải xuống, hệ thống kiểm tra Cho phép tải ảnh của centre sở hữu nội dung tại thời điểm đó, theo cùng điều kiện tải ảnh trong Parents App (BR-002). Không đạt điều kiện: trong thời hạn, người nhận vẫn mở được nội dung của link nhưng không có nút Tải xuống và thấy “Centre hiện không cho phép tải ảnh.” Centre tắt rồi bật lại thì ngày bật là ngày bật lại (BR-002), nên ảnh của bài đăng trước ngày đó không tải được từ link cũ.== |
| BR-016 | Đổi thời hạn chỉ áp cho link chia sẻ sau thời điểm lưu; link đã chia sẻ giữ thời điểm hết hạn đã ghi. |
| BR-017 | ==Thời hạn hiệu lực link đặt ở cấp Country hoặc Centre. Thứ tự ưu tiên, đặt lại, Remove, See impact và Change log theo BR-005, BR-009, BR-011, BR-008 và BR-004. Mỗi lần giá trị đang áp cho centre thay đổi, link đã chia sẻ giữ thời điểm hết hạn đã ghi (BR-016).== |
| BR-018 | ==Khi khôi phục về mặc định, hệ thống hỏi xác nhận trước, hiển thị giá trị mặc định và các centre bị ảnh hưởng. Sau khi khôi phục, centre dùng giá trị mặc định hiện tại (ban đầu: thời hạn hiệu lực link 7 ngày), bỏ qua cài đặt cấp Country đang có; dòng của centre vẫn trong danh sách với cấp áp dụng Default. Khi country chứa centre được đặt lại sau đó, centre theo giá trị mới của cấp đó. Change log ghi lại lần khôi phục này.== |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-004 | Thời hạn trống hoặc không phải số nguyên dương. | Không lưu. Hiển thị “Nhập số lớn hơn 0.” |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-180: UI-US-002-01 - Settings › Communication › Thời hạn hiệu lực link |  |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| ==Set value== | ==Nút trên danh sách== | — | — | FR-008; BR-001; BR-012 | ==Mở form đặt giá trị: Cấp áp dụng, All, Đối tượng áp dụng và giá trị của cài đặt.== |
| ==Cấp áp dụng== | Chọn | Có | Trống | VAL-001; BR-001 | ==Country hoặc Centre. Đổi cấp thì danh sách Đối tượng áp dụng đổi theo.== |
| All | Công tắc | — | Tắt | BR-001 | ==Bật thì áp cho mọi đối tượng của cấp đã chọn trong phạm vi người dùng; không chọn được Đối tượng áp dụng.== |
| ==Đối tượng áp dụng== | Chọn nhiều, có tìm kiếm và Select all | Có khi chưa bật All | Trống | VAL-001; BR-001; BR-009 | ==Danh sách country, centre theo cấp đã chọn, trong phạm vi người dùng. Đối tượng đã có cài đặt vẫn chọn được; lưu thì ghi đè.== |
| ==See impact== | ==Nút trong form Set value== | — | ==Hiện khi cấp áp dụng là Country== | BR-008 | ==Hiển thị số centre và danh sách centre sẽ đổi giá trị: Centre, From, To. Chưa lưu.== |
| Thời hạn hiệu lực | Ô nhập số | Có | 7 | VAL-004; BR-013 | — |
| Đơn vị | Chọn | Có | Ngày | BR-013 | Giờ hoặc Ngày. |
| ==Change log== | ==Nút trên từng dòng, gồm dòng All other centres== | — | — | FR-012; BR-004 | ==Mở danh sách các lần thay đổi của dòng, mới nhất trước: When, Activity, From, To, Note, By.== |
| Restore to default | Mục trong menu của dòng; nút khi chọn nhiều dòng | — | ==Hiện khi cấp áp dụng khác Default== | FR-013; BR-018; VAL-002 | Mở hộp xác nhận gồm giá trị mặc định, số centre bị ảnh hưởng và danh sách centre, với nút Cancel, Restore to default.  |
| ==Remove== | ==Nút trên dòng + hộp xác nhận== | — | ==Chỉ hiện khi cấp áp dụng là Centre== | FR-013; BR-011; VAL-002 | ==Bỏ cài đặt riêng; centre theo cấp trên kế tiếp. Nút Cancel, Remove.== |
| Tìm kiếm, bộ lọc Country / Centre / Level, Export | Ô tìm kiếm; chọn; nút | — | All countries; All centres; All levels | BR-006 | Lọc danh sách; Export tải danh sách đang hiển thị. |
| All other centres | Dòng mặc định, nút Update | — | Giá trị mặc định | BR-007; VAL-003 | Update mở hộp cập nhật giá trị mặc định. |
| View | Tên centre; mục trong menu của dòng | — | — | BR-006 | Mở chi tiết: Country, Centre, giá trị, cấp áp dụng, người đặt, thời điểm cập nhật. |
| Bước xác nhận | Hộp xác nhận | — | — | BR-008 | Nút Back, Confirm. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-002 | ==Lưu thời hạn hiệu lực link theo cấp áp dụng và đối tượng (country, centre): giá trị, đơn vị, người đổi, thời điểm; lưu trạng thái đã Restore to default của centre (BR-018); khi Remove, bỏ bản ghi cấp Centre (BR-011); ghi lịch sử theo BR-004. Với mỗi link: nội dung, loại link, centre, người chia sẻ, người nhận, thời điểm chia sẻ, thời điểm hết hạn. Lưu giá trị mặc định: giá trị, người đổi, thời điểm; ghi lịch sử theo BR-007.== |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-022 | Thời hạn của C1 là 48 Giờ. | Nhân viên C1 chia sẻ link tải về cho phụ huynh lúc 09:00 ngày 21/12/2026; người nhận mở link lúc 08:00 ngày 23/12, rồi lúc 09:01 ngày 23/12. | Lần mở lúc 08:00 mở được nội dung; lần mở lúc 09:01 hiển thị “Link đã hết hạn.” | FR-011; BR-013; BR-014; DATA-002 |
| AC-023 | Thời hạn của C1 là 7 Ngày. Nhân viên C1 chia sẻ link A lúc 10:00 ngày 01/01/2027. | HQ Admin đổi thời hạn của C1 thành 3 Ngày lúc 09:00 ngày 02/01/2027; nhân viên chia sẻ link B lúc 10:00 cùng ngày. | Link A hết hạn lúc 10:00 ngày 08/01/2027; link B hết hạn lúc 10:00 ngày 05/01/2027. C1 hiển thị 3 Ngày; lịch sử có dòng: giá trị cũ 7 Ngày, giá trị mới 3 Ngày. | FR-007; FR-008; FR-012; BR-004; BR-014; BR-016 |
| AC-024 | HQ Admin đang sửa thời hạn của C1. | Nhập 0 và lưu. | Không lưu; hiển thị “Nhập số lớn hơn 0.” | VAL-004 |
| AC-025 | ==Thời hạn của C1 là 48 Giờ ở cấp Centre; giá trị mặc định 7 Ngày. Nhân viên C1 chia sẻ link A lúc 09:00 ngày 21/12/2026.== | ==HQ Admin chọn Restore to default cho C1 và xác nhận lúc 10:00 cùng ngày; nhân viên chia sẻ link B lúc 11:00.== | ==Dòng C1 hiển thị 7 Ngày, cấp Default; link A hết hạn lúc 09:00 ngày 23/12/2026; link B hết hạn lúc 11:00 ngày 28/12/2026.== | FR-013; BR-018; BR-016; DATA-002  |
| AC-026 | ==C1 bật Cho phép tải ảnh ngày 20/12/2026; thời hạn 7 Ngày. Nhân viên C1 chia sẻ link tải về ảnh của bài đăng ngày 21/12, lúc 09:00 ngày 21/12/2026.== | ==C1 tắt Cho phép tải ảnh ngày 24/12; người nhận mở link ngày 24/12 và ngày 28/12 lúc 10:00.== | ==Ngày 24/12: mở được nội dung, không có nút Tải xuống, hiển thị “Centre hiện không cho phép tải ảnh.” Ngày 28/12 lúc 10:00: hiển thị “Link đã hết hạn.”== | BR-015; BR-014; BR-002  |
| AC-027 | ==Như AC-026; C1 bật lại Cho phép tải ảnh ngày 26/12/2026. Nhân viên C1 chia sẻ thêm link tải về ảnh của bài đăng ngày 26/12.== | ==Người nhận mở cả hai link ngày 27/12 và chọn Tải xuống.== | ==Link ảnh bài đăng 26/12: tải được ảnh. Link ảnh bài đăng 21/12: không có nút Tải xuống vì bài đăng trước ngày bật 26/12.== | BR-015; BR-002  |
| AC-028 | ==Singapore đặt cấp Country 3 Ngày; C1 đặt cấp Centre 48 Giờ. Nhân viên C1 chia sẻ link A lúc 09:00 ngày 21/12/2026.== | ==HQ Admin chọn Remove ở dòng C1 và xác nhận lúc 10:00 cùng ngày; nhân viên chia sẻ link B lúc 11:00.== | ==C1 hiển thị 3 Ngày, cấp Country: Singapore; link A hết hạn lúc 09:00 ngày 23/12/2026; link B hết hạn lúc 11:00 ngày 24/12/2026.== | FR-013; BR-011; BR-016; BR-017  |

## 6.3 BBA-180: US-003 - Cài đặt watermark trên ảnh tải về

### User Story

==Là HQ Admin, tôi muốn bật / tắt watermark trên ảnh tải về từ bài đăng và từ link tải về được chia sẻ, cho cả country, cho từng brand hoặc cho từng centre, để ảnh của nhà trường khi được tải về luôn có logo của nhà trường.==

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-014 | Xem danh sách cài đặt Watermark của các centre; tìm kiếm, lọc và xuất danh sách. |
| FR-015 | ==Đặt, đặt lại cài đặt Watermark ở cấp Country, Brand hoặc Centre; xem trước các centre bị ảnh hưởng (See impact).== |
| FR-016 | Xem chi tiết cài đặt Watermark của một centre. |
| FR-017 | Cập nhật giá trị mặc định của cài đặt Watermark. |
| FR-018 | Xem trước ảnh có watermark. |
| FR-019 | ==Xem lịch sử thay đổi của cài đặt Watermark theo từng dòng (Change log).== |
| FR-020 | ==Khôi phục cài đặt Watermark của một hoặc nhiều centre về giá trị mặc định (Restore to default), hoặc bỏ cài đặt riêng của centre để centre theo cấp trên kế tiếp (Remove).== |

### Functional Flow - Main

1\. ==HQ Admin mở Settings › Communication › Watermark. Hệ thống hiển thị trạng thái và tên file ảnh watermark của từng centre và cấp áp dụng (Set at) (FR-014).==
2\. ==HQ Admin chọn Set value, chọn cấp áp dụng (Country, Brand hoặc Centre), chọn một hoặc nhiều đối tượng của cấp đó hoặc bật All. HQ Admin bật công tắc và chọn Upload PNG để tải lên ảnh watermark. Hệ thống hiển thị ảnh đã tải lên và cập nhật ảnh xem trước (FR-015, FR-018, BR-001, BR-005, BR-020).==
3\. ==Với cấp Country hoặc Brand, HQ Admin có thể chọn See impact để xem trước các centre bị ảnh hưởng. HQ Admin chọn Save. Hệ thống hiển thị bước xác nhận; HQ Admin chọn Confirm. Hệ thống lưu giá trị cho các đối tượng đã chọn, ghi đè giá trị cũ nếu có, và ghi lịch sử (FR-015, BR-009, BR-004, BR-008).==
4\. ==Phụ huynh tải ảnh của bài đăng ở centre đang bật Watermark. Hệ thống thêm ảnh watermark vào bản ảnh tải về; ảnh trong bài đăng giữ nguyên (BR-019).==
5\. ==Người nhận mở link tải về còn hạn của centre đang bật Watermark và chọn Tải xuống. Hệ thống thêm ảnh watermark vào bản ảnh tải về; ảnh hiển thị trên trang link giữ nguyên (BR-019, BR-014).==

### Functional Flow - Alternative

1\. ==HQ Admin chọn cấp Country và một country. Hệ thống áp giá trị cho mọi centre của country đó, trừ centre có cài đặt cấp Brand hoặc Centre (FR-015, BR-001, BR-005).==
2\. ==HQ Admin chọn cấp Brand và một brand. Hệ thống áp giá trị cho mọi centre của brand đó, kể cả centre đang theo cấp Country, trừ centre có cài đặt cấp Centre (FR-015, BR-023, BR-005).==
3\. Cho phép tải ảnh của centre đang tắt. Phụ huynh không tải được ảnh; danh sách hiển thị Watermark của centre là không áp dụng (BR-021).
4\. ==HQ Admin chọn Replace PNG để đổi ảnh watermark, hoặc Remove PNG để bỏ ảnh đã tải lên rồi tải ảnh khác. Ảnh tải về sau thời điểm lưu dùng ảnh watermark mới (FR-015, BR-019, BR-020).==
5\. ==HQ Admin chọn Change log ở một dòng. Hệ thống hiển thị các lần thay đổi của dòng đó, mới nhất trước (FR-019, BR-004).==
6\. ==HQ Admin chọn Restore to default ở một dòng, hoặc chọn nhiều dòng rồi chọn Restore to default. Hệ thống hiển thị hộp xác nhận gồm giá trị mặc định và các centre bị ảnh hưởng. HQ Admin xác nhận; các centre đã chọn dùng giá trị mặc định, dòng vẫn trong danh sách với cấp Default; hệ thống ghi Change log (FR-020, BR-022, BR-004).==
7\. ==HQ Admin chọn Cancel ở hộp xác nhận. Hệ thống đóng hộp xác nhận, không thay đổi cài đặt (FR-020).==
8\. ==HQ Admin tìm kiếm, lọc theo country, brand, centre, cấp áp dụng hoặc chọn Export để xuất danh sách (FR-014, BR-006).==
9\. HQ Admin chọn tên centre hoặc View ở một dòng. Hệ thống hiển thị chi tiết cài đặt của centre (FR-016).
10\. HQ Admin chọn Update ở dòng All other centres, chọn giá trị mới và chọn Save. Hệ thống hiển thị số centre bị ảnh hưởng; HQ Admin chọn Confirm. Hệ thống lưu giá trị mặc định và ghi lịch sử (FR-017, BR-007, BR-008).
11\. ==HQ Admin đặt lại một country, brand hoặc centre đã có cài đặt. Hệ thống ghi đè giá trị cũ, không tạo thêm bản ghi, và ghi giá trị cũ, giá trị mới vào Change log (FR-015, BR-009, BR-004).==
12\. ==HQ Admin chọn Remove ở dòng có cài đặt cấp Centre. Hệ thống hiển thị hộp xác nhận; HQ Admin xác nhận. Hệ thống bỏ cài đặt riêng, centre theo cấp trên kế tiếp (Brand, Country hoặc Default); hệ thống ghi Change log (FR-020, BR-011, BR-004).==

### Functional Flow - Exceptions

1\. ==Bật Watermark nhưng chưa tải lên ảnh, hoặc file tải lên không phải PNG hợp lệ hay lớn hơn 2 MB. Hệ thống không nhận file hoặc không lưu và báo lỗi (VAL-005).==
2\. ==Chưa chọn cấp áp dụng, chưa chọn đối tượng và chưa bật All, hoặc người dùng không có quyền với đối tượng đã chọn. Hệ thống không lưu và báo lỗi (VAL-001).==
3\. ==Người dùng không có quyền Remove hoặc Restore to default cài đặt của centre đã chọn. Hệ thống không thay đổi và báo lỗi (VAL-002).==
4\. Cài đặt bị người khác thay đổi trong lúc đang sửa. Hệ thống không lưu và báo lỗi (BR-010).
5\. Cập nhật giá trị mặc định nhưng giá trị không đổi. Hệ thống không lưu và báo lỗi (VAL-003).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-019 | ==Watermark là ảnh PNG đặt ở góc dưới bên phải của bản ảnh tải về, rộng bằng 15% chiều rộng ảnh, độ mờ 30%. Watermark áp cho mọi bản ảnh tải về từ hệ thống: ảnh phụ huynh tải từ bài đăng trên Parents App và ảnh người nhận tải từ link tải về nhà trường chia sẻ. Ảnh hiển thị trong bài đăng, Gallery và trên trang link giữ nguyên, không có watermark. Watermark theo cài đặt của centre sở hữu bài đăng hoặc link tại thời điểm tải ảnh, kể cả với link chia sẻ trước khi đổi cài đặt.== |
| BR-020 | ==Khi bật Watermark, ảnh watermark bắt buộc tải lên, ở mọi cấp và cả khi cập nhật giá trị mặc định sang Bật. File phải là PNG, dung lượng tối đa 2 MB; khuyến nghị nền trong suốt, chiều rộng 500–1000 px. Khi tắt, ảnh tải về không có watermark.== |
| BR-021 | ==Bật Watermark không bật Cho phép tải ảnh. Khi Cho phép tải ảnh của centre tắt, cài đặt Watermark được giữ nhưng không áp dụng: danh sách hiển thị nhãn “Không áp dụng” cạnh trạng thái; chi tiết hiển thị “Không áp dụng khi centre tắt tải ảnh. Ảnh watermark đã lưu được giữ.”== |
| BR-022 | ==Khi khôi phục về mặc định, hệ thống hỏi xác nhận trước, hiển thị giá trị mặc định và các centre bị ảnh hưởng. Sau khi khôi phục, centre dùng giá trị mặc định hiện tại (ban đầu: Watermark tắt), bỏ qua cài đặt cấp Country hoặc Brand đang có; dòng của centre vẫn trong danh sách với cấp áp dụng Default. Khi country hoặc brand chứa centre được đặt lại sau đó, centre theo giá trị mới của cấp đó. Change log ghi lại lần khôi phục này.== |
| BR-023 | ==Watermark đặt ở cấp Country, Brand hoặc Centre. Thứ tự ưu tiên: Centre, Brand, Country, Default (BR-005). Mỗi brand hoặc centre dùng ảnh watermark riêng khi có cài đặt ở cấp đó. Đặt ở cấp Brand áp cho mọi centre của brand, trừ centre có cài đặt cấp Centre. Đặt ở cấp Country không làm thay đổi centre đang theo cấp Brand hoặc Centre. Đặt lại, Remove, See impact và Change log theo BR-009, BR-011, BR-008 và BR-004.== |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-005 | ==Watermark bật nhưng chưa tải lên ảnh; file không phải PNG hợp lệ; file lớn hơn 2 MB.== | ==Không lưu. Hiển thị dưới trường Ảnh watermark: “Tải lên ảnh PNG.”; “Chọn ảnh PNG hợp lệ.”; “Ảnh PNG phải từ 2 MB trở xuống.”== |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-180: UI-US-003-01 - Settings › Communication › Watermark | Prototype: Sprint 6 › Communication settings › Watermark |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| ==Set value== | ==Nút trên danh sách== | — | — | FR-015; BR-001; BR-012 | ==Mở form đặt giá trị: Cấp áp dụng, All, Đối tượng áp dụng và giá trị của cài đặt.== |
| ==Cấp áp dụng== | Chọn | Có | Trống | VAL-001; BR-001 | ==Country, Brand hoặc Centre. Đổi cấp thì danh sách Đối tượng áp dụng đổi theo.== |
| All | Công tắc | — | Tắt | BR-001 | ==Bật thì áp cho mọi đối tượng của cấp đã chọn trong phạm vi người dùng; không chọn được Đối tượng áp dụng.== |
| ==Đối tượng áp dụng== | Chọn nhiều, có tìm kiếm và Select all | Có khi chưa bật All | Trống | VAL-001; BR-001; BR-009 | ==Danh sách country, brand, centre theo cấp đã chọn, trong phạm vi người dùng. Đối tượng đã có cài đặt vẫn chọn được; lưu thì ghi đè.== |
| ==See impact== | ==Nút trong form Set value== | — | ==Hiện khi cấp áp dụng là Country hoặc Brand== | BR-008 | ==Hiển thị số centre và danh sách centre sẽ đổi giá trị: Centre, From, To. Chưa lưu.== |
| Watermark | Công tắc | — | Tắt | BR-020; BR-021 | ==Bật thì hiển thị trường Ảnh watermark và ảnh xem trước.== |
| ==Ảnh watermark== | ==Tải lên file; nút Upload PNG / Replace PNG, Remove PNG== | Có khi bật | Trống | VAL-005; BR-020 | ==Chỉ nhận file .png. Có ảnh thì hiển thị ảnh và tên file, nút đổi thành Replace PNG, có thêm nút Remove PNG. Ghi chú: “PNG tối đa 2 MB. Khuyến nghị nền trong suốt, chiều rộng 500–1000 px.”== |
| Xem trước | Ảnh mẫu | — | — | FR-018; BR-019 | ==Hiển thị ảnh mẫu có ảnh watermark ở góc dưới bên phải; ghi chú “Góc dưới bên phải · 15% chiều rộng ảnh · độ mờ 30%”.== |
| ==Change log== | ==Nút trên từng dòng, gồm dòng All other centres== | — | — | FR-019; BR-004 | ==Mở danh sách các lần thay đổi của dòng, mới nhất trước: When, Activity, From, To, Note, By.== |
| Restore to default | Mục trong menu của dòng; nút khi chọn nhiều dòng | — | ==Hiện khi cấp áp dụng khác Default== | FR-020; BR-022; VAL-002 | Mở hộp xác nhận gồm giá trị mặc định, số centre bị ảnh hưởng và danh sách centre, với nút Cancel, Restore to default.  |
| ==Remove== | ==Nút trên dòng + hộp xác nhận== | — | ==Chỉ hiện khi cấp áp dụng là Centre== | FR-020; BR-011; VAL-002 | ==Bỏ cài đặt riêng; centre theo cấp trên kế tiếp. Nút Cancel, Remove.== |
| ==Tìm kiếm, bộ lọc Country / Brand / Centre / Level, Export== | Ô tìm kiếm; chọn; nút | — | ==All countries; All brands; All centres; All levels== | BR-006 | Lọc danh sách; Export tải danh sách đang hiển thị.  |
| All other centres | Dòng mặc định, nút Update | — | Giá trị mặc định | BR-007; VAL-003 | Update mở hộp cập nhật giá trị mặc định. |
| View | Tên centre; mục trong menu của dòng | — | — | BR-006 | ==Mở chi tiết: Country, Brand, Centre, giá trị, cấp áp dụng, người đặt, thời điểm cập nhật.== |
| Bước xác nhận | Hộp xác nhận | — | — | BR-008 | Nút Back, Confirm. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-003 | ==Lưu cài đặt Watermark theo cấp áp dụng và đối tượng (country, brand, centre): bật / tắt, ảnh watermark (file PNG, tên file), người đổi, thời điểm. Lưu trạng thái đã Restore to default của centre (BR-022). Khi Remove, bỏ bản ghi cấp Centre (BR-011). Ghi lịch sử theo BR-004; giá trị trong lịch sử gồm trạng thái và tên file ảnh watermark. Lưu giá trị mặc định: bật / tắt, ảnh watermark (file PNG, tên file) khi bật, người đổi, thời điểm; ghi lịch sử theo BR-007.== |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-029 | ==Country Singapore có centre C1, C2, C3, không có cài đặt cấp Brand hoặc Centre; Cho phép tải ảnh của C1 đang bật.== | ==HQ Admin chọn cấp Country, chọn Singapore, bật Watermark, tải lên “logo.png” và lưu; phụ huynh của C1 tải ảnh của một bài đăng.== | ==C1, C2, C3 hiển thị Bật · PNG · logo.png, cấp Country: Singapore; ảnh tải về có logo ở góc dưới bên phải; ảnh trong bài đăng không có watermark; lịch sử có dòng thay đổi của từng centre.== | FR-014; FR-015; BR-001; BR-019; BR-004; DATA-003  |
| AC-030 | HQ Admin đang bật Watermark. | ==Tải lên “logo.png”.== | ==Trường Ảnh watermark hiển thị ảnh và tên logo.png, nút Replace PNG, Remove PNG; ảnh xem trước hiển thị logo ở góc dưới bên phải.== | FR-018; BR-019  |
| AC-031 | HQ Admin bật Watermark. | ==Không tải lên ảnh và lưu; sau đó tải lên “logo.jpg”; sau đó tải lên “big.png” 3 MB.== | ==Lần 1: không lưu, hiển thị “Tải lên ảnh PNG.” Lần 2: không nhận file, hiển thị “Chọn ảnh PNG hợp lệ.” Lần 3: không nhận file, hiển thị “Ảnh PNG phải từ 2 MB trở xuống.”== | VAL-005; BR-020  |
| AC-032 | C2 bật Watermark; Cho phép tải ảnh của C2 tắt. | Phụ huynh của C2 mở bài đăng; HQ Admin mở danh sách Watermark. | ==Bài đăng không có chức năng tải ảnh; dòng C2 hiển thị Watermark không áp dụng, vẫn giữ ảnh watermark đã lưu.== | BR-021  |
| AC-033 | ==C1 bật Watermark “logo.png” ở cấp Centre.== | ==HQ Admin chọn Replace PNG, tải lên “logo-tampines.png” và lưu; phụ huynh của C1 tải lại ảnh.== | ==Ảnh tải về có logo mới; lịch sử có dòng: giá trị cũ Bật · PNG · logo.png, giá trị mới Bật · PNG · logo-tampines.png.== | FR-015; FR-019; BR-019; BR-004  |
| AC-034 | ==C1 bật Watermark ở cấp Centre; giá trị mặc định Tắt.== | HQ Admin chọn Restore to default ở dòng C1 và xác nhận; phụ huynh của C1 tải ảnh. | ==Dòng C1 vẫn trong danh sách, hiển thị Tắt, cấp Default; ảnh tải về không có watermark; Change log có dòng Update, Note “Restored to default”.== | FR-020; BR-022; BR-004; DATA-003  |
| AC-035 | ==C1 bật Watermark “logo.png”. Nhân viên C1 chia sẻ link tải về lúc 09:00 ngày 21/12/2026, thời hạn 7 Ngày.== | ==Người nhận mở link lúc 10:00 cùng ngày và chọn Tải xuống.== | ==Trang link hiển thị ảnh không có watermark; ảnh tải về có logo.png ở góc dưới bên phải.== | BR-019; BR-013; BR-014  |
| AC-036 | ==Như AC-035.== | ==HQ Admin đổi ảnh watermark của C1 thành “logo-tampines.png” lúc 11:00; người nhận tải lại ảnh từ link lúc 12:00.== | ==Ảnh tải về có logo-tampines.png.== | BR-019  |
| AC-037 | ==Singapore đặt cấp Country “logo-bba.png”; brand B1 đặt cấp Brand “logo-b1.png”; C1 thuộc B1 đặt cấp Centre “logo-c1.png”; C2 thuộc B1, không có cài đặt cấp Centre; C3 thuộc brand B2, cả B2 và C3 không có cài đặt. Cả ba centre thuộc Singapore, đang bật Cho phép tải ảnh.== | ==Phụ huynh của C1, C2, C3 tải ảnh.== | ==Ảnh của C1 có logo-c1.png (cấp Centre); ảnh của C2 có logo-b1.png (cấp Brand); ảnh của C3 có logo-bba.png (cấp Country).== | BR-023; BR-005; BR-019  |
| AC-038 | ==Như AC-037.== | ==HQ Admin chọn Remove ở dòng C1 và xác nhận; phụ huynh của C1 tải lại ảnh.== | ==C1 hiển thị Bật · PNG · logo-b1.png, cấp Brand: B1; ảnh tải về có logo-b1.png; Change log có dòng Update, Note “Follows the level above”.== | FR-020; BR-011; BR-023; BR-004  |
| AC-039 | ==Như AC-037.== | ==HQ Admin chọn cấp Country, chọn Singapore, tải lên “logo-new.png” và chọn See impact.== | ==See impact hiển thị 1 centre: C3, từ logo-bba.png sang logo-new.png; C1, C2 không nằm trong danh sách; chưa lưu.== | FR-015; BR-008; BR-023  |

## 6.4 BBA-180: US-004 - Cài đặt cho phép thích bài đăng

### User Story

Là HQ Admin, tôi muốn bật / tắt việc phụ huynh thích bài đăng cho cả country hoặc cho từng centre, để trao đổi với phụ huynh đúng thói quen của từng nơi.

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-021 | Xem danh sách cài đặt Cho phép thích bài đăng của các centre; tìm kiếm, lọc và xuất danh sách. |
| FR-022 | ==Đặt, đặt lại cài đặt Cho phép thích bài đăng ở cấp Country hoặc Centre; xem trước các centre bị ảnh hưởng (See impact).== |
| FR-023 | Xem chi tiết cài đặt Cho phép thích bài đăng của một centre. |
| FR-024 | Cập nhật giá trị mặc định của cài đặt Cho phép thích bài đăng. |
| FR-025 | ==Xem lịch sử thay đổi của cài đặt Cho phép thích bài đăng theo từng dòng (Change log).== |
| FR-026 | ==Khôi phục cài đặt Cho phép thích bài đăng của một hoặc nhiều centre về giá trị mặc định (Restore to default), hoặc bỏ cài đặt riêng của centre để centre theo cấp trên kế tiếp (Remove).== |

### Functional Flow - Main

1\. ==HQ Admin mở Settings › Communication › Cho phép thích bài đăng. Hệ thống hiển thị giá trị của từng centre và cấp áp dụng (Set at) (FR-021).==
2\. ==HQ Admin chọn Set value, chọn cấp áp dụng (Country hoặc Centre), chọn một hoặc nhiều đối tượng của cấp đó hoặc bật All. HQ Admin bật / tắt công tắc. Với cấp Country, HQ Admin có thể chọn See impact để xem trước các centre bị ảnh hưởng. HQ Admin chọn Save; hệ thống hiển thị bước xác nhận; HQ Admin chọn Confirm (FR-022, BR-001, BR-005, BR-008).==
3\. ==Hệ thống lưu giá trị cho các đối tượng đã chọn, ghi đè giá trị cũ nếu có. Centre chuyển từ Tắt sang Bật thì ngày bật là ngày lưu. Hệ thống ghi lịch sử (FR-022, BR-009, BR-004, BR-024).==
4\. ==HQ Admin chọn Change log ở một dòng. Hệ thống hiển thị các lần thay đổi của dòng đó, mới nhất trước (FR-025, BR-004).==

### Functional Flow - Alternative

1\. ==HQ Admin chọn cấp Country và một country. Hệ thống áp giá trị cho mọi centre của country đó, trừ centre có cài đặt cấp Centre (FR-022, BR-001, BR-005).==
2\. Phụ huynh mở bài đăng có ngày đăng từ ngày bật trở đi khi cài đặt của centre đang bật. Parents App hiển thị nút thích (BR-024).
3\. Phụ huynh mở bài đăng có ngày đăng trước ngày bật, hoặc cài đặt của centre đang tắt. Parents App không hiển thị nút thích (BR-024).
4\. ==HQ Admin chọn Restore to default ở một dòng, hoặc chọn nhiều dòng rồi chọn Restore to default. Hệ thống hiển thị hộp xác nhận gồm giá trị mặc định và các centre bị ảnh hưởng. HQ Admin xác nhận; các centre đã chọn dùng giá trị mặc định, dòng vẫn trong danh sách với cấp Default; hệ thống ghi Change log (FR-026, BR-025, BR-004).==
5\. ==HQ Admin chọn Cancel ở hộp xác nhận. Hệ thống đóng hộp xác nhận, không thay đổi cài đặt (FR-026).==
6\. HQ Admin tìm kiếm, lọc theo country, centre, cấp áp dụng hoặc chọn Export để xuất danh sách (FR-021, BR-006).
7\. HQ Admin chọn tên centre hoặc View ở một dòng. Hệ thống hiển thị chi tiết cài đặt của centre (FR-023).
8\. HQ Admin chọn Update ở dòng All other centres, chọn giá trị mới và chọn Save. Hệ thống hiển thị số centre bị ảnh hưởng; HQ Admin chọn Confirm. Hệ thống lưu giá trị mặc định và ghi lịch sử (FR-024, BR-007, BR-008).
9\. ==HQ Admin đặt lại một country hoặc centre đã có cài đặt. Hệ thống ghi đè giá trị cũ, không tạo thêm bản ghi, và ghi giá trị cũ, giá trị mới vào Change log (FR-022, BR-009, BR-004).==
10\. ==HQ Admin chọn Remove ở dòng có cài đặt cấp Centre. Hệ thống hiển thị hộp xác nhận; HQ Admin xác nhận. Hệ thống bỏ cài đặt riêng, centre theo cấp trên kế tiếp (Country hoặc Default); hệ thống ghi Change log (FR-026, BR-011, BR-004).==

### Functional Flow - Exceptions

1\. ==Chưa chọn cấp áp dụng, chưa chọn đối tượng và chưa bật All, hoặc người dùng không có quyền với đối tượng đã chọn. Hệ thống không lưu và báo lỗi (VAL-001).==
2\. ==Người dùng không có quyền Remove hoặc Restore to default cài đặt của centre đã chọn. Hệ thống không thay đổi và báo lỗi (VAL-002).==
3\. Cài đặt bị người khác thay đổi trong lúc đang sửa. Hệ thống không lưu và báo lỗi (BR-010).
4\. Cập nhật giá trị mặc định nhưng giá trị không đổi. Hệ thống không lưu và báo lỗi (VAL-003).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-024 | ==Khi bật, phụ huynh thích được bài đăng có ngày đăng từ ngày bật trở đi; bài đăng trước ngày bật không hiển thị nút thích. Khi tắt, mọi bài đăng không hiển thị nút thích. Bật lại sau khi tắt: ngày bật là ngày bật lại; các trường hợp khác tính ngày bật theo BR-002. Phạm vi áp dụng theo BR-001; lịch sử theo BR-004.== |
| BR-025 | ==Khi khôi phục về mặc định, hệ thống hỏi xác nhận trước, hiển thị giá trị mặc định và các centre bị ảnh hưởng. Sau khi khôi phục, centre dùng giá trị mặc định hiện tại (ban đầu: không cho thích bài đăng), bỏ qua cài đặt cấp Country đang có; dòng của centre vẫn trong danh sách với cấp áp dụng Default. Khi country chứa centre được đặt lại sau đó, centre theo giá trị mới của cấp đó. Change log ghi lại lần khôi phục này.== |
| BR-026 | ==Cho phép thích bài đăng đặt ở cấp Country hoặc Centre. Thứ tự ưu tiên, đặt lại, Remove, See impact và Change log theo BR-005, BR-009, BR-011, BR-008 và BR-004.== |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-180: UI-US-004-01 - Settings › Communication › Cho phép thích bài đăng |  |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| ==Set value== | ==Nút trên danh sách== | — | — | FR-022; BR-001; BR-012 | ==Mở form đặt giá trị: Cấp áp dụng, All, Đối tượng áp dụng và giá trị của cài đặt.== |
| ==Cấp áp dụng== | Chọn | Có | Trống | VAL-001; BR-001 | ==Country hoặc Centre. Đổi cấp thì danh sách Đối tượng áp dụng đổi theo.== |
| All | Công tắc | — | Tắt | BR-001 | ==Bật thì áp cho mọi đối tượng của cấp đã chọn trong phạm vi người dùng; không chọn được Đối tượng áp dụng.== |
| ==Đối tượng áp dụng== | Chọn nhiều, có tìm kiếm và Select all | Có khi chưa bật All | Trống | VAL-001; BR-001; BR-009 | ==Danh sách country, centre theo cấp đã chọn, trong phạm vi người dùng. Đối tượng đã có cài đặt vẫn chọn được; lưu thì ghi đè.== |
| ==See impact== | ==Nút trong form Set value== | — | ==Hiện khi cấp áp dụng là Country== | BR-008 | ==Hiển thị số centre và danh sách centre sẽ đổi giá trị: Centre, From, To. Chưa lưu.== |
| Cho phép thích bài đăng | Công tắc | — | Bật | BR-024 | Bật thì áp cho bài đăng từ ngày bật; tắt thì áp cho mọi bài đăng. |
| ==Change log== | ==Nút trên từng dòng, gồm dòng All other centres== | — | — | FR-025; BR-004 | ==Mở danh sách các lần thay đổi của dòng, mới nhất trước: When, Activity, From, To, Note, By.== |
| Restore to default | Mục trong menu của dòng; nút khi chọn nhiều dòng | — | ==Hiện khi cấp áp dụng khác Default== | FR-026; BR-025; VAL-002 | Mở hộp xác nhận gồm giá trị mặc định, số centre bị ảnh hưởng và danh sách centre, với nút Cancel, Restore to default.  |
| ==Remove== | ==Nút trên dòng + hộp xác nhận== | — | ==Chỉ hiện khi cấp áp dụng là Centre== | FR-026; BR-011; VAL-002 | ==Bỏ cài đặt riêng; centre theo cấp trên kế tiếp. Nút Cancel, Remove.== |
| Tìm kiếm, bộ lọc Country / Centre / Level, Export | Ô tìm kiếm; chọn; nút | — | All countries; All centres; All levels | BR-006 | Lọc danh sách; Export tải danh sách đang hiển thị. |
| All other centres | Dòng mặc định, nút Update | — | Giá trị mặc định | BR-007; VAL-003 | Update mở hộp cập nhật giá trị mặc định. |
| View | Tên centre; mục trong menu của dòng | — | — | BR-006 | Mở chi tiết: Country, Centre, giá trị, cấp áp dụng, người đặt, thời điểm cập nhật. |
| Bước xác nhận | Hộp xác nhận | — | — | BR-008 | Nút Back, Confirm. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-004 | ==Lưu cài đặt Cho phép thích bài đăng theo cấp áp dụng và đối tượng (country, centre): giá trị, người đổi, thời điểm. Lưu ngày bật theo từng centre (BR-024). Lưu lượt thích: bài đăng, phụ huynh, thời điểm. Lưu trạng thái đã Restore to default của centre (BR-025). Khi Remove, bỏ bản ghi cấp Centre (BR-011). Ghi lịch sử theo BR-004. Lưu giá trị mặc định: giá trị, người đổi, thời điểm; ghi lịch sử theo BR-007.== |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-040 | ==Country Singapore có centre C1, C2, C3; không centre nào có cài đặt cấp Centre.== | ==HQ Admin chọn cấp Country, chọn Singapore, bật Cho phép thích bài đăng và lưu.== | ==C1, C2, C3 hiển thị Bật, cấp Country: Singapore; lịch sử có dòng thay đổi của từng centre.== | FR-021; FR-022; FR-025; BR-001; BR-004; DATA-004  |
| AC-041 | C1 bật ngày 21/12/2026. C1 có bài đăng ngày 20/12 và 22/12. | Phụ huynh của C1 mở hai bài đăng ngày 22/12. | Bài 22/12 có nút thích; bài 20/12 không có. | FR-022; BR-024 |
| AC-042 | Như AC-041; ngày 25/12/2026 C1 tắt. | Phụ huynh của C1 mở bài 22/12 ngày 26/12. | Bài 22/12 không có nút thích. | BR-024 |
| AC-043 | ==C1 có Cho phép thích bài đăng = Bật ở cấp Centre; giá trị mặc định Tắt.== | HQ Admin chọn Restore to default ở dòng C1 và xác nhận. | ==Dòng C1 vẫn trong danh sách, hiển thị Tắt, cấp Default; mọi bài đăng của C1 không có nút thích; Change log có dòng Update, Note “Restored to default”.== | FR-026; BR-025; BR-004; DATA-004  |

## 6.5 BBA-180: US-005 - Nhận thông báo (Push notifications)

### User Story

==Là phụ huynh, tôi muốn nhận thông báo qua App, qua Email hoặc cả hai, để nhận thông báo theo cách thuận tiện cho mình.==

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-027 | ==Bật / tắt nhận thông báo qua App.== |
| FR-028 | ==Bật / tắt nhận thông báo qua Email.== |
| FR-029 | Xem số thông báo chưa đọc. |

### Functional Flow - Main

1\. ==Phụ huynh mở Cài đặt trên Parents App, bật / tắt App (FR-027, BR-027).==
2\. ==Phụ huynh bật / tắt Email; bật Email thì kiểm tra hoặc sửa email. Hệ thống lưu ngay mỗi thay đổi và báo “Đã lưu cài đặt.” (FR-028, BR-029, BR-030).==
3\. ==Có thông báo mới khi App tắt. Hệ thống không hiển thị thông báo trên màn hình điện thoại; thông báo có trong danh sách thông báo của Parents App (BR-027).==
4\. Phụ huynh mở Parents App. Hệ thống hiển thị số thông báo đã nhận chưa đọc (FR-029, BR-027).

### Functional Flow - Alternative

1\. ==Phụ huynh tắt cả App và Email khi Nhận thông báo trong khoảng thời gian đang bật. Hệ thống tắt Nhận thông báo trong khoảng thời gian theo và giữ các khung giờ đã lưu (BR-028).==
2\. ==Phụ huynh bật lại App hoặc Email. Nhận thông báo trong khoảng thời gian vẫn tắt; phụ huynh tự bật khi cần (BR-028, BR-035).==
3\. ==Phụ huynh bật Email. Thông báo mới được gửi tới email phụ huynh đã nhập (FR-028, BR-029).==
4\. ==Phụ huynh bật cả App và Email. Thông báo mới hiển thị trên màn hình điện thoại và được gửi tới email (FR-027, FR-028, BR-027, BR-029).==

### Functional Flow - Exceptions

1\. ==Phụ huynh bật Email nhưng để trống email hoặc email sai định dạng. Hệ thống không lưu và báo lỗi (VAL-006).==

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-027 | ==“App” mặc định Bật. App bật: thông báo hiển thị trên màn hình điện thoại. App tắt: thông báo không hiển thị trên màn hình điện thoại. Dù App và Email bật hay tắt, thông báo vẫn có trong danh sách thông báo của Parents App và được tính vào số thông báo chưa đọc.== |
| BR-028 | ==Khi phụ huynh tắt cả “App” và “Email”, “Nhận thông báo trong khoảng thời gian” tắt theo và không chỉnh được; hệ thống giữ các khung giờ đã lưu. Khi phụ huynh bật lại App hoặc Email, “Nhận thông báo trong khoảng thời gian” vẫn Tắt, không tự bật; phụ huynh bật lại thì dùng các khung giờ đã lưu.== |
| BR-029 | ==“Email” mặc định Tắt. Phụ huynh bật / tắt App và Email riêng; bật được một hoặc cả hai. Email bật: thông báo được gửi tới email phụ huynh nhập; email bắt buộc nhập, mặc định email lấy từ contact của phụ huynh. Email phải đúng định dạng: có ký tự @ và tên miền (ví dụ name@example.com). Chưa có email hợp lệ thì hệ thống không gửi email.== |
| BR-030 | ==Mỗi thay đổi trên màn hình cài đặt được lưu ngay khi phụ huynh đổi, không có nút lưu. Sau khi lưu, hệ thống báo “Đã lưu cài đặt.” Giá trị không hợp lệ không được lưu.== |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-006 | ==Email bật nhưng email trống hoặc sai định dạng.== | ==Không lưu. Email trống: hiển thị “Nhập email để nhận thông báo qua email.” dưới trường Địa chỉ email. Email sai định dạng: hiển thị “Nhập email hợp lệ.”== |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-180: UI-US-005-01 - Parents App › Cài đặt |  |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| App | Công tắc | — | Bật | BR-027; BR-028 | ==Tắt cả App và Email thì Nhận thông báo trong khoảng thời gian tắt theo và không chỉnh được.== |
| Email | Công tắc | — | Tắt | BR-028; BR-029 | ==Bật thì hiển thị trường Địa chỉ email.== |
| ==Địa chỉ email== | Ô nhập email | ==Có khi bật Email== | ==Email trong contact của phụ huynh== | VAL-006; BR-029 | ==Lưu khi rời khỏi ô và email hợp lệ.== |
| Số thông báo chưa đọc | Nhãn số | — | — | FR-029; BR-027 | Hiển thị khi phụ huynh mở Parents App. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-005 | ==Lưu cài đặt nhận thông báo theo phụ huynh: App bật / tắt, Email bật / tắt, email, thời điểm đổi.== |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-044 | ==Phụ huynh tắt App và Email; Parents App có 2 thông báo chưa đọc.== | Centre gửi announcement; phụ huynh mở Parents App. | Announcement không hiển thị trên màn hình điện thoại; announcement có trong danh sách thông báo; số thông báo chưa đọc là 3. | FR-027; FR-029; BR-027; DATA-005  |
| AC-045 | ==Nhận thông báo trong khoảng thời gian đang bật, khung giờ 06:00–09:00; App bật, Email tắt.== | ==Phụ huynh tắt App, rồi bật lại App.== | ==Khi tắt: Nhận thông báo trong khoảng thời gian tắt và không chỉnh được. Khi bật lại App: Nhận thông báo trong khoảng thời gian vẫn Tắt; phụ huynh bật lên thì khung giờ 06:00–09:00 vẫn còn.== | BR-028; BR-035  |
| AC-046 | ==App bật, Email tắt.== | ==Phụ huynh bật Email, nhập email; centre gửi announcement.== | ==Announcement hiển thị trên màn hình điện thoại và được gửi tới email đã nhập.== | FR-027; FR-028; BR-029; DATA-005  |
| AC-047 | ==Phụ huynh bật Email.== | ==Để trống email.== | ==Không lưu; hiển thị “Nhập email để nhận thông báo qua email.” dưới trường Địa chỉ email.== | VAL-006  |
| AC-048 | ==Phụ huynh bật Email.== | ==Nhập “name@example” rồi rời khỏi ô.== | ==Không lưu; hiển thị “Nhập email hợp lệ.” dưới trường Địa chỉ email.== | VAL-006; BR-029  |

## 6.6 BBA-180: US-006 - ==Chọn loại thông báo==

### User Story

==Là phụ huynh, tôi muốn bật / tắt từng loại thông báo, để chỉ nhận thông báo của những loại mình quan tâm.==

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-030 | ==Bật / tắt từng loại thông báo.== |

### Functional Flow - Main

1\. ==Phụ huynh mở Cài đặt trên Parents App. Hệ thống hiển thị các loại thông báo và trạng thái bật / tắt của từng loại (FR-030, BR-031).==
2\. ==Phụ huynh bật / tắt một loại. Hệ thống lưu ngay và báo “Đã lưu cài đặt.” (FR-030, BR-030).==
3\. ==Có thông báo mới thuộc loại đang tắt. Hệ thống không hiển thị thông báo trên màn hình điện thoại và không gửi email; thông báo có trong danh sách thông báo của Parents App (BR-032).==

### Functional Flow - Alternative

1\. ==Có thông báo mới thuộc loại đang bật. Hệ thống hiển thị và gửi thông báo theo cài đặt App, Email và Nhận thông báo trong khoảng thời gian (BR-033).==

### Functional Flow - Exceptions

1\. ==App và Email đều tắt. Các công tắc loại thông báo không chỉnh được; hệ thống giữ trạng thái đã lưu của từng loại (BR-034).==

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-031 | ==Có sáu loại thông báo: Routines, Fees, Messages, Announcements, Surveys & Consents, Approvals. Mỗi loại mặc định Bật.== |
| BR-032 | ==Khi phụ huynh tắt một loại, thông báo của loại đó không hiển thị trên màn hình điện thoại và không được gửi qua email; thông báo vẫn có trong danh sách thông báo của Parents App và được tính vào số thông báo chưa đọc.== |
| BR-033 | ==Thông báo thuộc loại đang bật được hiển thị và gửi theo cài đặt App, Email và Nhận thông báo trong khoảng thời gian.== |
| BR-034 | ==Công tắc loại thông báo chỉ chỉnh được khi App hoặc Email bật. Khi App và Email đều tắt, hệ thống giữ trạng thái đã lưu của từng loại; bật lại App hoặc Email thì từng loại giữ đúng trạng thái trước đó.== |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-180: UI-US-005-01 - Parents App › Cài đặt |  |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| ==Loại thông báo== | ==Nhóm công tắc, mỗi loại một công tắc: Routines, Fees, Messages, Announcements, Surveys & Consents, Approvals== | — | Bật | BR-031; BR-034 | ==Không chỉnh được khi App và Email đều tắt.== |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-006 | ==Lưu trạng thái bật / tắt của từng loại thông báo theo phụ huynh, thời điểm đổi.== |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-049 | ==Phụ huynh chưa đổi loại thông báo nào.== | ==Phụ huynh mở Cài đặt trên Parents App.== | ==Hiển thị sáu loại Routines, Fees, Messages, Announcements, Surveys & Consents, Approvals; tất cả Bật.== | FR-030; BR-031  |
| AC-050 | ==App bật, Email bật; Fees tắt, Messages bật; Parents App có 0 thông báo chưa đọc.== | ==Centre phát hành một invoice và gửi một message cho phụ huynh.== | ==Thông báo invoice không hiển thị trên màn hình điện thoại, không gửi email, có trong danh sách thông báo; thông báo message hiển thị trên màn hình điện thoại và được gửi tới email; số thông báo chưa đọc là 2.== | FR-030; BR-032; BR-033  |
| AC-051 | ==Messages bật; Nhận thông báo trong khoảng thời gian bật với khung giờ 21:00–07:00.== | ==Centre gửi message lúc 22:00.== | Thông báo không hiển thị trên màn hình điện thoại, có trong danh sách thông báo. | BR-033; BR-037  |
| AC-052 | ==App bật, Email tắt; Fees tắt, các loại khác bật.== | ==Phụ huynh tắt App, rồi bật lại App.== | ==Khi tắt: các công tắc loại thông báo không chỉnh được. Khi bật lại: Fees Tắt, các loại khác Bật.== | BR-034  |
| AC-053 | ==Routines đang bật.== | ==Phụ huynh tắt Routines.== | ==Hiển thị “Đã lưu cài đặt.”; Routines hiển thị Tắt.== | FR-030; BR-030; DATA-006  |

## 6.7 BBA-180: US-007 - Nhận thông báo trong khoảng thời gian

### User Story

Là phụ huynh, tôi muốn chọn các khung giờ thông báo không hiển thị trên màn hình điện thoại, để không bị làm phiền vào lúc đó.

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-031 | Bật / tắt Nhận thông báo trong khoảng thời gian. |
| FR-032 | Thêm, xóa khung giờ không hiển thị thông báo. |

### Functional Flow - Main

1\. Phụ huynh bật Nhận thông báo trong khoảng thời gian (FR-031, BR-035).
2\. ==Phụ huynh nhập giờ bắt đầu, giờ kết thúc của khung giờ. Hệ thống lưu ngay (FR-032, BR-036, BR-030).==
3\. ==Có thông báo phát sinh trong một khung giờ đã lưu. Hệ thống không hiển thị thông báo trên màn hình điện thoại và không gửi email; thông báo có trong danh sách thông báo của Parents App (BR-037).==

### Functional Flow - Alternative

1\. ==Phụ huynh chọn thêm khung giờ, nhập giờ bắt đầu, giờ kết thúc của khung giờ mới (FR-032, BR-036).==
2\. ==Phụ huynh xóa một khung giờ. Khung giờ đó không còn áp dụng; không xóa được khi chỉ còn một khung giờ (FR-032, BR-036).==
3\. ==App và Email đều tắt. Nhận thông báo trong khoảng thời gian tắt và không chỉnh được (FR-031, BR-028, BR-035).==

### Functional Flow - Exceptions

1\. ==Một khung giờ thiếu giờ bắt đầu, giờ kết thúc, giờ bắt đầu bằng giờ kết thúc, hoặc các khung giờ chồng nhau. Hệ thống không lưu và báo lỗi (VAL-007).==

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-035 | ==Nhận thông báo trong khoảng thời gian mặc định Tắt; chỉ chỉnh được khi App hoặc Email bật. Bật App hoặc Email không tự bật Nhận thông báo trong khoảng thời gian.== |
| BR-036 | ==Phụ huynh tự nhập giờ bắt đầu, giờ kết thúc của từng khung giờ; không có khung giờ mặc định. Giờ bắt đầu sau giờ kết thúc được hiểu là kéo qua ngày hôm sau (ví dụ 21:00–07:00); khung giờ đó hiển thị ghi chú “Kết thúc vào ngày hôm sau”. Các khung giờ không được chồng nhau. Luôn có ít nhất một khung giờ: khi chỉ còn một khung giờ thì không xóa được.== |
| BR-037 | ==Khi bật, thông báo phát sinh trong một khung giờ đã lưu không hiển thị trên màn hình điện thoại và không được gửi qua email; thông báo vẫn có trong danh sách thông báo của Parents App và được tính vào số thông báo chưa đọc. Ngoài các khung giờ đã lưu, thông báo hiển thị và gửi theo cài đặt App, Email.== |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-007 | ==Nhận thông báo trong khoảng thời gian bật nhưng một khung giờ thiếu giờ bắt đầu, giờ kết thúc; giờ bắt đầu bằng giờ kết thúc; hoặc các khung giờ chồng nhau.== | ==Không lưu. Hiển thị dưới danh sách khung giờ: “Nhập giờ bắt đầu và giờ kết thúc.”; “Giờ bắt đầu và giờ kết thúc phải khác nhau.”; “Các khung giờ bị chồng nhau. Sửa hoặc xóa một khung giờ.”== |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-180: UI-US-005-01 - Parents App › Cài đặt |  |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Nhận thông báo trong khoảng thời gian | Công tắc | — | Tắt | BR-028; BR-035 | ==Không chỉnh được khi App và Email đều tắt. Bật App hoặc Email không tự bật công tắc này.== |
| Khung giờ | Danh sách | Có khi bật | Một khung giờ trống | BR-036 | ==Mỗi dòng có Giờ bắt đầu, Giờ kết thúc và nút xóa khung giờ; ẩn nút xóa khi chỉ còn một khung giờ. Khung giờ kéo qua ngày hôm sau hiển thị “Kết thúc vào ngày hôm sau”.== |
| Giờ bắt đầu / Giờ kết thúc | Chọn giờ | Có khi bật | Trống | VAL-007; BR-036 | — |
| Thêm khung giờ | Nút | — | — | FR-032 | Thêm một dòng khung giờ mới. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-007 | ==Lưu Nhận thông báo trong khoảng thời gian theo phụ huynh: bật / tắt, các khung giờ (giờ bắt đầu, giờ kết thúc), thời điểm đổi. Giữ các khung giờ đã lưu khi App và Email đều tắt (BR-028).== |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-054 | ==App đang bật.== | ==Phụ huynh bật Nhận thông báo trong khoảng thời gian, nhập khung giờ 12:00–13:30, chọn Thêm khung giờ, nhập 21:00–07:00.== | Hai khung giờ 12:00–13:30 và 21:00–07:00 được lưu; không có khung giờ Sáng, Trưa, Chiều. | FR-032; BR-036  |
| AC-055 | Phụ huynh thêm khung giờ 06:00–09:00 và lưu. | Có thông báo lúc 07:30 và lúc 09:30. | Thông báo 07:30 không hiển thị trên màn hình điện thoại, có trong danh sách thông báo; thông báo 09:30 hiển thị trên màn hình điện thoại. | FR-031; FR-032; BR-037; DATA-007 |
| AC-056 | Phụ huynh thêm khung giờ 21:00–07:00 và lưu. | Có thông báo lúc 22:30. | Thông báo không hiển thị trên màn hình điện thoại, có trong danh sách thông báo. | BR-036; BR-037 |
| AC-057 | Phụ huynh thêm khung giờ. | ==Nhập giờ bắt đầu 21:00, giờ kết thúc 21:00.== | ==Không lưu; hiển thị “Giờ bắt đầu và giờ kết thúc phải khác nhau.”== | VAL-007  |
| AC-058 | ==Phụ huynh có khung giờ 12:00–14:00.== | ==Thêm khung giờ 13:00–15:00.== | ==Không lưu; hiển thị “Các khung giờ bị chồng nhau. Sửa hoặc xóa một khung giờ.”== | VAL-007; BR-036  |
| AC-059 | ==Phụ huynh có một khung giờ 21:00–07:00; Email bật.== | ==Mở danh sách khung giờ; có thông báo lúc 22:30.== | ==Khung giờ hiển thị “Kết thúc vào ngày hôm sau”, không có nút xóa; không gửi email thông báo lúc 22:30.== | BR-036; BR-037  |

# 7. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRS này |
|---|---|
| Bài đăng | Class update, ảnh Gallery hoặc announcement gửi phụ huynh trên Parents App. |
| Ngày bật | ==Ngày cài đặt Cho phép tải ảnh hoặc Cho phép thích bài đăng của centre chuyển từ Tắt sang Bật gần nhất (BR-002).== |
| ==Cấp áp dụng (Set at)== | ==Cấp của cài đặt đang áp cho centre: Centre, Brand (chỉ Watermark), Country hoặc Default.== |
| ==Remove== | ==Bỏ cài đặt cấp Centre; centre theo cấp trên kế tiếp đang có (BR-011).== |
| Restore to default | ==Đưa centre về giá trị mặc định, bỏ qua cài đặt cấp Country và Brand đang có, tới khi cấp đó được đặt lại.== |
| ==See impact== | ==Danh sách centre sẽ đổi giá trị nếu lưu cài đặt; chỉ xem trước, không lưu (BR-008).== |
| ==Change log== | ==Lịch sử thay đổi của từng dòng trong danh sách cài đặt (BR-004).== |
| Link chia sẻ | Link nhà trường gửi tới phụ huynh hoặc giáo viên: link tải về, link bài đăng hoặc link khác. |
| Thời điểm chia sẻ | Thời điểm hệ thống tạo link để nhà trường gửi tới phụ huynh hoặc giáo viên; thời hạn hiệu lực link tính từ thời điểm này. |
| Nhận thông báo trong khoảng thời gian | Các khung giờ phụ huynh tự chọn để thông báo không hiển thị trên màn hình điện thoại; thông báo vẫn có trong Parents App. |
| ==Loại thông báo== | ==Nhóm thông báo theo nội dung: Routines, Fees, Messages, Announcements, Surveys & Consents, Approvals. Phụ huynh bật / tắt từng loại.== |
| Watermark | ==Ảnh PNG (thường là logo) thêm vào bản ảnh tải về từ bài đăng hoặc từ link tải về; ảnh trong bài đăng và trên trang link không thay đổi.== |

# 8. Phụ lục

## 8.1 Danh mục cài đặt

| Cài đặt | Nơi cài đặt | Kiểu | Mặc định |
|---|---|---|---|
| Cho phép tải ảnh | Web, theo country / centre | Công tắc | Không cho phép |
| Thời hạn hiệu lực link | Web, theo country / centre | Ô nhập số + đơn vị Giờ / Ngày | 7 Ngày |
| Watermark | ==Web, theo country / brand / centre== | ==Công tắc + ảnh watermark (PNG)== | Tắt  |
| Cho phép thích bài đăng | Web, theo country / centre | Công tắc | Không cho phép |
| Nhận thông báo | Parents App, theo phụ huynh | ==Công tắc App + công tắc Email + email== | ==App Bật, Email Tắt== |
| ==Loại thông báo== | Parents App, theo phụ huynh | ==Sáu công tắc, mỗi loại một công tắc== | Bật  |
| Nhận thông báo trong khoảng thời gian | Parents App, theo phụ huynh | Công tắc + danh sách khung giờ (giờ bắt đầu / kết thúc) | Tắt |
