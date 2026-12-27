# -*- coding: utf-8 -*-
"""A-lane stage 6: build the JOEM v1 submission Word/PDF set for B-22 (NOMS PMR vs rate audit).

Sources (frozen, read-only) in 论文流水线/阶段3-B-职业死亡测量审计:
  Manuscript_en_v1_JOEM.md, Title_Page_JOEM.md, Clinical_Relevance_JOEM.md,
  Table1_JOEM.md, Table2_JOEM.md, Table3_JOEM.md,
  Appendix_en_v1_JOEM.md, STROBE_checklist_en_v1_JOEM.md

Outputs (same folder):
  JOEM_Submission_Manuscript_v1.docx/.pdf   (blinded main manuscript, no embedded tables)
  JOEM_Title_Page_v1.docx/.pdf
  JOEM_Clinical_Relevance_v1.docx/.pdf
  JOEM_Table1_v1.docx/.pdf, JOEM_Table2_v1.docx/.pdf, JOEM_Table3_v1.docx/.pdf (landscape)
  JOEM_Appendix_SDC2_v1.docx/.pdf           (landscape SDC 2, Tables A1-A8)
  JOEM_STROBE_SDC1_v1.docx/.pdf             (SDC 1)

No word, number, punctuation or table cell of the frozen Markdown is changed. The script
verifies PDF text parity (every substantive source line and every table cell), structure,
blinding, word limits, DOI hyperlinks and source-hash invariance, and records metadata.
"""
import datetime
import hashlib
import json
import re
import sys
from pathlib import Path

import win32com.client as win32
from docx import Document
from docx.enum.section import WD_ORIENT
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.opc.constants import RELATIONSHIP_TYPE as RT
from docx.shared import Cm, Pt, RGBColor

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-职业死亡测量审计")
SRC_DIR = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round020_noms\a_lane_stage6_20261227\joem_submission_v1")
META_JSON = SRC_DIR / "build_joem_submission_v1_meta.json"

S_FILES = {
    "manuscript": "Manuscript_en_v1_JOEM.md",
    "title_page": "Title_Page_JOEM.md",
    "clinical": "Clinical_Relevance_JOEM.md",
    "table1": "Table1_JOEM.md",
    "table2": "Table2_JOEM.md",
    "table3": "Table3_JOEM.md",
    "appendix": "Appendix_en_v1_JOEM.md",
    "strobe": "STROBE_checklist_en_v1_JOEM.md",
}
EXPECTED_SHA = {
    "manuscript": "8649d3aef9f58cf2af5d396636b4ab5c074311b2604c6245307f1b0d8713a6db",
    "title_page": "0b225cddf0ab023949c59618a9eb3d67f1b127c7b56f49bfc2e4c75f148867c8",
    "appendix": "56bf7fba1e347da6761c854abd2366cb2d34ca8b0c752884e5f2ac2af014d205",
    "strobe": "aae071e485eca5e1ca2b66b0089f1f94302792afeccc7a76c34231b25ee91c57",
}

FONT = "Times New Roman"
BODY_PT = 12
SMALL_PT = 7.5
REF_PT = 10.5


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


def nows(s: str) -> str:
    return "".join(s.split())


# ---------------------------------------------------------------- run helpers
def set_run_font(run, size=BODY_PT, bold=False, italic=False, color=None):
    run.font.name = FONT
    run.font.size = Pt(size)
    run.bold = bold
    run.italic = italic
    if color is not None:
        run.font.color.rgb = RGBColor(*color)
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.insert(0, rFonts)
    for k in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
        rFonts.set(qn(k), FONT)


def add_hyperlink(par, url, text, size=REF_PT, bold=False):
    part = par.part
    r_id = part.relate_to(url, RT.HYPERLINK, is_external=True)
    hyperlink = OxmlElement("w:hyperlink")
    hyperlink.set(qn("r:id"), r_id)
    new_run = OxmlElement("w:r")
    rPr = OxmlElement("w:rPr")
    rFonts = OxmlElement("w:rFonts")
    for k in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
        rFonts.set(qn(k), FONT)
    rPr.append(rFonts)
    b = OxmlElement("w:b")
    b.set(qn("w:val"), "1" if bold else "0")
    rPr.append(b)
    sz = OxmlElement("w:sz")
    sz.set(qn("w:val"), str(int(round(size * 2))))
    rPr.append(sz)
    color = OxmlElement("w:color")
    color.set(qn("w:val"), "0563C1")
    rPr.append(color)
    u = OxmlElement("w:u")
    u.set(qn("w:val"), "single")
    rPr.append(u)
    new_run.append(rPr)
    t = OxmlElement("w:t")
    t.set(qn("xml:space"), "preserve")
    t.text = text
    new_run.append(t)
    hyperlink.append(new_run)
    par._p.append(hyperlink)
    return hyperlink


TOKEN_RE = re.compile(r"(\*\*.*?\*\*|\[[^\]]+\]\(https?://[^)]+\))")


def add_rich_text(par, text, size=BODY_PT, base_bold=False, base_italic=False):
    """Render **bold** and [text](url) markdown into Word runs/hyperlinks."""
    for token in TOKEN_RE.split(text):
        if not token:
            continue
        if token.startswith("**") and token.endswith("**") and len(token) > 4:
            r = par.add_run(token[2:-2])
            set_run_font(r, size=size, bold=True, italic=base_italic)
        elif token.startswith("[") and "](" in token and token.endswith(")"):
            m = re.match(r"\[([^\]]+)\]\((https?://[^)]+)\)", token)
            if m:
                add_hyperlink(par, m.group(2), m.group(1), size=size, bold=base_bold)
            else:
                r = par.add_run(token)
                set_run_font(r, size=size, bold=base_bold, italic=base_italic)
        else:
            r = par.add_run(token)
            set_run_font(r, size=size, bold=base_bold, italic=base_italic)
    return par


