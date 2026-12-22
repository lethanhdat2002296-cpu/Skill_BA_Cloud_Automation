# Functional Requirements Specification — Routines (Parents App)

**Dự án:** Busy Bees Asia SMS · **Module:** Parents App — Daily life · **Tính năng:** BBA-146 Routines  
**Mã tài liệu:** FRD-4.1.2.01_Routines · **Sprint:** 5 · **Phiên bản:** 0.2 · **Trạng thái:** BẢN NHÁP CHỜ XÁC NHẬN · **Ngày:** 01/12/2026  
**Người soạn:** Business Analysis · **Người review:** HaiNguyen · **Người duyệt:** BBA

## 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 26/11/2026 | Business Analysis | Khởi tạo | HaiNguyen |
| 0.1.1 | 22/12/2026 | Business Analysis | Bổ sung US-002: phụ huynh viết ghi chú cho ngày hôm nay (Add a note for today) |  |

**Mức sẵn sàng:** Đã đặc tả đủ User Story, FR, quy tắc, kiểm tra, dữ liệu, tiêu chí nghiệm thu.

## 2. Mục đích và bối cảnh

Tài liệu đặc tả màn hình Routines trên Parents App: phụ huynh xem Routine của trẻ đang chọn theo ngày, lọc theo loại Routine và viết ghi chú cho ngày hôm nay.

## 3. Phạm vi và ranh giới phase

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Xem Routine của trẻ đang chọn theo ngày: thời gian, thông tin theo từng loại Routine, ghi chú và ảnh nếu có; lọc theo loại Routine; chọn ngày trong khoảng từ ngày bắt đầu học đến hôm nay. Viết ghi chú cho ngày hôm nay (Add a note for today); ghi chú hiển thị trong danh sách của ngày đó. | Ghi, sửa, xóa Routine; quản lý danh mục và thiết lập Routine (BBA-78, BBA-148); thông báo về Routine và cài đặt thông báo; điểm danh, nhiệt độ, check-out; chọn trẻ (BBA-145); bình luận, thả cảm xúc, dịch tự động; trao đổi dạng chat. |

## 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| Phụ huynh (Guardian) | Con của mình, đang được chọn. | Xem Routine. Viết ghi chú cho ngày hôm nay. |
| System | Routine đã ghi nhận. | Hiển thị Routine theo trẻ và ngày. Lưu và hiển thị ghi chú của phụ huynh. |

## 5. Tổng quan tính năng và phân rã chức năng

| Module | Tính năng | Mô tả | User Story |
|---|---|---|---|
| Daily life | Xem Routine | Xem Routine của trẻ đang chọn theo ngày; lọc theo loại Routine; chọn ngày. | BBA-146: US-001 |
| Daily life | Ghi chú cho ngày hôm nay | Phụ huynh viết ghi chú cho ngày hôm nay; giáo viên xem ghi chú trên Teacher App. | BBA-146: US-002 |

## 6. Yêu cầu chức năng theo User Story

### 6.1 BBA-146: US-001 - Xem Routine

#### User Story

Là phụ huynh, tôi muốn xem các Routine trong ngày của con ở trường, để nắm được một ngày của con.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Hệ thống phải hiển thị Routine của trẻ đang chọn theo ngày đã chọn. |
| FR-002 | Hệ thống cho phụ huynh lọc theo loại Routine và chọn ngày khác trong khoảng từ ngày bắt đầu học đến hôm nay. |

#### Functional Flow - Main (Luồng chính)

1. Phụ huynh mở Routines. Hệ thống hiển thị Routine của trẻ đang chọn cho ngày hôm nay, theo thứ tự thời gian (FR-001; BR-002).
2. Phụ huynh chọn ngày khác hoặc chọn loại Routine. Hệ thống hiển thị Routine khớp với điều kiện lọc (FR-002).
3. Phụ huynh xem Time it happened, thông tin theo loại Routine, Note và Photograph; chạm ảnh để xem toàn màn hình (FR-001; BR-004).

#### Functional Flow - Alternative (Luồng thay thế)

1. Ngày đã chọn không có lịch học (public holiday, event) hoặc trẻ vắng: hiển thị thông tin tương ứng: ngày lễ, sự kiện hoặc trẻ vắng (FR-001; BR-006).
2. Ngày đã chọn có lịch học, trẻ không vắng nhưng giáo viên hoặc nhân viên chưa nhập hoặc không nhập Routine: hiển thị trạng thái chưa có Routine, không nêu lý do (FR-001; BR-007).
3. Bộ lọc không có kết quả: hiển thị trạng thái không có kết quả (FR-002).

