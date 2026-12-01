# Functional Requirements Specification — Routines – Bulk Record

**Dự án:** Busy Bees Asia SMS · **Module:** Teacher App — Teaching day · **Tính năng:** BBA-148 Routines – bulk record  
**Mã tài liệu:** FRD-4.2.1.04_Routines_Bulk_Record · **Sprint:** 5 · **Phiên bản:** 0.2 · **Trạng thái:** BẢN NHÁP CHỜ XÁC NHẬN · **Ngày:** 01/12/2026  
**Người soạn:** Business Analysis · **Người review:** HaiNguyen · **Người duyệt:** BBA

## 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 26/11/2026 | Business Analysis | Khởi tạo | HaiNguyen |
| 0.2 | 01/12/2026 | Business Analysis | Bám BBA-78; bỏ Note from home, đặt giờ ngủ trên app; thêm notification, applicable theo level, Visible to Parents, record source. |  |

**Mức sẵn sàng:** Đã đặc tả đủ User Story, FR, quy tắc, kiểm tra, dữ liệu, tiêu chí nghiệm thu; còn câu hỏi mở cần xác nhận ở mục 7.

## 2. Mục đích và bối cảnh

Tài liệu đặc tả chức năng ghi routine trên Teacher App: giáo viên xem tình trạng routine của lớp trong ngày, ghi một routine (Meals, Milk, Sleep, Toileting & nappy changes, Mood) cho cả lớp bằng một lần nhập rồi điều chỉnh riêng từng trẻ, và sửa hoặc xoá routine đã ghi.

Dữ liệu, thuật ngữ, field và cấu hình routine theo BBA-78 (SMS web); Teacher App bám sát BBA-78, các điểm khác có chủ ý được ghi rõ lý do trong BR. Mỗi trẻ được chọn nhận một routine riêng; phụ huynh chỉ thấy routine của con mình thuộc loại Visible to Parents theo level trên Parents App (BBA-146). Teacher App không điểm danh: danh sách trẻ có mặt lấy từ check-in tại cổng (Attendance App) hoặc SMS.

## 3. Phạm vi và ranh giới phase

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Tổng quan routine của lớp trong ngày; trẻ chưa có routine và thiếu routine bắt buộc; ghi routine cho cả lớp và điều chỉnh từng trẻ; đánh thức nhiều trẻ; thông báo cho phụ huynh khi tạo mới routine; sửa, xoá routine trong ngày; xem ngày của một trẻ; lưu lại khi mất mạng giữa chừng. | Điểm danh, nhiệt độ (Attendance App); xem routine của phụ huynh (BBA-146); thiết lập routine applicable, bắt buộc, Visible to Parents theo level và danh mục món ăn (SMS, BBA-78); đặt sleep period của lớp (SMS); báo cáo routine (SMS); lọc theo record source; xem lịch sử đầy đủ (SMS); sửa routine của ngày trước (SMS); ghi tắm (showering); Note from home (OQ-02). |

## 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| Giáo viên (Teacher) | Lớp được phân công. | Xem, ghi, sửa, xoá routine trong ngày. |
| Senior Teacher | Lớp được phân công. | Như Teacher. |
| System | Routine, lớp, phân công giáo viên, điểm danh trong ngày, cấu hình routine theo level (BBA-78). | Cung cấp danh sách trẻ có mặt; tạo một routine cho mỗi trẻ; tính thời gian từ lần ghi gần nhất và Sleep duration; ghi lịch sử; gửi thông báo cho phụ huynh khi tạo mới; cung cấp routine cho Parents App. |

## 5. Tổng quan tính năng và phân rã chức năng

BBA-148 gồm ba User Story trên Teacher App, đặc tả ở mục 6.

| Module | Tính năng | Mô tả | User Story |
|---|---|---|---|
| Teaching day | Tổng quan routine của lớp | Trẻ có mặt, routine đã ghi, trẻ chưa ghi, routine bắt buộc còn thiếu. | BBA-148: US-001 |
| Teaching day | Ghi routine cho cả lớp | Nhập một lần, áp dụng cho nhiều trẻ, điều chỉnh từng trẻ; mỗi trẻ một routine; thông báo cho phụ huynh khi tạo mới. | BBA-148: US-002 |
| Teaching day | Sửa, xoá routine | Ngày của một trẻ: sửa, xoá routine trong ngày. | BBA-148: US-003 |

## 6. Yêu cầu chức năng theo User Story

### 6.1 BBA-148: US-001 - Tổng quan routine của lớp