def paragraph(doc, text, size=BODY_PT, bold=False, italic=False, align=WD_ALIGN_PARAGRAPH.LEFT,
              before=0, after=5, line=1.15, first_indent=None, left_indent=None,
              hanging=None, keep_next=False, keep_together=False, page_break_before=False):
    p = doc.add_paragraph()
    p.alignment = align
    pf = p.paragraph_format
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    pf.line_spacing = line
    if first_indent is not None:
        pf.first_line_indent = Cm(first_indent)
    if left_indent is not None:
        pf.left_indent = Cm(left_indent)
    if hanging is not None:
        pf.first_line_indent = Cm(-hanging)
    pf.keep_with_next = keep_next
    pf.keep_together = keep_together
    pf.page_break_before = page_break_before
    if text:
        add_rich_text(p, text, size=size, base_bold=bold, base_italic=italic)
    return p


def add_page_number_footer(section):
    footer = section.footer
    p = footer.paragraphs[0] if footer.paragraphs else footer.add_paragraph()
    p.alignment = WD_ALIGN_PARAGRAPH.CENTER
    r1 = p.add_run("Page ")
    set_run_font(r1, size=9)
    for instr in ("PAGE", "NUMPAGES"):
        fld1 = OxmlElement("w:fldChar"); fld1.set(qn("w:fldCharType"), "begin")
        it = OxmlElement("w:instrText"); it.set(qn("xml:space"), "preserve"); it.text = f" {instr} "
        fld2 = OxmlElement("w:fldChar"); fld2.set(qn("w:fldCharType"), "end")
        r = p.add_run(); set_run_font(r, size=9)
        r._r.append(fld1); r._r.append(it); r._r.append(fld2)
        if instr == "PAGE":
            rmid = p.add_run(" of "); set_run_font(rmid, size=9)


# ---------------------------------------------------------------- table helpers
def set_cell_borders(cell, sz=4, color="000000"):
    tcPr = cell._tc.get_or_add_tcPr()
    tcBorders = tcPr.find(qn("w:tcBorders"))
    if tcBorders is None:
        tcBorders = OxmlElement("w:tcBorders")
        tcPr.append(tcBorders)
    for edge in ("top", "left", "bottom", "right"):
        el = tcBorders.find(qn("w:" + edge))
        if el is None:
            el = OxmlElement("w:" + edge)
            tcBorders.append(el)
        el.set(qn("w:val"), "single")
        el.set(qn("w:sz"), str(sz))
        el.set(qn("w:space"), "0")
        el.set(qn("w:color"), color)


def set_cell_shading(cell, fill="F2F2F2"):
    tcPr = cell._tc.get_or_add_tcPr()
    shd = OxmlElement("w:shd")
    shd.set(qn("w:val"), "clear")
    shd.set(qn("w:color"), "auto")
    shd.set(qn("w:fill"), fill)
    tcPr.append(shd)


def set_row_cant_split(row):
    trPr = row._tr.get_or_add_trPr()
    trPr.append(OxmlElement("w:cantSplit"))


def set_row_header(row):
    trPr = row._tr.get_or_add_trPr()
    el = OxmlElement("w:tblHeader")
    el.set(qn("w:val"), "true")
    trPr.append(el)


def set_cell_margins(table, top=20, bottom=20, left=40, right=40):
    tblPr = table._tbl.tblPr
    mar = OxmlElement("w:tblCellMar")
    for k, v in (("top", top), ("left", left), ("bottom", bottom), ("right", right)):
        el = OxmlElement("w:" + k)
        el.set(qn("w:w"), str(v))
        el.set(qn("w:type"), "dxa")
        mar.append(el)
    tblPr.append(mar)


def set_col_widths(table, widths_cm):
    table.autofit = False
    tblPr = table._tbl.tblPr
    layout = OxmlElement("w:tblLayout")
    layout.set(qn("w:type"), "fixed")
    tblPr.append(layout)
    for row in table.rows:
        for idx, w in enumerate(widths_cm):
            if idx >= len(row.cells):
                break
            cell = row.cells[idx]
            cell.width = Cm(w)
            tcPr = cell._tc.get_or_add_tcPr()
            tcW = tcPr.find(qn("w:tcW"))
            if tcW is None:
                tcW = OxmlElement("w:tcW")
                tcPr.append(tcW)
            tcW.set(qn("w:w"), str(int(w * 567)))
            tcW.set(qn("w:type"), "dxa")


def parse_alignment(sep_line):
    cells = [c.strip() for c in sep_line.strip().strip("|").split("|")]
    out = []
    for c in cells:
        if c.startswith(":") and c.endswith(":"):
            out.append(WD_ALIGN_PARAGRAPH.CENTER)
        elif c.endswith(":"):
            out.append(WD_ALIGN_PARAGRAPH.RIGHT)
        else:
            out.append(WD_ALIGN_PARAGRAPH.LEFT)
    return out


def split_row(line):
    s = line.strip()
    if s.startswith("|") and s.endswith("|"):
        s = s[1:-1]
    return [c.strip() for c in s.split("|")]


