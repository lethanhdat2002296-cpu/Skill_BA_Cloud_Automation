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

==Mỗi country và centre của BBA có cách chia sẻ nội dung với phụ huynh khác nhau. BBA-180 cho HQ Admin cấu hình trên web ba cài đặt riêng: cho phép tải ảnh, cho phép thích bài đăng và thời hạn hiệu lực của link. Mỗi cài đặt đặt cho cả country hoặc cho từng centre; trong một country, hai cách đặt không dùng cùng lúc cho một cài đặt. Cài đặt tải ảnh và thích bài đăng áp cho bài đăng từ ngày bật; khi tắt, chức năng không dùng được trên mọi bài đăng. Cài đặt của centre được xóa khi không cần; centre bị xóa cài đặt dùng giá trị mặc định của hệ thống. Mọi thay đổi và thao tác xóa được ghi lịch sử.==

Trên Parents App, phụ huynh tự cài đặt cho tài khoản của mình: cho phép sử dụng hình ảnh của trẻ, nhận thông báo và nhận thông báo trong khoảng thời gian.

# 3. Phạm vi

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Web: ba cài đặt riêng, đặt cho cả country hoặc từng centre: cho phép tải ảnh, cho phép thích bài đăng (áp cho bài đăng từ ngày bật), thời hạn hiệu lực của link theo giờ hoặc ngày; xóa cài đặt của một hoặc nhiều centre; lịch sử thay đổi. Parents App: phụ huynh bật / tắt cho phép sử dụng hình ảnh của trẻ, nhận thông báo, nhận thông báo trong khoảng thời gian (Sáng, Trưa, Chiều, Tùy chọn). | Người được đăng bài và duyệt bài trước khi đăng. Watermark ảnh. Giới hạn video và tệp đính kèm. Danh mục announcement, inquiry. Giờ hoạt động, trả lời tự động ngoài giờ. Cảnh báo School Admin. Đăng class update, Gallery, announcement, message. Phân quyền vai trò (Roles & permissions). Màn cài đặt trên Centre Director App. Cài đặt web ở cấp khác country và centre. |

# 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| HQ Admin | Mọi country, centre. | Xem, chỉnh và xóa mọi cài đặt trao đổi trên web; xem lịch sử thay đổi. |
| Centre Director | Centre của mình. | Xem cài đặt của centre; chỉnh, xóa cài đặt cấp centre được cấp quyền. |
| Parent (Parents App) | Tài khoản của mình. | Tải ảnh, thích bài đăng theo cài đặt của centre; mở link được chia sẻ trong thời hạn hiệu lực; bật / tắt cài đặt cá nhân trên Parents App. |
| Teacher | Lớp của mình. | Không in, không sử dụng ảnh cá nhân của trẻ khi phụ huynh tắt cho phép sử dụng hình ảnh; mở link được chia sẻ trong thời hạn hiệu lực. |
| Hệ thống | Mọi centre. | Áp cài đặt cho từng bài đăng và từng link theo centre, áp cài đặt của phụ huynh cho Parents App, ghi lịch sử. |

# 5. Tổng quan và phân rã tính năng

| Module | Tính năng | Mô tả | User Story |
|---|---|---|---|
| **Communication settings** | Cho phép tải ảnh | Bật / tắt tải ảnh cho cả country hoặc từng centre; áp cho bài đăng từ ngày bật; xóa cài đặt của centre; lịch sử thay đổi. | US-001 · BBA-180 |
| **Communication settings** | Cho phép thích bài đăng | Bật / tắt thích bài đăng cho cả country hoặc từng centre; áp cho bài đăng từ ngày bật; xóa cài đặt của centre; lịch sử thay đổi. | US-002 · BBA-180 |
| **Communication settings** | Thời hạn hiệu lực link | Thời hạn theo giờ hoặc ngày cho mọi link nhà trường chia sẻ, đặt cho cả country hoặc từng centre; xóa cài đặt của centre; lịch sử thay đổi. | US-003 · BBA-180 |
| **Parents App** | Cho phép sử dụng hình ảnh của trẻ | Phụ huynh bật / tắt việc nhà trường sử dụng ảnh cá nhân của từng trẻ. | US-004 · BBA-180 |
| **Parents App** | Nhận thông báo | Phụ huynh bật / tắt hiển thị thông báo trên màn hình điện thoại. | US-005 · BBA-180 |
| **Parents App** | Nhận thông báo trong khoảng thời gian | Phụ huynh chọn khoảng thời gian không hiển thị thông báo trên màn hình điện thoại: Sáng, Trưa, Chiều, Tùy chọn. | US-006 · BBA-180 |

# 6. Yêu cầu chức năng theo User Story

## 6.1 BBA-180: US-001 - Cài đặt cho phép tải ảnh

### User Story

Là HQ Admin, tôi muốn bật / tắt việc phụ huynh tải ảnh của bài đăng cho cả country hoặc cho từng centre, để ảnh được tải về đúng quy định của từng nơi.

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
|  FR-001 | ==Hệ thống phải hiển thị danh sách cài đặt Cho phép tải ảnh theo country và centre gồm giá trị hiện tại, ngày bật, người đổi gần nhất và thời điểm.== |
| FR-002 | Hệ thống phải cho bật / tắt Cho phép tải ảnh cho cả country hoặc cho từng centre của country. |
| FR-003 | Hệ thống phải hiển thị lịch sử thay đổi của cài đặt Cho phép tải ảnh. |
| FR-004 | Hệ thống phải cho xóa cài đặt của một hoặc nhiều centre. |

### Functional Flow - Main

