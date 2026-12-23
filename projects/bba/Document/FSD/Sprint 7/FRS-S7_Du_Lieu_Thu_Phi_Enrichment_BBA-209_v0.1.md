**[FRS] Dữ liệu thu phí Enrichment (BBA-209)**

Dự án: Busy Bees Asia CRM / SMS     Module: Learning › Enrichment › Billing

Tính năng: Tạo khoản phí Enrichment theo tháng hoặc học kỳ; xem trước; chuyển sang tạo hóa đơn

Mã tài liệu: FRS-S7_BBA-209

Phiên bản: 0.1     Trạng thái: Chờ xác nhận     Ngày: 23/12/2026

Người soạn: Business Analysis     Người duyệt: Hai Nguyen     Xác nhận: BBA

# 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 23/12/2026 | Business Analysis | Tạo tài liệu cho BBA-209. | Chờ xác nhận |

# 2. Mục tiêu và bối cảnh

Hệ thống tính khoản phí Enrichment của từng trẻ từ thời gian tham gia, lịch buổi của lớp và đơn giá. HQ Enrichment team xem trước, kiểm tra từng buổi được tính rồi chuyển dữ liệu sang bước tạo hóa đơn. Phí Enrichment tách riêng với học phí.

# 3. Phạm vi

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| **Tạo khoản phí:** theo tháng (Per session) hoặc theo học kỳ (Per term); tính số buổi, đơn giá, số tiền; phát hiện dòng cần xử lý.<br>**Xem trước và chuyển:** danh sách khoản phí, chi tiết từng buổi, tổng theo trẻ; chuyển sang tạo hóa đơn; chặn tính trùng; lịch sử. | Danh mục khoản phí và đơn giá (BBA-84, BBA-278).<br>Tạo, phát hành, in, gửi hóa đơn (BBA-280, BBA-282).<br>Thuế, giảm giá, trợ cấp (BBA-283).<br>Điều chỉnh sau khi đã chuyển, hoàn tiền (BBA-281).<br>Học bù; xuất danh sách. |

# 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| HQ Enrichment team | Khoản phí Enrichment của mọi centre. | Xem, kiểm tra và chuyển khoản phí sang tạo hóa đơn. |
| HQ Admin | Khoản phí Enrichment của mọi centre. | Như HQ Enrichment team. |
| HQ Finance | Khoản phí đã chuyển. | Xem khoản phí và chi tiết để tạo hóa đơn. |
| Hệ thống | Mọi đăng ký Enrichment. | Tạo và tính lại khoản phí, chặn tính trùng, ghi lịch sử. |

# 5. Tổng quan và phân rã tính năng

| **Module** | **Tính năng** | **Mô tả** | **User Story** |
|---|---|---|---|
| **Enrichment billing** | Tạo khoản phí | Tính khoản phí theo kỳ từ đăng ký, lịch buổi và đơn giá. | US-001 |
| Enrichment billing | Xem trước và chuyển | Kiểm tra khoản phí, chi tiết buổi, chuyển sang tạo hóa đơn. | US-002 |

# 6. Yêu cầu chức năng theo User Story

## 6.1 BBA-209: US-001 - Tạo khoản phí Enrichment theo kỳ

### User Story

Là HQ Enrichment team, tôi muốn hệ thống tự tính khoản phí Enrichment của từng trẻ mỗi kỳ, để không phải đếm buổi và nhập tay.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-001 | Tạo khoản phí Enrichment khi hết kỳ phí. |
| FR-002 | Tính số buổi và số tiền của từng khoản phí. |
| FR-003 | Đánh dấu khoản phí hệ thống chưa tính được, kèm lý do. |
| FR-004 | Tính lại khoản phí chưa chuyển khi dữ liệu nguồn thay đổi. |

### Functional Flow - Main

1\. Tới ngày cuối của kỳ phí, hệ thống lấy các đăng ký có thời gian tham gia trong kỳ (FR-001, BR-001, BR-002).
2\. Hệ thống lấy đơn giá, đếm buổi và tính số tiền của từng đăng ký (FR-002, BR-003, BR-004, BR-005, BR-006).
3\. Hệ thống lưu khoản phí ở trạng thái To review và thông báo cho HQ Enrichment team (FR-001, BR-008).

