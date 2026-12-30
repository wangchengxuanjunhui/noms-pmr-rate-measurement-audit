# -*- coding: utf-8 -*-
"""Append the R-05 Annals v2.1 package step to the retreat record, task pool and lane progress."""
import hashlib
from pathlib import Path

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
D = ROOT / "阶段3-B-职业死亡测量审计"
R05 = ROOT / "_src" / "round020_noms" / "retreat_r05"
tp = ROOT / "退稿处理任务池.md"
prog = ROOT / "退稿处理车道进度.md"
rec = D / "退稿处理记录_R-05_20261230.md"
ts = "2026-12-30 20:38"


def stat(p):
    b = p.read_bytes()
    return len(b), hashlib.sha256(b).hexdigest(), b.decode("utf-8", errors="ignore").count("\n") + 1


pkg_rec = D / "投稿包_Annals_v2.1组装与核验记录_2026-12-30.md"
pk = D / "投稿包_Annals_v2.1"
man = pk / "UPLOAD_MANIFEST.json"
r_sz, r_sha, _ = stat(pkg_rec)
m_sz, m_sha, _ = stat(man)
ac_sz, ac_sha, _ = stat(D / "论证链自检.md")
ar_sz, ar_sha, _ = stat(D / "AI使用记录.md")
ap_sz, ap_sha, _ = stat(D / "Supplementary_Appendix_Annals_v2.1_2026-12-30.md")
v_sz, v_sha, _ = stat(R05 / "verify_submission_package_annals_v2_1_result.json")

