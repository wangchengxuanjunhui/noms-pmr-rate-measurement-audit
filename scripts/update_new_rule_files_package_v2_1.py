# -*- coding: utf-8 -*-
"""Update the two new-rule files (论证链自检.md, AI使用记录.md) for the Annals v2.1 package step."""
import hashlib
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
D = ROOT / "阶段3-B-职业死亡测量审计"
R05 = ROOT / "_src" / "round020_noms" / "retreat_r05"
ac_path = D / "论证链自检.md"
ar_path = D / "AI使用记录.md"

ac = ac_path.read_text(encoding="utf-8")
old_status = "公开仓库 v2.1 同步与匿名回读 PASS，投稿包与阶段 6 投稿就绪检查待办）。"
new_status = "公开仓库 v2.1 同步与匿名回读 PASS，Annals v2.1 投稿包 13 件加 UPLOAD_MANIFEST 组装与 256 项核验 PASS，阶段 6 投稿就绪检查待办）。"
assert old_status in ac, "status anchor missing"
if new_status not in ac:
    ac = ac.replace(old_status, new_status)

new_line = ("- 阶段 6 投稿准备进展（2026-12-30，Annals v2.1 投稿包组装与核验）：按 2026-12-30 新版手册强制重读令重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md 后，"
            "完成 Annals of Epidemiology v2.1 投稿包 阶段3-B-职业死亡测量审计/投稿包_Annals_v2.1/ 共 13 件加 UPLOAD_MANIFEST.json（3,915 字节，SHA-256 8d07ef7e…，合计 14,782,632 字节）："
            "单 Word 提交稿 Manuscript_en_v2.1_Annals.docx（2,878,241 字节，SHA-256 b78420cb…，仅替换 Gate A proof 的 docProps/core.xml 标题与主题元数据，正文段落与表格与 3 幅内嵌图与 proof 逐项一致，22 页，连续行号 2 至 451），"
            "Title Page（1 页 461 词，作者 Chengxuan Wang 第一作者与 Weihua Yang 通讯作者，ORCID 与学校邮箱，字数 2,997 与摘要 194 与 198 字，5 条 Annals 本刊自引，CRediT、AI 声明、基金、利益冲突、伦理、数据可得性、STROBE 与附录清单），"
            "Cover Letter（1 页 523 词，含 Aims & Scope 两句原文、Annals 公开与二手数据政策 (i) 数据集适用性与 (ii) 关键数据复杂性与处理、JOEM-26-12945 退稿披露，不写资助与作者声明与推荐审稿人），"
            "Highlights 4 条（每条不超过 85 字符），Table 1 至 Table 3 可编辑 Word 表 137 个非空单元格与 v2.1 稿逐格一致，Figure 1 至 Figure 3 为 1200 dpi TIFF 源文件原样复制（8728×3935 与 8586×6671 与 9196×6652 px），"
            "Supplementary Appendix（8 页 11 表，覆盖 Table A1 至 A8）与 Supplementary Table A9（1 页 16×5 表）与 STROBE checklist v2.1 DOCX（4 页 7×3 与 35×5 两表，Reported 31 与 N/A 3，适用子项 31/31 = 100.0%）。"
            "新建 阶段3-B-职业死亡测量审计/Supplementary_Appendix_Annals_v2.1_2026-12-30.md（32,428 字节、297 行、SHA-256 0a22d236…），以旧 Appendix_en_v2_JOH.md（SHA-256 f63fd829… 未改）为源，只替换三处：页首稿件与目标刊与日期（改为 Manuscript_en_v2.1_Annals.md、Annals of Epidemiology (Original article)、30 December 2026），analysable 3 处改 analyzable，Table A4 表注中内部路径一句改为指向公开分析仓库，其余逐字一致。"
            "verify_submission_package_annals_v2_1.py 256 项断言 0 失败 PASS（结果 verify_submission_package_annals_v2_1_result.json），build_annals_v2_1_submission_package.py 一次构建，元数据 submission_package_annals_v2_1_build_meta.json。"
            "gate_text 对 14 件 md 与 docx 全部 FAIL 0 / WARN 0，writing-gate 13 件 PASS 且 STROBE DOCX 为 PASS_WITH_WARN（AI 率 60.8 low，无阻断项），writing_check 4 件新 md 全部通过（破折号 0 分号 0 AI 腔无），Word 导出 PDF 后有 9 件渲染关键页 read_image 逐页目检 PASS（Title Page 1 页、Cover Letter 1 页、Highlights 1 页、Table 1 与 2 与 3、Appendix 前 2 页、Table A9、STROBE 首页）。"
            "未改 Manuscript_en_v2.1_Annals.md（SHA-256 c5cfb555… 未变）、Manuscript_en_v2_Annals.md（4cec157d… 未变）、Gate A proof（338178a1… 未变）、STROBE v2.1 源稿、Table A9 源稿、Appendix_en_v2_JOH.md、原始数据与阶段 2 结果、数字对账、门 A 至门 C 记录、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-05 保持未完成。下一步阶段 6 投稿就绪检查记录（含 Aims & Scope 逐条对应、退稿返修意见库第四节 10 项退稿风险自查、在投锁与台账复核、投稿系统与材料分栏），并把新增 Annals Appendix 与投稿包记录补同步公开仓库后匿名回读，随后按 Elsevier Editorial Manager 投稿流程提交。")
