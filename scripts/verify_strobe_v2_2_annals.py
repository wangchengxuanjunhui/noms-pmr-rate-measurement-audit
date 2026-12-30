# -*- coding: utf-8 -*-
"""Independent verifier for STROBE_checklist_en_v2.2_Annals.md."""
import hashlib
import io
import json
import re
import sys

BASE = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-职业死亡测量审计"
STROBE = BASE + r"\STROBE_checklist_en_v2.2_Annals.md"
STROBE_V2 = BASE + r"\STROBE_checklist_en_v2_Annals.md"
STROBE_V21 = BASE + r"\STROBE_checklist_en_v2.1_Annals.md"
MS = BASE + r"\Manuscript_en_v2.2_Annals.md"
APP = BASE + r"\Appendix_en_v2_JOH.md"
A9 = BASE + r"\Supplementary_Table_A9_Annals_v2.md"
OUT = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round020_noms\retreat_r05\verify_strobe_v2_2_annals_result.json"

H_V22 = "d1754a63ff693455dfca6cf0477d3b0df7d3e83a764936212220eb498342411a"
H_V21 = "c5cfb55529fe33124ceab2e940f791ad3e81242197997846bf9661ed6249a3f8"
H_V2 = "4cec157d14aace8431df5e17bca8b437bcd8c67b19a18f64ffbc0db3cfe352c1"
H_STROBE_V2 = "f09f35d418da98c9c74b4004e9c98f833b279aca0b0589301772712baab3db07"
H_STROBE_V21 = "fff22897abea3696eb87b31d9e9fea8dde9c28eaf9a493dfadb353494bfa8436"

strobe = io.open(STROBE, encoding="utf-8").read()
ms_raw = open(MS, "rb").read()
ms_text = ms_raw.replace(b"\r\n", b"\n").decode("utf-8")
ms_lines = ms_text.splitlines()
app_text = io.open(APP, encoding="utf-8").read()
a9_text = io.open(A9, encoding="utf-8").read()

checks = []


def chk(name, cond, detail=""):
    checks.append({"id": name, "pass": bool(cond), "detail": detail})


chk("ms_sha_frozen", hashlib.sha256(ms_raw).hexdigest() == H_V22, "")
chk("ms_lines_213", len(ms_lines) == 213, str(len(ms_lines)))
chk("ms_bytes_37720", len(ms_raw) == 37720, str(len(ms_raw)))
chk("strobe_v2_unchanged", hashlib.sha256(open(STROBE_V2, "rb").read()).hexdigest() == H_STROBE_V2, "")
chk("strobe_v21_unchanged", hashlib.sha256(open(STROBE_V21, "rb").read()).hexdigest() == H_STROBE_V21, "")
chk("ms_v21_unchanged", hashlib.sha256(open(BASE + r"\Manuscript_en_v2.1_Annals.md", "rb").read()).hexdigest() == H_V21, "")
chk("ms_v22_no_weihua", "Weihua" not in ms_text, "")
chk("ms_v22_singular", ("the authors" not in ms_text) and ("The authors" not in ms_text) and ("Both authors" not in ms_text), "")
for _tok in ["**Competing interests.** The author declares no competing interests.",
             "Chengxuan Wang: Conceptualization, Data curation, Formal analysis, Investigation, Methodology, Software, Validation, Visualization, Writing – original draft, Writing – review & editing.",
             "During the preparation of this work the author used DeepSeek models",
             "the author takes full responsibility for the final manuscript.",
             "**Acknowledgements.** The author thanks the National Institute"]:
    chk("v22_auth_" + _tok[:28], _tok in ms_text, "")
chk("strobe_header_v22", strobe.startswith("# STROBE checklist · Manuscript_en_v2.2_Annals.md"), "")
chk("v21_name_once_history", strobe.count("STROBE_checklist_en_v2.1_Annals.md") == 1, "")

ITEM_ORDER = ["1a", "1b", "2", "3", "4", "5", "6a", "6b", "7", "8", "9", "10", "11",
              "12a", "12b", "12c", "12d", "12e", "13a", "13b", "13c", "14a", "14b",
              "14c", "15", "16a", "16b", "16c", "17", "18", "19", "20", "21", "22"]
rows = []
for line in strobe.splitlines():
    m = re.match(r"^\|\s*([0-9]+[a-e]?)\s*\|", line)
    if m and m.group(1) in ITEM_ORDER:
        parts = [p.strip() for p in line.strip().strip("|").split("|")]
        if len(parts) >= 5:
            rows.append(parts)
