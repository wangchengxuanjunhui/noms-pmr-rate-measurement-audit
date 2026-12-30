# 门 A 逐页目检记录 · Annals of Epidemiology 改投版 v2 校样

- 日期：2026-12-30（Asia/Shanghai）
- 检查对象：`GateA_proof_Manuscript_en_v2_Annals.pdf`（22 页，585,928 字节，SHA-256 6fa6f6681a418759ddecbf5c7145cee83a18f2767beeb9b7bacc9f31ab31daf6）与同源 `GateA_proof_Manuscript_en_v2_Annals.docx`（2,878,055 字节，SHA-256 8a6774856344b6afb3b7ebb574eb3a9da7d7c0b432137fac74d42c91582f1a8d）。
- 源稿：`Manuscript_en_v2_Annals.md`（213 行，37,264 字节，SHA-256 4cec157d14aace8431df5e17bca8b437bcd8c67b19a18f64ffbc0db3cfe352c1），构建前后未变。
- 构建脚本：`_src/round020_noms/retreat_r05/build_gate_a_proof_en_v2_Annals.py`（24,637 字节），元数据 `gate_a_proof_en_v2_Annals_meta.json`，渲染与校核脚本 `render_gate_a_pages_annals_v2.py` 与 `verify_gate_a_proof_en_v2_Annals.py`。
- 方法：A4，2.54 cm 边距，Times New Roman 12 pt，正文与参考文献与图注双倍行距，三线表单倍行距，连续行号 2 至 447，页脚 Page X of 22，按源稿顺序排入 3 表与 3 幅英文图（figures_joem_1200 的 Figure1.png 至 Figure3.png，嵌入字节与源 PNG 一致）。以渲染脚本按 110 dpi 渲染 p001 至 p022 共 22 张 PNG，拼 11 张两页版图，全部用 `read_image` 逐页看完。
- 版式复核：`verify_gate_a_proof_en_v2_Annals.py` 27 项断言 0 失败 PASS，结果 `verify_gate_a_proof_en_v2_Annals_result.json`。行号 2 至 447 连续无跳号共 446 个，页脚每页恰 1 次，3 张表 137 个非空单元格与 Markdown 逐格一致（Table 1 为 3 列 20 行，Table 2 为 3 列 7 行，Table 3 为 8 列 7 行，均为 8 pt），3 幅图位于第 19 至 21 页且各页恰 1 幅，22 页内容锚点命中，v2 关键内容全部在位，模板与旧刊标记 0 命中，PDF 文本中文 0 字符，DOCX 核心作者为空且无修订批注，源稿 SHA-256 未变。
- 首轮修正：首建 21 页版中 Table 1 表注最后两行与 Supplementary material 清单分别跨页断开。第二轮只调整排版参数，在 Tables、Figure legends 与 Supplementary material 三个一级标题前设分页，表注设段中不拆，未改任何文字、数字、表格单元格或图件。重建后共 22 页，Table 1 与 Table 2 同在第 17 页且表注同页，Table 3 与表注在第 18 页，3 幅图与图注各占第 19 至 21 页，补充材料清单在第 22 页。
- 新规核对：按 2026-12-30 新版手册，阶段 3 目录 `论证链自检.md` 与 `AI使用记录.md` 已同步门 A v2 状态，两件将与阶段 6 的检查材料一并归档。

## 逐页记录