### Functional Flow - Alternative

1\. Ngày tham gia, lịch lớp hoặc đơn giá thay đổi khi khoản phí còn To review. Hệ thống tính lại (FR-004, BR-008).

### Functional Flow - Exceptions

1\. Thiếu đơn giá, hoặc trường hợp chưa có quy tắc tính. Hệ thống lưu khoản phí ở trạng thái Needs attention kèm lý do (FR-003, BR-007).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-001 | Một khoản phí ứng với một đăng ký (một trẻ, một lớp) trong một kỳ phí. Kỳ phí là tháng với khóa Per session và học kỳ với khóa Per term. |
| BR-002 | Khoản phí được tạo vào ngày cuối của kỳ phí, cho đăng ký có ít nhất một ngày tham gia trong kỳ. Thời gian tham gia tính từ ngày bắt đầu tới hết ngày kết thúc. |
| BR-003 | Khóa Per session: số tiền = số buổi đã xếp của lớp trong thời gian tham gia của trẻ trong tháng × đơn giá một buổi. |
| BR-004 | Buổi trẻ vắng, buổi trong thời gian trẻ tạm nghỉ ở centre và buổi trùng Public holiday vẫn được tính phí. Điểm danh không làm đổi số tiền. |
| BR-005 | Khóa Per term: trẻ tham gia trọn học kỳ thì số tiền là đơn giá một học kỳ. |
| BR-006 | Đơn giá lấy từ khoản phí của đăng ký, theo centre của lớp, có hiệu lực vào ngày đầu của kỳ phí. Số tiền theo tiền tệ của country của centre, chưa gồm thuế, giảm giá, trợ cấp. |
| BR-007 | Khoản phí ở trạng thái Needs attention khi: không có đơn giá hiệu lực; khóa Per package; khóa Per term nhưng trẻ không tham gia trọn học kỳ. Khoản phí Needs attention không có số tiền và không chuyển được. |
| BR-008 | Khoản phí To review hoặc Needs attention được tính lại khi đăng ký, lịch lớp hoặc đơn giá thay đổi. Khoản phí đã chuyển giữ nguyên. |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| — | Không có: hệ thống tự xử lý; dòng chưa tính được theo BR-007. | — |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-209: UI-US-001-01 - Thông báo khoản phí Enrichment |  |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Thông báo | Thông báo trong ứng dụng | — | Gửi sau khi tạo khoản phí | FR-001 | Tên kỳ phí, số khoản phí To review, số khoản phí Needs attention; chọn để mở danh sách (US-002). |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-001 | Lưu khoản phí: trẻ, đăng ký, khóa, lớp, centre, kỳ phí, cách tính phí, ngày các buổi được tính, số buổi, đơn giá, số tiền, tiền tệ, trạng thái, lý do, thời điểm tính. |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-001 | Lớp Swimming học thứ Tư, Per session, đơn giá SGD 50. Tháng 02/2027 có 4 thứ Tư: 03, 10, 17, 24. Ethan tham gia trọn tháng. | Hệ thống tạo khoản phí ngày 28/02/2027. | Khoản phí của Ethan: 4 buổi × SGD 50 = SGD 200, trạng thái To review; HQ Enrichment team nhận thông báo. | FR-001; FR-002; BR-001; BR-002; BR-003; DATA-001 |
| AC-002 | Như AC-001; Ethan vắng buổi 17/02/2027. | Hệ thống tạo khoản phí tháng 02/2027. | Khoản phí của Ethan vẫn là 4 buổi, SGD 200. | BR-004 |
| AC-003 | Như AC-001; ngày 10/02/2027 được khai là Public holiday. | Hệ thống tạo khoản phí tháng 02/2027. | Khoản phí của Ethan vẫn là 4 buổi, SGD 200. | BR-004 |
| AC-004 | Rayyan học lớp Swimming thứ Tư, tạm nghỉ ở centre từ 08/02/2027 tới 19/02/2027. | Hệ thống tạo khoản phí tháng 02/2027. | Khoản phí của Rayyan là 4 buổi, SGD 200. | BR-004 |
| AC-005 | Lớp Swimming thứ Tư. Amira có ngày bắt đầu 11/02/2027. | Hệ thống tạo khoản phí tháng 02/2027. | Khoản phí của Amira tính 2 buổi 17/02 và 24/02/2027: SGD 100. | BR-002; BR-003 |
| AC-006 | Lớp Swimming thứ Tư. Noah có ngày kết thúc 17/02/2027. | Hệ thống tạo khoản phí tháng 02/2027. | Khoản phí của Noah tính 3 buổi 03, 10, 17/02/2027: SGD 150; tháng 03/2027 không có khoản phí. | BR-002; BR-003 |
| AC-007 | Khóa Phonics tính Per term, đơn giá MYR 600 một học kỳ. Zara tham gia trọn học kỳ. | Hệ thống tạo khoản phí của học kỳ. | Khoản phí của Zara là MYR 600, To review. | BR-001; BR-005; BR-006 |
| AC-008 | Khóa Phonics tính Per term. Iman bắt đầu giữa học kỳ. | Hệ thống tạo khoản phí của học kỳ. | Khoản phí của Iman là Needs attention, lý do “Trẻ không tham gia trọn học kỳ”, không có số tiền. | FR-003; BR-007 |
| AC-009 | Đơn giá đổi từ SGD 50 thành SGD 55, hiệu lực 15/02/2027. | Hệ thống tạo khoản phí tháng 02/2027 và tháng 03/2027. | Tháng 02 dùng SGD 50; tháng 03 dùng SGD 55. | BR-006 |
| AC-010 | Khoản phí tháng 02/2027 của Ethan là To review, 4 buổi. | HQ Enrichment team sửa ngày kết thúc của Ethan thành 17/02/2027. | Khoản phí được tính lại: 3 buổi, SGD 150. | FR-004; BR-008 |
| AC-011 | Khoản phí của Swimming không có đơn giá hiệu lực vào 01/02/2027. | Hệ thống tạo khoản phí tháng 02/2027. | Khoản phí là Needs attention, lý do “Chưa có đơn giá hiệu lực”. | FR-003; BR-007 |

