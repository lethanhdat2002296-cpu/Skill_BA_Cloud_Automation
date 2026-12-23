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

==Mỗi country và centre của BBA có cách chia sẻ nội dung với phụ huynh khác nhau. BBA-180 cho HQ Admin cấu hình trên web bốn cài đặt riêng: cho phép tải ảnh, cho phép thích bài đăng, thời hạn hiệu lực của link và watermark trên ảnh tải về. Mỗi cài đặt đặt cho cả country hoặc cho từng centre. Cài đặt tải ảnh và thích bài đăng áp cho bài đăng từ ngày bật; khi tắt, chức năng không dùng được trên mọi bài đăng. Cài đặt của centre được xóa khi không cần; centre bị xóa cài đặt dùng giá trị mặc định của hệ thống. Mọi thay đổi và thao tác xóa được ghi lịch sử.==

==Trên Parents App, phụ huynh tự cài đặt cho tài khoản của mình: nhận thông báo qua App hoặc Email và nhận thông báo trong khoảng thời gian.==

# 3. Phạm vi

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| ==Web: bốn cài đặt riêng, đặt cho cả country hoặc từng centre: cho phép tải ảnh, cho phép thích bài đăng (áp cho bài đăng từ ngày bật), thời hạn hiệu lực của link theo giờ hoặc ngày, watermark dạng chữ trên ảnh tải về; xóa cài đặt của một hoặc nhiều centre; lịch sử thay đổi. Parents App: phụ huynh bật / tắt nhận thông báo và chọn nhận qua App hoặc Email; bật / tắt nhận thông báo trong khoảng thời gian với một hoặc nhiều khung giờ tự chọn.== | ==Người được đăng bài và duyệt bài trước khi đăng. Giới hạn video và tệp đính kèm. Danh mục announcement, inquiry. Giờ hoạt động, trả lời tự động ngoài giờ. Cảnh báo School Admin. Đăng class update, Gallery, announcement, message. Phân quyền vai trò (Roles & permissions). Màn cài đặt trên Centre Director App. Cài đặt web ở cấp khác country và centre.== |

# 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| HQ Admin | Mọi country, centre. | Xem, chỉnh và xóa mọi cài đặt trao đổi trên web; xem lịch sử thay đổi. |
| Centre Director | Centre của mình. | Xem cài đặt của centre; chỉnh, xóa cài đặt cấp centre được cấp quyền. |
| Parent (Parents App) | Tài khoản của mình. | Tải ảnh, thích bài đăng theo cài đặt của centre; mở link được chia sẻ trong thời hạn hiệu lực; bật / tắt cài đặt cá nhân trên Parents App. |
| Teacher | Lớp của mình. | ==Mở link được chia sẻ trong thời hạn hiệu lực.== |
| Hệ thống | Mọi centre. | ==Áp cài đặt cho từng bài đăng và từng link theo centre, thêm watermark vào ảnh tải về, áp cài đặt của phụ huynh cho Parents App, ghi lịch sử.== |

# 5. Tổng quan và phân rã tính năng

| Module | Tính năng | Mô tả | User Story |
|---|---|---|---|
| **Communication settings** | Cho phép tải ảnh | Bật / tắt tải ảnh cho cả country hoặc từng centre; áp cho bài đăng từ ngày bật; xóa cài đặt của centre; lịch sử thay đổi. | US-001 · BBA-180 |
| **Communication settings** | Cho phép thích bài đăng | Bật / tắt thích bài đăng cho cả country hoặc từng centre; áp cho bài đăng từ ngày bật; xóa cài đặt của centre; lịch sử thay đổi. | US-002 · BBA-180 |
| **Communication settings** | Thời hạn hiệu lực link | Thời hạn theo giờ hoặc ngày cho mọi link nhà trường chia sẻ, đặt cho cả country hoặc từng centre; xóa cài đặt của centre; lịch sử thay đổi. | US-003 · BBA-180 |
| **Communication settings** | ==Watermark trên ảnh tải về== | ==Bật / tắt watermark dạng chữ trên ảnh phụ huynh tải về, cho cả country hoặc từng centre; nhập nội dung watermark và xem trước; xóa cài đặt của centre; lịch sử thay đổi.== | US-004 · BBA-180  |
| **Parents App** | Nhận thông báo | ==Phụ huynh bật / tắt nhận thông báo; khi bật, chọn nhận qua App hoặc qua Email.== | US-005 · BBA-180  |
| **Parents App** | Nhận thông báo trong khoảng thời gian | ==Phụ huynh thêm một hoặc nhiều khung giờ tự chọn để thông báo không hiển thị trên màn hình điện thoại.== | US-006 · BBA-180  |

# 6. Yêu cầu chức năng theo User Story

## 6.1 BBA-180: US-001 - Cài đặt cho phép tải ảnh

### User Story

Là HQ Admin, tôi muốn bật / tắt việc phụ huynh tải ảnh của bài đăng cho cả country hoặc cho từng centre, để ảnh được tải về đúng quy định của từng nơi.

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Hệ thống phải hiển thị cài đặt Cho phép tải ảnh của từng centre gồm giá trị hiện tại, ngày bật, người đổi gần nhất và thời điểm. |
| FR-002 | Hệ thống phải cho bật / tắt Cho phép tải ảnh cho cả country hoặc cho từng centre của country. |
| FR-003 | Hệ thống phải hiển thị lịch sử thay đổi của cài đặt Cho phép tải ảnh. |
| FR-004 | Hệ thống phải cho xóa cài đặt của một hoặc nhiều centre. |

### Functional Flow - Main

1\. HQ Admin mở Settings › Communication › Cho phép tải ảnh. Hệ thống hiển thị giá trị của từng centre (FR-001).
2\. HQ Admin chọn country; chọn thêm centre khi cấu hình riêng cho centre. HQ Admin bật / tắt công tắc và lưu (FR-002, BR-001).
3\. Hệ thống lưu giá trị cho các centre áp dụng; với giá trị Bật, ghi ngày bật là ngày lưu. Hệ thống ghi lịch sử (FR-002, BR-002, BR-004).
4\. HQ Admin mở lịch sử. Hệ thống hiển thị các lần thay đổi, mới nhất trước (FR-003, BR-004).

