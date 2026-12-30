# 门 A 逐页目检记录 · Annals of Epidemiology 改投版 v2.1 校样

- 日期：2026-12-30（Asia/Shanghai）
- 检查对象：`GateA_proof_Manuscript_en_v2.1_Annals.pdf`（22 页，586,952 字节，SHA-256 88f02bbce40d416ff5d8d0eaff03be3387f12314485b9f35298e4d494d498174）与同源 `GateA_proof_Manuscript_en_v2.1_Annals.docx`（2,878,148 字节，SHA-256 338178a19fec7bc60fea36eec2e78cd7bb44405b31159f0ae9a0d51532c2067e）。
- 源稿：`Manuscript_en_v2.1_Annals.md`（213 行，37,777 字节，SHA-256 c5cfb55529fe33124ceab2e940f791ad3e81242197997846bf9661ed6249a3f8），构建前后未变。
- 构建脚本：`_src/round020_noms/retreat_r05/build_gate_a_proof_en_v2_1_Annals.py`（25,050 字节），元数据 `gate_a_proof_en_v2_1_Annals_meta.json`，渲染与校核脚本 `render_gate_a_pages_annals_v2_1.py` 与 `verify_gate_a_proof_en_v2_1_Annals.py`。
- 方法：A4，2.54 cm 边距，Times New Roman 12 pt，正文与参考文献与图注双倍行距，三线表单倍行距，连续行号 2 至 451，页脚 Page X of 22，按源稿顺序排入 3 表与 3 幅英文图（figures_joem_1200 的 Figure1.png 至 Figure3.png，嵌入字节与源 PNG 一致）。以渲染脚本按 110 dpi 渲染 p001 至 p022 共 22 张 PNG，拼 11 张两页版图，全部用 `read_image` 逐页看完。
- 版式复核：`verify_gate_a_proof_en_v2_1_Annals.py` 27 项断言 0 失败 PASS，结果 `verify_gate_a_proof_en_v2_1_Annals_result.json`。行号 2 至 451 连续无跳号共 450 个，页脚每页恰 1 次，3 张表 137 个非空单元格与 Markdown 逐格一致（Table 1 为 3 列 20 行，Table 2 为 3 列 7 行，Table 3 为 8 列 7 行，均为 8 pt），3 幅图位于第 19 至 21 页且各页恰 1 幅，22 页内容锚点命中，v2.1 关键内容全部在位，模板与旧刊标记 0 命中，旧拼写 analysable 与 Kendall 与 summarised 与 colour 清零，PDF 文本中文 0 字符，DOCX 核心作者为空且无修订批注，源稿 SHA-256 未变。
- 版式结果：v2.1 共 22 页，与 v2 页数相同。正文第 1 至 11 页，Declarations 第 12 至 13 页，References 第 13 至 16 页，Tables 第 17 至 18 页，Figure legends 与三幅图第 19 至 21 页，Supplementary material 第 22 页。Table 1 与 Table 2 及各自表注同在第 17 页，Table 3 与表注在第 18 页，表注未跨页，图注与图同页。
- 新规核对：按 2026-12-30 新版手册，阶段 3 目录 `论证链自检.md` 与 `AI使用记录.md` 已同步门 A v2.1 状态，两件将与阶段 6 的检查材料一并归档。

## 逐页记录

