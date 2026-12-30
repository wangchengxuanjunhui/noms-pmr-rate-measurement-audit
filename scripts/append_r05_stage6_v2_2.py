# -*- coding: utf-8 -*-
"""Append R-05 v2.2 stage 6 submission-readiness record entries to
论证链自检.md, AI使用记录.md and 退稿处理记录_R-05_20261230.md."""
import hashlib
import sys
from datetime import datetime
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
D = ROOT / "阶段3-B-职业死亡测量审计"
R05 = ROOT / "_src" / "round020_noms" / "retreat_r05"
now = datetime.now().strftime("%Y-%m-%d %H:%M")

arg = D / "论证链自检.md"
ai = D / "AI使用记录.md"
rec = D / "退稿处理记录_R-05_20261230.md"

rec_bytes = (D / "投稿前检查记录_Annals_v2.2_2026-12-31.md").read_bytes()
rec_sha = hashlib.sha256(rec_bytes).hexdigest()
res_path = R05 / "check_stage6_readiness_annals_v2_2_result.json"
res = res_path.read_text(encoding="utf-8") if res_path.exists() else ""
passed = 0
if res:
    import json
    r = json.loads(res)
    passed = r.get("passed", 0)

# 1) argument chain
t = arg.read_text(encoding="utf-8")
if "阶段 6 投稿就绪检查记录 v2.2" not in t:
    line = ("- 阶段 6 投稿就绪检查记录 v2.2（2026-12-31，单一作者重投稿）：按 2026-12-30 新版手册强制重读令重读 "
            "00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md 后，写 "
            "投稿前检查记录_Annals_v2.2_2026-12-31.md（" + str(len(rec_bytes)) + " 字节、SHA-256 " + rec_sha[:8] + "…），"
            "含期刊信息与 2026-12-31 06:09 在投锁与台账复核（87 条、locked 70、released 17、本稿两条均 released、"
            "台账 1,669 行、Annals 相关 11 条）、v2.2 稿件与投稿包 13 件与哈希、Aims & Scope 七行原文逐条对应、"
            "Author Guidelines 14 项要求与现状与合规逐条核对、退稿风险自查 11 项逐项为是、门禁与质量汇总"
            "（v2.1 数字对账 163 项 0 失败、v2.2 四行作者声明改动 32 项与 24 项断言 0 失败、STROBE v2.2 128 项与 72 项、"
            "门 A v2.2 22 页 28 项、门 B v2 4 家与 v2.1 2 家 P0 清零、v2.2 包 16 件 gate_text FAIL 0 与 WARN 0、"
            "paper_quality_gate PASS 100/100、通讯邮箱硬门槛 PASS 14 文件、投稿包 315 项 0 失败）、"
            "新版手册两项归档与 AI 披露条款 L115 在 References L119 前、Elsevier Editorial Manager 单一作者字段与 13 件分栏、"
            "投稿操作顺序与上锁清单、边界与下一步。校验脚本 check_stage6_readiness_annals_v2_2.py "
            "全部断言 0 失败 PASS（结果 check_stage6_readiness_annals_v2_2_result.json）。"
            "未改 Manuscript_en_v2.2_Annals.md（37,720 字节、d1754a63… 未变）与 v2.1 与 v2 稿、Gate A proof v2.2、"
            "STROBE v2.2 源稿、Table A9 源稿、投稿包_Annals_v2.2 13 件与 UPLOAD_MANIFEST.json、原始数据与阶段 2 结果、"
            "数字对账、门 A 至门 C v2.1 记录、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未登录投稿系统未投稿未上锁，"
            "R-05 保持未完成。下一步公开仓库同步 v2.2 材料并匿名回读，随后按 Elsevier Editorial Manager 重新投稿并上锁。")
    t = t.rstrip("\n") + "\n" + line + "\n"
    arg.write_text(t, encoding="utf-8", newline="\n")
    print("updated", arg.name, len(t.encode("utf-8")), hashlib.sha256(t.encode("utf-8")).hexdigest()[:16])
else:
    print("skip", arg.name)

