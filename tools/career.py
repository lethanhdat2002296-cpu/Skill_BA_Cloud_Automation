#!/usr/bin/env python3
"""career.py: sổ thành tích để cập nhật CV (skill cv-log).

Dữ liệu nằm trên branch `harness` (gắn ở .harness/career/). Lý do: branch này dùng
chung cho mọi phiên và mọi branch tài liệu, và hook của doc-review-harness tự đẩy lên.

    python tools/career.py add --date 2026-12 --theme mo-hinh-hoa --score 5 \
        --title "..." --what "..." --metrics "..." --skills "BPMN 2.0,UML" \
        --task BBA-53 --evidence "projects/bba/..." --vi "..." --en "..."
    python tools/career.py list [--theme X] [--min-score 4]
    python tools/career.py harvest      # gợi ý việc đã làm mà chưa ghi
    python tools/career.py render       # sinh lại ACHIEVEMENTS.md + CV.md

Mỗi lệnh in một dòng tổng kết. Lệnh add/render tự commit và push branch harness
(thêm --no-push để chỉ ghi file).
"""
import argparse
import datetime as dt
import glob
import importlib.util
import json
import os
import re
import subprocess
import sys
from collections import Counter, OrderedDict

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
HARNESS_PY = os.path.join(ROOT, ".claude", "skills", "doc-review-harness", "scripts", "harness.py")

THEMES = OrderedDict([
    ("tai-lieu",     ("Đặc tả yêu cầu", "Requirements specification")),
    ("mo-hinh-hoa",  ("Mô hình hoá quy trình", "Process modelling")),
    ("tu-dong-hoa",  ("Tự động hoá công việc BA", "BA automation & tooling")),
    ("chat-luong",   ("Review & kiểm soát chất lượng", "Review & quality control")),
    ("phan-tich",    ("Phân tích & làm rõ nghiệp vụ", "Business analysis & discovery")),
    ("phoi-hop",     ("Phối hợp & quy trình làm việc", "Collaboration & delivery process")),
])

# Repo public: chặn dữ liệu cá nhân, secret, link tài liệu nội bộ.
BLOCK = [
    (re.compile(r"[\w.+-]+@[\w-]+\.[\w.-]+"), "email"),
    (re.compile(r"(?<![\d-])(\+84|\+65|\+60|0)\d{2,3}[ .]?\d{3}[ .]?\d{3,4}(?![\d-])"), "số điện thoại"),
    (re.compile(r"https?://(docs|drive)\.google\.com\S*"), "link Google Docs/Drive"),
    (re.compile(r"(?i)\b(api[_-]?key|token|password|secret)\b\s*[:=]"), "secret"),
    (re.compile(r"\b(sk-[A-Za-z0-9_\-]{16,}|plane_api_[A-Za-z0-9]{16,}|ghp_[A-Za-z0-9]{20,})\b"), "secret"),
    (re.compile(r"(?i)\b(lương|salary)\b"), "lương"),
]


# ---------------------------------------------------------------- harness
def _harness():
    spec = importlib.util.spec_from_file_location("harness", HARNESS_PY)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod


def career_dir(network=True):
    h = _harness()
    if not h.mount(ROOT, network=network):
        sys.exit("career: chưa gắn được branch harness (.harness/). Chạy: python "
                 ".claude/skills/doc-review-harness/scripts/harness.py init")
    d = os.path.join(h.hdir(ROOT), "career")
    os.makedirs(d, exist_ok=True)
    return h, d


def load(d):
    p = os.path.join(d, "achievements.jsonl")
    out = []
    if os.path.exists(p):
        with open(p, encoding="utf-8") as f:
            for line in f:
                line = line.strip()
                if line:
                    out.append(json.loads(line))
    return out


def save(d, items):
    items.sort(key=lambda e: (e["date"], e["id"]))
    with open(os.path.join(d, "achievements.jsonl"), "w", encoding="utf-8") as f:
        for e in items:
            f.write(json.dumps(e, ensure_ascii=False) + "\n")


