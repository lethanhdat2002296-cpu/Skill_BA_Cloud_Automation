# Functional Requirements Specification — Ghi sinh hoạt cho nhiều trẻ

**Dự án:** Busy Bees Asia SMS · **Module:** Teacher App — Teaching day · **Tính năng:** BBA-148 Routines – bulk record  
**Mã tài liệu:** FRS-4.2.1.04_Routines_Bulk_Record · **Sprint:** 5 · **Phiên bản:** 0.2 · **Trạng thái:** BẢN NHÁP CHỜ XÁC NHẬN · **Ngày:** 01/12/2026  
**Người soạn:** Business Analysis · **Người rà soát:** HaiNguyen · **Người duyệt:** BBA

## 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 26/11/2026 | Business Analysis | Khởi tạo | HaiNguyen |

**Mức sẵn sàng:** Tài liệu gồm User Story, yêu cầu chức năng, quy tắc nghiệp vụ, quy tắc kiểm tra dữ liệu và tiêu chí nghiệm thu. Các mã OQ là câu hỏi còn chờ xác nhận.

## 2. Mục đích và bối cảnh

Trên Teacher App, giáo viên có thể xem tình trạng ghi sinh hoạt (routine) của lớp trong ngày. Giáo viên nhập thông tin một lần cho nhiều trẻ được chọn, điều chỉnh riêng cho từng trẻ nếu cần, rồi lưu một bản ghi riêng cho mỗi trẻ. Các loại routine gồm Meals, Milk, Sleep, Toileting & nappy changes và Mood. Giáo viên cũng có thể xem, sửa hoặc xóa routine đã ghi.

Teacher App và SMS Web (BBA-78) dùng cùng bộ dữ liệu routine. Cách nhập trên Teacher App hỗ trợ ghi nhanh cho nhiều trẻ trong lớp.

## 3. Phạm vi chức năng

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Xem tình trạng ghi sinh hoạt của lớp trong ngày, gồm trẻ chưa có routine nào và các routine bắt buộc còn thiếu. Ghi cho nhiều trẻ được chọn và điều chỉnh riêng từng trẻ. Gửi thông báo cho phụ huynh khi tạo mới thành công. Xem routine trong ngày của một trẻ, sửa hoặc xóa routine đã ghi. | Điểm danh và nhiệt độ (Attendance App), xem routine trên Parents App (BBA-146), cấu hình loại routine áp dụng, loại bắt buộc, Visible to Parents theo cấp lớp và danh mục món ăn (SMS, BBA-78). Phạm vi này cũng loại trừ thiết lập khung giờ ngủ của lớp, báo cáo routine, lọc theo nguồn ghi nhận, xem lịch sử đầy đủ (SMS) và ghi tắm (showering) (PRD BR-3.7; SRS BR-TCH-027). Note from home cũng nằm ngoài phạm vi (OQ-02). |

## 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| Giáo viên (Teacher) | Lớp được phân công. | Xem, tạo, sửa và xóa routine của trẻ trong lớp được phân công. Phạm vi sửa và xóa còn chờ xác nhận ở OQ-01 và OQ-06. |
| Senior Teacher | Lớp được phân công. | Có cùng quyền với Teacher. |
| System | Dữ liệu routine, danh sách lớp, phân công giáo viên, điểm danh trong ngày và cấu hình routine theo cấp lớp (BBA-78). | Hiển thị danh sách trẻ của lớp cùng kết quả điểm danh. Khi lưu, hệ thống tạo bản ghi riêng cho từng trẻ được chọn, tính thời gian từ lần ghi gần nhất và thời lượng ngủ, ghi lịch sử thao tác, gửi thông báo khi tạo mới thành công và cung cấp dữ liệu cho Parents App. |

## 5. Tổng quan tính năng và phân rã chức năng

| Module | Tính năng | Mô tả | User Story |
|---|---|---|---|
| Teaching day | Tổng quan routine của lớp | Hiển thị trẻ đã check-in hôm nay, routine đã ghi, trẻ chưa có routine nào (To do) và các routine bắt buộc còn thiếu. | BBA-148: US-001 |
| Teaching day | Ghi routine cho nhiều trẻ | Nhập thông tin chung một lần, chọn trẻ và điều chỉnh riêng nếu cần. Hệ thống lưu từng bản ghi và thông báo cho phụ huynh khi tạo mới thành công. | BBA-148: US-002 |
| Teaching day | Xem, sửa và xóa routine của một trẻ | Xem routine của một trẻ theo thứ tự thời gian trong ngày, sửa hoặc xóa từng mục. | BBA-148: US-003 |

