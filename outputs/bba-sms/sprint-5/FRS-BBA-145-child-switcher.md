# Functional Requirements Specification — Child Switcher

**Dự án:** Busy Bees Asia SMS · **Module:** Parents App — Account & Home · **Tính năng:** BBA-145 Child switcher  
**Mã tài liệu:** FRS-4.1.1.01_Child_Switcher · **Sprint:** 5 · **Phiên bản:** 0.2 · **Trạng thái:** BẢN NHÁP CHỜ XÁC NHẬN · **Ngày:** 03/12/2026  
**Người soạn:** Business Analysis · **Người rà soát:** HaiNguyen · **Người duyệt:** BBA

## 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 26/11/2026 | Business Analysis | Khởi tạo | HaiNguyen |

**Mức sẵn sàng:** Bản nháp đã có User Story, yêu cầu chức năng, quy tắc nghiệp vụ, quy tắc kiểm tra, yêu cầu dữ liệu và tiêu chí nghiệm thu.

## 2. Mục đích và bối cảnh

Trên Parents App, phụ huynh chạm vào thẻ của một trẻ để xem thông tin của trẻ đó, kể cả khi các con học ở các Centre, Brand hoặc quốc gia khác nhau. Sau mỗi lần chuyển, các màn hình tải thông tin mới nhất của trẻ vừa chọn. Ứng dụng ghi nhớ trẻ được chọn gần nhất để hiển thị khi phụ huynh mở lại (Scope BBA-145, SRS PAR 1.2).

Danh sách chỉ hiển thị trẻ đã liên kết với tài khoản phụ huynh trên SMS và được cấp quyền xem cho tài khoản đó (Scope BA).

## 3. Phạm vi và ranh giới phase

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Xem danh sách trẻ đủ điều kiện. Chạm vào thẻ để chuyển sang xem trẻ khác và tải thông tin mới nhất của trẻ đó trên các màn hình. Ứng dụng ghi nhớ trẻ xem gần nhất. Khi quay lại ứng dụng đang chạy nền, phụ huynh tiếp tục xem cùng trẻ trên cùng màn hình. | Xem hồ sơ con và lớp học (HISUINTERN-544). Quản lý quyền xem và quan hệ giữa phụ huynh với trẻ trên SMS (Children & Families). Đăng nhập và kích hoạt tài khoản. Nội dung riêng của từng màn hình Home, Attendance, Routines và Fees. Tự động chuyển trẻ khi mở thông báo của trẻ khác. |

## 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| Phụ huynh (Guardian) | Trẻ đã liên kết với tài khoản và được cấp quyền xem (BR-001). | Xem danh sách và chạm vào thẻ của trẻ muốn xem. |
| Hệ thống | Thông tin trẻ, liên kết với phụ huynh và quyền xem trên SMS. | Hiển thị trẻ đủ điều kiện, tải thông tin của trẻ được chọn và ghi nhớ lựa chọn gần nhất. |

## 5. Tổng quan tính năng và phân rã chức năng

| Module | Tính năng | Mô tả | User Story |
|---|---|---|---|
| Account & Home | Danh sách trẻ | Hiển thị trẻ đủ điều kiện, kể cả trẻ học ở các Centre, Brand hoặc quốc gia khác nhau. | BBA-145: US-001 |
| Account & Home | Chuyển sang xem trẻ khác | Khi phụ huynh chọn trẻ khác, các màn hình tải thông tin mới nhất của trẻ vừa chọn. | BBA-145: US-002 |
| Account & Home | Ghi nhớ trẻ xem gần nhất | Hiển thị trẻ xem gần nhất khi mở lại ứng dụng. Giữ màn hình đang xem khi quay lại ứng dụng đang chạy nền. | BBA-145: US-003 |

## 6. Yêu cầu chức năng theo User Story

### 6.1 BBA-145: US-001 - Xem danh sách trẻ

#### User Story

Là phụ huynh có nhiều con học tại Busy Bees, tôi muốn xem danh sách các con để chọn trẻ cần theo dõi.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Hệ thống hiển thị mỗi trẻ đủ điều kiện theo BR-001 trên một thẻ riêng. Phụ huynh chạm vào thẻ để xem thông tin của trẻ đó. Mỗi thẻ gồm tên trẻ, Brand, Centre, lớp và quốc gia.<br>Ví dụ: Emma Tan, Small Wonder Preschool, Centre Tampines, lớp Nursery 2, Singapore.<br>Nhãn Viewing hiển thị trên thẻ của trẻ đang xem và chuyển sang thẻ của trẻ vừa được chọn (SRS PAR 1.2, Prototype). |

