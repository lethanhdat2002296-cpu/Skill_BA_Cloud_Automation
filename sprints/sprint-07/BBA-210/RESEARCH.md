# RESEARCH BBA-210 / 207 / 208 (23/12/2026)

## Nguồn đã đọc
- Plan tab S7 (cột Chi tiết yêu cầu); Plane 3 item (mô tả trống); WBS 3.3.1.01–11, 3.6.11.01–08.
- SRS Learning 7.1–7.4, BR-LRN-033..046, mục 2, 6, 7. Bản Drive 17/12 so với repo: chỉ khác in đậm, nội dung giống.
- SRS Administration (công tắc Enrichment theo centre / brand), General Requirements (vai trò), Teacher App, Parents App.
- FRS: BBA-67 v0.2 US-002, BBA-84 (nhóm Enrichment, Unit), CRUD Class, School schedules (khung), BBA-142, BBA-143, BBA-137..141, BBA-113.
- Prototype lovable /learning/enrichment (danh sách lớp, chi tiết, tạo lớp, billing). prototypeweb ?sprint=7 chưa có màn Enrichment.

## Chỗ lệch giữa các nguồn
| Chủ đề | Nguồn A | Nguồn B | Đang viết theo |
|---|---|---|---|
| Học bù | WBS 3.3.1.02 (Phase 1): present/absent/make-up, số buổi cần bù | SRS 1.2 loại trừ; WBS 3.3.1.08 make-up là Phase 2 | Không làm (OQ-001) |
| Quản lý lớp | SRS 7.1 có CRUD lớp ở Phase 1 | WBS 3.3.1.05 Term classes là Phase 2; không có task S7 | Ngoài phạm vi, phụ thuộc (OQ-002) |
| Danh mục khóa | WBS 3.3.1.04, plan có Course | SRS chỉ có class + programme | Course = Programme |
| Trạng thái đăng ký | SRS: Active / Left | BBA-67 v0.2: 5 trạng thái (user chốt 22/12) | BBA-67 |
| Ngày kết thúc | SRS 7.3 "before the end date" | SRS 7.4, BR-LRN-037: tới ngày học cuối | Tính cả ngày kết thúc (OQ-006) |
| Centre của trẻ | SRS cột home centre, "existing child" | Prototype "Child at this centre" | SRS (OQ-005) |
| Tiền phí | SRS: phí theo lớp, mỗi buổi | WBS / plan: khoản phí theo đăng ký; 3.6.11.01 giá theo term / session / package | Fee item trên đăng ký |
| Vai trò | SRS Learning có HQ Enrichment team | Administration, danh sách vai trò mặc định không có vai trò này | HQ Enrichment team |

## Khoảng trống ở FRS khác
- BBA-143 (Graduation) không nói tới Enrichment → OQ-008.
- BBA-67 tab Enrichment không có cột Fee item, Sessions per week.
- BBA-209 / 3.6.11.x: ranh giới tính phí, xử lý ở FRS BBA-209.
