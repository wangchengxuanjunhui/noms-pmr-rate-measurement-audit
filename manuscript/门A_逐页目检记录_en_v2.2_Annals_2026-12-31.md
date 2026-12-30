# 门 A 逐页目检记录 · Annals of Epidemiology 改投版 v2.2 校样

- 日期：2026-12-31（Asia/Shanghai）
- 检查对象：`GateA_proof_Manuscript_en_v2.2_Annals.pdf`（22 页，586,789 字节，SHA-256 bd3ce8306a6152a33c47b43dcd2c31550d9a38bd5d39eda7fc5c86be97e02e17）与同源 `GateA_proof_Manuscript_en_v2.2_Annals.docx`（2,878,133 字节，SHA-256 b034cd2efbb36716664c0bc151e65010b97132f1ed03db844a2081b05f81d38c）。
- 源稿：`Manuscript_en_v2.2_Annals.md`（213 行，37,720 字节，SHA-256 d1754a63ff693455dfca6cf0477d3b0df7d3e83a764936212220eb498342411a），构建前后未变。
- 构建脚本：`_src/round020_noms/retreat_r05/build_gate_a_proof_en_v2_2_Annals.py`（25,544 字节，由 v2.1 构建脚本经 `make_gate_a_v2_2.py` 派生并更新单一作者措辞核验项），元数据 `gate_a_proof_en_v2_2_Annals_meta.json`，渲染与校核脚本 `render_gate_a_pages_annals_v2_2.py` 与 `verify_gate_a_proof_en_v2_2_Annals.py`。
- 方法：A4，2.54 cm 边距，Times New Roman 12 pt，正文与参考文献与图注双倍行距，三线表单倍行距，连续行号 2 至 450 共 449 个，页脚 Page X of 22，按源稿顺序排入 3 表与 3 幅英文图（figures_joem_1200 的 Figure1.png 至 Figure3.png，嵌入字节与源 PNG 一致）。以渲染脚本按 110 dpi 渲染 p001 至 p022 共 22 张 PNG，拼 11 张两页版图，全部用 `read_image` 逐页看完。
- 版式复核：`verify_gate_a_proof_en_v2_2_Annals.py` 28 项断言 0 失败 PASS，结果 `verify_gate_a_proof_en_v2_2_Annals_result.json`。行号 2 至 450 连续无跳号共 449 个，页脚每页恰 1 次，3 张表 137 个非空单元格与 Markdown 逐格一致（Table 1 为 3 列 20 行，Table 2 为 3 列 7 行，Table 3 为 8 列 7 行，均为 8 pt），3 幅图位于第 19 至 21 页且各页恰 1 幅，22 页内容锚点命中，v2.2 单一作者措辞全部在位（Competing interests 的 The author declares、CRediT 仅列 Chengxuan Wang 十项贡献、AI 声明 The author used 与 The author takes full responsibility、Acknowledgements 的 The author thanks），旧复数表述与 Weihua Yang 清零，模板与旧刊标记 0 命中，PDF 文本中文 0 字符，DOCX 核心作者为空且无修订批注，源稿 SHA-256 未变。
- 版式结果：v2.2 共 22 页，页数与 v2.1 一致。正文第 1 至 11 页，Declarations 第 12 至 13 页，References 第 13 至 16 页，Tables 第 17 至 18 页，Figure legends 与三幅图第 19 至 21 页，Supplementary material 第 22 页。Table 1 与 Table 2 及各自表注同在第 17 页，Table 3 与表注在第 18 页，表注未跨页，图注与图同页。CRediT 行不再换行，第 113 行之后行号较 v2.1 前移 1 行，全稿行号由 2 至 451 变为 2 至 450。
- 新规核对：按 2026-12-30 新版手册，阶段 3 目录 `论证链自检.md` 与 `AI使用记录.md` 已同步门 A v2.2 状态，两件将与阶段 6 的检查材料一并归档。

## 逐页记录

