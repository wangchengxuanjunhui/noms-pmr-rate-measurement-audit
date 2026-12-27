# -*- coding: utf-8 -*-
"""Generate the Gate A + build record markdown for the JOEM v1 Word/PDF set from build metadata."""
import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

WS = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
STAGE = WS / "论文流水线" / "阶段3-B-职业死亡测量审计"
SRC = WS / "论文流水线" / "_src" / "round020_noms" / "a_lane_stage6_20261227" / "joem_submission_v1"
meta = json.loads((SRC / "build_joem_submission_v1_meta.json").read_text(encoding="utf-8"))
o = meta["outputs"]
s = meta["sources"]

rows = [
    ("主稿（盲化）", "JOEM_Submission_Manuscript_v1", "main", "A4 纵向，正文 12 磅 Times New Roman，页脚页码"),
    ("Title Page", "JOEM_Title_Page_v1", "title_page", "A4 纵向，含作者、单位、Running Head、声明"),
    ("Clinical Relevance", "JOEM_Clinical_Relevance_v1", "clinical", "A4 纵向，43 词"),
    ("Table 1", "JOEM_Table1_v1", "table1", "独立 Word 表格文件，20 行 3 列"),
    ("Table 2", "JOEM_Table2_v1", "table2", "独立 Word 表格文件，7 行 3 列"),
    ("Table 3", "JOEM_Table3_v1", "table3", "独立 Word 表格文件，横向，7 行 8 列"),
    ("Appendix（SDC 2）", "JOEM_Appendix_SDC2_v1", "appendix", "A4 横向，8 页，11 张表，Table A1 至 A8"),
    ("STROBE checklist（SDC 1）", "JOEM_STROBE_SDC1_v1", "strobe", "A4 纵向，3 页，34 条子项与汇总表"),
]

lines = []
A = lines.append

A("# JOEM 投稿 Word 与 PDF 制作及门 A 逐页目检记录")
A("")
A("> 日期：2026-12-27 ｜ 对象：阶段3-B-职业死亡测量审计（B-22 移交稿，美国 NOMS 2023 职业死亡 PMR 与年龄调整死亡率分歧测量审计，JOEM v1）｜ 目标期刊：Journal of Occupational and Environmental Medicine（Original Article）｜ 状态：Word 与 PDF 已生成并通过文本与结构核验，门 A 28 页逐页目检完成，未投稿")
A("")
A("## 一、冻结源稿与哈希不变性")
A("")
A("转换源稿沿用 17:48 冻结版本，构建前后逐文件哈希一致，未改动任何文字、数字、标点或表格单元格：")
A("")
src_desc = [
    ("manuscript", "Manuscript_en_v1_JOEM.md"),
    ("title_page", "Title_Page_JOEM.md"),
    ("clinical", "Clinical_Relevance_JOEM.md"),
    ("table1", "Table1_JOEM.md"),
    ("table2", "Table2_JOEM.md"),
    ("table3", "Table3_JOEM.md"),
    ("appendix", "Appendix_en_v1_JOEM.md"),
    ("strobe", "STROBE_checklist_en_v1_JOEM.md"),
]
for k, name in src_desc:
    A(f"- {name}，{s[k]['bytes']:,} 字节，SHA-256 {s[k]['sha256']}")
A("")
A("## 二、输出文件与逐件核验")
A("")
A("构建脚本位于 `论文流水线/_src/round020_noms/a_lane_stage6_20261227/joem_submission_v1/build_joem_submission_v1.py`，经 Word COM 导出 PDF。每件输出如下：")
A("")
for label, stem, key, desc in rows:
    v = o[key]
    A(f"- {label}：{stem}.docx（{v['docx_bytes']:,} 字节，SHA-256 {v['docx_sha256']}）与 {stem}.pdf（{v['pdf_pages']} 页，{v['pdf_bytes']:,} 字节，SHA-256 {v['pdf_sha256']}），{desc}")
