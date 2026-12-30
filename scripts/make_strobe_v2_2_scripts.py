# -*- coding: utf-8 -*-
"""Generate build/verify scripts for STROBE_checklist_en_v2.2_Annals.md from the v2.1 scripts."""
import hashlib
import io
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
HERE = Path(__file__).resolve().parent
S3 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-职业死亡测量审计")

H_V22 = hashlib.sha256((S3 / "Manuscript_en_v2.2_Annals.md").read_bytes()).hexdigest()
H_V21 = hashlib.sha256((S3 / "Manuscript_en_v2.1_Annals.md").read_bytes()).hexdigest()
H_STROBE_V21 = hashlib.sha256((S3 / "STROBE_checklist_en_v2.1_Annals.md").read_bytes()).hexdigest()
H_STROBE_V2 = hashlib.sha256((S3 / "STROBE_checklist_en_v2_Annals.md").read_bytes()).hexdigest()
assert H_V22.startswith("d1754a63"), H_V22
assert H_V21.startswith("c5cfb555"), H_V21

# ---------------- builder ----------------
b = (HERE / "build_strobe_v2_1_annals.py").read_text(encoding="utf-8")
reps = [
    ('"""Build STROBE_checklist_en_v2.1_Annals.md for Manuscript_en_v2.1_Annals.md and',
     '"""Build STROBE_checklist_en_v2.2_Annals.md for Manuscript_en_v2.2_Annals.md and'),
    ('MANU = BASE + r"\\Manuscript_en_v2.1_Annals.md"',
     'MANU = BASE + r"\\Manuscript_en_v2.2_Annals.md"'),
    ('OUT = BASE + r"\\STROBE_checklist_en_v2.1_Annals.md"',
     'OUT = BASE + r"\\STROBE_checklist_en_v2.2_Annals.md"'),
    ('OLD = BASE + r"\\STROBE_checklist_en_v2_Annals.md"',
     'OLD = BASE + r"\\STROBE_checklist_en_v2.1_Annals.md"'),
    ('RES = r"C:\\Users\\ThinkBook\\Desktop\\MyAIWork\\论文流水线\\_src\\round020_noms\\retreat_r05\\build_strobe_v2_1_annals_result.json"',
     'RES = r"C:\\Users\\ThinkBook\\Desktop\\MyAIWork\\论文流水线\\_src\\round020_noms\\retreat_r05\\build_strobe_v2_2_annals_result.json"'),
    ('H_V21 = "c5cfb55529fe33124ceab2e940f791ad3e81242197997846bf9661ed6249a3f8"',
     f'H_V22 = "{H_V22}"\nH_V21 = "{H_V21}"'),
    ('check(sha == H_V21, "manuscript SHA-256 is the frozen v2.1 value")',
     'check(sha == H_V22, "manuscript SHA-256 is the frozen v2.2 value")'),
    ('check(len(raw) == 37777, f"manuscript bytes {len(raw)} == 37777")',
     'check(len(raw) == 37720, f"manuscript bytes {len(raw)} == 37720")'),
    ('check(hashlib.sha256(v2_raw).hexdigest() == H_V2, "v2 manuscript frozen and unchanged")',
     'check(hashlib.sha256(v2_raw).hexdigest() == H_V2, "v2 manuscript frozen and unchanged")\n\n'
     'v21_raw = open(BASE + r"\\Manuscript_en_v2.1_Annals.md", "rb").read()\n'
     'check(hashlib.sha256(v21_raw).hexdigest() == H_V21, "v2.1 manuscript frozen and unchanged")\n'
     'check("Weihua" not in text, "v2.2 manuscript removes the second author")\n'
     'check("the authors" not in text and "The authors" not in text and "Both authors" not in text,\n'
     '      "v2.2 manuscript uses singular author wording")\n'
     'for tok in ["**Competing interests.** The author declares no competing interests.",\n'
     '            "Chengxuan Wang: Conceptualization, Data curation, Formal analysis, Investigation, Methodology, Software, Validation, Visualization, Writing – original draft, Writing – review & editing.",\n'
     '            "During the preparation of this work the author used DeepSeek models",\n'
     '            "the author takes full responsibility for the final manuscript.",\n'
     '            "**Acknowledgements.** The author thanks the National Institute"]:\n'
     '    check(tok in text, f"v2.2 authorship token present: {tok[:60]}")'),
    ('doc.append("# STROBE checklist · Manuscript_en_v2.1_Annals.md")',
     'doc.append("# STROBE checklist · Manuscript_en_v2.2_Annals.md")'),
    ('doc.append(f"> Date: 2026-12-30 ｜ Target journal: Annals of Epidemiology (Elsevier, Original article) ｜ Manuscript: `Manuscript_en_v2.1_Annals.md` (213 lines, 37,777 bytes, SHA-256 {sha};',
     'doc.append(f"> Date: 2026-12-31 ｜ Target journal: Annals of Epidemiology (Elsevier, Original article) ｜ Manuscript: `Manuscript_en_v2.2_Annals.md` (213 lines, 37,720 bytes, SHA-256 {sha};'),
    ('doc.append("- No subitem is Partial or Pending in the v2.1 text.',
     'doc.append("- No subitem is Partial or Pending in the v2.2 text.'),
    ('doc.append("Line numbers refer to `Manuscript_en_v2.1_Annals.md`. L means line.")',
     'doc.append("Line numbers refer to `Manuscript_en_v2.2_Annals.md`. L means line.")'),
    ('Structural counts were recomputed by `build_strobe_v2_1_annals.py`',
     'Structural counts were recomputed by `build_strobe_v2_2_annals.py`'),
    ('asserted against the manuscript text by `build_strobe_v2_1_annals.py` and re-checked by `verify_strobe_v2_1_annals.py`',
     'asserted against the manuscript text by `build_strobe_v2_2_annals.py` and re-checked by `verify_strobe_v2_2_annals.py`'),
    ('The frozen v2 checklist `STROBE_checklist_en_v2_Annals.md` is kept as history and was not modified by this build.',
     'The frozen v2 and v2.1 checklists `STROBE_checklist_en_v2_Annals.md` and `STROBE_checklist_en_v2.1_Annals.md` are kept as history and were not modified by this build.'),
    ('doc.append("- Items 6b, 14c, 16c are N/A and are not counted as satisfied. In v2.1 all 31 applicable subitems are Reported.")',
     'doc.append("- Items 6b, 14c, 16c are N/A and are not counted as satisfied. In v2.2 all 31 applicable subitems are Reported.")\n'
     'doc.append("- Manuscript_en_v2.2_Annals.md is a sole-author revision of v2.1: only L111, L113, L115 and L117 change (competing-interests subject, CRediT contribution list, AI-use responsibility wording and acknowledgements). All scientific values, tables, figures, references, claims and line anchors are identical to v2.1.")'),
    ('and to the Annals v2.1 text:', 'and to the Annals v2.2 text:'),
    ('The v2.1 Limitations add an explicit generalisability sentence at L93',
     'The v2.1 Limitations (unchanged in v2.2) add an explicit generalisability sentence at L93'),
    ('Line anchors were read from the v2.1 file on 2026-12-30.',
     'Line anchors were read from the v2.2 file on 2026-12-31.'),
    ('"STROBE_checklist_en_v2.1_Annals.md"]:', '"STROBE_checklist_en_v2.2_Annals.md"]:'),
    ('check(out_text.startswith("# STROBE checklist · Manuscript_en_v2.1_Annals.md"), "header names the v2.1 manuscript")',
     'check(out_text.startswith("# STROBE checklist · Manuscript_en_v2.2_Annals.md"), "header names the v2.2 manuscript")\n'
     'check(out_text.count("STROBE_checklist_en_v2.1_Annals.md") == 1, "v2.1 checklist named once as history")'),
    ('print("STROBE v2.1 written"', 'print("STROBE v2.2 written"'),
]
for old, new in reps:
    n = b.count(old)
    assert n == 1, f"builder replacement count {n}: {old[:80]!r}"
    b = b.replace(old, new)
