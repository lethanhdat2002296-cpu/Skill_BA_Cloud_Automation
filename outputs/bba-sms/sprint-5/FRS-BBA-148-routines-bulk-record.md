# Functional Requirements Specification — Routines – Bulk Record

**Dự án:** Busy Bees Asia SMS · **Module:** Teacher App — Teaching day · **Tính năng:** BBA-148 Routines – bulk record  
**Mã tài liệu:** FRD-4.2.1.04_Routines_Bulk_Record · **Sprint:** 5 · **Phiên bản:** 0.2 · **Trạng thái:** BẢN NHÁP CHỜ XÁC NHẬN · **Ngày:** 01/12/2026  
**Người soạn:** Business Analysis · **Người review:** HaiNguyen · **Người duyệt:** BBA

## 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 26/11/2026 | Business Analysis | Khởi tạo | HaiNguyen |
| 0.2 | 01/12/2026 | Business Analysis | Viết lại theo BBA-78, BBA-146, SRS Teacher App, PRD Teacher Mobile App; mỗi quy tắc ghi nguồn; bỏ nội dung không có nguồn, chuyển thành câu hỏi mở. |  |

**Mức sẵn sàng:** Đã đặc tả đủ User Story, FR, quy tắc, kiểm tra, dữ liệu, tiêu chí nghiệm thu; còn câu hỏi mở ở mục 7.

## 2. Mục đích và bối cảnh

Tài liệu đặc tả chức năng ghi routine trên Teacher App: giáo viên xem tình trạng routine của lớp trong ngày, ghi một routine (Meals, Milk, Sleep, Toileting & nappy changes, Mood) cho cả lớp bằng một lần nhập rồi điều chỉnh riêng từng trẻ, và sửa hoặc xoá routine đã ghi.

Dữ liệu routine ghi trên Teacher App giống dữ liệu ghi trên SMS web (BBA-78); Teacher App chỉ khác cách nhập. 

## 3. Phạm vi và ranh giới phase

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Tổng quan routine của lớp trong ngày; trẻ chưa có routine và thiếu routine bắt buộc; ghi routine cho cả lớp và điều chỉnh từng trẻ; thông báo cho phụ huynh khi tạo mới routine; sửa, xóa routine; xem ngày của một trẻ. | Điểm danh, nhiệt độ (Attendance App); xem routine của phụ huynh (BBA-146); thiết lập routine applicable, bắt buộc, Visible to Parents theo level và danh mục món ăn (SMS, BBA-78); đặt sleep period của lớp (SMS); báo cáo routine (SMS); lọc theo record source; xem lịch sử đầy đủ (SMS); ghi tắm (showering) (PRD BR-3.7; SRS BR-TCH-027); Note from home (OQ-02). |

## 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| Giáo viên (Teacher) | Lớp được phân công. | Xem, ghi, sửa, xoá routine (phạm vi sửa, xoá: OQ-01, OQ-06). |
| Senior Teacher | Lớp được phân công. | Như Teacher. |
| System | Routine, lớp, phân công giáo viên, điểm danh trong ngày, cấu hình routine theo level (BBA-78). | Cung cấp danh sách trẻ của lớp kèm kết quả điểm danh; tạo một routine cho mỗi trẻ; tính thời gian từ lần ghi gần nhất và Sleep duration; ghi lịch sử; gửi thông báo cho phụ huynh khi tạo mới; cung cấp routine cho Parents App. |

## 5. Tổng quan tính năng và phân rã chức năng

| Module | Tính năng | Mô tả | User Story |
|---|---|---|---|
| Teaching day | Tổng quan routine của lớp | Trẻ đã check-in, routine đã ghi, trẻ chưa có routine (To do), routine bắt buộc còn thiếu. | BBA-148: US-001 |
| Teaching day | Ghi routine cho cả lớp | Nhập một lần, áp dụng cho nhiều trẻ, điều chỉnh từng trẻ; mỗi trẻ một routine; thông báo cho phụ huynh khi tạo mới. | BBA-148: US-002 |
| Teaching day | Sửa, xoá routine | Ngày của một trẻ: xem, sửa, xoá routine. | BBA-148: US-003 |