### Functional Flow - Alternative

1\. HQ Admin chỉ chọn country, không chọn centre. Hệ thống áp giá trị cho mọi centre của country đó (FR-002, BR-001).
2\. Phụ huynh mở bài đăng có ngày đăng từ ngày bật trở đi khi cài đặt của centre đang bật. Parents App hiển thị chức năng tải ảnh (BR-002).
3\. Phụ huynh mở bài đăng có ngày đăng trước ngày bật, hoặc cài đặt của centre đang tắt. Parents App không hiển thị chức năng tải ảnh (BR-002).
4\. HQ Admin chọn xóa ở một dòng, hoặc chọn nhiều dòng rồi chọn Xoá. Hệ thống hiển thị hộp xác nhận. HQ Admin xác nhận; hệ thống xóa cài đặt của các centre đã chọn khỏi danh sách, centre theo mặc định của hệ thống; hệ thống ghi lịch sử (FR-004, BR-003, BR-004).
5\. HQ Admin chọn Huỷ ở hộp xác nhận. Hệ thống đóng hộp xác nhận, không xóa (FR-004).

### Functional Flow - Exceptions

1\. Chưa chọn country, hoặc người dùng không có quyền với country, centre đã chọn. Hệ thống không lưu và báo lỗi (VAL-001).
2\. Người dùng không có quyền xóa cài đặt của centre đã chọn. Hệ thống không xóa và báo lỗi (VAL-002).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-001 | Cài đặt web chỉ đặt ở cấp country hoặc centre. Lưu khi chỉ chọn country: giá trị áp cho mọi centre của country đó. Lưu khi chọn centre: giá trị chỉ áp cho các centre đã chọn. |
| BR-002 | Khi bật, phụ huynh tải được ảnh của bài đăng có ngày đăng từ ngày bật trở đi; bài đăng trước ngày bật không tải được. Khi tắt, phụ huynh không tải được ảnh của mọi bài đăng. |
| BR-003 | Khi xóa, hệ thống hỏi xác nhận trước. Sau khi xóa, cài đặt biến mất khỏi danh sách và cơ sở theo mặc định của hệ thống: không cho tải ảnh. Lịch sử ghi lại lần xóa này. |
| BR-004 | Mỗi lần đổi cài đặt web được ghi lịch sử gồm cài đặt, country / centre, giá trị cũ, giá trị mới, người đổi và thời điểm. Lịch sử chỉ xem, không sửa, không xoá. |
| BR-005 | Mỗi quốc gia chỉ được thiết lập chung cho tất cả cơ sở hoặc riêng cho từng cơ sở, không cho phép tạo trùng cài đặt đã có. |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | Chưa chọn country; người dùng không có quyền với country, centre đã chọn. | Không lưu. Hiển thị lỗi dưới trường Country / Centre. |
| VAL-002 | xóa cài đặt của centre mà người dùng không có quyền. | Không xoá. Hiển thị “Bạn không có quyền xóa cài đặt của centre này.” |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-180: UI-US-001-01 - Settings › Communication › Cho phép tải ảnh |  |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Country | Chọn | Có | — | VAL-001; BR-001 | Chỉ country trong phạm vi người dùng. |
| Centre | Chọn nhiều | Không | Trống | VAL-001; BR-001 | Centre của country đã chọn. Để trống thì áp cho mọi centre của country. |
| Cho phép tải ảnh | Công tắc | — | Bật | BR-002 | Bật thì áp cho bài đăng từ ngày bật; tắt thì áp cho mọi bài đăng. |
| Lịch sử | Nút | — | — | FR-003; BR-004 | Mở danh sách các lần thay đổi, mới nhất trước. |
| Xoá | Mục trong menu của dòng; nút khi chọn nhiều dòng | — | — | FR-004; BR-003; VAL-002 | Mở hộp xác nhận “xóa cài đặt của {số} centre? Centre sẽ dùng giá trị mặc định.” với nút Huỷ, Xoá.  |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-001 | Lưu cài đặt Cho phép tải ảnh theo centre: giá trị, ngày bật, người đổi, thời điểm. Khi xoá, bỏ giá trị do người dùng đặt của centre và dùng giá trị mặc định (BR-003). Ghi lịch sử theo BR-004. |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-001 | Country Singapore có centre C1, C2, C3. | HQ Admin chọn Singapore, không chọn centre, tắt Cho phép tải ảnh và lưu. | C1, C2, C3 hiển thị Tắt; lịch sử có dòng thay đổi của từng centre. | FR-002; BR-001; BR-004; DATA-001 |
| AC-002 | C1, C2, C3 đang Tắt. | HQ Admin chọn Singapore và centre C1, bật Cho phép tải ảnh và lưu ngày 21/12/2026. | C1 hiển thị Bật, ngày bật 21/12/2026; C2, C3 giữ Tắt. | FR-001; FR-002; BR-001; BR-002 |
| AC-003 | C1 bật ngày 21/12/2026. C1 có bài đăng ngày 19/12, 20/12, 21/12, 22/12. | Phụ huynh của C1 mở từng bài đăng ngày 22/12. | Bài 21/12, 22/12 có chức năng tải ảnh; bài 19/12, 20/12 không có. | BR-002 |
| AC-004 | Như AC-003; ngày 25/12/2026 C1 tắt. | Phụ huynh của C1 mở bài 21/12 và 22/12 ngày 26/12. | Không bài nào có chức năng tải ảnh. | BR-002 |
| AC-005 | HQ Admin chưa chọn country. | Lưu cài đặt. | Không lưu; hiển thị lỗi dưới trường Country / Centre. | VAL-001 |
| AC-006 | Cài đặt của C1 đã đổi 2 lần. | Mở lịch sử. | Hiển thị 2 dòng, mới nhất trước; không có nút sửa, xoá. | FR-003; BR-004 |
| AC-007 | C1 có Cho phép tải ảnh = Bật do HQ Admin đặt. | HQ Admin chọn xóa ở dòng C1 và xác nhận. | Dòng C1 không còn trong danh sách; phụ huynh của C1 không tải được ảnh của mọi bài đăng; lịch sử có dòng Xóa của C1. | FR-004; BR-003; BR-004; DATA-001  |
| AC-008 | C1, C2 có cài đặt do HQ Admin đặt. | HQ Admin chọn dòng C1, C2, chọn xóa rồi chọn Huỷ; sau đó chọn xóa lại và xác nhận. | Lần chọn Huỷ: không xoá. Lần xác nhận: dòng C1, C2 không còn trong danh sách. | FR-004; BR-003  |
| AC-009 | Centre Director của C1 không được cấp quyền cài đặt cấp centre. | Chọn xóa ở dòng C1 và xác nhận. | Không xoá; hiển thị “Bạn không có quyền xóa cài đặt của centre này.” | VAL-002 |

