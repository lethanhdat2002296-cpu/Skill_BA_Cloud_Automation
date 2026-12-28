**[FRS] Dữ liệu thu phí Enrichment (BBA-209)**

Dự án: Busy Bees Asia CRM / SMS     Module: Learning › Enrichment › Billing

==Tính năng: Tạo khoản phí Enrichment theo tháng, trước khi tháng bắt đầu; xem trước; chuyển sang tạo hóa đơn; tính lại theo điểm danh==

Mã tài liệu: FRS-S7_BBA-209

==Phiên bản: 0.3     Trạng thái: Chờ xác nhận     Ngày: 28/12/2026==

Người soạn: Business Analysis     Người duyệt: Hai Nguyen     Xác nhận: BBA

# 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 23/12/2026 | Business Analysis | Tạo tài liệu cho BBA-209. | Chờ xác nhận |
| 0.2 | 28/12/2026 | Business Analysis | Viết lại theo màn Billing trong từng lớp và các FRS Finance đã thống nhất. Thêm cách tính theo tháng, tính theo phần kỳ theo Fee Scheme, số tiền ước tính trước khi hết kỳ, giá theo level, hộp khoản phí không chuyển được, quy tắc Trial / Make-up. Sửa: buổi trẻ tạm nghỉ ở centre không tính phí; buổi trùng Public Holiday tính theo ngày đã dời; Per term không tham gia trọn học kỳ thì tính theo tỷ lệ. Bỏ: OQ-002, OQ-003, OQ-005. | Chờ xác nhận |
| ==0.3== | ==28/12/2026== | ==Business Analysis== | ==Chỉ còn hai cách tính phí: Per session và Per month; kỳ phí là tháng. Khoản phí được tạo trước khi tháng bắt đầu, cùng cách thu trước của học phí. Per session tính lại số buổi theo điểm danh. Thêm số tiền mới và chênh lệch của khoản phí đã chuyển. Bỏ: Per term, Per package, tạo khoản phí vào ngày cuối kỳ, OQ-004, OQ-006, OQ-008, OQ-009.== | ==Chờ xác nhận== |

# 2. Mục tiêu và bối cảnh

==Hệ thống tính khoản phí Enrichment của từng trẻ trong từng lớp theo tháng, từ thời gian trẻ học, lịch học của lớp và giá của khoản phí. Khoản phí được tạo trước khi tháng bắt đầu để thu trước. HQ Enrichment team xem trước số tiền, kiểm tra từng ngày học được tính, rồi chuyển sang tạo hóa đơn. Lớp Per session tính lại số buổi theo điểm danh; hệ thống hiển thị phần chênh lệch để Finance xử lý. Phí Enrichment tách riêng với học phí.==

# 3. Phạm vi

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| **Tạo khoản phí:** ==theo tháng, cho lớp Per session và Per month;== tính số buổi, tỷ lệ phần kỳ, giá, số tiền; ==tính lại theo điểm danh;== quy tắc buổi vắng, tạm nghỉ, Trial, Make-up; phát hiện khoản phí cần xử lý.<br>**Xem trước và chuyển:** tab Billing của từng lớp, chi tiết từng ngày học, ==số tiền ước tính trước khi khoản phí được tạo; chênh lệch sau khi chuyển;== chuyển sang tạo hóa đơn; chặn chuyển trùng; lịch sử. | Tạo và quản lý lớp, đăng ký trẻ, điểm danh (BBA-210, BBA-207, BBA-208).<br>Khoản phí và bảng giá (BBA-84); Fee Scheme (BBA-1171).<br>GST, giảm giá, trợ cấp (BBA-125, BBA-126, BBA-127).<br>Tạo, xác nhận, gửi hóa đơn (BBA-129, BBA-130, BBA-131, BBA-134).<br>Điều chỉnh sau khi đã chuyển, Credit Note (BBA-128); quy trình thôi học và tạm nghỉ (BBA-137 đến BBA-141, BBA-142).<br>Thu lẻ người ngoài centre (BBA-172).<br>Xếp lịch bù, đếm số buổi cần bù; xuất danh sách. |

# 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| HQ Enrichment team | Khoản phí Enrichment của mọi centre. | Xem, kiểm tra và chuyển khoản phí sang tạo hóa đơn. |
| HQ Admin | Khoản phí Enrichment của mọi centre. | Như HQ Enrichment team. |
| HQ Finance | Khoản phí đã chuyển. | ==Xem khoản phí Sent, chi tiết và chênh lệch để tạo hóa đơn, điều chỉnh hóa đơn.== |
| Người dùng chỉ có quyền xem | Khoản phí Enrichment của mọi centre. | Xem khoản phí và chi tiết. |
| Enrichment Trainer | Lớp Enrichment được giao. | Không có tab Billing. |
| Hệ thống | Mọi đăng ký Enrichment. | Ước tính, tạo và tính lại khoản phí, chặn chuyển trùng, ghi lịch sử. |

# 5. Tổng quan và phân rã tính năng

| **Module** | **Tính năng** | **Mô tả** | **User Story** |
|---|---|---|---|
| **Enrichment billing** | Tạo khoản phí | Tính khoản phí theo kỳ từ thời gian trẻ học, lịch lớp, Fee Scheme và giá. | US-001 |
| Enrichment billing | Xem trước và chuyển | Xem ước tính, kiểm tra khoản phí và từng ngày học, chuyển sang tạo hóa đơn. | US-002 |

