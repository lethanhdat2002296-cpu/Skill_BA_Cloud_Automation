#!/usr/bin/env python3
"""
doc-review-harness — quản lý harness (branch `harness` gắn vào .harness/) cho workflow review tài liệu.

Lệnh:
  harness.py init [--sprint 4]           Tạo branch orphan `harness`, gắn vào .harness/, tạo khung, push
  harness.py mount                       Gắn .harness/ (fetch/pull nếu có remote). Idempotent
  harness.py status                      In bối cảnh ngắn: branch, sprint, task, STATE, HANDOFF
  harness.py sprint 5                    Mở sprint mới, chuyển task chưa chốt sang
  harness.py task BBA-73 [--title ..] [--branch ..] [--sprint N]
                                         Tạo folder task + đặt làm task hiện tại
  harness.py log --transcript F [--session ID]
                                         Xuất transcript Claude Code (.jsonl) ra log/ của task
  harness.py checkpoint [-m MSG]         Commit + push harness
  harness.py plane BBA-73 [--save]       Lấy work item từ Plane API (PLANE_API_KEY, PLANE_WORKSPACE, PLANE_BASE_URL)
  harness.py hook                        Dùng cho Claude Code hooks (đọc JSON từ stdin)

Chỉ dùng thư viện chuẩn Python 3.8+.
"""
import argparse
import datetime as dt
import html
import json
import os
import re
import shutil
import subprocess
import sys
import urllib.request
import urllib.error

HERE = os.path.dirname(os.path.abspath(__file__))
TEMPLATES = os.path.join(os.path.dirname(HERE), "templates")
HARNESS_BRANCH = "harness"
HARNESS_DIR = ".harness"
TASK_RE = re.compile(r"([A-Z][A-Z0-9]+-\d+)")
SPRINT_RE = re.compile(r"sprint[-_ ]?(\d+)", re.I)


# ---------------------------------------------------------------- git helpers
def git(*args, cwd=None, check=False, timeout=30):
    try:
        p = subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True, timeout=timeout)
    except (subprocess.TimeoutExpired, FileNotFoundError) as e:
        if check:
            raise RuntimeError(f"git {' '.join(args)}: {e}")
        return 1, "", str(e)
    if check and p.returncode != 0:
        raise RuntimeError(f"git {' '.join(args)}: {p.stderr.strip()}")
    return p.returncode, p.stdout.strip(), p.stderr.strip()


def repo_root(start=None):
    rc, out, _ = git("rev-parse", "--show-toplevel", cwd=start)
    if rc != 0:
        return None
    root = out
    # nếu đang đứng bên trong .harness (worktree) thì quay về repo chính
    rc, common, _ = git("rev-parse", "--path-format=absolute", "--git-common-dir", cwd=root)
    if rc == 0 and common.endswith(".git"):
        main = os.path.dirname(common)
        if os.path.isdir(main):
            root = main
    return root


def has_remote(root):
    rc, out, _ = git("remote", cwd=root)
    return rc == 0 and "origin" in out.split()


def ref_exists(root, ref):
    return git("show-ref", "--verify", "--quiet", ref, cwd=root)[0] == 0


def current_branch(root):
    rc, out, _ = git("rev-parse", "--abbrev-ref", "HEAD", cwd=root)
    return out if rc == 0 else ""


def ensure_excluded(root):
    rc, common, _ = git("rev-parse", "--path-format=absolute", "--git-common-dir", cwd=root)
    if rc != 0:
        return
    path = os.path.join(common, "info", "exclude")
    os.makedirs(os.path.dirname(path), exist_ok=True)
    existing = open(path, encoding="utf-8").read() if os.path.exists(path) else ""
    if f"{HARNESS_DIR}/" not in existing.split():
        with open(path, "a", encoding="utf-8") as f:
            f.write(("" if existing.endswith("\n") or not existing else "\n") + f"{HARNESS_DIR}/\n")


def hdir(root):
    return os.path.join(root, HARNESS_DIR)