## 6. Yêu cầu chức năng theo User Story

### 6.1 BBA-148: US-001 - Tổng quan routine của lớp

#### User Story

Là giáo viên, tôi muốn thấy trong lớp trẻ nào đã có, trẻ nào chưa có routine hôm nay, để không bỏ sót trẻ.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Hệ thống phải hiển thị danh sách trẻ đã check-in hôm nay của lớp đang chọn, kèm routine đã ghi của từng trẻ (SRS Teacher App 3.1). |
| FR-002 | Hệ thống phải đánh dấu trẻ chưa có routine nào trong ngày, và trẻ thiếu routine bắt buộc theo level (SRS Teacher App 3.1; PRD BR-3.6; BBA-78 BR-002). |

#### Functional Flow - Main (Luồng chính)

1. Giáo viên mở Routines và chọn lớp: một lớp hoặc All my classes (BR-001; BR-004).
2. Hệ thống hiển thị trẻ đã check-in hôm nay, routine đã ghi của từng trẻ, và số trẻ To do của lớp (FR-001; FR-002; BR-002).
3. Hệ thống hiển thị routine bắt buộc còn thiếu của từng trẻ (FR-002; BR-003).
4. Giáo viên chọn một trẻ để xem ngày của trẻ (US-003) hoặc chọn Record for the class (US-002).

#### Functional Flow - Alternative (Luồng thay thế)

1. All my classes: danh sách trẻ nhóm theo từng lớp; mỗi lớp hiển thị số trẻ To do của lớp đó (BR-004).
2. Lớp chưa có trẻ check-in hoặc chưa có routine trong ngày: hiển thị trạng thái chưa có dữ liệu, không tự tạo routine (BBA-78 US-001).

#### Functional Flow - Exception (Luồng ngoại lệ)

1. Lớp ngoài phạm vi được phân công: không cho xem (VAL-001).
2. Không tải được dữ liệu: thông báo lỗi theo quy chuẩn chung; không hiển thị như danh sách rỗng (BBA-78 US-001).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-001 | Giáo viên chỉ thấy lớp được phân công (SRS Teacher App mục 2; BBA-78 BR-001). |
| BR-002 | Trẻ To do là trẻ đã check-in hôm nay nhưng chưa có routine nào được ghi trong ngày. Mỗi trẻ To do có nhãn To do; mỗi lớp hiển thị số trẻ To do, để giáo viên không bỏ sót trẻ (SRS Teacher App 3.1; PRD BR-3.6). |
| BR-003 | Routine bắt buộc được cấu hình theo level trên SMS: mặc định mọi loại routine áp dụng là bắt buộc với Infant và Playgroup, level khác không bắt buộc. Một loại được coi là đủ khi đã có đủ field bắt buộc của loại đó. Giáo viên chỉ xem kết quả, không đổi cấu hình (BBA-78 BR-002, FR-012; SRS Teacher App BR-TCH-006). |
| BR-004 | Ở chế độ All my classes, mọi danh sách được nhóm theo lớp (SRS Teacher App mục 5, Access and scope). |
| BR-005 | Ngày, giờ hiển thị theo giờ của quốc gia Centre (BBA-78 US-001; BBA-146 BR-005). |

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
| Bộ chuyển lớp | Chọn | Có | Lựa chọn gần nhất | BR-001;BR-004;VAL-001 | Một lớp hoặc All my classes. |
| Số trẻ To do của lớp | Hiển thị | — | Theo lớp | FR-002;BR-002 | Số trẻ chưa có routine nào hôm nay. |
| Dòng trẻ | Danh sách | — | Trẻ đã check-in | FR-001;BR-002 | Tên trẻ, routine đã ghi trong ngày; nhãn To do nếu chưa có routine nào. |
| Routine bắt buộc còn thiếu | Nhãn | — | Ẩn | FR-002;BR-003 | Các loại routine bắt buộc còn thiếu của trẻ, ví dụ Sleep, Toileting & nappy changes. |
| Record for the class | Thao tác | — | Luôn hiện | — | Mở luồng ghi cho cả lớp (US-002). |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-001 | Xem tổng quan không tạo hay thay đổi routine (BBA-78 DATA-001). |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-001 | Lớp Infant A có 12 trẻ, 10 trẻ đã check-in, chưa có routine | cô Priya mở Routines | hiện 10 trẻ, cả 10 trẻ có nhãn To do, lớp hiện 10 trẻ To do | FR-001;FR-002;BR-002;DATA-001 |
| AC-002 | Mia (Infant) đã có Meals, chưa có Sleep và Toileting & nappy changes | cô Priya xem dòng của Mia | hiện routine bắt buộc còn thiếu: Sleep, Toileting & nappy changes | FR-002;BR-003 |
| AC-003 | Cô Priya dạy Nursery 2 và K1 Blue | cô chọn All my classes | danh sách nhóm theo hai lớp; mỗi lớp hiện số trẻ To do của lớp đó | BR-001;BR-004 |
| AC-004 | Cô Priya không được phân công lớp K2 Red | cô mở bộ chuyển lớp | không có K2 Red; không xem được dữ liệu K2 Red | BR-001;VAL-001 |
| AC-005 | Centre ở Singapore; Meals của Mia ghi lúc 14:05 ngày 01/12/2026 giờ Singapore | cô Priya xem routine của Mia | hiện 01/12/2026 và 14:05 | BR-005 |

