# -*- coding: utf-8 -*-
"""R-10 step 3: v3.2 AEOH minor wording revision (Gate B P1-2 wording items P2-1..P2-3).

Only prose wording is changed; no numeric value, table, figure, reference or
conclusion is altered. P1-2 (word-count definition across STROBE / reconciliation
/ pre-check record) is handled in build_r10_v32_verify.py and the record files.
The Supplementary material list is condensed to keep the non-reference text
under the 4,000-word limit under both whitespace and conservative token counts.
"""
import collections
import hashlib
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
S3 = ROOT / "论文流水线" / "阶段3-B-职业死亡测量审计"
SRC = ROOT / "_src" / "round020_noms" / "retreat_r10"
V31 = S3 / "Manuscript_en_v3.1_AEOH.md"
V32 = S3 / "Manuscript_en_v3.2_AEOH.md"
V32_SRC = SRC / "Manuscript_en_v3.2_AEOH.md"
OUT_JSON = SRC / "revise_en_v3.2_AEOH_result.json"

V31_SHA = "af14fa935506e21cfcdbfeda61953801bd8d2910f6f7a31e2ab9b93a8e62c080"

checks = []
def chk(cid, desc, ok, detail=""):
    checks.append({"id": cid, "desc": desc, "ok": bool(ok), "detail": str(detail)})

def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

def wc(s):
    ws = len(s.split())
    rough = len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'\-]*", s))
    return ws, rough

chk("F1", "v3.1 frozen: 32,607 bytes, SHA-256 af14fa93...",
    len(V31.read_bytes()) == 32607 and sha(V31) == V31_SHA,
    f"bytes={len(V31.read_bytes())} sha={sha(V31)[:8]}")
chk("F2", "v3.0 unchanged: SHA-256 db5adb1c...",
    sha(S3 / "Manuscript_en_v3.0_AEOH.md") == "db5adb1c5aa2136c0bbd5c8f07ff545b8547e953dc02471fff4d5a22dec62491")

text = V31.read_text(encoding="utf-8")

# P2-1: Table 2 lists six pairs; Figure 2 shows five of them and adds occupation assault
old_p21 = ("Table 2 and Figure 2 show six illustrative pairs, including PMR-only high")
new_p21 = ("Table 2 lists six illustrative pairs, including PMR-only high")
old_p21b = ("rank 21 vs rate rank 3, 1,951.9). Figure 1 summarizes classification and rank agreement.")
new_p21b = ("rank 21 vs rate rank 3, 1,951.9). Figure 2 shows five of these pairs and adds occupation "
            "assault as a complementary panel. Figure 1 summarizes classification and rank agreement.")
chk("C1a", "P2-1 phrase found once", text.count(old_p21) == 1, text.count(old_p21))
chk("C1b", "P2-1 sentence end found once", text.count(old_p21b) == 1, text.count(old_p21b))
text = text.replace(old_p21, new_p21, 1).replace(old_p21b, new_p21b, 1)

# P2-2: sum of NOMS cause-specific rates labelled as algebraic composite
old_p22 = "The sum of 21 top-level NOMS rates was 4,628.8 per 100,000, 6.17 times the NCHS all-cause rate of 750.5;"
new_p22 = ("The sum of 21 top-level NOMS cause-specific rates was 4,628.8 per 100,000 (an algebraic composite, "
           "not an official all-cause rate), 6.17 times the NCHS all-cause rate of 750.5;")
chk("C2", "P2-2 sentence found once", text.count(old_p22) == 1, text.count(old_p22))
text = text.replace(old_p22, new_p22, 1)

# P2-3: label the three industry reference statistics
old_p23 = "The 18-group industry reference gave 0.775, 0.170 and 88.89%."
new_p23 = ("The 18-group industry reference gave Spearman 0.775, median absolute log difference 0.170 and "
           "sign agreement 88.89%.")
chk("C3", "P2-3 sentence found once", text.count(old_p23) == 1, text.count(old_p23))
text = text.replace(old_p23, new_p23, 1)

# Condense Supplementary material list to retain word-count headroom
old_supp = ("Supplementary Table A1. Availability of the 42 NOMS cause categories, 2023. A2. Cause-level rank "
            "agreement and discordance by layer, 2023. A3. Sensitivity to the definition of a high group. A4. "
            "Robustness checks. A5. All-cause composition and age-adjustment comparison. A6. Data-quality and "
            "closure audit. A7. Cross-year background for six causes, 2020–2023. A8. All Occupations versus All "
            "Industries rates across 38 causes, 2023. A9. NOMS 2023 All Occupations rates versus NCHS 2023 "
            "national rates. Supplementary STROBE checklist with manuscript locations.")
new_supp = ("Supplementary Table A1. Availability of the 42 NOMS cause categories. A2. Cause-level rank agreement "
            "and discordance. A3. High-group definition sensitivity. A4. Robustness checks. A5. All-cause "
            "composition and age adjustment. A6. Data-quality closure audit. A7. Cross-year background 2020–2023. "
            "A8. All Occupations versus All Industries rates, 38 causes. A9. NOMS versus NCHS national rates. "
            "Supplementary STROBE checklist.")
chk("C4", "Supplementary material line found once", text.count(old_supp) == 1, text.count(old_supp))
text = text.replace(old_supp, new_supp, 1)