# 6. Yêu cầu chức năng theo User Story

## 6.1 BBA-209: US-001 - Tạo khoản phí Enrichment theo kỳ

### User Story

Là HQ Enrichment team, tôi muốn hệ thống tự tính khoản phí Enrichment của từng trẻ mỗi kỳ, để không phải đếm buổi và nhập tay.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-001 | ==Tạo khoản phí Enrichment trước khi kỳ phí bắt đầu.== |
| FR-002 | Tính số lượng, giá và số tiền của từng khoản phí. |
| FR-003 | ==Tính lại số buổi của lớp Per session theo điểm danh.== |
| FR-004 | ==Tính theo phần kỳ khi trẻ không học trọn tháng ở lớp Per month.== |
| FR-005 | Đánh dấu khoản phí hệ thống chưa tính được, kèm lý do. |
| FR-006 | Tính lại khoản phí chưa chuyển khi dữ liệu nguồn thay đổi. |

### Functional Flow - Main

1\. ==Tới ngày tạo khoản phí của tháng liền trước, hệ thống lấy các đăng ký có ngày học trong kỳ phí (FR-001, BR-001, BR-002).==
2\. Hệ thống xác định các ngày học được tính phí của từng trẻ (FR-002, BR-003, BR-004, BR-005, BR-006).
3\. Hệ thống tính số lượng, lấy giá và tính số tiền (FR-002, BR-007, BR-009, BR-010).
4\. Hệ thống lưu khoản phí ở trạng thái To review và thông báo cho HQ Enrichment team (FR-001, BR-012).

### Functional Flow - Alternative

1\. ==Trẻ bắt đầu, kết thúc hoặc tạm nghỉ trong kỳ của lớp Per month. Hệ thống tính theo tỷ lệ phần kỳ (FR-004, BR-008).==
2\. ==Trẻ được thêm vào lớp sau ngày tạo khoản phí. Hệ thống tạo khoản phí khi lưu đăng ký (FR-001, BR-002).==
3\. ==Lớp Per session được điểm danh. Hệ thống tính lại số buổi (FR-003, BR-004).==
4\. Đăng ký, tạm nghỉ, lịch lớp hoặc giá thay đổi khi khoản phí chưa chuyển. Hệ thống tính lại và ghi lịch sử (FR-006, BR-012).

### Functional Flow - Exceptions

