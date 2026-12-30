# -*- coding: utf-8 -*-
"""Verify the Annals of Epidemiology v2.2 (sole-author) submission package for retreat lane R-05 (2026-12-31)."""
import hashlib
import json
import re
import sys
import zipfile
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

from docx import Document
PHONE = "".join(["1590", "5213607"])

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
STAGE3 = ROOT / "阶段3-B-职业死亡测量审计"
R05 = ROOT / "_src" / "round020_noms" / "retreat_r05"
PKG = STAGE3 / "投稿包_Annals_v2.2"
PKG_V21 = STAGE3 / "投稿包_Annals_v2.1"
MS = STAGE3 / "Manuscript_en_v2.2_Annals.md"
MS_V21 = STAGE3 / "Manuscript_en_v2.1_Annals.md"
V2 = STAGE3 / "Manuscript_en_v2_Annals.md"
PROOF = STAGE3 / "GateA_proof_Manuscript_en_v2.2_Annals.docx"
STROBE_MD = STAGE3 / "STROBE_checklist_en_v2.2_Annals.md"
TABLE_A9_MD = STAGE3 / "Supplementary_Table_A9_Annals_v2.md"
APPENDIX_MD = STAGE3 / "Supplementary_Appendix_Annals_v2.2_2026-12-31.md"
APPENDIX_MD_V21 = STAGE3 / "Supplementary_Appendix_Annals_v2.1_2026-12-30.md"
TITLE_MD = STAGE3 / "Title_Page_Annals_v2.2_2026-12-31.md"
COVER_MD = STAGE3 / "Cover_Letter_Annals_v2.2_2026-12-31.md"
HIGHLIGHTS_MD = STAGE3 / "Highlights_Annals_v2.2_2026-12-31.md"
FIG_DIR = STAGE3 / "figures_joem_1200"
OUT = R05 / "verify_submission_package_annals_v2_2_result.json"

checks = []


def ck(name, cond, detail=""):
    checks.append({"check": name, "pass": bool(cond), "detail": str(detail)[:400]})


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def docx_text(p: Path) -> str:
    d = Document(str(p))
    parts = [x.text for x in d.paragraphs]
    for t in d.tables:
        for row in t.rows:
            for cell in row.cells:
                parts.append(cell.text)
    return "\n".join(parts)


def cell_rows(t):
    return [[c.text.strip() for c in row.cells] for row in t.rows]


def tables_cells(p: Path):
    d = Document(str(p))
    return [[[c.text for c in r.cells] for r in t.rows] for t in d.tables]


