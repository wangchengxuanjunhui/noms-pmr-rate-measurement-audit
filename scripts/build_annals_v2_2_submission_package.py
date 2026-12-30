# -*- coding: utf-8 -*-
"""Build the Annals of Epidemiology v2.2 (sole-author) submission package for retreat lane R-05 (2026-12-31).

Derived from build_annals_v2_1_submission_package.py; all version pointers and frozen source hashes
reflect the 2026-12-31 sole-author revision (Chengxuan Wang sole author and corresponding author).

Outputs into 阶段3-B-职业死亡测量审计/投稿包_Annals_v2.2/ :
  Manuscript_en_v2.2_Annals.docx (single Word file for refereeing; content identical to Gate A proof v2.2,
      document metadata refreshed)
  Title_Page_Annals_v2.2_2026-12-31.docx
  Cover_Letter_Annals_v2.2_2026-12-31.docx
  Highlights_Annals_v2.2_2026-12-31.docx
  Table1_Annals_v2.2.docx .. Table3_Annals_v2.2.docx (editable Word tables)
  Figure1.tif .. Figure3.tif (copies of the 1200 dpi source TIFFs)
  Supplementary_Appendix_Annals_v2.2_2026-12-31.docx (Tables A1-A8)
  Supplementary_Table_A9_Annals_v2.docx
  STROBE_checklist_en_v2.2_Annals.docx
  UPLOAD_MANIFEST.json
"""
import hashlib
import importlib.util
import io
import json
import re
import shutil
import sys
import zipfile
from datetime import datetime
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

WS = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
ROOT = WS / "论文流水线"
STAGE3 = ROOT / "阶段3-B-职业死亡测量审计"
R05 = ROOT / "_src" / "round020_noms" / "retreat_r05"
PKG = STAGE3 / "投稿包_Annals_v2.2"
OLD_DIR = ROOT / "_src" / "round020_noms" / "a_lane_stage6_20261227" / "joem_submission_v1"

MS = STAGE3 / "Manuscript_en_v2.2_Annals.md"
MS_SHA = "d1754a63ff693455dfca6cf0477d3b0df7d3e83a764936212220eb498342411a"
V21 = STAGE3 / "Manuscript_en_v2.1_Annals.md"
V21_SHA = "c5cfb55529fe33124ceab2e940f791ad3e81242197997846bf9661ed6249a3f8"
V2 = STAGE3 / "Manuscript_en_v2_Annals.md"
V2_SHA = "4cec157d14aace8431df5e17bca8b437bcd8c67b19a18f64ffbc0db3cfe352c1"
PROOF_DOCX = STAGE3 / "GateA_proof_Manuscript_en_v2.2_Annals.docx"
PROOF_SHA = "b034cd2efbb36716664c0bc151e65010b97132f1ed03db844a2081b05f81d38c"
STROBE = STAGE3 / "STROBE_checklist_en_v2.2_Annals.md"
STROBE_SHA = "478c85e5dc6075d5287303eabc7e61c796c5fc70b355d2cb3516a9516c1d56fa"
TABLE_A9 = STAGE3 / "Supplementary_Table_A9_Annals_v2.md"
TABLE_A9_SHA = "cfd433a36071767061f7c585bfcb0fc459ba9716af405b861b155080f9837101"
APPENDIX_MD = STAGE3 / "Supplementary_Appendix_Annals_v2.2_2026-12-31.md"
APPENDIX_SHA = "4b4f4ab4b1dd33c24b2bf8387cd61fea822ff41ec13ee15c1bb608198538b0fd"
TITLE_MD = STAGE3 / "Title_Page_Annals_v2.2_2026-12-31.md"
TITLE_SHA = "379f63024973bdf0bb3281333b61716d80005277d982ee1c4af651a4f8cd60c8"
COVER_MD = STAGE3 / "Cover_Letter_Annals_v2.2_2026-12-31.md"
COVER_SHA = "4bb14be955b9dcb68e162c15eb8af5231d3587836f91806cda7da98e4b91d945"
HIGHLIGHTS_MD = STAGE3 / "Highlights_Annals_v2.2_2026-12-31.md"
HIGHLIGHTS_SHA = "31ed2e2d83cbb56132c74ff32b4cfff3cab8a474d8254bb3b15fd926d5519bcd"
FIG_DIR = STAGE3 / "figures_joem_1200"