1\. Chưa đủ dữ liệu hoặc chưa có quy tắc để tính. Hệ thống lưu khoản phí ở trạng thái Needs attention kèm lý do (FR-005, BR-011).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-001 | ==Một khoản phí ứng với một lần đăng ký của một trẻ ở một lớp trong một kỳ phí. Kỳ phí là một tháng, cho cả lớp Per session và lớp Per month.== |
| BR-002 | ==Khoản phí được tạo trước kỳ phí: vào Generation day của tháng liền trước, theo Billing settings (BBA-88), cho đăng ký có ít nhất một ngày học của lớp trong kỳ. Ví dụ: Generation day là 24 thì khoản phí tháng 02 được tạo ngày 24/01. Trẻ được thêm vào lớp sau ngày này thì khoản phí được tạo ngay khi lưu đăng ký. Ngày tính theo giờ địa phương của nước nơi có centre.== |
| BR-003 | Trẻ được tính phí từ ngày bắt đầu học tới hết ngày học cuối. Ngày học cuối là ngày sớm nhất trong: ngày kết thúc đăng ký, ngày rời centre, ngày đóng lớp, ngày của buổi cuối. |
| BR-004 | ==Lớp Per session: khi tạo khoản phí, hệ thống tính mọi buổi đã xếp trong kỳ, vì chưa có điểm danh. Khi buổi được điểm danh, số buổi tính lại: Present, Trial, Make-up được tính; Absent không được tính. Buổi chưa điểm danh vẫn được tính. Ví dụ: tháng có 4 buổi, trẻ vắng 1 buổi thì còn 3 buổi. Lớp Per month: trẻ vắng không làm đổi số tiền.== |
| BR-005 | Buổi trong thời gian trẻ tạm nghỉ ở centre không được tính phí. Fee Scheme của centre có số ngày nghỉ tối thiểu mà trẻ nghỉ ít hơn số đó thì vẫn tính đủ; Fee Scheme đặt Charge full fees thì cũng tính đủ. |
| BR-006 | ==Buổi trùng Public Holiday đã được dời thì tính ở ngày mới; dời sang tháng sau thì lớp Per session tính vào tháng sau. Lớp không bỏ qua Public Holiday vẫn học vào ngày lễ nên buổi đó được tính. Với lớp Per month, buổi sau End date của lớp không làm tăng số tiền.== |
| BR-007 | ==Số tiền = số lượng × giá. Số lượng của lớp Per session là số buổi được tính phí. Số lượng của lớp Per month là 1 khi trẻ học trọn tháng, là tỷ lệ ở BR-008 khi học một phần kỳ. Số lượng dùng đủ số lẻ khi tính, hiển thị tối đa sáu chữ số thập phân. Số tiền làm tròn hai chữ số thập phân.== |
| BR-008 | ==Tỷ lệ phần kỳ của lớp Per month theo Proration policy trong Fee Scheme đang áp dụng cho centre, ứng với từng trường hợp: bắt đầu học, kết thúc, tạm nghỉ. Fee Scheme của centre được ưu tiên, sau đó tới brand, rồi tới country. Với By school day, tỷ lệ = số ngày học được tính phí ÷ số ngày học của lớp trong kỳ, tính tới End date của lớp.== |
| BR-009 | Giá lấy từ khoản phí của lớp, là giá có hiệu lực vào ngày đầu kỳ phí. Giá đổi giữa kỳ thì áp dụng từ kỳ sau. Lớp một level lấy giá theo level của lớp; lớp All levels lấy theo level của từng trẻ. Giá đặt riêng theo loại chương trình hoặc quốc tịch thì lấy theo hồ sơ của trẻ. Có cả giá của centre và giá của brand thì dùng giá của centre. |
| BR-010 | Số tiền theo tiền tệ của nước nơi có centre, chưa gồm GST, giảm giá và trợ cấp. |
| BR-011 | ==Khoản phí ở trạng thái Needs attention khi có một trong các lý do: không có giá hiệu lực vào ngày đầu kỳ phí; lớp Per month cần tính phần kỳ nhưng centre không có Fee Scheme đang áp dụng; Fee Scheme yêu cầu Finance tính tay (Manual review by Finance). Khoản phí này không có số tiền và không chuyển được.== |
| BR-012 | ==Khoản phí To review hoặc Needs attention được tính lại khi đăng ký, tạm nghỉ, lịch lớp, điểm danh, Fee Scheme hoặc giá thay đổi. Khoản phí Sent giữ nguyên, thay đổi được tính theo BR-019.== |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| — | Không có: hệ thống tự xử lý; khoản phí chưa tính được theo BR-011. | — |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-209: UI-US-001-01 - Thông báo khoản phí Enrichment | Đầu màn Learning › Enrichment billing |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Enrichment charges created | Thông báo trong ứng dụng | — | Gửi sau khi tạo khoản phí | FR-001 | Tên kỳ phí, số khoản phí To review, số khoản phí Needs attention, thời điểm. Chọn View để mở danh sách lớp đã lọc theo kỳ phí đó (US-002). Đóng được thông báo. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-001 | Lưu khoản phí: trẻ, đăng ký, lớp, level, centre, brand, kỳ phí, thời gian được tính phí, cách tính phí, các ngày học của kỳ và ngày được tính, số lượng, khoản phí và phiên bản, phiên bản giá, nguồn giá (Centre hoặc Brand), giá, số tiền, tiền tệ, Fee Scheme và phiên bản, trạng thái, lý do, thời điểm tính. |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-001 | ==Swimming ở Small Wonder Tampines học thứ Tư, Per session, giá SGD 50. Tháng 02/2027 có 4 buổi: 03, 10, 17, 24. Ethan học trọn tháng. Generation day là 24.== | ==Tới ngày 24/01/2027.== | ==Hệ thống tạo khoản phí tháng 02/2027 của Ethan: 4 × SGD 50.00 = SGD 200.00, trạng thái To review; HQ Enrichment team nhận thông báo.== | FR-001; FR-002; BR-001; BR-002; BR-007; DATA-001 |
| AC-002 | ==Khoản phí tháng 02/2027 của Ethan ở lớp Swimming là 4 buổi, SGD 200.00, chưa chuyển.== | ==Trainer lưu điểm danh của Ethan: 03/02 Present, 10/02 Absent, 17/02 Trial, 24/02 Make-up.== | ==Khoản phí được tính lại: 3 buổi, SGD 150.00; buổi 10/02/2027 không được tính.== | ==FR-003; BR-004; BR-012== |
| AC-003 | Chess học thứ Năm, Per month, giá SGD 120. Tháng 02/2027 có 4 ngày học: 04, 11, 18, 25. Fee Scheme dùng By school day. Mia học trọn tháng, Zara bắt đầu 15/02/2027. | Hệ thống tạo khoản phí tháng 02/2027. | Mia: 1 × SGD 120.00 = SGD 120.00. Zara: 2 ÷ 4, số lượng 0.5, SGD 60.00. | FR-004; BR-007; BR-008 |
| AC-004 | ==Dance học thứ Hai và thứ Sáu, Per month, giá SGD 100. Tháng 04/2027 có 9 ngày học. Fee Scheme dùng By school day. Ethan bắt đầu 12/04/2027.== | ==Hệ thống tạo khoản phí tháng 04/2027.== | ==Khoản phí của Ethan: 6 ÷ 9, số lượng hiển thị 0.666667, SGD 66.67.== | ==FR-004; BR-007; BR-008== |
| AC-005 | Khoản phí của lớp Junior science chỉ có giá từ 15/02/2027. | Hệ thống tạo khoản phí tháng 02/2027. | Khoản phí là Needs attention, lý do “Chưa có giá hiệu lực”, không có số tiền. | FR-005; BR-009; BR-011 |
| AC-006 | ==Chess là lớp Per month ở centre có Fee Scheme đặt Manual review by Finance khi bắt đầu và kết thúc trong cùng tháng; Zara học từ 08/02/2027 tới 19/02/2027.== | Hệ thống tạo khoản phí tháng 02/2027. | ==Khoản phí của Zara là Needs attention, lý do “Finance cần tính tay”.== | FR-005; BR-011 |
| AC-007 | Khoản phí tháng 02/2027 của Ethan là To review, 4 buổi. | HQ Enrichment team sửa ngày kết thúc của Ethan thành 17/02/2027. | Khoản phí được tính lại: 3 buổi, SGD 150.00; lịch sử có dòng tính lại. | FR-006; BR-012 |
| AC-008 | ==Khoản phí tháng 02/2027 của lớp Swimming đã được tạo ngày 24/01/2027. Hôm nay là 08/02/2027.== | ==HQ Enrichment team thêm Amira vào lớp với ngày bắt đầu 11/02/2027.== | ==Hệ thống tạo ngay khoản phí tháng 02/2027 của Amira, tính 2 buổi 17 và 24/02/2027: SGD 100.00.== | ==BR-002; BR-003; BR-007== |
| AC-009 | Lớp Swimming thứ Tư. Noah có ngày kết thúc 17/02/2027. | Hệ thống tạo khoản phí tháng 02/2027 và tháng 03/2027. | Khoản phí tháng 02 của Noah tính 3 buổi 03, 10, 17/02/2027: SGD 150.00; tháng 03 không có khoản phí. | BR-002; BR-003 |
| AC-010 | ==Art club học thứ Năm, Per month, giá SGD 120. Khoản phí tháng 02/2027 đã tạo, chưa chuyển. Fee Scheme dùng By school day.== | ==HQ Enrichment team đóng lớp ngày 11/02/2027.== | ==Khoản phí của trẻ học trọn tháng được tính lại: 2 ÷ 4, SGD 60.00.== | ==BR-003; BR-008; BR-012== |
| AC-011 | ==Như AC-002; hôm nay là 11/02/2027, buổi 03/02 đã điểm danh Present, buổi 10/02 chưa điểm danh.== | ==HQ Enrichment team xem khoản phí của Ethan.== | ==Khoản phí vẫn là 4 buổi, SGD 200.00.== | BR-004 |
| AC-012 | ==Chess học thứ Năm, Per month, giá SGD 120. Mia học trọn tháng 02/2027.== | ==Trainer lưu điểm danh của Mia ngày 11/02/2027 là Absent.== | ==Khoản phí của Mia vẫn là SGD 120.00.== | BR-004 |
| AC-013 | Rayyan học lớp Swimming thứ Tư, tạm nghỉ ở centre từ 08/02/2027 tới 19/02/2027. Fee Scheme giảm phí khi tạm nghỉ, không đặt số ngày tối thiểu. | Hệ thống tạo khoản phí tháng 02/2027. | Khoản phí của Rayyan tính 2 buổi 03 và 24/02/2027: SGD 100.00; hai buổi 10 và 17/02/2027 không tính phí. | BR-005 |
| AC-014 | Như AC-013; Fee Scheme đặt số ngày nghỉ tối thiểu là 5; Rayyan chỉ tạm nghỉ 2 ngày 10 và 11/02/2027. | Hệ thống tạo khoản phí tháng 02/2027. | Khoản phí của Rayyan là 4 buổi, SGD 200.00. | BR-005 |
| AC-015 | Swimming có 10 buổi, bật Exclude public holidays, End date 12/03/2027. Ngày 10/02/2027 là Public Holiday, buổi này dời sang 17/03/2027. Giá SGD 50. | Hệ thống tạo khoản phí tháng 02/2027 và tháng 03/2027. | Ethan: tháng 02 có 3 buổi, SGD 150.00; tháng 03 có 3 buổi 03, 10, 17/03/2027, SGD 150.00. | BR-006 |
| AC-016 | Như AC-003; Fee Scheme dùng By fixed ratio khi bắt đầu học: ngày 1–15 tính 100%, từ ngày 16 tính 50%. Zara bắt đầu 11/02/2027. | Hệ thống tạo khoản phí tháng 02/2027. | Khoản phí của Zara: số lượng 1, SGD 120.00. | BR-008 |
| AC-017 | Giá của Swimming đổi từ SGD 50 thành SGD 55, hiệu lực từ 15/02/2027. | Hệ thống tạo khoản phí tháng 02/2027 và tháng 03/2027. | Tháng 02 dùng SGD 50; tháng 03 dùng SGD 55. | BR-009 |
| AC-018 | Music & movement là lớp All levels, học thứ Tư, Per session. Giá K1 là SGD 24, giá Nursery là SGD 22. Ethan học K1, Chloe học Nursery. | Hệ thống tạo khoản phí tháng 02/2027 có 4 buổi. | Ethan SGD 96.00; Chloe SGD 88.00. | BR-009 |
| AC-019 | Lớp ở Small Wonder Kuala Lumpur, Per session, khoản phí chịu GST, giá MYR 65, có 4 buổi trong tháng. | Hệ thống tạo khoản phí. | Số tiền là MYR 260.00, chưa gồm GST. | BR-010 |
| AC-020 | Chess là lớp Per month ở centre không có Fee Scheme đang áp dụng. Mia học trọn tháng, Zara bắt đầu 15/02/2027. | Hệ thống tạo khoản phí tháng 02/2027. | Mia: SGD 120.00, To review. Zara: Needs attention, lý do “Chưa có Fee Scheme áp dụng cho centre”. | BR-011 |