| 页 | 内容 | 目检 |
|---:|---|---|
| 1 | 题名四行、Abstract 的 Purpose 与 Methods 与 Results 与 Conclusions、Keywords，行号 2 至 25，页脚 Page 1 of 22 | 通过，题名居中完整，摘要四标签加粗，方括号引用无越界，关键词两行排布正常 |
| 2 | Introduction 三段起首，行号 26 至 50 | 通过，标题层级正确，方括号引用 1 至 24 显示正常，段间距一致 |
| 3 | Introduction 末段、Methods 与 Study design and data source 与 Data applicability and key complexities，行号 51 74，页脚 Page 3 of 22 | 通过，三级标题加粗，37 were analyzable 与 42 cause categories 措辞完整，无断词异常 |
| 4 | Data applicability 续、Metrics and definitions、Statistical measurement 起首，行号 75 至 99 | 通过，定义 A 至 F 与 Rule A 描述性规则句完整，缩进与行距一致 |
| 5 | Statistical measurement 续、External benchmark，行号 100 至 122 | 通过，cause-cluster bootstrap 句完整，NCHS 匹配与 21 个顶层死因合计说明清晰 |
| 6 | Robustness and verification、Results、Data coverage and paired groups、Agreement and disagreement between the two metrics，行号 123 至 146 | 通过，检验清单与 802 与 619 配对数字完整，表 1 引用在位 |
| 7 | Results 续、Rank agreement and illustrative reversals、Definition sensitivity and robustness，行号 147 至 171 | 通过，Spearman 中位 0.255 与 0.193 与括号区间完整，196 of 736 数值完整 |
| 8 | 叶层分母续、All-cause mortality composition and age adjustment、External benchmark against national rates，行号 172 至 196 | 通过，196 of 736 与 151 of 568 与 26.63% 与 26.58% 完整，四个 p 值科学计数显示正常 |
| 9 | External benchmark 续、Data closure, label matching and availability gaps、Discussion 首段，行号 197 至 220 | 通过，2.52 至 7.57 与 6.64 与 2,368,072 与 91,383,454 闭合数字完整，无溢出 |
| 10 | Discussion 续至含义段，行号 221 至 245 | 通过，The pattern fits 与 In this scale comparison 段完整，括号引用正常 |
| 11 | Discussion 续、0.93 and 1.05 句、Users of NOMS 段、Limitations、Conclusions 起首，行号 246 至 269 | 通过，局限集中一段，适用边界句 may not generalize 完整，Conclusions 独立小节 |
| 12 | Conclusions 末段、Abbreviations、Declarations 五项（Ethics approval、Data availability、Funding、Competing interests、CRediT），行号 270 至 293 | 通过，公开仓库链接单行完整，CRediT 两人贡献末行完整 |
| 13 | Declaration of generative AI、Acknowledgements、References 第 1 至 4 条，行号 294 至 316 | 通过，AI 声明段完整，悬挂缩进对齐，DOI 无截断 |
| 14 | References 第 5 至 13 条，行号 317 至 340 | 通过，Ann Epidemiol 本刊自引第 6 条与第 12 条与第 13 条在位，长题名换行正常 |
| 15 | References 第 14 至 21 条，行号 341 至 364 | 通过，Ann Epidemiol 本刊自引第 14 条在位，MMWR 与 Lancet 条目 DOI 完整 |
| 16 | References 第 22 至 27 条，行号 365 至 384，页脚 Page 16 of 22 | 通过，NCHS 来源第 27 条与 doi:10.15620/cdc/252471 完整，页末留白属 Tables 另起页的正常分页 |
| 17 | Tables 标题、Table 1（3 列 20 行）与表注、Table 2（3 列 7 行）与表注，行号 385 至 400 | 通过，两张三线表完整同页，Table 1 的 20 行数值对齐无重叠，表题表注与表体同页 |
| 18 | Table 3（8 列 7 行）与表注，行号 401 至 408 | 通过，8 列 8 pt 完整无裁切，Group 与 Classification 换行正常，表注同页 |
| 19 | Figure legends 标题、Figure 1 英文双面板嵌入图与图注，行号 409 至 418 | 通过，图件完整无裁切，图注紧随图下同页，坐标轴与注释清晰 |
| 20 | Figure 2 英文六面板嵌入图与图注，行号 419 至 428 | 通过，六面板与图例完整，对数轴与抑制点说明清晰，图注同页 |
| 21 | Figure 3 英文四面板嵌入图与图注，行号 429 至 440 | 通过，四面板与图注同页，公式符号与 p 值科学计数显示正常 |
| 22 | Supplementary material 与 Table A1 至 A9 及 STROBE 清单说明，行号 441 至 451，页脚 Page 22 of 22 | 通过，补充材料清单完整同页，无截断 |

## 二、结论

22 页逐页读完，无文字溢出页边，无表格吞正文，无表注与图注分离，无跨页断表，无乱码空白页，无 Markdown 或旧刊残留，页脚页码连续。结论 PASS。

本步骤未改 `Manuscript_en_v2.1_Annals.md`（SHA-256 c5cfb555… 未变）、`Manuscript_en_v2_Annals.md`（SHA-256 4cec157d… 未变）、Table A9、v1 JOEM 稿、Appendix、原始数据与阶段 2 结果、数字对账、STROBE v2 与 v2.1、图件源文件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-05 保持未完成。下一步门 B v2.1 复评（至少 2 家含至少 1 家 v2 首轮未参与新厂商）确认 P0 保持清零，随后门 C、writing-gate、paper_quality_gate、公开仓库同步匿名回读、投稿包与阶段 6 投稿就绪检查记录。