# ---------------------------------------------------------------- helpers
def slug(s):
    import unicodedata
    s = unicodedata.normalize("NFD", s.replace("đ", "d").replace("Đ", "D"))
    s = "".join(c for c in s if unicodedata.category(c) != "Mn").lower()
    return re.sub(r"[^a-z0-9]+", "-", s).strip("-")[:50]


def split_list(s):
    return [x.strip() for x in (s or "").split(",") if x.strip()]


def check_text(e):
    bad = []
    for k, v in e.items():
        for text in (v if isinstance(v, list) else [v]):
            if not isinstance(text, str):
                continue
            for rx, label in BLOCK:
                if rx.search(text):
                    bad.append(f"{k}: {label}")
    return sorted(set(bad))


def month_label(d):
    return d[:7]


# ---------------------------------------------------------------- render
def render(d, items):
    today = dt.date.today().isoformat()
    by_month = OrderedDict()
    for e in sorted(items, key=lambda e: e["date"], reverse=True):
        by_month.setdefault(month_label(e["date"]), []).append(e)

    L = ["# Sổ thành tích (sinh tự động bởi `tools/career.py render`, không sửa tay)", "",
         f"Cập nhật: {today} · {len(items)} mục. Nguồn: `career/achievements.jsonl`.", ""]
    for m, es in by_month.items():
        L += [f"## {m}", ""]
        for e in es:
            th = THEMES.get(e["theme"], (e["theme"],))[0]
            L.append(f"### {e['title']}  ({'★' * e['score']})")
            L.append("")
            L.append(f"- **Ngày:** {e['date']} · **Nhóm:** {th} · **Dự án:** {e.get('project') or '—'}"
                     + (f" · **Task:** {', '.join(e['tasks'])}" if e.get("tasks") else ""))
            L.append(f"- **Đã làm:** {e['what']}")
            if e.get("metrics"):
                L.append(f"- **Con số:** {e['metrics']}")
            if e.get("skills"):
                L.append(f"- **Kỹ năng / công cụ:** {', '.join(e['skills'])}")
            if e.get("evidence"):
                L.append(f"- **Bằng chứng:** " + ", ".join(f"`{x}`" for x in e["evidence"]))
            L.append(f"- **CV (VI):** {e['cv_vi']}")
            L.append(f"- **CV (EN):** {e['cv_en']}")
            L.append("")
    with open(os.path.join(d, "ACHIEVEMENTS.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(L).rstrip() + "\n")

    # CV.md: hay nhất = mỗi nhóm lấy mục điểm cao nhất, rồi bù theo điểm, tối đa 8 dòng.
    ranked = sorted(items, key=lambda e: e["date"], reverse=True)
    ranked.sort(key=lambda e: -e["score"])  # điểm cao trước, cùng điểm thì mới hơn trước
    top, seen = [], set()
    for e in ranked:
        if e["theme"] not in seen and e["score"] >= 3:
            top.append(e)
            seen.add(e["theme"])
    for e in ranked:
        if len(top) >= 8:
            break
        if e not in top and e["score"] >= 4:
            top.append(e)
    top.sort(key=lambda e: (-e["score"], list(THEMES).index(e["theme"]) if e["theme"] in THEMES else 99))

    skills = Counter(s for e in items for s in e.get("skills", []))
    dates = sorted(e["date"] for e in items)
    span = f"{dates[0][:7]} → {dates[-1][:7]}" if dates else "—"
    C = ["# CV — điểm nổi bật (sinh tự động, chọn từ sổ thành tích)", "",
         f"Cập nhật: {today} · chọn {len(top)}/{len(items)} mục · giai đoạn {span}.",
         "Cách chọn: mỗi nhóm năng lực lấy mục điểm cao nhất (≥ 3★), rồi bù các mục 4–5★, tối đa 8 dòng.", "",
         "## Tiếng Việt", ""]
    C += [f"- {e['cv_vi']}" for e in top]
    C += ["", "## English", ""]
    C += [f"- {e['cv_en']}" for e in top]
    C += ["", "## Kỹ năng / công cụ (số lần xuất hiện)", "",
          ", ".join(f"{k} ({v})" for k, v in skills.most_common(20)) or "—", "",
          "## Theo nhóm", "", "| Nhóm | Số mục | Điểm cao nhất |", "|---|---|---|"]
    for k, (vi, _en) in THEMES.items():
        es = [e for e in items if e["theme"] == k]
        if es:
            C.append(f"| {vi} | {len(es)} | {max(e['score'] for e in es)}★ |")
    with open(os.path.join(d, "CV.md"), "w", encoding="utf-8") as f:
        f.write("\n".join(C).rstrip() + "\n")
    return len(top)


def commit(h, msg, push):
    if push:
        ok = h.checkpoint(ROOT, msg)
        return "đã push branch harness" if ok else "đã commit local, chưa push được"
    return "chưa commit (--no-push)"


# ---------------------------------------------------------------- commands
def cmd_add(a):
    h, d = career_dir()
    if not re.fullmatch(r"\d{4}-\d{2}(-\d{2})?", a.date):
        sys.exit("career: --date phải là YYYY-MM hoặc YYYY-MM-DD")
    if a.theme not in THEMES:
        sys.exit(f"career: --theme phải là một trong: {', '.join(THEMES)}")
    e = OrderedDict(
        id=a.id or f"{a.date[:7]}-{slug(a.title)}",
        date=a.date, project=a.project, tasks=split_list(a.task), theme=a.theme,
        score=max(1, min(5, a.score)), title=a.title.strip(), what=a.what.strip(),
        metrics=(a.metrics or "").strip(), skills=split_list(a.skills),
        evidence=split_list(a.evidence), cv_vi=a.vi.strip(), cv_en=a.en.strip(),
        logged=dt.date.today().isoformat(),
    )
    bad = check_text(e)
    if bad:
        sys.exit("career: không ghi, repo public — bỏ dữ liệu này rồi chạy lại: " + "; ".join(bad))
    items = [x for x in load(d) if x["id"] != e["id"]]
    replaced = len(items) != len(load(d))
    items.append(e)
    save(d, items)
    n = render(d, items)
    st = commit(h, f"career: {'sửa' if replaced else 'thêm'} {e['id']}", not a.no_push)
    print(f"career: {'sửa' if replaced else 'thêm'} {e['id']} · {len(items)} mục, CV chọn {n} · {st}")


def cmd_list(a):
    _h, d = career_dir(network=False)
    items = load(d)
    if a.theme:
        items = [e for e in items if e["theme"] == a.theme]
    items = [e for e in items if e["score"] >= a.min_score]
    for e in sorted(items, key=lambda e: e["date"]):
        print(f"{e['date']:<10} {'★' * e['score']:<5} {e['theme']:<12} {e['id']}  — {e['title']}")
    print(f"career: {len(items)} mục")


def cmd_render(a):
    h, d = career_dir()
    items = load(d)
    n = render(d, items)
    st = commit(h, "career: render", not a.no_push)
    print(f"career: render {len(items)} mục → career/ACHIEVEMENTS.md, career/CV.md (chọn {n}) · {st}")


def git_out(*args, cwd=ROOT):
    r = subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True)
    return r.stdout if r.returncode == 0 else ""


def cmd_harvest(a):
    """In dữ kiện thô để Claude đề xuất mục mới. Không ghi gì."""
    h, d = career_dir(network=False)
    items = load(d)
    logged_tasks = {t for e in items for t in e.get("tasks", [])}
    last = max((e["logged"] for e in items), default="")
    since = a.since or last or "2000-01-01"
    out = [f"# harvest — từ {since} (mục đã ghi: {len(items)}, task đã ghi: {len(logged_tasks)})", ""]

    # 1) Commit tài liệu / công cụ trên mọi branch remote
    log = git_out("log", "--all", "--no-merges", f"--since={since}", "--date=short", "--pretty=format:%ad|%s")
    rows = [l.split("|", 1) for l in log.splitlines() if "|" in l and not l.split("|", 1)[1].startswith("log")]
    kinds = Counter(re.match(r"^(\w+)(\(([^)]*)\))?", s).group(0) if re.match(r"^\w+", s) else "khác" for _, s in rows)
    out.append(f"## Commit ({len(rows)}) theo loại: " + ", ".join(f"{k} {v}" for k, v in kinds.most_common(10)))
    for dte, s in rows[: a.limit]:
        out.append(f"- {dte} {s}")
    out.append("")

    # 2) Task trong harness và trạng thái
    hd = h.hdir(ROOT)
    out.append("## Task trong harness (★ = chưa có trong sổ thành tích)")
    for f in sorted(glob.glob(os.path.join(hd, "sprints", "*", "*", "HANDOFF.md"))):
        task = os.path.basename(os.path.dirname(f))
        sprint = os.path.basename(os.path.dirname(os.path.dirname(f)))
        txt = open(f, encoding="utf-8").read()
        title = txt.splitlines()[0].replace("# HANDOFF ", "") if txt else task
        m = re.search(r"## Trạng thái\s*\n(.+)", txt)
        mark = " " if task in logged_tasks else "★"
        out.append(f"- {mark} {sprint} · {title} — {m.group(1).strip() if m else ''}")
    out.append("")

    # 3) Khối lượng tài liệu hiện có
    out.append("## Tài liệu trong projects/ (file .md theo loại)")
    for proj in sorted(glob.glob(os.path.join(ROOT, "projects", "*"))):
        if os.path.basename(proj).startswith("_") or not os.path.isdir(proj):
            continue
        c = Counter()
        for p in glob.glob(os.path.join(proj, "Document", "**", "*.md"), recursive=True):
            rel = os.path.relpath(p, os.path.join(proj, "Document")).split(os.sep)[0]
            c[rel] += 1
        if c:
            out.append(f"- {os.path.basename(proj)}: " + ", ".join(f"{k} {v}" for k, v in sorted(c.items())))
    out.append(f"- skill: {len(glob.glob(os.path.join(ROOT, '.claude', 'skills', '*', 'SKILL.md')))} · "
               f"tools: {len(glob.glob(os.path.join(ROOT, 'tools', '*.py')))} script")

    os.makedirs(os.path.join(ROOT, ".tmp"), exist_ok=True)
    p = os.path.join(ROOT, ".tmp", "career-harvest.md")
    with open(p, "w", encoding="utf-8") as f:
        f.write("\n".join(out) + "\n")
    todo = sum(1 for l in out if l.startswith("- ★"))
    print(f"career: harvest từ {since} — {len(rows)} commit, {todo} task chưa ghi → .tmp/career-harvest.md")


def main():
    ap = argparse.ArgumentParser(description="Sổ thành tích cho CV")
    sub = ap.add_subparsers(dest="cmd", required=True)
    p = sub.add_parser("add")
    p.add_argument("--date", required=True)
    p.add_argument("--theme", required=True)
    p.add_argument("--score", type=int, required=True, help="1–5: 5 = đáng đưa lên CV nhất")
    p.add_argument("--title", required=True)
    p.add_argument("--what", required=True)
    p.add_argument("--vi", required=True, help="dòng CV tiếng Việt")
    p.add_argument("--en", required=True, help="dòng CV tiếng Anh")
    p.add_argument("--metrics", default="")
    p.add_argument("--skills", default="")
    p.add_argument("--project", default="")
    p.add_argument("--task", default="")
    p.add_argument("--evidence", default="")
    p.add_argument("--id", default="")
    p.add_argument("--no-push", action="store_true")
    p = sub.add_parser("list")
    p.add_argument("--theme")
    p.add_argument("--min-score", type=int, default=1)
    p = sub.add_parser("render")
    p.add_argument("--no-push", action="store_true")
    p = sub.add_parser("harvest")
    p.add_argument("--since", help="YYYY-MM-DD; mặc định: ngày ghi mục gần nhất")
    p.add_argument("--limit", type=int, default=80)
    a = ap.parse_args()
    {"add": cmd_add, "list": cmd_list, "render": cmd_render, "harvest": cmd_harvest}[a.cmd](a)


if __name__ == "__main__":
    main()