## 6.2 BBA-180: US-002 - Cài đặt cho phép thích bài đăng

### User Story

Là HQ Admin, tôi muốn bật / tắt việc phụ huynh thích bài đăng cho cả country hoặc cho từng centre, để trao đổi với phụ huynh đúng thói quen của từng nơi.

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-005 | Hệ thống phải hiển thị cài đặt Cho phép thích bài đăng của từng centre gồm giá trị hiện tại, ngày bật, người đổi gần nhất và thời điểm. |
| FR-006 | Hệ thống phải cho bật / tắt Cho phép thích bài đăng cho cả country hoặc cho từng centre của country. |
| FR-007 | Hệ thống phải hiển thị lịch sử thay đổi của cài đặt Cho phép thích bài đăng. |
| FR-008 | Hệ thống phải cho xóa cài đặt Cho phép thích bài đăng của một hoặc nhiều centre. |

### Functional Flow - Main

1\. HQ Admin mở Settings › Communication › Cho phép thích bài đăng. Hệ thống hiển thị giá trị của từng centre (FR-005).
2\. HQ Admin chọn country; chọn thêm centre khi cấu hình riêng cho centre. HQ Admin bật / tắt công tắc và lưu (FR-006, BR-001).
3\. Hệ thống lưu giá trị cho các centre áp dụng; với giá trị Bật, ghi ngày bật là ngày lưu. Hệ thống ghi lịch sử (FR-006, BR-004, BR-006).
4\. HQ Admin mở lịch sử. Hệ thống hiển thị các lần thay đổi, mới nhất trước (FR-007, BR-004).

### Functional Flow - Alternative

1\. HQ Admin chỉ chọn country, không chọn centre. Hệ thống áp giá trị cho mọi centre của country đó (FR-006, BR-001).
2\. Phụ huynh mở bài đăng có ngày đăng từ ngày bật trở đi khi cài đặt của centre đang bật. Parents App hiển thị nút thích (BR-006).
3\. Phụ huynh mở bài đăng có ngày đăng trước ngày bật, hoặc cài đặt của centre đang tắt. Parents App không hiển thị nút thích (BR-006).
4\. HQ Admin chọn xóa ở một dòng, hoặc chọn nhiều dòng rồi chọn Xoá. Hệ thống hiển thị hộp xác nhận. HQ Admin xác nhận; hệ thống xóa cài đặt của các centre đã chọn khỏi danh sách, centre theo mặc định của hệ thống; hệ thống ghi lịch sử (FR-008, BR-007, BR-004).
5\. HQ Admin chọn Huỷ ở hộp xác nhận. Hệ thống đóng hộp xác nhận, không xóa (FR-008).

### Functional Flow - Exceptions

1\. Chưa chọn country, hoặc người dùng không có quyền với country, centre đã chọn. Hệ thống không lưu và báo lỗi (VAL-001).
2\. Người dùng không có quyền xóa cài đặt của centre đã chọn. Hệ thống không xóa và báo lỗi (VAL-002).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-006 | Khi bật, phụ huynh thích được bài đăng có ngày đăng từ ngày bật trở đi; bài đăng trước ngày bật không hiển thị nút thích. Khi tắt, mọi bài đăng không hiển thị nút thích. Bật lại sau khi tắt: ngày bật là ngày bật lại. Phạm vi áp dụng theo BR-001; lịch sử theo BR-004. |
| BR-007 | Khi xóa, hệ thống hỏi xác nhận trước. Sau khi xóa, cài đặt biến mất khỏi danh sách và cơ sở theo mặc định của hệ thống: không cho thích bài đăng. Lịch sử ghi lại lần xóa này. |
| BR-008 | Mỗi quốc gia chỉ được thiết lập chung cho tất cả cơ sở hoặc riêng cho từng cơ sở, không cho phép tạo trùng cài đặt đã có. |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-180: UI-US-002-01 - Settings › Communication › Cho phép thích bài đăng |  |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Country | Chọn | Có | — | VAL-001; BR-001 | Chỉ country trong phạm vi người dùng. |
| Centre | Chọn nhiều | Không | Trống | VAL-001; BR-001 | Centre của country đã chọn. Để trống thì áp cho mọi centre của country. |
| Cho phép thích bài đăng | Công tắc | — | Bật | BR-006 | Bật thì áp cho bài đăng từ ngày bật; tắt thì áp cho mọi bài đăng. |
| Lịch sử | Nút | — | — | FR-007; BR-004 | Mở danh sách các lần thay đổi, mới nhất trước. |
| Xoá | Mục trong menu của dòng; nút khi chọn nhiều dòng | — | — | FR-008; BR-007; VAL-002 | Mở hộp xác nhận “xóa cài đặt của {số} centre? Centre sẽ dùng giá trị mặc định.” với nút Huỷ, Xoá.   |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-002 | Lưu cài đặt Cho phép thích bài đăng theo centre: giá trị, ngày bật, người đổi, thời điểm. Lưu lượt thích: bài đăng, phụ huynh, thời điểm. Khi xoá, bỏ giá trị do người dùng đặt của centre và dùng giá trị mặc định (BR-007). Ghi lịch sử theo BR-004. |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-010 | Country Singapore có centre C1, C2, C3. | HQ Admin chọn Singapore, không chọn centre, bật Cho phép thích bài đăng và lưu. | C1, C2, C3 hiển thị Bật; lịch sử có dòng thay đổi của từng centre. | FR-005; FR-006; FR-007; BR-001; BR-004; DATA-002 |
| AC-011 | C1 bật ngày 21/12/2026. C1 có bài đăng ngày 20/12 và 22/12. | Phụ huynh của C1 mở hai bài đăng ngày 22/12. | Bài 22/12 có nút thích; bài 20/12 không có. | FR-006; BR-006 |
| AC-012 | Như AC-011; ngày 25/12/2026 C1 tắt. | Phụ huynh của C1 mở bài 22/12 ngày 26/12. | Bài 22/12 không có nút thích. | BR-006 |
| AC-013 | C1 có Cho phép thích bài đăng = Bật do HQ Admin đặt. | HQ Admin chọn xóa ở dòng C1 và xác nhận. | Dòng C1 không còn trong danh sách; mọi bài đăng của C1 không có nút thích; lịch sử có dòng Xóa của C1. | FR-008; BR-007; BR-004; DATA-002 |