1\. ==HQ Admin mở Settings › Communication › Cho phép tải ảnh. Hệ thống hiển thị các dòng cài đặt theo country và centre (FR-001).==
2\. HQ Admin chọn country; chọn thêm centre khi cấu hình riêng cho centre. HQ Admin bật / tắt công tắc và lưu (FR-002, BR-001).
3\. ==Hệ thống kiểm tra phạm vi không trùng với dòng đã có, lưu dòng cài đặt theo phạm vi đã chọn; với giá trị Bật, ghi ngày bật là ngày lưu. Hệ thống ghi lịch sử (FR-002, BR-001, BR-002, BR-003, BR-005).==
4\. HQ Admin mở lịch sử. Hệ thống hiển thị các lần thay đổi, mới nhất trước (FR-003, BR-005).

### Functional Flow - Alternative

1\. ==HQ Admin chỉ chọn country, không chọn centre. Hệ thống lưu một dòng Tất cả centre, áp giá trị cho mọi centre của country đó (FR-002, BR-001).==
2\. Phụ huynh mở bài đăng có ngày đăng từ ngày bật trở đi khi cài đặt của centre đang bật. Parents App hiển thị chức năng tải ảnh (BR-003).
3\. Phụ huynh mở bài đăng có ngày đăng trước ngày bật, hoặc cài đặt của centre đang tắt. Parents App không hiển thị chức năng tải ảnh (BR-003).
4\. HQ Admin chọn xóa ở một dòng, hoặc chọn nhiều dòng rồi chọn Xóa. Hệ thống hiển thị hộp xác nhận. HQ Admin xác nhận; hệ thống xóa cài đặt của các centre đã chọn, đưa centre về giá trị mặc định và ghi lịch sử (FR-004, BR-004, BR-005).
5\. HQ Admin chọn Huỷ ở hộp xác nhận. Hệ thống đóng hộp xác nhận, không xóa (FR-004).

### Functional Flow - Exceptions

1\. Chưa chọn country, hoặc người dùng không có quyền với country, centre đã chọn. Hệ thống không lưu và báo lỗi (VAL-001).
2\. Người dùng không có quyền xóa cài đặt của centre đã chọn. Hệ thống không xóa và báo lỗi (VAL-002).
3\. ==Phạm vi đã chọn trùng với dòng cài đặt đã có của country theo BR-002. Hệ thống không lưu và báo lỗi (VAL-003, VAL-004).==

### Business Rules

| BR ID | Quy tắc |
|---|---|
|  BR-001 | ==Cài đặt web chỉ đặt ở cấp country hoặc centre. Lưu khi chỉ chọn country: hệ thống lưu một dòng Tất cả centre của country, giá trị áp cho mọi centre của country đó. Lưu khi chọn centre: hệ thống lưu một dòng cho mỗi centre đã chọn, giá trị chỉ áp cho centre đó. Centre không thuộc dòng nào do người dùng đặt dùng giá trị mặc định (Phụ lục 8.1), người đặt là System.== |
|  BR-002 | ==Trong một country, mỗi cài đặt đặt theo một trong hai cách: một dòng Tất cả centre, hoặc dòng riêng của từng centre; một centre không có hai dòng của cùng một cài đặt. Lưu cho phạm vi đã có dòng: hệ thống cập nhật dòng đó, không tạo dòng mới. Hệ thống không lưu khi: - Country đã có dòng Tất cả centre và người dùng chọn centre của country đó (VAL-003); - Country đã có dòng riêng của centre và người dùng chỉ chọn country (VAL-004). Dòng có người đặt là System không tính. Mỗi cài đặt kiểm tra riêng. Đổi cách đặt của country: xóa các dòng đang có (BR-004) rồi lưu theo cách mới. Ví dụ: Malaysia có dòng Tất cả centre cho Cho phép tải ảnh; không lưu được dòng riêng của centre M1 thuộc Malaysia cho Cho phép tải ảnh; vẫn lưu được dòng riêng của M1 cho Cho phép thích bài đăng.== |
| BR-003 | Khi bật, phụ huynh tải được ảnh của bài đăng có ngày đăng từ ngày bật trở đi; bài đăng trước ngày bật không tải được. Khi tắt, phụ huynh không tải được ảnh của mọi bài đăng. |
|  BR-004 | ==Chỉ xóa được dòng do người dùng đặt: dòng Tất cả centre hoặc dòng của centre; dòng có người đặt là System không có chức năng Xóa. Xóa một hoặc nhiều dòng cần xác nhận. Sau khi xóa, các centre của dòng đã xóa dùng giá trị mặc định của hệ thống (Phụ lục 8.1) và hiển thị người đặt là System: Cho phép tải ảnh và Cho phép thích bài đăng là Bật, áp cho mọi bài đăng; Thời hạn hiệu lực link là 7 Ngày. Thao tác xóa được ghi lịch sử theo BR-005 với giá trị mới là giá trị mặc định.== |
| BR-005 | Mỗi lần đổi cài đặt web được ghi lịch sử gồm cài đặt, country / centre, giá trị cũ, giá trị mới, người đổi và thời điểm. Lịch sử chỉ xem, không sửa, không xóa. |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | Chưa chọn country; người dùng không có quyền với country, centre đã chọn. | Không lưu. Hiển thị lỗi dưới trường Country / Centre. |
|  VAL-002 | ==Xóa cài đặt của centre mà người dùng không có quyền.== | Không xóa. Hiển thị “Bạn không có quyền xóa cài đặt của centre này.”  |
|  VAL-003 | ==Chọn centre khi country đã có dòng Tất cả centre của cài đặt này.== | ==Không lưu. Hiển thị dưới trường Centre: “{Country} đã có cài đặt cho tất cả centre. Xóa dòng Tất cả centre trước khi đặt riêng cho centre.”== |
|  VAL-004 | ==Chỉ chọn country khi country đã có dòng riêng của centre cho cài đặt này.== | ==Không lưu. Hiển thị dưới trường Centre: “{Country} đã có cài đặt riêng của centre. Xóa các dòng của centre trước khi đặt cho tất cả centre.”== |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-180: UI-US-001-01 - Settings › Communication › Cho phép tải ảnh |  |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Country | Chọn | Có | — | VAL-001; BR-001 | Chỉ country trong phạm vi người dùng. |
|  Centre | Chọn nhiều | Không | Trống | ==VAL-001; VAL-003; VAL-004; BR-001; BR-002== | ==Centre của country đã chọn. Để trống thì lưu một dòng Tất cả centre, áp cho mọi centre của country.== |
| Cho phép tải ảnh | Công tắc | — | Bật | BR-003 | Bật thì áp cho bài đăng từ ngày bật; tắt thì áp cho mọi bài đăng. |
| Lịch sử | Nút | — | — | FR-003; BR-005 | Mở danh sách các lần thay đổi, mới nhất trước. |
|  Xóa | Mục trong menu của dòng; nút khi chọn nhiều dòng | — | Ẩn với dòng có người đặt System | FR-004; BR-004; VAL-002 | ==Mở hộp xác nhận “Xóa cài đặt của {số} centre? Centre sẽ dùng giá trị mặc định.” với nút Huỷ, Xóa.== |