def add_md_table(doc, raw_lines, widths_cm, cell_pt=SMALL_PT):
    rows_raw = [split_row(ln) for ln in raw_lines]
    header = rows_raw[0]
    aligns = parse_alignment(raw_lines[1])
    body = rows_raw[2:]
    ncol = len(header)
    for r in body:
        if len(r) != ncol:
            raise ValueError(f"table column mismatch ({len(r)} != {ncol}): {r}")
    table = doc.add_table(rows=1 + len(body), cols=ncol)
    table.style = "Table Grid"
    table.alignment = WD_TABLE_ALIGNMENT.CENTER
    set_cell_margins(table, top=15, bottom=15, left=30, right=30)
    hdr = table.rows[0]
    set_row_header(hdr)
    set_row_cant_split(hdr)
    for j, txt in enumerate(header):
        cell = hdr.cells[j]
        cell.text = ""
        p = cell.paragraphs[0]
        p.alignment = WD_ALIGN_PARAGRAPH.CENTER
        p.paragraph_format.space_before = Pt(0)
        p.paragraph_format.space_after = Pt(0)
        p.paragraph_format.line_spacing = 1.0
        add_rich_text(p, txt, size=cell_pt, base_bold=True)
        set_cell_borders(cell)
        set_cell_shading(cell)
    for i, row_vals in enumerate(body, start=1):
        row = table.rows[i]
        set_row_cant_split(row)
        for j, txt in enumerate(row_vals):
            cell = row.cells[j]
            cell.text = ""
            p = cell.paragraphs[0]
            p.alignment = aligns[j] if j < len(aligns) else WD_ALIGN_PARAGRAPH.LEFT
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.0
            add_rich_text(p, txt, size=cell_pt)
            set_cell_borders(cell)
    set_col_widths(table, widths_cm)
    return table


def page_setup(doc, landscape=False, margins=(2.2, 2.2, 2.2, 2.2)):
    sec = doc.sections[0]
    if landscape:
        sec.orientation = WD_ORIENT.LANDSCAPE
        sec.page_width = Cm(29.7)
        sec.page_height = Cm(21.0)
    else:
        sec.orientation = WD_ORIENT.PORTRAIT
        sec.page_width = Cm(21.0)
        sec.page_height = Cm(29.7)
    sec.top_margin = Cm(margins[0])
    sec.bottom_margin = Cm(margins[1])
    sec.left_margin = Cm(margins[2])
    sec.right_margin = Cm(margins[3])
    st = doc.styles["Normal"]
    st.font.name = FONT
    st.font.size = Pt(BODY_PT)
    return sec


def convert_to_pdf(src: Path, dst: Path):
    word = win32.DispatchEx("Word.Application")
    word.Visible = False
    word.DisplayAlerts = 0
    try:
        d = word.Documents.Open(str(src), ReadOnly=True, AddToRecentFiles=False)
        d.ExportAsFixedFormat(str(dst), 17)
        pages = d.ComputeStatistics(2)
        d.Close(False)
    finally:
        word.Quit()
    return int(pages)


# ---------------------------------------------------------------- dumps
def dump_docx_text(path: Path):
    dd = Document(str(path))
    paras = [p.text for p in dd.paragraphs]
    cells = [[c.text.strip() for c in row.cells] for t in dd.tables for row in t.rows]
    return dd, paras, cells


def dump_pdf_text(path: Path):
    import pymupdf
    d = pymupdf.open(str(path))
    pages = [pg.get_text() for pg in d]
    n = len(d)
    d.close()
    txt_raw = "\n".join(pages)
    txt = re.sub(r"Page \d+ of \d+", "", txt_raw)
    page_map = []
    for i, pg in enumerate(pages, 1):
        t = re.sub(r"Page \d+ of \d+", "", pg)
        t = re.sub(r"\s+", " ", t).strip()
        page_map.append({"page": i, "chars": len(t), "head": t[:120]})
    return txt, n, page_map


# ---------------------------------------------------------------- main manuscript
MAIN_SECTIONS = ["Abstract", "Learning Outcomes", "Introduction", "Methods", "Results",
                 "Discussion", "Conclusions", "Limitations", "References", "Figure legends"]
NEW_PAGE_SECTIONS = {"References"}


def parse_md_sections(text: str):
    lines = text.splitlines()
    title = None
    sections = {}
    current = None
    buf = []

    def flush():
        nonlocal buf
        if buf:
            if current is None:
                sections.setdefault("_meta", []).append(("p", " ".join(buf)))
            else:
                sections[current].append(("p", " ".join(buf)))
            buf = []

    i = 0
    n = len(lines)
    while i < n:
        s = lines[i].strip()
        if not s:
            flush(); i += 1; continue
        if s.startswith("# "):
            flush(); title = s[2:].strip(); i += 1; continue
        if s.startswith("## "):
            flush(); current = s[3:].strip(); sections.setdefault(current, []); i += 1; continue
        if s.startswith("### "):
            flush(); sections[current].append(("h3", s[4:].strip())); i += 1; continue
        if s.startswith("|"):
            flush()
            tbl = []
            while i < n and lines[i].strip().startswith("|"):
                tbl.append(lines[i].strip()); i += 1
            sections[current].append(("table", tbl)); continue
        if s.startswith("- "):
            flush(); sections[current].append(("bullet", s[2:].strip())); i += 1; continue
        if re.match(r"^\d+\.\s", s):
            flush(); sections[current].append(("ref", s)); i += 1; continue
        buf.append(s); i += 1
    flush()
    return title, sections


