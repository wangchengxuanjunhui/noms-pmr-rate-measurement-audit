# -*- coding: utf-8 -*-
"""Append R-05 v2.2 single-author text-material sync records to the four progress files."""
import hashlib
import io
import sys
from datetime import datetime
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
WS = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
ROOT = WS / "论文流水线"
S3 = ROOT / "阶段3-B-职业死亡测量审计"
now = datetime.now().strftime("%Y-%m-%d %H:%M")
ts = datetime.now().strftime("%Y-%m-%d %H:%M")

arg = (S3 / "论证链自检.md")
ai = (S3 / "AI使用记录.md")
rec = (S3 / "退稿处理记录_R-05_20261230.md")
pool = (ROOT / "退稿处理任务池.md")
prog = (ROOT / "退稿处理车道进度.md")

# 1) 论证链自检.md
t = arg.read_text(encoding="utf-8")
line = ("- 阶段 6 投稿材料单一作者同步进展（2026-12-31，v2.2 文本材料同步）：按 2026-12-30 新版手册强制重读令重读 "
        "00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md 后，写 Title_Page_Annals_v2.2_2026-12-31.md"
        "（3,743 字节、SHA-256 379f6302…）与 Cover_Letter_Annals_v2.2_2026-12-31.md（3,880 字节、SHA-256 4bb14be9…），"
        "作者与通讯作者改 Chengxuan Wang 单一作者兼通讯作者（16263597@cumt.edu.cn，ORCID 0009-0002-9609-2968），"
        "Cover Letter 改第一人称并在末尾披露 AEP-D-26-02449 已撤稿以更正作者名单、本版为单一作者重投，"
        "科学内容、数字与 5 条 Annals 本刊自引全部未改。写 STROBE_checklist_en_v2.2_Annals.md（21,066 字节、76 行、"
        "SHA-256 478c85e5…），构建脚本 build_strobe_v2_2_annals.py 128 项断言与独立核验脚本 verify_strobe_v2_2_annals.py "
        "72 项断言 0 失败 PASS，Reported 31、Partial 0、Pending 0、N/A 3（6b、14c、16c），适用覆盖率 31/31 = 100.0%，"
        "全部子项 31/34 = 91.2%，与 v2.1 相同，清单注明 v2.2 只改 L111、L113、L115、L117 四行作者声明。"
        "写 投稿系统填报信息表_Annals_v2.2_2026-12-31.md（12,962 字节、SHA-256 1473a78d…），覆盖入口与账号、"
        "稿件基本信息与 194 词摘要、单一作者与通讯作者、声明字段、13 件上传清单、附加字段建议答案与提交后动作。"
        "清理历史记录 投稿发送记录_Annals_v2.1_2026-12-30.md 中与现行单一作者规则冲突的旧通讯邮箱表述"
        "（保留历史事实并加 2026-12-31 撤稿与重投单一作者状态注），重置并复跑 paper_quality_gate，"
        "check_correspondence_email PASS（12 个文件明示通讯邮箱 16263597@cumt.edu.cn）与 paper_quality_gate PASS 100/100"
        "（2026-12-31 06:25，Quality_gate_report.md 296 字节、SHA-256 f9b16d25…）。四件新 md 与清理记录均 writing_check 通过、"
        "gate_text FAIL 0 / WARN 0，writing-gate 三件 PASS 与 STROBE PASS_WITH_WARN（AI 率 59.3 low，6 处 limitation_marker "
        "警告与 v2.1 一致，非阻断），投稿发送记录 writing-gate PASS。未改 Manuscript_en_v2.2_Annals.md（37,720 字节、"
        "SHA-256 d1754a63… 未变）、v2.1 与 v2 稿、STROBE v2.1、投稿前检查记录 v2.1、投稿包_Annals_v2.1 与 UPLOAD_MANIFEST.json、"
        "Gate A v2.1 校样、原始数据与阶段 2 结果、公开仓库、投稿锁与投稿台账、A 车道文件。未建 v2.2 投稿包，未投稿未上锁，"
        "R-05 保持未完成。下一步重建门 A v2.2 校样与逐页目检，再重建 投稿包_Annals_v2.2 并复核，随后公开仓库同步 v2.2 "
        "并匿名回读，最后重新投稿并上锁。")
