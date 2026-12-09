# Functional Requirements Specification — Release Calendar – CRUD

**Dự án:** Busy Bees Asia SMS · **Module:** SMS — Learning › Learning setup · **Tính năng:** BBA-117 Release calendar – CRUD  
**Mã tài liệu:** FRS-3.4.4.05_Release_Calendar · **Sprint:** 5 · **Phiên bản:** 0.1 · **Trạng thái:** BẢN NHÁP CHỜ XÁC NHẬN · **Ngày:** 09/12/2026  
**Người soạn:** Business Analysis · **Người review:** HaiNguyen · **Người duyệt:** BBA

## 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 01/12/2026 | Business Analysis | Khởi tạo |  |

**Mức sẵn sàng:** Bản nháp đã có User Story, yêu cầu chức năng, quy tắc nghiệp vụ, quy tắc kiểm tra, yêu cầu dữ liệu và tiêu chí nghiệm thu.

## 2. Mục đích và bối cảnh

HQ Admin và HQ Curriculum thiết lập lịch công bố báo cáo cho từng Centre theo Brand và Năm học. Mỗi lịch có một loại lịch: Monthly (Hằng tháng), Termly (Theo học kỳ) hoặc Semesterly (Theo nửa năm). Hệ thống sinh các kỳ công bố từ ngày của Năm học và học kỳ. Với từng kỳ, HQ bật hoặc tắt việc cho phụ huynh xem báo cáo. Hệ thống ghi lại lịch sử thay đổi.

## 3. Phạm vi triển khai

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Danh sách lịch công bố theo Brand, Centre, Năm học và bộ lọc. Tạo, sửa loại lịch và xóa lịch công bố. Chi tiết lịch: các kỳ công bố sinh theo loại lịch; bật hoặc tắt hiển thị cho phụ huynh từng kỳ. Lịch sử thay đổi. | Thiết lập Năm học và ngày học kỳ (Learning setup › Academic year & terms). Chấm, duyệt và phát hành báo cáo tiến bộ. Portfolio. Ngày bắt đầu và kết thúc nhập báo cáo. |

## 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| HQ Admin, HQ Curriculum | Trong phạm vi Brand được phân quyền. | Tạo, sửa loại lịch, xóa lịch công bố; bật hoặc tắt hiển thị cho phụ huynh từng kỳ. |
| Centre Director, giáo viên | Trong phạm vi Centre hoặc lớp phụ trách. | Xem lịch công bố của Centre mình; không sửa được. |
| Phụ huynh | Con của mình. | Chỉ thấy báo cáo của kỳ đang bật hiển thị cho phụ huynh. |

## 5. Tổng quan tính năng và phân rã chức năng

| Module | Tính năng | Mô tả | User Story |
|---|---|---|---|
| Learning setup | Danh sách lịch công bố | Xem, lọc danh sách lịch công bố theo Brand, Centre, Năm học; tạo, sửa loại lịch, xóa lịch. | BBA-117: US-001 |
| Learning setup | Chi tiết lịch công bố | Các kỳ công bố sinh theo loại lịch; bật hoặc tắt hiển thị cho phụ huynh từng kỳ. | BBA-117: US-002 |
| Learning setup | Lịch sử thay đổi | Thao tác, người thực hiện, thời điểm. | BBA-117: US-003 |

## 6. Yêu cầu chức năng theo User Story

### 6.1 BBA-117: US-001 - Danh sách lịch công bố

#### User Story

Là HQ Curriculum, tôi muốn tạo và quản lý lịch công bố báo cáo cho từng Centre theo Brand và Năm học, để mỗi Centre công bố báo cáo theo đúng tần suất.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Hệ thống hiển thị danh sách lịch công bố. Mỗi dòng gồm Brand, Centre, Năm học, Loại lịch và Thao tác (Xem, Sửa loại lịch, Xóa). |
| FR-002 | HQ lọc danh sách theo Brand, Centre, Năm học và Loại lịch. |
| FR-003 | HQ tạo lịch công bố: chọn Brand, Centre thuộc Brand, Năm học và Loại lịch (Monthly, Termly hoặc Semesterly) rồi lưu. |
| FR-004 | HQ sửa loại lịch của một lịch công bố theo điều kiện ở BR-004. |
| FR-005 | HQ xóa một lịch công bố sau khi xác nhận, theo điều kiện ở BR-004. |

