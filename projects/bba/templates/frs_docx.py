#!/usr/bin/env python3
"""Xuất FRS Markdown của BBA ra Word theo đúng file mẫu FRS Sprint 5.

Dùng chính file mẫu (BBA-80_BBA-81_BBA-82 v0.1) làm khuôn: giữ style, header
"DOTB | FUNCTIONAL REQUIREMENTS SPECIFICATION", footer có số trang, trang bìa
và kiểu bảng; chỉ thay nội dung.

    python3 projects/bba/templates/frs_docx.py <template.docx> <in.md> <out.docx> "<footer: BBA SMS · Module · v0.1>"

Markdown đầu vào:
  - Phần bìa (trước "# 1."): dòng đầu là tên tài liệu; các nhóm dòng cách nhau
    bằng dòng trống thành 3 đoạn bìa (dự án / tính năng, mã tài liệu / phiên bản, người soạn).
  - "# " Heading 1, "## " Heading 2, "### " Heading 3, bảng Markdown, đoạn văn,
    ảnh ![](path). "==…==" thành highlight vàng, "**…**" thành in đậm.
"""
import copy
import re
import sys
from pathlib import Path

import docx
from docx.enum.text import WD_COLOR_INDEX
from docx.oxml.ns import qn
from docx.shared import Inches

TPL, SRC, OUT, FOOTER = sys.argv[1:5]
d = docx.Document(TPL)
body = d.element.body
els = [e for e in body.iterchildren() if e.tag in (qn("w:p"), qn("w:tbl"))]
P = {i: e for i, e in enumerate(els)}
proto = {
    "title": copy.deepcopy(P[0]), "name": copy.deepcopy(P[1]), "meta": copy.deepcopy(P[2]),
    "h1": copy.deepcopy(P[5]), "h2": copy.deepcopy(P[12]), "h3": copy.deepcopy(P[20]),
    "normal": copy.deepcopy(P[8]),
}
tbl_by_cols = {2: P[23], 3: P[64], 4: P[17], 5: P[41], 6: P[37]}
tbl_special = {"Phiên bản": P[6], "Trong phạm vi": P[11], "Mã item": P[13], "Tác nhân": P[15],
               "Version": P[6], "In Scope": P[11], "Item ID": P[13], "Actor": P[15]}
sect = body.find(qn("w:sectPr"))
for e in list(body.iterchildren()):
    if e is not sect:
        body.remove(e)

INLINE = re.compile(r"(==.+?==|\*\*.+?\*\*)")


def fill(p_el, text):
    """Thay nội dung đoạn p_el bằng text, giữ pPr và rPr của run đầu."""
    runs = p_el.findall(qn("w:r"))
    rpr = runs[0].find(qn("w:rPr")) if runs else None
    for ch in list(p_el):
        if ch.tag != qn("w:pPr"):
            p_el.remove(ch)
    para = docx.text.paragraph.Paragraph(p_el, d._body)
    lines = text.split("\n")
    for li, line in enumerate(lines):
        for part in INLINE.split(line):
            if not part:
                continue
            hl = part.startswith("==") and part.endswith("==")
            bold = part.startswith("**") and part.endswith("**")
            t = part[2:-2] if (hl or bold) else part
            r = para.add_run(t)
            if rpr is not None:
                r._r.insert(0, copy.deepcopy(rpr))
            if hl:
                r.font.highlight_color = WD_COLOR_INDEX.YELLOW
            if bold:
                r.bold = True
        if li < len(lines) - 1:
            para.add_run().add_break()
    return p_el


def add(el):
    sect.addprevious(el)


def para(kind, text):
    add(fill(copy.deepcopy(proto[kind]), text))


def cell_text(tc, text):
    ps = tc.findall(qn("w:p"))
    for extra in ps[1:]:
        tc.remove(extra)
    fill(ps[0], text)


