# 修订记录 · Manuscript_en_v2.1_Annals.md（R-05，Annals of Epidemiology）

> 日期：2026-12-30 ｜ 退稿处理车道 R-05（JOEM-26-12945 退稿改投 Annals of Epidemiology）
> 输入：`Manuscript_en_v2_Annals.md`（37,264 字节，213 行，SHA-256 `4cec157d14aace8431df5e17bca8b437bcd8c67b19a18f64ffbc0db3cfe352c1`，未改）
> 输出：`Manuscript_en_v2.1_Annals.md`（37,777 字节，213 行，SHA-256 `c5cfb55529fe33124ceab2e940f791ad3e81242197997846bf9661ed6249a3f8`）
> 依据：`对抗自审_en_v2_Annals.md`（四家不同厂商门 B v2 首轮，P0 清零，5 条文本 P1 全部采信，P2 采信项并入，1 条投稿包流程 P1 归 U5）。
> 脚本：`_src/round020_noms/retreat_r05/build_en_v2_1_annals.py`（24 处替换，逐处断言命中次数）与 `verify_en_v2_1_annals.py`（164 项断言 0 失败 PASS，结果 `verify_en_v2_1_annals_result.json`）。

## 一、P1 采信项落实

| 编号 | 裁决 | v2.1 修改位置与内容 |
|---|---|---|
| P1-1 | 三家同点，采信 | L67 叶层限制补写分母：`196 of 736 discordant occupation pairs (26.63%; 23.56–29.94) and 151 of 568 industry pairs (26.58%; 23.12–30.37)`，736 与 568 与阶段 2 robustness `R3_leaf_only` 的 `n_pairs` 一致，196/736 = 26.63%，151/568 = 26.58%，数值未改 |
| P1-2 | 采信 | L11 摘要 Conclusions 补 `for matched causes`（L97 Conclusions 原已有该限定，保留），L87 补 `In this scale comparison,`，L89 把原 `less than one percentage point` 改为分列两层 `0.93 and 1.05 percentage points in the occupation and industry layers`（27.56 − 26.63 = 0.93，27.63 − 26.58 = 1.05） |
| P1-3 | 采信 | Methods L41 补 cause-cluster bootstrap 方法句：`A cause-cluster bootstrap (10,000 resamples of 37 causes, seed 20261227) gave descriptive 95% intervals for the discordance percentage.` 与 `compute_cluster_bootstrap_noms.py` 的 37 个死因聚类重抽样 10,000 次一致 |
| P1-4 | 采信 | L67 定义敏感性句后补引 `Supplementary Table A3`，现正文引用 A1 至 A9 全覆盖 |
| P1-6 | 部分采信 | L71 改 `These p values describe a partly algebraic identity rather than hypothesis-test p values.` |
| P1-5 | 归 U5 | 仓库同步 v2、Cover Letter、Title Page 与独立图件属投稿包流程项，排在门 C 之后完成 |

## 二、P2 采信项落实

