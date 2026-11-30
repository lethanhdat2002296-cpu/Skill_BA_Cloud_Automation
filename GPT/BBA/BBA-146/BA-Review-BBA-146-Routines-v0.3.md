# BA Review — BBA-146 Routines (Parents App)

- Ngày review: 30/11/2026
- Module: Parents App — Daily life
- Tài liệu nguồn: Sprint 5, FRD-4.1.2.01_Routines v0.2 (27/11/2026); FRS BBA-78 Daily Routines View and Edit Web v0.1; đối chiếu BBA-145 và BBA-148 trong Sprint 5.
- Mục tiêu: Claude cập nhật riêng FRS BBA-146 lên v0.3 theo quyết định BA; không sửa các ticket nguồn.
- Trạng thái: BA đã thống nhất hướng sửa trong chat; chưa có xác nhận/phê duyệt của khách hàng BBA.

## 1. Quyết định BA (ưu tiên cao nhất)

Giữ 2 User Story, giảm từ 6 xuống 4 FR. Đánh số lại liên tục theo yêu cầu trực tiếp của BA, là ngoại lệ đối với quy ước giữ mã cũ của repo; giữ bảng mapping dưới đây để truy vết.

| FR v0.2 | FR v0.3 | Nội dung | Quyết định |
|---|---|---|---|
| FR-001 | FR-001 | Hiển thị Routine theo trẻ, ngày | Đổi tên và tinh gọn |
| FR-002 | FR-002 | Lọc theo loại Routine và chọn ngày | Giữ |
| FR-003 | — | Hiển thị lý do ngày không có Routine | Bỏ |
| FR-004 | — | Thông báo Daily routines updated khi check-out | Bỏ |
| FR-005 | FR-003 | Viết Note from home | Giữ |
| FR-006 | FR-004 | Chỉnh sửa Note from home và ghi lịch sử | Giữ |

**Nguyên tắc:** Parents App chỉ hiển thị Routine để phụ huynh theo dõi. Không tạo/sửa/xoá Routine, không cấu hình danh mục, Applicable, Mandatory, Visible to Parents. Không đặc tả cứng danh mục 4 hoặc 5 loại Routine tại BBA-146; Mood không phải vấn đề cần quyết định trong ticket này. Hiển thị nội dung Routine được phép xem từ nghiệp vụ nguồn, không phân biệt nguồn ghi nhận. Không tự bổ sung Mood vào Phase 1 hay thay đổi BBA-78/BBA-148. Quyền hiển thị là điều kiện nghiệp vụ được áp dụng, không phải chức năng cấu hình trên Parents App.

## 2. Scope

In Scope: xem Routine theo trẻ/ngày; nội dung, thời gian, ghi chú và ảnh nếu có; lọc loại Routine; chọn ngày trong khoảng cho phép; xem lịch sử; tạo/sửa Note from home trong ngày; xem ghi chú ngày trước.

Out of Scope: ghi/sửa/xoá Routine, quản lý danh mục/cấu hình Routine, xác định nguyên nhân ngày trống (Closure/Public holiday/On leave/Absent), thông báo Routine và cài đặt thông báo, Attendance/Temperature/check-out, Child Switcher (BBA-145), giáo viên đọc ghi chú trên Teacher App (BBA-148), bình luận/thả cảm xúc/dịch tự động. Không mở rộng thành chat.

## 3. Functional requirements v0.3

| US | FR | Yêu cầu |
|---|---|---|
| US-001 — Xem Routine | FR-001 | Hiển thị Routine theo trẻ, ngày: Hệ thống hiển thị thông tin Routine của trẻ đang được chọn theo ngày được chọn. |
| US-001 | FR-002 | Hệ thống cho phép phụ huynh lọc theo loại Routine và chọn ngày khác trong khoảng từ ngày bắt đầu học đến hôm nay. |
| US-002 — Note from home | FR-003 | Hệ thống cho phép phụ huynh viết một Note from home cho trẻ trong ngày hiện tại. |
| US-002 | FR-004 | Hệ thống cho phép phụ huynh chỉnh sửa Note from home của ngày hiện tại và ghi lịch sử mỗi lần chỉnh sửa. |

US-001: mở Routines → xem trẻ đang chọn, mặc định hôm nay → đổi ngày/lọc nếu cần → xem nội dung, ghi chú, ảnh. Empty state thông thường nếu không có dữ liệu/kết quả lọc; không suy diễn nguyên nhân vắng mặt. Lỗi tải hiển thị lỗi theo quy chuẩn chung; không có quyền thì từ chối.

