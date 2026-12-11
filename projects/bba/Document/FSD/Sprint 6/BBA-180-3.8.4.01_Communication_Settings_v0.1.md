**Cài đặt trao đổi và chia sẻ nội dung đa phương tiện**

Dự án: Busy Bees Asia SMS · Module: Parent communication › Communication settings & events

Tính năng: BBA-180 · 3.8.4.01 Communication settings (media sharing, centre & country)

Mã tài liệu: BBA-180-3.8.4.01_Communication_Settings

Phiên bản: 0.1 · Trạng thái: Chờ xác nhận · Ngày: 11/12/2026

Người soạn: Business Analysis · Người duyệt: HaiNguyen · Xác nhận: BBA

# 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 11/12/2026 | Business Analysis | Tạo tài liệu | Chờ xác nhận |

# 2. Mục tiêu và bối cảnh

Mỗi country và centre của BBA có cách trao đổi với phụ huynh khác nhau: ai được đăng bài, phụ huynh có được tải ảnh không, ảnh tải về có watermark không, phụ huynh được thả reaction hay không, danh mục nào được dùng và giờ nào không gửi thông báo. BBA-180 gom các giá trị này thành cài đặt theo country / centre, dùng cơ chế cài đặt chung của SMS: kế thừa từ country xuống brand, cluster, centre; cấp dưới ghi đè được; xem tác động trước khi lưu; ghi lịch sử (SRS Administration 4.1).

Các module dùng cài đặt: Communication (announcement, message, notification), Learning (class update, Gallery) và Parents App.

# 3. Phạm vi

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Xem và chỉnh cài đặt truyền thông theo country / brand / cluster / centre: kế thừa, ghi đè, bỏ ghi đè, xem tác động, xác nhận giá trị mặc định, lịch sử, xuất. Cài đặt người được đăng class update và announcement. Cài đặt chia sẻ media: phụ huynh tải ảnh, hạn link tải, watermark, giới hạn video và tệp đính kèm, duyệt class update trước khi đăng. Cài đặt reaction, danh mục, giờ yên lặng, nhóm thông báo mặc định, cảnh báo School Admin Malaysia. | Quy trình duyệt / từ chối ảnh (BBA-211, Sprint 7). Màn cài đặt trên Centre Director App (BBA-237). Đăng class update, Gallery, announcement, message (SRS Learning, SRS Communication). Phân quyền vai trò (Roles & permissions, SRS Administration 2). Media consent của trẻ (Communication › Surveys & consents). Cấu hình quy trình BPMN gửi thông báo (BBA-39). |

## Các item liên quan

| Mã item / Tính năng | Tên yêu cầu | Liên quan tới BBA-180 |
|---|---|---|
| BBA-211 · 3.4.1.01 | Photo approval – approve / reject | Dùng cài đặt duyệt class update trước khi đăng của tài liệu này. Cần BBA-180 trước. |
| BBA-237 · 4.3.1.10 | Settings: who can approve, photo approval toggle | Centre Director bật / tắt duyệt ảnh trên app, dùng cùng giá trị cài đặt. |
| BBA-545 | BBA input: Class updates and photo sharing settings | Khách chưa trả lời: ai được đăng class update; ảnh tải về có watermark không. |
| BBA-491 | BBA input: Notification rules (quiet hours, email fallback) | Giờ hoạt động Mon–Fri 07:00–19:00; auto-reply ngoài giờ; quiet hours cấu hình trong BPMN theo brand / centre. |
| BBA-53 · 1.5.5.01 | BBA approval flows configuration | Luồng duyệt dùng chung, gồm luồng photo. |
| SRS Administration 4.1 | Settings by level | Cơ chế kế thừa, ghi đè, tác động, lịch sử (BR-ADM-035 → BR-ADM-037). |

# 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| HQ Admin | Mọi country, brand, cluster, centre. | Xem và chỉnh mọi cài đặt; quản lý danh mục; đặt nhóm thông báo mặc định. |
| HQ Ops / Head of Brand, District Manager, Operations Manager | Cluster và centre trong phạm vi. | Chỉnh cài đặt được cấp quyền. |
| Centre Director | Centre của mình. | Chỉnh cài đặt cấp centre được cấp quyền, gồm công tắc duyệt ảnh (SRS Centre Director App 8). |
| Parent (Parents App) | Tài khoản của mình. | Bật / tắt từng nhóm thông báo. |
| Hệ thống | Mọi centre. | Tính giá trị hiệu lực theo kế thừa, áp cài đặt cho các module, ghi lịch sử. |