### Data and Audit

| ID | Yêu cầu |
|---|---|
|  DATA-001 | ==Lưu cài đặt Cho phép tải ảnh theo dòng Tất cả centre của country hoặc theo centre: giá trị, ngày bật, người đổi, thời điểm. Khi xóa, bỏ giá trị do người dùng đặt của centre và dùng giá trị mặc định (BR-004). Ghi lịch sử theo BR-005.== |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
|  AC-001 | ==Country Singapore có centre C1, C2, C3, chưa có dòng Cho phép tải ảnh nào.== | HQ Admin chọn Singapore, không chọn centre, tắt Cho phép tải ảnh và lưu. | ==Danh sách có một dòng Singapore, Tất cả centre, hiển thị Tắt; giá trị áp cho C1, C2, C3; lịch sử có một dòng thay đổi của dòng này.== | FR-002; BR-001; BR-005; DATA-001  |
|  AC-002 | ==Singapore có dòng riêng của C1, C2, C3, cả ba Tắt.== | HQ Admin chọn Singapore và centre C1, bật Cho phép tải ảnh và lưu ngày 21/12/2026. | ==Dòng C1 hiển thị Bật, ngày bật 21/12/2026; dòng C2, C3 giữ Tắt; không có dòng mới.== | ==FR-001; FR-002; BR-001; BR-002; BR-003== |
| AC-003 | C1 bật ngày 21/12/2026. C1 có bài đăng ngày 19/12, 20/12, 21/12, 22/12. | Phụ huynh của C1 mở từng bài đăng ngày 22/12. | Bài 21/12, 22/12 có chức năng tải ảnh; bài 19/12, 20/12 không có. | BR-003 |
| AC-004 | Như AC-003; ngày 25/12/2026 C1 tắt. | Phụ huynh của C1 mở bài 21/12 và 22/12 ngày 26/12. | Không bài nào có chức năng tải ảnh. | BR-003 |
| AC-005 | HQ Admin chưa chọn country. | Lưu cài đặt. | Không lưu; hiển thị lỗi dưới trường Country / Centre. | VAL-001 |
| AC-006 | Cài đặt của C1 đã đổi 2 lần. | Mở lịch sử. | Hiển thị 2 dòng, mới nhất trước; không có nút sửa, xóa. | FR-003; BR-005 |
| AC-007 | C1 có Cho phép tải ảnh = Tắt do HQ Admin đặt. | HQ Admin chọn xóa ở dòng C1 và xác nhận. | Dòng C1 hiển thị Bật, người đặt System; phụ huynh của C1 tải được ảnh của mọi bài đăng; lịch sử có dòng Xóa: giá trị cũ Tắt, giá trị mới Bật. | FR-004; BR-004; BR-005; DATA-001 |
| AC-008 | C1, C2 có cài đặt do HQ Admin đặt. | HQ Admin chọn dòng C1, C2, chọn xóa rồi chọn Huỷ; sau đó chọn xóa lại và xác nhận. | Lần chọn Huỷ: không xóa. Lần xác nhận: C1, C2 về giá trị mặc định, người đặt System. | FR-004; BR-004 |
| AC-009 | C3 có người đặt là System. | HQ Admin mở menu của dòng C3. | Menu không có Xóa. | BR-004 |
| AC-010 | Centre Director của C1 không được cấp quyền cài đặt cấp centre. | Chọn xóa ở dòng C1 và xác nhận. | Không xóa; hiển thị “Bạn không có quyền xóa cài đặt của centre này.” | VAL-002 |
|  AC-011 | ==Malaysia có dòng Tất cả centre của Cho phép tải ảnh; centre M1 thuộc Malaysia.== | ==HQ Admin chọn Malaysia và centre M1, tắt Cho phép tải ảnh và lưu.== | ==Không lưu; hiển thị “Malaysia đã có cài đặt cho tất cả centre. Xóa dòng Tất cả centre trước khi đặt riêng cho centre.”; danh sách không có dòng M1.== | ==FR-002; BR-002; VAL-003== |
|  AC-012 | ==Singapore có dòng riêng của C1 cho Cho phép tải ảnh.== | ==HQ Admin chọn Singapore, không chọn centre và lưu.== | ==Không lưu; hiển thị “Singapore đã có cài đặt riêng của centre. Xóa các dòng của centre trước khi đặt cho tất cả centre.”== | ==FR-002; BR-002; VAL-004== |
|  AC-013 | ==Như AC-011.== | ==HQ Admin xóa dòng Malaysia, Tất cả centre và xác nhận; sau đó chọn Malaysia và centre M1, tắt Cho phép tải ảnh và lưu.== | ==Lưu được; danh sách có dòng M1 hiển thị Tắt; centre khác của Malaysia dùng giá trị mặc định, người đặt System.== | ==FR-002; FR-004; BR-002; BR-004== |

## 6.2 BBA-180: US-002 - Cài đặt cho phép thích bài đăng