#### User Story

Là giáo viên, tôi muốn thấy trong lớp trẻ nào đã có, trẻ nào chưa có routine hôm nay, để không bỏ sót trẻ.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Hệ thống phải hiển thị danh sách trẻ đã check-in hôm nay của lớp đang chọn, kèm routine đã ghi của từng trẻ. |
| FR-002 | Hệ thống phải đánh dấu trẻ chưa có routine nào (To do) và trẻ thiếu routine bắt buộc theo level. |
| FR-003 | Hệ thống phải hiển thị thời gian từ lần ghi gần nhất của Meals, Milk và Toileting & nappy changes cho từng trẻ. |

#### Functional Flow - Main (Luồng chính)

1. Giáo viên mở Routines. Hệ thống hiển thị lớp đang chọn ở bộ chuyển lớp (một lớp hoặc All my classes) (BR-001).
2. Hệ thống hiển thị số trẻ có mặt, số trẻ To do và danh sách trẻ đã check-in hôm nay, mỗi trẻ kèm biểu tượng routine đã ghi (FR-001; FR-002; BR-002).
3. Giáo viên xem cảnh báo thiếu routine bắt buộc và thời gian từ lần ghi gần nhất (FR-003; BR-003), chọn một trẻ để mở ngày của trẻ (US-003) hoặc chọn Record for the class (US-002).

#### Functional Flow - Alternative (Luồng thay thế)

1. All my classes: danh sách nhóm theo lớp; mỗi lớp có số trẻ có mặt và số To do. Chọn Record for the class thì giáo viên chọn một lớp trước (BR-005).
2. Trẻ đã check-out: vẫn hiển thị với nhãn “Gone home” để sửa routine trong ngày. Trẻ check-out khi Sleep chưa có Sleep end time: hiện cảnh báo trên dòng trẻ (BR-006).
3. Lớp chưa có trẻ check-in: hiển thị “No children checked in yet.”

#### Functional Flow - Exception (Luồng ngoại lệ)

1. Không tải được dữ liệu: báo lỗi theo hành vi chuẩn, nút Try again.

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-001 | Giáo viên chỉ thấy lớp được phân công. Danh sách gồm trẻ có check-in hôm nay. |
| BR-002 | Trẻ To do: chưa có routine nào hôm nay. Routine bắt buộc theo loại, cấu hình theo level tại SMS (BBA-78 US-004): mặc định mọi loại applicable bắt buộc với Infant và Playgroup; level khác không bắt buộc. Một loại “đủ” khi đủ field bắt buộc của loại đó. Thiếu thì hiện “Missing: <loại>”, ví dụ “Missing: Sleep, Toileting & nappy changes”. |
| BR-003 | Thời gian từ lần ghi gần nhất do hệ thống tính, ví dụ “3h 10m since the last Milk”; không nhập tay. Khác BBA-78 có chủ ý: giúp giáo viên biết lúc cần cho ăn, uống sữa, thay tã. |
| BR-004 | Trẻ có allergy hoặc bệnh lý có biểu tượng y tế cạnh tên. |
| BR-005 | All my classes chỉ dùng để xem tổng quan. Record for the class ghi cho một lớp: giáo viên chọn một lớp trước khi chọn loại routine. |
| BR-006 | Trẻ check-out khi Sleep chưa có Sleep end time: dòng trẻ ở tổng quan hiện cảnh báo “Still sleeping at check-out”; giáo viên ghi Wake up hoặc sửa Sleep end time trong ngày (AS-02; OQ-04). |
| BR-007 | Ngày, giờ hiển thị theo múi giờ của Centre, định dạng DD/MM/YYYY và 24 giờ (như BBA-146 BR-005). |

#### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | Yêu cầu dữ liệu của lớp không được phân công. | Không cung cấp dữ liệu. |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-148: UI-US-001 - Routines: tổng quan lớp | Teacher App › Routines (màn mặc định): https://bba-teacher.lovable.app/routines |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Bộ chuyển lớp | Chọn | Có | Lựa chọn gần nhất | BR-001;VAL-001 | Một lớp hoặc All my classes. |
| Số trẻ có mặt / To do | Hiển thị | — | Theo lớp | FR-002;BR-002 | Ví dụ “10 here · 3 to do”. |
| Dòng trẻ | Danh sách | — | Trẻ đã check-in | FR-001;BR-004 | Ảnh, tên, biểu tượng y tế, biểu tượng routine đã ghi. |
| Missing | Nhãn | — | Ẩn | FR-002;BR-002 | “Missing: Sleep, Toileting & nappy changes”. |
| Thời gian từ lần ghi gần nhất | Hiển thị | — | Theo trẻ | FR-003;BR-003 | Meals, Milk, Toileting & nappy changes. |
| Gone home | Nhãn | — | Ẩn | FR-001 | Hiện khi trẻ đã check-out. |
| Still sleeping at check-out | Nhãn | — | Ẩn | BR-006 | Hiện khi trẻ check-out mà Sleep chưa có Sleep end time. |
| Record for the class | Thao tác | — | Luôn hiện | BR-005 | Mở luồng ghi cho cả lớp (US-002); ở All my classes thì chọn lớp trước. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-001 | Đọc phân công lớp, danh sách check-in / check-out hôm nay, cấu hình routine applicable và bắt buộc theo level (BBA-78) và routine đã ghi. Xem tổng quan không tạo dữ liệu. |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-001 | Lớp Infant A có 12 trẻ, 10 trẻ đã check-in, chưa có routine | cô Priya mở Routines | hiện 10 trẻ và “10 here · 10 to do” | FR-001;FR-002;BR-001;DATA-001 |
| AC-002 | Mia (Infant) đã có Meals, chưa có Sleep và Toileting & nappy changes | cô Priya xem dòng của Mia | hiện “Missing: Sleep, Toileting & nappy changes” | FR-002;BR-002 |
| AC-003 | Milk gần nhất của Leo lúc 09:00, hiện tại 12:10 | cô Priya xem dòng của Leo | hiện “3h 10m since the last Milk” | FR-003;BR-003 |
| AC-004 | Cô Priya dạy Nursery 2 và K1 Blue | cô chọn All my classes | danh sách nhóm theo hai lớp | BR-001 |
| AC-005 | Noah đã check-out lúc 15:00 | cô Priya xem danh sách | Noah có nhãn Gone home | FR-001 |
| AC-006 | Cô Priya đang ở All my classes | cô chọn Record for the class | app yêu cầu chọn Nursery 2 hoặc K1 Blue trước khi chọn loại routine | BR-005 |
| AC-007 | Leo có Sleep bắt đầu 12:30, chưa có Sleep end time; Leo check-out lúc 13:15 | cô Priya xem tổng quan | dòng Leo hiện Gone home và “Still sleeping at check-out” | BR-006 |
| AC-008 | Không tải được dữ liệu tổng quan | cô Priya mở Routines | báo lỗi và hiện nút Try again; chọn Try again thì tải lại | FR-001 |
| AC-009 | Leo có allergy | cô Priya xem danh sách | dòng Leo có biểu tượng y tế cạnh tên | BR-004 |
| AC-010 | Cô Priya không được phân công lớp K2 Red | cô mở bộ chuyển lớp | không có K2 Red; không xem được dữ liệu K2 Red | BR-001;VAL-001 |
| AC-011 | Centre ở Singapore; Meals của Mia ghi lúc 14:05 ngày 01/12/2026 giờ Centre | cô Priya xem ngày của Mia | routine hiện 01/12/2026 và 14:05 | BR-007 |

#### Dependencies (Phụ thuộc)

Phân công lớp (SMS); check-in / check-out (Attendance App, BBA-149/150); cấu hình routine applicable, bắt buộc theo level (SMS, BBA-78 US-004); hồ sơ sức khoẻ của trẻ.

### 6.2 BBA-148: US-002 - Ghi routine cho cả lớp

#### User Story

Là giáo viên, tôi muốn ghi một routine cho cả lớp trong vài thao tác rồi chỉnh riêng trẻ khác biệt, để ghi nhanh mà vẫn đúng từng trẻ.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-004 | Hệ thống phải cho chọn loại routine applicable cho level của lớp, nhập form một lần và áp dụng cho nhiều trẻ của lớp. |
| FR-005 | Hệ thống phải chọn sẵn mọi trẻ đã check-in và chưa check-out; giáo viên bỏ chọn trẻ không áp dụng và chỉnh giá trị riêng cho từng trẻ. |
| FR-006 | Khi lưu, hệ thống phải tạo một routine riêng cho mỗi trẻ được chọn, ghi giáo viên đăng nhập là người ghi. |
| FR-007 | Hệ thống phải cho đánh thức (ghi Sleep end time) cho nhiều trẻ đang Sleeping cùng lúc. |
| FR-008 | Khi tạo mới routine thành công, hệ thống phải gửi thông báo cho phụ huynh của từng trẻ. |