#### Functional Flow - Main (Luồng chính)

1. HQ mở Learning › Setup › Release calendar. Hệ thống hiển thị danh sách lịch công bố (FR-001; BR-001).
2. HQ chọn Tạo lịch, chọn Brand, Centre, Năm học, Loại lịch rồi Lưu (FR-003; BR-002; BR-003; VAL-001; VAL-002).
3. Hệ thống tạo lịch và sinh các kỳ công bố theo loại lịch (FR-003; FR-006; BR-005).

#### Functional Flow - Alternative (Luồng thay thế)

1. HQ lọc danh sách theo Brand, Centre, Năm học hoặc Loại lịch (FR-002).
2. Sửa loại lịch: HQ chọn Sửa loại lịch, chọn loại mới rồi Lưu; hệ thống kiểm tra điều kiện, cập nhật loại lịch và sinh lại các kỳ công bố (FR-004; BR-004; VAL-003).
3. Xóa: HQ chọn Xóa và xác nhận; hệ thống kiểm tra điều kiện rồi xóa lịch (FR-005; BR-004; VAL-003).

#### Functional Flow - Exception (Luồng ngoại lệ)

1. Thiếu Brand, Centre, Năm học hoặc Loại lịch: hệ thống chặn lưu (VAL-001).
2. Đã có lịch cùng Brand, Centre, Năm học: hệ thống chặn tạo (VAL-002).
3. Centre đã có lớp có báo cáo trong kỳ công bố đang diễn ra: hệ thống chặn xóa và chặn sửa loại lịch (VAL-003).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-001 | HQ Admin và HQ Curriculum thiết lập lịch công bố. Centre Director và giáo viên chỉ xem lịch của Centre mình. |
| BR-002 | Mỗi Brand, Centre, Năm học có tối đa một lịch công bố. Hệ thống kiểm tra trùng theo Brand, Centre, Năm học. |
| BR-003 | Loại lịch gồm ba loại: Monthly – mỗi tháng một kỳ công bố; Termly – mỗi học kỳ một kỳ công bố; Semesterly – mỗi nửa năm học (hai học kỳ liên tiếp) một kỳ công bố. |
| BR-004 | Chỉ xóa lịch hoặc sửa loại lịch khi Centre chưa có lớp nào có báo cáo trong kỳ công bố đang diễn ra. Nếu đã có, HQ phải đợi kỳ đó kết thúc: hết tháng (Monthly), hết học kỳ (Termly) hoặc hết nửa năm học (Semesterly). |

#### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | Lưu lịch thiếu Brand, Centre, Năm học hoặc Loại lịch. | Hệ thống chặn lưu và đánh dấu trường còn thiếu. |
| VAL-002 | Tạo lịch khi đã có lịch cùng Brand, Centre, Năm học. | Hệ thống chặn tạo và báo “Centre đã có lịch công bố cho năm học này”. |
| VAL-003 | Xóa lịch hoặc sửa loại lịch khi Centre đã có lớp có báo cáo trong kỳ công bố đang diễn ra. | Hệ thống chặn và báo “Centre đã có lớp có báo cáo trong kỳ hiện tại. Chỉ xóa hoặc đổi loại lịch sau ngày {ngày kết thúc kỳ}.” |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-117: UI-US-001 - Danh sách lịch công bố | https://bba-sms-crm.lovable.app/learning/setup?tab=calendar |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Bộ lọc Brand / Centre / Năm học / Loại lịch | Chọn | Không | Tất cả | FR-002 | Lọc danh sách. |
| Bảng lịch công bố | Bảng | — | Sắp theo Brand, Centre | FR-001;BR-001 | Cột Brand, Centre, Năm học, Loại lịch, Thao tác. Bấm vào dòng để mở chi tiết (US-002). |
| Tạo lịch | Thao tác | — | — | FR-003 | Mở biểu mẫu tạo lịch. |
| Brand | Chọn | Có | — | FR-003;VAL-001 | Brand trong phạm vi được phân quyền. |
| Centre | Chọn | Có | — | FR-003;VAL-001;VAL-002 | Chỉ liệt kê Centre thuộc Brand đã chọn. |
| Năm học | Chọn | Có | Năm học hiện tại | FR-003;VAL-001;VAL-002 | Lấy từ Năm học của Brand. |
| Loại lịch (Report release) | Chọn | Có | — | FR-003;FR-004;BR-003 | Monthly (Hằng tháng), Termly (Theo học kỳ), Semesterly (Theo nửa năm). |
| Sửa loại lịch / Xóa | Thao tác | — | Trên từng dòng | FR-004;FR-005;BR-004;VAL-003 | Xóa có hỏi xác nhận. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-001 | Lưu lịch công bố: Brand, Centre, Năm học, Loại lịch, người tạo, thời điểm tạo. |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-001 | Small Wonder Tampines có lịch Termly năm 2026; Odyssey Orchard có lịch Monthly năm 2026 | HQ mở Release calendar | Bảng có 2 dòng với Brand, Centre, Năm học, Loại lịch tương ứng | FR-001;DATA-001 |
| AC-002 | Như AC-001 | HQ lọc Loại lịch = Monthly | Bảng chỉ còn dòng Odyssey Orchard | FR-002 |
| AC-003 | Small Wonder Bukit Timah chưa có lịch năm 2026 | HQ tạo lịch Small Wonder · Bukit Timah · 2026 · Termly | Lịch xuất hiện trong bảng; chi tiết có 4 kỳ theo 4 học kỳ của năm 2026 | FR-003;BR-003;BR-005 |
| AC-004 | Small Wonder Tampines đã có lịch năm 2026 | HQ tạo thêm lịch Small Wonder · Tampines · 2026 | Hệ thống chặn tạo và báo Centre đã có lịch công bố cho năm học này | BR-002;VAL-002 |
| AC-005 | — | HQ tạo lịch mà chưa chọn Loại lịch | Hệ thống chặn lưu và đánh dấu Loại lịch | VAL-001 |
| AC-006 | Lịch Small Wonder Tampines 2026 loại Termly; học kỳ 3 (29/06–04/09/2026) đang diễn ra; lớp Sunbeams đã có báo cáo trong học kỳ 3 | HQ xóa lịch hoặc đổi sang Monthly ngày 20/08/2026 | Hệ thống chặn và báo chỉ xóa hoặc đổi loại lịch sau ngày 04/09/2026 | FR-004;FR-005;BR-004;VAL-003 |
| AC-007 | Lịch Small Wonder Bukit Timah 2026; chưa lớp nào có báo cáo trong kỳ đang diễn ra | HQ đổi loại lịch từ Termly sang Monthly | Loại lịch đổi thành Monthly; chi tiết sinh lại các kỳ theo tháng | FR-004;BR-004;BR-005 |
| AC-008 | Như AC-007 | HQ chọn Xóa và xác nhận | Lịch không còn trong bảng | FR-005;BR-004 |
| AC-009 | Centre Director Tampines mở Release calendar | CD tìm thao tác Tạo lịch, Sửa loại lịch, Xóa | Không có các thao tác này | BR-001 |

#### Dependencies (Phụ thuộc)

Năm học và ngày học kỳ của Brand (Learning setup › Academic year & terms); Centre, lớp (SMS); báo cáo tiến bộ; US-002.

### 6.2 BBA-117: US-002 - Chi tiết lịch công bố

#### User Story

Là HQ Curriculum, tôi muốn xem các kỳ công bố của một lịch và bật hoặc tắt việc cho phụ huynh xem báo cáo từng kỳ, để phụ huynh chỉ thấy báo cáo khi HQ cho phép.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-006 | Khi HQ mở một lịch, hệ thống hiển thị bảng các kỳ công bố sinh theo Loại lịch, gồm Kỳ, Bắt đầu, Kết thúc, Phụ huynh (trạng thái) và Thao tác. |
| FR-007 | Termly: mỗi học kỳ một dòng. Monthly: các dòng nhóm theo học kỳ, mỗi học kỳ có các dòng báo cáo tháng (ví dụ Học kỳ 1: Báo cáo tháng 1, tháng 2, tháng 3). Semesterly: mỗi nửa năm học một dòng, gồm hai học kỳ liên tiếp. |
| FR-008 | Với từng kỳ, HQ bật (Release to parents) hoặc tắt (Hold) hiển thị cho phụ huynh. Kỳ đã bật hiển thị trạng thái Released kèm người bật và ngày bật. |
| FR-009 | Bảng có liên kết “Change these in Academic year & terms” để mở màn Năm học và học kỳ. |

#### Functional Flow - Main (Luồng chính)