## 6. Yêu cầu chức năng theo User Story

### 6.1 BBA-148: US-001 - Tổng quan routine của lớp

#### User Story

Là giáo viên, tôi muốn biết trẻ nào đã được ghi sinh hoạt hôm nay và trẻ nào còn thiếu, để theo dõi đầy đủ cả lớp.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Hệ thống hiển thị các trẻ đã check-in hôm nay trong lớp đang chọn, kèm các routine đã ghi của từng trẻ (SRS Teacher App 3.1). |
| FR-002 | Hệ thống gắn nhãn To do cho trẻ chưa có routine nào hôm nay và hiển thị các routine bắt buộc mà từng trẻ còn thiếu theo cấp lớp (SRS Teacher App 3.1; PRD BR-3.6; BBA-78 BR-002). |

#### Functional Flow - Main (Luồng chính)

1. Giáo viên mở Routines và chọn một lớp hoặc All my classes để xem tất cả lớp được phân công (BR-001; BR-004).
2. Hệ thống hiển thị trẻ đã check-in hôm nay, routine đã ghi của từng trẻ và số trẻ có nhãn To do trong lớp (FR-001; FR-002; BR-002).
3. Với từng trẻ, hệ thống liệt kê các routine bắt buộc chưa được ghi đủ thông tin (FR-002; BR-003).
4. Giáo viên chọn một trẻ để xem routine trong ngày (US-003), hoặc chọn Record for the class để ghi cho nhiều trẻ (US-002).

#### Functional Flow - Alternative (Luồng thay thế)

1. Khi chọn All my classes, hệ thống nhóm trẻ theo lớp và hiển thị số trẻ To do của từng lớp (BR-004).
2. Nếu chưa có trẻ check-in, hiển thị trạng thái chưa có dữ liệu. Nếu đã có trẻ check-in nhưng chưa ghi routine, vẫn hiển thị danh sách trẻ với nhãn To do. Hệ thống không tự tạo routine (BBA-78 US-001).

#### Functional Flow - Exception (Luồng ngoại lệ)

1. Hệ thống từ chối truy cập lớp mà giáo viên không được phân công (VAL-001).
2. Nếu tải dữ liệu thất bại, hệ thống hiển thị thông báo lỗi theo quy chuẩn chung và phân biệt với trạng thái chưa có dữ liệu (BBA-78 US-001).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-001 | Giáo viên chỉ thấy lớp được phân công (SRS Teacher App mục 2; BBA-78 BR-001). |
| BR-002 | To do là nhãn của trẻ đã check-in nhưng chưa có routine nào trong ngày. Mỗi lớp hiển thị tổng số trẻ có nhãn này (SRS Teacher App 3.1; PRD BR-3.6). |
| BR-003 | SMS quy định loại routine bắt buộc theo cấp lớp. Theo mặc định, Infant và Playgroup phải ghi tất cả loại routine áp dụng. Các cấp lớp còn lại không bắt buộc. Một loại routine được tính là đã ghi đủ khi có đủ trường bắt buộc của loại đó. Giáo viên xem kết quả, còn cấu hình được quản lý trên SMS (BBA-78 BR-002, FR-012; SRS Teacher App BR-TCH-006). |
| BR-004 | Ở chế độ All my classes, mọi danh sách được nhóm theo lớp (SRS Teacher App mục 5, Access and scope). |
| BR-005 | Ngày và giờ hiển thị theo giờ địa phương của quốc gia nơi Centre hoạt động (BBA-78 US-001; BBA-146 BR-005). |

#### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | Giáo viên mở lớp hoặc dữ liệu ngoài phạm vi được phân công. | Từ chối truy cập hoặc thao tác (BBA-78 VAL-001). |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-148: UI-US-001 - Routines: tổng quan lớp | https://bba-teacher.lovable.app/routines |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Bộ chuyển lớp | Chọn | Có | Lựa chọn gần nhất | BR-001;BR-004;VAL-001 | Chọn một lớp hoặc chọn All my classes để xem tất cả lớp được phân công. |
| Số trẻ To do của lớp | Hiển thị | — | Theo lớp | FR-002;BR-002 | Đếm số trẻ đã check-in hôm nay và chưa có routine nào trong ngày. |
| Dòng trẻ | Danh sách | — | Trẻ đã check-in | FR-001;BR-002 | Hiển thị tên trẻ và routine đã ghi hôm nay. Trẻ chưa có routine nào được gắn nhãn To do. |
| Routine bắt buộc còn thiếu | Nhãn | — | Ẩn | FR-002;BR-003 | Hiển thị các loại routine bắt buộc còn thiếu của trẻ, ví dụ Sleep và Toileting & nappy changes. |
| Record for the class | Thao tác | — | Luôn hiện | — | Mở màn nhập routine cho nhiều trẻ trong lớp (US-002). |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-001 | Xem tổng quan không tạo hay thay đổi routine (BBA-78 DATA-001). |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-001 | Lớp Infant A có 12 trẻ, 10 trẻ đã check-in, chưa có routine | cô Priya mở Routines | Danh sách hiển thị 10 trẻ đã check-in. Cả 10 trẻ có nhãn To do và tổng số To do của lớp là 10. | FR-001;FR-002;BR-002;DATA-001 |
| AC-002 | Mia (Infant) đã có Meals, chưa có Sleep và Toileting & nappy changes | cô Priya xem dòng của Mia | Dòng của Mia hiển thị hai routine bắt buộc còn thiếu là Sleep và Toileting & nappy changes. | FR-002;BR-003 |
| AC-003 | Cô Priya dạy Nursery 2 và K1 Blue | cô chọn All my classes | Danh sách chia thành hai nhóm Nursery 2 và K1 Blue. Mỗi nhóm hiển thị số trẻ To do của lớp. | BR-001;BR-004 |
| AC-004 | Cô Priya không được phân công lớp K2 Red | cô mở bộ chuyển lớp | Bộ chuyển lớp không có K2 Red. Giáo viên cũng không truy cập được dữ liệu của lớp này. | BR-001;VAL-001 |
| AC-005 | Centre ở Singapore; Meals của Mia ghi lúc 14:05 ngày 01/12/2026 giờ Singapore | cô Priya xem routine của Mia | hiện 01/12/2026 và 14:05 | BR-005 |

#### Dependencies (Phụ thuộc)

Phân công lớp trên SMS. Kết quả check-in và check-out từ Attendance App (BBA-149/150). Cấu hình loại routine áp dụng và loại bắt buộc theo cấp lớp trên SMS (BBA-78 US-004).

### 6.2 BBA-148: US-002 - Ghi routine cho nhiều trẻ

#### User Story

Là giáo viên, tôi muốn nhập nội dung sinh hoạt chung một lần cho nhiều trẻ trong lớp và chỉnh riêng khi có khác biệt, để thao tác nhanh mà vẫn ghi đúng thông tin của từng trẻ.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-003 | Giáo viên chọn một loại routine áp dụng cho cấp lớp, nhập thông tin chung một lần và áp dụng cho nhiều trẻ (BBA-78 FR-003, FR-004; SRS Teacher App P1). |
| FR-004 | Hệ thống hiển thị danh sách trẻ trong lớp và chọn sẵn trẻ đã check-in hôm nay. Giáo viên có thể bỏ chọn trẻ không áp dụng và chỉnh riêng thông tin của từng trẻ (BBA-78 BR-005; SRS Teacher App P1, 3.1). |
| FR-005 | Khi lưu, hệ thống tạo một bản ghi routine riêng cho mỗi trẻ được chọn. Người ghi là giáo viên đang đăng nhập (BBA-78 BR-003; SRS Teacher App BR-TCH-020, BR-TCH-022). |
| FR-006 | Khi lưu thành công một routine mới, hệ thống gửi thông báo cho phụ huynh của trẻ tương ứng (BBA-78 FR-007; SRS Teacher App 6.1). |
| FR-007 | Với Meals, Milk và Toileting & nappy changes, hệ thống hiển thị khoảng thời gian đã qua kể từ lần ghi gần nhất cùng loại của trẻ (SRS Teacher App 3.1, BR-TCH-025). |

#### Functional Flow - Main (Luồng chính)

1. Giáo viên chọn Record for the class, rồi chọn một loại routine. Danh sách chỉ hiển thị các loại áp dụng cho cấp lớp trong số Meals, Milk, Sleep, Toileting & nappy changes và Mood (FR-003; BR-008).
2. Giáo viên nhập thông tin chung một lần theo các trường của loại routine đã chọn (BR-009; FR-007; BR-010; BR-014).
3. Hệ thống hiển thị kết quả điểm danh của từng trẻ và chọn sẵn trẻ đã check-in hôm nay. Giáo viên bỏ chọn trẻ không áp dụng và chỉnh riêng thông tin của từng trẻ nếu cần (FR-004; BR-007).
4. Giáo viên chọn Save. Hệ thống kiểm tra dữ liệu (VAL-002 đến VAL-006), lưu bản ghi riêng cho từng trẻ được chọn (FR-005; BR-006; BR-012), gửi thông báo cho phụ huynh khi tạo mới thành công (FR-006; BR-011) và hiển thị số trẻ đã lưu thành công.

