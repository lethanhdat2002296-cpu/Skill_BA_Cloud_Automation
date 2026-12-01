# doc-review-harness cho Claude Code

## Cài (1 lần / máy)

```bash
unzip doc-review-harness.zip && cd doc-review-harness
python3 install.py          # Windows: python install.py
```

Bộ cài sẽ chép skill vào `~/.claude/skills/doc-review-harness/` và thêm 4 hook vào `~/.claude/settings.json`: SessionStart, Stop, PreCompact, SessionEnd. Settings cũ được backup lại, chạy lại nhiều lần cũng không bị trùng. Gỡ bằng `python3 install.py --uninstall`.

Vì cài ở cấp user nên skill dùng được cho mọi repo, mọi branch, mọi session.

## Khởi tạo harness cho repo tài liệu (1 lần / repo)

Trong Claude Code, đứng ở repo: "khởi tạo harness sprint 4". Hoặc tự chạy:

```bash
python3 ~/.claude/skills/doc-review-harness/scripts/harness.py init --sprint 4
```

Lệnh này tạo branch orphan `harness` trên remote. Máy khác hoặc clone khác sẽ tự gắn vào `.harness/` khi mở session.

## Dùng hằng ngày

- Đặt tên branch tài liệu theo dạng `sprint-04/BBA-73-<slug>` để hook tự biết sprint/task.
- Bắt đầu bằng: "review BBA-73, drive: …, git: …, mô tả: …".
- Khi xong: "chốt". Skill sẽ hỏi trước khi push, rồi in prompt handoff.
- Muốn lưu thủ công: "checkpoint".
- Sang sprint mới: "sang sprint 5".

## Plane (tuỳ chọn)

Thêm vào shell profile (KHÔNG commit vào repo):

```bash
export PLANE_API_KEY=...            # Profile Settings → Personal Access Tokens
export PLANE_WORKSPACE=<workspace-slug>
export PLANE_BASE_URL=https://plane.<công-ty>.com   # bỏ qua nếu dùng plane.so
```

Nếu không có key, skill sẽ xin mày paste nội dung task.

## Codex

Codex đọc `.harness/AGENTS.md`, rồi đi theo STATE → SPRINT → HANDOFF → DECISIONS. Log thô nằm ở `sprints/<sprint>/<TASK>/log/`.

## Cài trong repo Skill_BA_Cloud_Automation (cấp project)

Skill đã nằm sẵn ở `.claude/skills/doc-review-harness/` và 4 hook đã đăng ký trong `.claude/settings.json`
(gọi `$CLAUDE_PROJECT_DIR/.claude/skills/doc-review-harness/scripts/harness.py hook`), nên clone repo / mở session cloud là dùng được — **không cần chạy `install.py`**.
Hook không làm gì cho tới khi repo có branch `harness` (tạo bằng `harness.py init --sprint <n>`).
`install.py` chỉ dùng khi muốn cài cấp user cho mọi repo khác trên máy; nếu cài cả hai, hook sẽ chạy 2 lần — chỉ chọn một.
