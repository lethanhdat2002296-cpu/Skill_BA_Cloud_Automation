# BBA-67 · Child Record Tabs

**Bản nháp review v2 cho FRS v0.1** · Busy Bees Asia SMS · Children & Families → Child Record

## 1. Phạm vi

BBA-67 mô tả thông tin tổng quan của **một trẻ** trên năm tab Enrolment, Enrichment, Attendance, Finance và Communication. Người dùng xem thông tin trong phạm vi được cấp. Enrichment, Attendance và Communication chỉ xem. Enrolment cho mở màn hình xử lý ghi danh theo quyền. Finance cho tạo yêu cầu thay đổi Bill to theo quyền.

Header, Overview, chỉnh sửa hồ sơ trẻ và màn hình History tham chiếu BBA-66. Guardians, Health, Documents, Flag và Parents App nằm ngoài BBA-67. Quy tắc xử lý ghi danh, đăng ký chương trình, bàn giao trẻ, tài chính và trao đổi lớp thuộc các nghiệp vụ tương ứng.

## 2. Enrolment · US-001

**Thay đổi đề xuất:** Sửa FR-002, FR-003, BR-002, BR-003, luồng chính và AC-002 để phân biệt lúc mở màn hình với lúc tạo yêu cầu. Giữ FR-001 về danh sách các lần ghi danh.

| Mục | Câu chữ đề xuất |
|---|---|
| FR-002 / BR-002 | Người dùng có quyền chọn Start withdrawal, Start temporary withdrawal hoặc Start transfer tại tab Enrolment. Hệ thống mở màn hình tạo đúng loại yêu cầu trong Joining & Leaving cho trẻ đang xem. Việc lưu yêu cầu và cập nhật trạng thái ghi danh thực hiện theo Joining & Leaving. |
| FR-003 / BR-003 | Khi yêu cầu được lưu thành công trong Joining & Leaving, History của trẻ hiển thị loại yêu cầu, người thực hiện và thời điểm lưu. Nếu người dùng chỉ mở màn hình, hủy trước khi lưu hoặc lưu thất bại, History không có dòng ghi nhận tạo yêu cầu. |

**Luồng chính:** Mở tab → xem các lần ghi danh → chọn thao tác theo quyền → mở biểu mẫu đúng trẻ và đúng loại yêu cầu → lưu yêu cầu trong Joining & Leaving → xem sự kiện lưu thành công trong History.

**Nghiệm thu thay AC-002:** (a) Chọn Start transfer cho trẻ A thì mở đúng biểu mẫu Transfer của trẻ A, lịch sử chưa có dòng tạo yêu cầu. (b) Lưu thành công thì History có loại yêu cầu, người thực hiện và thời điểm lưu. (c) Hủy hoặc lưu thất bại thì không xuất hiện dòng tạo yêu cầu. Giữ AC-003 cho người chỉ có quyền xem.

## 3. Attendance · US-003

**Đối chiếu BBA-73:** BR-003 và AC-011 phân biệt nhiệt độ lúc đưa với nhiệt độ lúc đón. Đề xuất dùng hai cột tương ứng thay cho cột Nhiệt độ chung của BBA-67. Đây là đề xuất cho tab hồ sơ trẻ. BBA-73 đặc tả màn hình Daily Operations → Attendance.

| Mục | Câu chữ đề xuất |
|---|---|
| FR-005 / BR-006 | Tab hiển thị bảng đưa/đón của trẻ đang xem, mỗi ngày có dữ liệu một dòng, ngày mới nhất trước. Các cột gồm Ngày, Giờ đến, Giờ về, Nhiệt độ lúc đưa (°C), Nhiệt độ lúc đón (°C). Ô chưa có giá trị hiển thị “—”. |
| FR-006 / BR-007 | Người dùng có quyền chỉ xem thông tin trên tab. Việc ghi nhận hoặc bổ sung thông tin đưa/đón thực hiện theo BBA-73. Việc ghi nhận nhiệt độ thực hiện theo BBA-74. |
| VAL-002 | Trẻ chưa có dữ liệu đưa/đón thì hiển thị bảng rỗng. |

