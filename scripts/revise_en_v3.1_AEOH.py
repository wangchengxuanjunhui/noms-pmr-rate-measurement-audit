# -*- coding: utf-8 -*-
"""R-10 step 3: v3.1 AEOH table-citation order fix.

Fix check_table_citations FAIL (main-table first citation order [1, 3, 2]):
swap Table 2 (Discordance under alternative classification definitions) and
Table 3 (Illustrative cause-group pairs) so that Table 2 = illustrative pairs
(cited at Results L57) and Table 3 = definition sensitivity (cited at L61).
Both table blocks are 13 lines, so all line numbers and numeric content stay
identical; only labels and block order change. v3.0 is not modified.
"""
import hashlib
import json
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
S3 = ROOT / "论文流水线" / "阶段3-B-职业死亡测量审计"
SRC = ROOT / "_src" / "round020_noms" / "retreat_r10"
V30 = S3 / "Manuscript_en_v3.0_AEOH.md"
V31 = S3 / "Manuscript_en_v3.1_AEOH.md"
V31_SRC = SRC / "Manuscript_en_v3.1_AEOH.md"
OUT_JSON = SRC / "revise_en_v3.1_AEOH_result.json"

V30_SHA = "db5adb1c5aa2136c0bbd5c8f07ff545b8547e953dc02471fff4d5a22dec62491"

checks = []
def chk(cid, desc, ok, detail=""):
    checks.append({"id": cid, "desc": desc, "ok": bool(ok), "detail": str(detail)})

def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

# frozen inputs
chk("F1", "v3.0 frozen: 32,607 bytes, SHA-256 db5adb1c...",
    len(V30.read_bytes()) == 32607 and sha(V30) == V30_SHA,
    f"bytes={len(V30.read_bytes())} sha={sha(V30)[:8]}")

orig = V30.read_text(encoding="utf-8")
orig_lines = orig.splitlines()
text = orig

# 1) body citations: Table 3 -> Table 2, Table 2 -> Table 3
a_old = "Table 3 and Figure 2 show six illustrative pairs"
a_new = "Table 2 and Figure 2 show six illustrative pairs"
b_old = "(Table 2, Figure 3A, Supplementary Table A3)"
b_new = "(Table 3, Figure 3A, Supplementary Table A3)"
chk("C1", "L57 illustrative citation found once", text.count(a_old) == 1, text.count(a_old))
chk("C2", "L61 definition-sensitivity citation found once", text.count(b_old) == 1, text.count(b_old))
text = text.replace(a_old, a_new, 1).replace(b_old, b_new, 1)

# 2) swap the two table blocks (both 13 lines) and relabel captions
cap2 = "**Table 2. Discordance under alternative classification definitions**"
cap3 = "**Table 3. Illustrative cause-group pairs with discordant or high-agreement classifications**"
start2 = text.index(cap2)
start3 = text.index(cap3)
end_tables = text.index("## Figure legends")
chk("T1", "Table 2 caption is before Table 3 caption", start2 < start3 < end_tables)
block2 = text[start2:start3]
block3 = text[start3:end_tables]
chk("T2", "Both table blocks are 13 lines", block2.count("\n") == 13 and block3.count("\n") == 13,
    f"b2={block2.count(chr(10))} b3={block3.count(chr(10))}")

new_block2 = block3.replace(
    "**Table 3. Illustrative cause-group pairs with discordant or high-agreement classifications**",
    "**Table 2. Illustrative cause-group pairs with discordant or high-agreement classifications**", 1)
new_block3 = block2.replace(
    "**Table 2. Discordance under alternative classification definitions**",
    "**Table 3. Discordance under alternative classification definitions**", 1)
chk("T3", "Caption relabel applied", new_block2.startswith("**Table 2. Illustrative") and new_block3.startswith("**Table 3. Discordance"))

new_text = text[:start2] + new_block2 + new_block3 + text[end_tables:]

# 3) structural invariants
new_lines = new_text.splitlines()
chk("S1", "Line count unchanged 205", len(new_lines) == 205, len(new_lines))
chk("S2", "Byte size unchanged 32,607", len(new_text.encode("utf-8")) == 32607, len(new_text.encode("utf-8")))
chk("S3", "Line 57 now cites Table 2 and Figure 2", "Table 2 and Figure 2 show six illustrative pairs" in new_lines[56])
chk("S4", "Line 61 now cites Table 3", "(Table 3, Figure 3A, Supplementary Table A3)" in new_lines[60])
chk("S5", "Table captions remain at L143, L169, L182",
    new_lines[142].startswith("**Table 1.") and new_lines[168].startswith("**Table 2. Illustrative")
    and new_lines[181].startswith("**Table 3. Discordance"),
    f"{new_lines[142][:14]} | {new_lines[168][:22]} | {new_lines[181][:22]}")