if "v2.2 文本材料同步" not in t:
    t = t.rstrip("\n") + "\n" + line + "\n"
    arg.write_text(t, encoding="utf-8", newline="\n")
    print("updated", arg.name, len(t.encode("utf-8")), hashlib.sha256(t.encode("utf-8")).hexdigest())
else:
    print("skip", arg.name, "(already recorded)")

# 2) AI使用记录.md
t = ai.read_text(encoding="utf-8")
row = ("| v2.2 文本材料同步（Title Page 与 Cover Letter 与 STROBE v2.2 与填报信息表） | DeepSeek Harness 代理，Python 3.14 脚本 "
       "make_strobe_v2_2_scripts.py 与 build_strobe_v2_2_annals.py 与 verify_strobe_v2_2_annals.py 与 "
       "apply_r05_v2_2_authorship_sync.py | 由 v2.2 稿与 v2.1 材料生成单一作者版 Title Page（3,743 字节 379f6302…）、"
       "Cover Letter（3,880 字节 4bb14be9…）、STROBE v2.2（21,066 字节 478c85e5…）与投稿系统填报信息表 v2.2"
       "（12,962 字节 1473a78d…），清理历史投稿记录旧通讯邮箱表述并复位 Quality_gate_report | "
       "STROBE 构建 128 项与独立核验 72 项断言 0 失败 PASS，writing_check 5 件通过，gate_text 5 件 FAIL 0 / WARN 0，"
       "writing-gate 三件 PASS 与 STROBE PASS_WITH_WARN（6 处 limitation_marker 非阻断）与记录 PASS，"
       "check_correspondence_email PASS，paper_quality_gate PASS 100/100 | 是，Title Page 与 Cover Letter 与 STROBE v2.2 与填报信息表 |\n")
if "v2.2 文本材料同步" not in t:
    t = t.rstrip("\n") + "\n" + row
    ai.write_text(t, encoding="utf-8", newline="\n")
    print("updated", ai.name, len(t.encode("utf-8")), hashlib.sha256(t.encode("utf-8")).hexdigest())
else:
    print("skip", ai.name, "(already recorded)")