### User Story

Là HQ Admin, tôi muốn bật / tắt việc phụ huynh thích bài đăng cho cả country hoặc cho từng centre, để trao đổi với phụ huynh đúng thói quen của từng nơi.

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
|  FR-005 | ==Hệ thống phải hiển thị danh sách cài đặt Cho phép thích bài đăng theo country và centre gồm giá trị hiện tại, ngày bật, người đổi gần nhất và thời điểm.== |
| FR-006 | Hệ thống phải cho bật / tắt Cho phép thích bài đăng cho cả country hoặc cho từng centre của country. |
| FR-007 | Hệ thống phải hiển thị lịch sử thay đổi của cài đặt Cho phép thích bài đăng. |
| FR-008 | Hệ thống phải cho xóa cài đặt Cho phép thích bài đăng của một hoặc nhiều centre. |

### Functional Flow - Main

1\. ==HQ Admin mở Settings › Communication › Cho phép thích bài đăng. Hệ thống hiển thị các dòng cài đặt theo country và centre (FR-005).==
2\. HQ Admin chọn country; chọn thêm centre khi cấu hình riêng cho centre. HQ Admin bật / tắt công tắc và lưu (FR-006, BR-001).
3\. ==Hệ thống kiểm tra phạm vi không trùng với dòng đã có, lưu dòng cài đặt theo phạm vi đã chọn; với giá trị Bật, ghi ngày bật là ngày lưu. Hệ thống ghi lịch sử (FR-006, BR-001, BR-002, BR-005, BR-006).==
4\. HQ Admin mở lịch sử. Hệ thống hiển thị các lần thay đổi, mới nhất trước (FR-007, BR-005).

### Functional Flow - Alternative

1\. ==HQ Admin chỉ chọn country, không chọn centre. Hệ thống lưu một dòng Tất cả centre, áp giá trị cho mọi centre của country đó (FR-006, BR-001).==
2\. Phụ huynh mở bài đăng có ngày đăng từ ngày bật trở đi khi cài đặt của centre đang bật. Parents App hiển thị nút thích (BR-006).
3\. Phụ huynh mở bài đăng có ngày đăng trước ngày bật, hoặc cài đặt của centre đang tắt. Parents App không hiển thị nút thích (BR-006).
4\. HQ Admin chọn xóa ở một dòng, hoặc chọn nhiều dòng rồi chọn Xóa. Hệ thống hiển thị hộp xác nhận. HQ Admin xác nhận; hệ thống xóa cài đặt của các centre đã chọn, đưa centre về giá trị mặc định và ghi lịch sử (FR-008, BR-004, BR-005).
5\. HQ Admin chọn Huỷ ở hộp xác nhận. Hệ thống đóng hộp xác nhận, không xóa (FR-008).

### Functional Flow - Exceptions

1\. Chưa chọn country, hoặc người dùng không có quyền với country, centre đã chọn. Hệ thống không lưu và báo lỗi (VAL-001).
2\. Người dùng không có quyền xóa cài đặt của centre đã chọn. Hệ thống không xóa và báo lỗi (VAL-002).
3\. ==Phạm vi đã chọn trùng với dòng cài đặt đã có của country theo BR-002. Hệ thống không lưu và báo lỗi (VAL-003, VAL-004).==

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-006 | Khi bật, phụ huynh thích được bài đăng có ngày đăng từ ngày bật trở đi; bài đăng trước ngày bật không hiển thị nút thích. Khi tắt, mọi bài đăng không hiển thị nút thích. Bật lại sau khi tắt: ngày bật là ngày bật lại. Phạm vi áp dụng theo BR-001; lịch sử theo BR-005. |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-180: UI-US-002-01 - Settings › Communication › Cho phép thích bài đăng |  |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Country | Chọn | Có | — | VAL-001; BR-001 | Chỉ country trong phạm vi người dùng. |
|  Centre | Chọn nhiều | Không | Trống | ==VAL-001; VAL-003; VAL-004; BR-001; BR-002== | ==Centre của country đã chọn. Để trống thì lưu một dòng Tất cả centre, áp cho mọi centre của country.== |
| Cho phép thích bài đăng | Công tắc | — | Bật | BR-006 | Bật thì áp cho bài đăng từ ngày bật; tắt thì áp cho mọi bài đăng. |
| Lịch sử | Nút | — | — | FR-007; BR-005 | Mở danh sách các lần thay đổi, mới nhất trước. |
|  Xóa | Mục trong menu của dòng; nút khi chọn nhiều dòng | — | Ẩn với dòng có người đặt System | FR-008; BR-004; VAL-002 | ==Mở hộp xác nhận “Xóa cài đặt của {số} centre? Centre sẽ dùng giá trị mặc định.” với nút Huỷ, Xóa.== |

### Data and Audit

