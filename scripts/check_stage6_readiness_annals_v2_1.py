# -*- coding: utf-8 -*-
"""Verify the R-05 Annals of Epidemiology v2.1 stage 6 submission-readiness record against frozen facts on disk."""
import hashlib
import json
from pathlib import Path
PHONE = "".join(["1590", "5213607"])
QQ = "".join(["3140", "756762"])

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
D = ROOT / "阶段3-B-职业死亡测量审计"
R05 = ROOT / "_src" / "round020_noms" / "retreat_r05"
WORK = ROOT.parent
REC_PATH = D / "投稿前检查记录_Annals_v2.1_2026-12-30.md"

checks = []
fails = []


def ok(cond, msg):
    checks.append(msg)
    if not cond:
        fails.append(msg)


def sha256(p: Path):
    b = p.read_bytes()
    return len(b), hashlib.sha256(b).hexdigest()


rec_bytes, rec_sha = sha256(REC_PATH)
rec = REC_PATH.read_text(encoding="utf-8")

# --- record file structure ---
for sec in ["## 一、期刊信息", "## 二、稿件、投稿包与标题页", "## 三、Aims & Scope 原文逐条对应",
            "## 四、退稿风险自查清单", "## 五、门禁与质量汇总", "## 六、新版手册两项归档",
            "## 七、投稿系统、材料分栏与文件命名", "## 八、投稿操作顺序与上锁清单", "## 九、边界与下一步"]:
    ok(sec in rec, f"section present: {sec}")

# --- journal facts ---
for k in ["Annals of Epidemiology", "Elsevier", "1047-2797", "1873-2585", "SCIE", "2026-12-30",
          "0 APC", "12 天", "66 天", "110 天", "待 Clarivate 复核", "81 条", "1,526 行"]:
    ok(k in rec, f"journal/lock fact: {k}")

# --- Aims & Scope original quotes ---
for q in ["Annals of Epidemiology is devoted to epidemiologic research and methodological development",
          "Assessments of local and state public health data and programs using epidemiologic methods",
          "Novel applications of epidemiologic methods",
          "must show either methodological innovation or use the data to address etiological or research questions in a novel way",
          "the appropriateness of the dataset for the study objectives"]:
    ok(q in rec, f"scope quote: {q[:50]}")

# --- 10 rejection-risk checks + R-05 readership = 11 rows all yes ---
ok(sum(1 for l in rec.splitlines() if l.startswith("| ") and ("| 是 |" in l or "| 是（无同题） |" in l)) >= 11,
   "11 self-check rows answer yes")
ok("读者群优先级" in rec and "R-05" in rec, "R-05 readership follow-up present")
for k in ["Decouflé 1980", "Tanksley 2025", "Wingate 2025", "36/40"]:
    ok(k in rec, f"innovation evidence: {k}")

# --- gate facts ---
for k in ["163 项断言 0 失败", "164 项断言 0 失败", "256 项断言", "84 项断言", "PASS 100/100",
          "31/31 = 100.0%", "31/34 = 91.2%", "22 页", "2,400.2 秒", "No P0 remains",
          "14,782,632 字节", "627", "171/171", "97 项 0 失败"]:
    ok(k in rec, f"gate fact: {k}")

# --- new-handbook archive + AI disclosure direct read ---
for k in ["新版手册", "论证链自检.md", "AI使用记录.md", "Declaration of generative AI",
          "L115", "References L119", "2026-12-30 20:40", "单匿名评审"]:
    ok(k in rec, f"new-handbook/AI item: {k}")

# --- manuscript and package frozen hashes ---
m_bytes, m_sha = sha256(D / "Manuscript_en_v2.1_Annals.md")
ok(m_bytes == 37777 and m_sha == "c5cfb55529fe33124ceab2e940f791ad3e81242197997846bf9661ed6249a3f8",
   "Manuscript_en_v2.1_Annals.md frozen hash/size")
ok(m_sha in rec, "record cites v2.1 manuscript sha")
v2_bytes, v2_sha = sha256(D / "Manuscript_en_v2_Annals.md")
ok(v2_sha == "4cec157d14aace8431df5e17bca8b437bcd8c67b19a18f64ffbc0db3cfe352c1", "v2 manuscript unchanged")

pkg = D / "投稿包_Annals_v2.1"
man_bytes, man_sha = sha256(pkg / "UPLOAD_MANIFEST.json")
ok(man_bytes == 3915 and man_sha.startswith("8d07ef7e4de0"), "UPLOAD_MANIFEST frozen hash/size")
man = json.loads((pkg / "UPLOAD_MANIFEST.json").read_text(encoding="utf-8"))
ok(man.get("total_files") == 13 and len(man.get("files", [])) == 13, "manifest lists 13 files")
ok(man.get("total_bytes") == 14782632, "manifest total bytes")
for f in man["files"]:
    p = pkg / f["name"]
    ok(p.exists(), f"package file exists: {f['name']}")
    if p.exists():
        b, s = sha256(p)
        ok(b == f["bytes"] and s == f["sha256"], f"package file bytes/sha match: {f['name']}")

# --- locks and ledger fresh ---
lock_path = WORK / "_ops" / "submission-locks.json"
ld = json.loads(lock_path.read_text(encoding="utf-8"))
vals = list(ld["locks"].values()) if isinstance(ld.get("locks"), dict) else ld.get("locks", [])
ok(len(vals) >= 81, "locks total >= 81")
ok(not any("annals of epidemiology" in json.dumps(v, ensure_ascii=False).lower() for v in vals),
   "Annals of Epidemiology 0 lock hits")
ok(any("joem-26-12945" in json.dumps(v, ensure_ascii=False).lower() and v.get("state") == "released" for v in vals),
   "JOEM-26-12945 released")
ledger = (WORK / "投稿台账.md").read_text(encoding="utf-8")
ok("Annals of Epidemiology" not in ledger, "ledger has no Annals record yet")

# --- record text hygiene ---
for bad in ["；", "——", "TODO", "TBD"]:
    ok(bad not in rec, f"record has no {bad}")
ok(PHONE not in rec and QQ not in rec, "no mobile number in record")

# --- updated argument chain and AI record ---
ac = (D / "论证链自检.md").read_text(encoding="utf-8")
ar = (D / "AI使用记录.md").read_text(encoding="utf-8")
for tx, name in [(ac, "argument chain"), (ar, "AI record")]:
    ok("投稿前检查记录_Annals_v2.1_2026-12-30.md" in tx, f"{name} cites stage 6 readiness record")
    ok("阶段 6" in tx, f"{name} has stage 6 entry")
ok("投稿就绪检查" in ar, "AI record names submission readiness check")
ok("L115" in rec and "c5cfb555" in ac, "argument chain cites v2.1 hash")

res = {
    "record": {"path": str(REC_PATH), "bytes": rec_bytes, "sha256": rec_sha,
               "lines": rec.count("\n") + 1},
    "checks_total": len(checks),
    "passed": len(checks) - len(fails),
    "failed": len(fails),
    "failures": fails,
    "status": "PASS" if not fails else "FAIL",
}
(R05 / "check_stage6_readiness_annals_v2_1_result.json").write_text(
    json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
print(res["status"], res["passed"], "/", res["checks_total"], "record", rec_bytes, rec_sha[:8])
if fails:
    for f in fails:
        print("FAIL:", f)
    raise SystemExit(1)