## 6.3 BBA-180: US-003 - Cài đặt thời hạn hiệu lực link

### User Story

Là HQ Admin, tôi muốn đặt thời hạn hiệu lực cho link nhà trường chia sẻ, cho cả country hoặc cho từng centre, để link ảnh và bài đăng chỉ mở được trong thời gian cho phép.

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-009 | Hệ thống phải hiển thị thời hạn hiệu lực link của từng centre gồm giá trị, đơn vị, người đổi gần nhất và thời điểm. |
| FR-010 | Hệ thống phải cho nhập thời hạn hiệu lực link theo giờ hoặc theo ngày, cho cả country hoặc cho từng centre của country. |
| FR-011 | Hệ thống phải gắn thời điểm hết hạn cho mỗi link khi nhà trường chia sẻ và chặn mở link đã hết hạn. |
| FR-012 | Hệ thống phải hiển thị lịch sử thay đổi của thời hạn hiệu lực link. |
| FR-013 | Hệ thống phải cho xóa cài đặt Thời hạn hiệu lực link của một hoặc nhiều centre. |

### Functional Flow - Main

1\. HQ Admin mở Settings › Communication › Thời hạn hiệu lực link. Hệ thống hiển thị giá trị của từng centre (FR-009).
2\. HQ Admin chọn country; chọn thêm centre khi cấu hình riêng cho centre. HQ Admin nhập số, chọn đơn vị Giờ hoặc Ngày và lưu (FR-010, BR-001, BR-009).
3\. Hệ thống lưu giá trị cho các centre áp dụng và ghi lịch sử (FR-010, BR-004).
4\. Nhân viên centre chia sẻ link tới phụ huynh hoặc giáo viên. Hệ thống tạo link và ghi thời điểm hết hạn bằng thời điểm chia sẻ cộng thời hạn đang đặt của centre (FR-011, BR-010).
5\. Người nhận mở link còn hạn. Hệ thống mở nội dung của link (FR-011, BR-010).

### Functional Flow - Alternative

1\. Người nhận mở link đã hết hạn. Hệ thống hiển thị “Link đã hết hạn.” (FR-011, BR-010).
2\. HQ Admin đổi thời hạn. Link đã chia sẻ giữ thời điểm hết hạn cũ; link chia sẻ sau thời điểm lưu dùng thời hạn mới (FR-010, BR-011).
3\. HQ Admin mở lịch sử. Hệ thống hiển thị các lần thay đổi, mới nhất trước (FR-012, BR-004).
4\. HQ Admin chọn xóa ở một dòng, hoặc chọn nhiều dòng rồi chọn Xoá. Hệ thống hiển thị hộp xác nhận. HQ Admin xác nhận; hệ thống xóa cài đặt của các centre đã chọn khỏi danh sách, centre theo mặc định của hệ thống; hệ thống ghi lịch sử; link đã chia sẻ giữ thời điểm hết hạn đã ghi (FR-013, BR-013, BR-004, BR-011).
5\. HQ Admin chọn Huỷ ở hộp xác nhận. Hệ thống đóng hộp xác nhận, không xóa (FR-013).

### Functional Flow - Exceptions