#### Functional Flow - Alternative (Luồng thay thế)

1. Chọn Close để đóng biểu mẫu và bỏ các thông tin chưa lưu (BBA-78 US-002).
2. Khi ghi từ màn hình routine trong ngày của một trẻ (US-003), giáo viên dùng cùng biểu mẫu và hệ thống áp dụng trực tiếp cho trẻ đó (BBA-78 US-002).

#### Functional Flow - Exception (Luồng ngoại lệ)

1. Dữ liệu không hợp lệ thì hệ thống dừng lưu và báo lỗi tại trường tương ứng (VAL-002 đến VAL-006).
2. Nếu chỉ lưu được cho một số trẻ, hệ thống giữ các bản ghi đã lưu, hiển thị số trẻ lưu thành công và báo lỗi cho các trường hợp còn lại theo quy chuẩn chung (BBA-78 US-002).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-006 | Mỗi trẻ được chọn có một bản ghi riêng. Chỉnh routine của một trẻ không ảnh hưởng đến bản ghi của trẻ khác (BBA-78 BR-003; SRS Teacher App BR-TCH-020). |
| BR-007 | Danh sách chọn gồm trẻ đang học của lớp, trừ trẻ tạm nghỉ. Mỗi trẻ có một nhãn điểm danh gồm Có mặt, Vắng, Nghỉ phép hoặc Chưa điểm danh (BBA-78 BR-005). Trẻ đã check-in hôm nay được chọn sẵn (SRS Teacher App P1). |
| BR-008 | Teacher App chỉ hiển thị các loại routine mà SMS cấu hình áp dụng cho cấp lớp. Mặc định Milk chỉ áp dụng cho Infant và các loại còn lại áp dụng cho mọi cấp lớp (BBA-78 FR-012; PRD BR-3.1). |
| BR-009 | Biểu mẫu dùng cùng các trường dữ liệu với SMS Web (BBA-78 US-002).<br>Meals gồm giờ diễn ra (Time it happened), loại bữa (Meal type gồm Breakfast, Morning snack, Lunch, Afternoon snack hoặc Late snack), mức ăn (Amount eaten gồm All, Most, Some hoặc None) và món đã phục vụ (What was served).<br>Milk gồm giờ diễn ra (Time it happened), lượng sữa đã pha (Milk prepared, ml) và lượng sữa đã uống (Milk consumed, ml).<br>Sleep gồm giờ bắt đầu (Sleep start time), giờ kết thúc (Sleep end time), chất lượng giấc ngủ (Sleep quality gồm Slept well hoặc Disrupted sleep) và thời lượng ngủ (Sleep duration).<br>Toileting & nappy changes gồm giờ diễn ra (Time it happened), hình thức (Toileting / nappy changes gồm Diaper, Potty hoặc Accident) và tình trạng (Contents gồm Wet, BM hoặc Dry).<br>Mood gồm giờ diễn ra (Time it happened) và tâm trạng (Mood). Danh mục Mood còn chờ xác nhận theo OQ-04.<br>Mọi loại routine đều có ghi chú (Note) và ảnh (Photograph). Với Milk, bắt buộc nhập Milk consumed. Với Sleep, bắt buộc nhập Sleep start time và Sleep end time. |
| BR-010 | Time it happened mặc định là giờ tạo bản ghi. Sleep start time và Sleep end time lấy giờ mặc định từ khung giờ ngủ đã khai báo cho lớp trên SMS. Giáo viên có thể sửa các mốc giờ này. Hệ thống tự tính Sleep duration từ giờ bắt đầu và kết thúc (BBA-78 BR-004, BR-007). |
| BR-011 | Hệ thống gửi thông báo khi lưu thành công routine mới. Phụ huynh không nhận thêm thông báo khi giáo viên sửa routine đã có (BBA-78 BR-008). |
| BR-012 | Logged by luôn là giáo viên đang đăng nhập. Trường này chỉ hiển thị (SRS Teacher App BR-TCH-022; PRD BR-3.8). |
| BR-013 | Phụ huynh chỉ xem routine của con mình và chỉ xem các loại được bật Visible to Parents cho cấp lớp của trẻ (BBA-78 BR-012, BR-013; SRS Teacher App BR-TCH-021; PRD BR-3.4; BBA-146). |
| BR-014 | Hệ thống lưu ảnh vào album của từng trẻ theo loại routine (BBA-78 BR-009). Trước khi giáo viên thêm ảnh, Teacher App thông báo ảnh cũng xuất hiện trong album của trẻ trên Parents App (SRS Teacher App BR-TCH-026; PRD BR-3.5). |
| BR-015 | Hệ thống tính và hiển thị thời gian đã qua kể từ routine cùng loại gần nhất của trẻ, ví dụ “3h 10m since the last Milk”. Nếu là lần đầu trong ngày, hệ thống hiện “First one today”. Giáo viên dùng thông tin này để tham khảo. Bộ dữ liệu lưu vẫn theo chuẩn SMS Web (SRS Teacher App 3.1, BR-TCH-025; prototype). |

#### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-002 | Chưa chọn trẻ hoặc loại routine khi lưu. | Yêu cầu chọn trẻ và loại routine (BBA-78 VAL-003). |
| VAL-003 | Giáo viên chưa nhập Milk consumed (lượng sữa đã uống). | Yêu cầu nhập lượng sữa đã uống trước khi lưu (BBA-78 VAL-004; SRS Teacher App BR-TCH-024). |
| VAL-004 | Giờ kết thúc giấc ngủ bằng hoặc sớm hơn giờ bắt đầu. | Yêu cầu nhập giờ kết thúc sau giờ bắt đầu trước khi lưu (BBA-78 VAL-005; SRS Teacher App BR-TCH-023). |
| VAL-005 | Lượng sữa đã uống (Milk consumed) lớn hơn lượng sữa đã pha (Milk prepared). | Yêu cầu nhập lượng sữa đã uống không vượt quá lượng đã pha trước khi lưu (BBA-78 VAL-006). |
| VAL-006 | Ngày ghi routine sau ngày hiện tại. | Yêu cầu chọn ngày hiện tại hoặc ngày trước đó trước khi lưu (BBA-78 VAL-007). |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-148: UI-US-002 - Ghi routine cho nhiều trẻ | https://bba-teacher.lovable.app/routines |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Loại routine | Chọn | Có | — | VAL-002;BR-008 | Các lựa chọn gồm Meals, Milk, Sleep, Toileting & nappy changes và Mood, theo cấu hình áp dụng cho cấp lớp. |
| Time it happened | Giờ | Không | Thời điểm tạo routine | BR-010 | Áp dụng cho Meals, Milk, Toileting & nappy changes và Mood. Giáo viên có thể chỉnh giờ. |
| Thời gian từ lần ghi gần nhất | Hiển thị | — | Hệ thống tính | FR-007;BR-015 | Hiển thị khi ghi Meals, Milk hoặc Toileting & nappy changes. |
| Meal type / Amount eaten / What was served | Chọn / Nhập | Không | — | BR-009 | Các lựa chọn và nội dung nhập được nêu ở BR-009. |
| Milk prepared (ml) | Số | Không | — | VAL-005 | Lượng sữa đã pha. |
| Milk consumed (ml) | Số | Có (Milk) | — | VAL-003;VAL-005 | Lượng sữa đã uống; không lớn hơn lượng đã pha. |
| Sleep start time / Sleep end time | Giờ | Có (Sleep) | Theo khoảng thời gian ngủ của lớp (SMS) | VAL-004;BR-010 | Sửa được. |
| Sleep quality | Chọn | Không | — | BR-009 | Slept well / Disrupted sleep. |
| Sleep duration | Hiển thị | — | Hệ thống tính | BR-010 | Không nhập tay. |
| Toileting / nappy changes / Contents | Chọn | Không | — | BR-009 | Diaper / Potty / Accident; Wet / BM / Dry. |
| Mood | Chọn | Không | — | BR-009 | Danh mục Mood còn chờ xác nhận theo OQ-04. |
| Note | Nhập | Không | Trống | BR-009 | Phụ huynh đọc được. |
| Photograph | Ảnh | Không | — | BR-014 | Thông báo trước khi thêm ảnh. Hệ thống lưu ảnh vào album của trẻ theo loại routine. |
| Danh sách trẻ | Danh sách chọn | Có | Trẻ đã check-in hôm nay được chọn sẵn | FR-004;BR-007;VAL-002 | Hiển thị kết quả điểm danh từng trẻ. Giáo viên có thể bỏ chọn trẻ hoặc chỉnh riêng thông tin trước khi lưu. |
| Save / Close | Thao tác | — | — | VAL-002 đến VAL-006 | Save kiểm tra và lưu dữ liệu. Close đóng biểu mẫu, bỏ thông tin chưa lưu. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-002 | Mỗi bản ghi gồm trẻ, lớp, Centre, ngày, loại routine, thời gian, các trường theo loại, Note, ảnh, nguồn ghi nhận Teacher App, người tạo và thời điểm tạo. Hệ thống ghi lịch sử đối với mỗi bản ghi lưu thành công (BBA-78 DATA-002). |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-006 | Infant A có 10 trẻ đã check-in | Cô Priya ghi Meals cho 10 trẻ, chọn Lunch và Amount eaten là All, đổi riêng Mia thành Some rồi chọn Save. | Có 9 bản ghi Amount eaten là All và bản ghi của Mia là Some. Mỗi bản ghi hiển thị “Logged by Priya”, có nguồn ghi nhận Teacher App và chỉ phụ huynh của trẻ tương ứng xem được. | FR-003;FR-004;FR-005;BR-006;BR-012;BR-013;DATA-002 |
| AC-007 | Lớp có trẻ đang học, trẻ tạm nghỉ; 8 trẻ đã check-in, 2 trẻ Vắng | giáo viên chọn Record for the class | Danh sách chỉ gồm trẻ đang học. Tám trẻ đã check-in được chọn sẵn. Mỗi trẻ có nhãn kết quả điểm danh. | FR-004;BR-007 |
| AC-008 | Lớp K1 Blue thuộc level K1, cấu hình mặc định | giáo viên chọn Record for the class | danh sách loại routine không có Milk | FR-003;BR-008 |
| AC-009 | Khoảng thời gian ngủ của lớp trên SMS là 12:00–14:00 | giáo viên ghi Sleep cho cả lớp | Giờ bắt đầu mặc định là 12:00, giờ kết thúc mặc định là 14:00 và hệ thống tính Sleep duration là 2 giờ. | BR-010 |
| AC-010 | Form Sleep có Sleep start time 13:00 | giáo viên nhập Sleep end time 12:30 và Save | Hệ thống yêu cầu nhập giờ kết thúc sau giờ bắt đầu trước khi lưu. | VAL-004;BR-009 |
| AC-011 | Form Milk | giáo viên để trống Milk consumed và Save | Hệ thống yêu cầu nhập lượng sữa đã uống trước khi lưu. | VAL-003 |
| AC-012 | Form Milk có Milk prepared 100 ml | giáo viên nhập Milk consumed 120 ml và Save | Hệ thống yêu cầu giảm lượng sữa đã uống xuống bằng hoặc thấp hơn lượng đã pha trước khi lưu. | VAL-005 |
| AC-013 | Giáo viên bỏ chọn tất cả trẻ | giáo viên chọn Save | Hệ thống yêu cầu chọn ít nhất một trẻ trước khi lưu. | VAL-002 |
| AC-014 | Giáo viên đã nhập form Meals cho cả lớp | giáo viên chọn Close | Hệ thống đóng biểu mẫu mà không tạo routine hoặc gửi thông báo. | FR-003 |
| AC-015 | Giáo viên ghi Meals cho 10 trẻ, 2 trẻ không lưu được | hệ thống hoàn tất lưu | Hệ thống giữ 8 bản ghi đã lưu, báo 8 trẻ lưu thành công và hiển thị lỗi của 2 trẻ còn lại. | FR-005;BR-006 |
| AC-016 | Giáo viên tạo mới Meals cho Mia và lưu thành công | hệ thống hoàn tất lưu | Phụ huynh của Mia nhận thông báo về routine mới. | FR-006;BR-011 |
| AC-017 | Milk gần nhất của Leo lúc 09:00 | lúc 12:10 giáo viên mở form Milk cho Leo | Biểu mẫu hiển thị “3h 10m since the last Milk”. | FR-007;BR-015 |
| AC-018 | Giáo viên ghi Meals cho riêng Mia | giáo viên thêm ảnh rồi Save | Teacher App thông báo trước khi thêm ảnh rằng ảnh cũng xuất hiện trên Parents App. Sau khi lưu, ảnh nằm trong album Meals của Mia. | BR-014 |
| AC-019 | Hôm nay là 01/12/2026 | giáo viên ghi routine cho ngày 02/12/2026 và Save | Hệ thống yêu cầu chọn ngày hiện tại hoặc ngày trước đó trước khi lưu. | VAL-006 |

