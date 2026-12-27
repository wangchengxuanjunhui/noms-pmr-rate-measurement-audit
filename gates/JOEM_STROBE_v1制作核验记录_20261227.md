# JOEM 版 STROBE 清单 v1 制作与核验记录

> 日期：2026-12-27 ｜ 对象：阶段3-B-职业死亡测量审计（B-22，美国 NOMS 2023 职业死亡 PMR 与年龄调整死亡率分歧测量审计，改投 Journal of Occupational and Environmental Medicine） ｜ 状态：JOEM 版 STROBE 清单（SDC 1）已制作并通过 42 项核验，未做 Word 与 PDF 排版，未重做门 A 与门 B 与门 C，未投稿

## 一、来源与冻结状态

- 锚点一 `Manuscript_en_v1_JOEM.md`（38,265 字节，162 行，SHA-256 `8649d3aef9f58cf2af5d396636b4ab5c074311b2604c6245307f1b0d8713a6db`），制作前后哈希一致，未改动。
- 锚点二 `Appendix_en_v1_JOEM.md`（32,481 字节，297 行，SHA-256 `56bf7fba1e347da6761c854abd2366cb2d34ca8b0c752884e5f2ac2af014d205`），SDC 2，含 Table A1 至 A8，未改动。
- 锚点三 `Title_Page_JOEM.md`（3,372 字节，45 行，SHA-256 `0b225cddf0ab023949c59618a9eb3d67f1b127c7b56f49bfc2e4c75f148867c8`），JOEM 单独标题页，未改动。
- 分件 `Title_Page_JOEM.md`、`Clinical_Relevance_JOEM.md`、`Table1_JOEM.md` 至 `Table3_JOEM.md`、`Manuscript_en_v2_JOH.md`、`Appendix_en_v2_JOH.md`、`STROBE_checklist_en_v2_JOH.md`、`Cover_Letter_JOH.md`、figures、JOH 版 Gate A 校样与门禁记录、公开仓库、投稿台账与在投锁均未改动。

## 二、输出文件（阶段3-B-职业死亡测量审计/）

| 文件 | 字节 | 行数 | SHA-256 |
|---|---:|---:|---|
| STROBE_checklist_en_v1_JOEM.md | 16,013 | 58 | aae071e485eca5e1ca2b66b0089f1f94302792afeccc7a76c34231b25ee91c57 |

- 核验脚本 `verify_strobe_joem_v1.py`（8,736 字节，SHA-256 9982300e60dce1e886aa621730901f8b20ed96046345d37ece78200a4aba1f2e）、结果 `verify_strobe_joem_v1.json`（4,162 字节，SHA-256 fc1c77c1030959e73359b9b51f545c21a65aed213170968d3de680ef2f8b3dc1）与门禁日志（`writing_check_strobe_v1.txt`、`gate_text_strobe_v1.txt`、`writing_gate_strobe_v1.txt`）存 `论文流水线/_src/round020_noms/a_lane_stage6_20261227/joem_strobe_v1/`。
- 清单以 JOH v2 清单为蓝本改写为 JOEM Original Article 的 SDC 1，共 34 个 STROBE 子条、一个状态汇总表与一段修订说明。

## 三、清单内容要点