| ID | Yêu cầu |
|---|---|
|  DATA-002 | ==Lưu cài đặt Cho phép thích bài đăng theo dòng Tất cả centre của country hoặc theo centre: giá trị, ngày bật, người đổi, thời điểm. Lưu lượt thích: bài đăng, phụ huynh, thời điểm. Khi xóa, bỏ giá trị do người dùng đặt của centre và dùng giá trị mặc định (BR-004). Ghi lịch sử theo BR-005.== |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
|  AC-014 | ==Country Singapore có centre C1, C2, C3, chưa có dòng Cho phép thích bài đăng nào.== | HQ Admin chọn Singapore, không chọn centre, bật Cho phép thích bài đăng và lưu. | ==Danh sách có một dòng Singapore, Tất cả centre, hiển thị Bật; giá trị áp cho C1, C2, C3; lịch sử có một dòng thay đổi của dòng này.== | FR-005; FR-006; FR-007; BR-001; BR-005; DATA-002  |
| AC-015 | C1 bật ngày 21/12/2026. C1 có bài đăng ngày 20/12 và 22/12. | Phụ huynh của C1 mở hai bài đăng ngày 22/12. | Bài 22/12 có nút thích; bài 20/12 không có. | FR-006; BR-006 |
| AC-016 | Như AC-015; ngày 25/12/2026 C1 tắt. | Phụ huynh của C1 mở bài 22/12 ngày 26/12. | Bài 22/12 không có nút thích. | BR-006 |
| AC-017 | C1 có Cho phép thích bài đăng = Tắt do HQ Admin đặt. | HQ Admin chọn xóa ở dòng C1 và xác nhận. | Dòng C1 hiển thị Bật, người đặt System; mọi bài đăng của C1 có nút thích; lịch sử có dòng Xóa. | FR-008; BR-004; BR-005; DATA-002 |
|  AC-018 | ==Malaysia có dòng Tất cả centre của Cho phép tải ảnh, chưa có dòng Cho phép thích bài đăng nào.== | ==HQ Admin chọn Malaysia và centre M1, tắt Cho phép thích bài đăng và lưu.== | ==Lưu được; danh sách Cho phép thích bài đăng có dòng M1 hiển thị Tắt; dòng Tất cả centre của Cho phép tải ảnh giữ nguyên.== | ==FR-006; BR-002== |

## 6.3 BBA-180: US-003 - Cài đặt thời hạn hiệu lực link

### User Story

Là HQ Admin, tôi muốn đặt thời hạn hiệu lực cho link nhà trường chia sẻ, cho cả country hoặc cho từng centre, để link ảnh và bài đăng chỉ mở được trong thời gian cho phép.

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
|  FR-009 | ==Hệ thống phải hiển thị danh sách thời hạn hiệu lực link theo country và centre gồm giá trị, đơn vị, người đổi gần nhất và thời điểm.== |
| FR-010 | Hệ thống phải cho nhập thời hạn hiệu lực link theo giờ hoặc theo ngày, cho cả country hoặc cho từng centre của country. |
| FR-011 | Hệ thống phải gắn thời điểm hết hạn cho mỗi link khi nhà trường chia sẻ và chặn mở link đã hết hạn. |
| FR-012 | Hệ thống phải hiển thị lịch sử thay đổi của thời hạn hiệu lực link. |
| FR-013 | Hệ thống phải cho xóa cài đặt Thời hạn hiệu lực link của một hoặc nhiều centre. |

### Functional Flow - Main

1\. ==HQ Admin mở Settings › Communication › Thời hạn hiệu lực link. Hệ thống hiển thị các dòng cài đặt theo country và centre (FR-009).==
2\. HQ Admin chọn country; chọn thêm centre khi cấu hình riêng cho centre. HQ Admin nhập số, chọn đơn vị Giờ hoặc Ngày và lưu (FR-010, BR-001, BR-007).
3\. ==Hệ thống kiểm tra phạm vi không trùng với dòng đã có, lưu dòng cài đặt theo phạm vi đã chọn và ghi lịch sử (FR-010, BR-001, BR-002, BR-005).==
4\. Nhân viên centre chia sẻ link tới phụ huynh hoặc giáo viên. Hệ thống tạo link và ghi thời điểm hết hạn bằng thời điểm chia sẻ cộng thời hạn đang đặt của centre (FR-011, BR-008).
5\. Người nhận mở link còn hạn. Hệ thống mở nội dung của link (FR-011, BR-008).

### Functional Flow - Alternative

1\. Người nhận mở link đã hết hạn. Hệ thống hiển thị “Link đã hết hạn.” (FR-011, BR-008).
2\. HQ Admin đổi thời hạn. Link đã chia sẻ giữ thời điểm hết hạn cũ; link chia sẻ sau thời điểm lưu dùng thời hạn mới (FR-010, BR-009).
3\. HQ Admin mở lịch sử. Hệ thống hiển thị các lần thay đổi, mới nhất trước (FR-012, BR-005).
4\. HQ Admin chọn xóa ở một dòng, hoặc chọn nhiều dòng rồi chọn Xóa. Hệ thống hiển thị hộp xác nhận. HQ Admin xác nhận; hệ thống xóa cài đặt của các centre đã chọn, đưa centre về giá trị mặc định và ghi lịch sử; link đã chia sẻ giữ thời điểm hết hạn đã ghi (FR-013, BR-004, BR-005, BR-009).
5\. HQ Admin chọn Huỷ ở hộp xác nhận. Hệ thống đóng hộp xác nhận, không xóa (FR-013).

### Functional Flow - Exceptions

1\. Thời hạn trống hoặc không phải số nguyên dương. Hệ thống không lưu và báo lỗi (VAL-005).
2\. Chưa chọn country, hoặc người dùng không có quyền với country, centre đã chọn. Hệ thống không lưu và báo lỗi (VAL-001).
3\. Người dùng không có quyền xóa cài đặt của centre đã chọn. Hệ thống không xóa và báo lỗi (VAL-002).
4\. ==Phạm vi đã chọn trùng với dòng cài đặt đã có của country theo BR-002. Hệ thống không lưu và báo lỗi (VAL-003, VAL-004).==

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-007 | Thời hạn hiệu lực link nhập theo số giờ hoặc số ngày; người cấu hình chọn đơn vị. Thời hạn áp cho mọi link nhà trường chia sẻ: link tải về, link bài đăng và các link chia sẻ khác. |
| BR-008 | Thời hạn bắt đầu tính khi nhà trường chia sẻ link tới phụ huynh hoặc giáo viên. Thời điểm hết hạn bằng thời điểm chia sẻ cộng thời hạn của centre sở hữu nội dung tại thời điểm chia sẻ. Mỗi lần chia sẻ tạo một link mới với thời điểm hết hạn riêng. Từ thời điểm hết hạn, link không mở được. |
| BR-009 | Đổi thời hạn chỉ áp cho link chia sẻ sau thời điểm lưu; link đã chia sẻ giữ thời điểm hết hạn đã ghi. |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-005 | Thời hạn trống hoặc không phải số nguyên dương. | Không lưu. Hiển thị “Nhập số lớn hơn 0.” |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-180: UI-US-003-01 - Settings › Communication › Thời hạn hiệu lực link |  |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Country | Chọn | Có | — | VAL-001; BR-001 | Chỉ country trong phạm vi người dùng. |
|  Centre | Chọn nhiều | Không | Trống | ==VAL-001; VAL-003; VAL-004; BR-001; BR-002== | ==Centre của country đã chọn. Để trống thì lưu một dòng Tất cả centre, áp cho mọi centre của country.== |
| Thời hạn hiệu lực | Ô nhập số | Có | 7 | VAL-005; BR-007 | — |
| Đơn vị | Chọn | Có | Ngày | BR-007 | Giờ hoặc Ngày. |
| Lịch sử | Nút | — | — | FR-012; BR-005 | Mở danh sách các lần thay đổi, mới nhất trước. |
|  Xóa | Mục trong menu của dòng; nút khi chọn nhiều dòng | — | Ẩn với dòng có người đặt System | FR-013; BR-004; VAL-002 | ==Mở hộp xác nhận “Xóa cài đặt của {số} centre? Centre sẽ dùng giá trị mặc định.” với nút Huỷ, Xóa.== |