#### Functional Flow - Main (Luồng chính)

1. Phụ huynh mở danh sách trẻ (FR-001).
2. Hệ thống hiển thị thẻ của từng trẻ đủ điều kiện, kể cả trẻ học ở các Centre, Brand hoặc quốc gia khác nhau (FR-001, BR-001, BR-002).

#### Functional Flow - Exception (Luồng ngoại lệ)

1. Nếu tài khoản chưa có trẻ nào đủ điều kiện, hệ thống báo chưa có trẻ để theo dõi (BR-001).
2. Nếu không tải được danh sách, hệ thống báo lỗi và cho phụ huynh thử lại (FR-001).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-001 | Danh sách chỉ hiển thị trẻ đáp ứng cả hai điều kiện sau.<br>1. Trẻ đã liên kết với tài khoản phụ huynh trên SMS (SRS PAR BR-PAR-002).<br>2. Phụ huynh có quyền xem thông tin của trẻ. Quyền này được cấp riêng theo từng trẻ (Scope BA). |
| BR-002 | Với một tài khoản, phụ huynh chỉ cần đăng nhập một lần để xem tất cả trẻ đủ điều kiện theo BR-001, kể cả khi các con học ở các Centre, Brand hoặc quốc gia khác nhau. Ví dụ, Sarah có Emma học tại Small Wonder Tampines (Singapore), Ethan học tại The Schoolhouse Bukit Timah (Singapore) và Sophia học tại Brighton Montessori Mont Kiara (Malaysia). Nếu cả ba đáp ứng BR-001, Sarah sẽ thấy cả ba trong cùng một danh sách. Hệ thống không hiển thị tên, ảnh hoặc thông tin của trẻ không phải con của phụ huynh (SRS PAR BR-PAR-002, BR-PAR-003). |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-145: UI-US-001 - Danh sách trẻ để chuyển | https://bba-parents.lovable.app/children |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Thẻ trẻ | Danh sách | — | Chỉ hiện trẻ đủ điều kiện theo BR-001 | FR-001;BR-001;BR-002 | Hiển thị tên trẻ, Brand, Centre, lớp và quốc gia. Ví dụ: Emma Tan, Small Wonder Preschool, Centre Tampines, lớp Nursery 2, Singapore. |
| Nhãn Viewing | Nhãn | — | Trên thẻ của trẻ đang xem | FR-001 | Đánh dấu trẻ đang xem. Khi phụ huynh chọn trẻ khác, nhãn chuyển sang thẻ của trẻ vừa chọn. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-001 | Hệ thống lấy thông tin trẻ, liên kết với phụ huynh và quyền xem từ SMS. Thao tác xem danh sách không cập nhật dữ liệu trên SMS. |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-001 | Emma học tại Small Wonder Tampines (Singapore) và Sophia học tại Brighton Montessori Mont Kiara (Malaysia). Cả hai trẻ đều đáp ứng BR-001 đối với tài khoản của Sarah. | Sarah mở danh sách trẻ. | Danh sách hiển thị thẻ của Emma và Sophia, gồm tên, Brand, Centre, lớp và quốc gia. | FR-001;BR-002;DATA-001 |
| AC-002 | Tài khoản của Sarah liên kết với Emma và Sophia. Sarah chỉ được cấp quyền xem Sophia. | Sarah mở danh sách trẻ. | Danh sách chỉ có Sophia. | BR-001 |
| AC-003 | Noah không có liên kết với Sarah. | Sarah mở danh sách trẻ. | Danh sách không có Noah. | BR-001;BR-002 |
| AC-004 | Tài khoản của Sarah chưa có trẻ nào đủ điều kiện theo BR-001. | Sarah mở danh sách trẻ. | Hệ thống báo chưa có trẻ để theo dõi. | BR-001 |

#### Dependencies (Phụ thuộc)

Quan hệ phụ huynh – trẻ và quyền xem (Children & Families trên SMS).

### 6.2 BBA-145: US-002 - Chuyển sang xem trẻ khác

#### User Story

Là phụ huynh, tôi muốn chạm vào thẻ của trẻ khác để chuyển sang xem thông tin mới nhất của trẻ đó.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-002 | Phụ huynh có thể chạm vào thẻ trong danh sách để chuyển sang xem trẻ trên thẻ đó (Scope BBA-145, SRS PAR 1.2). |
| FR-003 | Khi phụ huynh chọn trẻ khác, mọi màn hình tải lại thông tin mới nhất của trẻ vừa chọn (Scope BBA-145, SRS PAR BR-PAR-004, Scope BA). |