#### Functional Flow - Main (Luồng chính)

1. Giáo viên chọn Record for the class (ở All my classes thì chọn lớp trước, BR-005) rồi chọn loại: Meals, Milk, Sleep, Toileting & nappy changes, Mood; chỉ hiện loại applicable cho level của lớp (FR-004; BR-010). Thứ tự luồng chờ xác nhận ở OQ-06.
2. Giáo viên nhập form theo BR-011 một lần.
3. Hệ thống hiển thị danh sách trẻ đã check-in và chưa check-out, tất cả được chọn sẵn (FR-005; BR-008). Giáo viên bỏ chọn trẻ không áp dụng, chỉnh giá trị trên dòng của trẻ khác biệt hoặc mở form đầy đủ cho trẻ đó.
4. Giáo viên chọn Save (N children). Hệ thống kiểm tra (VAL-002 đến VAL-006), tạo một routine cho mỗi trẻ (FR-006; BR-009), hiển thị “<Routine> saved for N children”, gửi thông báo cho phụ huynh của từng trẻ (FR-008; BR-016) và quay lại tổng quan.

#### Functional Flow - Alternative (Luồng thay thế)

1. Sleep: Sleep start time và Sleep end time mặc định theo sleep period của lớp nhập trên SMS (BR-012); để trống Sleep end time thì trẻ hiển thị “Sleeping”. Giáo viên chọn Wake up, chọn các trẻ đang Sleeping và lưu: Sleep end time = thời điểm hiện tại (FR-007; BR-013).
2. Ghi cho một trẻ (từ ngày của trẻ, US-003): form như trên, không có bước chọn trẻ; được thêm, xoá ảnh (BR-014).
3. Giáo viên chọn Cancel: không lưu.

#### Functional Flow - Exception (Luồng ngoại lệ)

1. Mất mạng khi lưu: routine đã lưu giữ nguyên; app liệt kê trẻ chưa lưu và nút Retry; Retry không tạo routine trùng (BR-015).
2. Dữ liệu không hợp lệ: báo lỗi tại trường, không lưu (VAL-002 đến VAL-006).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-008 | Danh sách chọn trẻ chỉ gồm trẻ đã check-in và chưa check-out; trẻ Gone home không có trong danh sách. Khác BBA-78 BR-005 có chủ ý: Teacher App ghi cho trẻ đang có mặt (Plane: “children present”). |
| BR-009 | Mỗi trẻ được chọn nhận một routine riêng ; sửa routine của một trẻ không đổi routine của trẻ khác (BBA-78 BR-003). Phụ huynh chỉ thấy routine của con mình và thuộc loại Visible to Parents theo level (BBA-78 FR-013; BBA-146). “Logged by” là giáo viên đăng nhập, không đổi được (AS-01). |
| BR-010 | Chỉ hiện loại routine applicable cho level của lớp, theo cấu hình tại SMS (BBA-78 FR-012); mặc định mọi loại applicable cho mọi level, riêng Milk chỉ Infant. |
| BR-011 | Field theo loại (theo BBA-78): Meals – Time it happened, Meal type (Breakfast / Morning snack / Lunch / Afternoon snack / Late snack), Amount eaten (All / Most / Some / None), What was served; Milk – Time it happened, Milk prepared (ml), Milk consumed (ml); Sleep – Sleep start time, Sleep end time, Sleep quality (Slept well / Disrupted sleep), Sleep duration (hệ thống tính); Toileting & nappy changes – Time it happened, Toileting / nappy changes (Diaper / Potty / Accident), Contents (Wet / BM / Dry); Mood – Time it happened, Mood (Happy / Settled / Quiet / Tired / Unsettled / Upset; OQ-05). Mọi loại có Note (tuỳ chọn). Field bắt buộc: Milk consumed (Milk), Sleep start time (Sleep). |
| BR-012 | Time it happened mặc định là thời điểm hiện tại, sửa được; không sau thời điểm hiện tại và không trước giờ check-in của trẻ (khác BBA-78 có chủ ý, theo BR-008). Sleep start time và Sleep end time mặc định theo sleep period của lớp nhập trên SMS (BBA-78 BR-007). Sleep duration = Sleep end time − Sleep start time, do hệ thống tính. |
| BR-013 | Sleep chưa có Sleep end time hiển thị “Sleeping”. Wake up chỉ áp dụng cho trẻ đang Sleeping và ghi Sleep end time = thời điểm hiện tại. Khác BBA-78 có chủ ý: giáo viên ghi lúc trẻ thức dậy. |
| BR-014 | Ảnh chỉ thêm khi ghi cho một trẻ (khác BBA-78 có chủ ý: tránh ảnh nhóm vào album của trẻ khác). Ảnh lưu vào album theo loại routine của trẻ (BBA-78 BR-009); app báo “This photo will be saved to the child’s <routine type> album.” |
| BR-015 | Lưu theo từng trẻ: trẻ lưu thành công giữ nguyên khi trẻ khác lỗi. Mỗi lần lưu có mã để Retry không tạo routine trùng. |
| BR-016 | Tạo mới routine thành công thì gửi thông báo cho phụ huynh của từng trẻ, mỗi trẻ một thông báo; mở thông báo thì vào màn Routines của trẻ trên Parents App (BBA-146). Sửa, xoá routine không gửi thông báo (BBA-78 FR-007, BR-008). Cách gộp thông báo: OQ-03. |

#### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-002 | Không trẻ nào được chọn. | Nút Save không dùng được; hiện “Select at least one child”. |
| VAL-003 | Thiếu field bắt buộc theo loại (Milk consumed, Sleep start time). | Báo field bắt buộc, không lưu. |
| VAL-004 | Sleep end time không sau Sleep start time. | Báo “Sleep end time must be after <Sleep start time>.”, không lưu. |
| VAL-005 | Milk prepared hoặc Milk consumed ngoài 0–500; Milk consumed lớn hơn Milk prepared. | Báo “Check the amount: 0–500 ml, consumed not more than prepared.”, không lưu. |
| VAL-006 | Time it happened sau thời điểm hiện tại hoặc trước giờ check-in của trẻ. | Báo “Check the time: not before check-in or after now.”, không lưu. |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-148: UI-US-002 - Chọn loại routine | Routines › Record for the class › chọn loại: https://bba-teacher.lovable.app/routines |
| BBA-148: UI-US-002 - Form routine | Routines › Record for the class › form theo loại: https://bba-teacher.lovable.app/routines |
| BBA-148: UI-US-002 - Chọn trẻ và điều chỉnh | Routines › Record for the class › danh sách trẻ: https://bba-teacher.lovable.app/routines |
| BBA-148: UI-US-002 - Wake up | Routines › Wake up: https://bba-teacher.lovable.app/routines. Prototype dùng một đường dẫn cho mọi màn Routines. |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Chọn lớp | Chọn | Có (All my classes) | Lớp đang chọn | BR-005 | Chỉ hiện khi đang ở All my classes. |
| Loại routine | Chọn | Có | — | FR-004;BR-010 | Meals / Milk / Sleep / Toileting & nappy changes / Mood; chỉ loại applicable cho level. |
| Time it happened | Giờ | Không | Thời điểm hiện tại | VAL-006;BR-012 | Giờ của routine (Meals, Milk, Toileting & nappy changes, Mood). |
| Sleep start time | Giờ | Có (Sleep) | Theo sleep period của lớp (SMS) | VAL-003;BR-012 | Giờ bắt đầu ngủ. |
| Sleep end time | Giờ | Không | Theo sleep period của lớp (SMS) | VAL-004;BR-013 | Trống = Sleeping. |
| Sleep duration | Hiển thị | — | Hệ thống tính | BR-012 | Sleep end time − Sleep start time. |
| Sleep quality | Chọn | Không | Trống | — | Slept well / Disrupted sleep. |
| Meal type / Amount eaten | Chọn | Không | — | BR-011 | Theo BR-011; Amount eaten chỉnh được theo từng trẻ. |
| What was served | Ô nhập | Không | Trống | BR-011 | Tối đa 200 ký tự (OQ-05). |
| Milk prepared (ml) / Milk consumed (ml) | Ô số | Milk consumed: Có (Milk) | Trống | VAL-003;VAL-005 | Số nguyên 0–500 (OQ-05). |
| Toileting / nappy changes / Contents | Chọn | Không | — | BR-011 | Diaper / Potty / Accident; Wet / BM / Dry. |
| Mood | Chọn | Không | — | BR-011 | Theo BR-011. |
| Note | Ô nhập | Không | Trống | BR-011 | Tối đa 500 ký tự (OQ-05); phụ huynh đọc được. |
| Photo | Ảnh | Không | Chỉ khi ghi cho một trẻ | BR-014 | Chụp hoặc chọn từ thư viện; xoá ảnh đã thêm trước khi lưu; lưu vào album theo loại routine. |
| Danh sách trẻ | Danh sách chọn | Có | Mọi trẻ đã check-in, chưa check-out được chọn | FR-005;BR-008;VAL-002 | Bỏ chọn; chỉnh giá trị trên dòng; mở form đầy đủ. |
| Save (N children) / Cancel | Thao tác | — | Save mờ khi không có trẻ | VAL-002 đến VAL-006 | Lưu một routine cho mỗi trẻ và gửi thông báo (BR-016); Cancel đóng không lưu. |
| Wake up | Thao tác | — | Hiện khi có trẻ Sleeping | FR-007;BR-013 | Ghi Sleep end time = hiện tại cho các trẻ được chọn. |
| Retry | Thao tác | — | Ẩn | BR-015 | Lưu lại cho trẻ chưa lưu. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-002 | Lưu mỗi routine một bản ghi: Centre, trẻ, lớp, ngày, loại, các field theo BR-011, Note, ảnh, người ghi, thời điểm ghi, record source = Teacher app, mã lần lưu. |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-012 | Infant A có 10 trẻ đã check-in | cô Priya ghi Meals, Meal type Lunch, Amount eaten “All” cho cả lớp, đổi Mia thành “Some” rồi Save | 9 trẻ có Amount eaten All, Mia có Some; mỗi routine “Logged by Priya” , record source Teacher app; mỗi phụ huynh chỉ thấy routine của con mình | FR-004;FR-005;FR-006;BR-009;DATA-002 |
| AC-013 | Form Sleep có Sleep start time 13:00 | giáo viên nhập Sleep end time 12:30 và Save | báo “Sleep end time must be after 13:00.”, không lưu | VAL-004 |
| AC-014 | Form Milk | giáo viên để trống Milk consumed và Save | báo field bắt buộc, không lưu | VAL-003;BR-011 |
| AC-015 | Giáo viên bỏ chọn tất cả trẻ | giáo viên xem nút Save | Save không dùng được, hiện “Select at least one child” | VAL-002 |
| AC-016 | Lưu Meals cho 10 trẻ, 3 trẻ lỗi do mất mạng | giáo viên chọn Retry khi có mạng | 3 routine còn lại được tạo; mỗi trẻ có đúng một Meals của lần ghi đó | BR-015 |
| AC-017 | Sleep period của lớp trên SMS là 12:00–14:00 | giáo viên ghi Sleep cho cả lớp | Sleep start time mặc định 12:00, Sleep end time mặc định 14:00 | BR-012 |
| AC-018 | 5 trẻ đang Sleeping | giáo viên chọn Wake up lúc 14:05 cho cả 5 trẻ | 5 Sleep có Sleep end time 14:05 và Sleep duration được tính | FR-007;BR-012;BR-013 |
| AC-019 | 8 trẻ có Sleep hôm nay: 5 trẻ Sleeping, 3 trẻ đã có Sleep end time | giáo viên chọn Wake up | danh sách Wake up chỉ có 5 trẻ Sleeping | FR-007;BR-013 |
| AC-020 | Leo check-in lúc 08:30 | giáo viên ghi Meals cho Leo lúc 08:00 | báo “Check the time: not before check-in or after now.”, không lưu | VAL-006;BR-012 |
| AC-021 | Form Milk | giáo viên nhập Milk prepared 120, Milk consumed 150 và Save | báo “Check the amount: 0–500 ml, consumed not more than prepared.”, không lưu | VAL-005 |
| AC-022 | Giáo viên đã nhập form Meals cho cả lớp | giáo viên chọn Cancel | không routine nào được tạo; không gửi thông báo | FR-004 |
| AC-023 | Noah đã check-out lúc 15:00 | giáo viên chọn Record for the class | Noah không có trong danh sách chọn trẻ | FR-005;BR-008 |
| AC-024 | Lớp K1 Blue thuộc level K1; cấu hình mặc định | giáo viên chọn Record for the class | danh sách loại không có Milk | FR-004;BR-010 |
| AC-025 | Giáo viên ghi Meals cho riêng Mia | giáo viên thêm 2 ảnh, xoá 1 ảnh rồi Save | routine có 1 ảnh, ảnh nằm trong album Meals của Mia | BR-014 |
| AC-026 | Infant A có 10 trẻ đã check-in | cô Priya lưu Meals cho 10 trẻ | phụ huynh của mỗi trẻ nhận một thông báo; mở thông báo thì vào Routines của con mình | FR-008;BR-016 |