### Data and Audit

| ID | Yêu cầu |
|---|---|
|  DATA-003 | ==Lưu thời hạn hiệu lực link theo dòng Tất cả centre của country hoặc theo centre: giá trị, đơn vị, người đổi, thời điểm; khi xóa, bỏ giá trị do người dùng đặt của centre và dùng giá trị mặc định (BR-004); ghi lịch sử theo BR-005. Với mỗi link: nội dung, loại link, centre, người chia sẻ, người nhận, thời điểm chia sẻ, thời điểm hết hạn.== |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-019 | Thời hạn của C1 là 48 Giờ. | Nhân viên C1 chia sẻ link tải về cho phụ huynh lúc 09:00 ngày 21/12/2026; người nhận mở link lúc 08:00 ngày 23/12, rồi lúc 09:01 ngày 23/12. | Lần mở lúc 08:00 mở được nội dung; lần mở lúc 09:01 hiển thị “Link đã hết hạn.” | FR-011; BR-007; BR-008; DATA-003 |
| AC-020 | Thời hạn của C1 là 7 Ngày. Nhân viên C1 chia sẻ link A lúc 10:00 ngày 01/01/2027. | HQ Admin đổi thời hạn của C1 thành 3 Ngày lúc 09:00 ngày 02/01/2027; nhân viên chia sẻ link B lúc 10:00 cùng ngày. | Link A hết hạn lúc 10:00 ngày 08/01/2027; link B hết hạn lúc 10:00 ngày 05/01/2027. C1 hiển thị 3 Ngày; lịch sử có dòng: giá trị cũ 7 Ngày, giá trị mới 3 Ngày. | FR-009; FR-010; FR-012; BR-005; BR-008; BR-009 |
| AC-021 | HQ Admin đang sửa thời hạn của C1. | Nhập 0 và lưu. | Không lưu; hiển thị “Nhập số lớn hơn 0.” | VAL-005 |
| AC-022 | Thời hạn của C1 là 48 Giờ do HQ Admin đặt. Nhân viên C1 chia sẻ link A lúc 09:00 ngày 21/12/2026. | HQ Admin xóa cài đặt của C1 lúc 10:00 cùng ngày; nhân viên chia sẻ link B lúc 11:00. | Dòng C1 hiển thị 7 Ngày, người đặt System; link A hết hạn lúc 09:00 ngày 23/12/2026; link B hết hạn lúc 11:00 ngày 28/12/2026. | FR-013; BR-004; BR-009; DATA-003 |
|  AC-023 | ==Singapore có dòng Tất cả centre của Thời hạn hiệu lực link, 48 Giờ.== | ==HQ Admin chọn Singapore và centre C1, nhập 24 Giờ và lưu.== | ==Không lưu; hiển thị “Singapore đã có cài đặt cho tất cả centre. Xóa dòng Tất cả centre trước khi đặt riêng cho centre.”; link của C1 dùng thời hạn 48 Giờ.== | ==FR-010; BR-002; VAL-003== |

## 6.4 BBA-180: US-004 - Cho phép sử dụng hình ảnh của trẻ

### User Story

Là phụ huynh, tôi muốn bật / tắt việc nhà trường sử dụng hình ảnh của con, để kiểm soát hình ảnh cá nhân của con.

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-014 | Parents App phải cho phụ huynh bật / tắt Cho phép sử dụng hình ảnh của từng trẻ. |

### Functional Flow - Main

1\. Phụ huynh mở Cài đặt trên Parents App và chọn trẻ. Hệ thống hiển thị giá trị hiện tại (FR-014).
2\. Phụ huynh bật / tắt Cho phép sử dụng hình ảnh và lưu. Hệ thống áp giá trị mới từ thời điểm lưu và ghi lịch sử (FR-014, BR-010, BR-011).

### Functional Flow - Alternative