# ---------------------------------------------------------------- frozen sources
ck("source_ms_sha", sha(MS) == "d1754a63ff693455dfca6cf0477d3b0df7d3e83a764936212220eb498342411a", sha(MS)[:16])
ck("source_ms_213_lines_37720", len(MS.read_text(encoding="utf-8").splitlines()) == 213 and MS.stat().st_size == 37720)
ck("source_v21_sha_unchanged", sha(MS_V21) == "c5cfb55529fe33124ceab2e940f791ad3e81242197997846bf9661ed6249a3f8", sha(MS_V21)[:16])
ck("source_v2_sha_unchanged", sha(V2) == "4cec157d14aace8431df5e17bca8b437bcd8c67b19a18f64ffbc0db3cfe352c1", sha(V2)[:16])
ck("source_proof_sha_unchanged", sha(PROOF) == "b034cd2efbb36716664c0bc151e65010b97132f1ed03db844a2081b05f81d38c", sha(PROOF)[:16])
ck("source_strobe_sha", sha(STROBE_MD) == "478c85e5dc6075d5287303eabc7e61c796c5fc70b355d2cb3516a9516c1d56fa", sha(STROBE_MD)[:16])
ck("source_table_a9_sha_unchanged", sha(TABLE_A9_MD) == "cfd433a36071767061f7c585bfcb0fc459ba9716af405b861b155080f9837101", sha(TABLE_A9_MD)[:16])
ck("source_appendix_v22_sha", sha(APPENDIX_MD) == "4b4f4ab4b1dd33c24b2bf8387cd61fea822ff41ec13ee15c1bb608198538b0fd", sha(APPENDIX_MD)[:16])
ck("source_appendix_v21_sha_unchanged", sha(APPENDIX_MD_V21) == "0a22d236c58a55e64a09139cd08c8fb9787a03913b266c6d22dd58ec12208171", sha(APPENDIX_MD_V21)[:16])
ck("source_appendix_joh_sha_unchanged", sha(STAGE3 / "Appendix_en_v2_JOH.md") == "f63fd829f13460524ab2620d1098ddeb76697f06b7fb165ce8e52eb6b4aa30b4", sha(STAGE3 / "Appendix_en_v2_JOH.md")[:16])
ck("source_title_sha", sha(TITLE_MD) == "379f63024973bdf0bb3281333b61716d80005277d982ee1c4af651a4f8cd60c8", sha(TITLE_MD)[:16])
ck("source_cover_sha", sha(COVER_MD) == "4bb14be955b9dcb68e162c15eb8af5231d3587836f91806cda7da98e4b91d945", sha(COVER_MD)[:16])
ck("source_highlights_sha", sha(HIGHLIGHTS_MD) == "31ed2e2d83cbb56132c74ff32b4cfff3cab8a474d8254bb3b15fd926d5519bcd", sha(HIGHLIGHTS_MD)[:16])

# appendix v2.2 differs from v2.1 in exactly 1 changed line, 2 replacements
apx_old = APPENDIX_MD_V21.read_text(encoding="utf-8").splitlines()
apx_new = APPENDIX_MD.read_text(encoding="utf-8").splitlines()
diff_lines = [i + 1 for i, (a, b) in enumerate(zip(apx_old, apx_new)) if a != b]
ck("appendix_diff_exactly_line5", len(apx_old) == len(apx_new) == 297 and diff_lines == [5], diff_lines)
ck("appendix_header_updated", "**Manuscript:** Manuscript_en_v2.2_Annals.md" in apx_new[4] and "**Date:** 31 December 2026" in apx_new[4], apx_new[4][:160])
hl_old_lines = [l for l in (STAGE3 / "Highlights_Annals_v2.1_2026-12-30.md").read_text(encoding="utf-8").splitlines()]
ck("highlights_identical_to_v21", HIGHLIGHTS_MD.read_text(encoding="utf-8").splitlines() == hl_old_lines)

# ---------------------------------------------------------------- manifest & file set
man = json.loads((PKG / "UPLOAD_MANIFEST.json").read_text(encoding="utf-8"))
ck("manifest_journal", man["journal"] == "Annals of Epidemiology (Elsevier)", man["journal"])
ck("manifest_article_type", man["article_type"] == "Original article", man["article_type"])
ck("manifest_total_files_13", man["total_files"] == 13 and len(man["files"]) == 13, man["total_files"])
ck("manifest_total_bytes", man["total_bytes"] == sum(f["bytes"] for f in man["files"]), man["total_bytes"])
ck("manifest_companion_ms", man["companion_manuscript_md"]["sha256"] == sha(MS) and man["companion_manuscript_md"]["name"] == "Manuscript_en_v2.2_Annals.md", man["companion_manuscript_md"]["sha256"][:16])
ck("manifest_proof_sha", man["gate_a_proof_docx_sha256"] == "b034cd2efbb36716664c0bc151e65010b97132f1ed03db844a2081b05f81d38c")
pkg_files = sorted(p.name for p in PKG.iterdir() if p.is_file())
ck("package_exact_file_set", pkg_files == sorted([f["name"] for f in man["files"]] + ["UPLOAD_MANIFEST.json"]), pkg_files)
for f in man["files"]:
    p = PKG / f["name"]
    ck("file_bytes:" + f["name"], p.exists() and p.stat().st_size == f["bytes"], p.stat().st_size if p.exists() else "missing")
    ck("file_sha:" + f["name"], p.exists() and sha(p) == f["sha256"], f["sha256"][:12])

