# BBA-156 — FRS-S6-06 · 2.4.1.01 Calendar views + filters (156+157, BA 3)

- Sprint: sprint-06 · Branch: (chưa tạo) · Mở: 2026-12-11
- Plane: [BBA-156](https://plane.bba.dotb.vn/bba/browse/BBA-156/) · BA task [BBA-743](https://plane.bba.dotb.vn/bba/browse/BBA-743/) (BBA-156) + [BBA-745](https://plane.bba.dotb.vn/bba/browse/BBA-745/) (BBA-157), Backlog, chưa gán — chi tiết thô ở `PLANE.md`
- Kế hoạch (xlsx tab S6): 4 giờ BA · BA 19/12 → 19/12 · bàn giao 20/12 · UI/UX UX 1 6 giờ (20/12), BBA-157 làm chung prototype BBA-156
- Drive: (chưa có) · Git: (chưa có)

## Yêu cầu từ Plane (ý chính)
- Lịch admissions Day/Week/Month/Agenda: visit, trial, Open Day, event, ngày lễ theo màu; điều hướng ngày, mở chi tiết, tuân thủ khung hoạt động.
- Thêm/xem/sửa/xoá ngày nghỉ lễ, sự kiện, diễn tập PCCC, đào tạo nhân viên, Learning Journey (theo mô tả tab S6).
- BBA-157: lọc theo centre, host, loại hoạt động/visit. Platform dependency: GP-01, GP-12.

## Acceptance Criteria
- Plane chưa có AC riêng (chỉ có sub-task [BA]/[Dev]/[QA]). Lập AC khi viết FRS.

## Item cũ cần rà soát trước khi viết
| Item | Trạng thái Plane (11/12) | Tài liệu | Lý do |
|---|---|---|---|
| BBA-63 Slot schedules (Visit slot setting) – CRUD | BA [BBA-566](https://plane.bba.dotb.vn/bba/browse/BBA-566/) Done · confirm BBA-1097 Done | Drive (chưa có trong repo) | Cấu hình slot, khung hoạt động |
| BBA-64 View generated schedules | BA [BBA-567](https://plane.bba.dotb.vn/bba/browse/BBA-567/) Done · confirm BBA-1096 Done | Drive (chưa có trong repo) | Sheet rà soát: BBA-65 cần đọc BBA-63 + BBA-64 |
| BBA-65 Cancel a generated slot | BA [BBA-589](https://plane.bba.dotb.vn/bba/browse/BBA-589/) Done · confirm BBA-1095 Done | Drive (chưa có trong repo) | Trạng thái slot huỷ hiển thị trên lịch |

**Phụ thuộc phía sau:** BBA-156 + BBA-157 là đầu vào cho BBA-253 Tạo ngày hội Open Day (S8).

## Scope
**In:** [đề xuất] theo mô tả Plane + tab S6 ở trên.
**Out:** (chốt khi review)
**Câu hỏi mở:**
- 4 giờ BA cho cả lịch + quản lý ngày lễ/sự kiện: rủi ro thiếu giờ.
- BA 1 làm FRS-S6-01 (BBA-159/161/160) cùng ngày 19/12, cũng dựa trên BBA-63/65 → thống nhất thuật ngữ slot/host.