1. HQ chọn một dòng trong danh sách; hệ thống mở chi tiết lịch và hiển thị các kỳ công bố (FR-006; FR-007; BR-005).
2. HQ chọn Release to parents trên một kỳ; trạng thái chuyển sang Released, ghi người bật và ngày bật (FR-008; BR-006; BR-007).

#### Functional Flow - Alternative (Luồng thay thế)

1. HQ chọn Hold trên một kỳ đang Released; trạng thái chuyển sang Held và phụ huynh không còn thấy báo cáo của kỳ đó (FR-008; BR-006).
2. Ngày học kỳ chưa đúng: HQ chọn “Change these in Academic year & terms” để sửa ngày ở màn Năm học và học kỳ (FR-009; BR-005).

#### Functional Flow - Exception (Luồng ngoại lệ)

1. Năm học chưa có ngày học kỳ: bảng không có kỳ nào và hiển thị “Chưa có học kỳ cho năm học này” kèm liên kết sang Năm học và học kỳ (FR-009; BR-005).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-005 | Ngày bắt đầu và kết thúc của các kỳ công bố lấy từ Năm học và học kỳ của Brand; không sửa trên màn này. Đổi Loại lịch hoặc đổi ngày học kỳ thì hệ thống sinh lại các kỳ. |
| BR-006 | Kỳ ở trạng thái Held (tắt): phụ huynh không thấy báo cáo của kỳ đó, kể cả khi báo cáo tiến bộ đã được công bố. Kỳ ở trạng thái Released (bật): phụ huynh thấy báo cáo đã công bố của kỳ đó. |
| BR-007 | Mặc định mỗi kỳ mới sinh ở trạng thái Held. |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-117: UI-US-002 - Chi tiết lịch công bố | https://bba-sms-crm.lovable.app/learning/setup?tab=calendar |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Thông tin lịch | Hiển thị | — | — | FR-006 | Brand, Centre, Năm học, Loại lịch. |
| Bảng kỳ công bố | Bảng | — | Theo thứ tự thời gian | FR-006;FR-007;BR-005 | Cột Kỳ (Term / Báo cáo tháng / Nửa năm), Bắt đầu, Kết thúc, Phụ huynh, Thao tác. Monthly nhóm dòng theo học kỳ. |
| Phụ huynh | Nhãn | — | Held | FR-008;BR-006;BR-007 | Released kèm người bật và ngày bật; Held kèm ngày kết thúc kỳ. |
| Release to parents / Hold | Thao tác | — | Theo trạng thái | FR-008;BR-006 | Held thì hiện Release to parents; Released thì hiện Hold. |
| Change these in Academic year & terms | Liên kết | — | — | FR-009;BR-005 | Mở màn Năm học và học kỳ. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-002 | Lưu từng kỳ công bố: lịch, tên kỳ, ngày bắt đầu, ngày kết thúc, trạng thái (Held, Released), người bật, ngày bật. |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-010 | Năm học 2026 của Small Wonder có 4 học kỳ; lịch Tampines loại Termly | HQ mở chi tiết lịch | Bảng có Term 1 (02/01–13/03), Term 2 (23/03–29/05), Term 3 (29/06–04/09), Term 4 (14/09–18/12) | FR-006;FR-007;BR-005 |
| AC-011 | Lịch Odyssey Orchard 2026 loại Monthly; Học kỳ 1 từ 01/01 đến 01/03 | HQ mở chi tiết lịch | Học kỳ 1 có các dòng Báo cáo tháng 1, tháng 2, tháng 3, mỗi dòng có trạng thái và thao tác riêng | FR-007 |
| AC-012 | Lịch Brighton Montessori 2026 loại Semesterly; năm học có 4 học kỳ | HQ mở chi tiết lịch | Bảng có 2 dòng: Nửa năm 1 (Học kỳ 1–2), Nửa năm 2 (Học kỳ 3–4) | FR-007;BR-003 |
| AC-013 | Term 3 của Small Wonder Tampines đang Held; báo cáo của Mia trong Term 3 đã được công bố | Phụ huynh của Mia mở báo cáo | Phụ huynh không thấy báo cáo Term 3 | BR-006;BR-007 |
| AC-014 | Như AC-013 | Priya chọn Release to parents trên Term 3 ngày 10/09/2026 | Term 3 hiển thị Released · Priya Nair · 10 Sep 2026; phụ huynh của Mia thấy báo cáo Term 3 | FR-008;BR-006;DATA-002 |
| AC-015 | Năm học 2026 của Bright Path chưa có học kỳ | HQ mở lịch của Bright Path | Bảng không có kỳ nào, hiển thị “Chưa có học kỳ cho năm học này” kèm liên kết sang Năm học và học kỳ | FR-009;BR-005 |

