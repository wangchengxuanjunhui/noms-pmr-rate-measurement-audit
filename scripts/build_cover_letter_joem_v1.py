# -*- coding: utf-8 -*-
"""Build Cover_Letter_JOEM_v1 (md, docx, pdf) for 阶段3-B-职业死亡测量审计 JOEM v1 submission.

Source manuscript files are frozen and are never modified. Outputs go to the stage-3
directory: Cover_Letter_JOEM_v1.md / .docx / .pdf. A plain-text copy and metadata are kept
under _src/.../joem_pkg/.
"""
import hashlib
import json
import sys
from datetime import datetime
from pathlib import Path

import win32com.client as win32
from docx import Document
from docx.enum.text import WD_ALIGN_PARAGRAPH
from docx.oxml import OxmlElement
from docx.oxml.ns import qn
from docx.shared import Cm, Pt

sys.stdout.reconfigure(encoding="utf-8")

STAGE3 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-职业死亡测量审计")
OUT_MD = STAGE3 / "Cover_Letter_JOEM_v1.md"
OUT_DOCX = STAGE3 / "Cover_Letter_JOEM_v1.docx"
OUT_PDF = STAGE3 / "Cover_Letter_JOEM_v1.pdf"
SRC = Path(__file__).resolve().parent
TXT = SRC / "cover_letter_joem_v1.txt"
META = SRC / "cover_letter_joem_v1_meta.json"

FONT = "Times New Roman"
BODY = 10.5
MARGIN_CM = 2.1

TITLE = ("Divergence between proportionate mortality ratios and age-adjusted mortality rates in US "
         "occupational mortality surveillance, 2023: a cross-sectional measurement audit of the "
         "National Occupational Mortality Surveillance system")

BODY_PARAS = [
    "I am pleased to submit the manuscript \u201c" + TITLE + "\u201d for consideration as an "
    "Original Article in the Journal of Occupational and Environmental Medicine.",
    "The study is a cross-sectional measurement audit of the 2023 public tables of the US National "
    "Occupational Mortality Surveillance (NOMS) system, published through the NIOSH Worker Health "
    "Charts. NOMS publishes proportionate mortality ratios (PMRs) and age-adjusted mortality rates "
    "side by side. Across 290 cached query responses covering 37 analysable causes, 802 occupation "
    "pairs and 619 industry pairs, the two metrics disagreed on which groups were classified high "
    "for 27.56% of occupation pairs and 27.63% of industry pairs under the primary interval-based "
    "definition, and their rankings agreed weakly (median Spearman correlations 0.255 and 0.193). "
    "Among the 66 occupation pairs with at least 50 cause-specific deaths, 33 were discordant, and "
    "point-estimate definitions raised discordance to 40.02% and 44.75%. The manuscript also audits "
    "all-cause mortality composition and documents platform availability gaps.",
    "The manuscript fits the journal\u2019s scope. The Journal of Occupational and Environmental "
    "Medicine publishes \u201cIn-depth, clinically oriented research articles and technical "
    "reports\u201d that keep \u201coccupational and environmental medicine specialists\u201d "
    "up-to-date on \u201cwork-related injuries and illnesses\u201d, and is a source of \u201cnew "
    "ideas, concepts, techniques, and procedures that can be readily applied in the industrial or "
    "commercial employment setting\u201d. The study is a technical report on the measurement "
    "properties of a national occupational mortality surveillance system and sets out reporting "
    "procedures for anyone who uses its tables: present both metrics with confidence intervals, "
    "name the metric behind any ranking, and disclose missing PMR tables and label mismatches. "
    "Five Journal of Occupational and Environmental Medicine articles are cited (references 11 and "
    "21 to 24), including the NOMS deaths-of-despair study by Rayhall and Hawkins and the Utah "
    "firefighter proportionate mortality study by Shi et al.",
    "The manuscript contains 4,079 words of main text, a 133-word structured abstract, 6 keywords, "
    "3 Learning Outcomes, a separate 43-word Clinical Relevance statement, 3 tables, 3 figures and "
    "26 references. The STROBE checklist is provided as SDC 1 and Supplementary Appendix Tables A1 "
    "to A8 as SDC 2. All figures and tables are original and no permissions are required.",
    "The manuscript is original, and the manuscript and data have not been published previously. No "
    "similar manuscript is in press or under review elsewhere. Chengxuan Wang is the sole author "
    "and designed the study, collected the data, performed the analysis, interpreted the results "
    "and wrote the manuscript. The author declares no competing interests and received no funding. "
    "Ethics approval and consent are not applicable because the study used publicly available "
    "aggregate data without individual identifiers. The author used an AI coding and writing "
    "assistant (DeepSeek Harness) for analysis scripting, number reconciliation and language "
    "editing; the author checked all outputs, numbers and references and takes full responsibility "
    "for the content, as disclosed on the Title Page. All 290 cached query responses, derived "
    "panels, analysis scripts, figures, manuscript files and verification records are available at "
    "https://github.com/wangchengxuanjunhui/noms-pmr-rate-measurement-audit.",
    "The manuscript is submitted through the subscription route, and the author does not select the "
    "open access option. Online color is free, and the author does not wish to pay for color "
    "figures in print; please convert the figures to black and white for print. The author has "
    "read and approved the submitted version. Signed: Chengxuan Wang, 27 December 2026.",
    "Thank you for considering this manuscript.",
]

