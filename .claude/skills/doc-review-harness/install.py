#!/usr/bin/env python3
"""
Cài doc-review-harness cho Claude Code (cấp user — dùng cho mọi repo, mọi branch).

  python3 install.py            # cài / cập nhật
  python3 install.py --uninstall

Việc làm:
  1. Copy skill vào ~/.claude/skills/doc-review-harness/
  2. Thêm hooks SessionStart, Stop, PreCompact, SessionEnd vào ~/.claude/settings.json
     (có backup settings.json.bak-<thời gian>; chạy lại không bị trùng)
"""
import datetime as dt
import json
import os
import shutil
import sys

NAME = "doc-review-harness"
SRC = os.path.dirname(os.path.abspath(__file__))
CLAUDE = os.path.join(os.path.expanduser("~"), ".claude")
DEST = os.path.join(CLAUDE, "skills", NAME)
SETTINGS = os.path.join(CLAUDE, "settings.json")
EVENTS = {"SessionStart": 30, "Stop": 20, "PreCompact": 60, "SessionEnd": 60}


def load_settings():
    if not os.path.exists(SETTINGS):
        return {}
    with open(SETTINGS, encoding="utf-8") as f:
        txt = f.read().strip()
    return json.loads(txt) if txt else {}


def save_settings(data):
    os.makedirs(CLAUDE, exist_ok=True)
    if os.path.exists(SETTINGS):
        shutil.copy2(SETTINGS, SETTINGS + ".bak-" + dt.datetime.now().strftime("%Y%m%d%H%M%S"))
    with open(SETTINGS, "w", encoding="utf-8") as f:
        json.dump(data, f, indent=2, ensure_ascii=False)
        f.write("\n")


def strip_ours(hooks):
    for ev in list(hooks):
        groups = []
        for g in hooks[ev]:
            hs = [h for h in g.get("hooks", []) if NAME not in h.get("command", "")]
            if hs:
                g["hooks"] = hs
                groups.append(g)
        if groups:
            hooks[ev] = groups
        else:
            del hooks[ev]


def main():
    uninstall = "--uninstall" in sys.argv
    data = load_settings()
    hooks = data.setdefault("hooks", {})
    strip_ours(hooks)

    if uninstall:
        if not hooks:
            data.pop("hooks", None)
        save_settings(data)
        shutil.rmtree(DEST, ignore_errors=True)
        print(f"Đã gỡ {NAME} (skill + hooks).")
        return

    if os.path.abspath(SRC) != os.path.abspath(DEST):
        shutil.rmtree(DEST, ignore_errors=True)
        shutil.copytree(SRC, DEST, ignore=shutil.ignore_patterns("__pycache__", "*.pyc", ".DS_Store"))
    script = os.path.join(DEST, "scripts", "harness.py")
    cmd = f'"{sys.executable}" "{script}" hook'
    for ev, timeout in EVENTS.items():
        hooks.setdefault(ev, []).append({"hooks": [{"type": "command", "command": cmd, "timeout": timeout}]})
    save_settings(data)
    print(f"Đã cài skill vào {DEST}")
    print(f"Đã thêm hooks {', '.join(EVENTS)} vào {SETTINGS}")
    print("Mở lại Claude Code (hoặc /hooks để kiểm tra). Repo đầu tiên: nói 'khởi tạo harness sprint 4'.")


if __name__ == "__main__":
    main()