A("")
A("主稿结构与版式要点：")
A("")
A("- 单文件含 Abstract、Keywords、Learning Outcomes、Introduction、Methods、Results、Discussion、Conclusions、Limitations、References 与 Figure Legends，顺序符合 JOEM Original Article 组件清单。")
A("- 结构化摘要四标题 Objective、Methods、Results、Conclusions，共 133 词，不超过 135 词上限。")
A("- 关键词 6 个，与投稿系统 metadata 计划一致。Learning Outcomes 为 3 条单句 bullet。")
A("- References 单独起页，26 条连续编号，整节双倍行距，24 条 DOI 为蓝色下划线超链接，第 1 与第 2 条为 NIOSH 网页来源，按原文列出网址。")
A("- 主稿不含内嵌表格，Table 1 至 Table 3 各自为独立 Word 表格文件，Table 3 为横向页面。")
A("- 主稿已盲化，不含作者姓名、单位、邮箱、ORCID 或基金信息，作者信息仅在 Title Page。")
A("- Title Page 单页，含 Running Head 38 字符，不超过 50 字符上限，含最高学位、ORCID、通讯工作地址、工作邮箱、基金、利益冲突、作者贡献、参考文献核对声明、数据可得性、EQUATOR、AI 使用、伦理、字数与图表件数。")
A("- 页脚均为 Page X of Y 页码域。")
A("")
A("## 三、文本对账与结构核验")
A("")
A("构建脚本在导出 PDF 后逐项核对，全部通过：")
A("")
A("- 行级文本对账：主稿 95 行源文全部在 PDF 文本层命中，缺失 0。Title Page 23 行全部命中，缺失 0。Clinical Relevance 2 行全部命中，缺失 0。Appendix 正文 23 行全部命中，缺失 0。STROBE 正文 9 行全部命中，缺失 0。")
A("- 表格逐格对账：Table 1 共 60 格、Table 2 共 21 格、Table 3 共 56 格、Appendix 11 表共 1,955 格、STROBE 2 表共 190 格，全部在 PDF 文本层命中，缺失 0。")
A("- 表格维度与源文件一致：Table 1 为 20 行 3 列，Table 2 为 7 行 3 列，Table 3 为 7 行 8 列，Appendix 11 表依次为 43×8、38×14、12×8、13×6、5×8、23×10、12×3、11×7、3×3、31×9、39×6，STROBE 为 35×5 与 5×3。")
A("- 残留检查：全部 docx 的段落与表格文本中无 `**`、`## `、反引号或 markdown 链接语法残留。")
A("- 结构检查 14 项全部通过：摘要不超 135 词、关键词 5 至 7 个、Learning Outcomes 2 至 3 条、参考文献 1 至 26 连续、主稿 0 内嵌表、主稿盲化、24 条 DOI 超链接、无 markdown 残留、Title Page 必填字段齐全、Clinical Relevance 43 词不超 50 词、三张表维度一致、Appendix 11 表、STROBE 2 表、8 个源稿哈希未变。")
A("")
A("## 四、门 A 逐页目检")
A("")
A("以 `render_pages.py` 按 110 dpi 将 8 份 PDF 渲染为 28 张页面 PNG，存放于 `阶段3-B-职业死亡测量审计/joem_submission_pages_v1/`，逐页用 read_image 目检。页面分布为主稿 12 页、Title Page 1 页、Clinical Relevance 1 页、Table 1 至 Table 3 各 1 页、Appendix 8 页、STROBE 3 页。")
A("")
A("首轮目检发现 5 处版面问题：")
A("")
A("- 主稿第 13 页只有最后一条 Supplemental Digital Content 行，形成孤页。")
A("- Title Page 排成 2 页，第 2 页仅有 Ethical considerations、Word count 与 Display items 三项。")
A("- Appendix 第 3 页底部仅出现 Table A4 标题与表头行，表体全部落在第 4 页。")
A("- STROBE 第 2 页底部仅出现 Summary 标题与表头行，汇总数据与 Revision note 落在第 3 页。")
A("- Appendix Table A6.3 的 Layer 列宽 1.3 cm 不足，表头 Occupation 折行为 Occupatio 与 n。")
A("")
A("对应修改如下，改动只涉及排版参数、分页位置与列宽，不改任何文字与数字：")
A("")
A("- 主稿正文段后距由 6 磅调为 5 磅，正文行距 1.25 调为 1.22，三级标题段前距 8 磅调为 7 磅，段后距 3 磅调为 2 磅，图注段后距调为 6 磅，主稿从 13 页压到 12 页，孤页消除。")
A("- Title Page 字号 11 磅调为 10.5 磅，段后距 6 磅调为 4 磅，行距 1.2 调为 1.12，页边距 2.2 cm 调为 2.0 cm，压到 1 页。")
A("- Appendix Table A4 标题段落设置段前分页，表头与表体同页。")
A("- STROBE Summary 标题段落设置段前分页，标题、汇总表与 Revision note 同页。")
A("- Appendix Table A6.3 列宽改为 2.0 cm、13.0 cm、11.6 cm，Occupation 单行显示。")
A("")
A("修改后重新导出并重新渲染，12 张主稿页面、Title Page、Clinical Relevance、Appendix 第 3 与第 4 与第 6 页、STROBE 第 2 与第 3 页共 19 张变更页再次逐页目检，其余未变更页面沿用首轮目检结果。最终 28 页均无文字溢出页边、无表格吞正文、无跨页错位、无乱码、无 markdown 残留、无空白孤页，页脚页码连续。")
A("")
A("## 五、门 A 留下的源文问题与下一步")
A("")
A("Appendix Table A4 的 Note 中含内部工作路径文字，即阶段2-B-职业死亡测量审计目录下的 results_stage2.json 与 verify_stage2_result.json，属于 JOH 稿沿用下来的过程性表述，在国际期刊补充材料中不宜出现。源稿在本步骤保持冻结，未作文字修改，拟在下一步建立 Appendix v1.1 清理该句并同步核对 STROBE 行锚点，再重建 SDC 2 并重跑本记录的全部核验。")
A("")
A("下一步：清理 Appendix 内部路径，随后按 JOEM Information for Authors 重做三家不同厂商的门 B 对抗审稿与复评 P0 清零、门 C 机械检查与数字对账，制作 JOEM 版 Cover Letter 与投稿包，复核最新在投锁与投稿台账后经 Editorial Manager 以订阅路线提交。")
A("")
A("本步骤未改 Manuscript_en_v1_JOEM.md、Title_Page_JOEM.md、Clinical_Relevance_JOEM.md、Table1_JOEM.md 至 Table3_JOEM.md、Appendix_en_v1_JOEM.md、STROBE_checklist_en_v1_JOEM.md、figures、JOH 版稿件与门禁记录、公开仓库、投稿台账与在投锁，未投稿，未上锁，未推飞书。")
A("")

out = STAGE / "JOEM投稿Word与PDF制作及门A逐页目检记录_20261227.md"
out.write_text("\n".join(lines) + "\n", encoding="utf-8")
print(out, out.stat().st_size)