#### Functional Flow - Main (Luồng chính)

1. Khi đang xem trẻ A, phụ huynh mở danh sách và chạm vào thẻ của trẻ B (FR-002).
2. Hệ thống chuyển nhãn Viewing sang thẻ của trẻ B và tải thông tin mới nhất của trẻ B (FR-003, BR-003).
3. Mọi màn hình như Home, Attendance, Routines, Fees hiển thị thông tin của trẻ B (FR-003, BR-003).

#### Functional Flow - Alternative (Luồng thay thế)

1. Nếu phụ huynh chạm lại vào thẻ của trẻ đang xem, ứng dụng giữ nguyên trẻ và màn hình hiện tại (FR-002).
2. Nếu danh sách chỉ có một trẻ, ứng dụng hiển thị thông tin của trẻ đó (FR-002).

#### Functional Flow - Exception (Luồng ngoại lệ)

1. Nếu không tải được thông tin của trẻ B, ứng dụng báo lỗi và cho phụ huynh thử lại. Thông tin của trẻ A không được hiển thị dưới tên trẻ B (BR-003).
2. Nếu phụ huynh mở thông tin của trẻ không đáp ứng BR-001, ứng dụng xử lý theo VAL-001.

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-003 | Từ khi phụ huynh chọn trẻ mới, các màn hình ngừng hiển thị thông tin của trẻ trước, kể cả trong lúc tải (SRS PAR BR-PAR-004). |

#### Validation Rules (Quy tắc kiểm tra)

| VAL ID | Điều kiện | Phản hồi của hệ thống |
|---|---|---|
| VAL-001 | Phụ huynh mở thông tin của trẻ không đủ điều kiện theo BR-001. | Ứng dụng ẩn thông tin của trẻ, báo “This information is not available.” và đưa phụ huynh về danh sách trẻ. |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-145: UI-US-002 - Chuyển sang xem trẻ khác | https://bba-parents.lovable.app/children |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Thẻ trẻ | Thao tác | — | — | FR-002 | Chạm để xem thông tin của trẻ trên thẻ. |
| Trạng thái đang tải | Hiển thị | — | Ẩn | FR-003;BR-003 | Hiển thị trong lúc tải thông tin của trẻ vừa chọn. Thông tin của trẻ trước không xuất hiện trong lúc tải. |
| Thử lại | Thao tác | — | Ẩn | FR-003 | Hiện khi không tải được thông tin của trẻ được chọn. |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-005 | Sarah đang xem Emma ở màn Attendance. | Sarah chạm vào thẻ của Sophia. | Nhãn Viewing chuyển từ thẻ Emma sang thẻ Sophia. Attendance và các màn hình khác hiển thị thông tin mới nhất của Sophia. Thông tin của Emma không xuất hiện trên các màn hình đó sau khi chuyển. | FR-002;FR-003;BR-003 |
| AC-006 | Sarah đang xem Emma. | Sarah chạm vào thẻ của Sophia, nhưng ứng dụng không tải được thông tin của Sophia. | Ứng dụng báo lỗi và cho Sarah thử lại. Thông tin của Emma không xuất hiện dưới tên Sophia. | FR-003;BR-003 |
| AC-007 | Sarah đang xem Emma. | Sarah chạm lại vào thẻ của Emma. | Hệ thống giữ nguyên Emma và màn hình đang xem. | FR-002 |
| AC-008 | David chỉ có một con là Lucas. | David mở ứng dụng. | Ứng dụng hiển thị thông tin của Lucas ngay khi David mở ứng dụng. | FR-002 |
| AC-009 | Sarah bị thu hồi quyền xem Emma. | Sarah mở thông tin của Emma. | Hệ thống báo “This information is not available.” và đưa Sarah về danh sách trẻ. | VAL-001;BR-001 |

#### Dependencies (Phụ thuộc)

US-001 và các màn hình hiển thị thông tin theo từng trẻ trên Parents App.

### 6.3 BBA-145: US-003 - Ghi nhớ trẻ xem gần nhất

#### User Story

Là phụ huynh, tôi muốn ứng dụng ghi nhớ trẻ đã chọn và giữ màn hình đang xem khi tôi quay lại từ ứng dụng khác.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-004 | Ứng dụng ghi nhớ trẻ xem gần nhất và hiển thị trẻ đó khi phụ huynh mở lại ứng dụng (Scope BBA-145). |
| FR-005 | Khi phụ huynh quay lại Parents App đang chạy nền, ứng dụng giữ nguyên trẻ và màn hình đang xem, đồng thời tải thông tin mới nhất cho màn hình đó (Scope BA). |