## 6.2 BBA-209: US-002 - Xem trước và chuyển sang tạo hóa đơn

### User Story

Là HQ Enrichment team, tôi muốn xem trước khoản phí của từng lớp và từng ngày học được tính, để chắc số tiền đúng trước khi chuyển sang tạo hóa đơn.

### Functional Requirements

| FR ID | Functional Requirement |
|---|---|
| FR-007 | Lọc danh sách lớp theo kỳ phí; xem khoản phí của lớp theo kỳ phí và trạng thái. |
| FR-008 | ==Xem số tiền ước tính của kỳ phí chưa tạo khoản phí.== |
| FR-009 | Xem chi tiết khoản phí: cách tính, từng ngày học và kết quả điểm danh để đối chiếu. |
| FR-010 | Chuyển các khoản phí đã chọn sang tạo hóa đơn. |
| FR-011 | ==Xem số tiền mới và chênh lệch của khoản phí đã chuyển.== |
| FR-012 | Xem lịch sử của khoản phí. |

### Functional Flow - Main

1\. Người dùng mở Learning › Enrichment billing, chọn kỳ phí và chọn một lớp. Hệ thống mở tab Billing của lớp với khoản phí của từng trẻ (FR-007, BR-013, BR-014).
2\. Người dùng mở một khoản phí để xem cách tính và từng ngày học (FR-009).
3\. Người dùng chọn khoản phí, chọn Send to invoicing. Hệ thống hiển thị số trẻ, số khoản phí, cách tính và tổng tiền để xác nhận (FR-010, BR-016).
4\. Người dùng xác nhận. Hệ thống chuyển dữ liệu, đặt trạng thái Sent và ghi lịch sử (FR-010, FR-012, BR-017, BR-018).