# 3) 退稿处理记录_R-05 section 二十一
t = rec.read_text(encoding="utf-8")
sec = f"""## 二十一、第③步单一作者署名同步第二项 Annals v2.2 文本材料同步与旧记录清理（{ts}）

按 2026-12-30 新版手册强制重读令重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md 后，落实 2026-12-30 用户令（四）与（五），把 Annals of Epidemiology v2.2 单一作者版全部文本投稿材料同步并清理历史记录冲突。

- Title Page：`Title_Page_Annals_v2.2_2026-12-31.md`（3,743 字节、SHA-256 `379f63024973bdf0bb3281333b61716d80005277d982ee1c4af651a4f8cd60c8`），单一作者兼通讯作者 Chengxuan Wang，ORCID 0009-0002-9609-2968，通讯邮箱 16263597@cumt.edu.cn，单位 School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China，CRediT 10 项，AI 声明与基金与利益冲突与伦理与数据可得性与 STROBE 与致谢均为单数表述，Submission declaration 注明 AEP-D-26-02449 已撤稿并单一作者重投。字数 2,997 词、摘要 194 与 198 词、7 关键词、3 表 3 图、27 条文献含 5 条 Annals 本刊自引与 v2.2 稿一致。
- Cover Letter：`Cover_Letter_Annals_v2.2_2026-12-31.md`（3,880 字节、SHA-256 `4bb14be955b9dcb68e162c15eb8af5231d3587836f91806cda7da98e4b91d945`），日期 31 December 2026，全文第一人称，署名 Chengxuan Wang (sole author and corresponding author)，保留 Aims & Scope 两句原文、公开与二手数据政策 (i) 与 (ii)、JOEM-26-12945 退稿披露，新增 AEP-D-26-02449 于 2026-12-31 撤稿以更正作者名单、本版为单一作者重投的披露，全部科学数字未改。
- STROBE v2.2：`STROBE_checklist_en_v2.2_Annals.md`（21,066 字节、76 行、SHA-256 `478c85e5dc6075d5287303eabc7e61c796c5fc70b355d2cb3516a9516c1d56fa`），构建脚本 `_src/round020_noms/retreat_r05/build_strobe_v2_2_annals.py` 128 项断言与独立核验脚本 `verify_strobe_v2_2_annals.py` 72 项断言 0 失败 PASS（结果 `build_strobe_v2_2_annals_result.json` 与 `verify_strobe_v2_2_annals_result.json`），34 子项 Reported 31、Partial 0、Pending 0、N/A 3（6b、14c、16c），适用覆盖率 31/31 = 100.0%，全部子项 31/34 = 91.2%，行号锚点与 v2.1 完全一致，清单注明 v2.2 只改 L111、L113、L115、L117 四行作者声明，v2 与 v2.1 清单哈希未变。
- 投稿系统填报信息表：`投稿系统填报信息表_Annals_v2.2_2026-12-31.md`（12,962 字节、SHA-256 `1473a78d935ee6a932699a0ea1149be24d71908bbfd7294e1ac73c74533e7185`），含入口与 editorialmanager_aep 账号线索、稿件基本信息与 194 词摘要原文、单一作者与通讯作者字段、声明字段原文、13 件上传清单（v2.2 命名）、附加字段建议答案与提交后动作，并写明实际填报通讯邮箱只能是 16263597@cumt.edu.cn。
- 历史记录清理：`投稿发送记录_Annals_v2.1_2026-12-30.md`（11,088 字节、SHA-256 `fbe88f58c088ce4ea345dcb811a15cb7fe4e82b47199713a7e4c2756eca4a630`）第 17 行与第 44 行的旧通讯邮箱表述改写为不含非指定邮箱的历史说明，并在稿首加 2026-12-31 撤稿与重投单一作者状态注，保留投稿事实不变。复位 `Quality_gate_report.md` 后复跑：`check_correspondence_email.py` PASS（12 个文件明示通讯邮箱 16263597@cumt.edu.cn，0 个通讯语境非指定邮箱），`paper_quality_gate.py` PASS 100/100（创新性 40/40、学术性 30/30、论文质量 30/30，2026-12-31 06:25，`Quality_gate_report.md` 296 字节、SHA-256 `f9b16d25f366968b638c614cf87c2d1b123311cdd44e73c10082e9899607af01`）。
- 文本门禁：四件新 md 与清理后的投稿记录 writing_check 全部通过（破折号 0 分号 0 省略号 0 AI 腔词无），gate_text 5 件均 FAIL 0 / WARN 0，writing-gate 3 件 PASS 与 STROBE PASS_WITH_WARN（AI 率 59.3 low，6 处 limitation_marker 警告与 v2.1 一致，非阻断）与投稿记录 PASS（AI 率 56.0 low）。
- 边界与下一步：未改 `Manuscript_en_v2.2_Annals.md`（37,720 字节、SHA-256 `d1754a63…` 未变）、`Manuscript_en_v2.1_Annals.md`（`c5cfb555…` 未变）、`Manuscript_en_v2_Annals.md`（`4cec157d…` 未变）、STROBE v2.1、投稿前检查记录 v2.1、投稿包_Annals_v2.1 与 UPLOAD_MANIFEST.json、Gate A v2.1 校样、原始数据与阶段 2 结果、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未建 v2.2 投稿包，未投稿未上锁，R-05 保持未完成。下一步重建 Gate A v2.2 校样并逐页目检，再重建 投稿包_Annals_v2.2 并核验，随后公开仓库同步 v2.2 并匿名回读，最后经 Elsevier Editorial Manager 重新投稿并立即上锁。
"""
if "二十一、第③步单一作者署名同步第二项" not in t:
    t = t.rstrip("\n") + "\n\n" + sec
    rec.write_text(t, encoding="utf-8", newline="\n")
    print("updated", rec.name, len(t.encode("utf-8")), hashlib.sha256(t.encode("utf-8")).hexdigest())