# ---------------------------------------------------------------- manuscript docx
ms_docx = PKG / "Manuscript_en_v2.2_Annals.docx"
ck("manuscript_docx_sha", sha(ms_docx) == "4b8ccabefa13e93a4f3d05354e991ef9ea80e084b9c896198c8b1f1fa4f5da67", sha(ms_docx)[:16])
z1 = zipfile.ZipFile(PROOF)
z2 = zipfile.ZipFile(ms_docx)
ck("ms_zip_same_entries", z1.namelist() == z2.namelist(), (len(z1.namelist()), len(z2.namelist())))
diff = [n for n in z1.namelist() if n != "docProps/core.xml" and z1.read(n) != z2.read(n)]
ck("ms_zip_only_core_changed", diff == [], diff)
core = z2.read("docProps/core.xml").decode("utf-8")
ck("ms_core_title_clean", "Divergence between proportionate mortality ratios and age-adjusted rates in US occupational mortality surveillance, 2023: a cross-sectional measurement audit of the National Occupational Mortality Surveillance system</dc:title>" in core, core[:120])
ck("ms_core_subject_clean", "Annals of Epidemiology Original Article v2.2 submission manuscript" in core and "Gate A proof" not in core)
ck("ms_core_creator_empty", "<dc:creator></dc:creator>" in core)
ck("ms_core_lastmod_empty", "<cp:lastModifiedBy></cp:lastModifiedBy>" in core)
dms = Document(str(ms_docx))
dproof = Document(str(PROOF))
ck("ms_paragraph_text_equals_proof", [p.text for p in dms.paragraphs] == [p.text for p in dproof.paragraphs])
ck("ms_tables_equal_proof", [[c.text for r in t.rows for c in r.cells] for t in dms.tables] ==
   [[c.text for r in t.rows for c in r.cells] for t in dproof.tables])
ck("ms_table_shapes", [(len(t.rows), len(t.columns)) for t in dms.tables] == [(20, 3), (7, 3), (7, 8)],
   [(len(t.rows), len(t.columns)) for t in dms.tables])
ck("ms_inline_shapes_3", len(dms.inline_shapes) == 3, len(dms.inline_shapes))
ck("ms_media_3", len([n for n in z2.namelist() if n.startswith("word/media/")]) == 3)
mstext = "\n".join(p.text for p in dms.paragraphs)
ck("ms_core_props_title", dms.core_properties.title.startswith("Divergence between proportionate mortality ratios"), dms.core_properties.title[:60])
ck("ms_core_props_author_empty", dms.core_properties.author == "", repr(dms.core_properties.author))
for token in ["27.56%", "27.63%", "2.52 to 7.57", "4,628.8", "750.5", "196 of 736", "151 of 568",
              "cause-cluster bootstrap", "for matched causes", "may not generalize",
              "descriptive binomial intervals", "Reference", "Supplementary Table A1",
              "Declaration of generative AI", "https://github.com/wangchengxuanjunhui/noms-pmr-rate-measurement-audit"]:
    ck("ms_text:" + token, token in mstext, token)
for token in ["The author declares no competing interests.",
              "Chengxuan Wang: Conceptualization, Data curation, Formal analysis, Investigation, Methodology, Software, Validation, Visualization, Writing \u2013 original draft, Writing \u2013 review & editing.",
              "During the preparation of this work the author used DeepSeek models (deepseek-v4-pro, deepseek-flash)",
              "the author takes full responsibility for the final manuscript.",
              "The author thanks the National Institute for Occupational Safety and Health"]:
    ck("ms_sole_author:" + token[:44], token in mstext, token[:70])