### Functional Flow - Alternative

1\. ==Người dùng chọn kỳ phí chưa tạo khoản phí. Hệ thống hiển thị số tiền ước tính, không cho chuyển (FR-008, BR-015).==
2\. Người dùng mở đăng ký hoặc khoản phí từ dòng Needs attention để bổ sung dữ liệu. Hệ thống tính lại (FR-007, BR-012).
3\. Người dùng chọn Cancel ở bước xác nhận. Khoản phí giữ nguyên trạng thái (FR-010).
4\. ==Đăng ký, tạm nghỉ, lịch lớp hoặc điểm danh thay đổi sau khi khoản phí đã chuyển. Hệ thống giữ số tiền đã chuyển, hiển thị số tiền mới và chênh lệch (FR-011, BR-019).==

### Functional Flow - Exceptions

1\. Khoản phí thay đổi sau khi người dùng mở danh sách. Hệ thống không chuyển khoản phí đó và hiển thị số tiền mới (VAL-001).
2\. Khoản phí đã được chuyển trước đó. Hệ thống không chuyển lần nữa (VAL-002).
3\. Không có khoản phí khớp bộ lọc. Hệ thống hiển thị danh sách trống (VAL-003).
4\. Lớp chưa có kỳ phí nào. Hệ thống hiển thị thông báo (VAL-004).

### Business Rules

| BR ID | Quy tắc |
|---|---|
| BR-013 | Màn Enrichment billing có cùng danh sách lớp và các tab Overview, Students, Attendance, History của màn Enrichment, thêm tab Billing. Màn Enrichment không có tab Billing. Enrichment Trainer không thấy tab Billing. |
| BR-014 | HQ Finance chỉ thấy khoản phí Sent. Người dùng chỉ có quyền xem thấy mọi khoản phí, không chọn và không chuyển được. |
| BR-015 | ==Kỳ phí chưa tới ngày tạo khoản phí thì hiển thị số tiền ước tính, trạng thái Estimate: tính theo cùng quy tắc với dữ liệu hiện có, không chọn và không chuyển được.== |
| BR-016 | Chỉ khoản phí To review được chọn để chuyển. |
| BR-017 | Mỗi khoản phí đã chuyển thành một dòng phí của hóa đơn Enrichment, gồm khoản phí, số lượng và giá. Các khoản phí của một trẻ trong cùng kỳ phí có chung một mã nhóm, kể cả khi thuộc nhiều lớp và được chuyển ở các lần khác nhau. Khoản phí Enrichment không gộp với học phí. |
| BR-018 | ==Mỗi khoản phí chỉ được chuyển một lần. Khoản phí Sent chỉ xem, không sửa số tiền đã chuyển.== |
| BR-019 | ==Sau khi khoản phí đã chuyển, nếu đăng ký, tạm nghỉ, lịch lớp hoặc điểm danh thay đổi thì hệ thống tính số tiền mới theo giá và Fee Scheme đã lưu trên khoản phí, rồi hiển thị chênh lệch = số tiền mới − số tiền đã chuyển. Ví dụ: đã chuyển 4 buổi SGD 200, trẻ vắng 1 buổi thì số tiền mới là SGD 150, chênh lệch −SGD 50. Hệ thống không tự sửa hóa đơn và không tự hoàn tiền; HQ Finance xử lý chênh lệch trên hóa đơn (BBA-128).== |

