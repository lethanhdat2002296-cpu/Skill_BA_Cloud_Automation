**[FRS-S6-08] Cài đặt trao đổi và chia sẻ nội dung đa phương tiện**

Dự án: Busy Bees Asia SMS     Module: Parent communication › Communication settings & events
Tính năng: BBA-180 · 3.8.4.01 Communication settings (media sharing, centre & country)

Mã tài liệu: FRS-S6-08_BBA-180
Phiên bản: 0.1     Trạng thái: Chờ xác nhận     Ngày: 14/12/2026

Người soạn: Business Analysis     Người duyệt: Hai Nguyen     Xác nhận: BBA

# 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 14/12/2026 | Business Analysis | Tạo tài liệu. Sửa theo review 14/12/2026: Các item liên quan theo file kế hoạch S6; định dạng theo mẫu FRS. Bỏ: các item ngoài Sprint 6. | Chờ xác nhận |

# 2. Mục tiêu và bối cảnh

==Mỗi country và centre của BBA có cách chia sẻ nội dung với phụ huynh khác nhau. BBA-180 cho HQ Admin cấu hình trên web các cài đặt về bài đăng gửi phụ huynh: phụ huynh có được tải ảnh không, có được chia sẻ link ảnh không và link có hiệu lực bao lâu, phụ huynh có được thích bài đăng không. Mỗi cài đặt là công tắc bật / tắt hoặc ô nhập giá trị. Cài đặt bật / tắt áp theo ngày đăng bài: bài đăng trong thời gian cài đặt bật thì được dùng chức năng, kể cả sau khi cài đặt tắt. Mọi thay đổi cài đặt được ghi lịch sử.==

==Trên Parents App, phụ huynh tự cài đặt cho tài khoản của mình: cho phép sử dụng hình ảnh của trẻ, nhận thông báo và khung giờ không nhận thông báo.==

# 3. Phạm vi

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| ==Web: xem và chỉnh cài đặt trao đổi theo country / centre; cài đặt dạng công tắc hoặc ô nhập giá trị; hiệu lực theo ngày đăng bài; lịch sử thay đổi. Cài đặt cho phép phụ huynh tải ảnh. Cài đặt chia sẻ link ảnh (link tải về, link xem) và thời hạn hiệu lực của link. Cài đặt cho phép phụ huynh thích bài đăng. Parents App: phụ huynh bật / tắt cho phép sử dụng hình ảnh của trẻ, nhận thông báo, khung giờ không nhận thông báo.== | ==Người được đăng bài và duyệt bài trước khi đăng. Watermark ảnh. Giới hạn video và tệp đính kèm. Danh mục announcement, inquiry. Giờ hoạt động, trả lời tự động ngoài giờ. Cảnh báo School Admin. Đăng class update, Gallery, announcement, message. Phân quyền vai trò (Roles & permissions). Màn cài đặt trên Centre Director App.== |

## Các item liên quan

| Mã item / Tính năng | Tên yêu cầu | Liên quan tới BBA-180 |
|---|---|---|
| — | — | Kế hoạch S6 không có item cần rà soát trước cho BBA-180. |

# 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
|  HQ Admin | ==Mọi country, centre.== | ==Xem và chỉnh mọi cài đặt trao đổi trên web; xem lịch sử thay đổi.== |
|  Centre Director | Centre của mình. | ==Xem cài đặt của centre; chỉnh cài đặt cấp centre được cấp quyền.== |
|  Parent (Parents App) | Tài khoản của mình. | ==Tải ảnh, chia sẻ link, thích bài đăng theo cài đặt của centre; bật / tắt cài đặt cá nhân trên Parents App.== |
| ==Teacher== | ==Lớp của mình.== | ==Gắn trẻ vào bài đăng theo cài đặt cho phép sử dụng hình ảnh của phụ huynh.== |
|  Hệ thống | Mọi centre. | ==Tính giá trị cài đặt cho từng bài đăng theo ngày đăng, áp cài đặt cho Parents App, ghi lịch sử.== |

