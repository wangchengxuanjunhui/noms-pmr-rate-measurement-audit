# -*- coding: utf-8 -*-
"""Generate v3.1 copies of the R-10 number/STROBE verify script and Gate A proof tools."""
import hashlib
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
S3 = ROOT / "论文流水线" / "阶段3-B-职业死亡测量审计"
SRC = ROOT / "_src" / "round020_noms" / "retreat_r10"

def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

V31 = S3 / "Manuscript_en_v3.1_AEOH.md"
V30 = S3 / "Manuscript_en_v3.0_AEOH.md"
V31_SHA = sha(V31)
V30_SHA = sha(V30)

# ---------- 1) verify script ----------
src = (SRC / "build_r10_v30_verify.py").read_text(encoding="utf-8")
old_i1 = '''chk("I1", "Manuscript_en_v3.0_AEOH.md frozen: 32,607 bytes, SHA-256 db5adb1c...",
    len(v3_bytes) == 32607 and sha(v3p).startswith("db5adb1c"),
    f"bytes={len(v3_bytes)} sha={sha(v3p)[:8]} lines_split={len(v3_lines_s)}")'''
assert old_i1 in src, "I1 block not found"
s = src.replace("数字对账_en_v3.0_AEOH_20270102.md", "数字对账_en_v3.1_AEOH_20270102.md")
s = s.replace("STROBE_checklist_en_v3.0_AEOH.md", "STROBE_checklist_en_v3.1_AEOH.md")
s = s.replace("build_r10_v30_verify_result.json", "build_r10_v31_verify_result.json")
s = s.replace("build_r10_v30_verify.py", "build_r10_v31_verify.py")
s = s.replace("Manuscript_en_v3.0_AEOH.md", "Manuscript_en_v3.1_AEOH.md")
s = s.replace("v3.0", "v3.1")
# now restore a two-file frozen check (v3.1 frozen + v3.0 unchanged)
new_i1 = ('''chk("I1", "Manuscript_en_v3.1_AEOH.md frozen: 32,607 bytes, SHA-256 %s...; v3.0 unchanged",
    len(v3_bytes) == 32607 and sha(v3p).startswith("%s")
    and sha(S3 / "Manuscript_en_v3.0_AEOH.md") == "%s",
    f"bytes={len(v3_bytes)} sha={sha(v3p)[:8]} v30={sha(S3 / 'Manuscript_en_v3.0_AEOH.md')[:8]} lines_split={len(v3_lines_s)}")'''
          % (V31_SHA[:8], V31_SHA[:8], V30_SHA))
old_i1_v31 = old_i1.replace("Manuscript_en_v3.0_AEOH.md", "Manuscript_en_v3.1_AEOH.md").replace("v3.0", "v3.1")
assert old_i1_v31 in s, "v3.1 I1 block not found"
s = s.replace(old_i1_v31, new_i1)
# STROBE 12e explanation: definition sensitivity moved from Table 2 to Table 3
old_tail = 'strobe_path.write_text(strobe_md, encoding="utf-8")'
assert old_tail in s
s = s.replace(old_tail, 'strobe_md = strobe_md.replace("(L61, Table 2, Supplementary Table A3)", "(L61, Table 3, Supplementary Table A3)")\n' + old_tail, 1)
n_path = SRC / "build_r10_v31_verify.py"
n_path.write_text(s, encoding="utf-8")
print("wrote", n_path.name, len(s))

# ---------- 2) Gate A proof builder ----------
b = (SRC / "build_gate_a_proof_en_v3.0_AEOH.py").read_text(encoding="utf-8")
b = b.replace("Manuscript_en_v3.0_AEOH.md", "Manuscript_en_v3.1_AEOH.md")
b = b.replace("GateA_proof_Manuscript_en_v3.0_AEOH", "GateA_proof_Manuscript_en_v3.1_AEOH")
b = b.replace("gate_a_proof_en_v3.0_AEOH_meta.json", "gate_a_proof_en_v3.1_AEOH_meta.json")
b = b.replace("manuscript_en_v3.0_aeoh", "manuscript_en_v3.1_aeoh")
b = b.replace("v3.0", "v3.1")
# fix expected source hash if present
if V30_SHA in b:
    b = b.replace(V30_SHA, V31_SHA)
if "db5adb1c" in b:
    b = b.replace("db5adb1c", V31_SHA[:8])
p = SRC / "build_gate_a_proof_en_v3.1_AEOH.py"
p.write_text(b, encoding="utf-8")
print("wrote", p.name, len(b), "contains_db5adb1c=", "db5adb1c" in b)

# ---------- 3) Gate A proof verifier ----------
v = (SRC / "verify_gate_a_proof_en_v3.0_AEOH.py").read_text(encoding="utf-8")
v = v.replace("Manuscript_en_v3.0_AEOH.md", "Manuscript_en_v3.1_AEOH.md")
v = v.replace("GateA_proof_Manuscript_en_v3.0_AEOH", "GateA_proof_Manuscript_en_v3.1_AEOH")
v = v.replace("gate_a_proof_en_v3.0_AEOH_meta.json", "gate_a_proof_en_v3.1_AEOH_meta.json")
v = v.replace("verify_gate_a_proof_en_v3.0_AEOH_result.json", "verify_gate_a_proof_en_v3.1_AEOH_result.json")
v = v.replace("source_sha256_db5adb1c", "source_sha256_" + V31_SHA[:8])
v = v.replace("Manuscript_en_v3.0_AEOH", "Manuscript_en_v3.1_AEOH")
v = v.replace("docx_core_title_v30", "docx_core_title_v31")
v = v.replace("v3.0", "v3.1")
v = v.replace(V30_SHA, V31_SHA)
v = v.replace("db5adb1c", V31_SHA[:8])
# keep line/byte 205 / 32607 assertions valid for v3.1
q = SRC / "verify_gate_a_proof_en_v3.1_AEOH.py"
q.write_text(v, encoding="utf-8")
print("wrote", q.name, len(v), "contains_db5adb1c=", "db5adb1c" in v)
print("V31_SHA=" + V31_SHA)