for bad in ["Weihua Yang", "weihua.yang", "ORCID 0000-0002-2849-2786", "The authors declare",
            "The authors used", "The authors thank", "co-author", "second author"]:
    ck("ms_sole_absent:" + bad, bad not in mstext, bad)
ck("ms_no_gatea_proof_word", "Gate A" not in mstext and "proof" not in mstext.lower())
ck("ms_no_joem_joh", "JOEM" not in mstext and "Journal of Occupational Health" not in mstext)
ck("ms_no_phone", PHONE not in mstext)
ck("ms_no_old_versions", "Manuscript_en_v2.1" not in mstext and "Manuscript_en_v2_Annals" not in mstext)

# ---------------------------------------------------------------- title page docx
tp_docx = PKG / "Title_Page_Annals_v2.2_2026-12-31.docx"
tpt = docx_text(tp_docx)
for token in ["Title Page", "Original article",
              "Divergence between proportionate mortality ratios and age-adjusted rates in US occupational mortality surveillance, 2023: a cross-sectional measurement audit of the National Occupational Mortality Surveillance system",
              "Chengxuan Wang (sole author and corresponding author), ORCID 0009-0002-9609-2968",
              "Corresponding author: Chengxuan Wang",
              "16263597@cumt.edu.cn", "occupational mortality, proportionate mortality ratio",
              "Main text 2,997 words", "Introduction 406, Methods 881, Results 1,013, Discussion 625, Conclusions 72",
              "Structured abstract 194 words", "(198 including)", "7 keywords", "3 tables", "3 figures",
              "27 references", "5 articles published in Annals of Epidemiology",
              "CRediT authorship contribution statement",
              "Chengxuan Wang: Conceptualization, Data curation, Formal analysis, Investigation, Methodology, Software, Validation, Visualization, Writing \u2013 original draft, Writing \u2013 review & editing.",
              "The author declares no competing interests.", "Declaration of generative AI", "Funding:",
              "Competing interests:", "Ethics approval and consent to participate", "Consent for publication",
              "Data availability statement", "https://github.com/wangchengxuanjunhui/noms-pmr-rate-measurement-audit",
              "STROBE", "Acknowledgements", "Supplementary Table A9",
              "AEP-D-26-02449", "withdrawn on 31 December 2026 to correct the author list"]:
    ck("title_text:" + token[:48], token in tpt, token[:60])
for bad in ["Weihua Yang", "weihua.yang", "ORCID 0000-0002-2849-2786", "The authors", "Supervision"]:
    ck("title_sole_absent:" + bad, bad not in tpt, bad)
ck("title_no_phone", PHONE not in tpt)
ck("title_no_joem_joh_hr", all(b not in tpt for b in ["JOEM", "Journal of Occupational", "Health Reports", "JOH"]))
ck("title_author_metadata_empty", Document(str(tp_docx)).core_properties.author == "")
ck("title_core_title", "Title Page - Manuscript_en_v2.2_Annals" in Document(str(tp_docx)).core_properties.title)

# ---------------------------------------------------------------- cover letter docx
cl_docx = PKG / "Cover_Letter_Annals_v2.2_2026-12-31.docx"
clt = docx_text(cl_docx)
for token in ["Cover Letter", "31 December 2026", "The Editors", "Annals of Epidemiology", "Original article submission",
              "Population based methods to describe health and disease and their determinants",
              "Assessments of local and state public health data and programs using epidemiologic methods",
              "(i) Appropriateness of the dataset", "(ii) Key intricacies of the data and how they were addressed",
              "290 cached query responses", "42 cause categories yielded 37 analyzable causes",
              "24 PMR groups and 23 rate groups", "at most 18 matched industry groups",
              "Current Population Survey workforce denominator", "27.56%", "27.63%", "40.02%", "44.75%",
              "0.255 and 0.193", "2.5 to 7.6", "five articles published in Annals of Epidemiology",
              "JOEM-26-12945", "29 December 2026", "AEP-D-26-02449",
              "withdrawn on 31 December 2026 to correct the author list",
              "sole author and corresponding author", "not under consideration elsewhere",
              "16263597@cumt.edu.cn"]:
    ck("cover_text:" + token[:45], token in clt, token[:60])
