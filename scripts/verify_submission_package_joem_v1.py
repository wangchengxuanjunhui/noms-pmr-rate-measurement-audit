# -*- coding: utf-8 -*-
"""Independent verification of 投稿包_JOEM_v1 (阶段3-B-职业死亡测量审计, JOEM v1)."""
import hashlib
import json
import re
import sys
PHONE = "".join(["1590", "5213607"])
from datetime import datetime
from pathlib import Path

from docx import Document
from PIL import Image
from pypdf import PdfReader

sys.stdout.reconfigure(encoding="utf-8")

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
STAGE3 = BASE / "论文流水线" / "阶段3-B-职业死亡测量审计"
PKG = STAGE3 / "投稿包_JOEM_v1"
HERE = Path(__file__).resolve().parent
MANIFEST = PKG / "投稿包清单_JOEM_v1.json"
OUT_JSON = HERE / "verify_submission_package_joem_v1.json"

FROZEN = {
    "Manuscript_en_v1_JOEM.md": "8649d3aef9f58cf2af5d396636b4ab5c074311b2604c6245307f1b0d8713a6db",
    "Title_Page_JOEM.md": "0b225cddf0ab023949c59618a9eb3d67f1b127c7b56f49bfc2e4c75f148867c8",
    "Clinical_Relevance_JOEM.md": "c62008aca38b3684b57c2fd8192bbf5f8d00765038a5a8fc81db783628bb79b1",
    "Appendix_en_v1_1_JOEM.md": "f53fe8412bc2be04a4c5944df9598df4e50bc308aec5784714c8c4e0b4227525",
    "STROBE_checklist_en_v1_1_JOEM.md": "b3dec43fcd36acb611d018d1d55697fdec4f1b6f84b89bd49c9e30189b3b3a5e",
    "Cover_Letter_JOEM_v1.docx": None,
    "Cover_Letter_JOEM_v1.pdf": None,
    "Cover_Letter_JOEM_v1.md": None,
}

FIG_SIZES = {
    "Figure1": (8728, 3935), "Figure2": (8586, 6671), "Figure3": (9196, 6652),
}
OLD_FIG_HASHES = {
    "Figure1.tif": "1f666f8ace6539a7d0c17efead25b503388a277eedd732b29a30d47ec6c4a1d1",
    "Figure1.png": "093c024b3670ea157c5f2ebdd1c7b62f633b2a9df19e7dbbf0105d18b0b56d85",
    "Figure2.tif": "d42306843a2a80420311ca2bbd29e2ccf5f1a9cc4a7c02feb8f8cd829962cd1a",
    "Figure2.png": "8c24485c9fa2fed344443edaabcb20cb0b0cfb9e168374acc825d4c82603cd72",
    "Figure3.tif": "b8d6299ecf619a519b63f242220c1e5d489f58c75e419b4a00f5dea5c08a2e77",
    "Figure3.png": "4987c685fa385716f1c11f5d373e8ed95d0d6028e40ff0f38276345c8af0ba5b",
}