def widen(t, ncol):
    """Bảng mẫu ít cột hơn ncol: nhân bản ô cuối, chia đều độ rộng (tránh mất cột)."""
    grid = t.find(qn("w:tblGrid"))
    gcs = grid.findall(qn("w:gridCol"))
    if len(gcs) >= ncol:
        return
    total = sum(int(g.get(qn("w:w"), "0")) for g in gcs)
    w = str(total // ncol)
    while len(grid.findall(qn("w:gridCol"))) < ncol:
        grid.append(copy.deepcopy(gcs[-1]))
    for g in grid.findall(qn("w:gridCol")):
        g.set(qn("w:w"), w)
    for tr in t.findall(qn("w:tr")):
        tcs = tr.findall(qn("w:tc"))
        while len(tr.findall(qn("w:tc"))) < ncol:
            tr.append(copy.deepcopy(tcs[-1]))
        for tc in tr.findall(qn("w:tc")):
            tw = tc.find(qn("w:tcPr") + "/" + qn("w:tcW"))
            if tw is not None:
                tw.set(qn("w:w"), w)


def table(rows):
    ncol = len(rows[0])
    src = next((t for k, t in tbl_special.items() if rows[0][0].startswith(k) and len(docx.table.Table(t, d._body).columns) == ncol), None)
    src = src if src is not None else tbl_by_cols.get(ncol, tbl_by_cols[min(tbl_by_cols, key=lambda c: abs(c - ncol))])
    t = copy.deepcopy(src)
    widen(t, ncol)
    trs = t.findall(qn("w:tr"))
    head, bodyrow = trs[0], (trs[1] if len(trs) > 1 else trs[0])
    for tr in trs:
        t.remove(tr)
    for ri, row in enumerate(rows):
        tr = copy.deepcopy(head if ri == 0 else bodyrow)
        tcs = tr.findall(qn("w:tc"))
        for ci, tc in enumerate(tcs):
            cell_text(tc, row[ci] if ci < len(row) else "")
        t.append(tr)
    add(t)


def cells(line):
    s = line.strip().strip("|")
    return [c.strip().replace("<br>", "\n") for c in re.split(r"(?<!\\)\|", s)]


lines = Path(SRC).read_text(encoding="utf-8").split("\n")
start = next(i for i, l in enumerate(lines) if l.startswith("# 1."))
cover = "\n".join(lines[:start]).strip().split("\n\n")
add(copy.deepcopy(proto["title"]))
para("name", cover[0].strip("* "))
for grp in cover[1:]:
    para("meta", grp.strip())

i = start
src_dir = Path(SRC).parent
while i < len(lines):
    l = lines[i]
    if not l.strip():
        i += 1
        continue
    if l.startswith("### "):
        para("h3", l[4:].strip())
    elif l.startswith("## "):
        para("h2", l[3:].strip())
    elif l.startswith("# "):
        para("h1", l[2:].strip())
    elif l.startswith("|"):
        rows = []
        while i < len(lines) and lines[i].startswith("|"):
            if not re.match(r"^\|[\s\-:|]+\|$", lines[i].strip()):
                rows.append(cells(lines[i]))
            i += 1
        table(rows)
        continue
    elif l.startswith("!["):
        m = re.match(r"!\[[^\]]*\]\(([^)]+)\)", l)
        img = (src_dir / m.group(1)).resolve()
        if img.exists():
            p = fill(copy.deepcopy(proto["normal"]), "")
            add(p)
            docx.text.paragraph.Paragraph(p, d._body).add_run().add_picture(str(img), width=Inches(6.0))
    else:
        para("normal", l.replace("\\.", "."))
    i += 1

for s in d.sections:
    for p in s.footer.paragraphs:
        for r in p.runs:
            if "BBA SMS" in r.text:
                r.text = re.sub(r"BBA SMS · .*? · v[\d.]+", FOOTER, r.text)
d.save(OUT)
print("frs_docx:", OUT)