#### Dependencies (Phụ thuộc)

US-001; Parents App hiển thị routine và mở từ thông báo (BBA-146); album ảnh theo loại routine của trẻ (BBA-78); cấu hình routine applicable, Visible to Parents và sleep period của lớp (SMS, BBA-78); gửi thông báo (Communication).

### 6.3 BBA-148: US-003 - Sửa, xoá routine

#### User Story

Là giáo viên, tôi muốn sửa hoặc xoá routine ghi nhầm, để thông tin gửi phụ huynh luôn đúng.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-009 | Hệ thống phải hiển thị ngày của một trẻ: mọi routine trong ngày theo giờ. |
| FR-010 | Hệ thống phải cho giáo viên của lớp sửa, xoá routine trong ngày hiện tại của trẻ và ghi lịch sử. |

#### Functional Flow - Main (Luồng chính)

1. Giáo viên chọn một trẻ ở tổng quan. Hệ thống hiển thị ngày của trẻ: routine theo giờ (FR-009).
2. Giáo viên chọn một routine rồi Edit, sửa (kể cả thêm, xoá ảnh) và Save. Hệ thống kiểm tra như US-002, lưu và ghi lịch sử , không gửi thông báo (FR-010; BR-017; BR-016).
3. Giáo viên chọn Remove ở một routine và xác nhận. Hệ thống ẩn routine với phụ huynh và ghi lịch sử (BR-019).

