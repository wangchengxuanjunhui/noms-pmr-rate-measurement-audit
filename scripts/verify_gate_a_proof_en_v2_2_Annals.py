# -*- coding: utf-8 -*-
"""Independent verification of the Annals of Epidemiology v2.2 Gate A proof (docx + pdf)."""
import hashlib
import json
import re
import sys
import zipfile
from pathlib import Path

import pymupdf
from docx import Document

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-职业死亡测量审计")
HERE = Path(__file__).resolve().parent
SRC = ROOT / "Manuscript_en_v2.2_Annals.md"
DOCX = ROOT / "GateA_proof_Manuscript_en_v2.2_Annals.docx"
PDF = ROOT / "GateA_proof_Manuscript_en_v2.2_Annals.pdf"
META = HERE / "gate_a_proof_en_v2_2_Annals_meta.json"
OUT = HERE / "verify_gate_a_proof_en_v2_2_Annals_result.json"

SRC_SHA = "d1754a63ff693455dfca6cf0477d3b0df7d3e83a764936212220eb498342411a"
checks = []


def chk(name, ok, detail=""):
    checks.append({"name": name, "ok": bool(ok), "detail": str(detail)})


def sha256(p: Path):
    return hashlib.sha256(p.read_bytes()).hexdigest()


raw_bytes = SRC.read_bytes()
raw = raw_bytes.decode("utf-8")
chk("source_sha256_d1754a63", sha256(SRC) == SRC_SHA, sha256(SRC))
chk("source_lines_213_bytes_37720",
    len(raw.splitlines()) == 213 and SRC.stat().st_size == 37720,
    (len(raw.splitlines()), SRC.stat().st_size))

meta = json.loads(META.read_text(encoding="utf-8"))
chk("meta_source_hash_matches", meta["source_sha256"] == SRC_SHA, meta["source_sha256"])

doc = Document(DOCX)
d = pymupdf.open(PDF)
chk("pdf_pages_22", len(d) == 22, len(d))
chk("pdf_bytes_586789", PDF.stat().st_size == 586789, PDF.stat().st_size)
chk("docx_bytes_2878133", DOCX.stat().st_size == 2878133, DOCX.stat().st_size)
chk("meta_docx_hash_matches", meta["docx_sha256"] == sha256(DOCX), meta["docx_sha256"])
chk("meta_pdf_hash_matches", meta["pdf_sha256"] == sha256(PDF), meta["pdf_sha256"])
chk("page_size_a4",
    all(abs(pg.rect.width - 595.3) < 1 and abs(pg.rect.height - 841.9) < 1 for pg in d))
chk("docx_core_author_empty", (doc.core_properties.author or "") == "",
    repr(doc.core_properties.author))
chk("docx_no_tracked_changes_comments",
    all(tag not in doc.element.xml for tag in ("w:ins ", "w:del ", "w:commentReference")))

# footer once per page
foot_bad = []
for i, pg in enumerate(d, 1):
    n = pg.get_text().count(f"Page {i} of 22")
    if n != 1:
        foot_bad.append((i, n))
chk("footer_once_per_page", not foot_bad, foot_bad)

# continuous line numbers 2..450 from left margin
line_nums = []
for i, pg in enumerate(d, 1):
    for x0, y0, x1, y1, w, *_ in pg.get_text("words"):
        if w.isdigit() and x0 < 58 and y1 < pg.rect.height - 50:
            line_nums.append(int(w))
expected = list(range(2, 451))
chk("line_numbers_continuous_2_to_450", line_nums == expected,
    {"count": len(line_nums), "first": line_nums[:4], "last": line_nums[-4:]})

# docx tables against markdown tables
md_lines = raw.splitlines()
md_tables = []
i = 0
while i < len(md_lines):
    if md_lines[i].strip().startswith("|"):
        tbl = []
        while i < len(md_lines) and md_lines[i].strip().startswith("|"):
            tbl.append(md_lines[i].strip())
            i += 1
        rows = [r for k, r in enumerate(tbl) if k != 1]
        cells = []
        for r in rows:
            s = r.strip().strip("|")
            cells += [c.strip() for c in s.split("|")]
        md_tables.append(cells)
    else:
        i += 1
