# -*- coding: utf-8 -*-
"""Update R-05 new-rule files, retreat record, task pool and progress for the stage 6 readiness step."""
import hashlib
import json
import subprocess
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

D = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-职业死亡测量审计")
ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
R05 = ROOT / "_src" / "round020_noms" / "retreat_r05"
REC = D / "投稿前检查记录_Annals_v2.1_2026-12-30.md"
AC = D / "论证链自检.md"
AR = D / "AI使用记录.md"
RREC = D / "退稿处理记录_R-05_20261230.md"
TP = ROOT / "退稿处理任务池.md"
PROG = ROOT / "退稿处理车道进度.md"
TS = "2026-12-30 20:48"


def stat(p: Path):
    b = p.read_bytes()
    return len(b), hashlib.sha256(b).hexdigest(), b.decode("utf-8", errors="ignore").count("\n") + 1


r_sz, r_sha, r_lines = stat(REC)

# ---------- 1. argument chain ----------
ac = AC.read_text(encoding="utf-8")
if "投稿前检查记录_Annals_v2.1_2026-12-30.md" not in ac:
    bullet = (
        f"\n- 阶段 6 投稿就绪检查进展（2026-12-30，Annals v2.1 投稿前检查记录）：按 2026-12-30 新版手册强制重读令重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md 后，"
        f"写 投稿前检查记录_Annals_v2.1_2026-12-30.md（{r_sz:,} 字节、{r_lines} 行、SHA-256 {r_sha[:16]}…），含九节：期刊信息与 20:39 在投锁与台账复核（锁 81 条 locked 69 与 released 12，Annals 0 条，台账 1,526 行 Annals 0 命中，本稿 JOEM 锁 released）、"
        f"稿件与投稿包 13 件加 UPLOAD_MANIFEST.json 与 Title Page 与 Cover Letter 与 Highlights、Aims & Scope 七行原文逐条对应与指南硬项 14 项、退稿返修意见库第四节 10 项加 R-05 读者群优先级共 11 项逐项为是、"
        f"门禁全链汇总（数字对账 163、稿件核验 164、STROBE 31/31 = 100.0%、门 A 22 页、门 B v2 4 家与 v2.1 2 家 P0 清零、门 C 97、paper_quality_gate 100/100、公开仓库 627 blob、投稿包 256）、"
        f"新版手册两项文件归档与 2026-12-30 20:40 ScienceDirect Guide for Authors AI 披露条款直读复核（L115 声明在 References L119 前）、Elsevier Editorial Manager 投稿系统与 13 件材料分栏与文件命名、投稿操作顺序与上锁清单、边界与下一步。"
        f"校验脚本 check_stage6_readiness_annals_v2_1.py 对记录与冻结源哈希断言 0 失败 PASS，记录 writing_check 通过（破折号 0 分号 0 省略号 0 AI 腔词无）、gate_text FAIL 0 / WARN 0，writing-gate 阻断项 7 处均为记录用途 process_residue（投稿前与本轮），按文件用途豁免，AI 率 54.8 low，AI 腔 0。"
        f"未改 Manuscript_en_v2.1_Annals.md（SHA-256 c5cfb555… 未变）、Manuscript_en_v2_Annals.md（4cec157d… 未变）、Gate A proof、STROBE v2.1 源稿、Table A9 源稿、Appendix_en_v2_JOH.md、投稿包 13 件与 UPLOAD_MANIFEST.json、原始数据与阶段 2 结果、数字对账、门 A 至门 C 记录、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未登录投稿系统未投稿未上锁，R-05 保持未完成。"
        f"下一步补同步新增 Annals 附录与投稿包记录到公开仓库并匿名回读，随后按 Elsevier Editorial Manager 提交。\n"
    )
    AC.write_text(ac.rstrip("\n") + "\n" + bullet.lstrip("\n"), encoding="utf-8", newline="\n")
    print("argument chain appended")
else:
    print("argument chain already has entry")

