# BBA-67 · Hướng dẫn cho Claude cập nhật FRS

Đọc [bản nháp review v2](BBA-67_Child_Record_Tabs_Draft_Review_v2.md) và [log quyết định](../../../../../../chat-history/bba/BBA-67/2026-11-30_BBA-67_Review.md). Áp dụng lên [FRS tiếng Việt v0.1](../../../../Document/FSD/Sprint%204/BBA-67_Child_Record_Tabs_VI.md) trên nhánh này. Dùng số US/FR/BR/AC của FRS v0.1. Bản frd-draft cũ có cách đánh số và phạm vi khác.

| Mục | Cập nhật |
|---|---|
| Tổng quan và phạm vi | Rà mục 2–5 cho nhất quán với năm tab của một trẻ. Finance cho tạo yêu cầu thay đổi Bill to. Enrolment mở sang Joining & Leaving. Ba tab còn lại chỉ xem. Giữ phần đặc tả ở mức nghiệp vụ. |
| US-001 | Cập nhật FR-002/003, BR-002/003, luồng chính/phụ/ngoại lệ, DATA-001 và AC-002. Mở biểu mẫu đúng loại và đúng trẻ. Chỉ ghi History khi lưu thành công trong Joining & Leaving. Ghi loại yêu cầu, người thực hiện và thời điểm lưu. Mở biểu mẫu, hủy trước khi lưu hoặc lưu thất bại thì không ghi sự kiện tạo yêu cầu. Dùng “lưu” xuyên suốt US-001. |
| US-002 | Giữ FR-004 và BR-004/005 ở chế độ chỉ xem. Đưa chi tiết ngày/lý do rút, thông tin kết quả hoàn tiền và lịch sử đổi chương trình vào phần đề xuất chờ xác nhận theo mục 6 của bản nháp. Giữ nguyên nghiệp vụ Learning và Parents App. |
| US-003 | Cập nhật FR-005/006, BR-006/007, luồng, bảng trường và AC-007/008. Mỗi ngày có dữ liệu một dòng, mới nhất trước. Tách Nhiệt độ lúc đưa và Nhiệt độ lúc đón theo BBA-73 BR-003/AC-011. Ô thiếu hiện “—”. Giữ bảng chỉ xem và phạm vi cột theo bản nháp. |
| US-004 | Dùng “tạo yêu cầu” xuyên suốt User Story nếu nhắc thao tác, FR-008, BR, luồng, mô tả Save/Cancel, Data and Audit và AC. Nút Save tạo yêu cầu chờ duyệt. Giá trị hiện hành giữ trong lúc chờ hoặc khi bị từ chối. Sau duyệt xóa, giữ Billing To và hiện “—”. Bổ sung hai ca nghiệm thu thêm/xóa được duyệt bằng mã chưa sử dụng. Giữ nguyên BR-018 chính xác “Mỗi lần thêm, sửa, xóa Bill to ghi changelog.” Giữ tham chiếu My approvals và BBA-52/53. |
| US-005 | Chỉ mở và đọc cuộc trò chuyện lớp. Giữ phạm vi xem lớp trước theo quyền đã cấp. Ghi quyền xem Centre cũ là câu hỏi mở. Giữ tham chiếu FR-009/010 và BR-019–021 cho luồng, UI và AC. |

Trước khi bàn giao, rà lại phần tổng quan, luồng, trường hiển thị và tiêu chí nghiệm thu để mỗi hành vi có cùng cách diễn đạt. Kiểm tra tham chiếu FR/BR/AC sau khi thêm ca mới. Giữ các mã hiện hữu và trả về diff FRS cùng danh sách các điểm nghiệp vụ còn mở.