1\. Phụ huynh tắt. Hệ thống không hiển thị ảnh đại diện của trẻ, hiển thị ảnh mặc định; nhà trường không in và không sử dụng được ảnh cá nhân của trẻ (BR-010).
2\. Phụ huynh bật lại. Hệ thống hiển thị lại ảnh đại diện; nhà trường in và sử dụng được ảnh cá nhân của trẻ (BR-010).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-010 | Cho phép sử dụng hình ảnh đặt theo từng trẻ, mặc định Bật. Khi tắt: ảnh đại diện của trẻ không hiển thị, thay bằng ảnh mặc định; nhà trường không in và không sử dụng được ảnh cá nhân của trẻ. Khi bật: ảnh đại diện và ảnh cá nhân của trẻ dùng như bình thường. |
| BR-011 | Mỗi lần phụ huynh đổi cài đặt trên Parents App được ghi lịch sử gồm phụ huynh, trẻ (với cài đặt hình ảnh), cài đặt, giá trị cũ, giá trị mới và thời điểm. |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-180: UI-US-004-01 - Parents App › Cài đặt |  |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Cho phép sử dụng hình ảnh của trẻ | Công tắc theo từng trẻ | — | Bật | BR-010 | — |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-004 | Lưu Cho phép sử dụng hình ảnh theo trẻ: giá trị, phụ huynh đổi, thời điểm. Ghi lịch sử theo BR-011. |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-024 | Phụ huynh của Mia tắt Cho phép sử dụng hình ảnh của Mia lúc 10:00 ngày 22/12/2026. | Nhân viên centre mở hồ sơ của Mia và chọn in ảnh của Mia lúc 11:00. | Hồ sơ hiển thị ảnh mặc định; không in được ảnh của Mia; lịch sử ghi lần đổi của phụ huynh. | FR-014; BR-010; BR-011; DATA-004 |
| AC-025 | Như AC-024. | Phụ huynh bật lại Cho phép sử dụng hình ảnh của Mia. | Hồ sơ hiển thị lại ảnh đại diện của Mia; nhân viên in được ảnh của Mia. | FR-014; BR-010 |

## 6.5 BBA-180: US-005 - Nhận thông báo

### User Story

Là phụ huynh, tôi muốn bật / tắt hiển thị thông báo trên màn hình điện thoại, để không bị làm phiền nhưng vẫn xem được thông báo trong Parents App.

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-015 | Parents App phải cho phụ huynh bật / tắt Nhận thông báo. |
| FR-016 | Parents App phải hiển thị số thông báo đã nhận chưa đọc khi phụ huynh mở app. |

### Functional Flow - Main

1\. Phụ huynh mở Cài đặt trên Parents App, bật / tắt Nhận thông báo và lưu (FR-015, BR-011, BR-012).
2\. Có thông báo mới khi Nhận thông báo tắt. Hệ thống không hiển thị thông báo trên màn hình điện thoại; thông báo có trong danh sách thông báo của Parents App (BR-012).
3\. Phụ huynh mở Parents App. Hệ thống hiển thị số thông báo đã nhận chưa đọc (FR-016, BR-012).

### Functional Flow - Alternative

1\. Phụ huynh tắt Nhận thông báo khi Nhận thông báo trong khoảng thời gian đang bật. Hệ thống tắt Nhận thông báo trong khoảng thời gian theo và giữ khoảng thời gian đã lưu (BR-013).
2\. Phụ huynh bật lại Nhận thông báo. Hệ thống đưa Nhận thông báo trong khoảng thời gian về trạng thái và khoảng thời gian trước khi tắt (BR-013).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-012 | Nhận thông báo mặc định Bật. Khi tắt, thông báo không hiển thị trên màn hình điện thoại; thông báo vẫn có trong danh sách thông báo của Parents App và được tính vào số thông báo chưa đọc. |
| BR-013 | Khi phụ huynh tắt Nhận thông báo, Nhận thông báo trong khoảng thời gian tắt theo và không chỉnh được; hệ thống giữ khoảng thời gian và giờ đã lưu. Khi phụ huynh bật lại Nhận thông báo, Nhận thông báo trong khoảng thời gian trở về đúng trạng thái, khoảng thời gian và giờ trước khi tắt. |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-180: UI-US-004-01 - Parents App › Cài đặt |  |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Nhận thông báo | Công tắc | — | Bật | BR-012; BR-013 | Tắt thì Nhận thông báo trong khoảng thời gian tắt theo và không chỉnh được. |
| Số thông báo chưa đọc | Nhãn số | — | — | FR-016; BR-012 | Hiển thị khi phụ huynh mở Parents App. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-005 | Lưu Nhận thông báo theo phụ huynh: giá trị, thời điểm đổi. Ghi lịch sử theo BR-011. |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-026 | Phụ huynh tắt Nhận thông báo; Parents App có 2 thông báo chưa đọc. | Centre gửi announcement; phụ huynh mở Parents App. | Announcement không hiển thị trên màn hình điện thoại; announcement có trong danh sách thông báo; số thông báo chưa đọc là 3. | FR-015; FR-016; BR-012; DATA-005 |
| AC-027 | Nhận thông báo trong khoảng thời gian đang bật, khoảng Sáng 06:00–09:00. | Phụ huynh tắt Nhận thông báo, rồi bật lại. | Khi tắt: Nhận thông báo trong khoảng thời gian tắt và không chỉnh được. Khi bật lại: Nhận thông báo trong khoảng thời gian bật, khoảng Sáng 06:00–09:00. | BR-013; BR-014 |

## 6.6 BBA-180: US-006 - Nhận thông báo trong khoảng thời gian

### User Story

Là phụ huynh, tôi muốn chọn khoảng thời gian thông báo không hiển thị trên màn hình điện thoại, để không bị làm phiền vào lúc đó.

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-017 | Parents App phải cho phụ huynh bật / tắt Nhận thông báo trong khoảng thời gian khi Nhận thông báo đang bật. |
| FR-018 | Parents App phải cho phụ huynh chọn khoảng thời gian Sáng, Trưa, Chiều hoặc Tùy chọn và chỉnh giờ bắt đầu, giờ kết thúc. |

### Functional Flow - Main

1\. Phụ huynh bật Nhận thông báo trong khoảng thời gian (FR-017, BR-014).
2\. Phụ huynh chọn Sáng, Trưa hoặc Chiều. Hệ thống điền giờ mặc định của khoảng đã chọn; phụ huynh chỉnh giờ khi cần và lưu (FR-018, BR-015, BR-011).
3\. Có thông báo phát sinh trong khoảng đã chọn. Hệ thống không hiển thị thông báo trên màn hình điện thoại; thông báo có trong danh sách thông báo của Parents App (BR-016).