#### Functional Flow - Alternative (Luồng thay thế)

1. Giáo viên chọn Add ở ngày của trẻ: ghi routine cho một trẻ (US-002, được thêm ảnh).
2. Giáo viên huỷ xác nhận xoá: routine giữ nguyên.

#### Functional Flow - Exception (Luồng ngoại lệ)

1. Routine thuộc ngày trước: chỉ xem, không có Edit, Remove (BR-018).
2. Không lưu được: báo lỗi theo hành vi chuẩn, giữ nội dung đang sửa.

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-017 | Mọi giáo viên được phân công lớp của trẻ được sửa, xoá routine của trẻ trong ngày hiện tại, kể cả routine giáo viên khác ghi (BBA-78 BR-011; OQ-01). Sửa routine tạo từ ghi cho cả lớp chỉ đổi bản ghi của trẻ đó (BBA-78 BR-003). Edit cho thêm, xoá ảnh của routine. “Logged by” giữ nguyên; lưu thêm người sửa và thời điểm. |
| BR-018 | Routine của ngày trước chỉ xem trên Teacher App ; sửa trên SMS (BBA-78). Khác BBA-78 có chủ ý: app phục vụ ghi trong ngày. |
| BR-019 | Xoá cần xác nhận “Remove this entry? Parents will no longer see it.”. Routine đã xoá không hiện với phụ huynh, vẫn có trong lịch sử. |
| BR-020 | App hiện Logged by, Edited by trên routine; lịch sử đầy đủ xem trên SMS (BBA-78 FR-010). Khác BBA-78 có chủ ý: màn hình app gọn cho giáo viên. |

#### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-007 | Sửa routine với dữ liệu không hợp lệ. | Áp dụng VAL-003 đến VAL-006; không lưu. |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-148: UI-US-003 - Ngày của trẻ | Routines › chọn tên trẻ: https://bba-teacher.lovable.app/routines |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Dòng routine | Danh sách | — | Sắp theo giờ | FR-009;BR-020 | Loại, Time it happened, field theo loại, Note, ảnh, Logged by, Edited by. |
| Edit | Thao tác | — | Chỉ ngày hiện tại | FR-010;BR-017;BR-018 | Mở form sửa ; thêm, xoá ảnh. |
| Remove | Thao tác | — | Chỉ ngày hiện tại | FR-010;BR-019 | Xác nhận rồi xoá. |
| Add | Thao tác | — | Chỉ ngày hiện tại | BR-014 | Ghi routine cho trẻ này. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-003 | Ghi lịch sử sửa, xoá routine: giá trị cũ / mới, người thao tác, thời điểm. Xoá là ẩn, không xoá vật lý. |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-027 | Cô Priya ghi Meals, Amount eaten “All” cho Mia | cô Lan (cùng lớp) sửa thành “Some” | routine hiện Some, “Logged by Priya”, “Edited by Lan <giờ>” | FR-010;BR-017;BR-020 |
| AC-028 | Cô Priya ghi Meals cho cả lớp 10 trẻ | cô Lan sửa Amount eaten của Mia | chỉ routine của Mia đổi; 9 trẻ còn lại giữ nguyên | BR-017;BR-009 |
| AC-029 | Milk 10:00 của Mia ghi nhầm | giáo viên Remove và xác nhận | phụ huynh không còn thấy Milk 10:00; lịch sử có người xoá và thời điểm | FR-010;BR-019;DATA-003 |
| AC-030 | Mia có routine hôm qua | giáo viên mở routine đó | chỉ xem, không có Edit, Remove | FR-009;BR-018 |
| AC-031 | Meals của Mia đã gửi thông báo khi tạo | giáo viên sửa Amount eaten và Save | dữ liệu cập nhật; phụ huynh không nhận thêm thông báo | FR-010;BR-016 |
| AC-032 | Meals của Mia có 2 ảnh | giáo viên Edit, xoá 1 ảnh và Save | routine và album Meals của Mia còn 1 ảnh | BR-017;BR-014 |
| AC-033 | Milk của Mia: Milk prepared 120 | giáo viên sửa Milk consumed thành 150 và Save | báo “Check the amount: 0–500 ml, consumed not more than prepared.”, không lưu | VAL-007 |