#### Dependencies (Phụ thuộc)

US-001 và màn hình routine trên Parents App (BBA-146). Cấu hình loại routine áp dụng, Visible to Parents và khung giờ ngủ của lớp (SMS, BBA-78). Album ảnh của trẻ và thông báo cho phụ huynh.

### 6.3 BBA-148: US-003 - Xem, sửa và xóa routine của một trẻ

#### User Story

Là giáo viên, tôi muốn sửa hoặc xóa routine ghi nhầm để phụ huynh xem được thông tin chính xác của con mình.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-008 | Hệ thống hiển thị các routine của một trẻ trong ngày, theo thứ tự thời gian (SRS Teacher App 3.1). |
| FR-009 | Giáo viên có thể sửa thời gian và nội dung routine. Hệ thống lưu người sửa (SRS Teacher App 3.1; BBA-78 FR-008). |
| FR-010 | Giáo viên có thể xóa routine sau khi xác nhận. Hệ thống ẩn routine đã xóa khỏi Parents App và giữ lại trong lịch sử (SRS Teacher App 3.1; BBA-78 FR-011). |

#### Functional Flow - Main (Luồng chính)

1. Giáo viên chọn một trẻ trên màn tổng quan lớp. Hệ thống hiển thị các routine trong ngày của trẻ theo thứ tự thời gian (FR-008).
2. Giáo viên mở routine cần sửa, cập nhật thông tin rồi chọn Save. Hệ thống kiểm tra dữ liệu như US-002, lưu thay đổi và ghi lịch sử. Phụ huynh không nhận thêm thông báo (FR-009; BR-016; BR-018).
3. Giáo viên chọn xóa routine rồi xác nhận. Hệ thống ẩn routine khỏi Parents App và ghi lịch sử thao tác (FR-010; BR-017).