#### Dependencies (Phụ thuộc)

Phân công lớp (SMS); check-in / check-out (Attendance App, BBA-149/150); cấu hình routine applicable, bắt buộc theo level (SMS, BBA-78 US-004).

### 6.2 BBA-148: US-002 - Ghi routine cho cả lớp

#### User Story

Là giáo viên, tôi muốn ghi một routine cho cả lớp trong vài thao tác rồi chỉnh riêng trẻ khác biệt, để ghi nhanh mà vẫn đúng từng trẻ.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-003 | Hệ thống phải cho chọn loại routine áp dụng cho level của lớp, nhập form một lần và áp dụng cho nhiều trẻ (BBA-78 FR-003, FR-004; SRS Teacher App P1). |
| FR-004 | Hệ thống phải hiển thị danh sách trẻ của lớp để chọn, trẻ đã check-in hôm nay được chọn sẵn; giáo viên bỏ chọn trẻ không áp dụng và chỉnh riêng từng trẻ (BBA-78 BR-005; SRS Teacher App P1, 3.1). |
| FR-005 | Khi lưu, hệ thống phải tạo một routine riêng cho mỗi trẻ được chọn, ghi giáo viên đăng nhập là người ghi (BBA-78 BR-003; SRS Teacher App BR-TCH-020, BR-TCH-022). |
| FR-006 | Khi tạo mới routine thành công, hệ thống phải gửi thông báo cho phụ huynh của trẻ (BBA-78 FR-007; SRS Teacher App 6.1). |
| FR-007 | Khi ghi Meals, Milk hoặc Toileting & nappy changes, hệ thống phải hiển thị thời gian từ lần ghi gần nhất cùng loại của trẻ (SRS Teacher App 3.1, BR-TCH-025). |

#### Functional Flow - Main (Luồng chính)

1. Giáo viên chọn Record for the class rồi chọn loại routine: Meals, Milk, Sleep, Toileting & nappy changes hoặc Mood; chỉ hiện loại áp dụng cho level của lớp (FR-003; BR-008). 
2. Giáo viên nhập form một lần theo BR-009 (FR-007; BR-010; BR-014).
3. Hệ thống hiển thị danh sách trẻ của lớp kèm kết quả điểm danh; trẻ đã check-in hôm nay được chọn sẵn. Giáo viên bỏ chọn trẻ không áp dụng, chỉnh giá trị của trẻ khác biệt (FR-004; BR-007).
4. Giáo viên chọn Save. Hệ thống kiểm tra (VAL-002 đến VAL-006), lưu một routine riêng cho mỗi trẻ (FR-005; BR-006; BR-012), gửi thông báo cho phụ huynh (FR-006; BR-011) và báo số trẻ lưu thành công.