def build_main_docx(out_docx: Path):
    src = ROOT / S_FILES["manuscript"]
    text = src.read_text(encoding="utf-8")
    title, sections = parse_md_sections(text)
    doc = Document()
    sec = page_setup(doc, landscape=False, margins=(2.2, 2.2, 2.2, 2.2))
    add_page_number_footer(sec)
    paragraph(doc, title, size=14, bold=True, before=0, after=10, line=1.1, keep_next=True)
    first = True
    for name in MAIN_SECTIONS:
        if name not in sections:
            raise KeyError(f"missing section {name}")
        pbb = name in NEW_PAGE_SECTIONS
        paragraph(doc, name, size=12.5, bold=True, before=(0 if pbb else 14), after=6,
                  line=1.05, keep_next=True, page_break_before=pbb)
        for kind, val in sections[name]:
            if kind == "h3":
                paragraph(doc, val, size=11.5, bold=True, before=7, after=2, line=1.05,
                          keep_next=True)
            elif kind == "bullet":
                paragraph(doc, "• " + val, size=11.5, before=0, after=4, line=1.2,
                          left_indent=0.7, hanging=0.45, align=WD_ALIGN_PARAGRAPH.LEFT)
            elif kind == "ref":
                paragraph(doc, val, size=REF_PT, before=0, after=0, line=2.0,
                          left_indent=0.6, hanging=0.6, align=WD_ALIGN_PARAGRAPH.LEFT,
                          keep_together=False)
            elif kind == "p":
                is_fig = val.startswith("**Figure ")
                is_sdc = val.startswith("**List of Supplemental")
                if name == "Figure legends":
                    paragraph(doc, val, size=10.5, before=(8 if is_sdc else 2),
                              after=(4 if is_sdc else 6), line=1.15,
                              keep_next=is_sdc)
                else:
                    paragraph(doc, val, size=BODY_PT, before=0, after=5, line=1.22,
                              align=WD_ALIGN_PARAGRAPH.LEFT)
            elif kind == "table":
                raise ValueError("main manuscript must not contain embedded tables")
            else:
                raise ValueError(kind)
    expected = set(MAIN_SECTIONS)
    extra = set(sections) - expected
    if extra:
        raise ValueError(f"unhandled sections: {extra}")
    cp = doc.core_properties
    cp.title = title
    cp.author = "Chengxuan Wang"
    cp.subject = "Journal of Occupational and Environmental Medicine Original Article submission"
    cp.keywords = ("occupational mortality; proportionate mortality ratio; age-adjusted mortality rate; "
                   "surveillance; data quality; United States")
    doc.save(str(out_docx))
    return title, sections


# ---------------------------------------------------------------- generic markdown doc
def build_rich_md_docx(src: Path, out_docx: Path, title_meta: str):
    """Title Page / Clinical Relevance: headings (#, ##) + paragraphs with **bold** labels."""
    lines = src.read_text(encoding="utf-8").splitlines()
    doc = Document()
    sec = page_setup(doc, landscape=False, margins=(2.0, 2.0, 2.0, 2.0))
    add_page_number_footer(sec)
    buf = []

    def flush():
        nonlocal buf
        if buf:
            paragraph(doc, " ".join(buf), size=10.5, before=0, after=4, line=1.12,
                      align=WD_ALIGN_PARAGRAPH.LEFT)
            buf = []

    for ln in lines:
        s = ln.strip()
        if not s:
            flush(); continue
        if s.startswith("# "):
            flush()
            paragraph(doc, s[2:].strip(), size=14, bold=True, before=0, after=8, line=1.05,
                      keep_next=True)
        elif s.startswith("## "):
            flush()
            paragraph(doc, s[3:].strip(), size=12, bold=True, before=8, after=4, line=1.05,
                      keep_next=True)
        else:
            buf.append(s)
    flush()
    cp = doc.core_properties
    cp.author = "Chengxuan Wang"
    cp.title = title_meta
    doc.save(str(out_docx))


# ---------------------------------------------------------------- entity table docs
def build_entity_table_docx(src: Path, out_docx: Path, widths_cm, landscape=False,
                            cell_pt=8.0, margins=(1.8, 1.8, 1.8, 1.8)):
    lines = src.read_text(encoding="utf-8").splitlines()
    doc = Document()
    sec = page_setup(doc, landscape=landscape, margins=margins)
    add_page_number_footer(sec)
    i = 0
    n = len(lines)
    n_tables = 0
    while i < n:
        s = lines[i].strip()
        if not s:
            i += 1; continue
        if s.startswith("|"):
            block = []
            while i < n and lines[i].strip().startswith("|"):
                block.append(lines[i].strip()); i += 1
            add_md_table(doc, block, widths_cm, cell_pt=cell_pt)
            n_tables += 1
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.0
            r = p.add_run(""); set_run_font(r, size=4)
            continue
        if s.startswith("**Table "):
            paragraph(doc, s, size=11, before=0, after=5, line=1.1, keep_next=True)
        elif s.startswith("Note."):
            paragraph(doc, s, size=9, before=5, after=4, line=1.1)
        else:
            paragraph(doc, s, size=10.5, before=0, after=5, line=1.15)
        i += 1
    cp = doc.core_properties
    cp.author = "Chengxuan Wang"
    cp.title = src.stem
    doc.save(str(out_docx))
    return n_tables


CHECKS_APPENDIX_TABLES = []  # validated in main against the markdown