# 5. Tổng quan và phân rã tính năng

| **Module** | **Tính năng** | **Mô tả** | **User Story** |
|---|---|---|---|
| **Communication settings** | Xem và chỉnh cài đặt theo cấp | Kế thừa country → brand → cluster → centre, ghi đè, tác động, lịch sử. | US-001 · BBA-180 |
| **Communication settings** | Người được đăng | Ai được đăng class update và announcement; duyệt trước khi đăng. | US-002 · BBA-180 |
| **Communication settings** | Chia sẻ media | Tải ảnh, hạn link, watermark, giới hạn video và tệp. | US-003 · BBA-180 |
| **Communication settings** | Reaction, danh mục, giờ yên lặng | Reaction, danh mục, giờ yên lặng, nhóm thông báo mặc định, cảnh báo School Admin Malaysia. | US-004 · BBA-180 |

# 6. Yêu cầu chức năng theo User Story

## 6.1 BBA-180: US-001 - Xem và chỉnh cài đặt truyền thông theo cấp

### User Story

Là HQ Admin, tôi muốn xem và đổi cài đặt truyền thông theo country, brand, cluster hoặc từng centre, biết giá trị đang lấy từ cấp nào và tác động trước khi lưu, để mỗi nơi chạy đúng quy định của mình.

### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Hệ thống phải hiển thị nhóm cài đặt Communication và, với từng cài đặt, giá trị của mỗi centre kèm nguồn (default, country, brand, cluster, centre), người đặt, thời điểm. |
| FR-002 | Hệ thống phải cho đổi giá trị theo phạm vi country, brand, cluster hoặc centre được chọn, kiểm tra giá trị và hiển thị tác động trước khi lưu. |
| FR-003 | Hệ thống phải cho ghi đè ở centre, bỏ ghi đè, xác nhận giá trị mặc định, xuất cài đặt theo centre và xem lịch sử. |

### Functional Flow - Main (Luồng chính)

1\. HQ Admin mở Settings › Communication. Hệ thống liệt kê cài đặt của nhóm, tìm theo tên cài đặt (FR-001).

2\. HQ Admin mở một cài đặt. Hệ thống hiển thị giá trị từng centre, nguồn, người đặt, thời điểm; lọc theo country, brand, cluster, "khác mặc định", "chưa xác nhận" (FR-001, BR-001).

3\. HQ Admin chọn phạm vi và giá trị mới. Hệ thống kiểm tra giá trị và hiển thị tác động (FR-002, VAL-001).

4\. HQ Admin xác nhận. Các centre không có ghi đè riêng nhận giá trị mới; thay đổi được ghi lịch sử (FR-002, BR-002, BR-003).

### Functional Flow - Alternative (Luồng thay thế)

1\. Ghi đè ở centre. Người dùng đặt giá trị riêng cho một centre; giá trị centre thay giá trị kế thừa (FR-003, BR-001).

2\. Bỏ ghi đè. Centre quay lại giá trị kế thừa (FR-003, BR-001).

3\. Xác nhận mặc định. Giá trị mặc định hiển thị "To confirm" tới khi người dùng xác nhận (FR-003).

### Functional Flow - Exceptions (Luồng ngoại lệ)

1\. Giá trị không hợp lệ hoặc người dùng không có quyền với phạm vi đã chọn. Hệ thống không lưu và báo lỗi (VAL-001).

### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-001 | Giá trị cài đặt kế thừa từ country → brand → cluster → centre. Cấp dưới ghi đè được; bỏ ghi đè thì nhận lại giá trị kế thừa (BR-ADM-036). |
| BR-002 | Mọi thay đổi được kiểm tra, hiển thị tác động trước khi lưu và ghi lịch sử với giá trị cũ, giá trị mới, người dùng, thời điểm (BR-ADM-037). |
| BR-003 | Settings là nơi duy nhất lưu cấu hình; màn cài đặt của Learning và Communication mở cùng giá trị (BR-ADM-035). Centre Director chỉ chỉnh cài đặt cấp centre được cấp quyền. |

### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | Giá trị sai kiểu hoặc ngoài miền cho phép; người dùng không có quyền với phạm vi đã chọn. | Không lưu. Hiển thị lỗi dưới trường giá trị. |