#### Functional Flow - Exception (Luồng ngoại lệ)

1. Trẻ không phải con của phụ huynh: không hiển thị Routine của trẻ đó (BR-001).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-001 | Phụ huynh chỉ xem Routine của con mình. |
| BR-002 | Routine hiển thị theo thứ tự thời gian. Bộ lọc mặc định All và chỉ gồm các loại Routine. |
| BR-003 | Routine đã sửa hiển thị nội dung mới nhất. Routine đã xoá không hiển thị. Hiển thị tên nhân viên tạo, sửa khi ghi nhận Routine. |
| BR-004 | Mỗi Routine hiển thị Time it happened, tên nhân viên tạo / sửa (BR-003), Note và Photograph nếu có, cùng thông tin theo loại Routine (theo BBA-78):<br>• Meals: <br>+ Meal type (Breakfast / Morning snack / Lunch / Afternoon snack / Late snack); <br>+ Amount eaten (All / Most / Some / None);.<br>• Milk: <br>+ Milk prepared (ml); Milk consumed (ml).<br>• Sleep: <br>+ Sleep start time; Sleep end time; Sleep duration; Sleep quality (Slept well / Disrupted sleep).<br>• Toileting & nappy changes: <br>+ Toileting / nappy changes (Diaper / Potty / Accident); Contents (Wet / BM / Dry).<br>• Mood: Mood (theo danh mục tại BBA-78).<br>Trường không có dữ liệu thì không hiển thị. |
| BR-005 | Ngày, giờ hiển thị theo múi giờ của Centre, định dạng DD/MM/YYYY và 24 giờ. |
| BR-006 | Ngày không có lịch học hoặc trẻ vắng: nếu ngày đã chọn là public holiday, có event (không diễn ra lịch học) hoặc trẻ vắng, hệ thống hiển thị thông tin tương ứng thay cho danh sách Routine. |
| BR-007 | Ngày chưa có Routine: ngoài các trường hợp ở BR-006, nếu giáo viên hoặc nhân viên chưa nhập hoặc không nhập Routine thì hệ thống hiển thị trạng thái chưa có Routine, không nêu lý do. |

#### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | Ngày được chọn trước ngày bắt đầu học của trẻ hoặc sau hôm nay. | Không cho chọn ngày đó. |

#### UI Reference (Tham chiếu giao diện)

