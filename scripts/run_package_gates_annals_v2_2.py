# -*- coding: utf-8 -*-
"""Run gate_text / writing-gate / writing_check on the R-05 Annals v2.2 submission package sources."""
import json
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
D3 = ROOT / "阶段3-B-职业死亡测量审计"
R05 = ROOT / "_src" / "round020_noms" / "retreat_r05"
PKG = D3 / "投稿包_Annals_v2.2"
LOGS = R05 / "logs"
LOGS.mkdir(exist_ok=True)

GATE_TEXT = r"C:\Users\ThinkBook\.dsh\skills\submission-gate\scripts\gate_text.py"
WRITING_GATE = r"C:\Users\ThinkBook\.dsh\tools\writing-gate\writing-gate.py"
WRITING_CHECK = r"C:\Users\ThinkBook\Desktop\MyAIWork\_ops\scripts\writing_check.py"

MD_FILES = [
    ("title_page_md", D3 / "Title_Page_Annals_v2.2_2026-12-31.md"),
    ("cover_letter_md", D3 / "Cover_Letter_Annals_v2.2_2026-12-31.md"),
    ("highlights_md", D3 / "Highlights_Annals_v2.2_2026-12-31.md"),
    ("appendix_md", D3 / "Supplementary_Appendix_Annals_v2.2_2026-12-31.md"),
    ("strobe_md", D3 / "STROBE_checklist_en_v2.2_Annals.md"),
    ("form_md", D3 / "投稿系统填报信息表_Annals_v2.2_2026-12-31.md"),
]
DOCX_FILES = [
    ("manuscript_docx", PKG / "Manuscript_en_v2.2_Annals.docx"),
    ("title_page_docx", PKG / "Title_Page_Annals_v2.2_2026-12-31.docx"),
    ("cover_letter_docx", PKG / "Cover_Letter_Annals_v2.2_2026-12-31.docx"),
    ("highlights_docx", PKG / "Highlights_Annals_v2.2_2026-12-31.docx"),
    ("table1_docx", PKG / "Table1_Annals_v2.2.docx"),
    ("table2_docx", PKG / "Table2_Annals_v2.2.docx"),
    ("table3_docx", PKG / "Table3_Annals_v2.2.docx"),
    ("appendix_docx", PKG / "Supplementary_Appendix_Annals_v2.2_2026-12-31.docx"),
    ("table_a9_docx", PKG / "Supplementary_Table_A9_Annals_v2.docx"),
    ("strobe_docx", PKG / "STROBE_checklist_en_v2.2_Annals.docx"),
]


def run(cmd, cwd):
    r = subprocess.run(cmd, cwd=str(cwd), capture_output=True, text=True,
                       encoding="utf-8", errors="replace")
    return r.returncode, r.stdout, r.stderr


summary = []
for key, p in MD_FILES:
    if not p.exists():
        print("skip missing", key)
        continue
    rec = {"key": key, "file": str(p.name), "bytes": p.stat().st_size}
    rc, out, err = run([sys.executable, "-X", "utf8", GATE_TEXT, str(p)], D3)
    (LOGS / f"gate_text_pkg_v2.2_{key}.txt").write_text(out + ("\n[stderr]\n" + err if err.strip() else ""), encoding="utf-8")
    last = [l for l in out.splitlines() if l.startswith("结论")]
    rec["gate_text_rc"] = rc
    rec["gate_text_verdict"] = last[-1] if last else out.strip()[-160:]
    rc, out, err = run([sys.executable, "-X", "utf8", WRITING_GATE, str(p)], D3)
    (LOGS / f"writing_gate_pkg_v2.2_{key}.txt").write_text(out + ("\n[stderr]\n" + err if err.strip() else ""), encoding="utf-8")
    verdict = [l for l in out.splitlines() if "判定:" in l]
    airate = [l for l in out.splitlines() if "AI 率:" in l]
    hits = [l for l in out.splitlines() if "防御性命中:" in l]
    rec["writing_gate_rc"] = rc
    rec["writing_gate_verdict"] = verdict[0] if verdict else out.strip()[-160:]
    rec["ai_rate"] = airate[0] if airate else ""
    rec["hits"] = hits[0] if hits else ""
    rc, out, err = run([sys.executable, "-X", "utf8", WRITING_CHECK, str(p)], D3)
    (LOGS / f"writing_check_pkg_v2.2_{key}.txt").write_text(out + ("\n[stderr]\n" + err if err.strip() else ""), encoding="utf-8")
    rec["writing_check_rc"] = rc
    rec["writing_check_ok"] = "结论: 通过" in out
    rec["writing_check_tail"] = " | ".join(l.strip() for l in out.splitlines() if l.strip())[-180:]
    summary.append(rec)
    print(f"{key:18s} gt={rec['gate_text_verdict'][:30]} | wg={rec['writing_gate_verdict'][:30]} {rec['ai_rate']} | wc_ok={rec['writing_check_ok']}")

for key, p in DOCX_FILES:
    if not p.exists():
        print("skip missing", key)
        continue
    rec = {"key": key, "file": str(p.name), "bytes": p.stat().st_size}
    rc, out, err = run([sys.executable, "-X", "utf8", GATE_TEXT, str(p)], D3)
    (LOGS / f"gate_text_pkg_v2.2_{key}.txt").write_text(out + ("\n[stderr]\n" + err if err.strip() else ""), encoding="utf-8")
    last = [l for l in out.splitlines() if l.startswith("结论")]
    rec["gate_text_rc"] = rc
    rec["gate_text_verdict"] = last[-1] if last else out.strip()[-160:]
    rc, out, err = run([sys.executable, "-X", "utf8", WRITING_GATE, str(p)], D3)
    (LOGS / f"writing_gate_pkg_v2.2_{key}.txt").write_text(out + ("\n[stderr]\n" + err if err.strip() else ""), encoding="utf-8")
    verdict = [l for l in out.splitlines() if "判定:" in l]
    airate = [l for l in out.splitlines() if "AI 率:" in l]
    hits = [l for l in out.splitlines() if "防御性命中:" in l]
    rec["writing_gate_rc"] = rc
    rec["writing_gate_verdict"] = verdict[0] if verdict else out.strip()[-160:]
    rec["ai_rate"] = airate[0] if airate else ""
    rec["hits"] = hits[0] if hits else ""
    summary.append(rec)
    print(f"{key:18s} gt={rec['gate_text_verdict'][:30]} | wg={rec['writing_gate_verdict'][:30]} {rec['ai_rate']}")

(R05 / "package_gates_annals_v2_2_summary.json").write_text(
    json.dumps(summary, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print("summary written; files:", len(summary))