sec = f"""
## 十九、第③步 U5 投稿材料第一项 Annals v2.1 投稿包组装与核验（2026-12-30 20:38）

按 2026-12-30 新版手册强制重读令重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md 后，完成 Annals of Epidemiology 改投版 v2.1 投稿包组装与核验。

- 投稿包：`阶段3-B-职业死亡测量审计/投稿包_Annals_v2.1/` 共 13 件加 `UPLOAD_MANIFEST.json`（{m_sz:,} 字节，SHA-256 {m_sha}），合计 14,782,632 字节。主稿提交件 `Manuscript_en_v2.1_Annals.docx`（2,878,241 字节，SHA-256 `b78420cbe8ab…`，22 页）以 Gate A proof（SHA-256 `338178a1…`）为底稿，只重写 docProps/core.xml 标题与主题，其余压缩包条目逐字节一致，正文段落与 3 表与 3 幅内嵌图与 proof 逐项一致。Title Page `Title_Page_Annals_v2.1_2026-12-30.docx`（1 页 461 词）、Cover Letter `Cover_Letter_Annals_2026-12-30.docx`（1 页 525 词，含 Aims & Scope 两句原文与公开数据政策 (i) 与 (ii) 与 JOEM-26-12945 披露，不写资助与作者声明与推荐审稿人）、Highlights `Highlights_Annals_v2.1_2026-12-30.docx`（4 条，字符数 78 与 68 与 67 与 70，均不超过 85）、`Table1_Annals_v2.1.docx` 至 `Table3_Annals_v2.1.docx`（各 1 页，137 个非空单元格与 v2.1 稿逐格一致）、`Figure1.tif` 至 `Figure3.tif`（1200 dpi TIFF，8728×3935 与 8586×6671 与 9196×6652 px）、`Supplementary_Appendix_Annals_v2.1_2026-12-30.docx`（8 页 11 表 A1 至 A8）、`Supplementary_Table_A9_Annals_v2.docx`（1 页 16×5 表）、`STROBE_checklist_en_v2.1_Annals.docx`（4 页 7×3 与 35×5 两表，Reported 31 与 N/A 3，适用子项 31/31 = 100.0%）。
- 新源稿与清理：新建 `Title_Page_Annals_v2.1_2026-12-30.md`、`Cover_Letter_Annals_2026-12-30.md`、`Highlights_Annals_v2.1_2026-12-30.md` 与 `Supplementary_Appendix_Annals_v2.1_2026-12-30.md`（{ap_sz:,} 字节、297 行、SHA-256 {ap_sha[:8]}…），附录以 `Appendix_en_v2_JOH.md`（SHA-256 `f63fd829…` 未改）为源只改三处：页首稿件与目标刊与日期、3 处 analysable 改 analyzable、Table A4 表注内部路径一句改为指向公开分析仓库，行数仍 297 行，消除旧目标刊 Journal of Occupational Health 页首与内部路径两个入包隐患。
- 脚本与核验：`_src/round020_noms/retreat_r05/build_annals_v2_1_submission_package.py` 一次构建，元数据 `submission_package_annals_v2_1_build_meta.json`。`verify_submission_package_annals_v2_1.py` 256 项断言 0 失败 PASS（结果 `verify_submission_package_annals_v2_1_result.json`，{v_sz:,} 字节、SHA-256 {v_sha[:8]}…），`verify_package_record_annals_v2_1.py` 对记录 64 项断言 0 失败 PASS。文本门禁：`gate_text` 对 4 个新 md 与投稿包 10 件 docx（含主稿）与记录共 15 件均 FAIL 0 / WARN 0，`writing-gate` 14 件 PASS 与 STROBE DOCX 为 PASS_WITH_WARN（AI 率 60.8 low，无阻断项），`writing_check` 5 个新 md 全部通过（破折号 0 分号 0 AI 腔无），日志与汇总 `package_gates_annals_v2_1_summary.json` 存 `_src/round020_noms/retreat_r05/` 与 `logs/`。Word 导出 PDF 后 110 dpi 渲染并 read_image 逐页看 Title Page 1 页、Cover Letter 1 页、Highlights 1 页、Table 1 至 3、Appendix 前 2 页、Table A9、STROBE 首页，调整 Title Page 至 1 页与 Table A9 末列宽度后复看 PASS。
- 记录与新规文件：写 `投稿包_Annals_v2.1组装与核验记录_2026-12-30.md`（{r_sz:,} 字节、56 行、SHA-256 {r_sha}，writing_check 通过，gate_text FAIL 0 / WARN 0，writing-gate PASS AI 率 52.9 low）。同步更新 论证链自检.md（{ac_sz:,} 字节、SHA-256 {ac_sha[:8]}…）与 AI使用记录.md（{ar_sz:,} 字节、SHA-256 {ar_sha[:8]}…），两件 writing_check 通过、gate_text FAIL 0 / WARN 0，`verify_new_rule_files_r05_20261230.py` 84 项断言 0 失败 PASS。writing-gate 对两件新规文件记为既有 process_residue（论证链 3 处、AI使用记录 2 处，与门 C 记录按文件用途豁免一致，未新增）。
- 边界与下一步：未改 `Manuscript_en_v2.1_Annals.md`（SHA-256 `c5cfb555…` 未变）、`Manuscript_en_v2_Annals.md`（`4cec157d…` 未变）、Gate A proof DOCX 与 PDF、STROBE v2.1 源稿、Table A9 源稿、Appendix_en_v2_JOH.md、原始数据与阶段 2 结果、数字对账、门 A 至门 C 记录、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-05 保持未完成。下一步写阶段 6 投稿就绪检查记录（Aims & Scope 逐条对应、退稿风险自查 10 项与 R-05 读者群补问、在投锁与台账复核、Elsevier Editorial Manager 材料分栏与命名、门禁汇总与 AI 披露条款直读），补同步新增 Annals 附录与投稿包记录到公开仓库并匿名回读，随后按 Editorial Manager 投稿流程提交。
"""

r = rec.read_text(encoding="utf-8")
if "## 十九、第③步 U5 投稿材料第一项 Annals v2.1 投稿包组装与核验" in r:
    print("record already has section, skip")
else:
    rec.write_text(r.rstrip() + "\n" + sec.lstrip("\n"), encoding="utf-8", newline="\n")
    print("record appended")