*Lưu ý: UX/UI hiện tại mang tính tham khảo, chưa chốt.*

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-146: UI-US-001 - Routines | https://bba-parents.lovable.app/routines |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Trẻ đang chọn | Hiển thị | — | Theo BBA-145 | FR-001;BR-001 | Tên trẻ đang xem Routine. |
| Bộ chọn ngày | Chọn ngày | Có | Hôm nay | FR-002;VAL-001 | Chọn ngày trong khoảng cho phép. |
| Bộ lọc loại Routine | Chọn | Không | All | FR-002;BR-002 | Chỉ gồm các loại Routine được hiển thị cho phụ huynh. |
| Routine | Danh sách | — | Theo thứ tự thời gian | FR-001;BR-003;BR-004 | Loại, Time it happened, thông tin theo loại (BR-004), tên nhân viên tạo / sửa, Note, Photograph nếu có. |
| Ảnh | Ảnh | — | Ảnh thu nhỏ | FR-001 | Chạm để xem toàn màn hình. |
| Trạng thái trống | Thông điệp | — | Ẩn | FR-001;FR-002;BR-006;BR-007 | Ngày không có lịch học hoặc trẻ vắng: hiện thông tin tương ứng (BR-006). Ngày chưa có Routine hoặc bộ lọc không có kết quả: hiện trạng thái trống, không nêu lý do (BR-007). |
| Thử lại | Thao tác | — | Ẩn | FR-001 | Hiện khi không hiển thị được Routine. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-001 | Xem Routine không tạo hay thay đổi thông tin Routine đã ghi nhận. |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-001 | Emma có hai Routine hôm nay lúc 11:45 và 12:30 | Sarah mở Routines | hiện Routine của Emma ngày hôm nay, mục 11:45 trước mục 12:30 | FR-001;BR-002 |
| AC-002 | Emma có Routine thuộc nhiều loại hôm nay | Sarah chọn một loại Routine | chỉ hiện Routine thuộc loại đã chọn | FR-002;BR-002 |
| AC-003 | Emma không có Routine thuộc loại đã chọn hôm nay | Sarah lọc theo loại đó | hiện trạng thái không có kết quả | FR-002 |
| AC-004 | Ngày 20/11/2026 là ngày học, Emma không vắng, giáo viên không ghi Routine nào cho Emma | Sarah chọn ngày 20/11/2026 | hiện trạng thái chưa có Routine, không nêu lý do | FR-001;FR-002;BR-007 |
| AC-005 | Emma có Routine ngày hôm qua | Sarah chọn ngày hôm qua | hiện Routine của Emma ngày hôm qua | FR-002 |
| AC-006 | Emma bắt đầu học ngày 03/11/2026; hôm nay là 30/11/2026 | Sarah mở bộ chọn ngày | không chọn được ngày trước 03/11/2026 hoặc sau 30/11/2026 | FR-002;VAL-001 |
| AC-007 | Routine 10:00 của Emma đã bị xoá | Sarah mở Routines | không có Routine 10:00 | FR-001;BR-003 |
| AC-008 | Routine 11:45 của Emma được sửa sau khi Sarah đã xem | Sarah mở lại Routines | Routine 11:45 hiện nội dung mới nhất | FR-001;BR-003 |
| AC-009 | Một loại Routine không được hiển thị cho phụ huynh; Emma có Routine thuộc loại đó | Sarah mở Routines | không có Routine thuộc loại đó và bộ lọc không có loại đó | FR-001;FR-002;BR-002 |
| AC-010 | Routine của Emma có ảnh | Sarah chạm vào ảnh | ảnh mở toàn màn hình | FR-001 |
| AC-011 | Noah không phải con của Sarah | Sarah mở Routines của Noah | không hiện Routine của Noah | FR-001;BR-001 |
| AC-012 | Centre của Emma ở Singapore; Routine ghi lúc 14:05 ngày 30/11/2026 giờ Centre | Sarah mở Routines | Routine hiện ngày 30/11/2026 và giờ 14:05 | FR-001;BR-005 |
| AC-013 | Cô Lan ghi Meals cho Emma: Meal type Lunch, Amount eaten Most, What was served “Chicken rice”, lúc 11:45 | Sarah mở Routines | mục Meals hiện 11:45, Lunch, Most, “Chicken rice” và tên cô Lan | FR-001;BR-003;BR-004 |
| AC-014 | Emma có Sleep: Sleep start time 12:30, Sleep end time 14:05, Sleep quality Slept well | Sarah mở Routines | mục Sleep hiện 12:30, 14:05, Sleep duration 1 giờ 35 phút và Slept well | FR-001;BR-004 |
| AC-015 | Emma có Milk: Milk prepared 150 ml, Milk consumed 120 ml | Sarah mở Routines | mục Milk hiện Milk prepared 150 ml, Milk consumed 120 ml | FR-001;BR-004 |
| AC-016 | Emma có Toileting & nappy changes: Diaper, Contents Wet, không có Note | Sarah mở Routines | mục Toileting & nappy changes hiện Diaper, Wet; không hiện Note | FR-001;BR-004 |
| AC-017 | Emma có Mood được ghi lúc 09:00 | Sarah mở Routines | mục Mood hiện 09:00 và Mood đã ghi | FR-001;BR-004 |
| AC-018 | Ngày 21/11/2026 là public holiday tại Centre của Emma | Sarah chọn ngày 21/11/2026 | hiện thông tin ngày lễ, không hiện trạng thái chưa có Routine | FR-001;BR-006 |
| AC-019 | Emma vắng ngày 24/11/2026 | Sarah chọn ngày 24/11/2026 | hiện thông tin Emma vắng ngày đó, không hiện trạng thái chưa có Routine | FR-001;BR-006 |

#### Dependencies (Phụ thuộc)

Trẻ đang chọn (BBA-145); Routine, thông tin theo loại Routine và các loại Routine được hiển thị cho phụ huynh (BBA-78, BBA-148); quan hệ phụ huynh – trẻ và ngày bắt đầu học (Children & Families); lịch nghỉ lễ, sự kiện của Centre và điểm danh của trẻ trên SMS.

### 6.2 BBA-146: US-002 - Viết ghi chú cho ngày hôm nay

#### User Story