def build_appendix_docx(out_docx: Path):
    src = ROOT / S_FILES["appendix"]
    lines = src.read_text(encoding="utf-8").splitlines()
    doc = Document()
    sec = page_setup(doc, landscape=True, margins=(1.4, 1.4, 1.4, 1.4))
    add_page_number_footer(sec)
    # 11 tables in source order; widths sum ~26.6 cm (available 26.9)
    width_sets = [
        [1.0, 11.2, 1.55, 1.55, 1.55, 1.55, 1.55, 6.65],           # A1 (8)
        [0.9, 5.9, 1.65, 1.65, 1.65, 1.65, 1.65, 1.65, 1.65, 1.65, 1.65, 1.65, 1.65, 1.65],  # A2 (14)
        [1.5, 6.0, 3.2, 1.3, 2.0, 2.0, 2.4, 8.2],                   # A3 (8)
        [2.8, 1.8, 1.3, 2.6, 3.6, 14.5],                            # A4 (6)
        [1.6, 3.8, 1.5, 1.8, 2.0, 5.8, 5.6, 4.5],                   # A5.1 (8)
        [4.4, 2.5, 2.3, 2.2, 2.6, 2.4, 2.4, 2.2, 2.6, 2.9],         # A5.2 (10)
        [5.2, 4.2, 17.2],                                            # A6.1 (3)
        [1.3, 1.0, 8.0, 1.8, 1.8, 2.2, 10.5],                       # A6.2 (7)
        [2.0, 13.0, 11.6],                                           # A6.3 (3)
        [0.9, 5.2, 2.8, 1.7, 1.7, 1.7, 1.7, 5.4, 5.4],              # A7 (9)
        [0.9, 8.5, 5.2, 5.2, 3.6, 3.2],                             # A8 (6)
    ]
    i = 0
    n = len(lines)
    tcount = 0
    while i < n:
        s = lines[i].strip()
        if not s:
            i += 1; continue
        if s.startswith("|"):
            block = []
            while i < n and lines[i].strip().startswith("|"):
                block.append(lines[i].strip()); i += 1
            widths = width_sets[tcount]
            ncol = len(split_row(block[0]))
            if len(widths) != ncol:
                raise ValueError(f"appendix table {tcount + 1}: widths {len(widths)} != cols {ncol}")
            add_md_table(doc, block, widths, cell_pt=7.5)
            tcount += 1
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.0
            r = p.add_run(""); set_run_font(r, size=4)
            continue
        if s.startswith("# "):
            paragraph(doc, s[2:].strip(), size=14, bold=True, before=0, after=4, line=1.05,
                      keep_next=True)
        elif s.startswith("## "):
            paragraph(doc, s[3:].strip(), size=11, bold=True, before=2, after=8, line=1.1,
                      keep_next=True)
        elif s.startswith("### "):
            pbb = s[4:].strip().startswith("Table A4.")
            paragraph(doc, s[4:].strip(), size=10, bold=True, before=(0 if pbb else 10), after=4,
                      line=1.05, keep_next=True, page_break_before=pbb)
        elif s.startswith("**") and s.endswith("**") and len(s) > 4:
            paragraph(doc, s[2:-2], size=9.5, bold=True, before=6, after=3, line=1.05,
                      keep_next=True)
        elif s.startswith("Note."):
            paragraph(doc, s, size=7.5, before=4, after=8, line=1.1)
        elif s.startswith("**Manuscript:**"):
            paragraph(doc, s, size=8, before=0, after=6, line=1.1)
        else:
            paragraph(doc, s, size=9, before=0, after=5, line=1.15)
        i += 1
    cp = doc.core_properties
    cp.author = "Chengxuan Wang"
    cp.title = "Supplementary Appendix (SDC 2) - Manuscript_en_v1_JOEM"
    doc.save(str(out_docx))
    return tcount


# ---------------------------------------------------------------- STROBE SDC 1
def build_strobe_docx(out_docx: Path):
    src = ROOT / S_FILES["strobe"]
    text = src.read_text(encoding="utf-8-sig")
    lines = text.splitlines()
    doc = Document()
    sec = page_setup(doc, landscape=False, margins=(1.5, 1.5, 1.6, 1.6))
    add_page_number_footer(sec)
    st = doc.styles["Normal"]
    st.font.name = FONT
    st.font.size = Pt(9.0)

    def para(text, size=9.0, bold=False, italic=False, after=4, before=0, line=1.08,
             align=WD_ALIGN_PARAGRAPH.LEFT, page_break_before=False):
        p = doc.add_paragraph()
        p.alignment = align
        pf = p.paragraph_format
        pf.space_before = Pt(before)
        pf.space_after = Pt(after)
        pf.line_spacing = line
        pf.page_break_before = page_break_before
        text = text.replace("`", "")
        if text.startswith("**") and text.endswith("**") and len(text) > 4:
            add_rich_text(p, text, size=size, base_bold=True, base_italic=italic)
        else:
            add_rich_text(p, text, size=size, base_bold=bold, base_italic=italic)
        return p

    i = 0
    n = len(lines)
    table_idx = 0
    while i < n:
        s = lines[i].strip()
        if not s:
            i += 1; continue
        if s.startswith("# "):
            para(s[2:].strip(), size=14, bold=True, after=6, line=1.05); i += 1; continue
        if s.startswith("## "):
            htxt = s[3:].strip()
            para(htxt, size=12, bold=True, after=4, before=(0 if htxt == "Summary" else 10),
                 line=1.05, page_break_before=(htxt == "Summary")); i += 1; continue
        if s.startswith(">"):
            body = s.lstrip(">").strip()
            if body:
                para(body, size=8.0, italic=True, after=2, line=1.0,
                     align=WD_ALIGN_PARAGRAPH.JUSTIFY)
            i += 1; continue
        if s.startswith("|"):
            block = []
            while i < n and lines[i].strip().startswith("|"):
                block.append(lines[i].strip()); i += 1
            rows_raw = [split_row(ln) for ln in block]
            rows_raw = [r for r in rows_raw if not all(
                re.fullmatch(r":?-{2,}:?", c or "-") or set(c) <= set("-: ") for c in r)]
            ncol = max(len(r) for r in rows_raw)
            table = doc.add_table(rows=len(rows_raw), cols=ncol)
            table.alignment = WD_TABLE_ALIGNMENT.CENTER
            tblPr = table._tbl.tblPr
            b = OxmlElement("w:tblBorders")
            for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
                el = OxmlElement("w:" + edge)
                el.set(qn("w:val"), "single"); el.set(qn("w:sz"), "4")
                el.set(qn("w:space"), "0"); el.set(qn("w:color"), "808080")
                b.append(el)
            tblPr.append(b)
            widths = [0.9, 3.6, 2.6, 1.6, 9.1] if table_idx == 0 else [17.4 / ncol] * ncol
            for ri, r in enumerate(rows_raw):
                for ci in range(ncol):
                    cell = table.cell(ri, ci)
                    cell.text = ""
                    p = cell.paragraphs[0]
                    p.paragraph_format.space_before = Pt(0.4)
                    p.paragraph_format.space_after = Pt(0.4)
                    p.paragraph_format.line_spacing = 1.0
                    val = (r[ci] if ci < len(r) else "").replace("`", "")
                    if ri == 0:
                        add_rich_text(p, val, size=8.0, base_bold=True)
                        set_cell_shading(cell, "E7E6E6")
                    else:
                        add_rich_text(p, val, size=7.5)
                    set_cell_borders(cell, sz=4, color="808080")
            set_col_widths(table, widths)
            set_row_header(table.rows[0])
            for row in table.rows:
                set_row_cant_split(row)
            table_idx += 1
            para("", size=2, after=0)
            continue
        para(s, size=9, after=4, align=WD_ALIGN_PARAGRAPH.JUSTIFY)
        i += 1
    cp = doc.core_properties
    cp.author = "Chengxuan Wang"
    cp.title = "STROBE checklist - Manuscript_en_v1_JOEM"
    doc.save(str(out_docx))
    return table_idx