1. 子条顺序完整：1a、1b、2 至 5、6a、6b、7 至 11、12a 至 12e、13a 至 13c、14a 至 14c、15、16a 至 16c、17 至 22，共 34 条，与官方子条顺序一致。
2. 状态分布：Reported 33 条，N/A 仅 6b 一条（无匹配的暴露与非暴露设计），Partial 0 条，Pending 0 条。适用子条覆盖率 33/33 = 100%，全部子条 33/34 = 97.1%，高于 95% 阈值。
3. 14c 按 v2.1 口径列 Reported，依据为 L37 横断面 2023 年数据、无个体随访，2020 至 2022 年覆盖与跨年序列仅为描述性背景。16c 列 Reported 并注明不适用，依据为 L31 与 L119 明确说明不估计因果效应与个体风险、L47 仅按已发表口径报告 PMR 与率。
4. 行锚点按 JOEM v1 全文重读：主稿 162 行、附录 297 行、Title Page 45 行。全部 L 行锚点均在范围内，33 条关键词锚点在各行区间内命中（1b 命中 27.56，2 命中 healthy worker，3 命中 four descriptive questions，5 命中 27 December 2026，6a 与 16b 命中 42 cause categories，8 命中 Definition B，12a 命中 Python 3.14，12e 命中 27.68，14c 命中 cross-section，15 命中 27.93，17 命中 prespecified seven robustness checks，18 命中 33 of 66，19 命中 Suppression，21 命中 harmonising 等）。
5. 第 22 条同时锚定主稿 L37（公开聚合数据，无需伦理审批与知情同意）与 Title Page L21 至 L41（基金 NONE DECLARED 与 No funding or other support was received、利益冲突 NONE DECLARED、数据可得性与公开仓库链接、EQUATOR 的 STROBE 声明、作者贡献与文献核对声明、AI 使用披露）。
6. 附录与 SDC 对应：附录 Table A1 至 A8 全部存在，主稿 L37 含 see Checklist, SDC 1 call-out，文末 List of Supplemental Digital Content 列出 SDC 1 与 SDC 2。
7. 体量口径与正文一致：正文 4,079 词，结构化摘要 133 词（Objective、Methods、Results、Conclusions），关键词 6 个，Learning Outcomes 3 条 bullet，3 个主表，3 条图注，26 条参考文献。

## 四、核验与门禁结果

- `verify_strobe_joem_v1.py` 运行 42 项断言，42 通过，0 失败，结果存 `verify_strobe_joem_v1.json`。覆盖文件哈希、主稿与附录与标题页行数、34 行条目顺序与状态分布、33 Reported 与 1 条 N/A、33/33 与 33/34 汇总口径、全部行锚点范围、33 项关键词锚点、Table A1 至 A8 存在、第 22 条标题页声明、摘要 133 词与四标题、关键词 6 个、Learning Outcomes 3 条、26 条文献连续编号且 STROBE 为文献 25 与 Wilson 为文献 26、JOEM 本刊自引 5 条为文献 11 与 21 至 24、无 JOH 文献残留。
- 清单文本门禁：writing_check 通过（字数 13,507，引号 0 对，破折号 0，分号 0，省略号 0，AI 腔无），gate_text FAIL 0 / WARN 0（15,882 字），writing-gate PASS（AI 率 58.9 low，无阻断项无警告项，3 处 limitation 提示为 STROBE 标准条目措辞）。
- 选刊状态复核（17:54）：在投锁 66 条，updated 2026-12-27T17:10:16，JOEM 与 NOMS 本稿均 0 命中（唯一含 Occupational and Environmental Medicine 的锁为 B-26 THOR 稿，两条 JOEM 台账历史行为他稿记录）。`投稿台账.md` 1,233 行，本稿 0 条。未新建锁，未改台账。

## 五、未改与未做

- 未改 `Manuscript_en_v1_JOEM.md`、`Appendix_en_v1_JOEM.md`、`Title_Page_JOEM.md`、`Clinical_Relevance_JOEM.md`、`Table1_JOEM.md` 至 `Table3_JOEM.md`、`Manuscript_en_v2_JOH.md`、`Appendix_en_v2_JOH.md`、`STROBE_checklist_en_v2_JOH.md`、`Cover_Letter_JOH.md`、figures、JOH 与 JOEM 既有门禁记录、公开仓库、投稿台账与在投锁。
- 未做 JOEM 版 Word 与 PDF 投稿件排版，未做门 A 逐页目检，未重做门 B 三家不同厂商独立对抗审稿与复评 P0 清零，未做门 C，未制作 JOEM 版 Cover Letter 与投稿包，未同步公开仓库，未投稿，未上锁，未推飞书。

## 六、下一步

- 按 JOEM v1 把主稿、Title Page、Clinical Relevance、Table 1 至 3、Appendix（SDC 2）与 STROBE 清单（SDC 1）排成 JOEM 投稿 Word 与 PDF 件，完成门 A 逐页目检，再按三家不同厂商重做门 B 对抗审稿并复评 P0 清零，过门 C、数字对账与 paper_quality_gate 后，制作 JOEM 版 Cover Letter 与投稿包，复核最新在投锁与投稿台账，经 Editorial Manager 以订阅路线提交。
