# Functional Requirements Specification — My Children – Child Profile

**Dự án:** Busy Bees Asia SMS · **Module:** Parents App — Account & Home · **Tính năng:** HISUINTERN-544 Danh sách con, hồ sơ con, lớp học  
**Mã tài liệu:** FRS-HISUINTERN-544_My_Children · **Sprint:** 5 · **Phiên bản:** 0.2 · **Trạng thái:** BẢN NHÁP CHỜ XÁC NHẬN · **Ngày:** 04/12/2026  
**Người soạn:** Business Analysis · **Người review:** HaiNguyen · **Người duyệt:** BBA

## 1. Kiểm soát tài liệu

| Phiên bản | Ngày | Tác giả | Tóm tắt thay đổi | Duyệt |
|---|---|---|---|---|
| 0.1 | 01/12/2026 | Business Analysis | Khởi tạo |  |

**Mức sẵn sàng:** Bản nháp đã có User Story, yêu cầu chức năng, quy tắc nghiệp vụ, yêu cầu dữ liệu và tiêu chí nghiệm thu.

## 2. Mục đích và bối cảnh

Trên Parents App, phụ huynh xem hồ sơ của trẻ đang xem. Hồ sơ gồm: thông tin của trẻ, thông tin phụ huynh và người phụ trách, thông tin sức khỏe căn bản, và thông tin lớp học gồm lớp chính và các lớp năng khiếu.

## 3. Phạm vi và ranh giới phase

| Trong phạm vi | Ngoài phạm vi |
|---|---|
| Xem hồ sơ của trẻ đang xem gồm : thông tin trẻ; thông tin phụ huynh và người phụ trách; thông tin sức khỏe căn bản; thông tin lớp học (lớp chính và lớp năng khiếu). | Danh sách con và chuyển trẻ (BBA-145). Khai báo, sửa thông tin sức khỏe và xem đầy đủ hồ sơ sức khỏe (HISUINTERN-548). Sửa thông tin liên hệ của phụ huynh và cài đặt thông báo (HISUINTERN-564). Người đón được ủy quyền (BBA-181, BBA-182). Đăng nhập (HISUINTERN-543). Rút học (HISUINTERN-561). Điểm danh kèm người đưa, người đón (HISUINTERN-546). Sửa ghi danh, lớp, Centre của trẻ. |

## 4. Tác nhân, vai trò và quyền truy cập

| Tác nhân | Phạm vi | Quyền / Trách nhiệm |
|---|---|---|
| Phụ huynh (Guardian) | Trẻ đang xem theo BBA-145. | Xem hồ sơ của trẻ. Không sửa được thông tin trong hồ sơ. |
| Hệ thống | Thông tin trẻ, phụ huynh, sức khỏe, lớp và giáo viên trên SMS. | Hiển thị hồ sơ của trẻ đang xem. |

## 5. Tổng quan tính năng và phân rã chức năng

| Module | Tính năng | Mô tả | User Story |
|---|---|---|---|
| Account & Home | Xem hồ sơ trẻ | 4 khối: thông tin trẻ, phụ huynh, sức khỏe, lớp học. | HISUINTERN-544: US-001 |

## 6. Yêu cầu chức năng theo User Story

### 6.1 HISUINTERN-544: US-001 - Xem hồ sơ trẻ

#### User Story

Là phụ huynh, tôi muốn xem hồ sơ của trẻ đang xem, gồm thông tin của trẻ, phụ huynh, sức khỏe và lớp học, v…v… để nắm thông tin cơ bản của trẻ ở một chỗ.

#### Functional Requirements (Yêu cầu chức năng)

| FR ID | Yêu cầu chức năng |
|---|---|
| FR-001 | Thông tin trẻ hiển thị họ tên, Brand, Centre và lớp của trẻ đang xem. Ví dụ: Emma Tan, Small Wonder Preschool · Tampines · Nursery 2. |
| FR-002 | Thông tin phụ huynh hiển thị các phụ huynh và người phụ trách của trẻ. Mỗi người gồm họ tên, quan hệ với trẻ và số điện thoại. |
| FR-003 | Thông tin sức khỏe của trẻ hiển thị thông tin căn bản: dị ứng và bệnh lý của trẻ. |
| FR-004 | Thông tin lớp học hiển thị lớp chính trẻ đang học và giáo viên phụ trách, sau đó các lớp năng khiếu của trẻ đang theo học. |