# ---------------------------------------------------------------- text transforms for parity
def md_line_to_visible(s: str):
    s = s.strip()
    if s.startswith("# "):
        s = s[2:]
    elif s.startswith("### "):
        s = s[4:]
    elif s.startswith("## "):
        s = s[3:]
    elif s.startswith("- "):
        s = s[2:]
    if s.startswith(">"):
        s = s.lstrip(">").strip()
    s = s.replace("**", "").replace("`", "")
    s = re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", r"\1", s)
    return s


def md_substantive_lines(src: Path):
    out = []
    for ln in src.read_text(encoding="utf-8").splitlines():
        s = ln.strip()
        if not s or s.startswith("|"):
            continue
        out.append(md_line_to_visible(s))
    return out


def md_tables_all(src: Path, encoding="utf-8"):
    """Return list of tables as list-of-rows (header + body, separator dropped), cells raw."""
    lines = src.read_text(encoding=encoding).splitlines()
    tables = []
    i = 0
    while i < len(lines):
        if lines[i].strip().startswith("|"):
            block = []
            while i < len(lines) and lines[i].strip().startswith("|"):
                block.append(lines[i].strip()); i += 1
            rows = [split_row(ln) for ln in block]
            rows = [r for r in rows if not all(
                re.fullmatch(r":?-{2,}:?", c or "-") or set(c) <= set("-: ") for c in r)]
            tables.append(rows)
        else:
            i += 1
    return tables


def check_pdf_lines(name, src: Path, pdf_txt: str, problems, results):
    visible = md_substantive_lines(src)
    ptxt = nows(pdf_txt)
    missing = [v[:100] for v in visible if nows(v) not in ptxt]
    results.append({"file": name, "lines_checked": len(visible), "lines_missing": len(missing),
                    "missing_sample": missing[:10]})
    if missing:
        problems.append(f"{name}: {len(missing)} source lines missing from PDF text")


def check_tables(name, src: Path, pdf_txt: str, problems, results, encoding="utf-8"):
    tables = md_tables_all(src, encoding=encoding)
    ptxt = nows(pdf_txt)
    checked = 0
    missing = []
    for t in tables:
        for row in t:
            for cell in row:
                vis = cell.replace("**", "")
                vis = re.sub(r"\[([^\]]+)\]\((https?://[^)]+)\)", r"\1", vis)
                checked += 1
                if nows(vis) and nows(vis) not in ptxt:
                    missing.append(vis[:80])
    results.append({"file": name, "tables": len(tables), "cells_checked": checked,
                    "cells_missing": len(missing), "missing_sample": missing[:10]})
    if missing:
        problems.append(f"{name}: {len(missing)} table cells missing from PDF text")


