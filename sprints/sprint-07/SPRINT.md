# sprint-07

- Mở ngày: 2026-12-23
- Plane cycle: S7 – Enrolment end-to-end + payments II (19/01 → 12/02/2027) · Mốc bàn giao T−14 (cách tính như S6): 05/01/2027
- Nguồn kế hoạch: BBA_BA_Handover_Plan.xlsm, tab S7 (user gửi 23/12). **Chỉ theo dõi tài liệu của BA 3** (user 23/12), bỏ qua tài liệu BA 1 / BA 2 trừ khi là phụ thuộc
- Phạm vi harness: BA 3 (dat.le) — 6 tài liệu / 12 item
- Mục tiêu: bàn giao 6 FRS của BA 3 từ 26/12/2026 đến 04/01/2027

| Task | Tiêu đề | Branch | Trạng thái | Cập nhật |
|---|---|---|---|---|
| BBA-210 | Enrichment classes, child assignment and attendance (210+207+208, BA 3) | claude/blissful-heisenberg-zkkfu5 | Chờ duyệt — v0.3 VI trên git, Drive còn v0.2 | 2026-12-24 |
| BBA-211 | Gallery photo approval and removal (211+212, BA 3) · bàn giao 28/12 | claude/blissful-heisenberg-zkkfu5 | Chờ duyệt — v0.1 VI trên Drive 23/12 | 2026-12-23 |
| BBA-209 | Enrichment billing feed (BA 3) · bàn giao 29/12 | claude/blissful-heisenberg-zkkfu5 | Chờ duyệt — v0.1 VI trên Drive 23/12 | 2026-12-23 |
| BBA-213 | Progress reports and Centre Director review (213+214+215+216, BA 3) · bàn giao 31/12 | claude/blissful-heisenberg-zkkfu5 | Chờ duyệt — v0.1 VI trên Drive 23/12 | 2026-12-23 |
| BBA-235 | Teacher App — Class update posts (BA 3) · bàn giao 03/01 | claude/blissful-heisenberg-zkkfu5 | Chờ duyệt — v0.1 VI trên Drive 23/12 | 2026-12-23 |
| BBA-233 | Parent App — GIRO status and failed deductions (BA 3) · bàn giao 04/01 | claude/blissful-heisenberg-zkkfu5 | Chờ duyệt — v0.1 VI trên Drive 23/12 | 2026-12-23 |

## Chuyển từ sprint-06 (chưa chốt — folder vẫn ở sprint-06/ hoặc sprint-05/)

Cập nhật 23/12 — chi tiết từng tài liệu ở sprints/sprint-06/SPRINT.md mục "Tình trạng tài liệu Sprint 6".

| Task | Tiêu đề | Branch | Trạng thái | Cập nhật |
|---|---|---|---|---|
| BBA-156 | FRS-S6-06 · 2.4.1.01 Calendar views + filters (156+157, BA 3) | claude/inspiring-noether-t4tdm6 | Chờ duyệt — S6-06 theo bản sếp sửa lên Drive 23/12 09:08; Public holiday + Quản lý sự kiện + BBA-167 trên Drive (21–22/12) | 2026-12-23 |
| BBA-180 | FRS-S6-08 · 3.8.4.01 Communication settings (BA 3) | claude/inspiring-noether-t4tdm6 | Chờ duyệt — VI + EN bản mới trên Drive 23/12 08:25 (thời gian tải ảnh, flow rút gọn, ghi nhận vào Contact) | 2026-12-23 |
| BBA-181 | FRS-S6-05 · 4.1.4.01 Authorised pickup – create/approve/revoke (181+169+182, BA 3) | claude/inspiring-noether-t4tdm6 | Chờ duyệt — VI + EN trên Drive (22/12) | 2026-12-23 |
| BBA-67 | FRS-S6-12 · 3.1.1.02 Child record tabs (BA 3) | claude/inspiring-noether-t4tdm6 | Chờ duyệt — v0.2 VI + EN trên Drive (22/12) | 2026-12-23 |
| BBA-145 | Parents App – xem thông tin trẻ & chuyển trẻ |  | Đang review | 2026-12-01 |

## Item S7 của BA 3 trên Plane (23/12)

12 task [BA] (BBA-207 → 216, 233, 235) đều Backlog, chưa gán ai.

- Ngày của item cha trên Plane còn là 04/01 → 15/01/2027, lệch với cycle.
- Liên quan FRS S6 của BA 3: BBA-180 (FRS-S6-08, bản 23/12) KHÔNG có công tắc bật/tắt duyệt ảnh; route duyệt ảnh ở BBA-53, công tắc ở SRS Administration + CD App 8.2 (BBA-237).

## Điểm cần chốt cho FRS của BA 3 (theo cột "Chi tiết yêu cầu", tab S7)
- BBA-208: có làm học bù không — SRS Phase 1 để ngoài phạm vi, WBS thì có.
- BBA-209: tính phí theo buổi đã xếp hay đã tham dự, cách xử lý học bù — SRS tính theo buổi đã xếp, kể cả buổi vắng.
- BBA-213: giới hạn ký tự phần tổng kết — WBS có giới hạn, SRS Learning không giới hạn.
- Phụ thuộc: 211 ← 53, 71 · 235 ← 211 · 209 ← 207/208/210 · 233 ← 91, 224 (BA 1, bàn giao 29/12).
- File có ô ngày bị đảo ngày/tháng (vd. 2027-03-01 = 03/01/2027).

## Tài liệu tham khảo trước khi viết (tra 23/12)
| FRS | SRS | FRS đã có | Chưa có / chưa mở được |
|---|---|---|---|
| 210+207+208 | Learning P5, 7.1–7.3, BR-LRN-033→039 | S6-12 US-002 (BBA-67); CRUD Class, CRUD Năm học–Học kỳ (Drive); Lịch học centre, Public holiday (S6) | BBA-137→141 Withdrawal (long.pham) không mở được Drive |
| 211+212 | Learning 3.1, 4.1, BR-LRN-007→016; CD App 3.5, 8.2; Administration (Photo review) | BBA-53 (Photos), BBA-50, BBA-71, BBA-180 | BBA-137, BBA-143 không mở được; SRS không có thời hạn giữ ảnh; BBA-545 chưa trả lời |
| 209 | Learning P6, 7.4, BR-LRN-040→046; Fees 3.1–3.3, BR-FEE-011 | FRS 210+207+208; BBA-84; Public holiday; BBA-88 | BBA-125/129 (chưa thấy link); BBA-128 Todo; trùng ranh giới BBA-278→283 (S8) |
| 213→216 | Learning P3, 5.1, BR-LRN-017→028; Teacher App 4.4, BR-TCH-037→043; CD App 3.6 | BBA-114, 115, 117, 53; CRUD Năm học–Học kỳ; BBA-538 (đã trả lời) | — |
| 235 | Teacher App P2, 4.2, BR-TCH-029→036; Learning 3.1 | FRS 211+212; BBA-71, 180, 114 | BBA-545 chưa trả lời |
| 233 | Parents App 2.1, 7.1–7.2, BR-PAR-010/011/041→044; Fees 4.1–4.2, BR-FEE-029→036 | BBA-91, BBA-145 | BBA-222/224 (BA 1, 29/12), BBA-234 (BA 1, 02/01) |

BBA-538 (09/12): mọi brand dùng Emerging / Developing / Proficient + cột Remarks; mục chưa chấm vẫn hiện cho phụ huynh; phát hành theo học kỳ (semester).