allowed = {57, 61} | set(range(169, 195))  # 1-based L57, L61, L169-L194
diffs = [i + 1 for i in range(len(orig_lines)) if orig_lines[i] != new_lines[i]]
chk("D1", "Only L57, L61 and L169-L194 differ from v3.0", set(diffs) <= allowed, diffs)

# table blocks preserved exactly (rows/notes identical, only labels/order changed)
def strip_cap(s):
    return s.split("\n", 1)[1]
chk("D2", "Table 3 block body equals old Table 2 block body", strip_cap(new_block3) == strip_cap(block2))
chk("D3", "Table 2 block body equals old Table 3 block body", strip_cap(new_block2) == strip_cap(block3))

# numeric tokens identical after normalizing table labels
norm_old = re.sub(r"Table [23]", "Table N", orig)
norm_new = re.sub(r"Table [23]", "Table N", new_text)
tok_old = re.findall(r"\d+(?:[.,]\d+)*", norm_old)
tok_new = re.findall(r"\d+(?:[.,]\d+)*", norm_new)
chk("D4", "Numeric token multiset unchanged (Table labels normalized)",
    __import__("collections").Counter(tok_old) == __import__("collections").Counter(tok_new),
    f"old={len(tok_old)} new={len(tok_new)}")

# table citation first-appearance order in main text (before ## Tables)
cut = next(i for i, l in enumerate(new_lines) if re.match(r"^\s*#{1,4}\s*Tables?\b", l))
main = "\n".join(new_lines[:cut])
OWN_RE = re.compile(r"\bTables?\s+(\d+)(?:\s*(?:to|and|–|—|-)\s*(\d+))?\b(?!\.\d)")
seq = []
for m in OWN_RE.finditer(main):
    x = int(m.group(1))
    y = int(m.group(2)) if m.group(2) else None
    if y is not None and x <= y <= x + 20:
        seq.extend(range(x, y + 1))
    else:
        seq.append(x)
first_order = []
for x in seq:
    if x not in first_order:
        first_order.append(x)
chk("G1", "Main-table first citation order is [1, 2, 3]", first_order == [1, 2, 3], first_order)

# mention counts
chk("G2", "Table 2 appears exactly twice (body + caption)", new_text.count("Table 2") == 2, new_text.count("Table 2"))
chk("G3", "Table 3 appears exactly twice (body + caption)", new_text.count("Table 3") == 2, new_text.count("Table 3"))

# write outputs
chk("W1", "No BOM, single trailing newline",
    not new_text.startswith("\ufeff") and new_text.endswith("\n") and not new_text.endswith("\n\n"))
V31.write_bytes(new_text.encode("utf-8"))
V31_SRC.write_bytes(new_text.encode("utf-8"))
chk("W2", "Two copies byte-identical", sha(V31) == sha(V31_SRC), sha(V31)[:8])
chk("W3", "v3.0 file unchanged after write", sha(V30) == V30_SHA, sha(V30)[:8])

n_pass = sum(1 for c in checks if c["ok"])
n_fail = len(checks) - n_pass
result = {
    "v30_sha256": sha(V30), "v31_sha256": sha(V31), "v31_bytes": len(V31.read_bytes()),
    "v31_lines": len(new_lines), "checks_total": len(checks), "checks_pass": n_pass,
    "checks_fail": n_fail, "status": "PASS" if n_fail == 0 else "FAIL",
    "first_citation_order": first_order, "failed": [c for c in checks if not c["ok"]],
}
OUT_JSON.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
print(f"STATUS={result['status']} checks={len(checks)} pass={n_pass} fail={n_fail}")
print(f"V31 bytes={result['v31_bytes']} lines={result['v31_lines']} sha={result['v31_sha256'][:8]} order={first_order}")
for c in checks:
    if not c["ok"]:
        print(f"FAIL {c['id']}: {c['desc']} | {c['detail']}")
if n_fail:
    sys.exit(1)