#### Functional Flow - Alternative (Luồng thay thế)

1. Giáo viên chọn Close: đóng form, không lưu (BBA-78 US-002).
2. Ghi cho một trẻ (từ ngày của trẻ, US-003): form như trên, không có bước chọn trẻ (BBA-78 US-002).

#### Functional Flow - Exception (Luồng ngoại lệ)

1. Thông tin không hợp lệ: không lưu, báo lỗi tại field tương ứng (VAL-002 đến VAL-006).
2. Chỉ lưu được một phần danh sách trẻ: giữ các routine đã lưu thành công, báo số trẻ lưu thành công và báo lỗi các trẻ chưa lưu được theo quy chuẩn chung (BBA-78 US-002).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-006 | Ghi cho cả lớp tạo một routine riêng cho mỗi trẻ được chọn; chỉnh một trẻ không làm thay đổi routine của trẻ khác (BBA-78 BR-003; SRS Teacher App BR-TCH-020). |
| BR-007 | Danh sách chọn trẻ gồm trẻ đang học của lớp, không gồm trẻ tạm nghỉ; mỗi trẻ có nhãn kết quả điểm danh: Có mặt, Vắng, Nghỉ phép hoặc Chưa điểm danh (BBA-78 BR-005). Trẻ đã check-in hôm nay được chọn sẵn (SRS Teacher App P1). |
| BR-008 | Chỉ hiện loại routine áp dụng cho level của lớp, theo cấu hình trên SMS; mặc định mọi loại áp dụng cho mọi level, riêng Milk chỉ áp dụng cho Infant (BBA-78 FR-012; PRD BR-3.1). |
| BR-009 | Field theo loại routine giống SMS web (BBA-78 US-002):<br>Meals: Time it happened, Meal type (Breakfast / Morning snack / Lunch / Afternoon snack / Late snack), Amount eaten (All / Most / Some / None), What was served.<br>Milk: Time it happened, Milk prepared (ml), Milk consumed (ml).<br>Sleep: Sleep start time, Sleep end time, Sleep quality (Slept well / Disrupted sleep), Sleep duration.<br>Toileting & nappy changes: Time it happened, Toileting / nappy changes (Diaper / Potty / Accident), Contents (Wet / BM / Dry).<br>Mood: Time it happened, Mood (danh mục: OQ-04).<br>Mọi loại có Note và Photograph. Field bắt buộc: Milk consumed (Milk); Sleep start time và Sleep end time (Sleep). |
| BR-010 | Time it happened mặc định là thời điểm tạo routine, sửa được. Sleep start time và Sleep end time mặc định theo khoảng thời gian ngủ nhập khi tạo lớp trên SMS, sửa được. Sleep duration do hệ thống tính từ giờ bắt đầu và kết thúc, không nhập tay (BBA-78 BR-004, BR-007).  |
| BR-011 | Gửi thông báo cho phụ huynh khi routine được tạo mới và lưu thành công; sửa routine không gửi lại thông báo (BBA-78 BR-008).  |
| BR-012 | “Logged by” là giáo viên đang đăng nhập, không đổi được (SRS Teacher App BR-TCH-022; PRD BR-3.8). |
| BR-013 | Phụ huynh chỉ xem routine của con mình, thuộc loại được cấu hình Visible to Parents theo level (BBA-78 BR-012, BR-013; SRS Teacher App BR-TCH-021; PRD BR-3.4; BBA-146). |
| BR-014 | Ảnh của mỗi loại routine được lưu vào album riêng của trẻ theo loại đó (BBA-78 BR-009). Trước khi thêm ảnh, app báo cho giáo viên biết ảnh cũng hiện trong album của trẻ trên Parents App (SRS Teacher App BR-TCH-026; PRD BR-3.5).  |
| BR-015 | Thời gian từ lần ghi gần nhất là thông tin hiển thị để giáo viên tham khảo, do hệ thống tính từ routine cùng loại đã ghi của trẻ, ví dụ “3h 10m since the last Milk”; lần đầu trong ngày hiện “First one today”. Đây không phải field nhập và không làm khác dữ liệu so với SMS web (SRS Teacher App 3.1, BR-TCH-025; prototype). |

#### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-002 | Chưa chọn trẻ hoặc loại routine khi lưu. | Yêu cầu chọn trẻ và loại routine (BBA-78 VAL-003). |
| VAL-003 | Milk chưa có Milk consumed. | Không lưu; yêu cầu nhập lượng sữa đã uống (BBA-78 VAL-004; SRS Teacher App BR-TCH-024). |
| VAL-004 | Sleep end time không sau Sleep start time. | Không lưu; yêu cầu giờ kết thúc sau giờ bắt đầu (BBA-78 VAL-005; SRS Teacher App BR-TCH-023). |
| VAL-005 | Milk consumed lớn hơn Milk prepared. | Không lưu; yêu cầu lượng đã uống không lớn hơn lượng đã pha (BBA-78 VAL-006). |
| VAL-006 | Ngày ghi routine là ngày tương lai. | Không lưu; yêu cầu ngày ghi không sau ngày hiện tại (BBA-78 VAL-007). |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-148: UI-US-002 - Ghi routine cho cả lớp | https://bba-teacher.lovable.app/routines |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Loại routine | Chọn | Có | — | VAL-002;BR-008 | Meals / Milk / Sleep / Toileting & nappy changes / Mood; chỉ loại áp dụng cho level. |
| Time it happened | Giờ | Không | Thời điểm tạo routine | BR-010 | Meals, Milk, Toileting & nappy changes, Mood; sửa được. |
| Thời gian từ lần ghi gần nhất | Hiển thị | — | Hệ thống tính | FR-007;BR-015 | Meals, Milk, Toileting & nappy changes. |
| Meal type / Amount eaten / What was served | Chọn / Nhập | Không | — | BR-009 | Theo BR-009. |
| Milk prepared (ml) | Số | Không | — | VAL-005 | Lượng sữa đã pha. |
| Milk consumed (ml) | Số | Có (Milk) | — | VAL-003;VAL-005 | Lượng sữa đã uống; không lớn hơn lượng đã pha. |
| Sleep start time / Sleep end time | Giờ | Có (Sleep) | Theo khoảng thời gian ngủ của lớp (SMS) | VAL-004;BR-010 | Sửa được. |
| Sleep quality | Chọn | Không | — | BR-009 | Slept well / Disrupted sleep. |
| Sleep duration | Hiển thị | — | Hệ thống tính | BR-010 | Không nhập tay. |
| Toileting / nappy changes / Contents | Chọn | Không | — | BR-009 | Diaper / Potty / Accident; Wet / BM / Dry. |
| Mood | Chọn | Không | — | BR-009 | Danh mục: OQ-04. |
| Note | Nhập | Không | Trống | BR-009 | Phụ huynh đọc được. |
| Photograph | Ảnh | Không | — | BR-014 | Báo trước khi thêm; lưu vào album theo loại routine của trẻ. |
| Danh sách trẻ | Danh sách chọn | Có | Trẻ đã check-in hôm nay được chọn sẵn | FR-004;BR-007;VAL-002 | Kết quả điểm danh của từng trẻ; bỏ chọn; chỉnh giá trị riêng. |
| Save / Close | Thao tác | — | — | VAL-002 đến VAL-006 | Save kiểm tra và lưu; Close đóng, không lưu. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-002 | Lưu mỗi routine một bản ghi: trẻ, lớp, Centre, ngày, loại routine, thời gian, field theo loại, Note, ảnh, nguồn ghi nhận = Teacher app, người tạo, thời điểm tạo. Ghi audit cho routine lưu thành công (BBA-78 DATA-002). |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-006 | Infant A có 10 trẻ đã check-in | cô Priya ghi Meals, Meal type Lunch, Amount eaten All cho cả lớp, đổi Mia thành Some rồi Save | 9 trẻ có All, Mia có Some; mỗi routine “Logged by Priya”; nguồn ghi nhận Teacher app; mỗi phụ huynh chỉ thấy routine của con mình | FR-003;FR-004;FR-005;BR-006;BR-012;BR-013;DATA-002 |
| AC-007 | Lớp có trẻ đang học, trẻ tạm nghỉ; 8 trẻ đã check-in, 2 trẻ Vắng | giáo viên chọn Record for the class | danh sách không có trẻ tạm nghỉ; 8 trẻ đã check-in được chọn sẵn; mỗi trẻ có nhãn kết quả điểm danh | FR-004;BR-007 |
| AC-008 | Lớp K1 Blue thuộc level K1, cấu hình mặc định | giáo viên chọn Record for the class | danh sách loại routine không có Milk | FR-003;BR-008 |
| AC-009 | Khoảng thời gian ngủ của lớp trên SMS là 12:00–14:00 | giáo viên ghi Sleep cho cả lớp | Sleep start time mặc định 12:00, Sleep end time mặc định 14:00; Sleep duration 2 giờ | BR-010 |
| AC-010 | Form Sleep có Sleep start time 13:00 | giáo viên nhập Sleep end time 12:30 và Save | không lưu; yêu cầu giờ kết thúc sau giờ bắt đầu | VAL-004;BR-009 |
| AC-011 | Form Milk | giáo viên để trống Milk consumed và Save | không lưu; yêu cầu nhập lượng sữa đã uống | VAL-003 |
| AC-012 | Form Milk có Milk prepared 100 ml | giáo viên nhập Milk consumed 120 ml và Save | không lưu; yêu cầu lượng đã uống không lớn hơn lượng đã pha | VAL-005 |
| AC-013 | Giáo viên bỏ chọn tất cả trẻ | giáo viên chọn Save | không lưu; yêu cầu chọn trẻ | VAL-002 |
| AC-014 | Giáo viên đã nhập form Meals cho cả lớp | giáo viên chọn Close | không routine nào được tạo; không gửi thông báo | FR-003 |
| AC-015 | Giáo viên ghi Meals cho 10 trẻ, 2 trẻ không lưu được | hệ thống hoàn tất lưu | 8 routine được lưu; báo 8 trẻ lưu thành công và báo lỗi 2 trẻ còn lại | FR-005;BR-006 |
| AC-016 | Giáo viên tạo mới Meals cho Mia và lưu thành công | hệ thống hoàn tất lưu | phụ huynh của Mia nhận thông báo | FR-006;BR-011 |
| AC-017 | Milk gần nhất của Leo lúc 09:00 | lúc 12:10 giáo viên mở form Milk cho Leo | form hiện “3h 10m since the last Milk” | FR-007;BR-015 |
| AC-018 | Giáo viên ghi Meals cho riêng Mia | giáo viên thêm ảnh rồi Save | app báo trước ảnh cũng hiện trên Parents App; ảnh lưu vào album Meals của Mia | BR-014 |
| AC-019 | Hôm nay là 01/12/2026 | giáo viên ghi routine cho ngày 02/12/2026 và Save | không lưu; yêu cầu ngày ghi không sau ngày hiện tại | VAL-006 |