- P2-1：L89 高信息子集补三死因限定 `(causes 020, 021 and 040)`。
- P2-2：L19 PMR 定义改写为 `A crude PMR is the proportion ... multiplied by 100; NOMS publishes an age-adjusted PMR [3].`，区分粗 PMR 公式与 NOMS 发布的年龄调整 PMR。
- P2-3：L41 删除未报告的 `Kendall τ-b`。
- P2-4：L63 改写为 `Table 3 lists six illustrative pairs and Figure 2 six illustrative cause layers.`，与图 2 第六幅 occupation assault (002) 的实际面板一致，图件与门 A 不重绘。
- P2-5：L21 改 `Recent studies often report one metric only:`。
- P2-6：L85 改 `a rate almost twice the All Occupations rate`。
- P2-7：全部英式拼写改美式，`analysable` 6 处与 `Analysable` 1 处改 `analyzable` 与 `Analyzable`，`summarised` 改 `summarized`，`summarises` 改 `summarizes`，`colour` 改 `color`。L71 与 Figure 3 图注的 p 值统一为三位有效数字科学计数：`p=5.00×10−6`、`p=1.58×10−4`、`p=4.50×10−4`、`p=3.44×10−3`（仅改格式，数值与阶段 2 结果一致）。
- P2-9：L93 Limitations 补适用边界句 `Findings apply to the 2023 NOMS public tables and 37 analyzable causes and may not generalize to other periods, systems or occupational groups.`，为 STROBE 第 21 项一般性转 Reported 做准备。
- P2-11：L89 规范口吻改描述性措辞 `A PMR ranking should not be read as a list of highest-risk occupations or industries, and age-adjusted rates alone do not describe the burden of a cause.`。
- P2-12：L175 Table 1 表注 Wilson 区间措辞改 `Wilson 95% CIs are descriptive binomial intervals across available pairs and are not cluster-adjusted`。
- P2-13：L75 改 `Across the 12 matched single causes (excluding drug overdose),`，明确 2.52 至 7.57 倍不含药物过量 1.42 倍描述性对照。
- P2-10 为门禁记录措辞项，不改稿。P2-14 与 P1-2 同点并入。P2-8 字数余量项按同一约定复算，见第三节。

## 三、字数与结构复核

- 正文 2,926 词增至 2,997 词，不超过 Annals Original Article 3,000 词上限，余量 3 词。分节 Introduction 401→406、Methods 866→881、Results 996→1,013、Discussion 591→625、Conclusions 72→72 词。
- 摘要 191 词不含标题与 195 词含标题，增至 194 词不含标题与 198 词含标题，不超过 200 词上限。四标题 Purpose、Methods、Results、Conclusions 未变。
- 关键词 7，27 条 Vancouver 方括号文献按首现顺序 1 至 27 全部被引，含 5 条 Annals of Epidemiology 本刊自引（6、12、13、14、24）与 1 条 NCHS 2023 外部源（27），5 条 JOEM 自引仍清零。
- 3 表 3 图共 6 件未变，Table 1 至 Table 3 标题与数值单元格未变，Figure 1 至 Figure 3 图注数值未变，Supplementary Table A1 至 A9 全部被引。
- 全文 213 行未增删，只做行内替换，行号锚点与 v2 一致。

## 四、校验与文本门禁

- `build_en_v2_1_annals.py`：24 处替换逐处断言命中次数通过，旧拼写与旧表述 0 残留，v2 稿 SHA-256 `4cec157d…` 核对一致。
- `verify_en_v2_1_annals.py`：164 项断言 0 失败 PASS，结果 `verify_en_v2_1_annals_result.json`。
- `writing_check`：通过，字数 32,006，破折号 0，分号 0，省略号 0，AI 腔词无，日志 `logs/writing_check_en_v2.1.txt`。
- `gate_text`：结论可交付（FAIL 0 / WARN 0），日志 `logs/gate_text_en_v2.1.txt`。
- `writing-gate`：判定 PASS（AI 率 39.0 low，防御性命中 1 非阻断，AI 腔命中 0），日志 `logs/writing_gate_en_v2.1.txt`。
- 未改 `Manuscript_en_v2_Annals.md`（SHA-256 `4cec157d…` 未变）、Table A9、v1 JOEM 稿、原始数据与阶段 2 结果、数字对账报告、STROBE v2 清单、门 A v2 校样、图件源数据、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-05 保持未完成。

## 五、下一步

按新版手册继续 R-05 第③步 U4 门禁全链：数字对账 v2.1，STROBE v2.1（争取第 21 项转 Reported），门 A v2.1 逐页校样与逐页目检，随后门 B v2.1 复评（至少 2 家含至少 1 家 v2 首轮未参与的新厂商）确认 P0 保持清零，再门 C、writing-gate、paper_quality_gate、公开仓库同步匿名回读、投稿包与阶段 6 投稿就绪检查记录。
