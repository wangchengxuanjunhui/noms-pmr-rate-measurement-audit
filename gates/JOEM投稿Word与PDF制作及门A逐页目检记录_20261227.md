# JOEM 投稿 Word 与 PDF 制作及门 A 逐页目检记录

> 日期：2026-12-27 ｜ 对象：阶段3-B-职业死亡测量审计（B-22 移交稿，美国 NOMS 2023 职业死亡 PMR 与年龄调整死亡率分歧测量审计，JOEM v1）｜ 目标期刊：Journal of Occupational and Environmental Medicine（Original Article）｜ 状态：Word 与 PDF 已生成并通过文本与结构核验，门 A 28 页逐页目检完成，未投稿

## 一、冻结源稿与哈希不变性

转换源稿沿用 17:48 冻结版本，构建前后逐文件哈希一致，未改动任何文字、数字、标点或表格单元格：

- Manuscript_en_v1_JOEM.md，38,265 字节，SHA-256 8649d3aef9f58cf2af5d396636b4ab5c074311b2604c6245307f1b0d8713a6db
- Title_Page_JOEM.md，3,372 字节，SHA-256 0b225cddf0ab023949c59618a9eb3d67f1b127c7b56f49bfc2e4c75f148867c8
- Clinical_Relevance_JOEM.md，357 字节，SHA-256 c62008aca38b3684b57c2fd8192bbf5f8d00765038a5a8fc81db783628bb79b1
- Table1_JOEM.md，1,723 字节，SHA-256 84003f8a5687b195b563ad1524e1c07319626b410e51da259f396d0035662df4
- Table2_JOEM.md，1,179 字节，SHA-256 f8192f634b30dafa8f8891d3d16349b15ef01dcfb018892c71b217befdf4e550
- Table3_JOEM.md，1,626 字节，SHA-256 22d6945493e7b197c68735dccf1e9acc333cc71dfcb2b1f1171ec070c9e6be73
- Appendix_en_v1_JOEM.md，32,481 字节，SHA-256 56bf7fba1e347da6761c854abd2366cb2d34ca8b0c752884e5f2ac2af014d205
- STROBE_checklist_en_v1_JOEM.md，16,013 字节，SHA-256 aae071e485eca5e1ca2b66b0089f1f94302792afeccc7a76c34231b25ee91c57

## 二、输出文件与逐件核验

构建脚本位于 `论文流水线/_src/round020_noms/a_lane_stage6_20261227/joem_submission_v1/build_joem_submission_v1.py`，经 Word COM 导出 PDF。每件输出如下：