#### Dependencies (Phụ thuộc)

US-001; US-002; lịch sử đầy đủ trên SMS (BBA-78).

## 7. Giả định và câu hỏi mở

### Giả định

| AS ID | Giả định |
|---|---|
| AS-01 | iPad dùng chung: mỗi giáo viên đăng nhập tài khoản riêng; “Logged by” là người đang đăng nhập (FR-006; BR-009). |
| AS-02 | Trẻ check-out khi Sleep chưa có Sleep end time: hiện cảnh báo ở tổng quan, giáo viên ghi Wake up hoặc sửa Sleep end time trong ngày (BR-006). |

### Câu hỏi mở

| Mã câu hỏi | Quyết định cần có | Người quyết định | Ưu tiên | Quyết định của BBA |
|---|---|---|---|---|
| OQ-01 | Xác nhận cho giáo viên sửa, xoá routine do giáo viên khác ghi (Plane ghi “own entries”; FRS theo BBA-78 BR-011). | BBA / PO | Cao |  |
| OQ-02 | Note from home thuộc task nào (Parents App gửi, Teacher App đọc)? | BBA / PO | Cao |  |
| OQ-03 | Ghi cho cả lớp N trẻ: mỗi phụ huynh nhận một thông báo mỗi lần ghi, hay gộp theo khoảng thời gian? | BBA / Product | Trung bình |  |
| OQ-04 | Xử lý trẻ check-out khi Sleep chưa có Sleep end time (hiện theo AS-02). | BBA / HQ Ops | Trung bình |  |
| OQ-05 | Đồng bộ giới hạn 0–500 ml, độ dài What was served (200) và Note (500), danh mục Mood (Happy / Settled / Quiet / Tired / Unsettled / Upset) với BBA-78. | BBA / Product | Trung bình |  |
| OQ-06 | Thứ tự luồng: Plane “chọn trẻ → routine → chi tiết”; FRS “routine → chi tiết → chọn trẻ” (khớp BBA-78 và prototype). Xác nhận thứ tự. | BBA / PO | Thấp |  |

## 8. Phụ lục

### Phụ lục A. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRD này |
|---|---|
| Routine | Một hoạt động chăm sóc ghi cho một trẻ: Meals, Milk, Sleep, Toileting & nappy changes, Mood (theo BBA-78). |
| Record for the class | Ghi một routine cho nhiều trẻ của một lớp bằng một lần nhập. |
| To do | Trẻ đã check-in nhưng chưa có routine nào trong ngày. |
| Routine bắt buộc | Loại routine mỗi trẻ của level cần có trong ngày, cấu hình tại SMS (BBA-78); loại “đủ” khi đủ field bắt buộc. |
| Applicable | Loại routine được ghi cho level, cấu hình tại SMS (BBA-78). |
| Visible to Parents | Loại routine phụ huynh được xem theo level, cấu hình tại SMS (BBA-78). |
| Sleep period | Giờ ngủ của lớp, nhập khi tạo lớp trên SMS; dùng làm mặc định cho Sleep. |
| Sleeping | Trạng thái của trẻ có Sleep chưa có Sleep end time. |
| Record source | Kênh tạo routine; routine tạo trên Teacher App có record source = Teacher app. |
| Logged by | Giáo viên ghi routine; là người đăng nhập, không đổi được. |