## 6.2 BBA-209: US-002 - Xem trước và chuyển sang tạo hóa đơn

### User Story

Là HQ Enrichment team, tôi muốn xem trước khoản phí và từng buổi được tính, để chắc số tiền đúng trước khi chuyển sang tạo hóa đơn.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-005 | Xem danh sách khoản phí theo kỳ; lọc theo centre, brand, kỳ phí, trạng thái. |
| FR-006 | Xem chi tiết khoản phí: từng buổi được tính và kết quả điểm danh để đối chiếu. |
| FR-007 | Chuyển các khoản phí đã chọn sang tạo hóa đơn. |
| FR-008 | Xem lịch sử của khoản phí. |

### Functional Flow - Main

1\. Người dùng mở Learning › Enrichment › Billing, chọn kỳ phí và centre. Hệ thống hiển thị khoản phí theo từng trẻ (FR-005).
2\. Người dùng mở một khoản phí để xem từng buổi được tính (FR-006).
3\. Người dùng chọn khoản phí, chọn Send to invoicing. Hệ thống hiển thị số trẻ, số khoản phí, tổng tiền để xác nhận (FR-007, BR-009).
4\. Người dùng xác nhận. Hệ thống chuyển dữ liệu, đặt trạng thái Sent và ghi lịch sử (FR-007, FR-008, BR-010, BR-011).

### Functional Flow - Alternative

1\. Người dùng chọn Cancel ở bước xác nhận. Khoản phí giữ nguyên trạng thái (FR-007).
2\. Người dùng lọc Needs attention, mở đăng ký hoặc đơn giá để bổ sung dữ liệu. Hệ thống tính lại (FR-005, BR-008).

### Functional Flow - Exceptions