| 页 | 内容 | 目检 |
|---:|---|---|
| 1 | 题名四行、Abstract 的 Purpose 与 Methods 与 Results 与 Conclusions、Keywords，行号 2 至 25，页脚 Page 1 of 22 | 通过，题名居中完整，摘要四标签加粗，方括号引用无越界，关键词两行排布正常 |
| 2 | Introduction 三段起首，行号 26 至 50 | 通过，标题层级正确，方括号引用 1 至 24 显示正常，段间距一致 |
| 3 | Introduction 末段、Methods 与 Study design and data source 与 Data applicability and key complexities，行号 51 至 74 | 通过，三级标题加粗，括号与百分比正常 |
| 4 | Data applicability 续、Metrics and definitions、Statistical measurement 起首，行号 75 至 99 | 通过，定义 A 至 F 与 Wilson 区间表述完整，无断词异常 |
| 5 | Statistical measurement 续、External benchmark、Robustness and verification，行号 100 至 124 | 通过，NCHS 与 ICD-10 与 290 份响应措辞完整，负号与斜线正常 |
| 6 | Results 与 Data coverage and paired groups 与 Agreement and disagreement between the two metrics，行号 125 至 148 | 通过，Table 1 至 Table 2 引用在位，箭头与区间数字完整 |
| 7 | Rank agreement and illustrative reversals、Definition sensitivity and robustness，行号 149 至 173 | 通过，Spearman 中位 0.255 与 0.193 与括号区间完整，定义 B 至 F 结果清晰 |
| 8 | All-cause mortality composition and age adjustment、External benchmark against national rates，行号 174 至 198 | 通过，4,628.8 与 750.5 与 6.17 与 2.52 至 7.57 数字完整，Spearman −0.30 与 −0.16 显示正常 |
| 9 | Data closure, label matching and availability gaps、Discussion 首段，行号 199 至 223 | 通过，2,368,072 与 2,116,628 与 91,383,454 与 30,238 闭合数字完整，无溢出 |
| 10 | Discussion 续至含义段，行号 224 至 248 | 通过，竞争性解释段与局限前段完整，括号引用正常 |
| 11 | Limitations、Conclusions、Abbreviations 起首，行号 249 至 272 | 通过，局限集中一段，Conclusions 独立小节，缩略语换行正常 |
| 12 | Abbreviations 续、Declarations 六项（Ethics approval、Data availability、Funding、Competing interests、CRediT、Declaration of generative AI），行号 273 至 295 | 通过，六个声明标题加粗，公开仓库链接单行完整，AI 声明段落完整 |
| 13 | Acknowledgements、References 第 1 至 6 条，行号 296 至 319 | 通过，悬挂缩进对齐，Ann Epidemiol 本刊自引第 6 条在位，DOI 无截断 |
| 14 | References 第 7 至 16 条，行号 320 至 344 | 通过，Ann Epidemiol 本刊自引第 12 与 13 条与第 14 条在位，长题名换行正常 |
| 15 | References 第 17 至 24 条前半，行号 345 至 369 | 通过，文献编号连续，MMWR 与 Lancet 条目 DOI 完整 |
| 16 | References 第 24 条后半至第 27 条，行号 370 至 380 | 通过，NCHS 来源第 27 条与 doi:10.15620/cdc/252471 完整，页末留白属 Tables 另起页的正常分页 |
| 17 | Tables 标题、Table 1（3 列 20 行）与表注、Table 2（3 列 7 行）与表注，行号 381 至 396 | 通过，两张三线表完整同页，Table 1 的 20 行数值对齐无重叠，表题表注与表体同页 |
| 18 | Table 3（8 列 7 行）与表注，行号 397 至 404 | 通过，8 列 8 pt 完整无裁切，Group 与 Classification 换行正常，表注同页 |
| 19 | Figure legends 标题、Figure 1 英文双面板嵌入图与图注，行号 405 至 414 | 通过，图件完整无裁切，图注紧随图下同页，坐标轴与注释清晰 |
| 20 | Figure 2 英文六面板嵌入图与图注，行号 415 至 424 | 通过，六面板与图例完整，对数轴与抑制点说明清晰，图注同页 |
| 21 | Figure 3 英文四面板嵌入图与图注，行号 425 至 436 | 通过，四面板与图注同页，公式符号与 p 值显示正常 |
| 22 | Supplementary material 与 Table A1 至 A9 及 STROBE 清单说明，行号 437 至 447，页脚 Page 22 of 22 | 通过，补充材料清单完整同页，无截断 |

## 二、结论

22 页逐页读完，无文字溢出页边、无表格吞正文、无表注与图注分离、无跨页断表、无乱码空白页、无 Markdown 或旧刊残留，页脚页码连续。结论 PASS。

本步骤未改 `Manuscript_en_v2_Annals.md`（SHA-256 4cec157d… 未变）、Table A9、v1 JOEM 稿、Appendix、原始数据与阶段 2 结果、数字对账、STROBE v2、图件源文件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-05 保持未完成。下一步门 B v2 至少 3 家不同厂商独立对抗并复评 P0 清零，随后门 C、writing-gate、paper_quality_gate、公开仓库同步匿名回读、投稿包与阶段 6 投稿就绪检查记录。
