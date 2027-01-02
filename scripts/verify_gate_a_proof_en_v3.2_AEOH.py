# -*- coding: utf-8 -*-
"""Independent verification of the AEOH v3.2 Gate A proof (docx + pdf)."""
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
SRC = ROOT / "Manuscript_en_v3.2_AEOH.md"
DOCX = ROOT / "GateA_proof_Manuscript_en_v3.2_AEOH.docx"
PDF = ROOT / "GateA_proof_Manuscript_en_v3.2_AEOH.pdf"
META = HERE / "gate_a_proof_en_v3.2_AEOH_meta.json"
OUT = HERE / "verify_gate_a_proof_en_v3.2_AEOH_result.json"

SRC_SHA = "683f33a3e6d1d3cc4a9852f577f918b28f14de01e15fd616ebdc71706fc6a546"
checks = []


def chk(name, ok, detail=""):
    checks.append({"name": name, "ok": bool(ok), "detail": str(detail)})


def sha256(p: Path):
    return hashlib.sha256(p.read_bytes()).hexdigest()


raw_bytes = SRC.read_bytes()
raw = raw_bytes.decode("utf-8")
chk("source_sha256_683f33a3", sha256(SRC) == SRC_SHA, sha256(SRC))
chk("source_lines_205_bytes_32677",
    len(raw.splitlines()) == 205 and SRC.stat().st_size == 32677,
    (len(raw.splitlines()), SRC.stat().st_size))

meta = json.loads(META.read_text(encoding="utf-8"))
chk("meta_source_hash_matches", meta["source_sha256"] == SRC_SHA, meta["source_sha256"])
chk("meta_all_text_checks_pass", meta.get("all_text_checks_pass") is True,
    (meta.get("text_checks_pass"), meta.get("text_checks_total"),
     meta.get("absent_checks_pass"), meta.get("absent_checks_total")))

doc = Document(DOCX)
d = pymupdf.open(PDF)
PAGES = len(d)
chk("pdf_pages_21", PAGES == 21, PAGES)
chk("meta_docx_hash_matches", meta["docx_sha256"] == sha256(DOCX), meta["docx_sha256"])
chk("meta_pdf_hash_matches", meta["pdf_sha256"] == sha256(PDF), meta["pdf_sha256"])
chk("meta_pages_match", meta["pdf_pages"] == PAGES and meta["word_pdf_pages"] == PAGES,
    (meta["pdf_pages"], meta["word_pdf_pages"], PAGES))
chk("page_size_a4",
    all(abs(pg.rect.width - 595.3) < 1 and abs(pg.rect.height - 841.9) < 1 for pg in d))
chk("docx_core_author_empty", (doc.core_properties.author or "") == "",
    repr(doc.core_properties.author))
chk("docx_core_title_v31", "Manuscript_en_v3.2_AEOH" in (doc.core_properties.title or ""),
    doc.core_properties.title)
chk("docx_no_tracked_changes_comments",
    all(tag not in doc.element.xml for tag in ("w:ins ", "w:del ", "w:commentReference")))

foot_bad = []
for i, pg in enumerate(d, 1):
    n = pg.get_text().count(f"Page {i} of 21")
    if n != 1:
        foot_bad.append((i, n))
chk("footer_once_per_page", not foot_bad, foot_bad)

line_nums = []
for i, pg in enumerate(d, 1):
    for x0, y0, x1, y1, w, *_ in pg.get_text("words"):
        if w.isdigit() and x0 < 58 and y1 < pg.rect.height - 50:
            line_nums.append(int(w))
expected = list(range(2, 399))
chk("line_numbers_continuous_2_to_398", line_nums == expected,
    {"count": len(line_nums), "first": line_nums[:4], "last": line_nums[-4:]})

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
chk("table_dims_3x20_8x7_3x7",
    [(len(t.columns), len(t.rows)) for t in doc.tables] == [(3, 20), (8, 7), (3, 7)],
    [(len(t.columns), len(t.rows)) for t in doc.tables])

z = zipfile.ZipFile(DOCX)
media = sorted(n for n in z.namelist() if n.startswith("word/media/"))
chk("docx_media_count_3", len(media) == 3, media)
fig_dir = ROOT / "figures_joem_1200"
for k in (1, 2, 3):
    src = fig_dir / f"Figure{k}.png"
    chk(f"embedded_figure{k}_matches_source_png",
        src.exists() and z.read(f"word/media/image{k}.png") == src.read_bytes(),
        sha256(src) if src.exists() else "missing")

img_counts = [(i, len(pg.get_images())) for i, pg in enumerate(d, 1)]
chk("figures_one_image_on_pages_18_19_20",
    all(n == 0 for i, n in img_counts[:17]) and img_counts[17:] == [(18, 1), (19, 1), (20, 1), (21, 0)],
    img_counts[16:])


def clean(t):
    return re.sub(r"\s+", " ", t).strip()


def page_words(pg):
    out = []
    for x0, y0, x1, y1, w, *_ in pg.get_text("words"):
        if x0 < 58 and w.isdigit():
            continue
        if y1 > pg.rect.height - 50:
            continue
        out.append(w)
    return out


page_text = {i: clean(" ".join(page_words(pg))) for i, pg in enumerate(d, 1)}
chk("all_pages_nonempty_min_150_chars",
    all(len(v) >= 150 for v in page_text.values()),
    {k: len(v) for k, v in page_text.items()})