US-002: mở ngày hiện tại → Add note nếu chưa có / Edit nếu đã có → nhập → Save → hiển thị nội dung, người lưu gần nhất và thời điểm. Cancel không lưu; ngày trước chỉ xem; lỗi lưu giữ nội dung đang nhập; không có quyền thì từ chối.

## 4. Business Rules (đánh số lại)

| ID | Quy tắc |
|---|---|
| BR-001 | Chỉ xem Routine của trẻ liên kết với tài khoản trong phạm vi được phép. |
| BR-002 | Hiển thị thông tin Routine từ nghiệp vụ ghi nhận liên quan; phụ huynh không tạo/sửa/xoá Routine. Không đặc tả cứng các loại Routine. |
| BR-003 | Hiển thị theo trình tự thời gian; bộ lọc mặc định All và chỉ cung cấp loại được phép hiển thị. |
| BR-004 | Hiển thị nội dung mới nhất sau chỉnh sửa; không hiện Routine đã xoá; không hiện tên nhân viên ghi nhận theo quy tắc v0.2. |
| BR-005 | Ngày giờ theo múi giờ Centre; DD/MM/YYYY và 24 giờ. |
| BR-006 | Tối đa một Note from home/trẻ/ngày; phụ huynh liên kết với trẻ có thể xem và sửa chung trong ngày. Kế thừa v0.2, chờ xác nhận OQ-001. |
| BR-007 | Tạo/sửa ghi chú ngày hiện tại theo giờ Centre (đến hết ngày); ngày trước chỉ xem. |
| BR-008 | Nội dung ghi chú 1–500 ký tự. |
| BR-009 | Nhân viên không sửa/xoá Note from home. Không bổ sung thao tác xoá cho phụ huynh. |
| BR-010 | Mỗi lần lưu ghi nhận nội dung, người thao tác và thời điểm; màn hình hiện người lưu gần nhất và thời điểm. |

VAL-001: không chọn ngày trước ngày bắt đầu học hoặc sau hôm nay.
VAL-002: ghi chú trống không được lưu.
VAL-003: không nhập vượt quá 500 ký tự.

## 5. UI và thông tin nghiệp vụ

US-001: trẻ đang chọn, bộ chọn ngày, bộ lọc loại Routine, thông tin Routine theo thời gian, ghi chú, ảnh (xem toàn màn hình), empty state thông thường. Giữ tham chiếu UI hiện có nếu phù hợp, không thiết kế lại prototype nếu chưa được yêu cầu.

US-002: nội dung ghi chú, ô nhập, bộ đếm ký tự, người lưu gần nhất, thời điểm, Add note/Edit/Save/Cancel.

DATA-001: xem Routine không làm thay đổi thông tin ghi nhận.
DATA-002: ghi nhận Note from home theo trẻ và ngày.
DATA-003: lưu lịch sử tạo/sửa ghi chú (nội dung, người thao tác, thời điểm) ở mức nghiệp vụ. Không đặc tả database, API hoặc cơ chế kỹ thuật.

## 6. Acceptance Criteria (đề xuất cập nhật, đánh số liên tục)

| AC | Given | When | Then | Trace |
|---|---|---|---|---|
| AC-001 | Trẻ có Routine trong ngày | Mở Routines | Hiển thị đúng trẻ/ngày theo trình tự thời gian | FR-001 |
| AC-002 | Có nhiều loại Routine | Chọn một loại | Chỉ hiện Routine thuộc loại được chọn | FR-002 |
| AC-003 | Không có Routine phù hợp bộ lọc | Lọc | Hiện trạng thái không có kết quả | FR-002 |
| AC-004 | Routine bị xoá | Mở Routines | Không hiển thị bản ghi đã xoá | FR-001; BR-004 |
| AC-005 | Đang xem Routine | Xem thao tác | Không có tạo/sửa/xoá Routine | FR-001; BR-002 |
| AC-006 | Mở bộ chọn ngày | Chọn ngày ngoài phạm vi | Không cho chọn | FR-002; VAL-001 |
| AC-007 | Routine không được phép hiển thị | Mở Routines | Không hiển thị Routine đó | FR-001; BR-001; BR-003 |
| AC-008 | Routine đã sửa | Xem lại | Hiển thị nội dung mới nhất | FR-001; BR-004 |
| AC-009 | Routine có ảnh | Chọn ảnh | Xem ảnh toàn màn hình | FR-001 |
| AC-010 | Phụ huynh không có quyền với trẻ | Truy cập Routine | Từ chối xem | FR-001; BR-001 |
| AC-011 | Trẻ chưa có ghi chú hôm nay | Nhập hợp lệ và Save | Hiển thị ghi chú, người lưu và thời điểm | FR-003 |
| AC-012 | Đã có ghi chú hôm nay | Mở Note from home | Hiển thị ghi chú và Edit, không Add note | FR-003; FR-004; BR-006 |
| AC-013 | Có ghi chú hợp lệ | Sửa và Save | Hiển thị nội dung mới nhất, ghi lịch sử | FR-004; BR-010 |
| AC-014 | Có ghi chú ngày trước | Chọn ngày đó | Chỉ xem, không Add note/Edit | FR-003; FR-004; BR-007 |
| AC-015 | Ghi chú trống | Thực hiện lưu | Không cho lưu | VAL-002 |
| AC-016 | Đã nhập 500 ký tự | Nhập thêm | Không vượt 500 ký tự | VAL-003 |
| AC-017 | Đang tạo/sửa ghi chú | Cancel | Không lưu nội dung đang thao tác | FR-003; FR-004 |
| AC-018 | Đã nhập ghi chú | Save không thành công | Hiện lỗi và giữ nội dung nhập | FR-003; FR-004 |