for bad in ["Weihua Yang", "weihua.yang", "On behalf of", "Supervision"]:
    ck("cover_sole_absent:" + bad, bad not in clt, bad)
ck("cover_no_funding_or_decl", not any(b in clt.lower() for b in ["funding", "competing interest", "suggested reviewer"]))
ck("cover_no_phone", PHONE not in clt)
ck("cover_single_page", json.loads((R05 / "submission_package_annals_v2_2_build_meta.json").read_text(encoding="utf-8"))
   ["page_counts"]["Cover_Letter_Annals_v2.2_2026-12-31.docx"]["pages"] == 1)

# ---------------------------------------------------------------- highlights
hl_docx = PKG / "Highlights_Annals_v2.2_2026-12-31.docx"
hl_lines = [l.strip()[2:] for l in HIGHLIGHTS_MD.read_text(encoding="utf-8").splitlines() if l.strip().startswith("- ")]
ck("highlights_count_4", len(hl_lines) == 4, len(hl_lines))
for i, b in enumerate(hl_lines, 1):
    ck(f"highlight_{i}_le_85", len(b) <= 85, f"{len(b)}: {b}")
hlt = docx_text(hl_docx)
for b in hl_lines:
    ck("highlights_docx_has:" + b[:30], b in hlt, b[:40])
ck("highlights_no_phone", PHONE not in hlt)


# ---------------------------------------------------------------- tables 1-3 docx vs v2.2 md
def parse_ms_tables(md_path: Path):
    lines = md_path.read_text(encoding="utf-8").splitlines()
    out = {}
    i, n = 0, len(lines)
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
            while j < n and not lines[j].strip():
                j += 1
            note = lines[j].strip() if j < n and lines[j].strip().startswith("Note.") else ""
            raw = []
            for ln in block:
                if set(ln.replace("|", "").replace(":", "").replace("-", "").strip()) == set():
                    continue
                cells = [c.strip() for c in ln.strip().strip("|").split("|")]
                raw.append(cells)
            out[cap.split(".")[0]] = {"caption": cap, "rows": raw, "note": note}
            i = j + 1
            continue
        i += 1
    return out


ms_tabs = parse_ms_tables(MS)
ms_tabs_v21 = parse_ms_tables(MS_V21)
ck("tables_identical_to_v21_md", all(ms_tabs[k]["rows"] == ms_tabs_v21[k]["rows"] for k in ms_tabs), "scientific tables unchanged")
total_cells = 0
for tno, key in [("1", "Table 1"), ("2", "Table 2"), ("3", "Table 3")]:
    src = ms_tabs[key]
    doc = Document(str(PKG / f"Table{tno}_Annals_v2.2.docx"))
    ck(f"table{tno}_shape", len(doc.tables) == 1 and
       (len(doc.tables[0].rows), len(doc.tables[0].columns)) == (len(src["rows"]), len(src["rows"][0])),
       (len(doc.tables[0].rows), len(doc.tables[0].columns)))
    got = cell_rows(doc.tables[0])
    ck(f"table{tno}_cells_match_md", got == src["rows"], "" if got == src["rows"] else got[:2])
    nonempty = sum(1 for r in got for c in r if c)
    total_cells += nonempty
    ck(f"table{tno}_nonempty_cells", nonempty > 0, nonempty)
    paras = [p.text for p in doc.paragraphs]
    ck(f"table{tno}_caption", any(src["caption"] in p for p in paras), src["caption"][:50])
    ck(f"table{tno}_note", any(src["note"][:60] in p for p in paras if p.strip()), src["note"][:50])
    ck(f"table{tno}_no_phone", PHONE not in "\n".join(paras) + "".join(c for r in got for c in r))
