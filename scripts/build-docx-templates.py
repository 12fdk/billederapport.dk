#!/usr/bin/env python3
"""Build editable Word (.docx) versions of the printable template sheets.

Each skabelon page carries its template as an <article class="tpl-sheet"> in
the HTML. This script converts that sheet into assets/skabeloner/<slug>.docx,
so the download always matches what the page shows. Re-run it whenever a
sheet changes:

    make templates-docx
"""
from __future__ import annotations

import sys
from pathlib import Path

from bs4 import BeautifulSoup, NavigableString, Tag
from docx import Document
from docx.enum.section import WD_ORIENT
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt, RGBColor

ROOT = Path(__file__).resolve().parent.parent
OUT = ROOT / "assets" / "skabeloner"

# slug -> landscape? (wide tables need the room)
PAGES = {
    "ks-skabelon": False,
    "servicerapport-skabelon": False,
    "mangelliste-skabelon": True,
    "legepladsinspektion-skema": True,
    "skadesrapport-skabelon": False,
    "fraflytningsrapport-app": False,
}

INK = RGBColor(0x0E, 0x1A, 0x2B)  # --ink
MUTED = RGBColor(0x5C, 0x66, 0x78)  # --slate
BOX = "☐"


def text(el: Tag | NavigableString) -> str:
    return " ".join(el.get_text(" ").split())


def classes(el: Tag) -> list[str]:
    return el.get("class") or []


def shade(cell, hex_fill: str) -> None:
    tc_pr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), hex_fill)
    tc_pr.append(shd)


def repeat_header(row) -> None:
    tr_pr = row._tr.get_or_add_trPr()
    el = OxmlElement("w:tblHeader")
    el.set(qn("w:val"), "true")
    tr_pr.append(el)


def run(par, s: str, *, bold=False, italic=False, size=None, color=None):
    r = par.add_run(s)
    r.bold, r.italic = bold, italic
    if size:
        r.font.size = Pt(size)
    if color is not None:
        r.font.color.rgb = color
    return r


def inline(par, el: Tag, **kw) -> None:
    """Copy text with <strong> kept bold."""
    for node in el.children:
        if isinstance(node, NavigableString):
            s = " ".join(str(node).split())
            if s:
                run(par, (" " if par.text and not par.text.endswith(" ") else "") + s, **kw)
        elif node.name in ("strong", "b"):
            run(par, (" " if par.text and not par.text.endswith(" ") else "") + text(node), bold=True, **kw)
        elif node.name == "br":
            par.add_run().add_break()
        else:
            inline(par, node, **kw)


def para(doc, s: str = "", **kw):
    p = doc.add_paragraph()
    if s:
        run(p, s, **kw)
    return p


def fields_table(doc, labels: list[str]) -> None:
    t = doc.add_table(rows=0, cols=2)
    t.style = "Table Grid"
    for label in labels:
        cells = t.add_row().cells
        run(cells[0].paragraphs[0], label, bold=True, size=9.5)
        cells[0].width, cells[1].width = Cm(6), Cm(11)
    doc.add_paragraph()


def html_table(doc, table: Tag) -> None:
    head = [text(th) for th in table.select("thead th")]
    body = table.select("tbody tr")
    cols = max([len(head)] + [len(tr.find_all(["td", "th"])) for tr in body])
    t = doc.add_table(rows=0, cols=cols)
    t.style = "Table Grid"
    t.alignment = WD_TABLE_ALIGNMENT.CENTER
    if head:
        row = t.add_row()
        repeat_header(row)
        for i, h in enumerate(head):
            run(row.cells[i].paragraphs[0], h, bold=True, size=9)
            shade(row.cells[i], "ECE6DB")
    for tr in body:
        example = "tpl-ex" in classes(tr)
        row = t.add_row()
        for i, td in enumerate(tr.find_all(["td", "th"])):
            p = row.cells[i].paragraphs[0]
            point = td.select_one(".tpl-cell-point")
            hint = td.select_one(".tpl-cell-hint")
            if point:
                run(p, text(point), bold=True, size=9)
                if hint:
                    run(row.cells[i].add_paragraph(), text(hint), size=8, color=MUTED)
            else:
                run(p, text(td), size=9, italic=example, color=MUTED if example else None)
        if not any(c.text for c in row.cells):
            row.height = Cm(0.9)
    if any("tpl-ex" in classes(tr) for tr in body):
        para(doc, "Grå kursiv = eksempel. Slet eller overskriv.", size=8, italic=True, color=MUTED)
    doc.add_paragraph()