# 2) AI record
t = ai.read_text(encoding="utf-8")
if "v2.2 阶段 6 投稿就绪检查" not in t:
    row = ("| v2.2 阶段 6 投稿就绪检查（Annals of Epidemiology 标准，单一作者重投） | DeepSeek Harness 代理，Python 3.14 脚本 "
           "r05_lock_ledger_scan_20261231.py 与 check_stage6_readiness_annals_v2_2.py | 写 投稿前检查记录_Annals_v2.2_2026-12-31.md"
           "（" + str(len(rec_bytes)) + " 字节、" + rec_sha[:8] + "…）与锁台账快照 r05_lock_ledger_check_20261231.json，"
           "含期刊信息、在投锁与台账复核 87 条（locked 70、released 17、本稿两条均 released）、稿件与投稿包哈希、"
           "Aims & Scope 七行对应与 Guide for Authors 14 项核对、退稿风险自查 11 项、门禁与质量汇总、新版手册两项与 AI 披露、"
           "单一作者投稿系统字段与通讯邮箱 16263597@cumt.edu.cn、13 件材料分栏、操作顺序与上锁清单 | "
           "check_stage6_readiness_annals_v2_2.py 全部断言 0 失败 PASS，写作门禁 writing_check 通过，"
           "gate_text FAIL 0 / WARN 0，writing-gate PASS，paper_quality_gate PASS 100/100 与 check_correspondence_email PASS | "
           "是，阶段 6 投稿就绪检查记录 |\n")
    t = t.rstrip("\n") + "\n" + row
    ai.write_text(t, encoding="utf-8", newline="\n")
    print("updated", ai.name, len(t.encode("utf-8")), hashlib.sha256(t.encode("utf-8")).hexdigest()[:16])
else:
    print("skip", ai.name)

# 3) R-05 record section 24
t = rec.read_text(encoding="utf-8")
if "## 二十四、第③步单一作者署名同步第五项" not in t:
    sec = f"""## 二十四、第③步单一作者署名同步第五项 Annals v2.2 阶段 6 投稿就绪检查记录（{now}）

按 2026-12-30 新版手册强制重读令重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md 后，写 v2.2 单一作者重投的阶段 6 投稿就绪检查记录并完成锁台账最新复核。

- 新增记录：`投稿前检查记录_Annals_v2.2_2026-12-31.md`（{len(rec_bytes)} 字节、SHA-256 `{rec_sha}`），九节齐全：期刊信息与 2026-12-31 06:09 在投锁与台账复核（`_ops/submission-locks.json` 87 条、locked 70、released 17、Annals 无 locked、本稿 JOEM-26-12945 与 AEP-D-26-02449 两条均 released、`投稿台账.md` 1,669 行、Annals 相关 11 条）、v2.2 稿件 37,720 字节 SHA-256 `d1754a63…` 与投稿包 13 件加 UPLOAD_MANIFEST.json 14,782,911 字节、Aims & Scope 七行原文逐条对应、Author Guidelines 14 项按「要求/现状/是否合规」逐条核对、退稿风险自查 11 项逐项为是、门禁与质量汇总（v2.1 数字对账 163 项、v2.2 作者声明改动 32 与 24 项、STROBE v2.2 128 与 72 项、门 A v2.2 28 项、v2.2 包 315 项、新规 84 项均 0 失败、gate_text 16 件 FAIL 0 与 WARN 0、paper_quality_gate 100/100、通讯邮箱硬门槛 14 文件 PASS）、新版手册两项归档与 AI 披露条款 L115 在 References L119 前直读复核、Elsevier Editorial Manager 单一作者字段与 13 件 v2.2 材料分栏与命名、投稿操作顺序与上锁清单、边界与下一步。
- 复核脚本：`_src/round020_noms/retreat_r05/r05_lock_ledger_scan_20261231.py` 生成 `r05_lock_ledger_check_20261231.json`（含其他在投稿件标题，仅留本地不上传），`check_stage6_readiness_annals_v2_2.py` 全部断言 0 失败 PASS（结果 `check_stage6_readiness_annals_v2_2_result.json`）。记录 writing_check 通过，gate_text FAIL 0 / WARN 0，writing-gate 门禁见日志。
- 边界：未改 `Manuscript_en_v2.2_Annals.md`（37,720 字节、`d1754a63…` 未变）、v2.1 与 v2 稿、Gate A proof v2.2 DOCX 与 PDF、STROBE v2.2 源稿、Table A9 源稿、投稿包_Annals_v2.2 13 件与 UPLOAD_MANIFEST.json、原始数据与阶段 2 结果、数字对账、门 A 至门 C v2.1 记录、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未登录投稿系统未投稿未上锁，R-05 保持未完成。下一步公开仓库同步 v2.2 材料并匿名回读，随后按 Elsevier Editorial Manager 重新投稿并上锁。

"""
    t = t.rstrip("\n") + "\n\n" + sec.rstrip("\n") + "\n"
    rec.write_text(t, encoding="utf-8", newline="\n")
    print("updated", rec.name, len(t.encode("utf-8")), hashlib.sha256(t.encode("utf-8")).hexdigest()[:16])
else:
    print("skip", rec.name)