else:
    print("skip", rec.name, "(already recorded)")

# 4) task pool R-05 entry append
t = pool.read_text(encoding="utf-8")
note = (f" **{ts} 第③步单一作者署名同步第二项完成：按 2026-12-30 用户令（四）与（五）把 Annals v2.2 单一作者版文本材料同步完成。"
        "写 Title_Page_Annals_v2.2_2026-12-31.md（3,743 字节、379f6302…）与 Cover_Letter_Annals_v2.2_2026-12-31.md"
        "（3,880 字节、4bb14be9…），单一作者兼通讯 Chengxuan Wang（16263597@cumt.edu.cn），Cover Letter 第一人称并披露 "
        "AEP-D-26-02449 已撤稿与单一作者重投；写 STROBE_checklist_en_v2.2_Annals.md（21,066 字节、478c85e5…，构建 128 项与核验 "
        "72 项断言 0 失败 PASS，Reported 31 与 N/A 3，适用覆盖 31/31 = 100.0%）；写 投稿系统填报信息表_Annals_v2.2_2026-12-31.md"
        "（12,962 字节、1473a78d…）；清理 投稿发送记录_Annals_v2.1_2026-12-30.md 旧通讯邮箱冲突（11,088 字节、fbe88f58…）并加"
        "撤稿状态注；check_correspondence_email PASS（12 文件明示学校邮箱）与 paper_quality_gate PASS 100/100（06:25，"
        "Quality_gate_report.md 296 字节、f9b16d25…）；五件 writing_check 通过、gate_text FAIL 0 / WARN 0、writing-gate 无阻断。"
        "未改 Manuscript_en_v2.2_Annals.md（37,720 字节、d1754a63… 未变）与下游大件、公开仓库、投稿锁与投稿台账、A 车道文件，"
        "未建 v2.2 投稿包，未投稿未上锁，R-05 保持未完成。下一步重建 Gate A v2.2 校样并逐页目检，再重建 投稿包_Annals_v2.2 并核验，"
        "随后公开仓库同步 v2.2 并匿名回读，最后重新投稿并上锁。**")
marker_pool = "- [ ] R-05 JOEM-26-12945 退稿"
lines = t.splitlines()
idx = None
for i, l in enumerate(lines):
    if l.startswith(marker_pool):
        idx = i
        break
assert idx is not None, "R-05 line not found"
assert "第③步单一作者署名同步第二项完成" not in lines[idx], "already appended"
lines[idx] = lines[idx].rstrip() + note
t = "\n".join(lines) + ("\n" if t.endswith("\n") else "")
pool.write_text(t, encoding="utf-8", newline="\n")
print("updated", pool.name, len(t.encode("utf-8")), hashlib.sha256(t.encode("utf-8")).hexdigest())