ck("tables_nonempty_cells_137", total_cells == 137, total_cells)
# table docx text cells identical to v2.1 package
for tno in ("1", "2", "3"):
    a = tables_cells(PKG / f"Table{tno}_Annals_v2.2.docx")
    b = tables_cells(PKG_V21 / f"Table{tno}_Annals_v2.1.docx")
    ck(f"table{tno}_docx_cells_equal_v21", a == b)

# ---------------------------------------------------------------- figures
from PIL import Image
exp_dims = {1: (8728, 3935), 2: (8586, 6671), 3: (9196, 6652)}
for i in (1, 2, 3):
    p = PKG / f"Figure{i}.tif"
    ck(f"figure{i}_hash_equals_source", sha(p) == sha(FIG_DIR / f"Figure{i}.tif"))
    im = Image.open(p)
    ck(f"figure{i}_format_tiff", im.format == "TIFF", im.format)
    ck(f"figure{i}_dims", im.size == exp_dims[i], im.size)
    dpi = tuple(round(float(x)) for x in im.info.get("dpi", (0, 0)))
    ck(f"figure{i}_dpi_1200", dpi == (1200, 1200), dpi)

# ---------------------------------------------------------------- appendix md and docx
apt = APPENDIX_MD.read_text(encoding="utf-8")
ap_lines = apt.splitlines()
ck("appendix_md_297_lines", len(ap_lines) == 297, len(ap_lines))
ck("appendix_md_header", "**Manuscript:** Manuscript_en_v2.2_Annals.md" in apt and "Annals of Epidemiology (Original article)" in apt and "31 December 2026" in apt)
ck("appendix_md_no_v21_pointer", "v2.1" not in apt and "30 December 2026" not in apt)
for bad in ["JOH", "Journal of Occupational Health", "Manuscript_en_v2_JOH", "analysable", "Analysable"]:
    ck("appendix_md_no:" + bad, bad not in apt, bad)
for k in range(1, 9):
    ck(f"appendix_md_table_A{k}", f"Table A{k}." in apt, f"A{k}")
ap_docx = PKG / "Supplementary_Appendix_Annals_v2.2_2026-12-31.docx"
dap = Document(str(ap_docx))
ap_shapes = [(len(t.rows), len(t.columns)) for t in dap.tables]
ck("appendix_docx_11_tables", ap_shapes == [(43, 8), (38, 14), (12, 8), (13, 6), (5, 8), (23, 10),
                                            (12, 3), (11, 7), (3, 3), (31, 9), (39, 6)], ap_shapes)
apt_docx = docx_text(ap_docx)
ck("appendix_docx_header", "Manuscript_en_v2.2_Annals.md" in apt_docx and "Annals of Epidemiology (Original article)" in apt_docx and "31 December 2026" in apt_docx)
for bad in ["JOH", "Journal of Occupational Health", "Manuscript_en_v2_JOH", "analysable", "Analysable", "JOEM", PHONE, "v2.1", "30 December 2026"]:
    ck("appendix_docx_no:" + bad, bad not in apt_docx, bad)
ck("appendix_docx_no_cjk", not any("\u4e00" <= ch <= "\u9fff" for ch in apt_docx))
ck("appendix_docx_no_internal_path", all(b not in apt_docx for b in ["阶段2", "results_stage2", "verify_stage2"]))
ck("appendix_docx_no_md_residue", "**" not in apt_docx and "## " not in apt_docx and "`" not in apt_docx)
ap_cells_v22 = tables_cells(ap_docx)
ap_cells_v21 = tables_cells(PKG_V21 / "Supplementary_Appendix_Annals_v2.1_2026-12-30.docx")
ck("appendix_docx_tables_equal_v21", ap_cells_v22 == ap_cells_v21)
ck("appendix_docx_author_empty", Document(str(ap_docx)).core_properties.author == "")