# 5. Tổng quan và phân rã tính năng

| **Module** | **Tính năng** | **Mô tả** | **User Story** |
|---|---|---|---|
|  **Communication settings** | ==Xem và chỉnh cài đặt== | ==Danh sách cài đặt dạng công tắc hoặc ô nhập; giá trị theo country / centre; hiệu lực theo ngày đăng bài; lịch sử thay đổi.== | US-001 · BBA-180  |
|  **Communication settings** | ==Tải ảnh và chia sẻ link== | ==Cho phép tải ảnh; cho phép chia sẻ link tải về hoặc link xem; thời hạn hiệu lực của link.== | US-002 · BBA-180  |
|  **Communication settings** | ==Thích bài đăng== | ==Cho phép phụ huynh thích bài đăng.== | US-003 · BBA-180  |
| ==**Parents App**== | ==Cài đặt của phụ huynh== | ==Cho phép sử dụng hình ảnh của trẻ, nhận thông báo, khung giờ không nhận thông báo.== | US-004 · BBA-180  |

# 6. Yêu cầu chức năng theo User Story

## 6.1 BBA-180: US-001 - ==Xem và chỉnh cài đặt trao đổi==

### User Story

==Là HQ Admin, tôi muốn xem và đổi các cài đặt trao đổi với phụ huynh theo country hoặc centre, biết cài đặt áp cho bài đăng nào và xem lại ai đã đổi gì, để mỗi nơi chạy đúng quy định của mình.==

### Functional Requirements
| FR ID | Yêu cầu chức năng |
|---|---|
|  FR-001 | ==Hệ thống phải hiển thị danh sách cài đặt trao đổi, mỗi cài đặt gồm tên, kiểu (công tắc hoặc ô nhập giá trị), giá trị hiện tại theo country / centre, người đổi gần nhất và thời điểm.== |
|  FR-002 | ==Hệ thống phải cho đổi giá trị cài đặt theo country hoặc centre được chọn.== |
|  FR-003 | ==Hệ thống phải hiển thị lịch sử thay đổi của từng cài đặt.== |

### Functional Flow - Main
1\. ==HQ Admin mở Settings › Communication. Hệ thống hiển thị danh sách cài đặt và giá trị hiện tại (FR-001).==

2\. ==HQ Admin chọn country hoặc centre, bật / tắt công tắc hoặc nhập giá trị mới, rồi lưu (FR-002, BR-001, BR-002).==

3\. ==Hệ thống lưu giá trị mới, ghi ngày hiệu lực là ngày lưu và ghi lịch sử (FR-002, BR-003, BR-004).==

4\. ==HQ Admin mở lịch sử của một cài đặt. Hệ thống hiển thị các lần thay đổi, mới nhất trước (FR-003, BR-004).==

### Functional Flow - Alternative
1\. ==Centre có giá trị riêng. Giá trị của centre thay giá trị của country cho centre đó; centre không có giá trị riêng dùng giá trị của country (FR-002, BR-001).==

### Functional Flow - Exceptions
1\. ==Giá trị nhập không hợp lệ hoặc người dùng không có quyền với country, centre đã chọn. Hệ thống không lưu và báo lỗi (VAL-001).==

### Business Rules
| BR ID | Quy tắc |
|---|---|
|  BR-001 | ==Cài đặt đặt theo country; centre có thể đặt giá trị riêng. Centre không có giá trị riêng dùng giá trị của country.== |
|  BR-002 | ==Mỗi cài đặt có một kiểu: công tắc bật / tắt, hoặc ô nhập giá trị (ví dụ số ngày).== |
|  BR-003 | ==Cài đặt bật / tắt áp theo ngày đăng bài. Mỗi lần đổi, giá trị mới có hiệu lực từ ngày lưu. Bài đăng dùng giá trị đang hiệu lực tại ngày đăng bài và giữ giá trị đó khi cài đặt đổi sau này. Ví dụ: cho phép tải ảnh bật từ 21/12/2026, tắt từ 25/12/2026; bài đăng từ 21/12 đến 24/12 vẫn tải được ảnh; bài đăng từ 25/12 trở đi không tải được.== |
|  BR-004 | ==Mỗi lần đổi cài đặt được ghi lịch sử gồm cài đặt, country / centre, giá trị cũ, giá trị mới, ngày hiệu lực, người đổi và thời điểm. Lịch sử chỉ xem, không sửa, không xoá.== |