### UI References (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-180: UI-US-001-01 - Settings › Communication | Prototype organisation/features (SRS Administration 4.1) |

### UI Components / Field Specification (Thành phần giao diện)

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Danh sách cài đặt | Bảng | — | Nhóm Communication | FR-001 | Tìm theo tên cài đặt. |
| Giá trị theo centre | Bảng | — | — | FR-001 | Centre, giá trị, nguồn, người đặt, thời điểm; lọc country, brand, cluster, khác mặc định, chưa xác nhận. |
| Phạm vi | Chọn | Có | — | VAL-001 | Country, brand, cluster hoặc centre được chọn. |
| Giá trị mới | Theo kiểu cài đặt | Có | Giá trị hiện tại | VAL-001 | — |
| Tác động | Thông tin | — | — | BR-002 | Số centre bị ảnh hưởng. |
| Ghi đè / Bỏ ghi đè / Xác nhận | Nút | — | — | FR-003 | — |
| Lịch sử / Xuất | Nút | — | — | FR-003 | Một dòng mỗi thay đổi; xuất cài đặt theo centre. |

### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-001 | Lưu cài đặt theo cấp: khoá cài đặt, cấp (country, brand, cluster, centre), giá trị, trạng thái xác nhận, người đặt, thời điểm. Ghi lịch sử: giá trị cũ, giá trị mới, phạm vi, người dùng, thời điểm. |

### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-001 | Country Singapore đặt giá trị A; centre C1 không ghi đè; centre C2 ghi đè giá trị B. | Mở cài đặt. | C1 hiển thị A, nguồn country; C2 hiển thị B, nguồn centre. | FR-001, BR-001, DATA-001 |
| AC-002 | Như AC-001. | Đổi giá trị country Singapore thành D. | C1 nhận D; C2 giữ B; lịch sử có dòng giá trị cũ A, giá trị mới D, người dùng, thời điểm. | FR-002, BR-001, BR-002 |
| AC-003 | C2 đang ghi đè B. | Bỏ ghi đè C2. | C2 nhận giá trị kế thừa của country. | FR-003, BR-001 |
| AC-004 | Centre Director centre C1 không được cấp quyền cài đặt X. | Đổi cài đặt X. | Không lưu và hiển thị lỗi quyền. | BR-003, VAL-001 |

## 6.2 BBA-180: US-002 - Cài đặt người được đăng bài

### User Story

Là HQ Admin, tôi muốn đặt ai được đăng class update và announcement, và centre nào phải duyệt class update trước khi đăng, để nội dung gửi phụ huynh đúng người đăng và được kiểm soát.

### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-004 | Hệ thống phải cho đặt vai trò được đăng class update và announcement theo country / centre. |
| FR-005 | Hệ thống phải cho bật / tắt duyệt class update trước khi đăng theo centre. |

### Functional Flow - Main (Luồng chính)

1\. HQ Admin mở cài đặt người được đăng, chọn phạm vi và các vai trò được đăng (Teacher, Centre Director, HQ) cho class update và announcement (FR-004, BR-004).

2\. HQ Admin xác nhận. Hệ thống áp giá trị theo US-001 (FR-004, BR-002).

3\. HQ Admin bật duyệt class update trước khi đăng cho một centre. Từ thời điểm đó, class update của centre chờ Centre Director hoặc Senior Teacher được uỷ quyền duyệt (FR-005, BR-005).

### Functional Flow - Alternative (Luồng thay thế)

1\. Centre Director bật / tắt duyệt ảnh. Centre Director được cấp quyền cài đặt này bật duyệt ảnh cho centre; hệ thống yêu cầu xác nhận và ghi lịch sử (FR-005, BR-005).

### Functional Flow - Exceptions (Luồng ngoại lệ)

1\. Không chọn vai trò nào được đăng. Hệ thống không lưu và báo lỗi (VAL-002).

### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-004 | Quyền tạo announcement, survey, consent là quyền trong Roles & permissions; mặc định bật cho HQ Admin và Centre Director, tắt cho Teacher (BR-COM-002). Người tạo chỉ gửi trong phạm vi của mình (BR-COM-003). Ai được đăng class update theo country / centre chờ BBA trả lời (BBA-545, OQ-01). |
| BR-005 | Duyệt trước khi đăng bật / tắt theo centre, mặc định tắt ở Singapore, bật ở Malaysia. Khi bật, Centre Director hoặc Senior Teacher được uỷ quyền duyệt từng class update (BR-LRN-010). Quy trình duyệt thuộc BBA-211. |

### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-002 | Không có vai trò nào được đăng class update hoặc announcement ở phạm vi đã chọn. | Không lưu. Hiển thị "Chọn ít nhất một vai trò được đăng." |

### UI References (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-180: UI-US-002-01 - Người được đăng và duyệt trước khi đăng | UI/UX theo kế hoạch S6 (UX 1, 6 giờ). Centre Director App: Centre settings (SRS Centre Director App 8). |

### UI Components / Field Specification (Thành phần giao diện)

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Được đăng class update | Chọn nhiều vai trò | Có | Theo OQ-01 | VAL-002, BR-004 | Teacher, Centre Director, HQ. |
| Được đăng announcement | Chọn nhiều vai trò | Có | HQ Admin, Centre Director | VAL-002, BR-004 | Liên kết quyền "Create announcement" trong Roles & permissions. |
| Duyệt class update trước khi đăng | Công tắc theo centre | — | Tắt (Singapore), Bật (Malaysia) | BR-005 | Bật thì class update chờ duyệt. |

### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-002 | Lưu vai trò được đăng theo phạm vi và công tắc duyệt theo centre như một cài đặt (DATA-001). |

### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-005 | Country Malaysia, centre M1 chưa ghi đè. | Mở công tắc duyệt class update của M1. | Giá trị là Bật, nguồn country. | FR-005, BR-005, DATA-002 |
| AC-006 | Centre S1 (Singapore) tắt duyệt. | Bật duyệt cho S1 và xác nhận. | Class update mới của S1 chờ Centre Director duyệt; lịch sử có dòng thay đổi. | FR-005, BR-002, BR-005 |
| AC-007 | Announcement: chỉ HQ Admin và Centre Director được đăng. | Teacher mở tạo announcement. | Teacher không có chức năng tạo announcement. | FR-004, BR-004 |
| AC-008 | Phạm vi đã chọn. | Bỏ chọn mọi vai trò được đăng class update rồi lưu. | Không lưu và hiển thị "Chọn ít nhất một vai trò được đăng." | VAL-002 |

## 6.3 BBA-180: US-003 - Cài đặt chia sẻ media

### User Story

Là HQ Admin, tôi muốn đặt phụ huynh có được tải ảnh không, link tải hết hạn sau bao lâu, ảnh tải về có watermark không và giới hạn video, tệp đính kèm, để ảnh của trẻ được chia sẻ đúng quy định.

### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-006 | Hệ thống phải cho bật / tắt việc phụ huynh tải ảnh và đặt số ngày hết hạn của link tải hàng loạt. |
| FR-007 | Hệ thống phải cho bật / tắt watermark trên ảnh tải về. |
| FR-008 | Hệ thống phải cho đặt giới hạn độ dài video của class update, dung lượng tệp và độ dài video đính kèm trong message. |

### Functional Flow - Main (Luồng chính)

1\. HQ Admin mở cài đặt chia sẻ media, chọn phạm vi (FR-006).

2\. HQ Admin đặt Cho phụ huynh tải ảnh, Hạn link tải (ngày), Watermark, Độ dài video class update, Dung lượng tệp đính kèm, Độ dài video đính kèm (FR-006, FR-007, FR-008, BR-006, BR-007, BR-008).

3\. HQ Admin xác nhận. Hệ thống áp giá trị theo US-001. Gallery, Parents App và Messages dùng giá trị mới cho thao tác tải lên / tải về tiếp theo (BR-002, BR-009).

### Functional Flow - Alternative (Luồng thay thế)

1\. Tắt tải ảnh. Phụ huynh của centre không thấy chức năng tải ảnh trong Parents App (FR-006, BR-006).

### Functional Flow - Exceptions (Luồng ngoại lệ)

1\. Giá trị số không hợp lệ (bằng 0, âm, không phải số). Hệ thống không lưu và báo lỗi (VAL-003).

### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-006 | Phụ huynh hiện tải được ảnh; link tải hàng loạt hết hạn sau 7 ngày (BR-LRN-016; BBA-545 ghi "1 tuần"). Phụ huynh chỉ thấy ảnh gắn trẻ hoặc lớp của mình (BR-LRN-013). |
| BR-007 | Watermark trên ảnh tải về (ví dụ logo brand) chờ BBA trả lời (BBA-545, OQ-02). Mặc định tắt tới khi có trả lời. |
| BR-008 | Class update chỉ có ảnh và video, không có audio; giới hạn video là cài đặt, mặc định 2 phút (BR-LRN-007). Tệp đính kèm message giới hạn 25 MB mỗi tệp và 3 phút mỗi video, là cài đặt (BR-COM-027). Hai giới hạn video khác nhau theo OQ-03. |
| BR-009 | Trẻ không có media consent không được gắn vào class update hay ảnh (BR-LRN-009). Quy tắc này cố định, không phải cài đặt. |

### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-003 | Hạn link, độ dài video hoặc dung lượng tệp không phải số nguyên dương. | Không lưu. Hiển thị "Nhập số lớn hơn 0." |

### UI References (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-180: UI-US-003-01 - Chia sẻ media | UI/UX theo kế hoạch S6 (UX 1). Prototype learning/gallery (SRS Learning 4.1). |

### UI Components / Field Specification (Thành phần giao diện)

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Cho phụ huynh tải ảnh | Công tắc | — | Bật | BR-006 | Tắt thì Parents App ẩn chức năng tải ảnh. |
| Hạn link tải (ngày) | Số | Có | 7 | VAL-003 | Áp cho tải nhiều ảnh / tải album. |
| Watermark ảnh tải về | Công tắc | — | Tắt | BR-007 | Nội dung watermark theo OQ-02. |
| Độ dài video class update (phút) | Số | Có | 2 | VAL-003, BR-008 | — |
| Dung lượng tệp đính kèm (MB) | Số | Có | 25 | VAL-003, BR-008 | Áp cho message. |
| Độ dài video đính kèm (phút) | Số | Có | 3 | VAL-003, BR-008 | Áp cho message. |

### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-003 | Lưu các cài đặt chia sẻ media theo cấp như DATA-001. |

### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-009 | Centre C1 tắt Cho phụ huynh tải ảnh. | Phụ huynh C1 mở Gallery trên Parents App. | Không có chức năng tải ảnh. | FR-006, BR-006, DATA-003 |
| AC-010 | Hạn link tải = 7. | Phụ huynh tải album ngày 01/1. | Link tải hết hạn sau ngày 08/1. | FR-006, BR-006 |
| AC-011 | Độ dài video class update = 2 phút. | Teacher đăng video 3 phút. | Hệ thống không nhận video và báo vượt giới hạn. | FR-008, BR-008 |
| AC-012 | Người dùng nhập Hạn link tải = 0. | Lưu. | Không lưu và hiển thị "Nhập số lớn hơn 0." | VAL-003 |
| AC-013 | Watermark bật cho centre C1. | Phụ huynh C1 tải một ảnh. | Ảnh tải về có watermark theo nội dung chốt ở OQ-02. | FR-007, BR-007 |
| AC-014 | Trẻ Mia không có media consent. | Teacher gắn Mia vào class update. | Mia không chọn được và lý do hiển thị. | BR-009 |

## 6.4 BBA-180: US-004 - Cài đặt reaction, danh mục và giờ yên lặng

### User Story

Là HQ Admin, tôi muốn đặt phụ huynh được thả reaction hay không, danh mục dùng cho bài đăng và yêu cầu, giờ yên lặng và nhóm thông báo mặc định, để trao đổi với phụ huynh đúng thói quen từng country và centre.

### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-009 | Hệ thống phải cho bật / tắt reaction của phụ huynh trên class update. |
| FR-010 | Hệ thống phải cho HQ Admin quản lý danh mục announcement và danh mục inquiry. |
| FR-011 | Hệ thống phải cho đặt giờ hoạt động / giờ yên lặng theo brand hoặc centre, dùng cho việc hoãn thông báo và trả lời tự động ngoài giờ. |
| FR-012 | Hệ thống phải cho đặt nhóm thông báo bật sẵn cho người giám hộ mới, và bật / tắt cảnh báo School Admin Malaysia theo centre. |

### Functional Flow - Main (Luồng chính)

1\. HQ Admin bật hoặc tắt reaction cho phạm vi đã chọn (FR-009, BR-010).

2\. HQ Admin thêm, sửa, ngưng danh mục announcement và danh mục inquiry (FR-010, BR-011).

