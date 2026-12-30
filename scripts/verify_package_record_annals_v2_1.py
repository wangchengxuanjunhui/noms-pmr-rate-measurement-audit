# -*- coding: utf-8 -*-
"""Verify the R-05 Annals v2.1 package record against the actual package files and gate logs."""
import hashlib
import json
import sys
from pathlib import Path
PHONE = "".join(["1590", "5213607"])

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
STAGE3 = ROOT / "阶段3-B-职业死亡测量审计"
R05 = ROOT / "_src" / "round020_noms" / "retreat_r05"
PKG = STAGE3 / "投稿包_Annals_v2.1"
REC = STAGE3 / "投稿包_Annals_v2.1组装与核验记录_2026-12-30.md"
RIS = R05 / "verify_submission_package_annals_v2_1_result.json"
GSUM = R05 / "package_gates_annals_v2_1_summary.json"
META = R05 / "submission_package_annals_v2_1_build_meta.json"
OUT = R05 / "verify_package_record_annals_v2_1_result.json"

checks = []


def ck(name, cond, detail=""):
    checks.append({"check": name, "pass": bool(cond), "detail": str(detail)[:300]})


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


rec = REC.read_text(encoding="utf-8")
man = json.loads((PKG / "UPLOAD_MANIFEST.json").read_text(encoding="utf-8"))
ris = json.loads(RIS.read_text(encoding="utf-8"))
gsum = json.loads(GSUM.read_text(encoding="utf-8"))
meta = json.loads(META.read_text(encoding="utf-8"))

ck("record_exists_bytes", REC.exists() and REC.stat().st_size > 8000, REC.stat().st_size if REC.exists() else 0)
ck("record_no_fullwidth_semi", "；" not in rec)
ck("record_no_cn_dash", "——" not in rec)
ck("record_no_phone", PHONE not in rec)
for h in ["## 一、产物与哈希", "## 二、单 Word 提交稿与元数据", "## 三、Cover Letter 与 Highlights",
          "## 四、表、图、补充附录、Table A9 与 STROBE", "## 五、核验结果", "## 六、边界与下一步"]:
    ck("record_heading:" + h, h in rec)
ck("record_manifest_sha", "8d07ef7e4de0" in rec and sha(PKG / "UPLOAD_MANIFEST.json").startswith("8d07ef7e4de0"),
   sha(PKG / "UPLOAD_MANIFEST.json")[:12])
ck("record_total_bytes", "14,782,632" in rec and man["total_bytes"] == 14782632, man["total_bytes"])
for f in man["files"]:
    ck("record_names_file:" + f["name"], f["name"] in rec, f["name"])
    ck("record_sha_prefix:" + f["name"], f["sha256"][:12] in rec, f["sha256"][:12])
for tok in ["c5cfb555", "4cec157d", "338178a1", "f63fd829", "0a22d236", "d5069d19", "e40cb50e", "31ed2e2d",
            "256 项断言 0 失败", "84 项断言 0 失败", "1 页 525 词", "1 页 461 词", "297 行",
            "1200 dpi", "31/31 = 100.0%", "JOEM-26-12945"]:
    ck("record_token:" + tok, tok in rec, tok)
ck("verify_result_256", ris["checks_total"] == 256 and ris["passed"] == 256 and ris["failed"] == 0,
   (ris["checks_total"], ris["passed"], ris["failed"]))
ck("gates_summary_15", len(gsum) == 15, len(gsum))
gt = [r for r in gsum if "gate_text_verdict" in r]
wg = [r for r in gsum if "writing_gate_verdict" in r]
wc = [r for r in gsum if "writing_check_ok" in r]
ck("gate_text_all_15_fail0_warn0", len(gt) == 15 and all("FAIL 0 / WARN 0" in r["gate_text_verdict"] for r in gt),
   [r["key"] for r in gt if "FAIL 0 / WARN 0" not in r["gate_text_verdict"]])
ck("writing_gate_14_pass_1_withwarn", len(wg) == 15 and
   sum(1 for r in wg if "PASS**" in r["writing_gate_verdict"]) == 14 and
   sum(1 for r in wg if "PASS_WITH_WARN" in r["writing_gate_verdict"]) == 1,
   [r["key"] for r in wg if "PASS" not in r["writing_gate_verdict"]])
ck("writing_check_5_all_pass", len(wc) == 5 and all(r["writing_check_ok"] for r in wc), [r["key"] for r in wc if not r["writing_check_ok"]])
pc = meta["page_counts"]
ck("page_counts_meta", pc["Title_Page_Annals_v2.1_2026-12-30.docx"]["pages"] == 1 and
   pc["Cover_Letter_Annals_2026-12-30.docx"]["pages"] == 1 and
   pc["Cover_Letter_Annals_2026-12-30.docx"]["words"] == 525 and
   pc["Title_Page_Annals_v2.1_2026-12-30.docx"]["words"] == 461 and
   pc["Supplementary_Appendix_Annals_v2.1_2026-12-30.docx"]["pages"] == 8 and
   pc["STROBE_checklist_en_v2.1_Annals.docx"]["pages"] == 4,
   {k: v["pages"] for k, v in pc.items()})
# new rule files hashes in record match current files
ac = STAGE3 / "论证链自检.md"
ar = STAGE3 / "AI使用记录.md"
ck("record_arg_chain_hash", sha(ac).startswith("7aef1f55") and sha(ac)[:8] in rec, sha(ac)[:12])
ck("record_ai_record_hash", sha(ar).startswith("12bd344a") and sha(ar)[:8] in rec, sha(ar)[:12])
ck("record_mentions_new_rule_update", "论证链自检.md" in rec and "AI使用记录.md" in rec and "机制" not in rec)
ck("record_mentions_new_rules_file", "verify_new_rule_files_r05_20261230.py" in rec)

real_checks = checks
passed = sum(1 for c in checks if c["pass"])
failed = [c for c in checks if not c["pass"]]
res = {"checks_total": len(checks), "passed": passed, "failed": len(failed), "failures": failed[:30],
       "record": {"bytes": REC.stat().st_size, "lines": len(rec.splitlines()), "sha256": sha(REC)}}
OUT.write_text(json.dumps(res, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print(json.dumps({"checks_total": len(checks), "passed": passed, "failed": len(failed), "failures": failed[:10]},
                 ensure_ascii=False, indent=1))
sys.exit(0 if not failed else 1)
