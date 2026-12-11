# BBA-181 — FRS-S6-05 · 4.1.4.01 Authorised pickup – create/approve/revoke (181+169+182, BA 3)

- Sprint: sprint-06 · Branch: (chưa tạo) · Mở: 2026-12-11
- Plane: [BBA-181](https://plane.bba.dotb.vn/bba/browse/BBA-181/) · BA task [BBA-793](https://plane.bba.dotb.vn/bba/browse/BBA-793/) (181) · [BBA-769](https://plane.bba.dotb.vn/bba/browse/BBA-769/) (169) · [BBA-795](https://plane.bba.dotb.vn/bba/browse/BBA-795/) (182) — Backlog, chưa gán. Item 181/182 gán khoa.mai — chi tiết thô ở `PLANE.md`
- Kế hoạch (xlsx tab S6): 8 giờ BA (gồm 3 giờ chuyển từ BBA-53 vào 169) · BA 19/12 → 20/12 · bàn giao 22/12 · UI/UX UX 1 9 giờ (21/12)
- Drive: (chưa có) · Git: (chưa có)

## Yêu cầu từ Plane (ý chính)
- BBA-181 (Parent App): phụ huynh gửi yêu cầu thêm người đón — quan hệ, giấy tờ/ảnh, điện thoại, hiệu lực thường xuyên/theo ngày; chờ centre xem xét. GP-05, GP-12.
- BBA-169 (SMS): CD/người được giao duyệt hoặc từ chối; hiệu lực, lý do, thông báo, lịch sử; tích hợp quy tắc duyệt (3 giờ từ BBA-53). GP-01, GP-02.
- BBA-182 (Parent App): phụ huynh thu hồi người đón sau xác nhận, hiệu lực ngay, thông báo centre. GP-05, GP-12.
- Thứ tự trong FRS: 181 → 169 → 182 (sheet điều kiện tiên quyết).

## Acceptance Criteria
- Plane chưa có AC riêng (chỉ có sub-task [BA]/[Dev]/[QA]). Lập AC khi viết FRS.

## Item cũ cần rà soát trước khi viết
| Item | Trạng thái Plane (11/12) | Tài liệu | Lý do |
|---|---|---|---|
| BBA-150 Authorised pickup verification (check-out) | BA [BBA-737](https://plane.bba.dotb.vn/bba/browse/BBA-737/) **In Progress (S5, dat.le)** · confirm [BBA-1176](https://plane.bba.dotb.vn/bba/browse/BBA-1176/) Todo | Chưa có trong repo | Dùng danh sách người đón do 181/169 tạo — phải khớp trường, hiệu lực |
| BBA-73 Handover recording (dropped off / picked up by) | BA BBA-605 Done · confirm BBA-1087 Done | `projects/bba/Document/FSD/Sprint 4/BBA-73_Handover_Recording_VI.md` | Định nghĩa người đón khi bàn giao |
| BBA-145 Child switcher (Parent App) | BA [BBA-729](https://plane.bba.dotb.vn/bba/browse/BBA-729/) Delivered · confirm [BBA-1179](https://plane.bba.dotb.vn/bba/browse/BBA-1179/) Todo | harness `sprints/sprint-05/BBA-145/` (Drive) | Quyền theo cặp phụ huynh–trẻ (đã chốt ở BBA-145) |
| BBA-53 Approval flows configuration | BA [BBA-557](https://plane.bba.dotb.vn/bba/browse/BBA-557/) In Progress (S6) · confirm [BBA-1102](https://plane.bba.dotb.vn/bba/browse/BBA-1102/) Todo | `projects/bba/Document/FSD/Sprint 4/2.8_Approval_Flows_Configuration_VI.md` | 3 giờ BA chuyển vào BBA-169 |

**Phụ thuộc phía sau:** BBA-181 → BBA-169 → BBA-182 (nội bộ FRS).

## Scope
**In:** [đề xuất] theo mô tả Plane + tab S6 ở trên.
**Out:** (chốt khi review)
**Câu hỏi mở:**
-