#### Dependencies (Phụ thuộc)

US-001; Parents App hiển thị routine (BBA-146); cấu hình routine applicable, Visible to Parents và khoảng thời gian ngủ của lớp (SMS, BBA-78); album ảnh của trẻ; gửi thông báo cho phụ huynh.

### 6.3 BBA-148: US-003 - Sửa, xoá routine

#### User Story

Là giáo viên, tôi muốn sửa hoặc xoá routine ghi nhầm, để thông tin gửi phụ huynh luôn đúng.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-008 | Hệ thống phải hiển thị ngày của một trẻ: các routine trong ngày theo thứ tự thời gian (SRS Teacher App 3.1). |
| FR-009 | Hệ thống phải cho sửa thời gian và nội dung của routine, ghi lại người sửa (SRS Teacher App 3.1; BBA-78 FR-008). |
| FR-010 | Hệ thống phải cho xoá routine sau khi xác nhận; routine đã xoá ẩn với phụ huynh và vẫn còn trong lịch sử (SRS Teacher App 3.1; BBA-78 FR-011). |

#### Functional Flow - Main (Luồng chính)

1. Giáo viên chọn một trẻ ở tổng quan. Hệ thống hiển thị ngày của trẻ: routine theo thứ tự thời gian (FR-008).
2. Giáo viên chọn một routine, sửa và Save. Hệ thống kiểm tra như US-002, lưu, ghi lịch sử và không gửi lại thông báo (FR-009; BR-016; BR-018).
3. Giáo viên chọn xoá một routine và xác nhận. Hệ thống ẩn routine với phụ huynh và ghi lịch sử (FR-010; BR-017).