chk("md_tables_3_docx_tables_3", len(md_tables) == 3 and len(doc.tables) == 3,
    (len(md_tables), len(doc.tables)))
tbl_bad = []
for ti, (mdc, dt) in enumerate(zip(md_tables, doc.tables), 1):
    dc = [c.text.strip() for row in dt.rows for c in row.cells]
    if len(dc) != len(mdc):
        tbl_bad.append((ti, "len", len(dc), len(mdc)))
        continue
    for j, (a, b) in enumerate(zip(mdc, dc)):
        aa = a.replace("**", "").strip()
        if aa != b:
            tbl_bad.append((ti, j, aa[:40], b[:40]))
            break
chk("table_cells_match_markdown", not tbl_bad, tbl_bad)
nonempty = sum(1 for t in doc.tables for row in t.rows for c in row.cells if c.text.strip())
chk("table_cells_nonempty_137", nonempty == 137, nonempty)
chk("table_dims_3x20_3x7_8x7",
    [(len(t.columns), len(t.rows)) for t in doc.tables] == [(3, 20), (3, 7), (8, 7)],
    [(len(t.columns), len(t.rows)) for t in doc.tables])

# figures embedded bit-identical to source PNGs
z = zipfile.ZipFile(DOCX)
media = sorted(n for n in z.namelist() if n.startswith("word/media/"))
chk("docx_media_count_3", len(media) == 3, media)
fig_dir = ROOT / "figures_joem_1200"
for k in (1, 2, 3):
    src = fig_dir / f"Figure{k}.png"
    chk(f"embedded_figure{k}_matches_source_png",
        src.exists() and z.read(f"word/media/image{k}.png") == src.read_bytes(),
        sha256(src) if src.exists() else "missing")

# figures on pages 19, 20, 21 one each
img_counts = [(i, len(pg.get_images())) for i, pg in enumerate(d, 1)]
chk("figures_one_image_on_pages_19_20_21",
    all(n == 0 for i, n in img_counts[:18]) and img_counts[18:] == [(19, 1), (20, 1), (21, 1), (22, 0)],
    img_counts[17:])


def clean(t):
    return re.sub(r"\s+", " ", re.sub(r"(?m)^\s*\d{1,4}\s*$", "", t)).strip()