| 页 | 内容 | 目检 |
|---:|---|---|
| 1 | 题名四行、Abstract 的 Purpose 与 Methods 与 Results 与 Conclusions、Keywords，行号 2 至 25，页脚 Page 1 of 22 | 通过，题名居中完整，摘要四标签加粗，方括号引用无越界，关键词两行排布正常 |
| 2 | Introduction 三段起首，行号 26 至 50 | 通过，标题层级正确，方括号引用 1 至 24 显示正常，段间距一致 |
| 3 | Introduction 末段、Methods 与 Study design and data source 与 Data applicability and key complexities，行号 51 至 74，页脚 Page 3 of 22 | 通过，三级标题加粗，37 were analyzable 与 42 cause categories 措辞完整，无断词异常 |
| 4 | Data applicability 续、Metrics and definitions、Statistical measurement 起首，行号 75 至 99 | 通过，定义 A 至 F 与 Rule A 描述性规则句完整，缩进与行距一致 |
| 5 | Statistical measurement 续、External benchmark，行号 100 至 122 | 通过，cause-cluster bootstrap 句完整，NCHS 匹配与 21 个顶层死因合计说明清晰 |
| 6 | Robustness and verification、Results、Data coverage and paired groups、Agreement and disagreement between the two metrics，行号 123 至 146 | 通过，检验清单与 802 与 619 配对数字完整，表 1 引用在位 |
| 7 | Results 续、Rank agreement and illustrative reversals、Definition sensitivity and robustness，行号 147 至 171 | 通过，Spearman 中位 0.255 与 0.193 与括号区间完整，196 of 736 数值完整 |
| 8 | 叶层分母续、All-cause mortality composition and age adjustment、External benchmark against national rates，行号 172 至 196 | 通过，196 of 736 与 151 of 568 与 26.63% 与 26.58% 完整，四个 p 值科学计数显示正常 |
| 9 | External benchmark 续、Data closure, label matching and availability gaps、Discussion 首段，行号 197 至 220 | 通过，2.52 至 7.57 与 6.64 与 2,368,072 与 91,383,454 闭合数字完整，无溢出 |
| 10 | Discussion 续至含义段，行号 221 至 245 | 通过，The pattern fits 与 In this scale comparison 段完整，括号引用正常 |
| 11 | Discussion 续、0.93 and 1.05 句、Users of NOMS 段、Limitations、Conclusions 起首，行号 246 至 269 | 通过，局限集中一段，适用边界句 may not generalize 完整，Conclusions 独立小节 |
| 12 | Conclusions 末段、Abbreviations、Declarations 五项（Ethics approval、Data availability、Funding、Competing interests、CRediT），行号 270 至 292 | 通过，公开仓库链接单行完整，Competing interests 单数句完整，CRediT 仅 Chengxuan Wang 十项贡献一行排完，无第二作者 |
| 13 | Declaration of generative AI、Acknowledgements、References 第 1 至 4 条，行号 293 至 315 | 通过，AI 声明 The author used 与 The author takes full responsibility 完整，Acknowledgements 单数句完整，悬挂缩进对齐，DOI 无截断 |
| 14 | References 第 5 至 13 条，行号 316 至 339 | 通过，Ann Epidemiol 本刊自引第 6 条与第 12 条与第 13 条在位，长题名换行正常 |
| 15 | References 第 14 至 21 条，行号 340 至 363 | 通过，Ann Epidemiol 本刊自引第 14 条在位，MMWR 与 Lancet 条目 DOI 完整 |
| 16 | References 第 22 至 27 条，行号 364 至 383，页脚 Page 16 of 22 | 通过，NCHS 来源第 27 条与 doi:10.15620/cdc/252471 完整，页末留白属 Tables 另起页的正常分页 |
| 17 | Tables 标题、Table 1（3 列 20 行）与表注、Table 2（3 列 7 行）与表注，行号 384 至 399 | 通过，两张三线表完整同页，Table 1 的 20 行数值对齐无重叠，表题表注与表体同页 |
| 18 | Table 3（8 列 7 行）与表注，行号 400 至 407 | 通过，8 列 8 pt 完整无裁切，Group 与 Classification 换行正常，表注同页 |
| 19 | Figure legends 标题、Figure 1 英文双面板嵌入图与图注，行号 408 至 417 | 通过，图件完整无裁切，图注紧随图下同页，坐标轴与注释清晰 |
| 20 | Figure 2 英文六面板嵌入图与图注，行号 418 至 427 | 通过，六面板与图例完整，对数轴与抑制点说明清晰，图注同页 |
| 21 | Figure 3 英文四面板嵌入图与图注，行号 428 至 439 | 通过，四面板与图注同页，公式符号与 p 值科学计数显示正常 |
| 22 | Supplementary material 与 Table A1 至 A9 及 STROBE 清单说明，行号 440 至 450，页脚 Page 22 of 22 | 通过，补充材料清单完整同页，无截断 |

## 二、结论

22 页逐页读完，无文字溢出页边，无表格吞正文，无表注与图注分离，无跨页断表，无乱码空白页，无 Markdown 或旧刊残留，页脚页码连续。结论 PASS。

本步骤未改 `Manuscript_en_v2.2_Annals.md`（SHA-256 d1754a63… 未变）、`Manuscript_en_v2.1_Annals.md`（SHA-256 c5cfb555… 未变）、`Manuscript_en_v2_Annals.md`（SHA-256 4cec157d… 未变）、Table A9、v1 JOEM 稿、Appendix、原始数据与阶段 2 结果、数字对账、STROBE v2 与 v2.1 与 v2.2、图件源文件、Gate A v2.1 校样、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未建 v2.2 投稿包，未投稿未上锁，R-05 保持未完成。下一步重建 投稿包_Annals_v2.2 并核验。