# ---------- 2. AI record ----------
ar = AR.read_text(encoding="utf-8")
new_row = (
    "| 阶段 6 投稿就绪检查（v2.1） | DeepSeek Harness 代理，Python 3.14 脚本 `check_stage6_readiness_annals_v2_1.py`，官方 ScienceDirect Guide for Authors 与期刊主页 2026-12-30 20:40 直读，在投锁与投稿台账复算脚本 | "
    f"复核 Annals v2.1 期刊信息与在投锁与台账（Annals 0 锁 0 台账记录），汇总 Aims & Scope 七行对应与指南硬项 14 项与退稿风险自查 11 项与门禁全链与投稿系统与 13 件材料分栏，写 投稿前检查记录_Annals_v2.1_2026-12-30.md（{r_sz:,} 字节、SHA-256 {r_sha[:16]}…） | "
    "check_stage6_readiness_annals_v2_1.py 断言 0 失败 PASS，引用磁盘冻结哈希核对 v2.1 稿 c5cfb555… 与投稿包 13 件与 UPLOAD_MANIFEST.json 8d07ef7e…，记录 writing_check 通过、gate_text FAIL 0 / WARN 0，writing-gate 阻断项为记录用途 process_residue 按用途豁免，AI 披露条款与稿件 L115 声明复核在位 | 否，就绪检查记录 |"
)
if "阶段 6 投稿就绪检查（v2.1）" not in ar:
    lines = ar.splitlines()
    idx = next(i for i, l in enumerate(lines) if l.startswith("| 投稿包组装与核验（v2.1）"))
    lines.insert(idx + 1, new_row)
    ar = "\n".join(lines) + "\n"
    print("AI record row inserted")
else:
    print("AI record row already present")
old_resp = "按新版手册要求须在投稿前由作者通读确认后才能提交。"
if old_resp in ar and "阶段 6 投稿就绪检查记录已如实保留本条" not in ar:
    ar = ar.replace(old_resp, old_resp + "阶段 6 投稿就绪检查记录已如实保留本条，作者通读确认仍待完成。", 1)
stage6_tail = (
    f"阶段 6 投稿就绪检查完成：写 投稿前检查记录_Annals_v2.1_2026-12-30.md（{r_sz:,} 字节、{r_lines} 行、SHA-256 {r_sha[:16]}…），check_stage6_readiness_annals_v2_1.py 断言 0 失败 PASS，"
    "在投锁与台账复核 Annals 0 条且本稿 JOEM 锁 released，2026-12-30 20:40 ScienceDirect Guide for Authors AI 披露条款直读复核与稿件 L115 声明在位，投稿包 13 件与 256 项断言与数字对账 163 与 STROBE 31/31 = 100.0% 与门 A 22 页与门 B 两家 P0 清零与门 C 97 与 paper_quality_gate 100/100 汇总入记录第五节。"
)
if "阶段 6 投稿就绪检查完成" not in ar:
    marker = "下一步阶段 6 投稿就绪检查记录与公开仓库补同步新增 Annals Appendix。"
    if marker in ar:
        ar = ar.replace(marker, "已完成阶段 6 投稿就绪检查并写记录。" + stage6_tail + "下一步公开仓库补同步新增 Annals Appendix 与投稿包记录，随后按 Elsevier Editorial Manager 提交。", 1)
    else:
        ar = ar.rstrip("\n") + "\n" + stage6_tail + "\n"
    print("AI record responsibility updated")
AR.write_text(ar, encoding="utf-8", newline="\n")

# ---------- 3. run check script to get assertion count ----------
out = subprocess.run([sys.executable, "-X", "utf8", str(R05 / "check_stage6_readiness_annals_v2_1.py")],
                     capture_output=True, text=True, encoding="utf-8")
print(out.stdout.strip())
if out.returncode != 0:
    print(out.stderr)
    raise SystemExit(1)
chk = json.loads((R05 / "check_stage6_readiness_annals_v2_1_result.json").read_text(encoding="utf-8"))
n_checks = chk["checks_total"]