3\. HQ Admin đặt giờ hoạt động theo brand / centre. Ngoài giờ, tin nhắn của phụ huynh nhận trả lời tự động theo mẫu; các thông báo khác được hoãn tới đầu giờ hoạt động kế tiếp (FR-011, BR-012).

4\. HQ Admin đặt nhóm thông báo bật sẵn cho người giám hộ mới và cảnh báo School Admin theo centre (FR-012, BR-013).

### Functional Flow - Alternative (Luồng thay thế)

1\. Phụ huynh tắt một nhóm thông báo trong Parents App. Push của nhóm dừng; mục vẫn hiển thị trong notification centre (BR-013).

### Functional Flow - Exceptions (Luồng ngoại lệ)

1\. Giờ bắt đầu sau giờ kết thúc, hoặc danh mục trùng tên. Hệ thống không lưu và báo lỗi (VAL-004).

### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-010 | Phụ huynh chỉ thả reaction trái tim, không comment trên class update (BR-LRN-012; BBA-545). Plane cho reaction bật / tắt theo cài đặt; mặc định bật. Comment không phải cài đặt. |
| BR-011 | Danh mục announcement là danh sách do HQ Admin quản lý (BR-COM-012). Inquiry có danh mục và luồng chuyển theo danh mục do HQ Admin cấu hình (mặc định Fees → Centre Admin / School Admin; Birthday → giáo viên lớp; còn lại → Centre Director và Centre Admin). Danh mục đã dùng không bị xoá, chỉ ngưng. |
| BR-012 | Giờ hoạt động hiện tại Mon–Fri 07:00–19:00. Tin nhắn phụ huynh gửi ngoài giờ nhận trả lời tự động theo mẫu. Giờ yên lặng cấu hình theo brand / centre trong quy trình BPMN; thông báo khác được hoãn tới thời điểm cấu hình của ngày làm việc kế tiếp (BBA-491). |
| BR-013 | Phụ huynh bật / tắt từng nhóm: Routines, Fees, Messages, Announcements, Surveys & Consents, Approvals; HQ Admin đặt nhóm bật sẵn cho người giám hộ mới, mặc định bật hết. Cảnh báo School Admin Malaysia bật / tắt theo centre, mặc định bật ở centre Malaysia, tắt ở centre Singapore (SRS Communication 5.2, BR-COM-028, BR-COM-049). |

### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-004 | Giờ bắt đầu bằng hoặc sau giờ kết thúc; tên danh mục trùng danh mục đang dùng. | Không lưu. Hiển thị lỗi dưới trường. |

### UI References (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-180: UI-US-004-01 - Reaction, danh mục, giờ yên lặng | UI/UX theo kế hoạch S6 (UX 1). Prototype communication/notifications (SRS Communication 5.2). |

### UI Components / Field Specification (Thành phần giao diện)

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Reaction của phụ huynh | Công tắc | — | Bật | BR-010 | Tắt thì Parents App ẩn reaction. |
| Danh mục announcement | Danh sách | — | — | BR-011, VAL-004 | Thêm, sửa, ngưng. |
| Danh mục inquiry và người nhận | Danh sách | — | Theo BR-011 | BR-011, VAL-004 | Thêm, sửa, ngưng; đặt người nhận theo danh mục. |
| Giờ hoạt động | Ngày trong tuần, giờ bắt đầu / kết thúc | Có | Mon–Fri 07:00–19:00 | VAL-004, BR-012 | Theo brand / centre. |
| Mẫu trả lời tự động ngoài giờ | Chọn mẫu | Không | — | BR-012 | — |
| Nhóm thông báo mặc định | Chọn nhiều | — | Tất cả | BR-013 | Áp cho người giám hộ mới. |
| Cảnh báo School Admin (Malaysia) | Công tắc theo centre | — | Bật (Malaysia), Tắt (Singapore) | BR-013 | — |

### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-004 | Lưu công tắc reaction, giờ hoạt động, mẫu trả lời tự động, nhóm thông báo mặc định, cảnh báo School Admin như DATA-001. Lưu danh mục với trạng thái đang dùng / ngưng, người sửa, thời điểm. |

### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-015 | Reaction tắt cho centre C1. | Phụ huynh C1 mở class update. | Không có reaction và không có ô comment. | FR-009, BR-010, DATA-004 |
| AC-016 | Giờ hoạt động Mon–Fri 07:00–19:00 có mẫu trả lời tự động. | Phụ huynh gửi tin nhắn lúc 21:00 thứ Ba. | Phụ huynh nhận trả lời tự động theo mẫu. | FR-011, BR-012 |
| AC-017 | Nhóm mặc định bỏ Routines. | Người giám hộ mới kích hoạt Parents App. | Nhóm Routines tắt, các nhóm khác bật. | FR-012, BR-013 |
| AC-018 | Centre Malaysia M1 chưa ghi đè. | Teacher M1 gửi tin nhắn cho phụ huynh. | School Admin M1 nhận cảnh báo. | FR-012, BR-013 |
| AC-019 | Danh mục announcement "Events" đã dùng. | HQ Admin ngưng danh mục. | Danh mục không còn chọn được cho announcement mới; announcement cũ giữ danh mục. | FR-010, BR-011 |
| AC-020 | Người dùng nhập giờ bắt đầu 19:00, kết thúc 07:00. | Lưu. | Không lưu và báo lỗi. | VAL-004 |

# 7. Câu hỏi mở

| Mã câu hỏi | Cần quyết định |
|---|---|
| OQ-01 | Ai được đăng class update theo country / centre: Teacher, Centre Director, HQ? Đang chờ BBA trả lời trên BBA-545. |
| OQ-02 | Ảnh tải về có watermark không; nếu có, nội dung (logo brand) và vị trí? Đang chờ BBA-545. Hiện mặc định tắt. |
| OQ-03 | Giới hạn video: SRS Learning 2 phút cho class update, SRS Communication 3 phút và 25 MB cho tệp đính kèm message. Giữ hai cài đặt riêng hay dùng chung? |
| OQ-04 | "Categories" trên Plane BBA-180 là danh mục announcement, danh mục inquiry, hay danh mục / tag của class update (SRS Learning: tag hoạt động, sự kiện)? |
| OQ-05 | Reaction có cần tắt được theo centre không? SRS Learning chỉ ghi phụ huynh thả trái tim; Plane ghi "reactions on/off". |
| OQ-06 | Khách hỏi lại về prompt trong app thay email (BBA-491, 11/11); DOTB đề xuất module Document Release & Acknowledgement riêng. Nằm ngoài BBA-180. |

# 8. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRS này |
|---|---|
| Class update | Bài đăng ảnh / video của lớp cho phụ huynh (SRS Learning 3). |
| Kế thừa / Ghi đè | Cấp dưới nhận giá trị cấp trên; giá trị đặt ở cấp dưới thay giá trị kế thừa. |
| Watermark | Dấu (ví dụ logo brand) đóng trên ảnh tải về. |
| Giờ yên lặng | Khoảng giờ không gửi push; thông báo được hoãn tới giờ hoạt động. |
| Media consent | Đồng ý của phụ huynh cho chụp và đăng ảnh trẻ. |

# 9. Phụ lục

## 9.1 Danh mục cài đặt truyền thông

| Cài đặt | Cấp | Mặc định | Nguồn |
|---|---|---|---|
| Được đăng class update | Country / centre | OQ-01 | Plane BBA-180, BBA-545 |
| Được đăng announcement | Vai trò | HQ Admin, Centre Director | BR-COM-002 |
| Duyệt class update trước khi đăng | Centre | Tắt (SG), Bật (MY) | BR-LRN-010 |
| Cho phụ huynh tải ảnh | Country / centre | Bật | Plane BBA-180, BBA-545 |
| Hạn link tải (ngày) | Country / centre | 7 | BR-LRN-016 |
| Watermark ảnh tải về | Country / centre | Tắt | OQ-02 |
| Độ dài video class update | Country / brand | 2 phút | BR-LRN-007 |
| Tệp đính kèm message | Country | 25 MB, video 3 phút | BR-COM-027 |
| Reaction của phụ huynh | Country / centre | Bật | Plane BBA-180, BR-LRN-012 |
| Danh mục announcement / inquiry | HQ | — | BR-COM-012, SRS Communication 3 |
| Giờ hoạt động / giờ yên lặng | Brand / centre | Mon–Fri 07:00–19:00 | BBA-491 |
| Nhóm thông báo mặc định | HQ | Tất cả bật | SRS Communication 5.2 |
| Cảnh báo School Admin Malaysia | Centre | Bật (MY), Tắt (SG) | BR-COM-028 |