**Nghiệm thu thay AC-007 và AC-008:** Có giờ đến 08:03, giờ về 17:20, nhiệt độ lúc đưa 36,6 °C và lúc đón 36,8 °C thì bốn giá trị xuất hiện cùng ngày, đúng cột. Khi trẻ mới đến, giờ về và nhiệt độ lúc đón hiển thị “—” nếu chưa có. Số đo bổ sung trong ngày không thay thế nhiệt độ lúc đưa hoặc lúc đón. Thông tin bổ sung trên SMS theo BBA-73 chỉ xuất hiện sau khi được duyệt. Giữ AC-009 và AC-010 về chế độ chỉ xem và bảng rỗng.

**Ranh giới hiển thị:** Bản nháp giữ bảng ngắn theo phạm vi BBA-67. Kết quả Có mặt/Vắng, người đưa/đón, ảnh, xe đưa rước, bộ lọc và xuất dữ liệu không được bổ sung vào tab trong bản nháp này.

## 4. Finance · US-004

**Thay đổi đề xuất:** Sửa câu chữ FR-007, FR-008, BR-016 và BR-017 để nêu rõ ngoại lệ Bill to. Bổ sung ca nghiệm thu thêm và xóa được duyệt, cùng cách hiển thị sau khi xóa.

| Mục | Câu chữ đề xuất |
|---|---|
| FR-007 / BR-008 | Tab hiển thị Billing To, GIRO and CDA accounts, Payment Schedule, Deposit, Invoices, Payments / Transactions và Discounts. Thao tác thay đổi trên tab áp dụng riêng cho trường Bill to. |
| FR-008 / BR-016 | Người dùng có quyền được tạo yêu cầu thêm Bill to khi chưa có giá trị, sửa giá trị hiện hành hoặc xóa giá trị hiện hành. Khi thêm hoặc sửa, chọn Parent hoặc Company. |
| BR-017 | Trong lúc chờ duyệt hoặc khi yêu cầu bị từ chối, tiếp tục hiển thị giá trị hiện hành. Sau khi duyệt thêm hoặc sửa, hiển thị giá trị đã duyệt. Sau khi duyệt xóa, giữ khối Billing To và hiển thị Bill to là “—”. |
| BR-018 | Mỗi lần thêm, sửa, xóa Bill to ghi changelog. |

| Ca nghiệm thu bổ sung | Kết quả |
|---|---|
| Chưa có Bill to. Người có quyền tạo yêu cầu thêm Parent. | Bill to hiển thị “—” khi chờ duyệt. Sau khi duyệt, Bill to hiển thị Parent. |
| Bill to đang là Company. Người có quyền tạo yêu cầu xóa. | Trong lúc chờ duyệt vẫn hiển thị Company. Sau khi duyệt xóa, khối Billing To vẫn hiện và dòng Bill to hiển thị “—”. |

Thao tác duyệt thực hiện trong My approvals theo BBA-52 và BBA-53. Giữ các ca hiện có về sửa được duyệt, xóa bị từ chối và quyền xem/chỉnh sửa. Hai khối Tóm tắt và Needs attention tiếp tục thuộc backlog.

## 5. Communication · US-005

**Phạm vi đề xuất:** Xem cuộc trò chuyện chung của lớp hiện tại của trẻ. Giữ trường hợp giáo viên đang phụ trách trẻ xem được các cuộc trò chuyện lớp trước theo FR-010 và BR-020 của v0.1, trong phạm vi được cấp. Không mở rộng quyền xem sang Centre cũ khi chưa xác nhận quy tắc chuyển Centre.

**Câu chữ cho User Story:** “Là người dùng có quyền, tôi muốn xem cuộc trò chuyện của lớp liên quan đến trẻ trên hồ sơ trẻ để tra cứu nội dung đã trao đổi.”