#### Dependencies (Phụ thuộc)

US-001; Năm học và học kỳ (Learning setup › Academic year & terms); báo cáo tiến bộ đã công bố; Parents App.

### 6.3 BBA-117: US-003 - Lịch sử thay đổi

#### User Story

Là HQ Curriculum, tôi muốn biết ai đã tạo, sửa, xóa lịch công bố hoặc bật, tắt hiển thị cho phụ huynh và vào lúc nào.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-010 | Hệ thống lưu và hiển thị lịch sử thay đổi: tạo lịch, sửa loại lịch, xóa lịch, Release to parents, Hold. Mỗi dòng hiển thị thao tác, lịch và kỳ liên quan, người thực hiện, thời điểm. |

#### Functional Flow - Main (Luồng chính)

1. HQ mở Lịch sử thay đổi từ màn Release calendar để xem lịch sử chung, hoặc từ chi tiết lịch để xem lịch sử của lịch đó (FR-010).
2. Hệ thống xếp thao tác mới nhất lên đầu (FR-010; BR-008).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-008 | Mỗi thao tác tạo lịch, sửa loại lịch, xóa lịch, Release to parents hoặc Hold đều được ghi kèm người thực hiện và thời điểm. Lịch sử vẫn giữ sau khi lịch bị xóa. |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-117: UI-US-003 - Lịch sử thay đổi | https://bba-sms-crm.lovable.app/learning/setup?tab=calendar |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Lịch sử thay đổi | Danh sách | — | Mới nhất trước | FR-010;BR-008 | Thao tác, lịch, kỳ, người thực hiện, thời điểm. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-003 | Lịch sử lưu lịch, kỳ (nếu có), thao tác, giá trị cũ, giá trị mới, người thực hiện và thời điểm. |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-016 | Priya tạo lịch Small Wonder Bukit Timah lúc 09:00, đổi sang Monthly lúc 10:00 và bật Báo cáo tháng 1 lúc 11:00 ngày 02/02/2026 | HQ mở lịch sử của lịch đó | Lịch sử lần lượt hiển thị Release to parents · Báo cáo tháng 1 (11:00), Sửa loại lịch Termly → Monthly (10:00), Tạo lịch (09:00), đều do Priya | FR-010;BR-008;DATA-003 |
| AC-017 | Lịch Small Wonder Bukit Timah đã bị xóa | HQ mở lịch sử chung | Lịch sử vẫn có các dòng của lịch đó, kể cả dòng Xóa lịch | BR-008 |

#### Dependencies (Phụ thuộc)

US-001; US-002.

## 7. Phụ lục

### Phụ lục A. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRS này |
|---|---|
| Lịch công bố | Thiết lập công bố báo cáo của một Centre trong một Năm học, gồm loại lịch và các kỳ công bố. |
| Loại lịch | Tần suất công bố: Monthly (Hằng tháng), Termly (Theo học kỳ), Semesterly (Theo nửa năm). |
| Kỳ công bố | Một khoảng thời gian trong lịch mà báo cáo của nó được bật hoặc tắt hiển thị cho phụ huynh: một tháng, một học kỳ hoặc một nửa năm học. |
| Held / Released | Held: phụ huynh không thấy báo cáo của kỳ. Released: phụ huynh thấy báo cáo đã công bố của kỳ. |

### Phụ lục B. Điểm cần xác nhận

| # | Nội dung |
|---|---|
| 1 | Semesterly: tài liệu hiểu là mỗi nửa năm học (hai học kỳ liên tiếp) một kỳ công bố. Prototype tiếng Việt ghi “Mỗi học kỳ”, dễ nhầm với Termly. |
| 2 | Monthly: tháng nằm ở ranh giới hai học kỳ (ví dụ tháng 3 khi học kỳ 1 kết thúc 13/03 và học kỳ 2 bắt đầu 23/03) thuộc học kỳ nào. |
| 3 | “Đã có báo cáo” trong BR-004 được hiểu là đã có ít nhất một báo cáo bắt đầu chấm (khác Not started) trong kỳ công bố đang diễn ra. |