- 主稿（盲化）：JOEM_Submission_Manuscript_v1.docx（51,382 字节，SHA-256 e3b2d41e21026cb62b952fab8f0d2a7170e9fbe91bb3b5ebc7a4275893d2f0cd）与 JOEM_Submission_Manuscript_v1.pdf（12 页，173,177 字节，SHA-256 8b4727ad812d8b5016a7fab31a9d179814e6a2db602e9ac2063dd28c1a10ae31），A4 纵向，正文 12 磅 Times New Roman，页脚页码
- Title Page：JOEM_Title_Page_v1.docx（37,964 字节，SHA-256 13d47240a34e9c1fe5f9156dd007d9a3362d25bf0f184a08ab2012361c12b7ea）与 JOEM_Title_Page_v1.pdf（1 页，102,368 字节，SHA-256 f21e6fe6937675a20e9dc51c55bb21b0cd5c65b57af5ab7296cee22342d6f494），A4 纵向，含作者、单位、Running Head、声明
- Clinical Relevance：JOEM_Clinical_Relevance_v1.docx（36,392 字节，SHA-256 caa4b24d12834962e1627d7af520ec1f21763ed6f922c4d76f7662d09ff22e18）与 JOEM_Clinical_Relevance_v1.pdf（1 页，60,748 字节，SHA-256 daf2566029365907704d982de9eefe25cb08243413bde904ba0847addcd0a425），A4 纵向，43 词
- Table 1：JOEM_Table1_v1.docx（37,844 字节，SHA-256 95aaa218e4baf598eefc54afd671e61f29718dd3b97b0433162739c97636eaa4）与 JOEM_Table1_v1.pdf（1 页，100,681 字节，SHA-256 da543a9c22d2c593be92e3dca4182e822777f03ea7d56e60a6542a61d63bb10a），独立 Word 表格文件，20 行 3 列
- Table 2：JOEM_Table2_v1.docx（37,268 字节，SHA-256 6763c5c1c20e348fab5c74c1f1bdb53d3e61ba9aae695de9bf145cd0513940c2）与 JOEM_Table2_v1.pdf（1 页，87,638 字节，SHA-256 2141c65b522e311c5fff5af6a161e9d1246ab0e841d9e2c8ce65e80881fbc053），独立 Word 表格文件，7 行 3 列
- Table 3：JOEM_Table3_v1.docx（37,828 字节，SHA-256 5d195418af401ce9978d5cae4d7a8e3e2715d6ead97b1540817e486a26e8e570）与 JOEM_Table3_v1.pdf（1 页，98,281 字节，SHA-256 cff4d0d373e5e658cd9a571b9a166a0301a7605098fed6777db6e7ed8afbfc3e），独立 Word 表格文件，横向，7 行 8 列
- Appendix（SDC 2）：JOEM_Appendix_SDC2_v1.docx（64,963 字节，SHA-256 c28b2d973a57981bc821afa18773b21e897d2554aadc36c49d4cf078fcbc593a）与 JOEM_Appendix_SDC2_v1.pdf（8 页，491,274 字节，SHA-256 4fcd6600da2c3eeab31d0a273179f334c5ea3a5395aecbf8cce9c8c90c0567fe），A4 横向，8 页，11 张表，Table A1 至 A8
- STROBE checklist（SDC 1）：JOEM_STROBE_SDC1_v1.docx（44,986 字节，SHA-256 aa9f5af238f28daee09d04e9ed37586c1e84311d24c61c647bd0efbbb7875f0e）与 JOEM_STROBE_SDC1_v1.pdf（3 页，231,819 字节，SHA-256 dbe5266a0d7e10350097103ca48123f6da894df06fa77881263b51f82cb870ce），A4 纵向，3 页，34 条子项与汇总表

主稿结构与版式要点：

- 单文件含 Abstract、Keywords、Learning Outcomes、Introduction、Methods、Results、Discussion、Conclusions、Limitations、References 与 Figure Legends，顺序符合 JOEM Original Article 组件清单。
- 结构化摘要四标题 Objective、Methods、Results、Conclusions，共 133 词，不超过 135 词上限。
- 关键词 6 个，与投稿系统 metadata 计划一致。Learning Outcomes 为 3 条单句 bullet。
- References 单独起页，26 条连续编号，整节双倍行距，24 条 DOI 为蓝色下划线超链接，第 1 与第 2 条为 NIOSH 网页来源，按原文列出网址。
- 主稿不含内嵌表格，Table 1 至 Table 3 各自为独立 Word 表格文件，Table 3 为横向页面。
- 主稿已盲化，不含作者姓名、单位、邮箱、ORCID 或基金信息，作者信息仅在 Title Page。
- Title Page 单页，含 Running Head 38 字符，不超过 50 字符上限，含最高学位、ORCID、通讯工作地址、工作邮箱、基金、利益冲突、作者贡献、参考文献核对声明、数据可得性、EQUATOR、AI 使用、伦理、字数与图表件数。
- 页脚均为 Page X of Y 页码域。

## 三、文本对账与结构核验

构建脚本在导出 PDF 后逐项核对，全部通过：

- 行级文本对账：主稿 95 行源文全部在 PDF 文本层命中，缺失 0。Title Page 23 行全部命中，缺失 0。Clinical Relevance 2 行全部命中，缺失 0。Appendix 正文 23 行全部命中，缺失 0。STROBE 正文 9 行全部命中，缺失 0。
- 表格逐格对账：Table 1 共 60 格、Table 2 共 21 格、Table 3 共 56 格、Appendix 11 表共 1,955 格、STROBE 2 表共 190 格，全部在 PDF 文本层命中，缺失 0。
- 表格维度与源文件一致：Table 1 为 20 行 3 列，Table 2 为 7 行 3 列，Table 3 为 7 行 8 列，Appendix 11 表依次为 43×8、38×14、12×8、13×6、5×8、23×10、12×3、11×7、3×3、31×9、39×6，STROBE 为 35×5 与 5×3。
- 残留检查：全部 docx 的段落与表格文本中无 `**`、`## `、反引号或 markdown 链接语法残留。
- 结构检查 14 项全部通过：摘要不超 135 词、关键词 5 至 7 个、Learning Outcomes 2 至 3 条、参考文献 1 至 26 连续、主稿 0 内嵌表、主稿盲化、24 条 DOI 超链接、无 markdown 残留、Title Page 必填字段齐全、Clinical Relevance 43 词不超 50 词、三张表维度一致、Appendix 11 表、STROBE 2 表、8 个源稿哈希未变。