Là phụ huynh, tôi muốn viết ghi chú cho ngày hôm nay của con, để giáo viên biết thông tin từ gia đình.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-003 | Hệ thống hiển thị nút “Add a note for today” ở cuối danh sách Routine khi phụ huynh xem ngày hôm nay. |
| FR-004 | Hệ thống lưu ghi chú của phụ huynh và hiển thị ghi chú trong danh sách của ngày đó. |

#### Functional Flow - Main (Luồng chính)

1. Phụ huynh mở Routines, xem ngày hôm nay và chọn “Add a note for today” ở cuối danh sách (FR-003; BR-008).
2. Phụ huynh viết ghi chú rồi lưu. Hệ thống lưu ghi chú cho trẻ đang chọn (FR-004; BR-009).
3. Ghi chú hiển thị trong danh sách của ngày hôm nay. Giáo viên xem ghi chú ở ô “From the family” trên Teacher App (FR-004; BR-010).

#### Functional Flow - Alternative (Luồng thay thế)

1. Phụ huynh chọn ngày khác hôm nay: không hiển thị nút “Add a note for today” (FR-003; BR-008).

#### Functional Flow - Exception (Luồng ngoại lệ)

1. Trẻ không phải con của phụ huynh: phụ huynh không viết được ghi chú cho trẻ đó (BR-009).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-008 | Phụ huynh chỉ viết ghi chú cho ngày hôm nay. Nút “Add a note for today” chỉ hiển thị khi xem ngày hôm nay. |
| BR-009 | Phụ huynh chỉ viết ghi chú cho con mình. Ghi chú gắn với trẻ đang chọn và ngày hôm nay. |
| BR-010 | Ghi chú của phụ huynh hiển thị cho giáo viên ở ô “From the family” trên Teacher App, kèm “Written by [tên người viết]” (BBA-148). |

#### UI Reference (Tham chiếu giao diện)

*Lưu ý: UX/UI hiện tại mang tính tham khảo, chưa chốt.*

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-146: UI-US-002 - Add a note for today | https://bba-parents.lovable.app/routines |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Nút “Add a note for today” | Thao tác | — | Hiện khi xem ngày hôm nay | FR-003;BR-008 | Mở ô viết ghi chú. |
| Ô ghi chú | Nhập | — | Trống | FR-004 | Phụ huynh viết nội dung ghi chú. |
| Ghi chú trong danh sách | Hiển thị | — | Ẩn khi chưa có ghi chú | FR-004 | Hiển thị ghi chú đã lưu trong danh sách của ngày đó. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-002 | Mỗi ghi chú lưu trẻ, ngày, nội dung và người viết. |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-020 | Hôm nay là 30/11/2026 | Sarah mở Routines của Emma, ngày hôm nay | cuối danh sách có nút “Add a note for today” | FR-003;BR-008 |
| AC-021 | Sarah đang xem Routines của Emma ngày hôm nay | Sarah chọn “Add a note for today”, viết “Emma ngủ muộn tối qua” và lưu | ghi chú hiện trong danh sách ngày hôm nay của Emma | FR-004;BR-009 |
| AC-022 | Sarah đang xem Routines của Emma | Sarah chọn ngày hôm qua | không hiện nút “Add a note for today” | FR-003;BR-008 |
| AC-023 | Sarah đã lưu ghi chú cho Emma hôm nay | cô Lan mở Routines trên Teacher App và chọn Emma | ô “From the family” hiện ghi chú của Sarah và “Written by Sarah” | BR-010 |

#### Dependencies (Phụ thuộc)

Trẻ đang chọn (BBA-145); hiển thị ghi chú cho giáo viên ở ô “From the family” trên Teacher App (BBA-148).

## 7. Phụ lục

### Phụ lục A. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRD này |
|---|---|
| Routine | Một hoạt động chăm sóc được ghi nhận cho trẻ ở nghiệp vụ nguồn (BBA-78, BBA-148). Loại Routine theo nghiệp vụ nguồn. |
| Loại Routine được hiển thị cho phụ huynh | Loại Routine được thiết lập cho phụ huynh xem tại nghiệp vụ nguồn (BBA-78). |
| Trạng thái trống | Thông điệp khi ngày có lịch học nhưng chưa có Routine (BR-007) hoặc bộ lọc không có kết quả; không nêu lý do. |
| Ghi chú từ nhà | Ghi chú phụ huynh viết cho ngày hôm nay của trẻ trên Parents App (Add a note for today). Giáo viên xem ở ô “From the family” trên Teacher App (BBA-148). |