### Validation Rules
| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
|  VAL-001 | ==Giá trị sai kiểu hoặc ngoài miền cho phép; người dùng không có quyền với country, centre đã chọn.== | Không lưu. Hiển thị lỗi dưới trường giá trị.  |

### UI References
| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
|  BBA-180: UI-US-001-01 - Settings › Communication |   |

### UI Components / Field Specification
| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
|  Danh sách cài đặt | Bảng | — | — | FR-001 | ==Tên, kiểu, giá trị hiện tại, người đổi gần nhất, thời điểm.== |
| ==Country / Centre== | Chọn | Có | — | ==BR-001, VAL-001== | ==Chỉ country, centre trong phạm vi người dùng.== |
| ==Giá trị== | ==Công tắc hoặc ô nhập theo kiểu cài đặt== | Có | Giá trị hiện tại | ==BR-002, VAL-001== | —  |
| ==Lịch sử== | Nút | — | — | ==FR-003, BR-004== | ==Mở danh sách các lần thay đổi, mới nhất trước.== |

### Data and Audit
| ID | Yêu cầu |
|---|---|
|  DATA-001 | ==Lưu cài đặt theo country / centre: khoá cài đặt, kiểu, giá trị, ngày hiệu lực, người đổi, thời điểm. Giữ mọi giá trị cũ với ngày hiệu lực để tính giá trị cho từng bài đăng. Ghi lịch sử theo BR-004.== |

### Acceptance Criteria
| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
|  AC-001 | ==Country Singapore đặt cho phép tải ảnh = Bật; centre C1 không có giá trị riêng; centre C2 đặt Tắt.== | ==Mở Settings › Communication.== | ==C1 hiển thị Bật; C2 hiển thị Tắt.== | FR-001, BR-001, DATA-001  |
|  AC-002 | ==Cho phép tải ảnh của centre C1 = Tắt.== | ==Ngày 21/12/2026, HQ Admin bật cho phép tải ảnh của C1 và lưu.== | ==Giá trị Bật có hiệu lực từ 21/12/2026; lịch sử có dòng: giá trị cũ Tắt, giá trị mới Bật, ngày hiệu lực, người đổi, thời điểm.== | ==FR-002, BR-003, BR-004== |
|  AC-003 | ==Centre Director centre C1 không được cấp quyền cài đặt cấp centre.== | ==Đổi cài đặt của C1.== | Không lưu và hiển thị lỗi quyền. | VAL-001  |
|  AC-004 | ==Cài đặt hạn link của C1 đã đổi 2 lần.== | ==Mở lịch sử.== | ==Hiển thị 2 dòng, mới nhất trước; không có nút sửa, xoá.== | ==FR-003, BR-002, BR-004== |

## 6.2 BBA-180: US-002 - ==Cài đặt tải ảnh và chia sẻ link==

### User Story

==Là HQ Admin, tôi muốn đặt phụ huynh có được tải ảnh, có được chia sẻ link ảnh không và link có hiệu lực bao lâu, để ảnh của trẻ được chia sẻ đúng quy định.==

### Functional Requirements
| FR ID | Yêu cầu chức năng |
|---|---|
|  FR-004 | ==Hệ thống phải cho bật / tắt việc phụ huynh tải ảnh của bài đăng.== |
|  FR-005 | ==Hệ thống phải cho bật / tắt việc phụ huynh chia sẻ link ảnh, chọn loại link được chia sẻ (link tải về, link xem) và nhập thời hạn hiệu lực của link theo số ngày.== |