chk("row_count_34", len(rows) == 34, str(len(rows)))
chk("item_order", [r[0] for r in rows] == ITEM_ORDER, "")
statuses = {r[0]: r[3] for r in rows}
rep = [k for k, v in statuses.items() if v == "Reported"]
part = [k for k, v in statuses.items() if v == "Partial"]
pend = [k for k, v in statuses.items() if v == "Pending"]
na = [k for k, v in statuses.items() if v == "N/A"]
chk("reported_31", len(rep) == 31, str(len(rep)))
chk("partial_0", len(part) == 0, str(part))
chk("pending_0", len(pend) == 0, str(pend))
chk("na_3", na == ["6b", "14c", "16c"], str(na))
chk("item21_reported", statuses.get("21") == "Reported", str(statuses.get("21")))
chk("item21_explanation", "may not generalize" in [r for r in rows if r[0] == "21"][0][4], "")
chk("coverage_text", "31/31 = 100.0%" in strobe and "31 are Reported (91.2%)" in strobe, "")
chk("header_abstract", "194 words, 198 with headings" in strobe, "")
chk("header_words", "2,997 words" in strobe, "")
chk("header_refs_27", "27 Vancouver references" in strobe, "")
chk("header_tables_figs", "3 tables; 3 figure legends" in strobe, "")
chk("strobe_ref25", "reference 25" in strobe, "")

# anchors in range
bad = []
for r in rows:
    if r[2] == "—":
        continue
    for m in re.finditer(r"L(\d+)(?:\s*[–\-]\s*L?(\d+))?", r[2]):
        lo = int(m.group(1))
        hi = int(m.group(2)) if m.group(2) else lo
        if lo < 1 or hi > len(ms_lines) or lo > hi:
            bad.append((r[0], m.group(0)))
chk("anchors_in_range", not bad, str(bad))

# keyword evidence
KW = {
    "1a": "cross-sectional measurement audit", "1b": "27.56", "2": "Few studies compare",
    "3": "how often PMRs and age-adjusted rates disagree", "4": "290", "5": "27 December 2026",
    "6a": "42 cause categories", "7": "Wilson", "8": "Definition B", "9": "prespecified",
    "10": "802 occupation pairs", "11": "10,000 resamples", "12a": "Python 3.14", "12b": "34 leaf",
    "12c": "Availability gaps", "12d": "not cluster-adjusted", "12e": "27.68", "13a": "290",
    "13b": "045", "13c": "Supplementary Table A1", "14a": "Table 1", "14b": "empty",
    "15": "Table 1", "16a": "95% CI", "16b": "42 cause categories", "17": "prespecified",
    "18": "roughly one in four", "19": "descriptive ecological audit",
    "20": "not evidence that one metric is correct", "21": "may not generalize", "22": "no specific grant",
}
missing = []
for r in rows:
    if r[2] == "—":
        continue
    idxs = []
    for m in re.finditer(r"L(\d+)(?:\s*[–\-]\s*L?(\d+))?", r[2]):
        lo = int(m.group(1))
        hi = int(m.group(2)) if m.group(2) else lo
        idxs.extend(range(lo, min(hi, len(ms_lines)) + 1))
    hay = "\n".join(ms_lines[i - 1] for i in sorted(set(idxs)))
    if KW[r[0]].lower() not in hay.lower():
        missing.append((r[0], KW[r[0]]))
chk("keyword_evidence", not missing, str(missing))

# v2.1 revision tokens in place and v2 tokens cleared
for tok in ["for matched causes", "cause-cluster bootstrap", "196 of 736", "151 of 568",
            "0.93 and 1.05", "descriptive binomial intervals", "excluding drug overdose",
            "In this scale comparison", "Findings apply to the 2023 NOMS public tables",
            "may not generalize", "p=5.00×10−6", "p=3.44×10−3"]:
    chk("v21_token_" + tok, tok in ms_text, "")
for tok in ["analysable", "Kendall", "summarised", "colour", "p=5.0×10−6", "p=4.5×10−4", "p=0.003441"]:
    chk("cleared_" + tok, tok not in ms_text, "")

# supplementary tokens present
for i in range(1, 9):
    chk(f"appendix_A{i}", f"Table A{i}" in app_text, "")
chk("a9_file", "Supplementary Table A9" in a9_text, "")
for i in range(1, 10):
    tok = f"Supplementary Table A{i}"
    chk(f"ms_cites_{tok}", tok in ms_text, "")

# no residue
badres = [b for b in ["Chengxuan", "Weihua", "cumt", "ORCID", "Xuzhou", "wangchengxuanjunhui", "16263597",
                       "JOEM", "AJIM", "Manuscript_en_v1", "Manuscript_en_v2_JOH"] if b in strobe]
chk("no_residue", not badres, str(badres))
chk("no_forbidden_punct", "；" not in strobe and "——" not in strobe, "")
chk("no_v2_file_name", "Manuscript_en_v2_Annals.md" not in strobe, "")

# manuscript unchanged after build
chk("ms_sha_unchanged", hashlib.sha256(ms_raw).hexdigest() == H_V22, "")

failed = [c for c in checks if not c["pass"]]
res = {
    "file": STROBE,
    "sha256": hashlib.sha256(io.open(STROBE, "rb").read()).hexdigest(),
    "bytes": len(io.open(STROBE, "rb").read()),
    "lines": len(strobe.splitlines()),
    "checks_total": len(checks),
    "checks_failed": len(failed),
    "passed": len(failed) == 0,
    "checks": checks,
}
io.open(OUT, "w", encoding="utf-8", newline="\n").write(json.dumps(res, ensure_ascii=False, indent=1))
print(f"checks={len(checks)} failed={len(failed)} passed={len(failed)==0}")
for c in failed:
    print("FAIL", c["id"], c["detail"])
sys.exit(0 if not failed else 1)