### Validation Rules

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | Số tiền hoặc trạng thái của khoản phí đã đổi so với lúc hiển thị. | Không chuyển khoản phí đó; các khoản phí khác vẫn được chuyển. Hộp Charges not sent hiển thị số tiền cũ, số tiền mới và lý do: “Khoản phí vừa thay đổi. Kiểm tra lại số tiền mới.” |
| VAL-002 | Khoản phí đã ở trạng thái Sent. | Không chuyển khoản phí đó; các khoản phí khác vẫn được chuyển. Hộp Charges not sent hiển thị lý do: “Khoản phí này đã được chuyển.” |
| VAL-003 | Không có lớp hoặc khoản phí khớp tìm kiếm, bộ lọc. | Hiển thị danh sách trống với thông báo “Không có kết quả phù hợp.” |
| VAL-004 | Lớp chưa có kỳ phí nào. | Hiển thị: “Lớp này chưa có kỳ phí.” |

### UI References

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-209: UI-US-002-01 - Enrichment billing | Learning › Enrichment billing: https://prototypeweb-six.vercel.app/index.html?sprint=7&tab=charges |
| BBA-209: UI-US-002-02 - Class billing | Chọn tên lớp; tab Billing |
| BBA-209: UI-US-002-03 - Charge details | Chọn tên trẻ, hoặc ⋯ › View |
| BBA-209: UI-US-002-04 - Send to invoicing | Chọn khoản phí rồi chọn Send to invoicing |
| BBA-209: UI-US-002-05 - Charges not sent | Tự mở khi có khoản phí không chuyển được |

### UI Components / Field Specification

| Trường / Thành phần | Kiểu | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| **Màn Enrichment billing** |  |  |  |  |  |
| Danh sách lớp | Bảng | — | Tên lớp A–Z | FR-007; BR-013 | Cùng cột, tìm kiếm và bộ lọc với danh sách lớp Enrichment. Chọn tên lớp để mở tab Billing. |
| Bộ lọc Billing period | Chọn | — | All | FR-007; BR-014 | ==Các kỳ phí đã tạo khoản phí. Chọn kỳ phí thì chỉ còn các lớp có khoản phí trong kỳ đó; mở lớp thì tab Billing chọn sẵn kỳ này.== |
| **Tab Billing** |  |  |  |  |  |
| Period | Chọn | — | ==Kỳ phí gần nhất đã tạo khoản phí== | FR-007; FR-008; BR-001 | ==Các tháng có ngày học của lớp.== |
| Total amount | Text | — | Tổng các dòng đang hiển thị | FR-007 | Theo tiền tệ. Không gồm khoản phí Needs attention. |
| Ghi chú ước tính | Text | — | ==Hiện khi kỳ phí chưa tạo khoản phí== | BR-015 | ==“Đây là số tiền ước tính. Khoản phí được tạo ngày {ngày}.”== |
| Tìm kiếm | Ô tìm kiếm | — | Trống | FR-007 | Tìm theo tên trẻ. |
| Bộ lọc Status | Chọn | — | All | FR-007 | ==To review, Needs attention, Sent; kỳ chưa tạo khoản phí chỉ có Estimate.== |
| Charges | Bảng | — | Tên trẻ A–Z | ==FR-007; FR-011; BR-007== | ==Cột: ô chọn, Child (kèm ngày bắt đầu và ngày học cuối), Sessions charged, Sessions attended, Quantity, Unit price, Amount, Difference, Status, Actions. Quantity chỉ có ở lớp Per month.== |
| Sessions charged | Số | — | — | ==BR-004; BR-005; BR-008== | ==Số buổi hoặc ngày học được tính phí. Dưới số này ghi số buổi vắng và số buổi tạm nghỉ không tính phí. Khi tính phần kỳ, dưới Quantity ghi số ngày được tính trên số ngày học của lớp.== |
| Sessions attended | Số | — | — | BR-004 | ==Số buổi Present, Trial, Make-up trong kỳ.== |
| ==Difference== | ==Số tiền== | — | ==Trống== | ==FR-011; BR-019== | ==Chênh lệch của khoản phí Sent; trống khi không có chênh lệch.== |
| Ô chọn | Checkbox | — | Chỉ có ở dòng To review | BR-014; BR-016 | Chọn từng dòng hoặc mọi dòng To review đang hiển thị. |
| Actions | Menu | — | Theo trạng thái | FR-009; BR-011 | View; View fee item khi chưa có giá; View enrolment với lý do khác. |
| Fee scheme applied | Text | — | Fee Scheme đang áp dụng cho centre | BR-008; BR-010 | Tên, phiên bản, cách tính phần kỳ, cách tính khi tạm nghỉ; ghi chú số tiền chưa gồm GST, giảm giá, trợ cấp. |
| Send to invoicing | Nút | — | Hiện khi đã chọn dòng | FR-010; BR-016 | Mở hộp xác nhận. |
| **Hộp Charge details** |  |  |  |  |  |
| Thông tin khoản phí | Text | — | — | FR-009 | ==Child, Centre, Class, Billing period, Chargeable period, Fee item, Price model, Price source, Unit price, Fee scheme applied, Sessions charged hoặc Class days charged, Quantity, Calculation, Amount, Status, lý do Needs attention. Khoản phí Sent có chênh lệch thì có thêm Latest amount, Difference.== |
| Ngày học | Bảng | — | Theo ngày | FR-009; BR-004; BR-005; BR-006 | ==Cột: Date (kèm nhãn Public holiday), Attendance, Charged (Yes / No), Amount. Amount chỉ có ở lớp Per session. Buổi Absent của lớp Per session có Charged là No.== |
| Change log | Danh sách | — | Mới nhất trước | FR-012 | ==Tạo, tính lại, chuyển, chênh lệch sau khi chuyển; người thực hiện, thời điểm, số tiền cũ, số tiền mới.== |
| **Hộp Send to invoicing, Charges not sent** |  |  |  |  |  |
| Send to invoicing | Hộp xác nhận | — | — | FR-010; VAL-001; VAL-002 | Class, Period, Children, Charges, Total; bảng Child, Calculation, Amount; nút Cancel, Confirm. |
| Charges not sent | Hộp thông báo | — | Hiện khi có khoản phí không chuyển được | VAL-001; VAL-002 | Child, Class, Previous amount, Latest amount, Reason. |