1\. Thời hạn trống hoặc không phải số nguyên dương. Hệ thống không lưu và báo lỗi (VAL-003).
2\. Chưa chọn country, hoặc người dùng không có quyền với country, centre đã chọn. Hệ thống không lưu và báo lỗi (VAL-001).
3\. Người dùng không có quyền xóa cài đặt của centre đã chọn. Hệ thống không xóa và báo lỗi (VAL-002).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-009 | Thời hạn hiệu lực link nhập theo số giờ hoặc số ngày; người cấu hình chọn đơn vị. Thời hạn áp cho mọi link nhà trường chia sẻ: link tải về, link bài đăng và các link chia sẻ khác. |
| BR-010 | Thời hạn bắt đầu tính khi nhà trường chia sẻ link tới phụ huynh hoặc giáo viên. Thời điểm hết hạn bằng thời điểm chia sẻ cộng thời hạn của centre sở hữu nội dung tại thời điểm chia sẻ. Mỗi lần chia sẻ tạo một link mới với thời điểm hết hạn riêng. Từ thời điểm hết hạn, link không mở được. |
| BR-011 | Đổi thời hạn chỉ áp cho link chia sẻ sau thời điểm lưu; link đã chia sẻ giữ thời điểm hết hạn đã ghi. |
| BR-012 | Mỗi quốc gia chỉ được thiết lập chung cho tất cả cơ sở hoặc riêng cho từng cơ sở, không cho phép tạo trùng cài đặt đã có. |
| BR-013 | Khi xóa, hệ thống hỏi xác nhận trước. Sau khi xóa, cài đặt biến mất khỏi danh sách và cơ sở theo mặc định của hệ thống: thời hạn hiệu lực link 7 ngày. Lịch sử ghi lại lần xóa này. |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-003 | Thời hạn trống hoặc không phải số nguyên dương. | Không lưu. Hiển thị “Nhập số lớn hơn 0.” |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-180: UI-US-003-01 - Settings › Communication › Thời hạn hiệu lực link |  |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Country | Chọn | Có | — | VAL-001; BR-001 | Chỉ country trong phạm vi người dùng. |
| Centre | Chọn nhiều | Không | Trống | VAL-001; BR-001 | Centre của country đã chọn. Để trống thì áp cho mọi centre của country. |
| Thời hạn hiệu lực | Ô nhập số | Có | 7 | VAL-003; BR-009 | — |
| Đơn vị | Chọn | Có | Ngày | BR-009 | Giờ hoặc Ngày. |
| Lịch sử | Nút | — | — | FR-012; BR-004 | Mở danh sách các lần thay đổi, mới nhất trước. |
| Xoá | Mục trong menu của dòng; nút khi chọn nhiều dòng | — | — | FR-013; BR-013; VAL-002 | Mở hộp xác nhận “xóa cài đặt của {số} centre? Centre sẽ dùng giá trị mặc định.” với nút Huỷ, Xoá.   |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-003 | Lưu thời hạn hiệu lực link theo centre: giá trị, đơn vị, người đổi, thời điểm; khi xoá, bỏ giá trị do người dùng đặt của centre và dùng giá trị mặc định (BR-013); ghi lịch sử theo BR-004. Với mỗi link: nội dung, loại link, centre, người chia sẻ, người nhận, thời điểm chia sẻ, thời điểm hết hạn. |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-014 | Thời hạn của C1 là 48 Giờ. | Nhân viên C1 chia sẻ link tải về cho phụ huynh lúc 09:00 ngày 21/12/2026; người nhận mở link lúc 08:00 ngày 23/12, rồi lúc 09:01 ngày 23/12. | Lần mở lúc 08:00 mở được nội dung; lần mở lúc 09:01 hiển thị “Link đã hết hạn.” | FR-011; BR-009; BR-010; DATA-003 |
| AC-015 | Thời hạn của C1 là 7 Ngày. Nhân viên C1 chia sẻ link A lúc 10:00 ngày 01/01/2027. | HQ Admin đổi thời hạn của C1 thành 3 Ngày lúc 09:00 ngày 02/01/2027; nhân viên chia sẻ link B lúc 10:00 cùng ngày. | Link A hết hạn lúc 10:00 ngày 08/01/2027; link B hết hạn lúc 10:00 ngày 05/01/2027. C1 hiển thị 3 Ngày; lịch sử có dòng: giá trị cũ 7 Ngày, giá trị mới 3 Ngày. | FR-009; FR-010; FR-012; BR-004; BR-010; BR-011 |
| AC-016 | HQ Admin đang sửa thời hạn của C1. | Nhập 0 và lưu. | Không lưu; hiển thị “Nhập số lớn hơn 0.” | VAL-003 |
| AC-017 | Thời hạn của C1 là 48 Giờ do HQ Admin đặt. Nhân viên C1 chia sẻ link A lúc 09:00 ngày 21/12/2026. | HQ Admin xóa cài đặt của C1 lúc 10:00 cùng ngày; nhân viên chia sẻ link B lúc 11:00. | Dòng C1 không còn trong danh sách; link A hết hạn lúc 09:00 ngày 23/12/2026; link B hết hạn lúc 11:00 ngày 28/12/2026. | FR-013; BR-013; BR-011; DATA-003 |

## 6.4 BBA-180: US-004 - ==Cài đặt watermark trên ảnh tải về==

### User Story

==Là HQ Admin, tôi muốn bật / tắt watermark dạng chữ trên ảnh phụ huynh tải về, cho cả country hoặc cho từng centre, để ảnh của nhà trường khi được tải về luôn có tên nhà trường.==

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-014 | ==Hệ thống phải hiển thị cài đặt Watermark của từng centre gồm trạng thái, nội dung watermark, người đổi gần nhất và thời điểm.== |
| FR-015 | ==Hệ thống phải cho bật / tắt Watermark cho cả country hoặc cho từng centre của country; khi bật, người dùng nhập nội dung watermark.== |
| FR-016 | ==Hệ thống phải hiển thị ảnh xem trước có watermark theo nội dung đang nhập.== |
| FR-017 | ==Hệ thống phải hiển thị lịch sử thay đổi của cài đặt Watermark.== |
| FR-018 | ==Hệ thống phải cho xóa cài đặt Watermark của một hoặc nhiều centre.== |

### Functional Flow - Main

1\. ==HQ Admin mở Settings › Communication › Watermark. Hệ thống hiển thị trạng thái và nội dung watermark của từng centre (FR-014).==
2\. ==HQ Admin chọn country; chọn thêm centre khi cấu hình riêng cho centre. HQ Admin bật công tắc và nhập nội dung watermark. Hệ thống cập nhật ảnh xem trước theo nội dung đang nhập (FR-015, FR-016, BR-001, BR-015).==
3\. ==HQ Admin lưu. Hệ thống lưu giá trị cho các centre áp dụng và ghi lịch sử (FR-015, BR-004).==
4\. ==Phụ huynh tải ảnh của bài đăng ở centre đang bật Watermark. Hệ thống thêm nội dung watermark vào bản ảnh tải về; ảnh trong bài đăng giữ nguyên (BR-014).==

### Functional Flow - Alternative

1\. HQ Admin chỉ chọn country, không chọn centre. Hệ thống áp giá trị cho mọi centre của country đó (FR-015, BR-001).
2\. ==Cho phép tải ảnh của centre đang tắt. Phụ huynh không tải được ảnh; danh sách hiển thị Watermark của centre là không áp dụng (BR-016).==
3\. ==HQ Admin đổi nội dung watermark. Ảnh tải về sau thời điểm lưu dùng nội dung mới (FR-015, BR-014).==
4\. HQ Admin mở lịch sử. Hệ thống hiển thị các lần thay đổi, mới nhất trước (FR-017, BR-004).
5\. ==HQ Admin chọn xóa ở một dòng, hoặc chọn nhiều dòng rồi chọn Xoá. Hệ thống hiển thị hộp xác nhận. HQ Admin xác nhận; hệ thống xóa cài đặt của các centre đã chọn khỏi danh sách, centre theo mặc định của hệ thống; hệ thống ghi lịch sử (FR-018, BR-017, BR-004).==
6\. ==HQ Admin chọn Huỷ ở hộp xác nhận. Hệ thống đóng hộp xác nhận, không xóa (FR-018).==

### Functional Flow - Exceptions