### Functional Flow - Main
1\. ==HQ Admin mở cài đặt tải ảnh và chia sẻ link, chọn country hoặc centre (FR-004, FR-005).==

2\. ==HQ Admin bật / tắt Cho phép tải ảnh, bật / tắt Cho phép chia sẻ link, chọn loại link và nhập thời hạn hiệu lực, rồi lưu (FR-004, FR-005, BR-005, BR-006).==

3\. ==Hệ thống lưu theo US-001. Bài đăng từ ngày hiệu lực dùng giá trị mới (BR-003).==

### Functional Flow - Alternative
1\. ==Phụ huynh mở bài đăng được tải ảnh. Parents App hiển thị chức năng tải ảnh (FR-004, BR-005).==

2\. ==Phụ huynh tạo link chia sẻ ảnh của bài đăng được chia sẻ link. Hệ thống tạo link theo loại đã chọn, có hiệu lực tới hết số ngày đã đặt tính từ ngày tạo link (FR-005, BR-006).==

3\. ==Người nhận mở link đã hết hạn. Hệ thống hiển thị "Link đã hết hạn." (BR-006).==

### Functional Flow - Exceptions
1\. ==Thời hạn hiệu lực không phải số nguyên dương, hoặc bật chia sẻ link nhưng không chọn loại link. Hệ thống không lưu và báo lỗi (VAL-002).==

### Business Rules
| BR ID | Quy tắc |
|---|---|
|  BR-005 | ==Phụ huynh chỉ tải được ảnh của bài đăng có ngày đăng nằm trong thời gian Cho phép tải ảnh bật (BR-003). Bài đăng khác không hiển thị chức năng tải ảnh.== |
|  BR-006 | ==Phụ huynh chỉ tạo được link chia sẻ ảnh của bài đăng có ngày đăng nằm trong thời gian Cho phép chia sẻ link bật (BR-003). Link tải về cho phép người nhận tải ảnh; link xem chỉ cho xem ảnh. Link có hiệu lực theo thời hạn đang đặt tại ngày tạo link; hết hạn thì link không mở được.== |

### Validation Rules
| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
|  VAL-002 | ==Thời hạn hiệu lực không phải số nguyên dương; bật chia sẻ link nhưng không chọn loại link nào.== | ==Không lưu. Hiển thị "Nhập số lớn hơn 0." hoặc "Chọn ít nhất một loại link."== |

### UI References
| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| ==BBA-180: UI-US-002-01 - Tải ảnh và chia sẻ link== |   |

### UI Components / Field Specification
| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| ==Cho phép tải ảnh== | Công tắc | — | Bật | ==BR-003, BR-005== | ==Áp cho bài đăng từ ngày hiệu lực.== |
| ==Cho phép chia sẻ link== | Công tắc | — | Bật | ==BR-003, BR-006== | ==Áp cho bài đăng từ ngày hiệu lực.== |
| ==Loại link== | Chọn nhiều | ==Có khi chia sẻ link bật== | ==Link tải về, Link xem== | ==VAL-002, BR-006== | ==Ẩn khi chia sẻ link tắt.== |
| ==Thời hạn hiệu lực link (ngày)== | ==Ô nhập số== | ==Có khi chia sẻ link bật== | 7 | ==VAL-002, BR-006== | ==Tính từ ngày tạo link.== |

### Data and Audit
| ID | Yêu cầu |
|---|---|
|  DATA-002 | ==Lưu các cài đặt tải ảnh và chia sẻ link như DATA-001. Với mỗi link chia sẻ: bài đăng, loại link, người tạo, ngày tạo, ngày hết hạn.== |

