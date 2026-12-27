# -*- coding: utf-8 -*-
import hashlib, importlib.util, io, json, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
WS = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
ROOT = WS / "论文流水线" / "阶段3-B-职业死亡测量审计"
OLD_DIR = WS / "论文流水线" / "_src" / "round020_noms" / "a_lane_stage6_20261227" / "joem_submission_v1"
OUT_DIR = WS / "论文流水线" / "_src" / "round020_noms" / "a_lane_stage6_20261227" / "joem_v1_1"
OUT_DIR.mkdir(parents=True, exist_ok=True)

spec = importlib.util.spec_from_file_location("bjsv1", OLD_DIR / "build_joem_submission_v1.py")
m = importlib.util.module_from_spec(spec)
spec.loader.exec_module(m)

def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()

sources = {
    "appendix": ROOT / "Appendix_en_v1_1_JOEM.md",
    "strobe": ROOT / "STROBE_checklist_en_v1_1_JOEM.md",
}
before = {k: sha(v) for k, v in sources.items()}

# override module source mapping (only these two are used by the builders)
m.S_FILES["appendix"] = sources["appendix"].name
m.S_FILES["strobe"] = sources["strobe"].name

ap_docx = ROOT / "JOEM_Appendix_SDC2_v1_1.docx"
ap_pdf = ROOT / "JOEM_Appendix_SDC2_v1_1.pdf"
st_docx = ROOT / "JOEM_STROBE_SDC1_v1_1.docx"
st_pdf = ROOT / "JOEM_STROBE_SDC1_v1_1.pdf"

ap_tables = m.build_appendix_docx(ap_docx)
st_tables = m.build_strobe_docx(st_docx)
ap_pages = m.convert_to_pdf(ap_docx, ap_pdf)
st_pages = m.convert_to_pdf(st_docx, st_pdf)

problems = []
parity = []
ap_txt, ap_n, ap_map = m.dump_pdf_text(ap_pdf)
st_txt, st_n, st_map = m.dump_pdf_text(st_pdf)
m.check_pdf_lines("appendix", sources["appendix"], ap_txt, problems, parity)
m.check_tables("appendix", sources["appendix"], ap_txt, problems, parity)
m.check_pdf_lines("strobe", sources["strobe"], st_txt, problems, parity)
m.check_tables("strobe", sources["strobe"], st_txt, problems, parity, encoding="utf-8-sig")

# extra checks: no internal path / Chinese chars in appendix & strobe PDF text
for name, txt in [("appendix", ap_txt), ("strobe", st_txt)]:
    for bad in ["阶段2-B-职业死亡测量审计", "results_stage2.json", "verify_stage2_result.json", "阶段2-B"]:
        if bad in txt:
            problems.append(f"{name}: internal token still present: {bad}")
    if any("\u4e00" <= ch <= "\u9fff" for ch in txt):
        problems.append(f"{name}: CJK character present in PDF text")
if ap_tables != 11: problems.append(f"appendix tables {ap_tables}")
if st_tables != 2: problems.append(f"strobe tables {st_tables}")

# docx structure
dd_ap, paras_ap, cells_ap = m.dump_docx_text(ap_docx)
dd_st, paras_st, cells_st = m.dump_docx_text(st_docx)
ap_shapes = [(len(t.rows), len(t.columns)) for t in dd_ap.tables]
st_shapes = [(len(t.rows), len(t.columns)) for t in dd_st.tables]
exp_ap = [(43,8),(38,14),(12,8),(13,6),(5,8),(23,10),(12,3),(11,7),(3,3),(31,9),(39,6)]
exp_st = [(35,5),(5,3)]
struct = [
    {"name": "appendix_table_shapes", "pass": ap_shapes == exp_ap, "detail": ap_shapes},
    {"name": "strobe_table_shapes", "pass": st_shapes == exp_st, "detail": st_shapes},
    {"name": "appendix_no_internal_path_docx", "pass": all(("阶段" not in p and "results_stage2" not in p and "verify_stage2" not in p) for p in paras_ap + [c for row in cells_ap for c in row]), "detail": ""},
    {"name": "strobe_no_internal_path_docx", "pass": all("阶段" not in p and "results_stage2" not in p for p in paras_st + [c for row in cells_st for c in row]), "detail": ""},
    {"name": "no_markdown_residue", "pass": all(tok not in "\n".join(paras_ap + paras_st) for tok in ["**", "## ", "`", "](http"]), "detail": ""},
    {"name": "source_hash_unchanged", "pass": before == {k: sha(v) for k, v in sources.items()}, "detail": before},
    {"name": "v1_files_untouched", "pass": sha(ROOT/"Appendix_en_v1_JOEM.md") == "56bf7fba1e347da6761c854abd2366cb2d34ca8b0c752884e5f2ac2af014d205" and sha(ROOT/"STROBE_checklist_en_v1_JOEM.md") == "aae071e485eca5e1ca2b66b0089f1f94302792afeccc7a76c34231b25ee91c57", "detail": ""},
]
sfail = [c for c in struct if not c["pass"]]
if sfail: problems.append("struct fail: " + ",".join(c["name"] for c in sfail))

meta = {
    "generated": __import__("datetime").datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
    "sources": {k: {"path": str(v), "bytes": v.stat().st_size, "sha256": sha(v)} for k, v in sources.items()},
    "outputs": {
        "appendix": {"docx": str(ap_docx), "docx_bytes": ap_docx.stat().st_size, "docx_sha256": sha(ap_docx),
                     "pdf": str(ap_pdf), "pdf_bytes": ap_pdf.stat().st_size, "pdf_sha256": sha(ap_pdf),
                     "pdf_pages": ap_n, "pdf_word_pages": ap_pages, "tables": ap_tables,
                     "docx_table_shapes": ap_shapes, "page_map": ap_map},
        "strobe": {"docx": str(st_docx), "docx_bytes": st_docx.stat().st_size, "docx_sha256": sha(st_docx),
                   "pdf": str(st_pdf), "pdf_bytes": st_pdf.stat().st_size, "pdf_sha256": sha(st_pdf),
                   "pdf_pages": st_n, "pdf_word_pages": st_pages, "tables": st_tables,
                   "docx_table_shapes": st_shapes, "page_map": st_map},
    },
    "parity": parity, "structure_checks": struct, "problems": problems,
    "all_pass": not problems and not sfail,
}
(OUT_DIR / "build_joem_sdc_v1_1_meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print(json.dumps({"all_pass": meta["all_pass"], "pages": {"appendix": (ap_n, ap_pages), "strobe": (st_n, st_pages)}, "parity": parity, "struct": [(c["name"], c["pass"]) for c in struct], "problems": problems}, ensure_ascii=False, indent=1))
sys.exit(0 if meta["all_pass"] else 1)