page_text = {i: clean(pg.get_text()) for i, pg in enumerate(d, 1)}
anchors = {
    1: ["Divergence between proportionate mortality ratios and age-adjusted rates",
        "Abstract", "Purpose:", "Methods:", "Results:", "Conclusions:",
        "Keywords: occupational mortality; proportionate mortality ratio"],
    2: ["Introduction", "Occupational mortality surveillance uses death certificates",
        "Recent studies often report one metric only",
        "Few studies compare the classifications"],
    3: ["Earlier work established that PMRs", "Methods", "Study design and data source",
        "Data applicability and key complexities", "37 were analyzable"],
    4: ["Metrics and definitions", "Statistical measurement",
        "Rule A is a fixed-threshold descriptive rule"],
    5: ["quartiles, minimum, maximum)", "cause-cluster bootstrap", "External benchmark",
        "We compared NOMS All Occupations age-adjusted rates",
        "Spearman correlations between the log ratio"],
    6: ["Robustness and verification",
        "Prespecified checks were definition sensitivity", "Results",
        "Data coverage and paired groups", "Table 1 reports the primary comparison",
        "221 pairs (27.56%"],
    7: ["Rank agreement and illustrative reversals",
        "Median cause-level Spearman correlation was 0.255",
        "Definition sensitivity and robustness",
        "321 (40.02%) and 277 (44.75%)", "196 of 736 discordant"],
    8: ["occupation pairs (26.63%; 23.56–29.94) and 151 of 568 industry pairs",
        "All-cause mortality composition and age adjustment", "0.811",
        "External benchmark against national rates", "4,628.8", "6.17"],
    9: ["were 2.52 to 7.57 times NCHS rates",
        "Data closure, label matching and availability gaps", "Discussion",
        "This audit found that the PMR and age-adjusted rate tables"],
    10: ["industry under the primary definition", "The pattern fits what PMR measures",
         "The external benchmark adds a second caution", "In this scale comparison"],
    11: ["metrics and their confidence intervals should be reported", "Limitations.",
         "may not generalize to other periods", "Conclusions"],
    12: ["produced rate levels 2.5 to 7.6 times national age-adjusted rates for matched causes",
         "Abbreviations", "Declarations", "Ethics approval", "Data availability", "Funding",
         "Competing interests. The author declares no competing interests.",
         "CRediT authorship contribution statement. Chengxuan Wang: Conceptualization",
         "Writing – original draft, Writing – review & editing."],
    13: ["Declaration of generative AI", "the author used DeepSeek models",
         "the author takes full responsibility for the final manuscript.",
         "Acknowledgements. The author thanks the National Institute",
         "References", "1. Robinson CF",
         "4. National Institute for Occupational Safety and Health"],
    14: ["5. Schade WJ", "13. Busey AH", "Ann Epidemiol. 2024;94:33-41"],
    15: ["14. Vyas MV", "18. Syamlal G", "21. Billock R", "2025;95:455-467"],
    16: ["22. Tanksley PT", "25. von Elm E", "26. Wilson EB", "27. Kochanek KD",
         "doi:10.15620/cdc/252471"],
    17: ["Tables", "Table 1. PMR and age-adjusted rate classifications", "Analyzable causes",
         "PMR high, n (%)", "Note. Definition A",
         "Table 2. Discordance under alternative classification definitions",
         "Definition F compares industry groups"],
    18: ["Table 3. Illustrative cause-group pairs", "Computer and Mathematical",
         "Real Estate, Rental, and Leasing", "Classification uses definition A"],
    19: ["Figure legends", "Figure 1. Classification and rank agreement", "code and short name."],
    20: ["Figure 2. PMR and age-adjusted rate for six illustrative cause layers",
         "some rates are suppressed for groups not shown."],
    21: ["Figure 3. Definition sensitivity and all-cause composition check",
         "approximate after age adjustment"],
    22: ["Supplementary material", "Supplementary Table A1", "Supplementary Table A9",
         "Supplementary STROBE"],
}
anchor_bad = []
for pno, keys in anchors.items():
    for k in keys:
        if k not in page_text[pno]:
            anchor_bad.append((pno, k))
chk("page_content_anchors_22_pages", not anchor_bad, anchor_bad)

full = "\n".join(pg.get_text() for pg in d)
clean_full = clean(full)
absent_keys = ["TODO", "TBD", "PLACEHOLDER", "**", "<sup>", "</sup>",
               "$$", "\\frac", "NaN", "JOEM", "J Occup Environ Med", "Learning Outcomes",
               "Clinical Relevance", "Clinical Significance", "American Journal of Industrial Medicine",
               "AJIM", "Health Reports", "Journal of Occupational Health",
               "analysable", "Kendall", "summarised", "colour",
               "Weihua Yang", "The authors declare", "the authors used",
               "the authors take", "The authors thank", "the authors thank"]
bad_absent = [k for k in absent_keys if k in clean_full]
chk("no_template_old_journal_and_plural_author_markers", not bad_absent, bad_absent)
cjk = re.findall(r"[\u4e00-\u9fff]", full)
chk("no_cjk_text_in_pdf", len(cjk) == 0, len(cjk))