# ---------------------------------------------------------------- Table A9 docx
d9 = Document(str(PKG / "Supplementary_Table_A9_Annals_v2.docx"))
ck("table_a9_one_table", len(d9.tables) == 1, len(d9.tables))
ck("table_a9_shape_16x5", (len(d9.tables[0].rows), len(d9.tables[0].columns)) == (16, 5),
   (len(d9.tables[0].rows), len(d9.tables[0].columns)))
t9_text = docx_text(PKG / "Supplementary_Table_A9_Annals_v2.docx")
for token in ["Supplementary Table A9", "4628.8", "750.5", "6.17", "7.57", "2.52", "17e7c38f",
              "NOMS/NCHS ratio", "Note."]:
    ck("table_a9_text:" + token, token in t9_text, token)
ck("table_a9_no_joh_joem_phone", all(b not in t9_text for b in ["JOH", "JOEM", PHONE]))
a9_md_rows = []
for ln in TABLE_A9_MD.read_text(encoding="utf-8").splitlines():
    s = ln.strip()
    if s.startswith("|") and not re.fullmatch(r"\|[\s:\-|]+\|", s):
        a9_md_rows.append([c.strip() for c in s.strip("|").split("|")])
ck("table_a9_cells_match_md", cell_rows(d9.tables[0]) == a9_md_rows,
   "" if cell_rows(d9.tables[0]) == a9_md_rows else (cell_rows(d9.tables[0])[:2], a9_md_rows[:2]))
ck("table_a9_cells_equal_v21", tables_cells(PKG / "Supplementary_Table_A9_Annals_v2.docx") ==
   tables_cells(PKG_V21 / "Supplementary_Table_A9_Annals_v2.docx"))

# ---------------------------------------------------------------- STROBE docx
ds = Document(str(PKG / "STROBE_checklist_en_v2.2_Annals.docx"))
ck("strobe_two_tables", [(len(t.rows), len(t.columns)) for t in ds.tables] == [(7, 3), (35, 5)],
   [(len(t.rows), len(t.columns)) for t in ds.tables])
st_text = docx_text(PKG / "STROBE_checklist_en_v2.2_Annals.docx")
for token in ["STROBE checklist", "31/31 = 100.0%", "Reported", "Applicable subitems total", "31", "34",
              "Not applicable", "Item 21", "Manuscript_en_v2.2_Annals.md", "v2.2"]:
    ck("strobe_text:" + token, token in st_text, token)
for bad in ["Chengxuan", "Weihua", "cumt", "ORCID", "Xuzhou", "wangchengxuanjunhui", "16263597", PHONE]:
    ck("strobe_no_identity:" + bad, bad not in st_text, bad)
ck("strobe_no_joh", "JOH" not in st_text and "JOEM" not in st_text)
ck("strobe_author_empty", Document(str(PKG / "STROBE_checklist_en_v2.2_Annals.docx")).core_properties.author == "")

# ---------------------------------------------------------------- page counts and md text gates inputs
meta = json.loads((R05 / "submission_package_annals_v2_2_build_meta.json").read_text(encoding="utf-8"))
pc = meta["page_counts"]
ck("page_ms_22", pc["Manuscript_en_v2.2_Annals.docx"]["pages"] == 22, pc["Manuscript_en_v2.2_Annals.docx"]["pages"])
ck("page_title_1", pc["Title_Page_Annals_v2.2_2026-12-31.docx"]["pages"] == 1, pc["Title_Page_Annals_v2.2_2026-12-31.docx"]["pages"])
ck("page_cover_1", pc["Cover_Letter_Annals_v2.2_2026-12-31.docx"]["pages"] == 1, pc["Cover_Letter_Annals_v2.2_2026-12-31.docx"]["pages"])
ck("page_highlights_1", pc["Highlights_Annals_v2.2_2026-12-31.docx"]["pages"] == 1)
ck("page_table1_1", pc["Table1_Annals_v2.2.docx"]["pages"] == 1)
ck("page_table2_1", pc["Table2_Annals_v2.2.docx"]["pages"] == 1)
ck("page_table3_1", pc["Table3_Annals_v2.2.docx"]["pages"] == 1)
ck("page_appendix_8", pc["Supplementary_Appendix_Annals_v2.2_2026-12-31.docx"]["pages"] == 8,
   pc["Supplementary_Appendix_Annals_v2.2_2026-12-31.docx"]["pages"])