# ---------------------------------------------------------------- mount / init
def mount(root, network=True, quiet=True):
    """Gắn branch harness vào .harness/. Trả về True nếu harness sẵn sàng."""
    hd = hdir(root)
    if os.path.isdir(hd) and os.path.exists(os.path.join(hd, ".git")):
        ensure_excluded(root)
        if network and has_remote(root):
            git("pull", "--rebase", "--autostash", "--quiet", cwd=hd, timeout=20)
        return True

    local = ref_exists(root, f"refs/heads/{HARNESS_BRANCH}")
    if not local and network and has_remote(root):
        rc, out, _ = git("ls-remote", "--heads", "origin", HARNESS_BRANCH, cwd=root, timeout=10)
        if rc == 0 and out:
            git("fetch", "--quiet", "origin", f"{HARNESS_BRANCH}:refs/remotes/origin/{HARNESS_BRANCH}", cwd=root, timeout=30)
            git("branch", "--quiet", "--track", HARNESS_BRANCH, f"origin/{HARNESS_BRANCH}", cwd=root)
            local = ref_exists(root, f"refs/heads/{HARNESS_BRANCH}")
    if not local:
        return False

    git("worktree", "prune", cwd=root)
    rc, _, err = git("worktree", "add", "--quiet", hd, HARNESS_BRANCH, cwd=root)
    if rc != 0:
        if not quiet:
            print(f"[harness] Không gắn được worktree: {err}", file=sys.stderr)
        return False
    ensure_excluded(root)
    if network and has_remote(root):
        git("pull", "--rebase", "--autostash", "--quiet", cwd=hd, timeout=20)
    return True


def render(template_rel, **kw):
    text = open(os.path.join(TEMPLATES, template_rel), encoding="utf-8").read()
    for k, v in kw.items():
        text = text.replace("{{" + k + "}}", str(v))
    return text


def write_if_missing(path, content):
    if os.path.exists(path):
        return False
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w", encoding="utf-8") as f:
        f.write(content)
    return True


def sprint_name(n):
    return f"sprint-{int(n):02d}"


def cmd_init(root, args):
    if mount(root, quiet=False):
        print(f"[harness] Đã có branch `{HARNESS_BRANCH}`, đã gắn vào {HARNESS_DIR}/")
        return 0
    rc, empty_tree, err = git("mktree", cwd=root)  # stdin rỗng -> cây rỗng
    if rc != 0:
        rc, empty_tree, err = git("hash-object", "-t", "tree", "-w", os.devnull, cwd=root)
    rc, sha, err = git("commit-tree", empty_tree, "-m", "chore: harness root", cwd=root)
    if rc != 0:
        print(f"[harness] Lỗi tạo commit gốc: {err}", file=sys.stderr)
        return 1
    git("branch", HARNESS_BRANCH, sha, cwd=root, check=True)
    git("worktree", "add", "--quiet", hdir(root), HARNESS_BRANCH, cwd=root, check=True)
    ensure_excluded(root)

    hd = hdir(root)
    sp = sprint_name(args.sprint)
    today = dt.date.today().isoformat()
    for name in ("AGENTS.md", "CLAUDE.md", "README.md"):
        write_if_missing(os.path.join(hd, name), render(name))
    for name in ("conventions.md", "reviewer-notes.md", "glossary.md"):
        write_if_missing(os.path.join(hd, "project", name), render(f"project/{name}"))
    write_if_missing(os.path.join(hd, "sprints", sp, "SPRINT.md"), render("sprint/SPRINT.md", SPRINT=sp, DATE=today))
    set_state(hd, sprint=sp, task="", branch="")
    checkpoint(root, "chore: bootstrap harness", push_upstream=True)
    print(f"[harness] Đã tạo branch `{HARNESS_BRANCH}` + {HARNESS_DIR}/ với {sp}.")
    return 0


# ---------------------------------------------------------------- state
def read_state(hd):
    path = os.path.join(hd, "STATE.md")
    st = {}
    if os.path.exists(path):
        for line in open(path, encoding="utf-8"):
            m = re.match(r"^(sprint|task|branch|updated):\s*(.*)$", line.strip())
            if m:
                st[m.group(1)] = m.group(2).strip()
    return st