1\. ==Bật Watermark nhưng chưa nhập nội dung. Hệ thống không lưu và báo lỗi (VAL-004).==
2\. Chưa chọn country, hoặc người dùng không có quyền với country, centre đã chọn. Hệ thống không lưu và báo lỗi (VAL-001).
3\. Người dùng không có quyền xóa cài đặt của centre đã chọn. Hệ thống không xóa và báo lỗi (VAL-002).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-014 | ==Watermark là nội dung chữ đặt ở góc dưới bên phải của bản ảnh phụ huynh tải về. Ảnh trong bài đăng và Gallery giữ nguyên, không có watermark. Watermark theo cài đặt của centre tại thời điểm phụ huynh tải ảnh, áp cho ảnh của mọi bài đăng.== |
| BR-015 | ==Khi bật Watermark, nội dung watermark bắt buộc nhập. Khi tắt, ảnh tải về không có watermark.== |
| BR-016 | ==Bật Watermark không bật Cho phép tải ảnh. Khi Cho phép tải ảnh của centre tắt, cài đặt Watermark được giữ nhưng không áp dụng.== |
| BR-017 | ==Khi xóa, hệ thống hỏi xác nhận trước. Sau khi xóa, cài đặt biến mất khỏi danh sách và cơ sở theo mặc định của hệ thống: Watermark tắt. Lịch sử ghi lại lần xóa này.== |
| BR-018 | Mỗi quốc gia chỉ được thiết lập chung cho tất cả cơ sở hoặc riêng cho từng cơ sở, không cho phép tạo trùng cài đặt đã có. |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-004 | ==Watermark bật nhưng nội dung watermark trống.== | ==Không lưu. Hiển thị “Nhập nội dung watermark.” dưới trường Nội dung watermark.== |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| ==BBA-180: UI-US-004-01 - Settings › Communication › Watermark== | ==Prototype: Sprint 6 › Communication settings › Watermark== |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Country | Chọn | Có | — | VAL-001; BR-001 | Chỉ country trong phạm vi người dùng. |
| Centre | Chọn nhiều | Không | Trống | VAL-001; BR-001 | Centre của country đã chọn. Để trống thì áp cho mọi centre của country. |
| ==Watermark== | Công tắc | — | Tắt | BR-015; BR-016 | ==Bật thì hiển thị trường Nội dung watermark và ảnh xem trước.== |
| ==Nội dung watermark== | ==Ô nhập chữ== | Có khi bật | ==Trống; gợi ý “e.g. Small Wonder Preschool”== | VAL-004; BR-015 | ==Ảnh xem trước cập nhật khi người dùng nhập.== |
| ==Xem trước== | ==Ảnh mẫu== | — | — | FR-016 | ==Hiển thị ảnh mẫu có nội dung watermark ở góc dưới bên phải.== |
| Lịch sử | Nút | — | — | FR-017; BR-004 | Mở danh sách các lần thay đổi, mới nhất trước. |
| Xoá | Mục trong menu của dòng; nút khi chọn nhiều dòng | — | — | FR-018; BR-017; VAL-002 | Mở hộp xác nhận “xóa cài đặt của {số} centre? Centre sẽ dùng giá trị mặc định.” với nút Huỷ, Xoá.  |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-004 | ==Lưu cài đặt Watermark theo centre: bật / tắt, nội dung watermark, người đổi, thời điểm. Khi xoá, bỏ giá trị do người dùng đặt của centre và dùng giá trị mặc định (BR-017). Ghi lịch sử theo BR-004; giá trị trong lịch sử gồm trạng thái và nội dung watermark.== |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-018 | ==Country Singapore có centre C1, C2, C3; Cho phép tải ảnh của C1 đang bật.== | ==HQ Admin chọn Singapore, không chọn centre, bật Watermark, nhập “Small Wonder Preschool” và lưu; phụ huynh của C1 tải ảnh của một bài đăng.== | ==C1, C2, C3 hiển thị Bật · Small Wonder Preschool; ảnh tải về có chữ “Small Wonder Preschool” ở góc dưới bên phải; ảnh trong bài đăng không có watermark; lịch sử có dòng thay đổi của từng centre.== | FR-014; FR-015; BR-001; BR-014; BR-004; DATA-004  |
| AC-019 | ==HQ Admin đang bật Watermark.== | ==Nhập “Small Wonder Tampines”.== | ==Ảnh xem trước hiển thị “Small Wonder Tampines” ở góc dưới bên phải ngay khi nhập.== | FR-016  |
| AC-020 | ==HQ Admin bật Watermark.== | ==Để trống nội dung watermark và lưu.== | ==Không lưu; hiển thị “Nhập nội dung watermark.”== | VAL-004; BR-015  |
| AC-021 | ==C2 bật Watermark; Cho phép tải ảnh của C2 tắt.== | ==Phụ huynh của C2 mở bài đăng; HQ Admin mở danh sách Watermark.== | ==Bài đăng không có chức năng tải ảnh; dòng C2 hiển thị Watermark không áp dụng, vẫn giữ nội dung đã lưu.== | BR-016  |
| AC-022 | ==C1 bật Watermark “Small Wonder Preschool” do HQ Admin đặt.== | ==HQ Admin đổi nội dung thành “Small Wonder Tampines” và lưu; phụ huynh của C1 tải lại ảnh.== | ==Ảnh tải về có chữ “Small Wonder Tampines”; lịch sử có dòng: giá trị cũ Bật · Small Wonder Preschool, giá trị mới Bật · Small Wonder Tampines.== | FR-015; FR-017; BR-014; BR-004  |
| AC-023 | ==C1 bật Watermark do HQ Admin đặt.== | ==HQ Admin chọn xóa ở dòng C1 và xác nhận; phụ huynh của C1 tải ảnh.== | ==Dòng C1 không còn trong danh sách; ảnh tải về không có watermark; lịch sử có dòng Xóa của C1.== | FR-018; BR-017; BR-004; DATA-004  |

## 6.5 BBA-180: US-005 - ==Nhận thông báo (Push notifications)==

### User Story

==Là phụ huynh, tôi muốn bật / tắt nhận thông báo và chọn nhận qua App hoặc qua Email, để nhận thông báo theo cách thuận tiện cho mình.==

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-019 | Parents App phải cho phụ huynh bật / tắt Nhận thông báo. |
| FR-020 | ==Khi Nhận thông báo bật, Parents App phải cho phụ huynh chọn kiểu nhận: App hoặc Email; chọn Email thì nhập email nhận thông báo.== |
| FR-021 | Parents App phải hiển thị số thông báo đã nhận chưa đọc khi phụ huynh mở app. |