# invariants
old_lines = V31.read_text(encoding="utf-8").splitlines()
new_lines = text.splitlines()
chk("S1", "Line count unchanged 205", len(new_lines) == 205, len(new_lines))
chk("S2", "Table/Figure/References lines unchanged",
    [i + 1 for i, l in enumerate(new_lines) if l.startswith("**Table") or l.startswith("**Figure") or l.startswith("## ")] ==
    [i + 1 for i, l in enumerate(old_lines) if l.startswith("**Table") or l.startswith("**Figure") or l.startswith("## ")])
diffs = [i + 1 for i in range(len(old_lines)) if old_lines[i] != new_lines[i]]
chk("D1", "Only L57, L65, L69 and L205 differ from v3.1", diffs == [57, 65, 69, 205], diffs)
chk("S3", "P2-1 applied at L57", "Table 2 lists six illustrative pairs" in new_lines[56]
    and "Figure 2 shows five of these pairs and adds occupation assault as a complementary panel." in new_lines[56])
chk("S4", "P2-2 applied at L69", "an algebraic composite, not an official all-cause rate" in new_lines[68])
chk("S5", "P2-3 applied at L65", "gave Spearman 0.775, median absolute log difference 0.170 and sign agreement 88.89%" in new_lines[64])

# no new numeric tokens anywhere vs v3.1
num_re = re.compile(r"\d+(?:,\d{3})*(?:\.\d+)?")
t_old = collections.Counter(num_re.findall("\n".join(old_lines)))
t_new = collections.Counter(num_re.findall(text))
new_tokens = sorted(set(t_new) - set(t_old))
chk("D2", "No new numeric token introduced", not new_tokens, new_tokens)
dropped = sorted(set(t_old) - set(t_new))
chk("D3", "Only obsolete supplementary-list number tokens dropped", all(x in {"2023", "6", "2020"} for x in dropped), dropped)

# words
rs = text.index("## References"); rt = text.index("## Tables")
pre_refs = text[:rs]
nonref = text[:rs] + text[rt:]
body = "## Introduction" + text.split("## Introduction", 1)[1].split("## Declarations", 1)[0]
pre_ws, pre_rough = wc(pre_refs)
nr_ws, nr_rough = wc(nonref)
body_ws, body_rough = wc(body)
chk("W1", "Pre-References main text <=4000 (ws)", pre_ws <= 4000, f"ws={pre_ws} rough={pre_rough}")
chk("W2", "Non-reference full text <=4000 (ws)", nr_ws <= 4000, f"ws={nr_ws}")
chk("W3", "Non-reference full text <=4000 (conservative token count)", nr_rough <= 4000, f"rough={nr_rough}")
chk("W4", "Abstract 179 words unchanged", len(re.sub(r"\*\*Keywords:\*\*.*", "", text.split("## Abstract", 1)[1].split("## Introduction", 1)[0]).strip().split()) == 179)

n_pass = sum(1 for c in checks if c["ok"])
n_fail = sum(1 for c in checks if not c["ok"])
status = "PASS" if n_fail == 0 else "FAIL"

if n_fail == 0:
    out_bytes = text.encode("utf-8")
    V32.write_bytes(out_bytes)
    V32_SRC.parent.mkdir(parents=True, exist_ok=True)
    V32_SRC.write_bytes(out_bytes)
    chk("O1", "v3.2 written to stage3 and _src identically", V32.read_bytes() == V32_SRC.read_bytes())
    chk("O2", "v3.1 unchanged after write", sha(V31) == V31_SHA and len(V31.read_bytes()) == 32607)
    status = "PASS" if all(c["ok"] for c in checks) else "FAIL"

result = {
    "status": status,
    "checks_total": len(checks),
    "checks_pass": sum(1 for c in checks if c["ok"]),
    "checks_fail": sum(1 for c in checks if not c["ok"]),
    "v31_sha256": V31_SHA,
    "v32_bytes": len(V32.read_bytes()) if V32.exists() else None,
    "v32_lines": len(new_lines),
    "v32_sha256": sha(V32) if V32.exists() else None,
    "diffs": diffs,
    "word_counts_v32": {
        "pre_refs_main_ws": pre_ws, "pre_refs_main_rough": pre_rough,
        "nonref_full_ws": nr_ws, "nonref_full_rough": nr_rough,
        "body_intro_conclusions_ws": body_ws, "body_intro_conclusions_rough": body_rough,
    },
    "word_counts_v31": {
        "pre_refs_main_ws": wc(V31.read_text(encoding="utf-8").split("## References", 1)[0])[0],
        "nonref_full_ws": wc(V31.read_text(encoding="utf-8").split("## References", 1)[0] + V31.read_text(encoding="utf-8").split("## References", 1)[1].split("## Tables", 1)[1])[0],
    },
    "checks": checks,
}
if V32.exists():
    result["outputs"] = {V32.name: sha(V32)}
OUT_JSON.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"STATUS={result['status']} checks={result['checks_total']} pass={result['checks_pass']} fail={result['checks_fail']}")
if V32.exists():
    print("v32:", result["v32_bytes"], result["v32_sha256"])
print("wc:", result["word_counts_v32"])
for c in checks:
    if not c["ok"]:
        print("FAIL", c["id"], c["desc"], "|", c["detail"])
sys.exit(0 if result["checks_fail"] == 0 else 1)
