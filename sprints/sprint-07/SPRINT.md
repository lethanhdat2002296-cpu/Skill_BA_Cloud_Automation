# sprint-07

- Mở ngày: 2026-12-23
- Plane cycle: S7 – Enrolment end-to-end + payments II (19/01 → 12/02/2027) · Mốc bàn giao T−14 (cách tính như S6): 05/01/2027
- Nguồn kế hoạch: BBA_BA_Handover_Plan.xlsm, tab S7 (user gửi 23/12) — 20 tài liệu / 51 item; BA 1: 8 · BA 2: 5 · BA 3: 6 · chưa gán: 1 (BBA-245)
- Phạm vi harness: BA 3 (dat.le) — 6 tài liệu / 12 item
- Mục tiêu: bàn giao 6 FRS của BA 3 từ 26/12/2026 đến 04/01/2027

| Task | Tiêu đề | Branch | Trạng thái | Cập nhật |
|---|---|---|---|---|
| BBA-210 | Enrichment courses, child assignment and attendance (210+207+208, BA 3) · bàn giao 26/12 |  | Chưa bắt đầu | 2026-12-23 |
| BBA-211 | Gallery photo approval and removal (211+212, BA 3) · bàn giao 28/12 |  | Chưa bắt đầu | 2026-12-23 |
| BBA-209 | Enrichment billing feed (BA 3) · bàn giao 29/12 |  | Chưa bắt đầu | 2026-12-23 |
| BBA-213 | Progress reports and Centre Director review (213+214+215+216, BA 3) · bàn giao 31/12 |  | Chưa bắt đầu | 2026-12-23 |
| BBA-235 | Teacher App — Class update posts (BA 3) · bàn giao 03/01 |  | Chưa bắt đầu | 2026-12-23 |
| BBA-233 | Parent App — GIRO status and failed deductions (BA 3) · bàn giao 04/01 |  | Chưa bắt đầu | 2026-12-23 |

## Chuyển từ sprint-06 (chưa chốt — folder vẫn ở sprint-06/ hoặc sprint-05/)

Cập nhật 23/12 — chi tiết từng tài liệu ở sprints/sprint-06/SPRINT.md mục "Tình trạng tài liệu Sprint 6".

| Task | Tiêu đề | Branch | Trạng thái | Cập nhật |
|---|---|---|---|---|
| BBA-156 | FRS-S6-06 · 2.4.1.01 Calendar views + filters (156+157, BA 3) | claude/inspiring-noether-t4tdm6 | Chờ duyệt — S6-06 xem/lọc lịch + Public holiday + Quản lý sự kiện + BBA-167 trên Drive (22/12) | 2026-12-23 |
| BBA-180 | FRS-S6-08 · 3.8.4.01 Communication settings (BA 3) | claude/inspiring-noether-t4tdm6 | Chờ duyệt — VI + EN bản mới trên Drive 23/12 08:16 (thời gian tải ảnh, flow rút gọn, ghi nhận vào Contact) | 2026-12-23 |
| BBA-181 | FRS-S6-05 · 4.1.4.01 Authorised pickup – create/approve/revoke (181+169+182, BA 3) | claude/inspiring-noether-t4tdm6 | Chờ duyệt — VI + EN trên Drive (22/12) | 2026-12-23 |
| BBA-67 | FRS-S6-12 · 3.1.1.02 Child record tabs (BA 3) | claude/inspiring-noether-t4tdm6 | Chờ duyệt — v0.2 VI + EN trên Drive (22/12) | 2026-12-23 |
| BBA-145 | Parents App – xem thông tin trẻ & chuyển trẻ |  | Đang review | 2026-12-01 |

## Phạm vi S7 trên Plane (23/12) — 52 task [BA], chưa task nào gán dat.le

| Nhóm | WBS | Item | Số task BA |
|---|---|---|---|
| Hoãn / huỷ sau ghi danh | 3.7.2.04 | BBA-144 (long.pham, Todo) | 1 |
| Chuyển đổi & waitlist | 2.5.1 | BBA-195 → 197 | 3 |
| Registration & Enrolment | 2.5.2 | BBA-198 → 203 | 6 |
| Đăng ký online & onboarding | 2.5.3 | BBA-204 → 206 | 3 |
| Enrichment | 3.3.1 | BBA-207 → 210 | 4 |
| Duyệt ảnh & gallery | 3.4.1 | BBA-211, 212 | 2 |
| Progress report | 3.4.2 | BBA-213 → 216 | 4 |
| GIRO/CDA collection | 3.6.3 | BBA-217 → 224 | 8 |
| Subsidy & GSII | 3.6.5 | BBA-225 → 232 | 8 |
| Parents App – thanh toán | 4.1.6 | BBA-233, 234, 335 | 3 |
| Teacher App – class update | 4.2.1.05 | BBA-235 | 1 |
| Báo cáo tài chính Taidii | 5.4.1 | BBA-238 → 246 | 9 |

- BBA input cần trước sprint (theo mô tả cycle): file mẫu báo cáo Taidii cho nhóm 5.4.1.
- Ngày của item cha trên Plane còn là 04/01 → 15/01/2027, lệch với cycle.
- Liên quan FRS S6 của BA 3: BBA-180 (FRS-S6-08) là đầu vào cho BBA-211 (nguồn: CONTEXT BBA-180).

## Điểm cần chốt cho FRS của BA 3 (theo cột "Chi tiết yêu cầu", tab S7)
- BBA-208: có làm học bù không — SRS Phase 1 để ngoài phạm vi, WBS thì có.
- BBA-209: tính phí theo buổi đã xếp hay đã tham dự, cách xử lý học bù — SRS tính theo buổi đã xếp, kể cả buổi vắng.
- BBA-213: giới hạn ký tự phần tổng kết — WBS có giới hạn, SRS Learning không giới hạn.
- Phụ thuộc: 211 ← 180 (S6) · 235 ← 211 · 209 ← 207/208/210 · 233 ← 91, 224 (BA 1, bàn giao 29/12).
- File có ô ngày bị đảo ngày/tháng (vd. 2027-03-01 = 03/01/2027).