### Functional Flow - Main

1\. ==Phụ huynh mở Cài đặt trên Parents App, bật / tắt Nhận thông báo (FR-019, BR-020).==
2\. ==Khi bật, phụ huynh chọn kiểu nhận App hoặc Email; chọn Email thì nhập email; phụ huynh lưu (FR-020, BR-022, BR-019).==
3\. ==Có thông báo mới khi Nhận thông báo tắt. Hệ thống không hiển thị thông báo trên màn hình điện thoại; thông báo có trong danh sách thông báo của Parents App (BR-020).==
4\. ==Phụ huynh mở Parents App. Hệ thống hiển thị số thông báo đã nhận chưa đọc (FR-021, BR-020).==

### Functional Flow - Alternative

1\. Phụ huynh tắt Nhận thông báo khi Nhận thông báo trong khoảng thời gian đang bật. Hệ thống tắt Nhận thông báo trong khoảng thời gian theo và giữ khoảng thời gian đã lưu (BR-021).
2\. ==Phụ huynh bật lại Nhận thông báo. Hệ thống đưa Nhận thông báo trong khoảng thời gian về trạng thái và các khung giờ trước khi tắt (BR-021).==
3\. ==Phụ huynh chọn kiểu nhận Email. Thông báo mới được gửi tới email phụ huynh đã nhập (FR-020, BR-022).==

### Functional Flow - Exceptions

1\. ==Phụ huynh chọn Email nhưng để trống email hoặc email sai định dạng. Hệ thống không lưu và báo lỗi (VAL-005).==

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-019 | ==Mỗi lần phụ huynh đổi cài đặt trên Parents App được ghi lịch sử gồm phụ huynh, cài đặt, giá trị cũ, giá trị mới và thời điểm.== |
| BR-020 | Nhận thông báo mặc định Bật. Khi tắt, thông báo không hiển thị trên màn hình điện thoại; thông báo vẫn có trong danh sách thông báo của Parents App và được tính vào số thông báo chưa đọc. |
| BR-021 | ==Khi phụ huynh tắt Nhận thông báo, Nhận thông báo trong khoảng thời gian tắt theo và không chỉnh được; hệ thống giữ các khung giờ đã lưu. Khi phụ huynh bật lại Nhận thông báo, Nhận thông báo trong khoảng thời gian trở về đúng trạng thái và các khung giờ trước khi tắt.== |
| BR-022 | ==Khi Nhận thông báo bật, phụ huynh chọn một kiểu nhận: App hoặc Email; mặc định App. App: thông báo hiển thị trên màn hình điện thoại. Email: thông báo được gửi tới email phụ huynh nhập; email bắt buộc nhập.== |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-005 | ==Kiểu nhận là Email nhưng email trống hoặc sai định dạng.== | ==Không lưu. Hiển thị lỗi dưới trường Email.== |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-180: UI-US-005-01 - Parents App › Cài đặt |  |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Nhận thông báo | Công tắc | — | Bật | BR-020; BR-021 | Tắt thì Nhận thông báo trong khoảng thời gian tắt theo và không chỉnh được. |
| ==Kiểu nhận== | Chọn một | Có khi bật | ==App== | BR-022 | ==App hoặc Email. Chọn Email thì hiển thị trường Email.== |
| ==Email== | ==Ô nhập email== | ==Có khi chọn Email== | Trống | VAL-005; BR-022 | —  |
| Số thông báo chưa đọc | Nhãn số | — | — | FR-021; BR-020 | Hiển thị khi phụ huynh mở Parents App. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-005 | ==Lưu Nhận thông báo theo phụ huynh: giá trị, kiểu nhận, email, thời điểm đổi. Ghi lịch sử theo BR-019.== |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-024 | Phụ huynh tắt Nhận thông báo; Parents App có 2 thông báo chưa đọc. | Centre gửi announcement; phụ huynh mở Parents App. | Announcement không hiển thị trên màn hình điện thoại; announcement có trong danh sách thông báo; số thông báo chưa đọc là 3. | FR-019; FR-021; BR-020; DATA-005 |
| AC-025 | ==Nhận thông báo trong khoảng thời gian đang bật, khung giờ 06:00–09:00.== | Phụ huynh tắt Nhận thông báo, rồi bật lại. | ==Khi tắt: Nhận thông báo trong khoảng thời gian tắt và không chỉnh được. Khi bật lại: Nhận thông báo trong khoảng thời gian bật, khung giờ 06:00–09:00.== | BR-021; BR-023  |
| AC-026 | ==Nhận thông báo đang bật, kiểu nhận App.== | ==Phụ huynh chọn Email, nhập email và lưu; centre gửi announcement.== | ==Announcement được gửi tới email đã nhập.== | FR-020; BR-022; DATA-005  |
| AC-027 | ==Phụ huynh chọn kiểu nhận Email.== | ==Để trống email và lưu.== | ==Không lưu; hiển thị lỗi dưới trường Email.== | VAL-005  |

## 6.6 BBA-180: US-006 - Nhận thông báo trong khoảng thời gian

### User Story

==Là phụ huynh, tôi muốn chọn các khung giờ thông báo không hiển thị trên màn hình điện thoại, để không bị làm phiền vào lúc đó.==

### Functional Requirements

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-022 | Parents App phải cho phụ huynh bật / tắt Nhận thông báo trong khoảng thời gian khi Nhận thông báo đang bật. |
| FR-023 | ==Parents App phải cho phụ huynh thêm một hoặc nhiều khung giờ, mỗi khung giờ có giờ bắt đầu, giờ kết thúc, và xóa khung giờ đã thêm.== |

### Functional Flow - Main

1\. Phụ huynh bật Nhận thông báo trong khoảng thời gian (FR-022, BR-023).
2\. ==Phụ huynh nhập giờ bắt đầu, giờ kết thúc của khung giờ và lưu (FR-023, BR-024, BR-019).==
3\. ==Có thông báo phát sinh trong một khung giờ đã lưu. Hệ thống không hiển thị thông báo trên màn hình điện thoại; thông báo có trong danh sách thông báo của Parents App (BR-025).==