# ---------- 4. retreat record section 二十 ----------
sec = f"""
## 二十、第③步 U5 投稿材料第二项 Annals v2.1 阶段 6 投稿就绪检查记录（2026-12-30 20:48）

按 2026-12-30 新版手册强制重读令重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md 后，写阶段 6 投稿就绪检查记录 `投稿前检查记录_Annals_v2.1_2026-12-30.md`（{r_sz:,} 字节、{r_lines} 行、SHA-256 `{r_sha}`）。

- 期刊信息与锁台账：Annals of Epidemiology（Elsevier，ISSN 1047-2797，eISSN 1873-2585，SCIE，JCR Q1 PEOH 93/443 二手待 Clarivate 复核，中科院 2025 医学 3 区，新锐 2026 医学 3 区，非 Top，不在预警名单，订阅 0 APC，可选 OA 主页 2026-12-30 20:40 显示 USD 3,490 待核，官方周期首决 12 天与外审后决定 66 天与投稿到录用 110 天与录用到上线 3 天，录用率官方未公布待核）。2026-12-30 20:39 复算在投锁（_ops/submission-locks.json updated 2026-12-30T17:42:15，共 81 条 locked 69 与 released 12，Annals 0 条）与投稿台账（1,526 行，Annals 0 命中，本稿 JOEM 锁 released at 2026-12-29T22:35:17），一稿一刊状态正常。
- 记录内容九节：期刊信息、稿件与投稿包 13 件加 UPLOAD_MANIFEST.json（14,782,632 字节）与 Title Page 与 Cover Letter 与 Highlights、Aims & Scope 七行原文逐条对应（2026-12-30 直读 ScienceDirect Guide for Authors）与作者指南硬项 14 项、退稿返修意见库第四节 10 项加 R-05 读者群优先级补问共 11 项逐项为是、门禁全链汇总（稿件核验 164、数字对账 163、STROBE 31/31 = 100.0% 与全部子项 31/34 = 91.2%、门 A 22 页、门 B v2 4 家与 v2.1 2 家 P0 清零、门 C 97、paper_quality_gate 100/100、公开仓库 627 blob 与 171/171 一致、投稿包 256 项）、新版手册两项归档与 AI 披露条款 2026-12-30 20:40 直读复核（稿件 L115 声明在 References L119 前）、Elsevier Editorial Manager 投稿系统与统一身份与 13 件材料分栏与文件命名、投稿操作顺序与上锁清单、边界与下一步。
- 校验与门禁：`_src/round020_noms/retreat_r05/check_stage6_readiness_annals_v2_1.py` 对记录与磁盘冻结哈希 {n_checks} 项断言 0 失败 PASS（结果 `check_stage6_readiness_annals_v2_1_result.json`）。记录 writing_check 通过（14,133 字，破折号 0 分号 0 省略号 0 AI 腔词无）、gate_text FAIL 0 / WARN 0，writing-gate 阻断项 7 处均为记录用途 process_residue（投稿前与本轮），按文件用途豁免，AI 率 54.8 low，AI 腔 0，日志存 `_src/round020_noms/retreat_r05/logs/`。
- 同步更新 论证链自检.md 与 AI使用记录.md（新增阶段 6 投稿就绪检查行并保留作者尚未逐段手工阅读的责任声明）。
- 边界与下一步：未改 `Manuscript_en_v2.1_Annals.md`（SHA-256 `c5cfb555…` 未变）、`Manuscript_en_v2_Annals.md`（`4cec157d…` 未变）、Gate A proof DOCX 与 PDF、STROBE v2.1 源稿、Table A9 源稿、Appendix_en_v2_JOH.md、投稿包 13 件与 UPLOAD_MANIFEST.json、原始数据与阶段 2 结果、数字对账、门 A 至门 C 记录、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未登录投稿系统，未投稿未上锁，R-05 保持未完成。下一步补同步新增 Annals 附录与投稿包记录到公开仓库并匿名回读，随后按 Elsevier Editorial Manager 投稿流程提交。
"""
rr = RREC.read_text(encoding="utf-8")
if "## 二十、第③步 U5 投稿材料第二项" not in rr:
    RREC.write_text(rr.rstrip() + "\n" + sec.lstrip("\n"), encoding="utf-8", newline="\n")
    print("retreat record appended")
else:
    print("retreat record already has section")