def check_list(doc, ul: Tag) -> None:
    """Points with OK / Bem. / Fejl tick boxes and a hint line."""
    items = ul.select(":scope > li.tpl-item")
    statuses = [text(s) for s in items[0].select(".tpl-status > span")] if items else []
    t = doc.add_table(rows=1, cols=1 + len(statuses))
    t.style = "Table Grid"
    hdr = t.rows[0]
    repeat_header(hdr)
    run(hdr.cells[0].paragraphs[0], "Kontrolpunkt", bold=True, size=9)
    shade(hdr.cells[0], "ECE6DB")
    for i, s in enumerate(statuses, 1):
        run(hdr.cells[i].paragraphs[0], s, bold=True, size=9)
        shade(hdr.cells[i], "ECE6DB")
    for li in items:
        cells = t.add_row().cells
        run(cells[0].paragraphs[0], text(li.select_one(".tpl-point")), bold=True, size=9.5)
        hint = li.select_one(".tpl-hint")
        if hint:
            run(cells[0].add_paragraph(), text(hint), size=8, color=MUTED)
        for i in range(1, len(statuses) + 1):
            run(cells[i].paragraphs[0], BOX, size=12)
    for row in t.rows:
        row.cells[0].width = Cm(12)
        for c in row.cells[1:]:
            c.width = Cm(1.6)
    doc.add_paragraph()


def block(doc, el: Tag) -> None:
    c = classes(el)
    if "tpl-noprint" in c or "tpl-scroll-hint" in c:
        return
    if el.name in ("h3",):
        num = el.select_one(".tpl-num")
        label = text(el)
        if num:
            label = f"{text(num)}. " + label[len(text(num)):].strip()
        h = doc.add_heading(level=2)
        run(h, label, color=MUTED)
    elif el.name == "h4":
        run(doc.add_heading(level=3), text(el), color=INK)
    elif el.name == "h5":
        para(doc, text(el), bold=True, size=10)
    elif el.name == "ul" and "tpl-fields" in c:
        labels = []
        for li in el.find_all("li", recursive=False):
            choices = li.select_one(".tpl-choices")
            if choices:
                choices.extract()
                labels.append(text(li) + "  " + "   ".join(f"{BOX} {text(s)}" for s in choices.find_all("span")))
            else:
                labels.append(text(li))
        fields_table(doc, labels)
    elif el.name == "ul" and "tpl-sign" in c:
        for li in el.find_all("li", recursive=False):
            para(doc, text(li), bold=True, size=9.5)
            para(doc, "_" * 70, color=MUTED)
        doc.add_paragraph()
    elif el.name == "ul" and "tpl-checks" in c:
        p = doc.add_paragraph()
        run(p, "    ".join(f"{BOX} {text(li)}" for li in el.find_all("li", recursive=False)), size=10.5)
    elif el.name == "ul" and "tpl-list" in c:
        check_list(doc, el)
    elif el.name in ("ul", "ol"):
        for li in el.find_all("li", recursive=False):
            p = doc.add_paragraph(style="List Bullet")
            inline(p, li, size=9.5)
    elif el.name == "table":
        html_table(doc, el)
    elif el.name == "p":
        p = doc.add_paragraph()
        muted = bool({"tpl-intro", "tpl-trade-src"} & set(c))
        inline(p, el, size=9.5 if muted else 10, italic="tpl-intro" in c, color=MUTED if muted else None)
    elif el.name in ("div", "section"):
        for child in el.children:
            if isinstance(child, Tag):
                block(doc, child)


def build(slug: str, landscape: bool) -> Path:
    html = (ROOT / slug / "index.html").read_text(encoding="utf-8")
    sheet = BeautifulSoup(html, "html.parser").select_one("article.tpl-sheet")
    if sheet is None:
        sys.exit(f"{slug}: no article.tpl-sheet found")

    doc = Document()
    sec = doc.sections[0]
    if landscape:
        sec.orientation = WD_ORIENT.LANDSCAPE
        sec.page_width, sec.page_height = Cm(29.7), Cm(21.0)
    else:
        sec.page_width, sec.page_height = Cm(21.0), Cm(29.7)
    for side in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
        setattr(sec, side, Cm(1.8))

    normal = doc.styles["Normal"]
    normal.font.name = "Arial"
    normal.font.size = Pt(10)
    normal.font.color.rgb = INK
    for name in ("Heading 1", "Heading 2", "Heading 3"):
        doc.styles[name].font.name = "Arial"

    title = text(sheet.select_one(".tpl-sheet-title"))
    run(doc.add_heading(level=1), title, color=INK)
    para(doc, "Skabelon fra billederapport.dk. Redigér felter og punkter, så de passer til jeres opgaver.",
         size=9, color=MUTED)

    for child in sheet.children:
        if isinstance(child, Tag) and child.name != "header" and "tpl-sheet-foot" not in classes(child):
            block(doc, child)

    foot = sheet.select_one(".tpl-sheet-foot")
    fp = sec.footer.paragraphs[0]
    run(fp, (text(foot) + " ") if foot else "", size=8, color=MUTED)
    run(fp, "Udfyld den på telefonen med billeder i Billederapport: app.billederapport.dk", size=8, color=MUTED)

    doc.core_properties.title = title
    doc.core_properties.author = "Billederapport (12F ApS)"
    OUT.mkdir(parents=True, exist_ok=True)
    out = OUT / f"{slug}.docx"
    doc.save(out)
    return out


if __name__ == "__main__":
    for slug, landscape in PAGES.items():
        out = build(slug, landscape)
        print(f"{out.relative_to(ROOT)}  {out.stat().st_size // 1024} KB")