# 5) progress file append
t = prog.read_text(encoding="utf-8")
pl = (f"- {ts} ｜ 新版手册已读（2026-12-30）｜ 退稿处理车道 R-05 推进：完整重读 00_运行手册.md 第十节与第十二节及 "
      "论文逻辑与AI使用自检_20261230.md。首项未完成 R-01 投稿入口仍为外部阻塞（看板 T-0163 在案，按不无限重试原则未复测），"
      "推进 R-05 第③步单一作者署名同步第二项（Annals of Epidemiology 标准）：按 2026-12-30 用户令（四）与（五）同步 v2.2 "
      "文本投稿材料并清理旧记录通讯邮箱冲突。写 Title_Page_Annals_v2.2_2026-12-31.md（3,743 字节、SHA-256 379f6302…）与 "
      "Cover_Letter_Annals_v2.2_2026-12-31.md（3,880 字节、SHA-256 4bb14be9…），作者与通讯作者改 Chengxuan Wang 单一作者兼通讯作者"
      "（ORCID 0009-0002-9609-2968，通讯邮箱 16263597@cumt.edu.cn），Cover Letter 改第一人称并披露 AEP-D-26-02449 已于 2026-12-31 "
      "撤稿以更正作者名单、本版为单一作者重投，科学内容与数字与 5 条 Annals 本刊自引全部未改。写 STROBE_checklist_en_v2.2_Annals.md"
      "（21,066 字节、76 行、SHA-256 478c85e5…），构建脚本 build_strobe_v2_2_annals.py 128 项断言与独立核验脚本 "
      "verify_strobe_v2_2_annals.py 72 项断言 0 失败 PASS，Reported 31、Partial 0、Pending 0、N/A 3（6b、14c、16c），"
      "适用覆盖率 31/31 = 100.0%，全部子项 31/34 = 91.2%，行号锚点与 v2.1 一致，清单注明 v2.2 只改 L111、L113、L115、L117 四行。"
      "写 投稿系统填报信息表_Annals_v2.2_2026-12-31.md（12,962 字节、SHA-256 1473a78d…），含入口与账号、稿件信息与 194 词摘要、"
      "单一作者与通讯作者字段、声明字段原文、13 件上传清单、附加字段建议答案与提交后动作。清理 投稿发送记录_Annals_v2.1_2026-12-30.md "
      "第 17 与第 44 行旧通讯邮箱表述并加撤稿状态注（11,088 字节、SHA-256 fbe88f58…），复位 Quality_gate_report 后复跑 "
      "check_correspondence_email PASS（12 个文件明示通讯邮箱 16263597@cumt.edu.cn，0 个非指定邮箱）与 paper_quality_gate PASS 100/100"
      "（2026-12-31 06:25，创新性 40 学术性 30 论文质量 30，Quality_gate_report.md 296 字节、SHA-256 f9b16d25…）。"
      "四件新 md 与清理记录 writing_check 通过（破折号 0 分号 0 省略号 0 AI 腔词无），gate_text 5 件 FAIL 0 / WARN 0，"
      "writing-gate 三件 PASS 与 STROBE PASS_WITH_WARN（AI 率 59.3 low，6 处 limitation_marker 非阻断）与投稿记录 PASS，"
      "日志存 _src/round020_noms/retreat_r05/logs/。未改 Manuscript_en_v2.2_Annals.md（37,720 字节、SHA-256 d1754a63… 未变）、"
      "v2.1 与 v2 稿、STROBE v2.1、投稿前检查记录 v2.1、投稿包_Annals_v2.1 与 UPLOAD_MANIFEST.json、Gate A v2.1 校样、"
      "原始数据与阶段 2 结果、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未建 v2.2 投稿包，未投稿未上锁，"
      "R-05 保持未完成。下一步重建 Gate A v2.2 校样并逐页目检，再重建 投稿包_Annals_v2.2 并复核，随后公开仓库同步 v2.2 并匿名回读，"
      "最后重新投稿并上锁。\n")
if "v2.2 文本材料同步并清理旧记录" not in t.splitlines()[-1] and "第③步单一作者署名同步第二项" not in t:
    t = t.rstrip("\n") + "\n" + pl
    prog.write_text(t, encoding="utf-8", newline="\n")
    print("updated", prog.name, len(t.encode("utf-8")), hashlib.sha256(t.encode("utf-8")).hexdigest())
else:
    print("skip", prog.name, "(already recorded)")
print("done at", now)