### Acceptance Criteria
| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
|  AC-005 | ==Centre C1: Cho phép tải ảnh bật từ 21/12/2026, tắt từ 25/12/2026. Có bài đăng ngày 20/12, 22/12, 24/12, 25/12, 26/12.== | ==Phụ huynh C1 mở từng bài đăng ngày 27/12.== | ==Bài 22/12 và 24/12 có chức năng tải ảnh; bài 20/12, 25/12 và 26/12 không có.== | ==FR-004, BR-003, BR-005, DATA-002== |
|  AC-006 | ==Centre C1: chia sẻ link bật, loại link = Link xem, thời hạn 7 ngày.== | ==Phụ huynh tạo link ngày 01/1 và người nhận mở link ngày 05/1, rồi ngày 09/1.== | ==Ngày 05/1 người nhận xem được ảnh, không có chức năng tải; ngày 09/1 hiển thị "Link đã hết hạn."== | ==FR-005, BR-006== |
|  AC-007 | ==Centre C1: chia sẻ link tắt từ 25/12.== | ==Phụ huynh mở bài đăng ngày 26/12 và bài đăng ngày 23/12 (khi chia sẻ link đang bật).== | ==Bài 26/12 không có chức năng chia sẻ link; bài 23/12 vẫn tạo được link.== | ==FR-005, BR-003, BR-006== |
|  AC-008 | ==HQ Admin bật chia sẻ link.== | ==Nhập thời hạn 0, bỏ chọn mọi loại link, rồi lưu.== | ==Không lưu; hiển thị "Nhập số lớn hơn 0." và "Chọn ít nhất một loại link."== | VAL-002  |

## 6.3 BBA-180: US-003 - ==Cài đặt thích bài đăng==

### User Story

==Là HQ Admin, tôi muốn đặt phụ huynh có được thích bài đăng hay không, để trao đổi với phụ huynh đúng thói quen từng country và centre.==

### Functional Requirements
| FR ID | Yêu cầu chức năng |
|---|---|
|  FR-006 | ==Hệ thống phải cho bật / tắt việc phụ huynh thích bài đăng.== |

### Functional Flow - Main
1\. ==HQ Admin chọn country hoặc centre, bật / tắt Cho phép thích bài đăng và lưu (FR-006, BR-007).==

2\. ==Hệ thống lưu theo US-001. Bài đăng từ ngày hiệu lực dùng giá trị mới (BR-003).==

### Functional Flow - Alternative
1\. ==Phụ huynh mở bài đăng được thích. Parents App hiển thị nút thích và số lượt thích (FR-006, BR-007).==

### Functional Flow - Exceptions
1\. ==Người dùng không có quyền với country, centre đã chọn. Hệ thống không lưu và báo lỗi (VAL-001).==

### Business Rules
| BR ID | Quy tắc |
|---|---|
|  BR-007 | ==Phụ huynh chỉ thích được bài đăng có ngày đăng nằm trong thời gian Cho phép thích bài đăng bật (BR-003). Bài đăng khác không hiển thị nút thích. Lượt thích đã có được giữ nguyên khi cài đặt tắt.== |

### UI References
| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| ==BBA-180: UI-US-003-01 - Thích bài đăng== |   |

### UI Components / Field Specification
| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| ==Cho phép thích bài đăng== | Công tắc | — | Bật | ==BR-003, BR-007== | ==Áp cho bài đăng từ ngày hiệu lực.== |

### Data and Audit
| ID | Yêu cầu |
|---|---|
|  DATA-003 | ==Lưu cài đặt thích bài đăng như DATA-001. Lưu lượt thích: bài đăng, phụ huynh, thời điểm.== |

### Acceptance Criteria
| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
|  AC-009 | ==Centre C1: Cho phép thích bài đăng tắt từ 25/12. Bài đăng ngày 23/12 có 3 lượt thích.== | ==Phụ huynh mở bài 23/12 và bài 26/12.== | ==Bài 23/12 có nút thích và 3 lượt thích; bài 26/12 không có nút thích.== | ==FR-006, BR-003, BR-007, DATA-003== |