def set_state(hd, **kw):
    path = os.path.join(hd, "STATE.md")
    st = read_state(hd)
    st.update({k: v for k, v in kw.items() if v is not None})
    st["updated"] = dt.datetime.now().strftime("%Y-%m-%d %H:%M")
    notes = ""
    if os.path.exists(path):
        body = open(path, encoding="utf-8").read()
        if "## Ghi chú" in body:
            notes = body[body.index("## Ghi chú"):]
    if not notes:
        notes = "## Ghi chú\n- (việc dở dang chung, không thuộc task nào)\n"
    lines = ["# STATE — con trỏ hiện tại (máy đọc 4 dòng đầu, đừng đổi format)", ""]
    for k in ("sprint", "task", "branch", "updated"):
        lines.append(f"{k}: {st.get(k, '')}")
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines) + "\n\n" + notes)


def resolve_context(root, hd):
    """Ưu tiên suy ra sprint/task từ tên branch đang đứng, sau đó tới STATE.md."""
    br = current_branch(root)
    st = read_state(hd)
    sprint = st.get("sprint") or ""
    task = st.get("task") or ""
    m = SPRINT_RE.search(br)
    if m:
        sprint = sprint_name(m.group(1))
    m = TASK_RE.search(br)
    if m:
        task = m.group(1)
        # tìm task ở sprint nào nếu branch không ghi sprint
        if not SPRINT_RE.search(br):
            found = find_task_dir(hd, task)
            if found:
                sprint = os.path.basename(os.path.dirname(found))
    return br, sprint, task


def find_task_dir(hd, task):
    base = os.path.join(hd, "sprints")
    if not os.path.isdir(base):
        return None
    for sp in sorted(os.listdir(base), reverse=True):
        p = os.path.join(base, sp, task)
        if os.path.isdir(p):
            return p
    return None


def task_dir(hd, sprint, task):
    return find_task_dir(hd, task) or os.path.join(hd, "sprints", sprint, task)


# ---------------------------------------------------------------- sprint / task
def cmd_sprint(root, args):
    hd = need_harness(root)
    sp = sprint_name(args.number)
    prev = read_state(hd).get("sprint", "")
    today = dt.date.today().isoformat()
    path = os.path.join(hd, "sprints", sp, "SPRINT.md")
    created = write_if_missing(path, render("sprint/SPRINT.md", SPRINT=sp, DATE=today))
    if created and prev and prev != sp:
        prev_path = os.path.join(hd, "sprints", prev, "SPRINT.md")
        carry = []
        if os.path.exists(prev_path):
            for line in open(prev_path, encoding="utf-8"):
                if line.startswith("|") and TASK_RE.search(line) and "Chốt" not in line:
                    carry.append(line.rstrip("\n"))
        if carry:
            with open(path, "a", encoding="utf-8") as f:
                f.write(f"\n## Chuyển từ {prev} (chưa chốt — folder vẫn ở {prev}/)\n\n")
                f.write("| Task | Tiêu đề | Branch | Trạng thái | Cập nhật |\n|---|---|---|---|---|\n")
                f.write("\n".join(carry) + "\n")
    set_state(hd, sprint=sp, task="")
    checkpoint(root, f"chore: open {sp}")
    print(f"[harness] Sprint hiện tại: {sp}" + ("" if created else " (đã tồn tại)"))
    return 0


def upsert_sprint_row(hd, sprint, task, title, branch, status):
    path = os.path.join(hd, "sprints", sprint, "SPRINT.md")
    if not os.path.exists(path):
        write_if_missing(path, render("sprint/SPRINT.md", SPRINT=sprint, DATE=dt.date.today().isoformat()))
    lines = open(path, encoding="utf-8").read().split("\n")
    today = dt.date.today().isoformat()
    row = f"| {task} | {title} | {branch} | {status} | {today} |"
    for i, line in enumerate(lines):
        if line.startswith(f"| {task} |"):
            old = [c.strip() for c in line.strip("|").split("|")]
            title = title or (old[1] if len(old) > 1 else "")
            branch = branch or (old[2] if len(old) > 2 else "")
            status = status or (old[3] if len(old) > 3 else "")
            lines[i] = f"| {task} | {title} | {branch} | {status} | {today} |"
            break
    else:
        # chèn sau header bảng Task đầu tiên
        for i, line in enumerate(lines):
            if line.startswith("|---"):
                lines.insert(i + 1, row)
                break
        else:
            lines += ["", "| Task | Tiêu đề | Branch | Trạng thái | Cập nhật |", "|---|---|---|---|---|", row]
    with open(path, "w", encoding="utf-8") as f:
        f.write("\n".join(lines))