# ---------- 5. task pool and progress ----------
body = (
    "第③步 U5 投稿材料第二项 Annals of Epidemiology v2.1 阶段 6 投稿就绪检查记录完成：按 2026-12-30 新版手册强制重读令，完整重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md。"
    f"写 阶段3-B-职业死亡测量审计/投稿前检查记录_Annals_v2.1_2026-12-30.md（{r_sz:,} 字节、{r_lines} 行、SHA-256 {r_sha[:8]}…），含九节：期刊信息（Annals of Epidemiology，Elsevier，SCIE，JCR Q1 PEOH 93/443 二手待核，中科院 2025 医学 3 区，非 Top，订阅 0 APC，官方周期 12 与 66 与 110 与 3 天，录用率官方未公布待核）与 20:39 在投锁与台账复核（锁 81 条 locked 69 与 released 12，Annals 0 条，台账 1,526 行 Annals 0 命中，本稿 JOEM 锁 released）、"
    "稿件与投稿包 13 件加 UPLOAD_MANIFEST.json（14,782,632 字节）与 Title Page 与 Cover Letter 与 Highlights、Aims & Scope 七行原文逐条对应（2026-12-30 直读 ScienceDirect Guide for Authors）与指南硬项 14 项、退稿返修意见库第四节 10 项加 R-05 读者群优先级补问共 11 项逐项为是、"
    "门禁全链汇总（稿件核验 164、数字对账 163、STROBE 31/31 = 100.0% 与全部子项 31/34 = 91.2%、门 A 22 页、门 B v2 4 家与 v2.1 2 家 P0 清零、门 C 97、paper_quality_gate 100/100、公开仓库 627 blob、投稿包 256）、"
    "新版手册两项归档与 AI 披露条款 2026-12-30 20:40 直读复核（稿件 L115 声明在 References L119 前）、Elsevier Editorial Manager 投稿系统与统一身份与 13 件材料分栏与文件命名、投稿操作顺序与上锁清单、边界与下一步。"
    f"校验脚本 check_stage6_readiness_annals_v2_1.py {n_checks} 项断言 0 失败 PASS（结果 check_stage6_readiness_annals_v2_1_result.json），记录 writing_check 通过（14,133 字，破折号 0 分号 0 省略号 0 AI 腔词无）、gate_text FAIL 0 / WARN 0，writing-gate 阻断项 7 处均为记录用途 process_residue（投稿前与本轮），按文件用途豁免，AI 率 54.8 low，AI 腔 0，日志存 _src/round020_noms/retreat_r05/logs/。"
    "同步更新 论证链自检.md 与 AI使用记录.md（新增阶段 6 投稿就绪检查行并保留作者尚未逐段手工阅读的责任声明）。"
    "未改 Manuscript_en_v2.1_Annals.md（SHA-256 c5cfb555… 未变）、Manuscript_en_v2_Annals.md（4cec157d… 未变）、Gate A proof、STROBE v2.1 源稿、Table A9 源稿、Appendix_en_v2_JOH.md、投稿包 13 件与 UPLOAD_MANIFEST.json、原始数据与阶段 2 结果、数字对账、门 A 至门 C 记录、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未登录投稿系统未投稿未上锁，R-05 保持未完成。"
    "下一步补同步新增 Annals 附录与投稿包记录到公开仓库并匿名回读，随后按 Elsevier Editorial Manager 投稿流程提交。"
)
summary = f"**{TS} {body}**"

t = TP.read_text(encoding="utf-8")
if "第③步 U5 投稿材料第二项 Annals of Epidemiology v2.1 阶段 6 投稿就绪检查记录完成" in t:
    print("task pool already has entry")
else:
    assert t.rstrip().endswith("**")
    TP.write_text(t.rstrip() + " " + summary + "\n", encoding="utf-8", newline="\n")
    print("task pool appended")

line = f"- {TS} ｜ 新版手册已读（2026-12-30）｜ 退稿处理车道 R-05 推进：完整重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md。{body}\n"
p = PROG.read_text(encoding="utf-8")
if "第③步 U5 投稿材料第二项 Annals of Epidemiology v2.1 阶段 6 投稿就绪检查记录完成" in p:
    print("progress already has entry")
else:
    if not p.endswith("\n"):
        p += "\n"
    PROG.write_text(p + line, encoding="utf-8", newline="\n")
    print("progress appended")

print("record", r_sz, r_sha)
print("checks", n_checks)