#### Functional Flow - Alternative (Luồng thay thế)

1. Giáo viên có thể ghi thêm routine cho trẻ ngay từ màn hình routine trong ngày (US-002).
2. Chọn Close khi đang sửa để giữ nguyên dữ liệu đã lưu (BBA-78 US-003).
3. Nếu giáo viên hủy xác nhận xóa, hệ thống giữ nguyên routine.

#### Functional Flow - Exception (Luồng ngoại lệ)

1. Nếu dữ liệu sửa không hợp lệ, hệ thống giữ nguyên bản ghi và báo lỗi tại trường tương ứng (VAL-007).
2. Nếu lưu thất bại, hệ thống giữ dữ liệu đã lưu trước đó và hiển thị thông báo lỗi theo quy chuẩn chung (BBA-78 US-003).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-016 | Thao tác sửa chỉ cập nhật bản ghi của trẻ được chọn, kể cả khi bản ghi ban đầu được tạo cùng lúc cho nhiều trẻ (BBA-78 BR-003). |
| BR-017 | Giáo viên phải xác nhận trước khi xóa. Sau khi xóa, routine được ẩn khỏi Parents App và vẫn tra cứu được trong lịch sử (SRS Teacher App 3.1). |
| BR-018 | Mỗi routine lưu người tạo và người sửa gần nhất. Teacher App hiển thị Logged by và người sửa. Lịch sử thay đổi được lưu và chỉ dùng để tra cứu (SRS Teacher App BR-TCH-022; BBA-78 BR-010). |
| BR-019 | Ngày ghi routine và ngày của routine được sửa phải từ hôm nay trở về trước (BBA-78 BR-011). Phạm vi sửa hoặc xóa routine của ngày trước trên Teacher App còn chờ xác nhận theo OQ-06. |

#### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-007 | Sửa routine với dữ liệu không hợp lệ. | Hệ thống áp dụng VAL-003 đến VAL-006 và giữ nguyên bản ghi nếu dữ liệu không đạt (BBA-78 US-003). |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-148: UI-US-003 - Routine trong ngày của trẻ | https://bba-teacher.lovable.app/routines |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Dòng routine | Danh sách | — | Sắp theo thời gian | FR-008;BR-018 | Hiển thị loại routine, Time it happened, thông tin theo loại, Note, ảnh, Logged by và người sửa. |
| Sửa | Thao tác | — | — | FR-009;BR-016;VAL-007 | Mở form sửa. |
| Xóa | Thao tác | — | — | FR-010;BR-017 | Yêu cầu xác nhận trước khi xóa. |
| Ghi thêm | Thao tác | — | — | — | Mở biểu mẫu ghi routine cho trẻ đang xem (US-002). |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-003 | Khi sửa, xóa routine hoặc cập nhật ảnh, hệ thống lưu lịch sử gồm bản ghi liên quan, giá trị cũ, giá trị mới, người thao tác và thời điểm. Người tạo ban đầu được giữ nguyên. Routine đã xóa vẫn còn trong lịch sử để tra cứu (BBA-78 DATA-003; SRS Teacher App 3.1). |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-020 | Mia có Meals lúc 11:45 và Sleep lúc 12:30 | Cô Priya mở màn hình routine trong ngày của Mia. | Meals hiện trước Sleep | FR-008 |
| AC-021 | Cô Priya ghi Meals cho cả lớp 10 trẻ, Amount eaten All | cô Priya sửa Amount eaten của Mia thành Some và Save | Chỉ bản ghi của Mia đổi. Bản ghi của 9 trẻ còn lại giữ nguyên. Màn hình hiển thị người sửa và lịch sử ghi nhận thay đổi từ All sang Some. | FR-009;BR-016;BR-018;DATA-003 |
| AC-022 | Milk 10:00 của Mia ghi nhầm | giáo viên xóa và xác nhận | Milk lúc 10:00 không còn hiển thị cho phụ huynh. Lịch sử ghi nhận người xóa và thời điểm xóa. | FR-010;BR-017;DATA-003 |
| AC-023 | Meals của Mia đã gửi thông báo khi tạo | giáo viên sửa Amount eaten và Save | Nội dung mới được lưu và phụ huynh không nhận thêm thông báo. | FR-009;BR-011 |
| AC-024 | Milk của Mia có Milk prepared 120 ml | giáo viên sửa Milk consumed thành 150 ml và Save | Hệ thống yêu cầu nhập lượng sữa đã uống không vượt quá lượng đã pha trước khi lưu. | VAL-007;BR-019 |

#### Dependencies (Phụ thuộc)

US-001 và US-002. Lịch sử đầy đủ được xem trên SMS (BBA-78).

## 7. Phụ lục

### Phụ lục A. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRS này |
|---|---|
| Routine | Một bản ghi sinh hoạt của một trẻ, thuộc một trong các loại Meals, Milk, Sleep, Toileting & nappy changes hoặc Mood (BBA-78; PRD BR-3.1). |
| Record for the class | Nút mở biểu mẫu để nhập thông tin chung một lần và lưu bản ghi riêng cho từng trẻ được chọn trong lớp (SRS Teacher App P1). |
| To do | Nhãn của trẻ đã check-in hôm nay và chưa có routine nào trong ngày (SRS Teacher App 3.1). |
| Routine bắt buộc | Loại routine cần ghi hằng ngày theo cấu hình cấp lớp trên SMS. Routine được tính là đã ghi đủ khi có đủ các trường bắt buộc (BBA-78 BR-002). |
| All my classes | Chế độ xem tất cả các lớp được phân công, với trẻ được nhóm theo từng lớp (SRS Teacher App). |
| Visible to Parents | Cấu hình trên SMS xác định loại routine phụ huynh được xem theo cấp lớp của trẻ (BBA-78 FR-013). |
| Logged by | Tên giáo viên đang đăng nhập khi ghi routine. Trường này chỉ hiển thị (SRS Teacher App BR-TCH-022). |

### Phụ lục B. Nguồn tham chiếu

| Tên viết tắt | Tài liệu | Ghi chú |
|---|---|---|
| BBA-78 | FRS BBA-78-3.2.3.01 Daily routines – view & edit (web) v0.1, bản tiếng Việt | Nguồn tham chiếu cho dữ liệu, các trường và cấu hình routine. |
| BBA-146 | FRS BBA-146 Routines (Parents App) v0.2 | Mô tả cách phụ huynh xem routine trên Parents App. |
| SRS Teacher App | BBA-SMS-SRS-Teacher-App-v0.1 (folder SRS trên Drive): P1, 3.1 Routines, BR-TCH-006, BR-TCH-020 đến BR-TCH-028, 6.1 | Nguồn của bản v0.1. |
| SRS Parents App | BBA-SMS-SRS-Parents-App-v0.1: 6.1 Notifications | Dùng cho OQ-03. |
| PRD | Busy Bees Asia Teacher Mobile App Requirements Document, Module 3 — Routines, BR-3.1 đến BR-3.8 (tra qua Let Quill) | Chỉ có phần business rules. |
| Plane | BBA-148 trên Plane: mô tả task | “Record meals, naps, nappies, toileting for all children present in a few taps (select children → routine → details); edit/delete own entries.” |
| Prototype | Teacher App › Routines: https://bba-teacher.lovable.app/routines | Tham chiếu nhãn To do, chế độ All my classes và hiển thị thời gian kể từ lần ghi gần nhất. |
