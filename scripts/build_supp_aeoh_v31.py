import hashlib, json, pathlib

W = pathlib.Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
MAT = W / "论文流水线/阶段3-B-职业死亡测量审计"
SRC = W / "_src/round020_noms/retreat_r10"

src_app = MAT / "Supplementary_Appendix_Annals_v2.2_2026-12-31.md"
src_a9 = MAT / "Supplementary_Table_A9_Annals_v2.md"

n_ck = 0
def ck(cond, msg):
    global n_ck
    n_ck += 1
    assert cond, msg

sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()

ck(sha(src_app).startswith("4b4f4ab4"), "appendix v2.2 hash drift")
ck(sha(src_a9).startswith("cfd433a3"), "A9 md hash drift")
ck(src_app.stat().st_size == 32428, "appendix size drift")
ck(src_a9.stat().st_size == 2998, "A9 size drift")

app_lines = src_app.read_text(encoding="utf-8").splitlines()
a9_lines = src_a9.read_text(encoding="utf-8").splitlines()

old_title = (
    "## Measurement audit of proportionate mortality ratios and age-adjusted "
    "mortality rates in the US National Occupational Mortality Surveillance system, 2023"
)
new_title = "## PMR and Age-Adjusted Rate Disagreement in US Occupational Mortality, 2023"
old_meta = (
    "**Manuscript:** Manuscript_en_v2.2_Annals.md  **Target journal:** Annals of "
    "Epidemiology (Original article)  **Date:** 31 December 2026"
)
new_meta = (
    "**Manuscript:** Manuscript_en_v3.1_AEOH.md  **Target journal:** Archives of "
    "Environmental & Occupational Health (Full-Length Manuscript)  **Date:** 2 January 2027"
)

ck(app_lines[0] == "# Supplementary Appendix", "appendix heading drift")
ck(app_lines[2] == old_title, "old title line drift")
ck(app_lines[4] == old_meta, "old metadata line drift")
ck(a9_lines[0].startswith("**Supplementary Table A9."), "A9 heading drift")

i_hdr = next(i for i, l in enumerate(a9_lines) if l.startswith("| NOMS code |"))
ck(i_hdr == 2, "A9 table start drift")

new_lines = list(app_lines)
new_lines[2] = new_title
new_lines[4] = new_meta

a9_title = (
    "### Table A9. Comparison of NOMS 2023 All Occupations age-adjusted rates "
    "with NCHS 2023 national age-adjusted rates"
)
a9_block = [a9_title, ""] + a9_lines[i_hdr:]
combined = "\n".join(new_lines).rstrip("\n") + "\n\n" + "\n".join(a9_block).rstrip("\n") + "\n"

ck(old_title not in combined, "old title remains")
ck(old_meta not in combined, "old metadata remains")
for bad in ["Annals", "v2.2", "31 December 2026", "Original article"]:
    ck(bad not in combined, f"stale token {bad}")
for k in range(1, 10):
    ck(combined.count(f"### Table A{k}.") == 1, f"Table A{k} heading count")

orig_rows = [l for l in app_lines if l.startswith("|")]
a9_rows = [l for l in a9_lines if l.startswith("|")]
new_rows = [l for l in combined.splitlines() if l.startswith("|")]
ck(new_rows == orig_rows + a9_rows, "table rows changed")
ck(len(new_rows) == len(orig_rows) + len(a9_rows), "table row count")

combined_lines = combined.splitlines()
for i, l in enumerate(app_lines):
    if i not in (2, 4):
        ck(l in combined_lines, f"non-metadata line lost at {i+1}")
for l in a9_lines[i_hdr:]:
    ck(l in combined_lines, "A9 body line lost")

out_mat = MAT / "Supplementary_Appendix_AEOH_v3.1_20270102.md"
out_src = SRC / out_mat.name
out_mat.write_text(combined, encoding="utf-8")
out_src.write_bytes(out_mat.read_bytes())
ck(out_mat.read_bytes() == out_src.read_bytes(), "two copies differ")

h_out = sha(out_mat)
res = {
    "output": out_mat.name,
    "bytes": out_mat.stat().st_size,
    "lines": len(combined_lines),
    "sha256": h_out,
    "sources": {
        src_app.name: {"bytes": src_app.stat().st_size, "sha256": sha(src_app)},
        src_a9.name: {"bytes": src_a9.stat().st_size, "sha256": sha(src_a9)},
    },
    "tables": [f"A{k}" for k in range(1, 10)],
    "table_rows": len(new_rows),
    "assertions": n_ck,
    "changes": [
        "line 3 title -> AEOH manuscript title",
        "line 5 manuscript/journal/date pointer -> Manuscript_en_v3.1_AEOH.md / Archives of Environmental & Occupational Health (Full-Length Manuscript) / 2 January 2027",
        "A9 appended as ### Table A9 heading with table body byte-identical to source A9",
    ],
    "numeric_changes": 0,
    "copies_identical": True,
}
(SRC / "build_supp_aeoh_v3_1_result.json").write_text(
    json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8"
)
print(json.dumps(res, ensure_ascii=False, indent=2))