Rà soát khi cập nhật: bổ sung AC nếu cần cho empty state theo ngày, xem ngày quá khứ, quyền tạo/sửa ghi chú, lọc theo quyền hiển thị và tình huống phụ huynh khác sửa chung; không biến các AC thành FR độc lập, không thêm nghiệp vụ mới. Các AC đề xuất chưa được khách hàng phê duyệt.

## 7. Dependencies và Open Questions

Dependencies giữ: BBA-145 (trẻ đang chọn); BBA-78 và BBA-148 (thông tin Routine); Children & Families (quyền xem và ngày bắt đầu học); BBA-148 (giáo viên đọc Note from home). Bỏ BBA-150/check-out, lịch Closure/Public holiday, nghỉ phép, cài đặt Notifications khỏi dependencies của BBA-146.

| OQ | Câu hỏi cần xác nhận | Giả định hiện tại | Ảnh hưởng |
|---|---|---|---|
| OQ-001 | Các phụ huynh liên kết cùng trẻ có được sửa chung ghi chú? | Có, một ghi chú/trẻ/ngày (v0.2). | FR-003/004 |
| OQ-002 | Có được sửa ghi chú sau khi trẻ về nhà? | Có, miễn còn trong ngày hiện tại. | FR-004 |
| OQ-003 | Khi chuyển Centre/tái nhập học, phạm vi xem lịch sử là gì? | Theo phạm vi được phép, chưa chốt chính sách cụ thể. | FR-001/002 |

Xoá OQ cũ về gửi thông báo và cấp/role cấu hình Shown to parents khỏi BBA-146. Không đưa lại câu hỏi Mood, Sleeping, hoặc quy tắc ghi nhận vào scope ticket; nếu có bất nhất ở nghiệp vụ nguồn, ghi nhận ngoài ticket để BA phụ trách xử lý.

## 8. Checklist bàn giao cho Claude

- [ ] Đọc mục BBA-146 v0.2 trong Sprint 5, cập nhật riêng mục đó lên v0.3.
- [ ] Giữ 2 US, đúng 4 FR với mapping tại mục 1; không còn tham chiếu nhầm FR cũ.
- [ ] Cập nhật mục đích, scope, actors, phân rã, flow chính/thay thế/ngoại lệ, BR, VAL, UI fields, DATA, AC, dependencies, OQ, thuật ngữ và version history.
- [ ] Xoá quy tắc/tham chiếu/AC về xác định nguyên nhân ngày trống và notification; chỉ giữ empty state thông thường.
- [ ] Không thêm cấu hình Routine vào Parents App; không cố định Mood hay số loại Routine.
- [ ] Rà soát truy vết US–FR–BR–VAL–AC; đánh số lại liên tục theo yêu cầu BA.
- [ ] Giữ nguyên chính sách Note from home chưa có yêu cầu thay đổi, phân biệt giả định và quyết định đã chốt.
- [ ] Đặc tả thuần nghiệp vụ, tiếng Việt; không đưa API, database, kiến trúc, NFR hoặc giải pháp kỹ thuật vào scope.
- [ ] Không tự phê duyệt, không sửa BBA-78/BBA-145/BBA-148 hoặc ticket khác.

Giới hạn: chưa xác minh backlog Plane, Q&A Q-86 và prototype trực tiếp; không coi đề xuất v0.3 là yêu cầu khách hàng đã duyệt. Bản bàn giao chỉ chứa tóm tắt nghiệp vụ, không chứa đường dẫn tài liệu nội bộ hoặc dữ liệu cá nhân thật vì repository đang Public.