HEADER_LINES = [
    "27 December 2026",
    "The Editor-in-Chief",
    "Journal of Occupational and Environmental Medicine",
    "Lippincott Williams & Wilkins, on behalf of the American College of Occupational and "
    "Environmental Medicine",
    "Dear Editor,",
]

SIGN_LINES = [
    "Yours sincerely,",
    "Chengxuan Wang",
    "School of Safety Engineering, China University of Mining and Technology, "
    "Xuzhou 221116, Jiangsu, China",
    "E-mail: 16263597@cumt.edu.cn",
    "ORCID: 0009-0002-9609-2968",
]


def sha256(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def set_run(run, size=BODY, italic=False, bold=False):
    run.font.name = FONT
    run.font.size = Pt(size)
    run.italic = italic
    run.bold = bold
    rPr = run._element.get_or_add_rPr()
    rFonts = rPr.find(qn("w:rFonts"))
    if rFonts is None:
        rFonts = OxmlElement("w:rFonts")
        rPr.insert(0, rFonts)
    for key in ("w:ascii", "w:hAnsi", "w:eastAsia", "w:cs"):
        rFonts.set(qn(key), FONT)


def add_para(doc, text, italic=False, bold=False, after=3, before=0,
             align=WD_ALIGN_PARAGRAPH.LEFT, first_indent=None, line=1.0):
    p = doc.add_paragraph()
    p.alignment = align
    pf = p.paragraph_format
    pf.space_before = Pt(before)
    pf.space_after = Pt(after)
    pf.line_spacing = line
    if first_indent is not None:
        pf.first_line_indent = Pt(first_indent)
    set_run(p.add_run(text), BODY, italic=italic, bold=bold)
    return p


def page_setup(doc):
    sec = doc.sections[0]
    sec.page_width = Cm(21.0)
    sec.page_height = Cm(29.7)
    for attr in ("left_margin", "right_margin", "top_margin", "bottom_margin"):
        setattr(sec, attr, Cm(MARGIN_CM))
    st = doc.styles["Normal"]
    st.font.name = FONT
    st.font.size = Pt(BODY)


def build():
    doc = Document()
    page_setup(doc)
    for i, line in enumerate(HEADER_LINES):
        italic = i == 2
        add_para(doc, line, italic=italic, after=4 if i >= 3 else 0)
    for text in BODY_PARAS:
        add_para(doc, text, after=4, align=WD_ALIGN_PARAGRAPH.JUSTIFY, first_indent=16)
    for i, line in enumerate(SIGN_LINES):
        add_para(doc, line, after=0 if i > 0 else 4, before=1 if i == 0 else 0)
    cp = doc.core_properties
    cp.author = "Chengxuan Wang"
    cp.title = "Cover Letter - Journal of Occupational and Environmental Medicine"
    cp.subject = "Journal of Occupational and Environmental Medicine submission cover letter"
    doc.save(str(OUT_DOCX))


def convert():
    word = win32.DispatchEx("Word.Application")
    word.Visible = False
    word.DisplayAlerts = 0
    try:
        d = word.Documents.Open(str(OUT_DOCX), ReadOnly=True, AddToRecentFiles=False)
        d.ExportAsFixedFormat(str(OUT_PDF), 17)
        pages = int(d.ComputeStatistics(2))
        d.Close(False)
    finally:
        word.Quit()
    return pages


def plain_text():
    return "\n".join(HEADER_LINES + BODY_PARAS + SIGN_LINES) + "\n"


def markdown_text():
    lines = [
        "# Cover Letter",
        "",
        "**Date:** 27 December 2026",
        "",
        "**To:** The Editor-in-Chief",
        "",
        "**Journal:** Journal of Occupational and Environmental Medicine",
        "",
        "**Article type:** Original Article",
        "",
        "**Title:** " + TITLE,
        "",
        "**Corresponding author:** Chengxuan Wang, School of Safety Engineering, China University of "
        "Mining and Technology, Xuzhou 221116, Jiangsu, China. E-mail: 16263597@cumt.edu.cn. "
        "ORCID: 0009-0002-9609-2968",
        "",
        "Dear Editor,",
        "",
    ]
    for para in BODY_PARAS:
        lines.append(para)
        lines.append("")
    lines += [
        "Yours sincerely,",
        "",
        "Chengxuan Wang",
        "",
        "School of Safety Engineering, China University of Mining and Technology, "
        "Xuzhou 221116, Jiangsu, China",
        "",
        "E-mail: 16263597@cumt.edu.cn",
        "",
        "ORCID: 0009-0002-9609-2968",
        "",
    ]
    return "\n".join(lines)


if __name__ == "__main__":
    build()
    pages = convert()
    TXT.write_text(plain_text(), encoding="utf-8", newline="\n")
    OUT_MD.write_text(markdown_text(), encoding="utf-8", newline="\n")
    meta = {
        "generated": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "md": str(OUT_MD),
        "md_bytes": OUT_MD.stat().st_size,
        "md_sha256": sha256(OUT_MD),
        "docx": str(OUT_DOCX),
        "docx_bytes": OUT_DOCX.stat().st_size,
        "docx_sha256": sha256(OUT_DOCX),
        "pdf": str(OUT_PDF),
        "pdf_bytes": OUT_PDF.stat().st_size,
        "pdf_sha256": sha256(OUT_PDF),
        "pdf_pages": pages,
        "title": TITLE,
        "paragraphs": len(BODY_PARAS),
    }
    META.write_text(json.dumps(meta, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps(meta, ensure_ascii=False, indent=2))