(HERE / "build_strobe_v2_2_annals.py").write_text(b, encoding="utf-8", newline="\n")

# ---------------- verifier ----------------
v = (HERE / "verify_strobe_v2_1_annals.py").read_text(encoding="utf-8")
reps_v = [
    ('"""Independent verifier for STROBE_checklist_en_v2.1_Annals.md."""',
     '"""Independent verifier for STROBE_checklist_en_v2.2_Annals.md."""'),
    ('STROBE = BASE + r"\\STROBE_checklist_en_v2.1_Annals.md"',
     'STROBE = BASE + r"\\STROBE_checklist_en_v2.2_Annals.md"'),
    ('STROBE_V2 = BASE + r"\\STROBE_checklist_en_v2_Annals.md"',
     'STROBE_V2 = BASE + r"\\STROBE_checklist_en_v2_Annals.md"\nSTROBE_V21 = BASE + r"\\STROBE_checklist_en_v2.1_Annals.md"'),
    ('MS = BASE + r"\\Manuscript_en_v2.1_Annals.md"',
     'MS = BASE + r"\\Manuscript_en_v2.2_Annals.md"'),
    ('H_V21 = "c5cfb55529fe33124ceab2e940f791ad3e81242197997846bf9661ed6249a3f8"',
     f'H_V22 = "{H_V22}"\nH_V21 = "{H_V21}"'),
    ('H_STROBE_V2 = "f09f35d418da98c9c74b4004e9c98f833b279aca0b0589301772712baab3db07"',
     f'H_STROBE_V2 = "{H_STROBE_V2}"\nH_STROBE_V21 = "{H_STROBE_V21}"'),
    ('OUT = r"C:\\Users\\ThinkBook\\Desktop\\MyAIWork\\论文流水线\\_src\\round020_noms\\retreat_r05\\verify_strobe_v2_1_annals_result.json"',
     'OUT = r"C:\\Users\\ThinkBook\\Desktop\\MyAIWork\\论文流水线\\_src\\round020_noms\\retreat_r05\\verify_strobe_v2_2_annals_result.json"'),
    ('chk("ms_sha_frozen", hashlib.sha256(ms_raw).hexdigest() == H_V21, "")',
     'chk("ms_sha_frozen", hashlib.sha256(ms_raw).hexdigest() == H_V22, "")'),
    ('chk("ms_bytes_37777", len(ms_raw) == 37777, str(len(ms_raw)))',
     'chk("ms_bytes_37720", len(ms_raw) == 37720, str(len(ms_raw)))'),
    ('chk("strobe_v2_unchanged", hashlib.sha256(open(STROBE_V2, "rb").read()).hexdigest() == H_STROBE_V2, "")',
     'chk("strobe_v2_unchanged", hashlib.sha256(open(STROBE_V2, "rb").read()).hexdigest() == H_STROBE_V2, "")\n'
     'chk("strobe_v21_unchanged", hashlib.sha256(open(STROBE_V21, "rb").read()).hexdigest() == H_STROBE_V21, "")\n'
     'chk("ms_v21_unchanged", hashlib.sha256(open(BASE + r"\\Manuscript_en_v2.1_Annals.md", "rb").read()).hexdigest() == H_V21, "")\n'
     'chk("ms_v22_no_weihua", "Weihua" not in ms_text, "")\n'
     'chk("ms_v22_singular", ("the authors" not in ms_text) and ("The authors" not in ms_text) and ("Both authors" not in ms_text), "")\n'
     'for _tok in ["**Competing interests.** The author declares no competing interests.",\n'
     '             "Chengxuan Wang: Conceptualization, Data curation, Formal analysis, Investigation, Methodology, Software, Validation, Visualization, Writing – original draft, Writing – review & editing.",\n'
     '             "During the preparation of this work the author used DeepSeek models",\n'
     '             "the author takes full responsibility for the final manuscript.",\n'
     '             "**Acknowledgements.** The author thanks the National Institute"]:\n'
     '    chk("v22_auth_" + _tok[:28], _tok in ms_text, "")'),
    ('chk("strobe_header_v21", strobe.startswith("# STROBE checklist · Manuscript_en_v2.1_Annals.md"), "")',
     'chk("strobe_header_v22", strobe.startswith("# STROBE checklist · Manuscript_en_v2.2_Annals.md"), "")\n'
     'chk("v21_name_once_history", strobe.count("STROBE_checklist_en_v2.1_Annals.md") == 1, "")'),
    ('chk("ms_sha_unchanged", hashlib.sha256(ms_raw).hexdigest() == H_V21, "")',
     'chk("ms_sha_unchanged", hashlib.sha256(ms_raw).hexdigest() == H_V22, "")'),
]
for old, new in reps_v:
    n = v.count(old)
    assert n == 1, f"verifier replacement count {n}: {old[:80]!r}"
    v = v.replace(old, new)
(HERE / "verify_strobe_v2_2_annals.py").write_text(v, encoding="utf-8", newline="\n")

print("written build_strobe_v2_2_annals.py and verify_strobe_v2_2_annals.py")
print("H_V22", H_V22)
print("H_V21", H_V21)
print("H_STROBE_V21", H_STROBE_V21)