#### Functional Flow - Alternative (Luồng thay thế)

1. Giáo viên ghi thêm routine cho trẻ từ ngày của trẻ (US-002).
2. Giáo viên chọn Close khi đang sửa: routine giữ nguyên (BBA-78 US-003).
3. Giáo viên huỷ xác nhận xoá: routine giữ nguyên.

#### Functional Flow - Exception (Luồng ngoại lệ)

1. Dữ liệu sửa không hợp lệ: không lưu, báo lỗi tại field tương ứng (VAL-007).
2. Không lưu được: thông báo lỗi theo quy chuẩn chung, routine giữ dữ liệu đã lưu trước đó (BBA-78 US-003).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-016 | Sửa routine chỉ đổi routine của trẻ đó, kể cả routine tạo từ ghi cho cả lớp (BBA-78 BR-003).  |
| BR-017 | Xoá cần xác nhận. Routine đã xoá không hiện với phụ huynh và vẫn có trong lịch sử (SRS Teacher App 3.1). |
| BR-018 | Mỗi routine ghi người tạo và người sửa gần nhất; app hiện “Logged by” và người sửa. Lịch sử thay đổi được giữ, không ai sửa hay xoá được lịch sử (SRS Teacher App BR-TCH-022; BBA-78 BR-010). |
| BR-019 | Không ghi, sửa routine cho ngày tương lai (BBA-78 BR-011). Sửa, xoá routine của ngày trước trên Teacher App: OQ-06. |

#### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-007 | Sửa routine với dữ liệu không hợp lệ. | Áp dụng VAL-003 đến VAL-006; không lưu (BBA-78 US-003). |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-148: UI-US-003 - Ngày của trẻ | https://bba-teacher.lovable.app/routines |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Dòng routine | Danh sách | — | Sắp theo thời gian | FR-008;BR-018 | Loại, Time it happened, field theo loại, Note, ảnh, Logged by, người sửa. |
| Sửa | Thao tác | — | — | FR-009;BR-016;VAL-007 | Mở form sửa. |
| Xoá | Thao tác | — | — | FR-010;BR-017 | Xác nhận rồi xoá. |
| Ghi thêm | Thao tác | — | — | — | Ghi routine cho trẻ này (US-002). |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-003 | Ghi audit mỗi lần sửa, xoá routine hoặc cập nhật ảnh: routine liên quan, giá trị cũ, giá trị mới, người thao tác, thời điểm; giữ người tạo ban đầu. Xoá là ẩn, không xoá khỏi lịch sử (BBA-78 DATA-003; SRS Teacher App 3.1). |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-020 | Mia có Meals lúc 11:45 và Sleep lúc 12:30 | cô Priya mở ngày của Mia | Meals hiện trước Sleep | FR-008 |
| AC-021 | Cô Priya ghi Meals cho cả lớp 10 trẻ, Amount eaten All | cô Priya sửa Amount eaten của Mia thành Some và Save | chỉ routine của Mia đổi; 9 trẻ còn lại giữ nguyên; routine của Mia hiện người sửa; lịch sử có All → Some | FR-009;BR-016;BR-018;DATA-003 |
| AC-022 | Milk 10:00 của Mia ghi nhầm | giáo viên xoá và xác nhận | phụ huynh không còn thấy Milk 10:00; lịch sử có người xoá và thời điểm | FR-010;BR-017;DATA-003 |
| AC-023 | Meals của Mia đã gửi thông báo khi tạo | giáo viên sửa Amount eaten và Save | dữ liệu cập nhật; phụ huynh không nhận thêm thông báo | FR-009;BR-011 |
| AC-024 | Milk của Mia có Milk prepared 120 ml | giáo viên sửa Milk consumed thành 150 ml và Save | không lưu; yêu cầu lượng đã uống không lớn hơn lượng đã pha | VAL-007;BR-019 |

#### Dependencies (Phụ thuộc)

US-001; US-002; lịch sử đầy đủ xem trên SMS (BBA-78).

## 7. Phụ lục

### Phụ lục A. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRD này |
|---|---|
| Routine | Một hoạt động chăm sóc ghi cho một trẻ: Meals, Milk, Sleep, Toileting & nappy changes, Mood (BBA-78; PRD BR-3.1). |
| Record for the class | Ghi một routine cho nhiều trẻ của lớp bằng một lần nhập (SRS Teacher App P1). |
| To do | Nhãn trên trẻ đã check-in hôm nay nhưng chưa có routine nào được ghi trong ngày (SRS Teacher App 3.1). |
| Routine bắt buộc | Loại routine trẻ của level cần có trong ngày, cấu hình trên SMS; một loại đủ khi đủ field bắt buộc (BBA-78 BR-002). |
| All my classes | Chế độ xem mọi lớp được phân công; danh sách nhóm theo lớp (SRS Teacher App). |
| Visible to Parents | Loại routine phụ huynh được xem theo level, cấu hình trên SMS (BBA-78 FR-013). |
| Logged by | Giáo viên ghi routine; là người đăng nhập, không đổi được (SRS Teacher App BR-TCH-022). |

### Phụ lục B. Nguồn tham chiếu

| Tên viết tắt | Tài liệu | Ghi chú |
|---|---|---|
| BBA-78 | FRS BBA-78-3.2.3.01 Daily routines – view & edit (web) v0.1, bản tiếng Việt | Chuẩn cho dữ liệu, field, cấu hình routine. |
| BBA-146 | FRS BBA-146 Routines (Parents App) v0.2 | Phía phụ huynh xem routine. |
| SRS Teacher App | BBA-SMS-SRS-Teacher-App-v0.1 (folder SRS trên Drive): P1, 3.1 Routines, BR-TCH-006, BR-TCH-020 đến BR-TCH-028, 6.1 | Nguồn của bản v0.1. |
| SRS Parents App | BBA-SMS-SRS-Parents-App-v0.1: 6.1 Notifications | Dùng cho OQ-03. |
| PRD | Busy Bees Asia Teacher Mobile App Requirements Document, Module 3 — Routines, BR-3.1 đến BR-3.8 (tra qua Let Quill) | Chỉ có phần business rules. |
| Plane | BBA-148 trên Plane: mô tả task | “Record meals, naps, nappies, toileting for all children present in a few taps (select children → routine → details); edit/delete own entries.” |
| Prototype | Teacher App › Routines: https://bba-teacher.lovable.app/routines | Nhãn To do, All my classes, thời gian từ lần ghi gần nhất. |