## 6.4 BBA-180: US-004 - ==Cài đặt của phụ huynh trên Parents App==

### User Story

==Là phụ huynh, tôi muốn tự chọn cho phép sử dụng hình ảnh của con, có nhận thông báo hay không và khung giờ không nhận thông báo, để kiểm soát hình ảnh của con và không bị làm phiền.==

### Functional Requirements
| FR ID | Yêu cầu chức năng |
|---|---|
|  FR-007 | ==Parents App phải cho phụ huynh bật / tắt cho phép sử dụng hình ảnh của từng trẻ.== |
|  FR-008 | ==Parents App phải cho phụ huynh bật / tắt nhận thông báo.== |
|  FR-009 | ==Parents App phải cho phụ huynh bật / tắt khung giờ không nhận thông báo và nhập giờ bắt đầu, giờ kết thúc.== |

### Functional Flow - Main
1\. ==Phụ huynh mở Cài đặt trên Parents App. Hệ thống hiển thị ba cài đặt với giá trị hiện tại (FR-007, FR-008, FR-009).==

2\. ==Phụ huynh bật / tắt cài đặt hoặc nhập khung giờ, rồi lưu. Hệ thống áp giá trị mới từ thời điểm lưu và ghi lịch sử (BR-008, BR-009, BR-010, BR-011).==

### Functional Flow - Alternative
1\. ==Phụ huynh tắt cho phép sử dụng hình ảnh của trẻ. Từ thời điểm đó, Teacher không gắn được trẻ vào bài đăng mới; bài đăng đã có giữ nguyên (FR-007, BR-008).==

2\. ==Thông báo phát sinh trong khung giờ không nhận thông báo. Hệ thống không gửi push; thông báo vẫn có trong danh sách thông báo của Parents App (FR-009, BR-010).==

### Functional Flow - Exceptions
1\. ==Giờ bắt đầu bằng giờ kết thúc. Hệ thống không lưu và báo lỗi (VAL-003).==

### Business Rules
| BR ID | Quy tắc |
|---|---|
|  BR-008 | ==Cho phép sử dụng hình ảnh đặt theo từng trẻ, mặc định bật. Khi tắt, Teacher không gắn được trẻ vào bài đăng mới và hệ thống hiển thị lý do; bài đăng trước thời điểm tắt giữ nguyên.== |
|  BR-009 | ==Nhận thông báo mặc định bật. Khi tắt, Parents App không gửi push cho phụ huynh; thông báo vẫn có trong danh sách thông báo.== |
|  BR-010 | ==Khung giờ không nhận thông báo mặc định tắt. Khi bật, thông báo phát sinh trong khung giờ không gửi push; thông báo vẫn có trong danh sách thông báo. Khung giờ có giờ bắt đầu sau giờ kết thúc được hiểu là kéo qua ngày hôm sau (ví dụ 21:00–07:00).== |
|  BR-011 | ==Mỗi lần phụ huynh đổi cài đặt được ghi lịch sử gồm phụ huynh, trẻ (với cài đặt hình ảnh), cài đặt, giá trị cũ, giá trị mới và thời điểm.== |

### Validation Rules
| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
|  VAL-003 | ==Khung giờ không nhận thông báo bật nhưng thiếu giờ bắt đầu, giờ kết thúc, hoặc giờ bắt đầu bằng giờ kết thúc.== | ==Không lưu. Hiển thị lỗi dưới trường giờ.== |

### UI References
| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| ==BBA-180: UI-US-004-01 - Parents App › Cài đặt== |   |

### UI Components / Field Specification
| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| ==Cho phép sử dụng hình ảnh của trẻ== | ==Công tắc theo từng trẻ== | — | Bật | BR-008 | —  |
| ==Nhận thông báo== | Công tắc | — | Bật | BR-009 | —  |
| ==Khung giờ không nhận thông báo== | Công tắc | — | Tắt | BR-010 | ==Bật thì hiện ô giờ bắt đầu, giờ kết thúc.== |
| ==Giờ bắt đầu / Giờ kết thúc== | ==Chọn giờ== | ==Có khi khung giờ bật== | — | ==VAL-003, BR-010== | —  |

