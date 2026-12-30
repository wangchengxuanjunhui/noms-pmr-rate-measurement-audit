# -*- coding: utf-8 -*-
"""Run Gate C mechanical check + writing-gate + writing_check on the R-05 v2.1 codex set,
and paper_quality_gate on the stage 3 directory (Annals of Epidemiology retreat lane)."""
import json
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
D3 = ROOT / "阶段3-B-职业死亡测量审计"
R05 = ROOT / "_src" / "round020_noms" / "retreat_r05"
LOGS = R05 / "logs"
LOGS.mkdir(exist_ok=True)

GATE_TEXT = r"C:\Users\ThinkBook\.dsh\skills\submission-gate\scripts\gate_text.py"
WRITING_GATE = r"C:\Users\ThinkBook\.dsh\tools\writing-gate\writing-gate.py"
WRITING_CHECK = r"C:\Users\ThinkBook\Desktop\MyAIWork\_ops\scripts\writing_check.py"
PQG = r"C:\Users\ThinkBook\Desktop\MyAIWork\_ops\scripts\paper_quality_gate.py"

# The v2.1 core deliverable set (manuscript, supplement, STROBE, proof docx,
# numbers reconciliation, Gate A record, Gate B re-review record, revision record,
# innovation assessment, target-journal recommendation, and the two new-rule files).
FILES = [
    "Manuscript_en_v2.1_Annals.md",
    "Supplementary_Table_A9_Annals_v2.md",
    "STROBE_checklist_en_v2.1_Annals.md",
    "GateA_proof_Manuscript_en_v2.1_Annals.docx",
    "数字对账_en_v2.1_Annals_2026-12-30.md",
    "门A_逐页目检记录_en_v2.1_Annals_2026-12-30.md",
    "对抗自审_en_v2.1_Annals.md",
    "修订记录_en_v2.1_Annals_2026-12-30.md",
    "创新性评估_Annals_v2_20261230.md",
    "目标刊推荐_改投_AnnalsOfEpidemiology_20261230.md",
    "论证链自检.md",
    "AI使用记录.md",
]

SHORT = {
    "Manuscript_en_v2.1_Annals.md": "manuscript",
    "Supplementary_Table_A9_Annals_v2.md": "tableA9",
    "STROBE_checklist_en_v2.1_Annals.md": "strobe",
    "GateA_proof_Manuscript_en_v2.1_Annals.docx": "gateA_docx",
    "数字对账_en_v2.1_Annals_2026-12-30.md": "numbers",
    "门A_逐页目检记录_en_v2.1_Annals_2026-12-30.md": "gateA_record",
    "对抗自审_en_v2.1_Annals.md": "gateB_record",
    "修订记录_en_v2.1_Annals_2026-12-30.md": "revision_record",
    "创新性评估_Annals_v2_20261230.md": "innovation",
    "目标刊推荐_改投_AnnalsOfEpidemiology_20261230.md": "journal_rec",
    "论证链自检.md": "argument_chain",
    "AI使用记录.md": "ai_record",
}


def run(cmd, cwd):
    r = subprocess.run(cmd, cwd=str(cwd), capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    return r.returncode, r.stdout, r.stderr


summary = {"files": [], "paper_quality_gate": {}}

for name in FILES:
    key = SHORT[name]
    p = D3 / name
    assert p.exists(), p
    rec = {"file": name, "key": key, "bytes": p.stat().st_size}

    rc, out, err = run([sys.executable, "-X", "utf8", GATE_TEXT, str(p)], D3)
    (LOGS / f"gate_text_gateC_v2.1_{key}.txt").write_text(out + ("\n[stderr]\n" + err if err.strip() else ""), encoding="utf-8")
    last = [l for l in out.splitlines() if l.startswith("结论")]
    rec["gate_text_rc"] = rc
    rec["gate_text_verdict"] = last[-1] if last else out.strip()[-200:]

    rc, out, err = run([sys.executable, "-X", "utf8", WRITING_GATE, str(p)], D3)
    (LOGS / f"writing_gate_gateC_v2.1_{key}.txt").write_text(out + ("\n[stderr]\n" + err if err.strip() else ""), encoding="utf-8")
    verdict = [l for l in out.splitlines() if "判定:" in l]
    airate = [l for l in out.splitlines() if "AI 率:" in l]
    hits = [l for l in out.splitlines() if "防御性命中:" in l]
    rec["writing_gate_rc"] = rc
    rec["writing_gate_verdict"] = verdict[0] if verdict else out.strip()[-200:]
    rec["ai_rate"] = airate[0] if airate else ""
    rec["hits"] = hits[0] if hits else ""

    rc, out, err = run([sys.executable, "-X", "utf8", WRITING_CHECK, str(p)], D3)
    (LOGS / f"writing_check_gateC_v2.1_{key}.txt").write_text(out + ("\n[stderr]\n" + err if err.strip() else ""), encoding="utf-8")
    rec["writing_check_rc"] = rc
    rec["writing_check_ok"] = "结论: 通过" in out
    rec["writing_check_tail"] = " | ".join(l.strip() for l in out.splitlines() if l.strip())[-200:]

    summary["files"].append(rec)
    print(f"{key:16s} gt_rc={rec['gate_text_rc']} wg_rc={rec['writing_gate_rc']} wc_ok={rec['writing_check_ok']} {rec['writing_gate_verdict'][:40]} {rec['ai_rate']} {rec['hits']}")

# paper_quality_gate on stage 3 dir
rc, out, err = run([sys.executable, "-X", "utf8", PQG, str(D3)], ROOT)
(LOGS / "paper_quality_gate_v2.1.txt").write_text(out + ("\n[stderr]\n" + err if err.strip() else ""), encoding="utf-8")
summary["paper_quality_gate"] = {"rc": rc, "out": out}
print("paper_quality_gate rc", rc)
print(out)

(R05 / "gateC_v2_1_Annals_summary.json").write_text(json.dumps(summary, ensure_ascii=False, indent=1), encoding="utf-8")
print("summary written")
