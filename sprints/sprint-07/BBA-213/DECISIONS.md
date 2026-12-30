# Quyết định — BBA-213 (append-only)


- 30/12/2026 — v0.2 viết lại theo prototype Progress reports (a414327) và ghim của user #1–#32. Báo cáo do giáo viên chủ nhiệm / HQ Admin tạo theo lớp và kỳ; mỗi tháng một báo cáo; nhiều giáo viên; một ngôn ngữ, một tổng kết mỗi trẻ; bỏ Skip; 6 trạng thái; ngày phát hành = ngày cuối kỳ (#25, #26).
- Ghim #29–#32 (còn mở trên prototype) đã viết vào tài liệu: trẻ chưa đủ 3 tháng không hiển thị; danh sách bỏ lọc trạng thái, lọc kỳ và các ô số.
- Chờ chốt: BBA-117 (Held/Released) lệch với ngày phát hành tự động; WBS yêu cầu tổng kết cả Anh và Trung; duyệt hàng loạt ngoài phạm vi SRS; ai viết tổng kết tiếng Trung (theo prototype: các giáo viên của báo cáo).

- 30/12/2026 chiều — v0.3: duyệt, trả lại nằm ở ⋯ của trẻ và của lớp, bỏ tab Report approvals (#34, #36, #38); Remark required theo mức điểm (#33); Child status (#35); thêm OQ-008 cách tính 3 tháng (#29). Phát hành báo cáo tách thành FRS nội bộ riêng (user), theo #37, #40, #41. BBA-115 cần thêm cờ Remark required.

- 30/12/2026 (user) — Bổ sung BR-LRN-027 vào v0.3 (FR-006, BR-011, AC-011): giáo viên hiện tại của lớp xem báo cáo các kỳ trước của trẻ, kể cả ở lớp cũ, qua ⋯ › Past reports, chỉ xem. Prototype chưa có lệnh này.

- 30/12/2026 (user) — KHÔNG phân công giáo viên theo domain. Lớp đông thì thêm giáo viên vào chấm phụ; mọi giáo viên của báo cáo chấm mọi trẻ, mọi lĩnh vực, viết tổng kết. Thay BR-LRN-019 của SRS và cách phân công trên prototype. Bỏ OQ-005.

- 30/12/2026 (user) — Không cho xóa báo cáo của lớp (BR-009). Giáo viên chấm: cấu hình đơn giản, chỉ chọn danh sách, không set từng domain; user coi BR-LRN-019 là linh hoạt, không cần sửa SRS. User đang sửa bản Word riêng (BR-008 dạng dòng) — cần lấy file của user trước lần sửa sau.

- 30/12/2026 (user) — Remarks chỉ bắt buộc khi Rating scale đặt mức điểm đó là bắt buộc nhập Remarks (FR-006, BR-013).

- 30/12/2026 (user) — Ngôn ngữ báo cáo KHÔNG chọn; báo cáo tự hiển thị theo ngôn ngữ của từng trẻ (FR-008, BR-012), thay ghim #7. Nơi lưu ngôn ngữ của trẻ: OQ-009. Prototype còn ô chọn Report language.

- 30/12/2026 (user) — Nộp báo cáo phải có chữ ký (BR-018). Cách ký theo trang mẫu lovable: nhập họ tên đầy đủ vào Signature. BA suy ra: ký một lần khi nộp hàng loạt, nộp lại phải ký lại. OQ-010 hỏi BBA. Prototype chưa có ô này.

- 30/12/2026 (user, file Word) — v0.4 gộp bản user chỉnh tay: CHỈ HQ Admin tạo báo cáo và phân công giáo viên; mọi giáo viên được phân công chấm mọi trẻ; bỏ hiển thị mờ kỳ đã có báo cáo; bỏ câu HQ Released sớm; không nhắc tài liệu nội bộ trong FRS. Phần câu hỏi trong tài liệu chỉ giữ OQ-008 (3 tháng), không thêm lại.
- Điểm chưa chốt, giữ ngoài tài liệu: giới hạn ký tự tổng kết; BBA-117 Held/Released lệch ngày phát hành tự động; WBS cần tổng kết Anh và Trung; trẻ thôi học / chuyển lớp giữa kỳ; duyệt hàng loạt ngoài phạm vi SRS; ngôn ngữ của trẻ lấy ở đâu; chữ ký gõ tên hay vẽ, CD có ký không, phụ huynh có thấy không.

- 30/12/2026 (user) — Bỏ hẳn tùy chọn "Chỉ điền chỗ còn trống" khi chấm hàng loạt: mức điểm, tổng kết đã nhập thay phần đang có; No change / để trống thì giữ (BR-016). Prototype còn ô này.

- 30/12/2026 — Drive: đã thay bản 23/12 bằng nội dung v0.4 (nhãn 0.1). FRS nội bộ Phát hành báo cáo và BBA-235 chưa đưa lên.

- 30/12/2026 — Đã dịch bản EN từ v0.4 (đúng bản trên Drive); thông báo lỗi lấy tiếng Anh của prototype, riêng chữ ký lấy từ trang mẫu lovable. Đã đưa EN lên Drive, thư mục EN, 30/12.
