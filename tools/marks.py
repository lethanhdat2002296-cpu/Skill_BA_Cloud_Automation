#!/usr/bin/env python3
"""Bôi vàng phần bổ sung / sửa khi cập nhật tài liệu — đếm hoặc xoá dấu ==…== trong Markdown.

Cách dùng:
    python tools/marks.py <du-an> <tài liệu>            # đếm chỗ đang bôi, in vị trí từng chỗ
    python tools/marks.py <du-an> <tài liệu> --clear    # xoá mọi dấu ==…== (đầu lần cập nhật mới, chỉ giữ chữ)
<tài liệu> tính từ Document/, ví dụ "FSD/Sprint 4/BBA-70_Growth_Termly_Height_Weight_VI.md" hoặc "SRS/srs/03-03-don-mua-hang.md".

Quy ước (CLAUDE.md › "Bôi vàng phần bổ sung và sửa"): ==chữ== → to_docx.py xuất thành highlight vàng trong Word;
to_docx.py --clean xuất bản sạch (không bôi). Bỏ qua khối ``` (code / mermaid).
"""
from __future__ import annotations

import re
import sys
from pathlib import Path

if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8", errors="replace")

sys.path.insert(0, str(Path(__file__).resolve().parent))
from ba_paths import resolve  # noqa: E402

MARK_RE = re.compile(r"==(?=\S)(.+?)(?<=\S)==")


def split_fences(text: str) -> list[tuple[bool, str]]:
    """[(là_code, đoạn)] — không đụng vào khối ``` … ```."""
    parts, pos = [], 0
    for m in re.finditer(r"^```.*?^```[^\n]*$", text, re.S | re.M):
        parts.append((False, text[pos:m.start()]))
        parts.append((True, m.group(0)))
        pos = m.end()
    parts.append((False, text[pos:]))
    return parts


def strip_marks(text: str) -> tuple[str, int]:
    n = 0
    out = []
    for code, chunk in split_fences(text):
        if not code:
            chunk, k = MARK_RE.subn(r"\1", chunk)
            n += k
        out.append(chunk)
    return "".join(out), n


def main(argv: list[str]) -> int:
    if len(argv) < 3:
        print(__doc__)
        return 2
    path = resolve(argv[1]).doc(argv[2])
    if not path.exists():
        print(f"ERROR: không có {path}")
        return 1
    text = path.read_text(encoding="utf-8")
    if "--clear" in argv:
        new, n = strip_marks(text)
        if n:
            path.write_text(new, encoding="utf-8")
        print(f"marks: đã xoá {n} chỗ bôi vàng trong {argv[2]}")
        return 0
    hits = []
    line_no = 1
    for code, chunk in split_fences(text):
        if not code:
            for m in MARK_RE.finditer(chunk):
                ln = line_no + chunk.count("\n", 0, m.start())
                hits.append((ln, m.group(1)))
        line_no += chunk.count("\n")
    for ln, t in hits:
        print(f"  dòng {ln}: {t[:90]}{'…' if len(t) > 90 else ''}")
    print(f"marks: {len(hits)} chỗ bôi vàng trong {argv[2]}")
    return 0


if __name__ == "__main__":
    sys.exit(main(sys.argv))