body = (
    "第③步 U5 投稿材料第一项 Annals of Epidemiology v2.1 投稿包组装与核验完成：按 2026-12-30 新版手册强制重读令，完整重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md。"
    "按 R-05 第③步完成 Annals of Epidemiology 改投版 v2.1 投稿包组装与核验：建 阶段3-B-职业死亡测量审计/投稿包_Annals_v2.1 共 13 件加 UPLOAD_MANIFEST.json（3,915 字节、SHA-256 8d07ef7e…，合计 14,782,632 字节），"
    "含单 Word 提交稿 Manuscript_en_v2.1_Annals.docx（2,878,241 字节、SHA-256 b78420cb…、22 页，以 Gate A proof 为底稿只重写 docProps/core.xml 标题与主题，其余压缩包条目逐字节一致）、"
    "Title Page（1 页 461 词，Chengxuan Wang 第一作者与 Weihua Yang 通讯作者，ORCID 与学校邮箱，字数 2,997 与摘要 194 与 198 字，27 条文献含 5 条 Annals 本刊自引，CRediT 与 AI 声明与基金与利益冲突与伦理与数据可得性与 STROBE）、"
    "Cover Letter（1 页 525 词，含 Aims & Scope 两句原文、公开与二手数据政策 (i) 与 (ii)、关键数据复杂性与处理、JOEM-26-12945 退稿披露，不写资助与作者声明与推荐审稿人）、Highlights 4 条（78 与 68 与 67 与 70 字符）、"
    "Table1 至 Table3 独立可编辑 Word 表（137 个非空单元格与 v2.1 稿逐格一致）、Figure1 至 Figure3 原样复制的 1200 dpi TIFF（8728×3935 与 8586×6671 与 9196×6652 px）、"
    "Supplementary Appendix（8 页 11 表 A1 至 A8，新源稿 Supplementary_Appendix_Annals_v2.1_2026-12-30.md 32,428 字节 297 行 SHA-256 0a22d236…，只改页首旧刊与 3 处 analysable 与 Table A4 内部路径一句）、"
    "Supplementary Table A9（1 页 16×5 表）与 STROBE checklist DOCX（4 页 7×3 与 35×5 两表，Reported 31 与 N/A 3，31/31 = 100.0%）。"
    "构建脚本 build_annals_v2_1_submission_package.py，verify_submission_package_annals_v2_1.py 256 项断言 0 失败 PASS，verify_package_record_annals_v2_1.py 64 项断言 0 失败 PASS，"
    "gate_text 15 件均 FAIL 0 / WARN 0，writing-gate 14 件 PASS 与 STROBE DOCX PASS_WITH_WARN（AI 率 60.8 low，无阻断项），writing_check 5 个新 md 通过，Word 导出后 9 件关键页 110 dpi 逐页目检 PASS，"
    "写 投稿包_Annals_v2.1组装与核验记录_2026-12-30.md（9,555 字节、56 行、SHA-256 6e458816…，writing_check 通过、gate_text FAIL 0 / WARN 0、writing-gate PASS AI 率 52.9 low），"
    "同步更新 论证链自检.md（34,209 字节、SHA-256 7aef1f55…）与 AI使用记录.md（15,736 字节、SHA-256 12bd344a…），verify_new_rule_files_r05_20261230.py 84 项断言 0 失败 PASS。"
    "未改 Manuscript_en_v2.1_Annals.md（SHA-256 c5cfb555… 未变）、Manuscript_en_v2_Annals.md（4cec157d… 未变）、Gate A proof、STROBE v2.1 源稿、Table A9 源稿、Appendix_en_v2_JOH.md、原始数据与阶段 2 结果、数字对账、门 A 至门 C 记录、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-05 保持未完成。"
    "下一步写阶段 6 投稿就绪检查记录，补同步新增 Annals 附录与投稿包记录到公开仓库并匿名回读，随后按 Elsevier Editorial Manager 投稿流程提交。"
)
summary = f"**{ts} {body}**"

t = tp.read_text(encoding="utf-8")
if "第③步 U5 投稿材料第一项 Annals of Epidemiology v2.1 投稿包组装与核验完成" in t:
    print("task pool already has entry, skip")
else:
    assert t.rstrip().endswith("**")
    tp.write_text(t.rstrip() + " " + summary + "\n", encoding="utf-8", newline="\n")
    print("task pool appended")

line = f"- {ts} ｜ 新版手册已读（2026-12-30）｜ 退稿处理车道 R-05 推进：完整重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md。{body}\n"
p = prog.read_text(encoding="utf-8")
if "第③步 U5 投稿材料第一项 Annals of Epidemiology v2.1 投稿包组装与核验完成" in p:
    print("progress already has entry, skip")
else:
    if not p.endswith("\n"):
        p += "\n"
    prog.write_text(p + line, encoding="utf-8", newline="\n")
    print("progress appended")

print("record", r_sz, r_sha)
