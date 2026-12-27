# -*- coding: utf-8 -*-
import hashlib, io, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-职业死亡测量审计")
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

# --- Appendix v1.1: clean the internal Stage 2 working path in Table A4 Note
app_v1 = ROOT / "Appendix_en_v1_JOEM.md"
app_v11 = ROOT / "Appendix_en_v1_1_JOEM.md"
t = app_v1.read_text(encoding="utf-8")
old = "Full definitions and assertions are in 阶段2-B-职业死亡测量审计/results_stage2.json and verify_stage2_result.json."
new = "Full definitions and assertions are documented in the public analysis repository (see Data Availability Statement)."
assert t.count(old) == 1, t.count(old)
t2 = t.replace(old, new)
assert t2.count("阶段") == 0 and t2.count("results_stage2") == 0 and t2.count("verify_stage2") == 0
lines1 = t.splitlines(); lines2 = t2.splitlines()
assert len(lines1) == 297 and len(lines2) == 297
diff = [i+1 for i,(a,b) in enumerate(zip(lines1,lines2)) if a != b]
assert diff == [137], diff
app_v11.write_text(t2, encoding="utf-8", newline="\n")
print("APPENDIX_V1_1", app_v11.stat().st_size, sha(app_v11), "diff_lines", diff)

# --- STROBE checklist v1.1: update the Appendix file reference only
st_v1 = ROOT / "STROBE_checklist_en_v1_JOEM.md"
st_v11 = ROOT / "STROBE_checklist_en_v1_1_JOEM.md"
s = st_v1.read_text(encoding="utf-8")
cnt = s.count("Appendix_en_v1_JOEM.md")
assert cnt == 3, cnt
s2 = s.replace("Appendix_en_v1_JOEM.md", "Appendix_en_v1_1_JOEM.md")
sl1 = s.splitlines(); sl2 = s2.splitlines()
assert len(sl1) == 58 and len(sl2) == 58
sdiff = [i+1 for i,(a,b) in enumerate(zip(sl1,sl2)) if a != b]
st_v11.write_text(s2, encoding="utf-8", newline="\n")
print("STROBE_V1_1", st_v11.stat().st_size, sha(st_v11), "diff_lines", sdiff)
print("V1_HASHES", sha(app_v1), sha(st_v1))