def sha256(path: Path) -> str:
    return hashlib.sha256(path.read_bytes()).hexdigest()


# import helpers from the JOEM v1 builder (guarded by __main__)
spec = importlib.util.spec_from_file_location("bjsv1", OLD_DIR / "build_joem_submission_v1.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)
from docx import Document
from docx.enum.table import WD_TABLE_ALIGNMENT
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt


def doc_para(doc, text, size=11.0, bold=False, italic=False, after=4, before=0, line=1.1,
             align=WD_ALIGN_PARAGRAPH.LEFT, left_indent=None, hanging=None,
             keep_next=False, page_break_before=False):
    p = doc.add_paragraph()
    p.alignment = align
    pf = p.paragraph_format
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    pf.line_spacing = line
    if left_indent is not None:
        pf.left_indent = Cm(left_indent)
    if hanging is not None:
        pf.first_line_indent = Cm(-hanging)
    pf.keep_with_next = keep_next
    pf.page_break_before = page_break_before
    if text:
        t = text.replace("`", "")
        m.add_rich_text(p, t, size=size, base_bold=bold, base_italic=italic)
    return p


def new_doc(margins=(2.2, 2.2, 2.2, 2.2), landscape=False, footer=True, base_pt=11.0):
    doc = Document()
    sec = m.page_setup(doc, landscape=landscape, margins=margins)
    if footer:
        m.add_page_number_footer(sec)
    st = doc.styles["Normal"]
    st.font.name = m.FONT
    st.font.size = Pt(base_pt)
    return doc, sec


def rich_md_to_docx(md_path: Path, docx_path: Path, title: str, size=11.0,
                    margins=(2.2, 2.2, 2.2, 2.2), line=1.12, after=5):
    """Render the simple rich markdown used by the title page, cover letter and highlights."""
    doc, sec = new_doc(margins=margins, base_pt=size)
    lines = md_path.read_text(encoding="utf-8").splitlines()
    for raw in lines:
        s = raw.strip()
        if not s:
            continue
        if s.startswith("# "):
            doc_para(doc, s[2:].strip(), size=size + 5, bold=True, after=10, line=1.05, keep_next=True)
        elif s.startswith("## "):
            doc_para(doc, s[3:].strip(), size=size + 1, bold=True, before=8, after=4, line=1.05, keep_next=True)
        elif s.startswith("- "):
            doc_para(doc, "• " + s[2:].strip(), size=size, after=after, line=line, left_indent=0.5, hanging=0.35)
        elif s.startswith("> "):
            doc_para(doc, s[2:].strip(), size=size - 1, italic=True, after=3, line=1.05)
        else:
            doc_para(doc, s, size=size, after=after, line=line, align=WD_ALIGN_PARAGRAPH.LEFT)
    cp = doc.core_properties
    cp.title = title
    cp.author = ""
    cp.last_modified_by = ""
    cp.comments = ""
    doc.save(str(docx_path))
    return docx_path


# ---------------------------------------------------------------- tables from manuscript md
def parse_ms_tables():
    """Return dict {'Table 1': {caption, headers, aligns, rows, note}} parsed from the v2.2 md."""
    lines = MS.read_text(encoding="utf-8").splitlines()
    out = {}
    i = 0
    n = len(lines)
    while i < n:
        s = lines[i].strip()
        mt = re.match(r"^\*\*(Table [123]\. .+)\*\*$", s)
        if mt:
            cap = mt.group(1)
            j = i + 1
            while j < n and not lines[j].strip().startswith("|"):
                j += 1
            block = []
            while j < n and lines[j].strip().startswith("|"):
                block.append(lines[j].strip())
                j += 1
            note = ""
            while j < n and not lines[j].strip():
                j += 1
            if j < n and lines[j].strip().startswith("Note."):
                note = lines[j].strip()
            rows = [m.split_row(x) for x in block]
            header = rows[0]
            aligns = m.parse_alignment(block[1])
            body = rows[2:]
            out[cap.split(".")[0]] = {"caption": cap, "header": header, "aligns": aligns,
                                      "body": body, "note": note,
                                      "raw_rows": [header] + body,
                                      "ncol": len(header), "sep": block[1]}
            i = j + 1
            continue
        i += 1
    return out


def build_table_docx(tno: str, tab: dict, widths, out_path: Path):
    doc = Document()
    sec = m.page_setup(doc, landscape=False, margins=(2.2, 2.2, 2.2, 2.2))
    m.add_page_number_footer(sec)
    doc.styles["Normal"].font.name = m.FONT
    doc.styles["Normal"].font.size = Pt(9.0)
    doc_para(doc, tab["caption"], size=11.0, bold=True, after=8, line=1.1, keep_next=True)
    block = ["| " + " | ".join(tab["header"]) + " |", tab["sep"]] + \
            ["| " + " | ".join(r) + " |" for r in tab["body"]]
    mt = m.add_md_table(doc, block, widths, cell_pt=8.0)
    doc_para(doc, tab["note"], size=8.5, before=6, after=4, line=1.08)
    cp = doc.core_properties
    cp.title = f"Table {tno} - Manuscript_en_v2.2_Annals"
    cp.author = ""
    cp.last_modified_by = ""
    doc.save(str(out_path))
    return mt


# ---------------------------------------------------------------- appendix (Tables A1-A8)
def build_appendix_docx(out_docx: Path):
    src = APPENDIX_MD
    lines = src.read_text(encoding="utf-8").splitlines()
    doc = Document()
    sec = m.page_setup(doc, landscape=True, margins=(1.4, 1.4, 1.4, 1.4))
    m.add_page_number_footer(sec)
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
            i += 1
            continue
        if s.startswith("|"):
            block = []
            while i < n and lines[i].strip().startswith("|"):
                block.append(lines[i].strip())
                i += 1
            widths = width_sets[tcount]
            ncol = len(m.split_row(block[0]))
            if len(widths) != ncol:
                raise ValueError(f"appendix table {tcount + 1}: widths {len(widths)} != cols {ncol}")
            m.add_md_table(doc, block, widths, cell_pt=7.5)
            tcount += 1
            p = doc.add_paragraph()
            p.paragraph_format.space_before = Pt(0)
            p.paragraph_format.space_after = Pt(0)
            p.paragraph_format.line_spacing = 1.0
            r = p.add_run("")
            m.set_run_font(r, size=4)
            continue
        if s.startswith("# "):
            doc_para(doc, s[2:].strip(), size=14, bold=True, after=4, line=1.05, keep_next=True)
        elif s.startswith("## "):
            doc_para(doc, s[3:].strip(), size=11, bold=True, before=2, after=8, line=1.1, keep_next=True)
        elif s.startswith("### "):
            pbb = s[4:].strip().startswith("Table A4.")
            doc_para(doc, s[4:].strip(), size=10, bold=True, before=(0 if pbb else 10), after=4,
                     line=1.05, keep_next=True, page_break_before=pbb)
        elif s.startswith("**") and s.endswith("**") and len(s) > 4:
            doc_para(doc, s[2:-2], size=9.5, bold=True, before=6, after=3, line=1.05, keep_next=True)
        elif s.startswith("Note."):
            doc_para(doc, s, size=7.5, before=4, after=8, line=1.1)
        elif s.startswith("**Manuscript:**"):
            doc_para(doc, s, size=8, before=0, after=6, line=1.1)
        else:
            doc_para(doc, s, size=9, before=0, after=5, line=1.15)
        i += 1
    cp = doc.core_properties
    cp.author = ""
    cp.last_modified_by = ""
    cp.title = "Supplementary Appendix - Manuscript_en_v2.2_Annals"
    doc.save(str(out_docx))
    return tcount


# ---------------------------------------------------------------- Table A9
def build_table_a9_docx(out_docx: Path):
    lines = TABLE_A9.read_text(encoding="utf-8").splitlines()
    doc = Document()
    sec = m.page_setup(doc, landscape=False, margins=(2.2, 2.2, 2.2, 2.2))
    m.add_page_number_footer(sec)
    doc.styles["Normal"].font.name = m.FONT
    doc.styles["Normal"].font.size = Pt(9.0)
    widths = [1.45, 5.75, 3.85, 3.15, 2.2]
    i = 0
    n = len(lines)
    while i < n:
        s = lines[i].strip()
        if not s:
            i += 1
            continue
        if s.startswith("**") and s.endswith("**") and len(s) > 4:
            doc_para(doc, s[2:-2], size=11.0, bold=True, after=8, line=1.1, keep_next=True)
            i += 1
            continue
        if s.startswith("|"):
            block = []
            while i < n and lines[i].strip().startswith("|"):
                block.append(lines[i].strip())
                i += 1
            m.add_md_table(doc, block, widths, cell_pt=8.5)
            continue
        if s.startswith("Note."):
            doc_para(doc, s, size=8.5, before=6, after=4, line=1.08)
            i += 1
            continue
        doc_para(doc, s, size=9, after=4, line=1.1)
        i += 1
    cp = doc.core_properties
    cp.title = "Supplementary Table A9 - Manuscript_en_v2.2_Annals"
    cp.author = ""
    cp.last_modified_by = ""
    doc.save(str(out_docx))


# ---------------------------------------------------------------- STROBE checklist docx
def build_strobe_docx(out_docx: Path):
    lines = STROBE.read_text(encoding="utf-8-sig").splitlines()
    doc = Document()
    sec = m.page_setup(doc, landscape=False, margins=(1.5, 1.5, 1.6, 1.6))
    m.add_page_number_footer(sec)
    doc.styles["Normal"].font.name = m.FONT
    doc.styles["Normal"].font.size = Pt(9.0)
    table_idx = 0
    i = 0
    n = len(lines)
    while i < n:
        s = lines[i].strip()
        if not s:
            i += 1
            continue
        if s.startswith("# "):
            doc_para(doc, s[2:].strip(), size=14, bold=True, after=6, line=1.05, keep_next=True)
            i += 1
            continue
        if s.startswith("## "):
            doc_para(doc, s[3:].strip(), size=12, bold=True, before=10, after=4, line=1.05, keep_next=True)
            i += 1
            continue
        if s.startswith(">"):
            body = s.lstrip(">").strip()
            if body:
                doc_para(doc, body, size=8.0, italic=True, after=2, line=1.0, align=WD_ALIGN_PARAGRAPH.JUSTIFY)
            i += 1
            continue
        if s.startswith("- "):
            doc_para(doc, "• " + s[2:].strip(), size=9.0, after=3, line=1.08, left_indent=0.45, hanging=0.3)
            i += 1
            continue
        if s.startswith("|"):
            block = []
            while i < n and lines[i].strip().startswith("|"):
                block.append(lines[i].strip())
                i += 1
            rows_raw = [m.split_row(ln) for ln in block]
            rows_raw = [r for r in rows_raw if not all(
                re.fullmatch(r":?-{2,}:?", c or "-") or set(c) <= set("-: ") for c in r)]
            ncol = max(len(r) for r in rows_raw)
            table = doc.add_table(rows=len(rows_raw), cols=ncol)
            table.alignment = WD_TABLE_ALIGNMENT.CENTER
            tblPr = table._tbl.tblPr
            b = OxmlElement("w:tblBorders")
            for edge in ("top", "left", "bottom", "right", "insideH", "insideV"):
                el = OxmlElement("w:" + edge)
                el.set(qn("w:val"), "single")
                el.set(qn("w:sz"), "4")
                el.set(qn("w:space"), "0")
                el.set(qn("w:color"), "808080")
                b.append(el)
            tblPr.append(b)
            widths = [5.0, 3.2, 9.6] if table_idx == 0 else [0.9, 3.6, 2.6, 1.6, 9.1]
            if len(widths) != ncol:
                widths = [17.8 / ncol] * ncol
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
                        m.add_rich_text(p, val, size=8.0, base_bold=True)
                        m.set_cell_shading(cell, "E7E6E6")
                    else:
                        m.add_rich_text(p, val, size=7.5)
                    m.set_cell_borders(cell, sz=4, color="808080")
            m.set_col_widths(table, widths)
            m.set_row_header(table.rows[0])
            for row in table.rows:
                m.set_row_cant_split(row)
            table_idx += 1
            doc_para(doc, "", size=2, after=0)
            continue
        doc_para(doc, s, size=9, after=4, align=WD_ALIGN_PARAGRAPH.JUSTIFY)
        i += 1
    cp = doc.core_properties
    cp.title = "STROBE checklist - Manuscript_en_v2.2_Annals"
    cp.author = ""
    cp.last_modified_by = ""
    doc.save(str(out_docx))
    return table_idx


# ---------------------------------------------------------------- submission manuscript (Gate A proof + clean metadata)
def build_submission_manuscript_docx(out_docx: Path):
    title = ("Divergence between proportionate mortality ratios and age-adjusted rates in US "
             "occupational mortality surveillance, 2023: a cross-sectional measurement audit of "
             "the National Occupational Mortality Surveillance system")
    zin = zipfile.ZipFile(PROOF_DOCX)
    core = zin.read("docProps/core.xml").decode("utf-8")
    core_new = core.replace(
        "<dc:title>Manuscript_en_v2.2_Annals (Gate A proof)</dc:title>",
        f"<dc:title>{title}</dc:title>")
    core_new = core_new.replace(
        "<dc:subject>Annals of Epidemiology Original Article v2.2 Gate A proof</dc:subject>",
        "<dc:subject>Annals of Epidemiology Original Article v2.2 submission manuscript</dc:subject>")
    if core_new == core:
        raise AssertionError("core.xml replacements did not apply")
    with zipfile.ZipFile(out_docx, "w", zipfile.ZIP_DEFLATED) as zout:
        for item in zin.infolist():
            data = zin.read(item.filename)
            if item.filename == "docProps/core.xml":
                data = core_new.encode("utf-8")
            zout.writestr(item, data)
    zin.close()


def word_pdf(docx_path: Path):
    """Convert a docx to PDF (temp path) and return (pdf_path, pages, words)."""
    import win32com.client as win32
    pdf_path = R05 / "logs" / (docx_path.stem + ".pdf")
    pdf_path.parent.mkdir(exist_ok=True)
    word = win32.DispatchEx("Word.Application")
    word.Visible = False
    word.DisplayAlerts = 0
    try:
        d = word.Documents.Open(str(docx_path), ReadOnly=True, AddToRecentFiles=False)
        d.ExportAsFixedFormat(str(pdf_path), 17)
        pages = int(d.ComputeStatistics(2))
        words = int(d.ComputeStatistics(0))
        d.Close(False)
    finally:
        word.Quit()
    return pdf_path, pages, words


def main():
    # frozen source assertions
    assert sha256(MS) == MS_SHA, sha256(MS)
    assert sha256(V21) == V21_SHA, sha256(V21)
    assert sha256(V2) == V2_SHA, sha256(V2)
    assert sha256(PROOF_DOCX) == PROOF_SHA, sha256(PROOF_DOCX)
    assert sha256(STROBE) == STROBE_SHA, sha256(STROBE)
    assert sha256(TABLE_A9) == TABLE_A9_SHA, sha256(TABLE_A9)
    assert sha256(APPENDIX_MD) == APPENDIX_SHA, sha256(APPENDIX_MD)
    assert sha256(TITLE_MD) == TITLE_SHA, sha256(TITLE_MD)
    assert sha256(COVER_MD) == COVER_SHA, sha256(COVER_MD)
    assert sha256(HIGHLIGHTS_MD) == HIGHLIGHTS_SHA, sha256(HIGHLIGHTS_MD)
    if PKG.exists():
        shutil.rmtree(PKG)
    PKG.mkdir(parents=True)

    # 1) submission manuscript docx (patched metadata of the Gate A proof)
    ms_out = PKG / "Manuscript_en_v2.2_Annals.docx"
    build_submission_manuscript_docx(ms_out)

    # 2) title page / cover letter / highlights
    tp_out = PKG / "Title_Page_Annals_v2.2_2026-12-31.docx"
    rich_md_to_docx(TITLE_MD, tp_out, "Title Page - Manuscript_en_v2.2_Annals (Annals of Epidemiology)",
                    size=10.5, margins=(2.0, 2.0, 2.0, 2.0), line=1.08, after=4)
    cl_out = PKG / "Cover_Letter_Annals_v2.2_2026-12-31.docx"
    rich_md_to_docx(COVER_MD, cl_out, "Cover Letter - Annals of Epidemiology", size=10.5,
                    margins=(1.9, 1.9, 1.9, 1.9), line=1.05, after=4)
    hl_out = PKG / "Highlights_Annals_v2.2_2026-12-31.docx"
    rich_md_to_docx(HIGHLIGHTS_MD, hl_out, "Highlights - Manuscript_en_v2.2_Annals", size=12.0)

    # 3) tables 1-3 docx
    tabs = parse_ms_tables()
    assert set(tabs) == {"Table 1", "Table 2", "Table 3"}
    widths = {
        "Table 1": [6.8, 4.9, 4.9],
        "Table 2": [8.2, 4.2, 4.2],
        "Table 3": [2.9, 2.9, 1.75, 1.6, 2.25, 1.05, 2.2, 1.95],
    }
    table_files = {}
    for key in ("Table 1", "Table 2", "Table 3"):
        tno = key.split()[1]
        out = PKG / f"Table{tno}_Annals_v2.2.docx"
        build_table_docx(tno, tabs[key], widths[key], out)
        table_files[key] = out

    # 4) figures tif copies
    fig_files = {}
    for i in (1, 2, 3):
        src = FIG_DIR / f"Figure{i}.tif"
        dst = PKG / f"Figure{i}.tif"
        shutil.copyfile(src, dst)
        fig_files[i] = dst

    # 5) supplementary appendix, Table A9, STROBE
    ap_out = PKG / "Supplementary_Appendix_Annals_v2.2_2026-12-31.docx"
    ap_tables = build_appendix_docx(ap_out)
    a9_out = PKG / "Supplementary_Table_A9_Annals_v2.docx"
    build_table_a9_docx(a9_out)
    st_out = PKG / "STROBE_checklist_en_v2.2_Annals.docx"
    st_tables = build_strobe_docx(st_out)

    # 6) manifest
    roles = [
        (ms_out, "Main manuscript (single Word file for refereeing; v2.2 text identical to the Gate A proof, tables and figure legends included; sole-author declarations)"),
        (tp_out, "Title page with sole author and corresponding author, affiliations, word counts, CRediT, declarations and data availability"),
        (cl_out, "Cover letter to the Editors of Annals of Epidemiology (under one page; includes the public/secondary data policy items i and ii and disclosure of the withdrawn earlier submission)"),
        (hl_out, "Highlights (4 bullet points, each no more than 85 characters)"),
        (table_files["Table 1"], "Table 1 (editable Word table)"),
        (table_files["Table 2"], "Table 2 (editable Word table)"),
        (table_files["Table 3"], "Table 3 (editable Word table)"),
        (fig_files[1], "Figure 1 (TIFF, 1200 dpi source)"),
        (fig_files[2], "Figure 2 (TIFF, 1200 dpi source)"),
        (fig_files[3], "Figure 3 (TIFF, 1200 dpi source)"),
        (ap_out, "Supplementary Appendix: Tables A1-A8 (landscape, editable Word tables)"),
        (a9_out, "Supplementary Table A9: external NCHS 2023 benchmark (editable Word table)"),
        (st_out, "Completed STROBE checklist for cross-sectional studies (34 subitems) with manuscript line locations"),
    ]
    files_meta = []
    for p, role in roles:
        files_meta.append({"name": p.name, "role": role, "bytes": p.stat().st_size, "sha256": sha256(p)})
    manifest = {
        "journal": "Annals of Epidemiology (Elsevier)",
        "article_type": "Original article",
        "submission_system": "Elsevier Editorial Manager (new submission; single anonymized review)",
        "built": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "companion_manuscript_md": {
            "name": MS.name, "bytes": MS.stat().st_size,
            "lines": len(MS.read_text(encoding="utf-8").splitlines()), "sha256": sha256(MS)},
        "gate_a_proof_docx_sha256": PROOF_SHA,
        "files": files_meta,
        "total_files": len(files_meta),
        "total_bytes": sum(f["bytes"] for f in files_meta),
    }
    man_path = PKG / "UPLOAD_MANIFEST.json"
    man_path.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

    # 7) page counts via Word COM
    pages = {}
    for p in [ms_out, tp_out, cl_out, hl_out, table_files["Table 1"], table_files["Table 2"],
              table_files["Table 3"], ap_out, a9_out, st_out]:
        pdf, pg, wc = word_pdf(p)
        pages[p.name] = {"pdf": str(pdf), "pages": pg, "words": wc}

    meta = {
        "generated": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "package": str(PKG),
        "tables": {k: {"rows": len(t["raw_rows"]), "cols": t["ncol"]} for k, t in tabs.items()},
        "appendix_tables": ap_tables,
        "strobe_tables": st_tables,
        "files": files_meta,
        "manifest_sha256": sha256(man_path),
        "manifest_bytes": man_path.stat().st_size,
        "page_counts": pages,
    }
    (R05 / "submission_package_annals_v2_2_build_meta.json").write_text(
        json.dumps(meta, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
    print(json.dumps(meta, ensure_ascii=False, indent=1))


if __name__ == "__main__":
    main()