### Functional Flow - Alternative

1\. Phụ huynh chọn Tùy chọn, nhập giờ bắt đầu, giờ kết thúc bất kỳ và lưu (FR-018, BR-015).
2\. Nhận thông báo đang tắt. Nhận thông báo trong khoảng thời gian tắt và không chỉnh được (FR-017, BR-013, BR-014).

### Functional Flow - Exceptions

1\. Thiếu giờ bắt đầu, giờ kết thúc, hoặc giờ bắt đầu bằng giờ kết thúc. Hệ thống không lưu và báo lỗi (VAL-006).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-014 | Nhận thông báo trong khoảng thời gian mặc định Tắt; chỉ chỉnh được khi Nhận thông báo bật. |
| BR-015 | Khoảng thời gian mặc định: Sáng 00:00–10:59; Trưa 11:00–13:59; Chiều 14:00–23:59. Phụ huynh chỉnh được giờ bắt đầu, giờ kết thúc của khoảng đã chọn. Tùy chọn: phụ huynh nhập khoảng bất kỳ; giờ bắt đầu sau giờ kết thúc được hiểu là kéo qua ngày hôm sau (ví dụ 21:00–07:00). |
| BR-016 | Khi bật, thông báo phát sinh trong khoảng đã chọn không hiển thị trên màn hình điện thoại; thông báo vẫn có trong danh sách thông báo của Parents App và được tính vào số thông báo chưa đọc. Ngoài khoảng đã chọn, thông báo hiển thị theo Nhận thông báo. |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-006 | Nhận thông báo trong khoảng thời gian bật nhưng thiếu giờ bắt đầu, giờ kết thúc, hoặc giờ bắt đầu bằng giờ kết thúc. | Không lưu. Hiển thị lỗi dưới trường giờ. |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-180: UI-US-004-01 - Parents App › Cài đặt |  |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Nhận thông báo trong khoảng thời gian | Công tắc | — | Tắt | BR-013; BR-014 | Không chỉnh được khi Nhận thông báo tắt. |
| Khoảng thời gian | Chọn một | Có khi bật | — | BR-015 | Sáng, Trưa, Chiều, Tùy chọn. Chọn Sáng, Trưa hoặc Chiều thì điền giờ mặc định. |
| Giờ bắt đầu / Giờ kết thúc | Chọn giờ | Có khi bật | Theo khoảng đã chọn | VAL-006; BR-015 | — |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-006 | Lưu Nhận thông báo trong khoảng thời gian theo phụ huynh: bật / tắt, khoảng đã chọn, giờ bắt đầu, giờ kết thúc, thời điểm đổi. Giữ khoảng và giờ đã lưu khi Nhận thông báo tắt (BR-013). Ghi lịch sử theo BR-011. |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-028 | Nhận thông báo đang bật. | Phụ huynh bật Nhận thông báo trong khoảng thời gian và chọn lần lượt Sáng, Trưa, Chiều. | Giờ được điền lần lượt 00:00–10:59, 11:00–13:59, 14:00–23:59. | FR-018; BR-015 |
| AC-029 | Phụ huynh chọn Sáng, chỉnh thành 06:00–09:00 và lưu. | Có thông báo lúc 07:30 và lúc 09:30. | Thông báo 07:30 không hiển thị trên màn hình điện thoại, có trong danh sách thông báo; thông báo 09:30 hiển thị trên màn hình điện thoại. | FR-017; FR-018; BR-016; DATA-006 |
| AC-030 | Phụ huynh chọn Tùy chọn 21:00–07:00 và lưu. | Có thông báo lúc 22:30. | Thông báo không hiển thị trên màn hình điện thoại, có trong danh sách thông báo. | BR-015; BR-016 |
| AC-031 | Phụ huynh chọn Tùy chọn. | Nhập giờ bắt đầu 21:00, giờ kết thúc 21:00 và lưu. | Không lưu; hiển thị lỗi dưới trường giờ. | VAL-006 |

# 7. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRS này |
|---|---|
| Bài đăng | Class update, ảnh Gallery hoặc announcement gửi phụ huynh trên Parents App. |
| Ngày bật | Ngày cài đặt Cho phép tải ảnh hoặc Cho phép thích bài đăng của centre được bật gần nhất. |
| ==Tất cả centre== | ==Dòng cài đặt web đặt cho cả country; giá trị áp cho mọi centre của country đó.== |
| Link chia sẻ | Link nhà trường gửi tới phụ huynh hoặc giáo viên: link tải về, link bài đăng hoặc link khác. |
| Thời điểm chia sẻ | Thời điểm hệ thống tạo link để nhà trường gửi tới phụ huynh hoặc giáo viên; thời hạn hiệu lực link tính từ thời điểm này. |
| Nhận thông báo trong khoảng thời gian | Khoảng thời gian phụ huynh chọn để thông báo không hiển thị trên màn hình điện thoại; thông báo vẫn có trong Parents App. |

# 8. Phụ lục

## 8.1 Danh mục cài đặt

| Cài đặt | Nơi cài đặt | Kiểu | Mặc định |
|---|---|---|---|
| Cho phép tải ảnh | Web, theo country / centre | Công tắc | Bật, áp cho mọi bài đăng |
| Cho phép thích bài đăng | Web, theo country / centre | Công tắc | Bật, áp cho mọi bài đăng |
| Thời hạn hiệu lực link | Web, theo country / centre | Ô nhập số + đơn vị Giờ / Ngày | 7 Ngày |
| Cho phép sử dụng hình ảnh của trẻ | Parents App, theo trẻ | Công tắc | Bật |
| Nhận thông báo | Parents App, theo phụ huynh | Công tắc | Bật |
| Nhận thông báo trong khoảng thời gian | Parents App, theo phụ huynh | Công tắc + khoảng thời gian + giờ bắt đầu / kết thúc | Tắt |