#### Functional Flow - Main (Luồng chính)

1. Phụ huynh mở hồ sơ của trẻ đang xem (FR-001).
2. Ứng dụng hiển thị khối thông tin trẻ (FR-001, BR-001).
3. Ứng dụng hiển thị khối thông tin phụ huynh (FR-002).
4. Ứng dụng hiển thị khối thông tin sức khỏe (FR-003, BR-002).
5. Ứng dụng hiển thị khối thông tin lớp học (FR-004, BR-003).

#### Functional Flow - Alternative (Luồng thay thế)

1. Phụ huynh chuyển sang trẻ khác theo BBA-145. Cả 4 khối hiển thị thông tin của trẻ vừa chọn (FR-001).
2. Phụ huynh chọn View in Health. Ứng dụng mở hồ sơ sức khỏe đầy đủ của trẻ (FR-003).
3. Trẻ không học lớp năng khiếu nào: khối lớp học chỉ hiển thị lớp chính (FR-004).

#### Functional Flow - Exception (Luồng ngoại lệ)

1. Trẻ đang tạm nghỉ: ứng dụng ẩn khối thông tin lớp học cho đến khi trẻ quay lại (BR-004).
2. Không tải được hồ sơ: ứng dụng báo lỗi và cho phụ huynh thử lại (FR-001).

#### Business Rules (Quy tắc nghiệp vụ)

| BR ID | Quy tắc |
|---|---|
| BR-001 | Phụ huynh chỉ xem hồ sơ trẻ. |
| BR-002 | Thông tin sức khỏe phân biệt trẻ chưa khai báo với trẻ đã khai báo không có dị ứng, bệnh lý. Trẻ chưa khai báo thì hiển thị chưa khai báo. |
| BR-003 | Thông tin lớp học không hiển thị tên, ảnh hay thông tin của trẻ khác trong lớp. |

#### UI Reference (Tham chiếu giao diện)

| Mã màn hình / Phiên bản | Tham chiếu / Link |
|---|---|
| HISUINTERN-544: UI-US-001 - Xem hồ sơ trẻ | https://bba-parents.lovable.app/profile |

#### UI Components / Field Specification (Thành phần giao diện)

| Trường / Điều khiển | Loại | Bắt buộc | Mặc định / Trạng thái | Kiểm tra | Hành vi |
|---|---|---|---|---|---|
| Khối thông tin trẻ | Hiển thị | — | Trẻ đang xem | FR-001;BR-001 | Họ tên; Brand · Centre · lớp. Chỉ xem. |
| Khối thông tin phụ huynh | Danh sách | — | — | FR-002 | Họ tên, quan hệ, số điện thoại của từng phụ huynh, người phụ trách; nhãn Billing contact. |
| Khối thông tin sức khỏe | Hiển thị | — | — | FR-003;BR-002 | Dị ứng, bệnh lý; hoặc chưa khai báo. |
| View in Health | Thao tác | — | — | FR-003 | Mở hồ sơ sức khỏe đầy đủ (HISUINTERN-548). |
| Khối thông tin lớp học | Danh sách | — | Lớp chính trước, lớp năng khiếu sau | FR-004;BR-003; | Tên lớp; loại lớp; thời gian học; giáo viên phụ trách. |

#### Data and Audit (Dữ liệu và audit)

| ID | Yêu cầu |
|---|---|
| DATA-001 | Ứng dụng lấy thông tin trẻ, phụ huynh, sức khỏe, lớp chính, lớp năng khiếu và giáo viên phụ trách từ SMS. Thao tác xem không cập nhật dữ liệu trên SMS (SRS PAR BR-PAR-006). |

#### Acceptance Criteria (Tiêu chí nghiệm thu)