ck("page_a9_1", pc["Supplementary_Table_A9_Annals_v2.docx"]["pages"] == 1)
ck("page_strobe_4", pc["STROBE_checklist_en_v2.2_Annals.docx"]["pages"] == 4,
   pc["STROBE_checklist_en_v2.2_Annals.docx"]["pages"])
ck("build_tables_counts", meta["tables"] == {"Table 1": {"rows": 20, "cols": 3}, "Table 2": {"rows": 7, "cols": 3},
                                              "Table 3": {"rows": 7, "cols": 8}}, meta["tables"])
ck("build_appendix_11_strobe_2", meta["appendix_tables"] == 11 and meta["strobe_tables"] == 2)
ck("build_manifest_sha", meta["manifest_sha256"] == sha(PKG / "UPLOAD_MANIFEST.json"))
ck("build_manifest_bytes", meta["manifest_bytes"] == (PKG / "UPLOAD_MANIFEST.json").stat().st_size)

# v2.2 proof metadata consistency with package
gp = json.loads((R05 / "gate_a_proof_en_v2_2_Annals_meta.json").read_text(encoding="utf-8"))
ck("proof_line_numbers_2_450", gp["line_number_min"] == 2 and gp["line_number_max"] == 450 and gp["line_number_tokens"] == 449,
   (gp["line_number_min"], gp["line_number_max"], gp["line_number_tokens"]))
ck("proof_tables_3_cells_137", gp["docx_tables"] == 3 and gp["table_cells_nonempty"] == 137)
ck("proof_no_weihua", gp["absent_checks_failed"] == [] and gp["absent_checks_pass"] == gp["absent_checks_total"] == 29,
   (gp["absent_checks_pass"], gp["absent_checks_total"]))
ck("proof_text_checks_all_pass", gp["text_checks_pass"] == gp["text_checks_total"] == 117 and gp["all_text_checks_pass"] is True)
ck("proof_pages_22", gp["pdf_pages"] == 22)

# markdown source docs: no forbidden punctuation / phone / em-dash
for name, txt in [("title", TITLE_MD.read_text(encoding="utf-8")), ("cover", COVER_MD.read_text(encoding="utf-8")),
                  ("highlights", HIGHLIGHTS_MD.read_text(encoding="utf-8")), ("appendix", apt)]:
    ck("md_no_fullwidth_semi:" + name, "；" not in txt)
    ck("md_no_cn_dash:" + name, "——" not in txt)
    ck("md_no_phone:" + name, PHONE not in txt)
for name, txt in [("title", TITLE_MD.read_text(encoding="utf-8")), ("cover", COVER_MD.read_text(encoding="utf-8"))]:
    ck("md_no_old_author:" + name, all(b not in txt for b in ["Weihua", "weihua", "Supervision", "ORCID 0000-0002-2849-2786"]))

passed = sum(1 for c in checks if c["pass"])
failed = [c for c in checks if not c["pass"]]
res = {"checks_total": len(checks), "passed": passed, "failed": len(failed), "failures": failed[:30],
       "checks": checks}
OUT.write_text(json.dumps(res, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print(json.dumps({"checks_total": len(checks), "passed": passed, "failed": len(failed), "failures": failed[:10]},
                 ensure_ascii=False, indent=1))
sys.exit(0 if not failed else 1)