### Functional Flow - Alternative

1\. ==Phụ huynh chọn thêm khung giờ, nhập giờ bắt đầu, giờ kết thúc của khung giờ mới và lưu (FR-023, BR-024).==
2\. ==Phụ huynh xóa một khung giờ và lưu. Khung giờ đó không còn áp dụng (FR-023).==
3\. ==Nhận thông báo đang tắt. Nhận thông báo trong khoảng thời gian tắt và không chỉnh được (FR-022, BR-021, BR-023).==

### Functional Flow - Exceptions

1\. ==Một khung giờ thiếu giờ bắt đầu, giờ kết thúc, hoặc giờ bắt đầu bằng giờ kết thúc. Hệ thống không lưu và báo lỗi (VAL-006).==

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-023 | Nhận thông báo trong khoảng thời gian mặc định Tắt; chỉ chỉnh được khi Nhận thông báo bật. |
| BR-024 | ==Phụ huynh tự nhập giờ bắt đầu, giờ kết thúc của từng khung giờ; không có khung giờ mặc định. Giờ bắt đầu sau giờ kết thúc được hiểu là kéo qua ngày hôm sau (ví dụ 21:00–07:00).== |
| BR-025 | ==Khi bật, thông báo phát sinh trong một khung giờ đã lưu không hiển thị trên màn hình điện thoại; thông báo vẫn có trong danh sách thông báo của Parents App và được tính vào số thông báo chưa đọc. Ngoài các khung giờ đã lưu, thông báo hiển thị theo Nhận thông báo.== |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-006 | ==Nhận thông báo trong khoảng thời gian bật nhưng một khung giờ thiếu giờ bắt đầu, giờ kết thúc, hoặc giờ bắt đầu bằng giờ kết thúc.== | Không lưu. Hiển thị lỗi dưới trường giờ.  |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-180: UI-US-005-01 - Parents App › Cài đặt |  |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Nhận thông báo trong khoảng thời gian | Công tắc | — | Tắt | BR-021; BR-023 | Không chỉnh được khi Nhận thông báo tắt. |
| ==Khung giờ== | ==Danh sách== | Có khi bật | ==Một khung giờ trống== | BR-024 | ==Mỗi dòng có Giờ bắt đầu, Giờ kết thúc và nút xóa khung giờ.== |
| Giờ bắt đầu / Giờ kết thúc | Chọn giờ | Có khi bật | Trống | VAL-006; BR-024 | —  |
| ==Thêm khung giờ== | Nút | — | — | FR-023 | ==Thêm một dòng khung giờ mới.== |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-006 | ==Lưu Nhận thông báo trong khoảng thời gian theo phụ huynh: bật / tắt, các khung giờ (giờ bắt đầu, giờ kết thúc), thời điểm đổi. Giữ các khung giờ đã lưu khi Nhận thông báo tắt (BR-021). Ghi lịch sử theo BR-019.== |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-028 | Nhận thông báo đang bật. | ==Phụ huynh bật Nhận thông báo trong khoảng thời gian, nhập khung giờ 12:00–13:30, chọn Thêm khung giờ, nhập 21:00–07:00 và lưu.== | ==Hai khung giờ 12:00–13:30 và 21:00–07:00 được lưu; không có khung giờ Sáng, Trưa, Chiều.== | FR-023; BR-024  |
| AC-029 | ==Phụ huynh thêm khung giờ 06:00–09:00 và lưu.== | Có thông báo lúc 07:30 và lúc 09:30. | Thông báo 07:30 không hiển thị trên màn hình điện thoại, có trong danh sách thông báo; thông báo 09:30 hiển thị trên màn hình điện thoại. | FR-022; FR-023; BR-025; DATA-006  |
| AC-030 | ==Phụ huynh thêm khung giờ 21:00–07:00 và lưu.== | Có thông báo lúc 22:30. | Thông báo không hiển thị trên màn hình điện thoại, có trong danh sách thông báo. | BR-024; BR-025  |
| AC-031 | ==Phụ huynh thêm khung giờ.== | Nhập giờ bắt đầu 21:00, giờ kết thúc 21:00 và lưu. | Không lưu; hiển thị lỗi dưới trường giờ. | VAL-006  |

# 7. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRS này |
|---|---|
| Bài đăng | Class update, ảnh Gallery hoặc announcement gửi phụ huynh trên Parents App. |
| Ngày bật | Ngày cài đặt Cho phép tải ảnh hoặc Cho phép thích bài đăng của centre được bật gần nhất. |
| Link chia sẻ | Link nhà trường gửi tới phụ huynh hoặc giáo viên: link tải về, link bài đăng hoặc link khác. |
| Thời điểm chia sẻ | Thời điểm hệ thống tạo link để nhà trường gửi tới phụ huynh hoặc giáo viên; thời hạn hiệu lực link tính từ thời điểm này. |
| Nhận thông báo trong khoảng thời gian | ==Các khung giờ phụ huynh tự chọn để thông báo không hiển thị trên màn hình điện thoại; thông báo vẫn có trong Parents App.== |
| ==Watermark== | ==Nội dung chữ thêm vào bản ảnh phụ huynh tải về; ảnh trong bài đăng không thay đổi.== |

# 8. Phụ lục

## 8.1 Danh mục cài đặt

| Cài đặt | Nơi cài đặt | Kiểu | Mặc định |
|---|---|---|---|
| Cho phép tải ảnh | Web, theo country / centre | Công tắc | Không cho phép |
| Cho phép thích bài đăng | Web, theo country / centre | Công tắc | Không cho phép |
| Thời hạn hiệu lực link | Web, theo country / centre | Ô nhập số + đơn vị Giờ / Ngày | 7 Ngày |
| ==Watermark== | Web, theo country / centre | ==Công tắc + nội dung watermark== | Tắt  |
| Nhận thông báo | Parents App, theo phụ huynh | ==Công tắc + kiểu nhận App / Email + email== | ==Bật, App== |
| Nhận thông báo trong khoảng thời gian | Parents App, theo phụ huynh | ==Công tắc + danh sách khung giờ (giờ bắt đầu / kết thúc)== | Tắt  |