def cmd_task(root, args):
    hd = need_harness(root)
    br, sprint, _ = resolve_context(root, hd)
    if args.sprint:
        sprint = sprint_name(args.sprint)
    if not sprint:
        print("[harness] Chưa có sprint. Chạy: harness.py sprint <số>", file=sys.stderr)
        return 1
    task = args.task.upper()
    td = find_task_dir(hd, task) or os.path.join(hd, "sprints", sprint, task)
    sprint = os.path.basename(os.path.dirname(td))
    branch = args.branch or (br if task in br else "")
    kw = dict(TASK=task, TITLE=args.title or "", SPRINT=sprint, BRANCH=branch, DATE=dt.date.today().isoformat())
    created = False
    for name in ("CONTEXT.md", "REVIEW.md", "DECISIONS.md", "HANDOFF.md", "FINAL.md"):
        created |= write_if_missing(os.path.join(td, name), render(f"task/{name}", **kw))
    write_if_missing(os.path.join(td, "log", ".gitkeep"), "")
    upsert_sprint_row(hd, sprint, task, args.title or "", branch, args.status or ("Đang review" if created else ""))
    set_state(hd, sprint=sprint, task=task, branch=branch or None)
    checkpoint(root, f"chore({task}): {'open' if created else 'select'} task")
    print(f"[harness] Task hiện tại: {task} ({sprint}) -> {os.path.relpath(td, root)}" + ("" if created else " (đã có)"))
    return 0


def need_harness(root):
    if not mount(root, quiet=False):
        print("[harness] Repo chưa có harness. Chạy: harness.py init --sprint <số>", file=sys.stderr)
        sys.exit(2)
    return hdir(root)


# ---------------------------------------------------------------- status
def head(path, n):
    if not os.path.exists(path):
        return ""
    lines = open(path, encoding="utf-8").read().strip().split("\n")
    out = "\n".join(lines[:n])
    if len(lines) > n:
        out += f"\n… (còn {len(lines) - n} dòng — đọc file nếu cần)"
    return out


def status_text(root, hd):
    br, sprint, task = resolve_context(root, hd)
    rel = lambda p: os.path.relpath(p, root)
    parts = [
        "## doc-review-harness",
        f"Repo: {root}",
        f"Branch đang đứng: {br}  |  Sprint: {sprint or '(chưa đặt)'}  |  Task: {task or '(chưa chọn)'}",
        f"Harness: {HARNESS_DIR}/ (branch `{HARNESS_BRANCH}`). Log hội thoại tự xuất khi compact/kết thúc session.",
        "Quy tắc: chỉ đọc STATE → SPRINT → HANDOFF → DECISIONS; KHÔNG đọc cả log/, chỉ grep khi cần.",
    ]
    st = os.path.join(hd, "STATE.md")
    if os.path.exists(st):
        parts += ["", "### STATE.md", head(st, 25)]
    if task:
        td = find_task_dir(hd, task)
        if td:
            parts += ["", f"### {rel(os.path.join(td, 'HANDOFF.md'))}", head(os.path.join(td, "HANDOFF.md"), 70)]
            dec = os.path.join(td, "DECISIONS.md")
            parts += ["", f"(Quyết định đã chốt: {rel(dec)})"]
        else:
            parts += ["", f"Task {task} chưa có folder trong harness. Tạo bằng: harness.py task {task} --title \"...\""]
    elif sprint:
        parts += ["", f"### sprints/{sprint}/SPRINT.md", head(os.path.join(hd, "sprints", sprint, "SPRINT.md"), 40)]
    return "\n".join(parts)