## 四、门 A 逐页目检

以 `render_pages.py` 按 110 dpi 将 8 份 PDF 渲染为 28 张页面 PNG，存放于 `阶段3-B-职业死亡测量审计/joem_submission_pages_v1/`，逐页用 read_image 目检。页面分布为主稿 12 页、Title Page 1 页、Clinical Relevance 1 页、Table 1 至 Table 3 各 1 页、Appendix 8 页、STROBE 3 页。

首轮目检发现 5 处版面问题：

- 主稿第 13 页只有最后一条 Supplemental Digital Content 行，形成孤页。
- Title Page 排成 2 页，第 2 页仅有 Ethical considerations、Word count 与 Display items 三项。
- Appendix 第 3 页底部仅出现 Table A4 标题与表头行，表体全部落在第 4 页。
- STROBE 第 2 页底部仅出现 Summary 标题与表头行，汇总数据与 Revision note 落在第 3 页。
- Appendix Table A6.3 的 Layer 列宽 1.3 cm 不足，表头 Occupation 折行为 Occupatio 与 n。

对应修改如下，改动只涉及排版参数、分页位置与列宽，不改任何文字与数字：

- 主稿正文段后距由 6 磅调为 5 磅，正文行距 1.25 调为 1.22，三级标题段前距 8 磅调为 7 磅，段后距 3 磅调为 2 磅，图注段后距调为 6 磅，主稿从 13 页压到 12 页，孤页消除。
- Title Page 字号 11 磅调为 10.5 磅，段后距 6 磅调为 4 磅，行距 1.2 调为 1.12，页边距 2.2 cm 调为 2.0 cm，压到 1 页。
- Appendix Table A4 标题段落设置段前分页，表头与表体同页。
- STROBE Summary 标题段落设置段前分页，标题、汇总表与 Revision note 同页。
- Appendix Table A6.3 列宽改为 2.0 cm、13.0 cm、11.6 cm，Occupation 单行显示。

修改后重新导出并重新渲染，12 张主稿页面、Title Page、Clinical Relevance、Appendix 第 3 与第 4 与第 6 页、STROBE 第 2 与第 3 页共 19 张变更页再次逐页目检，其余未变更页面沿用首轮目检结果。最终 28 页均无文字溢出页边、无表格吞正文、无跨页错位、无乱码、无 markdown 残留、无空白孤页，页脚页码连续。

## 五、门 A 留下的源文问题与下一步

Appendix Table A4 的 Note 中含内部工作路径文字，即阶段2-B-职业死亡测量审计目录下的 results_stage2.json 与 verify_stage2_result.json，属于 JOH 稿沿用下来的过程性表述，在国际期刊补充材料中不宜出现。源稿在本步骤保持冻结，未作文字修改，拟在下一步建立 Appendix v1.1 清理该句并同步核对 STROBE 行锚点，再重建 SDC 2 并重跑本记录的全部核验。

下一步：清理 Appendix 内部路径，随后按 JOEM Information for Authors 重做三家不同厂商的门 B 对抗审稿与复评 P0 清零、门 C 机械检查与数字对账，制作 JOEM 版 Cover Letter 与投稿包，复核最新在投锁与投稿台账后经 Editorial Manager 以订阅路线提交。

本步骤未改 Manuscript_en_v1_JOEM.md、Title_Page_JOEM.md、Clinical_Relevance_JOEM.md、Table1_JOEM.md 至 Table3_JOEM.md、Appendix_en_v1_JOEM.md、STROBE_checklist_en_v1_JOEM.md、figures、JOH 版稿件与门禁记录、公开仓库、投稿台账与在投锁，未投稿，未上锁，未推飞书。