### Data and Audit

| ID | Yêu cầu |
|---|---|
| DATA-002 | Dữ liệu chuyển sang tạo hóa đơn: mã nhóm, trẻ, centre, kỳ phí, từng dòng (mã khoản phí Enrichment, lớp, khoản phí và phiên bản, số lượng, giá và phiên bản giá, số tiền trước GST), tiền tệ, Fee Scheme và phiên bản. |
| DATA-003 | ==Ghi lịch sử mỗi lần tạo, tính lại, chuyển, đổi chênh lệch: người thực hiện hoặc hệ thống, thời điểm, giá trị cũ, giá trị mới.== |

### Acceptance Criteria

| AC ID | Given | When | Then | Quy tắc liên quan |
|---|---|---|---|---|
| AC-021 | ==Khoản phí tháng 02/2027 đã được tạo. Swimming có khoản phí tháng 02/2027; Art Studio đã đóng từ tháng 01/2027.== | HQ Enrichment team lọc Billing period = February 2027 rồi mở Swimming. | Danh sách có Swimming, không có Art Studio; tab Billing chọn sẵn February 2027, hiển thị khoản phí theo tên trẻ A–Z và tổng tiền. | FR-007 |
| AC-022 | ==Hôm nay là 10/01/2027, Generation day là 24. Swimming học thứ Tư, giá SGD 50; Ethan học trọn tháng 02/2027.== | HQ Enrichment team chọn Period = February 2027. | Dòng của Ethan là Estimate, 4 buổi, SGD 200.00; có ghi chú ước tính; không có ô chọn và nút Send to invoicing. | FR-008; BR-015 |
| AC-023 | Khoản phí tháng 02/2027 của Rayyan ở AC-013. | Người dùng mở Charge details. | Calculation là 2 × SGD 50.00; bảng ngày học có 4 ngày; 10 và 17/02/2027 là Temporary withdrawal, Charged No; 03 và 24/02/2027 là Charged Yes. | FR-009; BR-005 |
| AC-024 | Ethan có khoản phí tháng 02/2027 của Swimming SGD 200.00 và của Mandarin Explorers SGD 140.00, đều To review. | HQ Enrichment team chuyển khoản phí ở lớp Swimming, sau đó ở lớp Mandarin Explorers. | Cả hai khoản phí là Sent, có chung một mã nhóm, gồm 2 dòng, tổng SGD 340.00; không có dòng học phí. | FR-010; BR-017; DATA-002 |
| AC-025 | Hộp xác nhận đang hiển thị 5 trẻ, 5 khoản phí. | HQ Enrichment team chọn Cancel. | 5 khoản phí vẫn là To review. | FR-010 |
| AC-026 | ==Khoản phí tháng 02/2027 của Ethan đã Sent, SGD 200.00.== | HQ Enrichment team sửa ngày kết thúc của Ethan thành 17/02/2027. | ==Trạng thái vẫn là Sent, Amount vẫn là SGD 200.00; Difference là −SGD 50.00.== | ==FR-011; BR-012; BR-018; BR-019== |
| AC-027 | ==Khoản phí tháng 02/2027 của Ethan đã Sent, 4 buổi, SGD 200.00, đã có hóa đơn.== | ==Trainer lưu điểm danh của Ethan ngày 10/02/2027 là Absent, sau đó HQ Enrichment team sửa thành Present.== | ==Sau lần lưu đầu: Latest amount SGD 150.00, Difference −SGD 50.00. Sau khi sửa: không còn chênh lệch. Hóa đơn không đổi trong cả hai lần.== | ==FR-011; BR-019; DATA-003== |
| AC-028 | Khoản phí của Ethan đã được tính lại một lần rồi chuyển. | Người dùng mở Change log. | Có 3 dòng: tạo, tính lại, chuyển; đủ người thực hiện, thời điểm, số tiền. | FR-012; DATA-003 |
| AC-029 | Mei Ling Chua là trainer của Swimming. | Mei Ling Chua, rồi HQ Enrichment team mở Swimming ở màn Enrichment billing; sau đó HQ Enrichment team mở Swimming ở màn Enrichment. | Mei Ling Chua không có tab Billing; HQ Enrichment team có tab Billing ở màn Enrichment billing và không có ở màn Enrichment. | BR-013 |
| AC-030 | Lớp có 3 khoản phí Sent và 2 khoản phí To review. | HQ Finance, rồi người dùng chỉ có quyền xem mở tab Billing. | HQ Finance thấy 3 khoản phí Sent; người dùng chỉ có quyền xem thấy 5 khoản phí; cả hai không có ô chọn và nút Send to invoicing. | BR-014 |
| AC-031 | Tab Billing có 5 dòng To review và 1 dòng Needs attention. | HQ Enrichment team chọn tất cả. | 5 dòng To review được chọn; dòng Needs attention không có ô chọn. | BR-016 |
| AC-032 | Khoản phí tháng 02/2027 của Ethan đã Sent từ một cửa sổ khác. | HQ Enrichment team xác nhận chuyển khoản phí đó lần nữa. | Không chuyển; hiển thị “Khoản phí này đã được chuyển.” | BR-018; VAL-002 |
| AC-033 | HQ Enrichment team đang mở danh sách và chọn khoản phí của Ethan, Noah; khoản phí của Noah vừa được tính lại từ SGD 200.00 thành SGD 150.00. | HQ Enrichment team xác nhận chuyển. | Khoản phí của Ethan là Sent; khoản phí của Noah không chuyển, hộp Charges not sent hiển thị SGD 200.00, SGD 150.00 và lý do ở VAL-001. | VAL-001 |
| AC-034 | Tab Billing không có khoản phí Needs attention. | Người dùng lọc Status = Needs attention. | Danh sách trống, hiển thị “Không có kết quả phù hợp.” | VAL-003 |
| AC-035 | Lớp mới tạo, chưa có buổi học nào trong kỳ phí nào. | Người dùng mở tab Billing. | Hiển thị “Lớp này chưa có kỳ phí.” | VAL-004 |