def cmd_status(root, args):
    hd = need_harness(root)
    print(status_text(root, hd))
    return 0


# ---------------------------------------------------------------- transcript export
SECRET_PATTERNS = [
    re.compile(r"(?i)(x-api-key|api[_-]?key|token|secret|password|passwd|authorization)(\s*[:=]\s*|\s+)(bearer\s+)?([\"']?)[^\s\"']{8,}"),
    re.compile(r"\b(sk-[A-Za-z0-9_\-]{16,}|plane_api_[A-Za-z0-9]{16,}|ghp_[A-Za-z0-9]{20,}|xox[baprs]-[A-Za-z0-9\-]{10,})\b"),
]


def redact(text):
    for env in ("PLANE_API_KEY", "GITHUB_TOKEN", "GH_TOKEN", "ANTHROPIC_API_KEY"):
        v = os.environ.get(env)
        if v and len(v) >= 8:
            text = text.replace(v, "[REDACTED]")
    text = SECRET_PATTERNS[0].sub(lambda m: f"{m.group(1)}{m.group(2)}{m.group(3) or ''}[REDACTED]", text)
    text = SECRET_PATTERNS[1].sub("[REDACTED]", text)
    return text


def _short(s, n):
    s = " ".join(str(s).split())
    return s if len(s) <= n else s[: n - 1] + "…"


def export_transcript(jsonl_path):
    """Trả về (markdown, ngày bắt đầu, số lượt)."""
    out, first_ts, turns = [], None, 0
    with open(jsonl_path, encoding="utf-8", errors="replace") as f:
        for line in f:
            try:
                e = json.loads(line)
            except ValueError:
                continue
            if e.get("isSidechain") or e.get("isMeta"):
                continue
            typ = e.get("type")
            if typ not in ("user", "assistant"):
                continue
            ts = e.get("timestamp", "")
            first_ts = first_ts or ts
            msg = e.get("message") or {}
            content = msg.get("content")
            hhmm = ts[11:16] if len(ts) >= 16 else ""
            if typ == "user":
                if isinstance(content, str):
                    text = content
                elif isinstance(content, list):
                    text = "\n".join(b.get("text", "") for b in content if isinstance(b, dict) and b.get("type") == "text")
                else:
                    text = ""
                text = text.strip()
                if not text or text.startswith("<command-") or text.startswith("<local-command") or "<system-reminder>" in text[:40]:
                    continue
                turns += 1
                out.append(f"\n### T{turns} — {hhmm}\n**User:**\n{text}\n")
            else:
                if not isinstance(content, list):
                    continue
                chunks = []
                for b in content:
                    if not isinstance(b, dict):
                        continue
                    if b.get("type") == "text" and b.get("text", "").strip():
                        chunks.append(b["text"].strip())
                    elif b.get("type") == "tool_use":
                        inp = b.get("input") or {}
                        hint = inp.get("command") or inp.get("file_path") or inp.get("path") or inp.get("url") or inp.get("query") or ""
                        chunks.append(f"> 🔧 {b.get('name')}: {_short(hint, 160)}")
                if chunks:
                    out.append("**Claude:**\n" + "\n".join(chunks) + "\n")
    date = (first_ts or dt.datetime.now().isoformat())[:10]
    return redact("".join(out)), date, turns