flat = re.sub(r"\s+", "", clean_full)
v22_keys = [
    "Divergence between proportionate mortality ratios and age-adjusted rates",
    "cross-sectional measurement audit of the National Occupational Mortality Surveillance system",
    "Purpose:", "Methods:", "Results:", "Conclusions:",
    "Keywords: occupational mortality; proportionate mortality ratio; age-adjusted mortality rate",
    "Data applicability and key complexities",
    "Metrics and definitions",
    "Statistical measurement",
    "External benchmark",
    "Robustness and verification",
    "Abbreviations", "Declarations", "References", "Tables", "Figure legends",
    "Supplementary material",
    "Table 1. PMR and age-adjusted rate classifications for 37 analyzable causes",
    "Table 2. Discordance under alternative classification definitions",
    "Table 3. Illustrative cause-group pairs",
    "Figure 1. Classification and rank agreement",
    "Figure 2. PMR and age-adjusted rate for six illustrative cause layers",
    "Figure 3. Definition sensitivity and all-cause composition check",
    "27.56%", "27.63%", "0.255", "0.193", "4,628.8", "750.5", "6.17", "6.64",
    "2.52", "7.57", "1.54", "1,423.8", "922.9", "0.811", "0.775", "0.559",
    "26.45", "2,368,072", "2,116,628", "251,444", "91,383,454", "39,335",
    "38,356", "979", "30,238", "76,578", "46.1", "45.5–46.7", "170.0", "212.9",
    "50.0%", "196 of 736", "151 of 568", "26.63%", "26.58%", "0.93 and 1.05",
    "5.00×10−6", "1.58×10−4", "4.50×10−4", "3.44×10−3",
    "cause-cluster bootstrap", "In this scale comparison", "descriptive binomial intervals",
    "excluding drug overdose", "may not generalize", "for matched causes",
    "Supplementary Table A9", "STROBE", "NCHS", "NOMS",
    "Ann Epidemiol. 2021;64:155-160", "Ann Epidemiol. 2024;94:33-41",
    "doi:10.15620/cdc/252471", "Declaration of generative AI",
    "https://github.com/wangchengxuanjunhui/noms-pmr-rate-measurement-audit",
    "Ethics approval", "Funding", "Competing interests",
    "CRediT authorship contribution statement", "Supplementary STROBE",
    # v2.2 single-author wording
    "Competing interests. The author declares no competing interests.",
    "CRediT authorship contribution statement. Chengxuan Wang: Conceptualization",
    "During the preparation of this work the author used DeepSeek models",
    "the author takes full responsibility for the final manuscript.",
    "Acknowledgements. The author thanks the National Institute",
]
v22_missing = [k for k in v22_keys if re.sub(r"\s+", "", k) not in flat]
chk("v22_required_strings_present", not v22_missing, v22_missing)

# single-author CRediT paragraph contains only Chengxuan Wang
cred_par = [p.text for p in doc.paragraphs if "CRediT authorship contribution statement" in p.text]
chk("credit_single_author_only",
    len(cred_par) == 1 and "Weihua" not in cred_par[0] and cred_par[0].count("Chengxuan Wang") == 1,
    cred_par[0][:200] if cred_par else "missing")

chk("source_sha256_unchanged_after", sha256(SRC) == SRC_SHA, sha256(SRC))

d.close()
passed = sum(1 for c in checks if c["ok"])
result = {
    "timestamp": __import__("datetime").datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "checks_total": len(checks), "checks_passed": passed, "checks_failed": len(checks) - passed,
    "docx_sha256": sha256(DOCX), "docx_bytes": DOCX.stat().st_size,
    "pdf_sha256": sha256(PDF), "pdf_bytes": PDF.stat().st_size,
    "source_sha256": sha256(SRC),
    "summary": "PASS" if passed == len(checks) else "FAIL",
    "checks": checks,
}
OUT.write_text(json.dumps(result, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
for c in checks:
    if not c["ok"]:
        print("FAIL", c["name"], c["detail"])
print(json.dumps({k: v for k, v in result.items() if k != "checks"}, ensure_ascii=False, indent=2))
