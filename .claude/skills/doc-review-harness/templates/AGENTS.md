# AGENTS.md — Harness review tài liệu (Claude Code / Codex đều đọc file này)

Branch `harness` chứa trạng thái làm việc của mọi sprint/task. Nó được gắn vào thư mục `.harness/`
của repo tài liệu (git worktree) và KHÔNG bao giờ merge vào branch tài liệu.

## Thứ tự đọc (tiết kiệm context)
1. `STATE.md` — sprint, task, branch hiện tại
2. `sprints/<sprint>/SPRINT.md` — danh sách task ↔ branch ↔ trạng thái
3. `sprints/<sprint>/<TASK>/HANDOFF.md` — tóm tắt ≤ 60 dòng, ĐỦ để làm tiếp
4. `sprints/<sprint>/<TASK>/DECISIONS.md` — quyết định đã chốt (không được làm trái)
5. `project/conventions.md`, `project/reviewer-notes.md` — chuẩn viết + điều sếp hay bắt lỗi
6. `CONTEXT.md`, `REVIEW.md`, `PLANE.md` — chỉ khi cần chi tiết

KHÔNG đọc toàn bộ `log/`. Cần tra lại chi tiết thì `grep -rn "<từ khoá>" sprints/<sprint>/<TASK>/log/`.

## Khi làm xong một phần việc
- Quyết định mới → append `DECISIONS.md`: `- [YYYY-MM-DD] <quyết định> — lý do: … — nguồn: user|sếp|Plane`
- Kết thúc vòng review / trước khi dừng → viết lại `HANDOFF.md` theo template trong file
- Commit harness: `git -C .harness add -A && git -C .harness commit -m "log(<TASK>): …" && git -C .harness push`

## Cấm
- Ghi API key/token/mật khẩu vào bất kỳ file nào ở đây
- Mở rộng scope ngoài những gì `CONTEXT.md` (Scope In) và `DECISIONS.md` cho phép