def cmd_log(root, args, session_id=None):
    hd = need_harness(root)
    if not args.transcript or not os.path.exists(args.transcript):
        print("[harness] Không thấy file transcript", file=sys.stderr)
        return 1
    br, sprint, task = resolve_context(root, hd)
    body, date, turns = export_transcript(args.transcript)
    if turns == 0:
        return 0
    sid = (args.session or session_id or os.path.splitext(os.path.basename(args.transcript))[0])[:8]
    if task:
        logdir = os.path.join(task_dir(hd, sprint or "sprint-00", task), "log")
    else:
        logdir = os.path.join(hd, "sprints", sprint or "_no-sprint", "_chung", "log")
    os.makedirs(logdir, exist_ok=True)
    path = os.path.join(logdir, f"{date}_{sid}.md")
    header = (
        f"# Log session {sid}\n\n"
        f"- Ngày: {date} · Branch: {br} · Sprint: {sprint} · Task: {task or '-'}\n"
        f"- Số lượt user: {turns} · Xuất lúc: {dt.datetime.now().strftime('%Y-%m-%d %H:%M')}\n"
        f"- Nguồn: transcript Claude Code (tự xuất, đã che secret). Tóm tắt nằm ở HANDOFF.md cùng task.\n"
    )
    with open(path, "w", encoding="utf-8") as f:
        f.write(header + body)
    print(f"[harness] Log: {os.path.relpath(path, root)} ({turns} lượt)")
    return 0


# ---------------------------------------------------------------- checkpoint
def checkpoint(root, msg, push_upstream=False):
    hd = hdir(root)
    if not os.path.isdir(hd):
        return False
    git("add", "-A", cwd=hd)
    rc, out, _ = git("status", "--porcelain", cwd=hd)
    if out:
        git("-c", "user.name=" + (git("config", "user.name", cwd=root)[1] or "harness"),
            "-c", "user.email=" + (git("config", "user.email", cwd=root)[1] or "harness@local"),
            "commit", "--quiet", "-m", msg, cwd=hd)
    if has_remote(root):
        if push_upstream or not git("rev-parse", "--abbrev-ref", "@{u}", cwd=hd)[0] == 0:
            rc, _, err = git("push", "--quiet", "-u", "origin", HARNESS_BRANCH, cwd=hd, timeout=60)
        else:
            git("pull", "--rebase", "--autostash", "--quiet", cwd=hd, timeout=30)
            rc, _, err = git("push", "--quiet", cwd=hd, timeout=60)
        if rc != 0:
            print(f"[harness] Push harness lỗi (đã commit local): {err}", file=sys.stderr)
            return False
    return True


def cmd_checkpoint(root, args):
    need_harness(root)
    ok = checkpoint(root, args.message or "log: checkpoint")
    print("[harness] Checkpoint xong" + ("" if ok else " (chưa push được)"))
    return 0


# ---------------------------------------------------------------- plane
def plane_get(url, key):
    req = urllib.request.Request(url, headers={"X-API-Key": key, "Accept": "application/json"})
    with urllib.request.urlopen(req, timeout=30) as r:
        return json.loads(r.read().decode("utf-8"))


def strip_html(s):
    s = re.sub(r"<(br|/p|/li|/h\d)[^>]*>", "\n", s or "", flags=re.I)
    s = re.sub(r"<li[^>]*>", "- ", s, flags=re.I)
    s = re.sub(r"<[^>]+>", "", s)
    return re.sub(r"\n{3,}", "\n\n", html.unescape(s)).strip()


def cmd_plane(root, args):
    key = os.environ.get("PLANE_API_KEY")
    ws = os.environ.get("PLANE_WORKSPACE")
    base = os.environ.get("PLANE_BASE_URL", "https://api.plane.so").rstrip("/")
    if not key or not ws:
        print("[harness] Thiếu PLANE_API_KEY hoặc PLANE_WORKSPACE (và PLANE_BASE_URL nếu self-host).", file=sys.stderr)
        return 2
    ident = args.task.upper()
    try:
        item = plane_get(f"{base}/api/v1/workspaces/{ws}/work-items/{ident}/", key)
    except urllib.error.HTTPError as e:
        print(f"[harness] Plane trả {e.code} cho {ident}", file=sys.stderr)
        return 1
    except Exception as e:
        print(f"[harness] Không gọi được Plane: {e}", file=sys.stderr)
        return 1
    proj, wid = item.get("project"), item.get("id")
    comments = []
    try:
        c = plane_get(f"{base}/api/v1/workspaces/{ws}/projects/{proj}/work-items/{wid}/comments/", key)
        comments = c.get("results", c) if isinstance(c, dict) else c
    except Exception:
        pass
    lines = [
        f"# {ident} — {item.get('name', '')}",
        "",
        f"- State: {item.get('state')} · Priority: {item.get('priority')} · Start: {item.get('start_date')} · Due: {item.get('target_date')}",
        f"- Lấy lúc: {dt.datetime.now().strftime('%Y-%m-%d %H:%M')}",
        "",
        "## Mô tả",
        item.get("description_stripped") or strip_html(item.get("description_html", "")) or "(trống)",
    ]
    if comments:
        lines += ["", "## Comments"]
        for c in comments:
            lines.append(f"- [{(c.get('created_at') or '')[:10]}] {strip_html(c.get('comment_html', '')) or c.get('comment_stripped', '')}")
    text = redact("\n".join(lines))
    print(text)
    if args.save:
        hd = need_harness(root)
        _, sprint, _ = resolve_context(root, hd)
        td = task_dir(hd, sprint or "sprint-00", ident)
        os.makedirs(td, exist_ok=True)
        with open(os.path.join(td, "PLANE.md"), "w", encoding="utf-8") as f:
            f.write(text + "\n")
        print(f"\n[harness] Đã lưu {os.path.relpath(os.path.join(td, 'PLANE.md'), root)}", file=sys.stderr)
    return 0


