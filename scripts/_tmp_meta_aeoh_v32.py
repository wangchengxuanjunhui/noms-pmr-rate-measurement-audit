import hashlib, json
from pathlib import Path
mat = Path(r"论文流水线/阶段3-B-职业死亡测量审计")
src = Path(r"_src/round020_noms/retreat_r10")
def h(p): return hashlib.sha256(p.read_bytes()).hexdigest()
for p in [mat/"GateA_proof_Manuscript_en_v3.2_AEOH.docx", mat/"GateA_proof_Manuscript_en_v3.2_AEOH.pdf", mat/"Manuscript_en_v3.2_AEOH.md"]:
    print(p.name, p.stat().st_size, h(p))
for f in [src/"verify_gate_a_proof_en_v3.2_AEOH_result.json", src/"gate_a_proof_en_v3.2_AEOH_meta.json"]:
    if f.exists():
        d = json.loads(f.read_text(encoding="utf-8"))
        print(f.name, "keys:", list(d.keys())[:12])
        for k in ["total_assertions","passed","failed","assertions_total","assertions_passed","pages","page_count","words","line_min","line_max"]:
            if k in d: print("  ", k, d[k])
