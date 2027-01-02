# -*- coding: utf-8 -*-
"""Build the README for the R-10 AEOH v3.1 repository sync (2027-01-02).

Reads the remote README snapshot at commit cd8942136b and updates the status,
layout, reproduction and file-count sections.
"""
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import r10_repo_filelist as FL

SOURCE_README = os.path.join(FL.REPO_DIR, "README_remote_cd8942136b.md")
TOTAL = FL.repo_total_files()

STATUS = """## Current status (2027-01-02)

- Target journal: Archives of Environmental & Occupational Health (Taylor & Francis; SCIE, JCR partition and CAS partition pending verification; metric source: Taylor & Francis journal page read 2027-01-02, IF 1.2, CiteScore 4.4 Q2, no APC), Full-Length Manuscript, sole author and corresponding author Chengxuan Wang (ORCID 0009-0002-9609-2968). This journal is outside the two journals that desk-rejected the earlier editions (Journal of Occupational and Environmental Medicine and Annals of Epidemiology).
- Current manuscript: `manuscript/Manuscript_en_v3.1_AEOH.md` (205 lines, 32,607 bytes; title 73 characters; unstructured abstract 179 words; 7 keywords; 3 tables and 3 figures; 31 numbered references including four Archives of Environmental & Occupational Health self-citations; Supplementary Tables A1 to A9). It differs from `manuscript/Manuscript_en_v3.0_AEOH.md` only by swapping Table 2 and Table 3 numbering and block order so that first table citations follow [1, 2, 3], with no change to any number.
- The v3.0 edition restructured the Annals v2.2 edition for the AEOH scope: it adds policy and surveillance-report practice implications, and keeps all numeric evidence, the six definition variants A to F, the NCHS 2023 external benchmark and the public data availability statement.
- Earlier submissions: JOEM v1 (`manuscript/Manuscript_en_v1_JOEM.md`, JOEM-26-12945, submitted 2026-12-27) was desk-rejected on 2026-12-29; Annals of Epidemiology v2.1 (AEP-D-26-02449, submitted 2026-12-30) was withdrawn on 2026-12-31 to correct the author list; Annals of Epidemiology v2.2 (AEP-D-26-02455, submitted 2026-12-31 07:11 Beijing time) was desk-rejected on 2027-01-02 by two editorial board members on priority rating, without reviewer comments. The submission lock was released on 2027-01-02 08:34 Beijing time and no manuscript is under review.
- Pre-submission gates for AEOH v3.1: numeric reconciliation 108 assertions, 0 failed; STROBE checklist reports 31 of 31 applicable subitems (100.0%, 3 not applicable); Gate A proof v3.1 inspected page by page (21 pages); `gate_text.py` returns FAIL 0 and WARN 0 on the manuscript, STROBE checklist and supplementary appendix; `writing_check` passed; `writing-gate` passed on the manuscript, STROBE checklist and numeric reconciliation; `paper_quality_gate` PASS 100/100 (2027-01-02 09:51). Pending before submission: three-vendor Gate B adversarial review and P0 re-review, submission package assembly and final machine checks. The v3.1 manuscript has not been submitted and no lock is active.
- The new-manual files `manuscript/论证链自检.md` and `manuscript/AI使用记录.md` include the v3.0 and v3.1 AEOH sections; the R-10 desk-rejection record is `manuscript/退稿处理记录_R-10_AnnalsOfEpidemiology_AEP-D-26-02455_20270102.md`.

"""

REPRO = """- `python scripts/build_r10_v30_verify.py` (108 assertions, 0 failed; AEOH v3.0 numeric reconciliation, STROBE checklist v3.0 and Gate A proof checks).
- `python scripts/build_r10_v31_verify.py` (108 assertions, 0 failed; AEOH v3.1 Table 2 and Table 3 swap checks, numeric reconciliation and STROBE checklist v3.1 31 of 31 applicable subitems reported).
- `python scripts/verify_gate_a_proof_en_v3.0_AEOH.py` and `python scripts/verify_gate_a_proof_en_v3.1_AEOH.py` (30 assertions each, 0 failed; Gate A proof line numbers, tables, figures and anchors).
- `python scripts/revise_en_v3.1_AEOH.py` (21 assertions, 0 failed; v3.1 swaps only Table 2 and Table 3 numbering and block order).
- `python scripts/build_supp_aeoh_v31.py` (341 assertions, 0 failed; Supplementary Appendix v3.1, Tables A1 to A9, 258 table rows, 0 numeric changes).
- `python scripts/build_titlepage_coverletter_AEOH_v3_1.py` (Title Page and Cover Letter v3.1 for Archives of Environmental & Occupational Health).

"""

t = open(SOURCE_README, encoding="utf-8").read()
i = t.index("## Current status")
j = t.index("## What the study does")
t = t[:i] + STATUS + t[j:]

repl = {
    "and the earlier JOEM v1 submission files and JOH v2 Markdown files for provenance.":
        "and the earlier JOEM v1 submission files and JOH v2 Markdown files for provenance. "
        "The AEOH resubmission editions v3.0 and v3.1 add the manuscript, STROBE checklists, "
        "Gate A proofs, Title Page, Cover Letter, Supplementary Appendix, numeric reconciliations, "
        "pre-submission check records, journal recommendation records and the R-10 desk-rejection record.",
    "and repository sync and readback scripts.":
        "and repository sync and readback scripts. "
        "The R-10 AEOH v3.0 and v3.1 builders, numeric and STROBE verifiers, Gate A proof builders and "
        "verifiers, journal selection and submission-form scripts, Gate B prompt builder and R-10 "
        "repository sync and readback scripts are also included.",
    "the quality gate report (PASS 100/100, 2026-12-31 06:47)":
        "the quality gate report (PASS 100/100, 2027-01-02 09:51 for AEOH v3.1)",
    "Gate B raw replies (`docs/gateB_Annals/`) and gate logs (`docs/gates_Annals/`).":
        "Gate B raw replies (`docs/gateB_Annals/`) and gate logs (`docs/gates_Annals/`). "
        "AEOH v3.0 and v3.1 result JSONs, Gate A proof metadata, run and verification results and the "
        "Gate B prompt pack (`docs/gateB_AEOH_v31/`) are included.",
}
for old, new in repl.items():
    assert old in t, "README anchor not found: " + old[:50]
    t = t.replace(old, new, 1)

t = t.replace("## Repository contents", REPRO + "## Repository contents", 1)
t, n = re.subn(r"Total files: \d+ \(including 290 cached WHC responses\)\.",
               "Total files: %d (including 290 cached WHC responses)." % TOTAL, t)
assert n == 1, "total files line not replaced"

assert f"Total files: {TOTAL} (" in t
assert "Current status (2027-01-02)" in t
for banned in ["".join(["1590", "5213607"]), "".join(["3140", "756762"])]:
    assert banned not in t, "privacy literal in README"
assert "——" not in t and "；" not in t, "forbidden punctuation in README"

open(FL.README, "w", encoding="utf-8", newline="\n").write(t)
res = {
    "ok": True,
    "readme": FL.README,
    "bytes": len(t.encode("utf-8")),
    "lines": len(t.splitlines()),
    "total_files": TOTAL,
    "source_head": "cd8942136b6acb2adb5dd8d633cfd3ba9334bd33",
}
out = os.path.join(FL.R10, "build_repo_readme_r10_aeoh_v31_result.json")
json.dump(res, open(out, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(json.dumps(res, ensure_ascii=False))