1\. Khoản phí thay đổi sau khi người dùng mở danh sách. Hệ thống không chuyển khoản phí đó và hiển thị số tiền mới (VAL-001).
2\. Khoản phí của cùng đăng ký và kỳ phí đã được chuyển. Hệ thống không chuyển lần nữa (VAL-002).
3\. Không có khoản phí khớp bộ lọc. Hệ thống hiển thị danh sách trống (VAL-003).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-009 | Chỉ khoản phí To review được chọn để chuyển. |
| BR-010 | Các khoản phí Enrichment của một trẻ trong cùng kỳ phí được chuyển thành một nhóm, để tạo một hóa đơn Enrichment riêng, không gộp vào hóa đơn học phí. |
| BR-011 | Mỗi đăng ký trong một kỳ phí chỉ được chuyển một lần. Khoản phí Sent chỉ xem, không sửa và không tính lại. |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | Số tiền của khoản phí đã đổi so với lúc hiển thị. | Không chuyển khoản phí đó. Hiển thị: “Khoản phí vừa thay đổi. Kiểm tra lại số tiền mới.” |
| VAL-002 | Khoản phí đã ở trạng thái Sent. | Không chuyển. Hiển thị: “Khoản phí này đã được chuyển.” |
| VAL-003 | Không có khoản phí khớp bộ lọc. | Hiển thị danh sách trống với thông báo “Không có kết quả phù hợp.” |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-209: UI-US-002-01 - Enrichment billing |  |
| BBA-209: UI-US-002-02 - Charge details |  |
| BBA-209: UI-US-002-03 - Send to invoicing |  |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Bộ lọc Brand / Centre / Period / Status | Chọn | — | Kỳ phí gần nhất | FR-005 | Period gồm tháng và học kỳ. Status: To review, Needs attention, Sent. |
| Bảng khoản phí | Bảng | — | Nhóm theo trẻ, tên A–Z | FR-005 | Cột: Chọn, Child, Centre, Course, Class, Price model, Sessions charged, Sessions attended, Unit price, Amount, Status. Mỗi trẻ có dòng tổng. |
| Lý do Needs attention | Text | — | Hiện khi Needs attention | BR-007 | Lý do và liên kết tới đăng ký hoặc khoản phí. |
| Charge details | Màn hình chi tiết | — | — | FR-006; BR-004 | Ngày từng buổi, Present / Absent / chưa điểm danh / tạm nghỉ, nhãn Public holiday, đơn giá, số tiền. Dòng ghi chú: điểm danh chỉ để đối chiếu. |
| Chọn dòng | Checkbox | — | Chỉ có ở dòng To review | BR-009 | Chọn một, nhiều hoặc tất cả theo bộ lọc. |
| Send to invoicing | Nút + hộp xác nhận | — | Hiện khi đã chọn dòng | FR-007; VAL-001; VAL-002 | Số trẻ, số khoản phí, tổng tiền theo từng tiền tệ; nút Cancel, Confirm. |
| History | Danh sách | — | Mới nhất trước | FR-008 | Tạo, tính lại, chuyển; người thực hiện, thời điểm, số tiền cũ, số tiền mới. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-002 | Dữ liệu chuyển sang tạo hóa đơn, theo từng trẻ và kỳ phí: trẻ, centre, kỳ phí, từng dòng (khóa, lớp, khoản phí, số lượng, đơn giá, số tiền), tiền tệ, mã khoản phí để đối chiếu. |
| DATA-003 | Ghi lịch sử mỗi lần tạo, tính lại, chuyển: người thực hiện hoặc hệ thống, thời điểm, giá trị cũ, giá trị mới. |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-012 | Tháng 02/2027 có khoản phí của Small Wonder Tampines và Small Wonder Bukit Timah. | Người dùng chọn kỳ 02/2027, Centre = Small Wonder Tampines. | Chỉ hiển thị khoản phí của Small Wonder Tampines, nhóm theo trẻ, có dòng tổng. | FR-005 |
| AC-013 | Khoản phí của Ethan tính 4 buổi, vắng 17/02/2027; 10/02/2027 là Public holiday. | Người dùng mở Charge details. | Hiển thị 4 ngày; 17/02 là Absent, 10/02 có nhãn Public holiday; Sessions charged 4, số tiền SGD 200. | FR-006; BR-004 |
| AC-014 | Ethan có khoản phí Swimming SGD 200 và Mandarin Explorers SGD 140, đều To review. | Người dùng chọn cả hai, chọn Send to invoicing và xác nhận. | Dữ liệu chuyển là một nhóm của Ethan gồm 2 dòng, tổng SGD 340, không có dòng học phí; cả hai khoản phí là Sent. | FR-007; BR-010; DATA-002 |
| AC-015 | Danh sách có 5 dòng To review và 1 dòng Needs attention. | Người dùng chọn tất cả. | 5 dòng To review được chọn; dòng Needs attention không chọn được. | BR-007; BR-009 |
| AC-016 | Khoản phí tháng 02/2027 của Ethan đã Sent từ một cửa sổ khác. | Người dùng xác nhận chuyển khoản phí đó lần nữa. | Không chuyển; hiển thị “Khoản phí này đã được chuyển.” | BR-011; VAL-002 |
| AC-017 | Khoản phí tháng 02/2027 của Ethan đã Sent. | HQ Enrichment team sửa ngày kết thúc của Ethan thành 17/02/2027. | Khoản phí đã Sent không đổi. | BR-008; BR-011 |
| AC-018 | Người dùng đang mở danh sách; khoản phí của Noah được tính lại từ SGD 200 thành SGD 150. | Người dùng xác nhận chuyển khoản phí của Noah. | Không chuyển; hiển thị thông báo ở VAL-001 và SGD 150. | VAL-001 |
| AC-019 | Hộp xác nhận đang hiển thị 3 trẻ, 5 khoản phí. | Người dùng chọn Cancel. | 5 khoản phí vẫn là To review. | FR-007 |
| AC-020 | Khoản phí của Ethan đã được tính lại một lần rồi chuyển. | Người dùng mở History. | Có 3 dòng: tạo, tính lại, chuyển; đủ người thực hiện, thời điểm, số tiền. | FR-008; DATA-003 |
| AC-021 | Kỳ 03/2027 chưa có khoản phí. | Người dùng chọn kỳ 03/2027. | Danh sách trống, hiển thị “Không có kết quả phù hợp.” | VAL-003 |