# 7. Câu hỏi mở

| OQ | Người chốt | Câu hỏi | Bản nháp đang viết theo | Trả lời |
|---|---|---|---|---|
| OQ-001 | Tài chính BBA | ==Buổi trẻ vắng ở lớp Per session: phần chênh lệch được hoàn tiền, trừ vào kỳ sau hay không hoàn?== | ==Hệ thống tính và hiển thị chênh lệch, không tự hoàn tiền (BR-019). Đang chờ tài chính trả lời.== |  |
| OQ-007 | Hai Nguyen | Ranh giới với nhóm Enrichment billing của Sprint 8 (BBA-278 đến BBA-283): BBA-209 dừng ở dữ liệu đã chuyển, hay tạo luôn hóa đơn Unconfirmed? | Dừng ở dữ liệu đã chuyển (DATA-002). |  |
| OQ-010 | Tài chính BBA | ==Lớp Per month chỉ học một phần của tháng, trẻ học đủ mọi ngày của lớp: thu đủ một tháng hay thu theo phần?== | ==Thu đủ một tháng (BR-007).== |  |
| OQ-011 | Tài chính BBA | Enrichment dùng chung Fee Scheme với học phí hay có Fee Scheme riêng? Khi trẻ tạm nghỉ có thu Retention Fee cho Enrichment không? | Dùng chung Fee Scheme của centre; không thu Retention Fee cho Enrichment. |  |
| OQ-012 | Tài chính BBA | Trẻ tạm nghỉ trọn kỳ nên số tiền bằng 0: có chuyển khoản phí này sang tạo hóa đơn không? | Vẫn hiển thị và chuyển được. |  |
| OQ-013 | Tài chính BBA | ==BBA-129 bỏ qua trẻ đang tạm nghỉ khi tạo hóa đơn. Phần phí của những ngày trẻ có học trong tháng đó lập hóa đơn khi nào?== | ==Chưa có quy tắc. Đang chờ tài chính trả lời.== |  |
| OQ-014 | ==Tài chính BBA== | ==Enrichment dùng chung Generation day với học phí hay có ngày riêng? Tháng không có ngày đó thì tạo khoản phí ngày nào?== | ==Dùng chung Generation day của Billing settings (BR-002); chưa có quy tắc cho tháng không có ngày đó.== |  |

# 8. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRS này |
|---|---|
| Khoản phí Enrichment (Charge) | Số tiền Enrichment của một trẻ, ở một lớp, trong một kỳ phí, trước khi tạo hóa đơn. |
| Kỳ phí (Billing period) | ==Tháng mà khoản phí tính cho trẻ.== |
| Thời gian được tính phí (Chargeable period) | Phần của kỳ phí mà trẻ phải trả phí. |
| Buổi đã xếp | Buổi trong lịch đã lưu của lớp, gồm cả buổi dời vì Public Holiday. |
| Số lượng (Quantity) | ==Số buổi, hoặc phần của tháng, được tính phí.== |
| Fee Scheme | Cấu hình của Finance về cách tính phần kỳ khi trẻ bắt đầu, kết thúc hoặc tạm nghỉ. |
| ==Generation day== | ==Ngày trong tháng Finance đặt ở Billing settings để tạo hóa đơn cho kỳ kế tiếp.== |
| ==Chênh lệch (Difference)== | ==Số tiền tính lại trừ số tiền đã chuyển sang tạo hóa đơn.== |
| Giá (Unit price) | Giá chưa gồm GST của khoản phí gắn với lớp. |
| Estimate / To review / Needs attention / Sent | ==Ước tính khi chưa tới ngày tạo khoản phí / chờ kiểm tra / chưa tính được, cần xử lý / đã chuyển sang tạo hóa đơn.== |
