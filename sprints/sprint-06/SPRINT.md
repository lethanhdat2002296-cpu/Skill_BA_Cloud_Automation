# sprint-06

- Mở ngày: 2026-12-11
- Plane cycle: S6 – Visits, payments I, balance ledger (05/01 → 18/01/2027) · Mốc bàn giao T−14: 22/12/2026
- Nguồn kế hoạch: BBA_S3_S10_Review_and_FRS_Handover_Plan (tab S6, kịch bản 12 giờ/ngày/người)
- Phạm vi harness: BA 3 (dat.le) — 5 FRS / 9 task BA / 42 giờ BA · bàn giao cuối 24/12
- Mục tiêu: bàn giao 5 FRS của BA 3; rà soát item cũ liên quan trước ngày BA bắt đầu từng FRS

| Task | Tiêu đề | Branch | Trạng thái | Cập nhật |
|---|---|---|---|---|
| BBA-187 | FRS-S6-15 · 5.4.1.01 Finance report engine (BA 3) |  | Bỏ — không dùng, không thuộc BA 3 (user 16/12) | 2026-12-16 |
| BBA-156 | FRS-S6-06 · 2.4.1.01 Calendar views + filters (156+157, BA 3) |  | Chờ review | 2026-12-11 |
| BBA-180 | FRS-S6-08 · 3.8.4.01 Communication settings (BA 3) |  | Chờ review | 2026-12-11 |
| BBA-181 | FRS-S6-05 · 4.1.4.01 Authorised pickup – create/approve/revoke (181+169+182, BA 3) |  | Chờ review | 2026-12-11 |
| BBA-67 | FRS-S6-12 · 3.1.1.02 Child record tabs (BA 3) |  | Chờ review | 2026-12-11 |

## Chuyển từ sprint-05 (chưa chốt — folder vẫn ở sprint-05/)

| Task | Tiêu đề | Branch | Trạng thái | Cập nhật |
|---|---|---|---|---|
| BBA-145 | Parents App – xem thông tin trẻ & chuyển trẻ |  | Đang review | 2026-12-01 |

## Lịch BA 3 (xlsx)
| Ngày | Giờ | FRS |
|---|---|---|
| 18/12 | 12 | FRS-S6-15 BBA-187 (bàn giao 18/12) |
| 19/12 | 12 | FRS-S6-06 BBA-156/157 (4) · FRS-S6-08 BBA-180 (6) · FRS-S6-05 bắt đầu (2) |
| 20/12 | 12 | FRS-S6-05 BBA-181/169/182 (6) · FRS-S6-12 BBA-67 bắt đầu (6) |
| 21/12 | 6 | FRS-S6-12 BBA-67 |
Bàn giao: 187 → 18/12 · 156 → 20/12 · 180, 181 → 22/12 · 67 → 24/12 (trễ 2 ngày, chờ UI/UX).

## Kế hoạch rà soát item cũ (trước ngày BA bắt đầu, ngoài 42 giờ)
| Hạn | Cho FRS | Item cũ | Tình trạng cần lưu ý |
|---|---|---|---|
| 17/12 | BBA-187 | BBA-84, BBA-83 (repo Sprint 4) + tên cột 13 báo cáo S7–S10 | BBA-1165 confirm BBA-83 còn In Review |
| 18/12 | BBA-156/157 | BBA-63, BBA-64, BBA-65 (Drive) | Đã Done; thống nhất với BA 1 (BBA-159) |
| 18/12 | BBA-180 | BBA-53 (photo approval) | BBA-557 In Progress, BBA-1102 Todo |
| 18/12 | BBA-181/169/182 | BBA-150, BBA-73, BBA-145, BBA-53 | BBA-737 (BBA-150) còn In Progress |
| 19/12 | BBA-67 | BBA-66 + nháp BBA-67 Sprint 4; đối chiếu BBA-178 (BA 1) | Nháp đã có 614 dòng |

## Lệch Plane ↔ kế hoạch (11/12)
- 9 task BA của BA 3: Backlog, chỉ BBA-593 gán dat.le; chưa có start/due.
- BBA-557 ([BA] BBA-53) nằm trong cycle S6, In Progress, gán dat.le — không có trong tab S6.
- Task S5 của dat.le chưa xong: BBA-737 (150), 739 (151), 735 (149), 733 (148, harness đã Chốt), 671 (116) In Progress; 667/669/673 In Review.
- BBA-67: ngày Plane 23/11–04/12 (cũ từ S4).

## Tài liệu Sprint 6 (11/12)
- Đích: thư mục Drive "Sprint 6" do user tạo (link trong chat; đang trống, có quyền thêm file).
- Khung: theo FRS S5 `[FRS] BBA-80_BBA-81_BBA-82_…_v0.1` — một FRS gộp nhiều item, mỗi US ghi item sở hữu.
- Tên file: `[FRS] BBA-187-5.4.1.01_Finance_Report_Engine_v0.1` · `[FRS] BBA-156_BBA-157_Visit_Calendar_Views_and_Filters_v0.1` · `[FRS] BBA-180-3.8.4.01_Communication_Settings_v0.1` · `[FRS] BBA-181_BBA-169_BBA-182_Authorised_Pickup_Request_Approval_and_Revoke_v0.1` · `[FRS] BBA-67-3.1.1.02_Child_Record_Tabs_v0.1`.
- Nghiên cứu từng task: `<TASK>/RESEARCH.md` (Plane + BBA input, tab S6, SRS, FRS S4/S5, Let Quill, OQ).
- BBA input S6 chưa trả lời: BBA-544 (pickup), BBA-545 (photo sharing), BBA-546 (void — BA 1/2).