# ---------------------------------------------------------------- main
def main():
    problems = []
    src_before = {k: sha256(ROOT / v) for k, v in S_FILES.items()}
    for k, exp in EXPECTED_SHA.items():
        if src_before[k] != exp:
            raise SystemExit(f"frozen source changed: {k} {src_before[k]} != {exp}")

    outputs = {}

    # 1) main manuscript
    main_docx = ROOT / "JOEM_Submission_Manuscript_v1.docx"
    main_pdf = ROOT / "JOEM_Submission_Manuscript_v1.pdf"
    title, sections = build_main_docx(main_docx)
    outputs["main"] = {"docx": main_docx, "pdf": main_pdf}

    # 2) title page
    tp_docx = ROOT / "JOEM_Title_Page_v1.docx"
    tp_pdf = ROOT / "JOEM_Title_Page_v1.pdf"
    build_rich_md_docx(ROOT / S_FILES["title_page"], tp_docx, "Title Page - JOEM submission")
    outputs["title_page"] = {"docx": tp_docx, "pdf": tp_pdf}

    # 3) clinical relevance
    cl_docx = ROOT / "JOEM_Clinical_Relevance_v1.docx"
    cl_pdf = ROOT / "JOEM_Clinical_Relevance_v1.pdf"
    build_rich_md_docx(ROOT / S_FILES["clinical"], cl_docx, "Clinical Relevance - JOEM submission")
    outputs["clinical"] = {"docx": cl_docx, "pdf": cl_pdf}

    # 4) tables
    table_specs = {
        "table1": ("JOEM_Table1_v1", [7.6, 4.5, 4.5], False),
        "table2": ("JOEM_Table2_v1", [7.0, 4.8, 4.8], False),
        "table3": ("JOEM_Table3_v1", [4.6, 4.7, 2.9, 1.8, 3.3, 1.8, 3.7, 3.2], True),
    }
    for key, (stem, widths, land) in table_specs.items():
        dx = ROOT / f"{stem}.docx"
        px = ROOT / f"{stem}.pdf"
        ntab = build_entity_table_docx(ROOT / S_FILES[key], dx, widths, landscape=land,
                                       cell_pt=8.0, margins=(1.8, 1.8, 1.8, 1.8))
        if ntab != 1:
            problems.append(f"{key}: expected 1 table, got {ntab}")
        outputs[key] = {"docx": dx, "pdf": px}

    # 5) appendix SDC 2
    ap_docx = ROOT / "JOEM_Appendix_SDC2_v1.docx"
    ap_pdf = ROOT / "JOEM_Appendix_SDC2_v1.pdf"
    ap_tables = build_appendix_docx(ap_docx)
    if ap_tables != 11:
        problems.append(f"appendix: expected 11 tables, got {ap_tables}")
    outputs["appendix"] = {"docx": ap_docx, "pdf": ap_pdf, "tables": ap_tables}

    # 6) STROBE SDC 1
    st_docx = ROOT / "JOEM_STROBE_SDC1_v1.docx"
    st_pdf = ROOT / "JOEM_STROBE_SDC1_v1.pdf"
    st_tables = build_strobe_docx(st_docx)
    if st_tables != 2:
        problems.append(f"strobe: expected 2 tables, got {st_tables}")
    outputs["strobe"] = {"docx": st_docx, "pdf": st_pdf, "tables": st_tables}

    # convert all to PDF
    pdf_info = {}
    for key, o in outputs.items():
        pages = convert_to_pdf(o["docx"], o["pdf"])
        pdf_info[key] = pages

    # ---- verification
    meta_files = {}
    parity_results = []
    pdf_texts = {}
    for key, o in outputs.items():
        txt, n_pages, page_map = dump_pdf_text(o["pdf"])
        pdf_texts[key] = txt
        dd, paras, cells = dump_docx_text(o["docx"])
        meta_files[key] = {
            "docx": str(o["docx"]), "docx_bytes": o["docx"].stat().st_size,
            "docx_sha256": sha256(o["docx"]),
            "pdf": str(o["pdf"]), "pdf_bytes": o["pdf"].stat().st_size,
            "pdf_sha256": sha256(o["pdf"]),
            "pdf_pages": n_pages,
            "docx_tables": len(dd.tables),
            "docx_table_shapes": [(len(t.rows), len(t.columns)) for t in dd.tables],
            "page_map": page_map,
        }

    # parity checks
    check_pdf_lines("manuscript", ROOT / S_FILES["manuscript"], pdf_texts["main"], problems, parity_results)
    check_pdf_lines("title_page", ROOT / S_FILES["title_page"], pdf_texts["title_page"], problems, parity_results)
    check_pdf_lines("clinical", ROOT / S_FILES["clinical"], pdf_texts["clinical"], problems, parity_results)
    check_tables("table1", ROOT / S_FILES["table1"], pdf_texts["table1"], problems, parity_results)
    check_tables("table2", ROOT / S_FILES["table2"], pdf_texts["table2"], problems, parity_results)
    check_tables("table3", ROOT / S_FILES["table3"], pdf_texts["table3"], problems, parity_results)
    check_pdf_lines("appendix", ROOT / S_FILES["appendix"], pdf_texts["appendix"], problems, parity_results)
    check_tables("appendix", ROOT / S_FILES["appendix"], pdf_texts["appendix"], problems, parity_results)
    check_pdf_lines("strobe", ROOT / S_FILES["strobe"], pdf_texts["strobe"], problems, parity_results)
    check_tables("strobe", ROOT / S_FILES["strobe"], pdf_texts["strobe"], problems, parity_results, encoding="utf-8-sig")

    # structural checks
    struct = []
    dd_main, paras_main, cells_main = dump_docx_text(main_docx)
    full_main = "\n".join(paras_main)

    # abstract word count
    a_start = paras_main.index("Abstract")
    a_end = paras_main.index("Learning Outcomes")
    abs_paras = paras_main[a_start + 1:a_end]
    abs_body = [p for p in abs_paras if not p.startswith("Keywords:")]
    abstract_words = sum(len(p.split()) for p in abs_body)
    kw_line = [p for p in abs_paras if p.startswith("Keywords:")][0]
    n_kw = len(kw_line.split(":", 1)[1].split(";"))
    struct.append({"name": "abstract_words_le_135", "pass": abstract_words <= 135,
                   "detail": abstract_words})
    struct.append({"name": "keywords_5_to_7", "pass": 5 <= n_kw <= 7, "detail": n_kw})

    # learning outcomes
    lo_start = paras_main.index("Learning Outcomes")
    lo_end = paras_main.index("Introduction")
    bullets = [p for p in paras_main[lo_start + 1:lo_end] if p.startswith("•")]
    struct.append({"name": "learning_outcomes_2_to_3", "pass": 2 <= len(bullets) <= 3,
                   "detail": len(bullets)})

    # refs
    ref_paras = [p for p in paras_main if re.match(r"^\d+\.\s", p)]
    ref_nums = [int(re.match(r"^(\d+)\.", p).group(1)) for p in ref_paras]
    struct.append({"name": "refs_1_to_26", "pass": ref_nums == list(range(1, 27)),
                   "detail": len(ref_paras)})

    # main docx must have no tables
    struct.append({"name": "main_no_embedded_tables", "pass": len(dd_main.tables) == 0,
                   "detail": len(dd_main.tables)})

    # blinding
    forbidden = ["Chengxuan", "cumt.edu.cn", "China University of Mining", "0009-0002-9609-2968", "ORCID"]
    hit = [w for w in forbidden if w.lower() in full_main.lower()]
    struct.append({"name": "main_blinded", "pass": not hit, "detail": hit})

    # DOIs hyperlinked
    xml = dd_main.element.xml
    n_links = xml.count("<w:hyperlink")
    n_doi = (ROOT / S_FILES["manuscript"]).read_text(encoding="utf-8").count("](https://doi.org/")
    struct.append({"name": "doi_hyperlinks", "pass": n_links >= n_doi and n_links >= 24,
                   "detail": {"hyperlinks": n_links, "doi_links_in_source": n_doi}})

    # markdown residue
    residue_tokens = ["**", "## ", "`", "](http"]
    residues = []
    for key, o in outputs.items():
        dd, paras, cells = dump_docx_text(o["docx"])
        txt = "\n".join(paras) + "\n" + "\n".join("\t".join(r) for r in cells)
        for tok in residue_tokens:
            if tok in txt:
                residues.append((key, tok))
    struct.append({"name": "no_markdown_residue", "pass": not residues, "detail": residues})

    # title page fields
    dd_tp, paras_tp, _ = dump_docx_text(tp_docx)
    tp_text = "\n".join(paras_tp)
    tp_required = ["Running Head", "Chengxuan", "16263597@cumt.edu.cn", "0009-0002-9609-2968",
                   "STROBE", "Use of AI", "Conflict of Interest", "Funding",
                   "Word count", "Display items"]
    tp_missing = [w for w in tp_required if w not in tp_text]
    rh = [p for p in paras_tp if p.startswith("Running Head:")][0].split(":", 1)[1].strip()
    struct.append({"name": "title_page_fields", "pass": not tp_missing and len(rh) <= 50,
                   "detail": {"missing": tp_missing, "running_head_chars": len(rh)}})

    # clinical relevance word count
    dd_cl, paras_cl, _ = dump_docx_text(cl_docx)
    cl_words = sum(len(p.split()) for p in paras_cl if p.strip() and p.strip() != "Clinical Relevance")
    struct.append({"name": "clinical_relevance_le_50_words", "pass": cl_words <= 50,
                   "detail": cl_words})

    # table shapes match markdown
    shape_ok = True
    shape_detail = {}
    for key in ["table1", "table2", "table3"]:
        dd_t, _, _ = dump_docx_text(outputs[key]["docx"])
        md_t = md_tables_all(ROOT / S_FILES[key])
        exp_shape = (len(md_t[0]), len(md_t[0][0]))
        got_shape = (len(dd_t.tables[0].rows), len(dd_t.tables[0].columns))
        shape_detail[key] = {"expected": exp_shape, "got": got_shape}
        shape_ok = shape_ok and exp_shape == got_shape
    struct.append({"name": "table_shapes_match_source", "pass": shape_ok, "detail": shape_detail})

    # appendix / strobe table counts
    struct.append({"name": "appendix_11_tables", "pass": ap_tables == 11, "detail": ap_tables})
    struct.append({"name": "strobe_2_tables", "pass": st_tables == 2, "detail": st_tables})

    # source hashes unchanged
    src_after = {k: sha256(ROOT / v) for k, v in S_FILES.items()}
    struct.append({"name": "source_hash_unchanged", "pass": src_before == src_after,
                   "detail": {k: src_after[k] for k in S_FILES}})

    struct_fail = [c for c in struct if not c["pass"]]
    if struct_fail:
        problems.append("structure checks failed: " + ", ".join(c["name"] for c in struct_fail))

    out_meta = {
        "generated": datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "sources": {k: {"path": str(ROOT / v), "bytes": (ROOT / v).stat().st_size,
                        "sha256": src_before[k]} for k, v in S_FILES.items()},
        "outputs": meta_files,
        "pdf_word_pages": pdf_info,
        "parity": parity_results,
        "structure_checks": struct,
        "problems": problems,
        "all_pass": not problems and not struct_fail,
    }
    META_JSON.write_text(json.dumps(out_meta, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

    summary = {
        "ok": out_meta["all_pass"],
        "pages": pdf_info,
        "parity": [(r["file"], r["lines_checked"] if "lines_checked" in r else r.get("cells_checked"),
                    r["lines_missing"] if "lines_missing" in r else r.get("cells_missing"))
                   for r in parity_results],
        "struct": [(c["name"], c["pass"], c["detail"]) for c in struct],
        "problems": problems,
    }
    print(json.dumps(summary, ensure_ascii=False, indent=1))
    return 0 if out_meta["all_pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