### Data and Audit
| ID | Yêu cầu |
|---|---|
|  DATA-004 | ==Lưu cài đặt của phụ huynh: cho phép sử dụng hình ảnh theo trẻ, nhận thông báo, khung giờ không nhận thông báo (bật / tắt, giờ bắt đầu, giờ kết thúc), thời điểm đổi. Ghi lịch sử theo BR-011.== |

### Acceptance Criteria
| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
|  AC-010 | ==Phụ huynh của Mia tắt cho phép sử dụng hình ảnh của Mia lúc 10:00 ngày 22/12. Mia có trong bài đăng ngày 20/12.== | ==Teacher tạo bài đăng mới ngày 22/12 lúc 11:00 và chọn Mia.== | ==Không gắn được Mia, hệ thống hiển thị lý do; bài 20/12 giữ nguyên.== | ==FR-007, BR-008, BR-011, DATA-004== |
|  AC-011 | ==Phụ huynh tắt Nhận thông báo.== | ==Centre gửi announcement.== | ==Phụ huynh không nhận push; announcement có trong danh sách thông báo.== | ==FR-008, BR-009== |
|  AC-012 | ==Phụ huynh bật khung giờ không nhận thông báo 21:00–07:00.== | ==Có thông báo lúc 22:30 và lúc 08:00.== | ==Thông báo 22:30 không gửi push, vẫn có trong danh sách thông báo; thông báo 08:00 gửi push.== | ==FR-009, BR-010== |
|  AC-013 | ==Phụ huynh bật khung giờ không nhận thông báo.== | ==Nhập giờ bắt đầu 21:00, giờ kết thúc 21:00 và lưu.== | ==Không lưu và báo lỗi dưới trường giờ.== | VAL-003  |

# 7. ==Thuật ngữ==

| Thuật ngữ | Định nghĩa trong FRS này |
|---|---|
| ==Bài đăng== | ==Class update, ảnh Gallery hoặc announcement gửi phụ huynh trên Parents App.== |
| ==Ngày hiệu lực== | ==Ngày giá trị cài đặt bắt đầu áp dụng; là ngày lưu thay đổi.== |
| ==Link tải về== | ==Link chia sẻ cho phép người nhận tải ảnh.== |
| ==Link xem== | ==Link chia sẻ chỉ cho người nhận xem ảnh.== |
| ==Khung giờ không nhận thông báo== | ==Khoảng giờ phụ huynh chọn để không nhận push; thông báo vẫn có trong danh sách thông báo.== |

# 8. ==Phụ lục==

## 8.1 ==Danh mục cài đặt==

|  Cài đặt | ==Nơi cài đặt== | Kiểu | Mặc định  |
|---|---|---|---|
| ==Cho phép tải ảnh== | ==Web, theo country / centre== | Công tắc | Bật  |
| ==Cho phép chia sẻ link== | ==Web, theo country / centre== | Công tắc | Bật  |
| ==Loại link== | ==Web, theo country / centre== | Chọn nhiều | ==Link tải về, Link xem== |
| ==Thời hạn hiệu lực link (ngày)== | ==Web, theo country / centre== | ==Ô nhập số== | 7  |
| ==Cho phép thích bài đăng== | ==Web, theo country / centre== | Công tắc | Bật  |
| ==Cho phép sử dụng hình ảnh của trẻ== | ==Parents App, theo trẻ== | Công tắc | Bật  |
| ==Nhận thông báo== | ==Parents App, theo phụ huynh== | Công tắc | Bật  |
| ==Khung giờ không nhận thông báo== | ==Parents App, theo phụ huynh== | ==Công tắc + giờ bắt đầu / kết thúc== | Tắt  |