if new_line not in ac:
    ac = ac.rstrip("\n") + "\n" + new_line + "\n"
ac_path.write_text(ac, encoding="utf-8", newline="\n")

ar = ar_path.read_text(encoding="utf-8")
row = ("| 投稿包组装与核验（v2.1） | Python 3.14 与 python-docx 与 Word COM（win32com）与 Pillow，脚本 build_annals_v2_1_submission_package.py 与 verify_submission_package_annals_v2_1.py，复用旧 JOEM v1 排版辅助函数 | "
       "由冻结 v2.1 稿、Title Page、Cover Letter、Highlights、Supplementary Appendix（A1 至 A8）与 Table A9 与 STROBE v2.1 生成投稿包 13 件加 UPLOAD_MANIFEST.json（3915 字节，合计 14,782,632 字节），主稿提交 DOCX 仅替换 docProps/core.xml 标题与主题元数据，正文段落与表格与 3 幅内嵌图与 Gate A proof 逐项一致 | "
       "verify 256 项断言 0 失败 PASS（结果 verify_submission_package_annals_v2_1_result.json），gate_text 14 件 FAIL 0 / WARN 0，writing-gate 13 件 PASS 与 STROBE DOCX 为 PASS_WITH_WARN（AI 率 60.8 low，无阻断项），writing_check 4 件新 md 通过，Word 导出页数与关键页 110 dpi 目检 PASS，v2.1 稿与 Gate A proof 与 v2 稿哈希未变，记录 投稿包_Annals_v2.1组装与核验记录_2026-12-30.md | "
       "否，投稿包与核验记录 |")
anchor = "\n## 披露声明"
assert anchor in ar
if row not in ar:
    ar = ar.replace(anchor, "\n" + row + anchor, 1)
old_tail = "公开仓库 v2.1 同步与匿名回读已完成（主提交 ae6b2911…，匿名归档逐字节一致），下一步投稿包与阶段 6 投稿就绪检查记录。"
new_tail = "公开仓库 v2.1 同步与匿名回读已完成（主提交 ae6b2911…，匿名归档逐字节一致）。Annals v2.1 投稿包 13 件加 UPLOAD_MANIFEST.json 已组装并核验 PASS（verify 256 项断言 0 失败，gate_text 与 writing-gate 无阻断项，记录 投稿包_Annals_v2.1组装与核验记录_2026-12-30.md），下一步阶段 6 投稿就绪检查记录与公开仓库补同步新增 Annals Appendix。"
assert old_tail in ar, "AI record tail anchor missing"
ar = ar.replace(old_tail, new_tail)
ar_path.write_text(ar, encoding="utf-8", newline="\n")

for p in (ac_path, ar_path):
    b = p.read_bytes()
    t = b.decode("utf-8")
    assert "；" not in t and "——" not in t
    print(p.name, len(b), len(t.splitlines()), hashlib.sha256(b).hexdigest())