# ---------------------------------------------------------------- hook
def cmd_hook(_root, _args):
    """Claude Code hook. Không bao giờ làm hỏng session: luôn exit 0."""
    try:
        data = json.load(sys.stdin)
    except Exception:
        data = {}
    try:
        event = data.get("hook_event_name", "")
        cwd = data.get("cwd") or os.getcwd()
        root = repo_root(cwd)
        if not root:
            return 0
        if event == "SessionStart":
            if mount(root, network=True):
                print(status_text(root, hdir(root)))
        elif event in ("PreCompact", "SessionEnd", "Stop"):
            if not mount(root, network=False):
                return 0
            tp = data.get("transcript_path")
            if tp and os.path.exists(tp):
                ns = argparse.Namespace(transcript=tp, session=data.get("session_id"))
                with open(os.devnull, "w") as dn:
                    old, sys.stdout = sys.stdout, dn
                    try:
                        cmd_log(root, ns)
                    finally:
                        sys.stdout = old
            if event != "Stop":
                checkpoint(root, f"log: auto {event} {str(data.get('session_id', ''))[:8]}")
    except Exception as e:  # noqa
        print(f"[harness] hook lỗi: {e}", file=sys.stderr)
    return 0


# ---------------------------------------------------------------- main
def main():
    ap = argparse.ArgumentParser(description="doc-review-harness")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("init"); p.add_argument("--sprint", type=int, default=1)
    sub.add_parser("mount")
    sub.add_parser("status")
    p = sub.add_parser("sprint"); p.add_argument("number", type=int)
    p = sub.add_parser("task"); p.add_argument("task"); p.add_argument("--title", default="")
    p.add_argument("--branch", default=""); p.add_argument("--sprint", type=int); p.add_argument("--status", default="")
    p = sub.add_parser("log"); p.add_argument("--transcript", required=True); p.add_argument("--session")
    p = sub.add_parser("checkpoint"); p.add_argument("-m", "--message")
    p = sub.add_parser("plane"); p.add_argument("task"); p.add_argument("--save", action="store_true")
    sub.add_parser("hook")
    args = ap.parse_args()

    if args.cmd == "hook":
        return cmd_hook(None, args)
    root = repo_root(os.getcwd())
    if not root:
        print("[harness] Không phải git repo.", file=sys.stderr)
        return 2
    if args.cmd == "mount":
        ok = mount(root, quiet=False)
        print(f"[harness] {'Đã gắn ' + HARNESS_DIR + '/' if ok else 'Repo chưa có harness — chạy init'}")
        return 0 if ok else 2
    return {
        "init": cmd_init, "status": cmd_status, "sprint": cmd_sprint, "task": cmd_task,
        "log": cmd_log, "checkpoint": cmd_checkpoint, "plane": cmd_plane,
    }[args.cmd](root, args)


if __name__ == "__main__":
    sys.exit(main())