anchors = {
    1: ["PMR and Age-Adjusted Rate Disagreement in US Occupational Mortality, 2023",
        "Abstract", "Proportionate mortality ratios (PMRs) and age-adjusted mortality rates",
        "Keywords: occupational mortality; proportionate mortality ratio"],
    2: ["and Health (NIOSH), links death-certificate occupation and industry codes"],
    4: ["Metrics and definitions"],
    5: ["NCHS leading causes (codes in Supplementary Table A9)"],
    6: ["Agreement and disagreement between the two metrics", "Under definition A (Table 1)"],
    7: ["(26.58%; 23.12–30.37)"],
    8: ["Data closure, label matching and availability gaps",
        "Occupation PMR all-cause deaths summed to 2,368,072"],
    9: ["0.559). Decedent age shapes occupational fatality patterns"],
    10: ["and missing tables limit visible groups"],
    11: ["Declaration of generative AI and AI-assisted technologies in the writing process"],
    12: ["death certificate entries. Am J Ind Med. 1988;14(2):121-136.", "6. Giesinger I"],
    13: ["14. Busey AH"],
    14: ["22. Billock R", "Arch Environ Occup Health. 2023;78(5):305-311"],
    15: ["29. von Elm E", "doi:10.15620/cdc/252471"],
    16: ["Tables", "Table 1. PMR and age-adjusted rate classifications for 37 analyzable causes, NOMS 2023",
         "Table 2. Illustrative cause-group pairs"],
    17: ["Table 3. Discordance under alternative classification definitions",
         "Definition F uses the All Occupations aggregate"],
    18: ["Figure legends", "Figure 1. Classification and rank agreement"],
    19: ["Figure 2. PMR and age-adjusted rate for six illustrative cause layers"],
    20: ["Figure 3. Definition sensitivity and all-cause composition check"],
    21: ["Supplementary material", "Supplementary Table A1"],
}
anchor_bad = []
for pno, keys in anchors.items():
    for k in keys:
        if k not in page_text[pno]:
            anchor_bad.append((pno, k))
chk("page_content_anchors", not anchor_bad, anchor_bad)

full = "\n".join(page_text[i] for i in sorted(page_text))
clean_full = full
absent_keys = ["TODO", "TBD", "PLACEHOLDER", "**", "<sup>", "</sup>",
               "$$", "\\frac", "NaN", "JOEM", "J Occup Environ Med",
               "Weihua Yang", "The authors declare", "the authors used",
               "the authors take", "The authors thank", "the authors thank",
               "Purpose:", "Abbreviations", "Annals of Epidemiology",
               "AEP-D-26-02455", "JOEM-26-12945"]
bad_absent = [k for k in absent_keys if k in clean_full]
chk("no_template_old_journal_and_plural_author_markers", not bad_absent, bad_absent)
cjk = re.findall(r"[\u4e00-\u9fff]", full)
chk("no_cjk_text_in_pdf", len(cjk) == 0, len(cjk))

flat = re.sub(r"\s+", "", clean_full)
v30_keys = [
    "PMR and Age-Adjusted Rate Disagreement in US Occupational Mortality, 2023",
    "Abstract", "Introduction", "Methods", "Results", "Discussion", "Conclusions",
    "Declarations", "References", "Tables", "Figure legends", "Supplementary material",
    "Study design and data source", "Data applicability", "Metrics and definitions",
    "Statistical measurement", "External benchmark", "Robustness and verification",
    "Table 1. PMR and age-adjusted rate classifications for 37 analyzable causes, NOMS 2023",
    "Table 2. Illustrative cause-group pairs with discordant or high-agreement classifications",
    "Table 3. Discordance under alternative classification definitions",
    "Figure 1. Classification and rank agreement between PMR and age-adjusted mortality rate, NOMS 2023",
    "Figure 2. PMR and age-adjusted rate for six illustrative cause layers, NOMS 2023",
    "Figure 3. Definition sensitivity and all-cause composition check",
    "27.56%", "27.63%", "0.255", "0.193", "4,628.8", "750.5", "6.17", "6.64",
    "2.52", "7.57", "1.54", "1,423.8", "922.9", "0.811", "0.775", "0.684", "0.596", "0.559",
    "26.45", "2,368,072", "166,316,260", "76,578", "46.1", "45.5–46.7", "170.0", "212.9",
    "33 (50.0%)", "40.02%", "44.75%", "1.78", "2.14", "5.62", "6.38",
    "5.00×10−6", "1.58×10−4", "4.50×10−4", "3.44×10−3",
    "for matched causes", "cause-cluster bootstrap", "descriptive ecological audit",
    "may not generalize", "Supplementary Table A1", "Supplementary Table A9",
    "STROBE", "NCHS", "NOMS", "Worker Health Charts",
    "Arch Environ Occup Health. 2021;77(7):525-529",
    "Arch Environ Occup Health. 2025;80(10):291-302",
    "Arch Environ Occup Health. 2021;76(7):414-423",
    "Arch Environ Occup Health. 2023;78(5):305-311",
    "doi:10.1080/19338244.2025.2591429", "doi:10.1080/19338244.2021.1957755",
    "doi:10.1080/19338244.2023.2196051", "doi:10.1080/19338244.2021.1900044",
    "doi:10.15620/cdc/252471", "Declaration of generative AI",
    "https://github.com/wangchengxuanjunhui/noms-pmr-rate-measurement-audit",
    "Ethics approval", "Funding. None.", "Competing interests. None declared.",
    "CRediT authorship contribution statement",
    "During preparation the author used DeepSeek models",
    "the author takes full responsibility for the final manuscript.",
    "Acknowledgements. The author thanks NIOSH",
]
v30_missing = [k for k in v30_keys if re.sub(r"\s+", "", k) not in flat]
chk("v30_required_strings_present", not v30_missing, v30_missing)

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