#### Functional Flow - Main (Luồng chính)

1. Phụ huynh đang xem Routines của trẻ B, chuyển sang ứng dụng khác (FR-005).
2. Phụ huynh quay lại Parents App (FR-005).
3. Ứng dụng giữ màn hình Routines của trẻ B và tải thông tin mới nhất trên màn hình đó (FR-005, BR-004).

#### Functional Flow - Alternative (Luồng thay thế)

1. Nếu phụ huynh tắt hẳn rồi mở lại ứng dụng, ứng dụng hiển thị trẻ xem gần nhất (FR-004, BR-004).
2. Khi phụ huynh đăng nhập lần đầu, ứng dụng chọn trẻ đầu tiên trong danh sách (BR-005).

#### Functional Flow - Exception (Luồng ngoại lệ)

1. Nếu trẻ xem gần nhất không còn đáp ứng BR-001, ứng dụng hiển thị trẻ đầu tiên còn lại trong danh sách và ẩn thông tin của trẻ cũ (BR-005).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-004 | Trẻ xem gần nhất là trẻ phụ huynh chọn lần cuối. Ứng dụng cập nhật lựa chọn này mỗi khi phụ huynh chuyển sang trẻ khác (Scope BBA-145). |
| BR-005 | Nếu chưa có trẻ xem gần nhất hoặc trẻ đó không còn đủ điều kiện theo BR-001, ứng dụng chọn trẻ đầu tiên trong danh sách (Scope BA). |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| BBA-145: UI-US-003 - Ghi nhớ trẻ xem gần nhất | https://bba-parents.lovable.app/children |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-002 | Ứng dụng lưu lựa chọn gần nhất của phụ huynh. Thao tác này không cập nhật hồ sơ trẻ trên SMS. |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-010 | Sarah đang xem Routines của Sophia. | Sarah chuyển sang ứng dụng khác 30 phút rồi quay lại Parents App. | Ứng dụng vẫn ở màn hình Routines của Sophia và hiển thị thông tin mới nhất. | FR-005;BR-004 |
| AC-011 | Sarah xem Sophia lần cuối rồi tắt hẳn ứng dụng. | Sarah mở lại ứng dụng. | Hệ thống hiển thị thông tin của Sophia. | FR-004;BR-004;DATA-002 |
| AC-012 | Sarah đăng nhập lần đầu. Trong danh sách, Emma đứng trước Sophia. | Sarah vào ứng dụng. | Hệ thống hiển thị thông tin của Emma. | BR-005 |
| AC-013 | Sarah xem Sophia lần cuối, sau đó bị thu hồi quyền xem Sophia. | Sarah mở lại ứng dụng. | Ứng dụng hiển thị Emma và ẩn thông tin của Sophia. | BR-005;BR-001 |

#### Dependencies (Phụ thuộc)

US-001 và US-002.

## 7. Phụ lục

### Phụ lục A. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRS này |
|---|---|
| Thẻ trẻ | Mỗi thẻ hiển thị tên trẻ, Brand, Centre, lớp và quốc gia. Phụ huynh chạm vào thẻ để xem thông tin của trẻ đó (Prototype). |
| Trẻ đang xem | Trẻ được đánh dấu Viewing. Các màn hình hiển thị thông tin của trẻ này. |
| Trẻ xem gần nhất | Trẻ được phụ huynh chọn lần cuối. Ứng dụng dùng lựa chọn này khi mở lại. |

### Phụ lục B. Nguồn tham chiếu

| Tên viết tắt | Tài liệu | Ghi chú |
|---|---|---|
| SRS PAR | BBA-SMS-SRS-Parents-App v0.1 (14/10/2026): 1.1, 1.2 My children (Switch child), BR-PAR-002, BR-PAR-003, BR-PAR-004, AC-PAR-001 | Nguồn chính. |
| Scope BBA-145 | Mô tả scope BBA-145: “Tap the child card to switch between children across centres/brands/countries; remembers the last-viewed child; every screen reloads for the selected child.” | Phạm vi chức năng. |
| Scope BA | Scope BBA-145 do BA chốt ngày 03/12/2026 | Điều kiện hiển thị trẻ trong danh sách, cách tải thông tin khi chuyển trẻ và cách giữ lựa chọn khi quay lại ứng dụng. |
| Prototype | Parents App › My children: https://bba-parents.lovable.app/children (xem ngày 03/12/2026) | Thẻ trẻ, nhãn Viewing. |