**Câu chữ cho BR-021:** “Người dùng được mở và đọc các cuộc trò chuyện được phép xem trên tab Communication. Tab không có thao tác soạn, gửi, trả lời, chỉnh sửa hoặc xóa tin nhắn và không phát sinh thông báo.” Chỉ mô tả cuộc trò chuyện lớp theo FRS hiện tại. Announcements, Inquiries, Surveys/Consents và Notifications không được bổ sung thành các mục riêng.

**Nghiệm thu:** Người có quyền xem được thread lớp hiện tại. Giáo viên đang phụ trách trẻ xem được thread lớp trước trong phạm vi được cấp. Người dùng có thể mở để đọc và không thấy ô nhập hoặc nút gửi. Khi trẻ chuyển Centre, chỉ hiển thị lịch sử thuộc phạm vi xem đã được cấp.

## 6. Enrichment · US-002

**Bản nháp để duyệt:** Giữ FR-004, BR-004 và BR-005 về bảng chương trình chỉ xem. Giữ các trạng thái Waiting, Active, Completed, Withdrawn. Bổ sung chi tiết hiển thị dưới đây nếu BBA muốn đưa nội dung từ bản review Git vào hồ sơ trẻ.

| Tình huống | Nội dung hiển thị đề xuất |
|---|---|
| Lớp đang học | Trạng thái Active. Nếu chưa có ngày kết thúc, End date hiển thị “—”. |
| Phụ huynh rút qua Parents App | Trạng thái Withdrawn, ngày rút và lý do đã ghi nhận nếu có. Chỉ hiển thị “No refund” khi nghiệp vụ Enrichment đã xác định kết quả đó. |
| Trẻ đổi chương trình | Hiển thị hai dòng với trạng thái và ngày tương ứng của chương trình cũ và mới. Khi có thông tin về việc đổi, hiển thị tên chương trình liên quan và ngày báo nếu đã ghi nhận. |

**Nghiệm thu đề xuất:** (a) Lớp đang học chưa có ngày kết thúc hiển thị Active và End date “—”. (b) Hồ sơ có lần rút Little Chefs qua Parents App với lý do đã ghi nhận thì hiển thị ngày và lý do trên dòng Withdrawn. (c) Trẻ đổi từ Piano sang Dance thì hiển thị hai dòng tương ứng, mỗi dòng dùng ngày và trạng thái thực tế. Chỉ xem trên tab. Thời hạn báo trước, thao tác rút/đăng ký và quy tắc hoàn tiền thuộc Learning → Enrichment.

## 7. Quyết định sau review

- **Attendance:** Dùng hai cột nhiệt độ lúc đưa và lúc đón.
- **Finance:** Sau khi duyệt xóa, giữ khối Billing To và hiển thị Bill to là “—”. Giữ nguyên BR-018 của FRS gốc.
- **Communication:** Giữ phạm vi mở và đọc. Quyền xem thread của Centre cũ vẫn cần xác nhận theo nghiệp vụ Communication.
- **Enrichment:** Giữ các câu chữ hiển thị ở mục 6 làm đề xuất để áp dụng khi BBA xác nhận phạm vi bổ sung.

## Tài liệu đối chiếu

- [BBA-67 · Bản FSD tổng hợp trong Git](https://github.com/lethanhdat2002296-cpu/Skill_BA_Cloud_Automation/blob/ccr-dba2efbb-fdrbzc/projects/bba/Document/FSD/Sprint%204/BBA-67_Child_Record_Tabs_VI.md)
- [BBA-67 · Comment review trong Git](https://github.com/lethanhdat2002296-cpu/Skill_BA_Cloud_Automation/blob/ccr-dba2efbb-fdrbzc/projects/bba/_review/sprint4-qa/by-frd/BBA-67/drive-comments.md)
- [BBA-67 · Bản nháp cập nhật trong Git](https://github.com/lethanhdat2002296-cpu/Skill_BA_Cloud_Automation/blob/ccr-dba2efbb-fdrbzc/projects/bba/_review/sprint4-qa/frd-draft/BBA-67_Child_Record_Tabs_Update_Draft.md)