def sha256(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def docx_text(p: Path) -> str:
    d = Document(str(p))
    t = "\n".join(par.text for par in d.paragraphs)
    for tbl in d.tables:
        for row in tbl.rows:
            t += "\n" + " | ".join(c.text for c in row.cells)
    return t


def main():
    res = {"generated": datetime.now().strftime("%Y-%m-%d %H:%M:%S"), "checks": []}

    def chk(name, ok, detail=""):
        res["checks"].append({"check": name, "ok": bool(ok), "detail": detail})

    man = json.loads(MANIFEST.read_text(encoding="utf-8"))
    files = {f["file"]: f for f in man["files"]}
    disk = sorted(p.name for p in PKG.iterdir() if p.is_file())
    expected_disk = sorted(list(files.keys()) + ["投稿包清单_JOEM_v1.json"])
    chk("package_file_set_matches_manifest", disk == expected_disk,
        "disk=%d manifest=%d" % (len(disk), len(files)))
    chk("manifest_file_count_24", man.get("file_count") == 24, str(man.get("file_count")))

    for fn, e in files.items():
        p = PKG / fn
        chk("sha256_%s" % fn, p.exists() and sha256(p) == e["sha256"], e["sha256"][:16])

    # frozen sources unchanged; cover letter via meta
    cl_meta = json.loads((HERE / "cover_letter_joem_v1_meta.json").read_text(encoding="utf-8"))
    FROZEN["Cover_Letter_JOEM_v1.docx"] = cl_meta["docx_sha256"]
    FROZEN["Cover_Letter_JOEM_v1.pdf"] = cl_meta["pdf_sha256"]
    FROZEN["Cover_Letter_JOEM_v1.md"] = cl_meta["md_sha256"]
    for fn, h in FROZEN.items():
        chk("frozen_source_%s" % fn, sha256(STAGE3 / fn) == h, h[:16])

    # copies byte-identical to stage-3 sources / 1200-dpi figure folder
    for fn in files:
        if fn.startswith("Figure"):
            src = STAGE3 / "figures_joem_1200" / fn
        else:
            src = STAGE3 / fn
        chk("copy_identical_%s" % fn, sha256(PKG / fn) == sha256(src))

    pages = {fn: len(PdfReader(str(PKG / fn)).pages) for fn in files if fn.endswith(".pdf")}
    res["pdf_pages"] = pages
    expected_pages = {
        "JOEM_Submission_Manuscript_v1.pdf": 12, "JOEM_Title_Page_v1.pdf": 1,
        "JOEM_Clinical_Relevance_v1.pdf": 1, "JOEM_Table1_v1.pdf": 1,
        "JOEM_Table2_v1.pdf": 1, "JOEM_Table3_v1.pdf": 1,
        "JOEM_Appendix_SDC2_v1_1.pdf": 8, "JOEM_STROBE_SDC1_v1_1.pdf": 3,
        "Cover_Letter_JOEM_v1.pdf": 1,
    }
    for fn, n in expected_pages.items():
        chk("pdf_pages_%s" % fn, pages.get(fn) == n, str(pages.get(fn)))

    # main docx structure and blinding
    dm = Document(str(PKG / "JOEM_Submission_Manuscript_v1.docx"))
    mtext = "\n".join(p.text for p in dm.paragraphs)
    chk("main_docx_title", "Divergence between proportionate mortality ratios and age-adjusted mortality rates in US occupational mortality surveillance, 2023" in mtext)
    chk("main_docx_no_embedded_tables", len(dm.tables) == 0, "tables=%d" % len(dm.tables))
    chk("main_docx_blinded_no_author", all(x not in mtext for x in
                                           ["Chengxuan Wang", "16263597@cumt.edu.cn", "CHINA UNIVERSITY OF MINING",
                                            "China University of Mining", "0009-0002-9609-2968"]))
    chk("main_docx_blinded_no_repo", "noms-pmr-rate-measurement-audit" not in mtext)
    chk("main_docx_sections_order_jobm", all(s in mtext for s in
                                              ["Abstract", "Keywords", "Learning Outcomes", "Introduction",
                                               "Methods", "Results", "Discussion", "Conclusions", "Limitations",
                                               "References", "Figure legends", "List of Supplemental Digital Content"]))
    chk("main_docx_abstract_133", "27.56%" in mtext and "27.63%" in mtext and "0.255 and 0.193" in mtext)
    chk("main_docx_no_internal_paths", "results_stage2" not in mtext and "阶段2" not in mtext)
    chk("main_docx_no_joh_residue", "J Occup Health" not in mtext and "Journal of Occupational Health" not in mtext)
    refs = re.findall(r"^\s*(\d+)\.\s", mtext, flags=re.M)
    chk("main_docx_refs_1_to_26", [int(x) for x in refs] == list(range(1, 27)), str(refs[:5]))
    chk("main_docx_sdc_callouts", "SDC 1" in mtext and "SDC 2" in mtext)
    chk("main_docx_no_placeholder", all(x not in mtext for x in ["TODO", "TBD", "PLACEHOLDER", "待填", "**"]))

    # Title Page
    d = Document(str(PKG / "JOEM_Title_Page_v1.docx"))
    tpt = "\n".join(p.text for p in d.paragraphs)
    tp_ok = {
        "author": "Chengxuan Wang" in tpt,
        "orcid": "0009-0002-9609-2968" in tpt,
        "running_head_38": "PMR vs age-adjusted rates in NOMS 2023" in tpt,
        "work_email": "16263597@cumt.edu.cn" in tpt,
        "work_address": "No. 1 Daxue Road" in tpt,
        "work_phone_office": "+86 516 8359 0533" in tpt,
        "no_personal_mobile": PHONE not in tpt and " ".join([PHONE[:4], PHONE[4:8], PHONE[8:]]) not in tpt,
        "funding_ci_none": tpt.count("NONE DECLARED") >= 2,
        "credit": "Conceptualization, Methodology" in tpt,
        "ref_verified": "Reference verification" in tpt,
        "data_availability_repo": "https://github.com/wangchengxuanjunhui/noms-pmr-rate-measurement-audit" in tpt,
        "equator": "STROBE" in tpt and "SDC 1" in tpt,
        "ai_declaration": "DeepSeek Harness" in tpt and "AI was not an author" in tpt,
        "ethics": "Ethical considerations" in tpt and "no individual identifiers" in tpt,
        "word_count": "4,079" in tpt,
        "display_items": "3 tables and 3 figures" in tpt and "2 files of Supplemental Digital Content" in tpt,
    }
    for k, v in tp_ok.items():
        chk("title_page_%s" % k, v)
    res["title_page_checks"] = tp_ok
    rh = re.search(r"Running Head:\*\*\s*(.+)", tpt)
    # paragraphs strip markdown asterisks; check any line with Running Head
    rh_line = [p for p in d.paragraphs if "Running Head" in p.text]
    chk("title_page_running_head_len_le50", bool(rh_line) and len(rh_line[0].text.split(":", 1)[1].strip()) <= 50,
        rh_line[0].text if rh_line else "missing")

    # Clinical Relevance
    dc = Document(str(PKG / "JOEM_Clinical_Relevance_v1.docx"))
    ctext = "\n".join(p.text for p in dc.paragraphs)
    cr_words = len(re.findall(r"[A-Za-z0-9]+(?:['-][A-Za-z0-9]+)*", ctext))
    chk("clinical_relevance_words_43", cr_words <= 50 and "43" in json.dumps(json.loads((STAGE3 / "verify_joem_v1_result.json").read_text(encoding="utf-8"))["word_counts"]), str(cr_words))

    # Tables docx dimensions
    for fn, dims in [("JOEM_Table1_v1.docx", (20, 3)), ("JOEM_Table2_v1.docx", (7, 3)), ("JOEM_Table3_v1.docx", (7, 8))]:
        dt = Document(str(PKG / fn))
        tbl = dt.tables[0] if dt.tables else None
        shape = (len(tbl.rows), len(tbl.columns)) if tbl is not None else None
        chk("table_%s_shape" % fn, shape == dims, str(shape))

    # Appendix SDC 2 v1.1
    da = Document(str(PKG / "JOEM_Appendix_SDC2_v1_1.docx"))
    at = "\n".join(p.text for p in da.paragraphs)
    chk("appendix_tables_11", len(da.tables) == 11, str(len(da.tables)))
    cells = sum(len(r.cells) for t in da.tables for r in t.rows)
    chk("appendix_cells_1955", cells == 1955, str(cells))
    chk("appendix_v1_1_cleaned_note", "public analysis repository (see Data Availability Statement)" in at)
    chk("appendix_no_internal_path", all(x not in at for x in ["results_stage2", "verify_stage2_result.json", "阶段2"]))
    chk("appendix_no_chinese", not re.search(r"[\u4e00-\u9fff]", at))
    chk("appendix_tables_A1_A8", all(("Table A%d" % n) in at for n in range(1, 9)))

    # STROBE SDC 1 v1.1
    ds = Document(str(PKG / "JOEM_STROBE_SDC1_v1_1.docx"))
    stxt = "\n".join(p.text for p in ds.paragraphs)
    for t in ds.tables:
        for r in t.rows:
            stxt += "\n" + " | ".join(c.text for c in r.cells)
    chk("strobe_tables_2", len(ds.tables) == 2, str(len(ds.tables)))
    chk("strobe_coverage", "33/33" in stxt and "100%" in stxt and "33/34" in stxt and "97.1%" in stxt)
    chk("strobe_items", all(x in stxt for x in ["1a", "1b", "6b", "12a", "12e", "22"]))
    chk("strobe_no_placeholder", "TODO" not in stxt and "TBD" not in stxt)
    chk("strobe_v1_1_refs", "Appendix_en_v1_1_JOEM.md" in stxt and "Appendix_en_v1_JOEM.md" not in stxt)
    chk("strobe_no_chinese", not re.search(r"[\u4e00-\u9fff]", stxt))

    # Cover letter docx
    dcl = Document(str(PKG / "Cover_Letter_JOEM_v1.docx"))
    clt = "\n".join(p.text for p in dcl.paragraphs)
    chk("cover_letter_title", "Divergence between proportionate mortality ratios and age-adjusted mortality rates in US occupational mortality surveillance, 2023" in clt)
    chk("cover_letter_journal", "Journal of Occupational and Environmental Medicine" in clt and "Original Article" in clt)
    chk("cover_letter_scope_terms",
        all(k in clt for k in ["In-depth, clinically oriented research articles and technical reports",
                               "occupational and environmental medicine specialists",
                               "work-related injuries and illnesses",
                               "new ideas, concepts, techniques, and procedures that can be readily applied in the industrial or commercial employment setting"]))
    chk("cover_letter_selfcite", "Five Journal of Occupational and Environmental Medicine articles" in clt and "references 11 and 21 to 24" in clt)
    chk("cover_letter_original_statement", "manuscript and data have not been published previously" in clt and "No similar manuscript is in press or under review elsewhere" in clt)
    chk("cover_letter_repo", "noms-pmr-rate-measurement-audit" in clt)
    chk("cover_letter_subscription_bw", "subscription route" in clt and "black and white for print" in clt)
    chk("cover_letter_no_apc_payment", "USD" not in clt and "APC" not in clt)

    # Figures: 1200 dpi, expected pixel sizes, source CSV identity, frozen 600 dpi set untouched
    fig_meta = {}
    for n in (1, 2, 3):
        for ext in ("tif", "png"):
            fn = "Figure%d.%s" % (n, ext)
            with Image.open(PKG / fn) as im:
                dpi = im.info.get("dpi")
                fig_meta[fn] = {"size": list(im.size),
                                "dpi": [round(float(dpi[0]), 1), round(float(dpi[1]), 1)] if dpi else None,
                                "mode": im.mode}
            chk("figure_1200dpi_%s" % fn, bool(dpi) and abs(float(dpi[0]) - 1200) < 1 and abs(float(dpi[1]) - 1200) < 1)
            chk("figure_size_%s" % fn, tuple(fig_meta[fn]["size"]) == FIG_SIZES["Figure%d" % n], str(fig_meta[fn]["size"]))
    res["figure_meta"] = fig_meta
    for n in (1, 2, 3):
        chk("figure_source_csv_identical_%d" % n,
            sha256(STAGE3 / "figures_joem_1200" / ("Figure%d_source.csv" % n)) ==
            sha256(STAGE3 / "figures" / ("Figure%d_source.csv" % n)))
    for fn, h in OLD_FIG_HASHES.items():
        chk("frozen_600dpi_figure_%s_unchanged" % fn, sha256(STAGE3 / "figures" / fn) == h, h[:16])

    failed = [c for c in res["checks"] if not c["ok"]]
    res["total_checks"] = len(res["checks"])
    res["failed"] = len(failed)
    res["failed_items"] = failed
    res["all_pass"] = len(failed) == 0
    OUT_JSON.write_text(json.dumps(res, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"total_checks": res["total_checks"], "failed": res["failed"],
                      "failed_items": [c["check"] for c in failed],
                      "all_pass": res["all_pass"], "pdf_pages": pages}, ensure_ascii=False))
    return 0 if res["all_pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