# 7. Câu hỏi mở

| OQ | Người chốt | Câu hỏi | Bản nháp đang viết theo |
|---|---|---|---|
| OQ-001 | BBA | Tính phí theo buổi đã xếp hay buổi trẻ có mặt? Hai tài liệu đầu vào khác nhau. | Theo buổi đã xếp, kể cả buổi vắng và buổi trùng Public holiday. |
| OQ-002 | BBA | Lớp học 2 buổi mỗi tuần, trẻ chỉ đăng ký 1 buổi: tính phí mấy buổi? | Tính mọi buổi đã xếp của lớp. |
| OQ-003 | BBA | Khóa Per term: trẻ vào giữa học kỳ hoặc nghỉ giữa học kỳ thì tính thế nào? | Chưa có quy tắc; đưa vào Needs attention. |
| OQ-004 | BBA | Khóa Per package: một gói gồm bao nhiêu buổi, thu một lần hay theo kỳ? | Chưa có quy tắc; đưa vào Needs attention. |
| OQ-005 | BBA | Trẻ tạm nghỉ ở centre: các buổi trong thời gian tạm nghỉ có tính phí không? | Có tính, như buổi vắng. |
| OQ-006 | BBA | Học bù có tính phí không? Phụ thuộc quyết định có làm học bù hay không. | Không có học bù. |
| OQ-007 | Hai Nguyen | Ranh giới với nhóm Enrichment billing của Sprint 8 (BBA-278 đến BBA-283): BBA-209 dừng ở dữ liệu đã chuyển, hay tạo luôn hóa đơn? | Dừng ở dữ liệu đã chuyển (DATA-002). |
| OQ-008 | Hai Nguyen | Xác nhận các quy tắc do BA đề xuất: kỳ học kỳ tạo vào ngày cuối học kỳ; đơn giá lấy theo ngày đầu kỳ phí. | Như BR-002, BR-006. |

# 8. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRS này |
|---|---|
| Khoản phí Enrichment (Charge) | Số tiền Enrichment của một trẻ, một lớp trong một kỳ phí, trước khi tạo hóa đơn. |
| Kỳ phí (Period) | Tháng với khóa Per session; học kỳ với khóa Per term. |
| Buổi đã xếp | Buổi của lớp theo thứ trong tuần và giờ học của lớp. |
| To review / Needs attention / Sent | Chờ kiểm tra / chưa tính được, cần xử lý / đã chuyển sang tạo hóa đơn. |
| Đơn giá | Giá của khoản phí (fee item) gắn với đăng ký. |