| AC ID | Given (Cho trước) | When (Khi) | Then (Thì) | Linked Rule |
|---|---|---|---|---|
| AC-001 | Emma học lớp Nursery 2 tại Small Wonder Preschool Tampines. | Sarah mở hồ sơ của Emma. | Khối thông tin trẻ hiển thị Emma Tan, Small Wonder Preschool · Tampines · Nursery 2; không có thao tác sửa lớp hoặc Centre. | FR-001;BR-001;DATA-001 |
| AC-002 | Emma có mẹ Sarah Tan và bố David Tan; David là billing contact. | Sarah mở hồ sơ của Emma. | Khối phụ huynh hiển thị Sarah Tan · Mother · +65 9123 4567 và David Tan · Father · +65 9876 5432 có nhãn Billing contact. | FR-002 |
| AC-003 | Emma dị ứng hải sản và các loại hạt, có bệnh hen suyễn. | Sarah mở hồ sơ của Emma. | Khối sức khỏe hiển thị “Allergies: shellfish and nuts (incl. peanuts) · Asthma — inhaler on hand”. Chọn View in Health thì mở hồ sơ sức khỏe đầy đủ của Emma. | FR-003 |
| AC-004 | Hồ sơ sức khỏe của Ethan chưa khai báo. | Sarah mở hồ sơ của Ethan. | Khối sức khỏe hiển thị chưa khai báo, không hiển thị là không có dị ứng. | BR-002 |
| AC-005 | Emma học lớp chính Nursery 2 · Kindness từ 2 Jan đến 18 Dec 2026 với Ms Priya Raman, và lớp năng khiếu Creative Movement từ 1 Jul đến 30 Sep 2026 với Ms Aisyah Rahim. | Sarah mở hồ sơ của Emma. | Khối lớp học hiển thị Nursery 2 · Kindness (Main class, 2 Jan – 18 Dec 2026, Ms Priya Raman) trước, sau đó Creative Movement (Paid enrichment, 1 Jul – 30 Sep 2026, Ms Aisyah Rahim); không có tên trẻ khác. | FR-004;BR-003 |

#### Dependencies (Phụ thuộc)

BBA-145 (trẻ đang xem); hồ sơ sức khỏe (HISUINTERN-548); dữ liệu phụ huynh, lớp, lớp năng khiếu và phân công giáo viên trên SMS.

## 7. Phụ lục

### Phụ lục A. Thuật ngữ

| Thuật ngữ | Định nghĩa trong FRS này |
|---|---|
| Hồ sơ trẻ | Màn hiển thị 4 khối thông tin của trẻ đang xem: trẻ, phụ huynh, sức khỏe, lớp học (Scope BA). |
| Billing contact | Phụ huynh đứng tên trên hóa đơn (SRS PAR mục 2). |
| Lớp năng khiếu (Paid enrichment) | Lớp học thêm ngoài lớp chính, ví dụ Creative Movement (SRS PAR 1.2, Prototype). |
| Giáo viên phụ trách (Lead teacher) | Giáo viên phụ trách lớp, hiển thị trên từng lớp (Prototype). |

### Phụ lục B. Nguồn tham chiếu

| Tên viết tắt | Tài liệu | Ghi chú |
|---|---|---|
| SRS PAR | BBA-SMS-SRS-Parents-App v0.1 (14/10/2026): 1.2 My children (View child profile, View classes), 10.2 Profile (View family contacts), BR-PAR-003, BR-PAR-006, BR-PAR-007 | Nguồn chính. |
| Plane | Mô tả task HISUINTERN-544 trên Plane | View child profile; View classes; đổi con đã có ở BBA-145. |
| Scope BA | Scope HISUINTERN-544 do BA chốt ngày 04/12/2026 | Hồ sơ trẻ gồm 4 khối: thông tin trẻ, phụ huynh, sức khỏe, lớp học. |
| S4-Q | Bảng tổng hợp câu hỏi làm rõ và phản hồi SMS Sprint 4, Q-70-09 | Hồ sơ chưa khai báo khác với đã khai báo không có dị ứng. |
| Prototype | Parents App › Profile: https://bba-parents.lovable.app/profile; Class List: https://bba-parents.lovable.app/class-list (xem ngày 04/12/2026) | Thông tin trẻ, Family & contacts, dị ứng và bệnh lý, lớp chính, lớp ngoại khóa. |
| BBA-145 | FRS BBA-145 Child Switcher V0.2 | Danh sách con, chuyển trẻ. |
