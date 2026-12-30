# 数字对账 · Manuscript_en_v2.1_Annals.md（R-05 第③步 v2.1，2026-12-30）

- 稿件：`阶段3-B-职业死亡测量审计/Manuscript_en_v2.1_Annals.md`（213 行，37,777 字节，SHA-256 `c5cfb55529fe33124ceab2e940f791ad3e81242197997846bf9661ed6249a3f8`），由 `Manuscript_en_v2_Annals.md`（37,264 字节，213 行，SHA-256 `4cec157d14aace8431df5e17bca8b437bcd8c67b19a18f64ffbc0db3cfe352c1`，未改）24 处行内替换生成，落实门 B v2 首轮采信的 5 条文本 P1 与 10 项 P2 小修。
- 对账脚本：`_src/round020_noms/retreat_r05/check_numbers_en_v2_1_Annals.py`（由 `check_numbers_en_v2_Annals.py` 经 `build_check_numbers_v2_1.py` 20 处断言替换生成）。结果 JSON：`_src/round020_noms/retreat_r05/check_numbers_en_v2_1_Annals_result.json`。
- 真源：`阶段2-B-职业死亡测量审计/results_stage2.json`（SHA-256 `0ec87886…`）、`verify_stage2_result.json`（`421f3ff9…`）、冻结面板 `pairs_2023_panel.csv`、`cause_2023_panel.csv`、`all_aggregate_rates_2023.csv`、`denominators_2023_panel.csv`、`year_selected_2020_2023.csv`、`cluster_bootstrap_check.json`（`eac7ad02…`）、`external_benchmark_nchs_2023.json`（`95e3d3bc…`）、NCHS Table 5 HTML（1,127,584 字节，SHA-256 `17e7c38f5ef46bcc01e3a1e388e8e7648b7200d7143b7ff1fdd5024cedb5353d`）、`Supplementary_Table_A9_Annals_v2.md`（2,998 字节，SHA-256 `cfd433a3…`）。未改动数字另以 `Manuscript_en_v1_JOEM.md`（`8649d3ae…`）与 `Appendix_en_v2_JOH.md`（`f63fd829…`）作溯源集。
- 检查项：163 项，PASS 163，FAIL 0，结论 **PASS**。

## 一、检查范围与口径

1. 输入冻结：v2.1 稿（37,777 字节、213 行、SHA-256 c5cfb555…）、v2 稿（37,264 字节、213 行、SHA-256 4cec157d… 未变）、Table A9、阶段 2 结果 JSON、阶段 2 校验 JSON、五件冻结面板、cluster bootstrap JSON、外部基准 JSON、NCHS Table 5 HTML、v1 JOEM 稿与 Appendix_en_v2_JOH.md 的字节数、行数与 SHA-256 全部与冻结值一致。阶段 2 独立复核 2,496 项断言 0 失败，主分析 192 项断言 0 失败。
2. 结构与期刊硬项：Annals of Epidemiology Original article 口径，正文 2,997 词不超过 3,000 词（余量 3 词），结构摘要 194 词不含标签与 198 词含四标题不超过 200 词，3 表 3 图共 6 件不超过 6 件，27 条 Vancouver 方括号文献按首现 1 至 27 且全部被引，含 5 条 Annals 本刊自引，Supplementary Table A1 至 A9 均在正文被引，JOEM 专有段与 5 条 JOEM 自引已清零。
3. v2.1 采信修订：对门 B v2 首轮 5 条文本 P1 与采信 P2 项逐条确认在位，并确认旧拼写、旧 p 值格式、Kendall τ-b 与被替换旧表述清零，叶层分母、差异百分点与三位有效数字科学计数由脚本复算一致。
4. 主结果与敏感性：Table 1 与 Table 2 的每个数值单元格、分类方向、排序相关、bootstrap 区间、前五与前十重合均值与随机期望、定义 B 至 F 计数与 Wilson 区间全部与 `results_stage2.json` 及 `cluster_bootstrap_check.json` 逐项比对。
5. 稳健性与闭合：叶层死因、率 CI 相对宽度小于 50%、死因死亡数不少于 50 的高信息子集、行业 18 组全因参照、聚合率等价性、6 个示例配对（Table 3）、全因构成机制与计数表闭合 12 个数值逐项比对。
6. 外部基准：从 NCHS Table 5 原始 HTML 重新解析 2023 年年龄调整率与粗率（对 18 个源表检查值逐项断言），从 NOMS 冻结聚合率 CSV 重算 21 个顶层死因合计与 12 个匹配死因比值，从计数表闭合值重算粗率，并从 12 个匹配死因的比值与逐死因分歧率重算 Spearman 相关。结果与外部基准 JSON 及 Table A9 逐格比对。
7. 数字溯源：正文全部非年份数字 token 均可回溯到阶段 2 结果、cluster bootstrap JSON、外部基准 JSON、Table A9、Appendix_en_v2_JOH.md、v1 JOEM 稿或由源值复算的差异值（0.93 与 1.05 百分点）与 p 值格式，摘要全部数字均在正文出现。

## 二、分组检查结果

### I. 输入冻结与哈希校验（17 项，PASS 17）

| 编号 | 检查内容 | 结果 |
|---|---|---|
| I1 | Manuscript_en_v2.1_Annals.md frozen: 37,777 bytes, 213 lines, SHA-256 c5cfb555... | PASS |
| I1b | Manuscript_en_v2_Annals.md (v2) frozen unchanged: 37,264 bytes, 213 lines, SHA-256 4cec157d... | PASS |
| I2 | Supplementary_Table_A9_Annals_v2.md SHA-256 cfd433a3... (2,998 bytes) | PASS |
| I3 | results_stage2.json unchanged (SHA-256 0ec87886...) | PASS |
| I4 | verify_stage2_result.json unchanged (SHA-256 421f3ff9...) | PASS |
| I5 | pairs_2023_panel.csv unchanged (SHA-256 388f3707...) | PASS |
| I6 | cause_2023_panel.csv unchanged (SHA-256 955cff53...) | PASS |
| I7 | all_aggregate_rates_2023.csv unchanged (SHA-256 6c30d4c1...) | PASS |
| I8 | denominators_2023_panel.csv unchanged (SHA-256 8765dd2d...) | PASS |
| I9 | year_selected_2020_2023.csv unchanged (SHA-256 2b643106...) | PASS |
| I10 | cluster_bootstrap_check.json unchanged (SHA-256 eac7ad02...) | PASS |
| I11 | external_benchmark_nchs_2023.json unchanged (SHA-256 95e3d3bc...) | PASS |
| I12 | NCHS Table 5 HTML unchanged (SHA-256 17e7c38f...) | PASS |
| I13 | Manuscript_en_v1_JOEM.md frozen unchanged (SHA-256 8649d3ae...) | PASS |
| I14 | Appendix_en_v2_JOH.md unchanged (SHA-256 f63fd829...) | PASS |
| I15 | verify_stage2_result.json status PASS with 0 failed assertions | PASS |
| I16 | results_stage2.json status PASS with 0 failed assertions | PASS |

### S. 结构与期刊格式（Annals 硬项）（33 项，PASS 33）

| 编号 | 检查内容 | 结果 |
|---|---|---|
| S-Abstract | Section present once: ## Abstract | PASS |
| S-Introduction | Section present once: ## Introduction | PASS |
| S-Methods | Section present once: ## Methods | PASS |
| S-Results | Section present once: ## Results | PASS |
| S-Discussion | Section present once: ## Discussion | PASS |
| S-Conclusions | Section present once: ## Conclusions | PASS |
| S-Abbreviations | Section present once: ## Abbreviations | PASS |
| S-Declarations | Section present once: ## Declarations | PASS |
| S-References | Section present once: ## References | PASS |
| S-Tables | Section present once: ## Tables | PASS |
| S-Figure_legends | Section present once: ## Figure legends | PASS |
| S-Supplementary_material | Section present once: ## Supplementary material | PASS |
| S13 | No template placeholders or unfinished markers remain | PASS |
| S14 | JOEM-specific sections removed (Learning Outcomes, Clinical Relevance) | PASS |
| S15 | No JOEM self-citations or JOEM text remain | PASS |
| S16-Purpose | Structured abstract heading present **Purpose:** | PASS |
| S16-Methods | Structured abstract heading present **Methods:** | PASS |
| S16-Results | Structured abstract heading present **Results:** | PASS |
| S16-Conclusions | Structured abstract heading present **Conclusions:** | PASS |
| S17 | Abstract <= 200 words: 194 without labels / 198 with labels | PASS |
| S18 | Main text 2,997 words <= 3,000; Introduction 406, Methods 881, Results 1,013, Discussion 625, Conclusions 72 | PASS |
| S19 | Body word headroom to 3,000 limit is 3 words | PASS |
| S20 | Display items: 3 tables + 3 figures = 6 <= 6 (Annals limit) | PASS |
| S21 | 27 references numbered 1..27 | PASS |
| S22 | All 27 references cited in body | PASS |
| S23 | Citation numbers appear in first-use order 1..27 | PASS |
| S24 | 5 Annals of Epidemiology self-citations (>= 3 required) | PASS |
| S25 | NCHS 2023 external source reference present (Kochanek, NVSR 75(8), doi 10.15620/cdc/252471) | PASS |
| S26 | 5 JOEM self-cites removed (Rayhall, Shi Y, Rosenman, Bovio, Heberger absent) | PASS |
| S27 | Supplementary Tables A1 through A9 all cited in main text | PASS |
| S28 | AI disclosure, CRediT, Ethics, Data availability, Funding, Competing interests present | PASS |
| S29 | Public repository URL present | PASS |
| S30 | No causal overclaim phrase 'caused by' and 'causes' used only for causes of death | PASS |

### V. v2.1 采信修订落实（P1 与 P2）（24 项，PASS 24）

| 编号 | 检查内容 | 结果 |
|---|---|---|
| V1 | v2.1 revision in place: L67 leaf-only denominators 196 of 736 and 151 of 568 | PASS |
| V2 | v2.1 revision in place: L89 layer-specific change 0.93 and 1.05 percentage points | PASS |
| V3 | v2.1 revision in place: L11 abstract Conclusions qualifier for matched causes | PASS |
| V4 | v2.1 revision in place: L87 scale comparison qualifier | PASS |
| V5 | v2.1 revision in place: L41 cause-cluster bootstrap method sentence | PASS |
| V6 | v2.1 revision in place: L63 Table 3 / Figure 2 scope aligned with six-cause Figure 2 | PASS |
| V7 | v2.1 revision in place: L71 p values framed as partly algebraic identity | PASS |
| V8 | v2.1 revision in place: L75 12 matched single causes excluding drug overdose | PASS |
| V9 | v2.1 revision in place: L85 rate relative to All Occupations rate wording | PASS |
| V10 | v2.1 revision in place: L89 descriptive ranking caution | PASS |
| V11 | v2.1 revision in place: L93 limitation generalizability sentence present | PASS |
| V12 | v2.1 revision in place: L175 Table 1 note Wilson intervals descriptive binomial | PASS |
| V13 | v2.1 revision in place: L19 crude PMR distinguished from published age-adjusted PMR | PASS |
| V14 | v2.1 revision in place: L21 recent studies wording | PASS |
| V15 | v2.1 revision in place: L71 high-information subset limited to causes 020, 021 and 040 with half discordant | PASS |
| V16 | v2.1 revision in place: p values unified to three significant-figure scientific notation | PASS |
| V16b | v2.1 revision in place: p value format 1.58×10−4 present | PASS |
| V16c | v2.1 revision in place: p value format 4.50×10−4 present | PASS |
| V16d | v2.1 revision in place: p value format 3.44×10−3 present | PASS |
| V17 | v2.1 old wording cleared: British spellings removed (analysable, summarised, colour) | PASS |
| V18 | v2.1 old wording cleared: Kendall tau-b removed from Methods | PASS |
| V19 | v2.1 old wording cleared: Old p value formats removed | PASS |
| V20 | v2.1 old wording cleared: Old wording removed | PASS |
| V21 | v2.1 counts recomputed: 196/736 = 26.63%, 151/568 = 26.58%, changes 0.93 and 1.05 points | PASS |

### A. 主结果分类与排序（28 项，PASS 28）

| 编号 | 检查内容 | 结果 |
|---|---|---|
| A1 | 290 cached responses, 273 JSON, 17 HTML | PASS |
| A2 | 42 cause categories, 37 analysable, 34 leaf, 3 group-level | PASS |
| A3 | Excluded/empty causes 022, 023, 037, 042 and 045 gap | PASS |
| A4 | 802 occupation pairs and 619 industry pairs | PASS |
| A5 | 22 civilian occupation groups and 18 matched industry groups | PASS |
| A6 | 045 All Occupations rate 46.1 (45.5–46.7), 76,578 deaths | PASS |
| A7 | occ PMR high 224 (27.93%; 24.94–31.13) | PASS |
| A8 | occ rate high 143 (17.83%; 15.34–20.63) | PASS |
| A9 | occ discordant 221 (27.56%; 24.58–30.75) | PASS |
| A10 | ind PMR high 165 (26.66%; 23.32–30.28) | PASS |
| A11 | ind rate high 138 (22.29%; 19.19–25.74) | PASS |
| A12 | ind discordant 171 (27.63%; 24.25–31.28) | PASS |
| A13 | Occ direction both high: 73 (9.10%) | PASS |
| A14 | Occ direction PMR only: 151 (18.83%) | PASS |
| A15 | Occ direction rate only: 70 (8.73%) | PASS |
| A16 | Occ direction neither: 508 (63.34%) | PASS |
| A17 | Ind direction both high: 66 (10.66%) | PASS |
| A18 | Ind direction PMR only: 99 (15.99%) | PASS |
| A19 | Ind direction rate only: 72 (11.63%) | PASS |
| A20 | Ind direction neither: 382 (61.71%) | PASS |
| A21 | Spearman occupation median 0.255, IQR 0.130–0.506, mean 0.298, min −0.255, max 0.929 | PASS |
| A22 | Spearman industry median 0.193, IQR 0.043–0.394, mean 0.200, min −0.605, max 0.708 | PASS |
| A23 | Bootstrap median CIs 0.178–0.383 and 0.101–0.336 | PASS |
| A24 | Rank correlation counts: negative 6/9, <0.5 27/32, >=0.7 5/1 | PASS |
| A25 | Top-five overlap 1.78 / 2.14; top-ten 5.62 / 6.38 | PASS |
| A26 | Cluster bootstrap 95% CI 23.46–32.03 (occ) and 23.62–31.57 (ind); 10,000 resamples seed 20261227 | PASS |
| A27 | Expected overlaps: top-five 1.16 / 1.50; top-ten 4.65 / 6.00 | PASS |
| A28 | Definition B directions: occ PMR-only 159 vs 63; ind 106 vs 56 | PASS |

### B. 定义敏感性（Table 2）（6 项，PASS 6）

| 编号 | 检查内容 | 结果 |
|---|---|---|
| BB | Table 2 definition B occ and ind rows match results_stage2 | PASS |
| BC | Table 2 definition C occ and ind rows match results_stage2 | PASS |
| BD | Table 2 definition D occ and ind rows match results_stage2 | PASS |
| BE | Table 2 definition E occ and ind rows match results_stage2 | PASS |
| BF | Definition F industry 172 (27.79%; 24.40–31.44) | PASS |
| B-narr | Narrative sensitivity values: B 27.68% and 26.17%; C 40.02% and 44.75%; D/E ranges 38.03–42.27% and 42.00–42.33% | PASS |

### C. 稳健性与高信息子集（8 项，PASS 8）

| 编号 | 检查内容 | 结果 |
|---|---|---|
| C-occ | Leaf-only occ: 196 discordant (26.63%; 23.56–29.94) | PASS |
| C-ind | Leaf-only ind: 151 discordant (26.58%; 23.12–30.37) | PASS |
| C-R4-occ | Rate CI width <50%: 51 of 203 (25.12%; 19.66–31.51) | PASS |
| C-R4-ind | Rate CI width <50%: 64 of 231 (27.71%; 22.33–33.81) | PASS |
| C-R4-deaths-occ | Cause-specific deaths >=50: 33 of 66 (50.0%); 020 8/22, 021 14/22, 040 11/22 | PASS |
| C-R4-deaths-ind | Industry deaths >=50 suicide: 5 of 18 (27.78%) | PASS |
| C-R5 | Industry matched-18 all-cause reference: 166,316,253; corr 0.775; sign 88.89%; log diff 0.170 | PASS |
| C-R7 | Aggregate rate equivalence: median 0.3, max 6.1, 36/38 overlap | PASS |

### D. 机制、示例与闭合（15 项，PASS 15）

| 编号 | 检查内容 | 结果 |
|---|---|---|
| D1 | Occ suicide mechanism: rho 0.811, n=22, p=5.00e-6, median abs log diff 0.242, sign 90.91% | PASS |
| D2 | Ind suicide mechanism: rho 0.775, n=18, p=1.58e-4, 0.164, 83.33% | PASS |
| D3 | Occ neoplasm mechanism: rho 0.684, p=4.50e-4, 0.265, 72.73% | PASS |
| D4 | Occ other diseases mechanism: rho 0.596, p=3.44e-3, 0.298, 72.73% | PASS |
| D5 | Crude vs published PMR 020: rho 0.559, median /diff/ 26.45, range −65.9 to +57.3, Computer 212.9 vs 170.0 | PASS |
| D6-1 | Table 3 row 1 (suicide_occupation / Computer and Mathematical) values match results_stage2 | PASS |
| D6-2 | Table 3 row 2 (suicide_occupation / Construction and Extraction) values match results_stage2 | PASS |
| D6-3 | Table 3 row 3 (neoplasm_occupation / Legal) values match results_stage2 | PASS |
| D6-4 | Table 3 row 4 (other_diseases_occupation / Installation, Maintenance, and Repair) values match results_stage2 | PASS |
| D6-5 | Table 3 row 5 (colorectal_industry / Real Estate, Rental, and Leasing) values match results_stage2 | PASS |
| D6-6 | Table 3 row 6 (suicide_industry / Utilities) values match results_stage2 | PASS |
| D7 | Table 3 ranks: Computer PMR rank 2 / rate rank 7; Legal PMR rank 1 / rate rank 22; Installation PMR rank 21 / rate rank 3; Real Estate rate rank 17; Utilities rate rank 2 | PASS |
| D8 | Closure: 2,368,072; 2,116,628; 251,444; 166,316,260; 257,699,707; 166,316,253; 91,383,454 | PASS |
| D9 | Suicide closure: occ 38,689; ind 38,356; PMR 39,335; Military 979; Military total 30,238 | PASS |
| D10 | Cross-year context: 2020–2022 pooled returned PMR rows but no rate rows; 045 PMR empty 2020–2023 | PASS |

### E. 外部基准（NCHS 2023 独立复算）（27 项，PASS 27）

| 编号 | 检查内容 | 结果 |
|---|---|---|
| E1 | NCHS Table 5 parsed: All causes crude 922.9 / age-adjusted 750.5 | PASS |
| E2 | NCHS key cause age-adjusted rates: heart 162.1, cancer 141.8, accidents 62.3, CLRD 33.4, Alzheimer 27.7, diabetes 22.4, nephritis 13.1, liver 13.0, COVID-19 11.9, suicide 14.1, influenza 10.9, hypertension 10.1, drug-induced 32.4 | PASS |
| E3 | NOMS top-level 21 cause rates sum to 4,628.8 per 100,000 (recomputed from aggregate CSV) | PASS |
| E4 | NOMS/NCHS all-cause ratio 6.17; NCHS age-adjusted 750.5 | PASS |
| E5 | Crude NOMS 2,368,072 / 166,316,260 -> 1,423.8; ratio to NCHS 922.9 = 1.54 | PASS |
| E6 | Top-level 21 codes listed in Methods expand to the same 21-code set as E3 | PASS |
| E7-001 | Table A9 row 001: NOMS 207.1, NCHS 27.7, ratio 7.48 | PASS |
| E7-004 | Table A9 row 004: NOMS 47.8, NCHS 13.0, ratio 3.68 | PASS |
| E7-005 | Table A9 row 005: NOMS 252.8, NCHS 33.4, ratio 7.57 | PASS |
| E7-007 | Table A9 row 007: NOMS 86.7, NCHS 11.9, ratio 7.29 | PASS |
| E7-008 | Table A9 row 008: NOMS 138.0, NCHS 22.4, ratio 6.16 | PASS |
| E7-010 | Table A9 row 010: NOMS 1040.4, NCHS 162.1, ratio 6.42 | PASS |
| E7-014 | Table A9 row 014: NOMS 62.9, NCHS 10.1, ratio 6.23 | PASS |
| E7-015 | Table A9 row 015: NOMS 265.4, NCHS 39.0, ratio 6.81 | PASS |
| E7-019 | Table A9 row 019: NOMS 70.5, NCHS 10.9, ratio 6.47 | PASS |
| E7-020 | Table A9 row 020: NOMS 35.5, NCHS 14.1, ratio 2.52 | PASS |
| E7-021 | Table A9 row 021: NOMS 965.9, NCHS 141.8, ratio 6.81 | PASS |
| E7-034 | Table A9 row 034: NOMS 90.1, NCHS 13.1, ratio 6.88 | PASS |
| E8 | 12 matched cause ratios: min 2.52 (020), max 7.57 (005), median 6.64 | PASS |
| E9 | 10 matched causes in 6.16–7.57; chronic liver 3.68; suicide 2.52 | PASS |
| E10 | Combined motor vehicle (033) + other accidents (039) = 194.1 vs 62.3, ratio 3.12 | PASS |
| E11 | Drug overdose 46.1 vs NCHS drug-induced 32.4 -> 1.42 (definitions differ caveat present) | PASS |
| E12 | log-ratio vs discordance Spearman: occupation -0.303 -> −0.30; industry -0.157 -> −0.16 (n=12) | PASS |
| E13 | External benchmark JSON matches recomputation on key fields | PASS |
| E14 | NCHS HTML SHA-256 recorded in external benchmark JSON and Table A9 note | PASS |
| E15 | Table A9 top-level sum row: 4628.8 vs 750.5, ratio 6.17; drug row 46.1 (45.5–46.7) vs 32.4, 1.42 | PASS |
| E16 | Table A9 crude-rate note: 2,368,072 / 166,316,260 × 100,000 = 1,423.8, 1.54 times 922.9 | PASS |

### T. 数字溯源与摘要核对（5 项，PASS 5）

| 编号 | 检查内容 | 结果 |
|---|---|---|
| T1 | Every non-year numeric token in the v2.1 main text traces to stage2 results, cluster bootstrap, external benchmark JSON, Table A9, Appendix, v1 or derived p-value formatting | PASS |
| T2 | Every numeric value in the abstract also appears in the main text | PASS |
| T3 | Abstract contains the four key result numbers 27.56%, 27.63%, 0.255, 0.193, 4,628.8, 750.5, 6.64, 2.52, 7.57 | PASS |
| T4 | Abstract claim '66 occupation pairs with at least 50 deaths, 33 discordant' matches stage2 | PASS |
| T5 | No unsupported 'all' or causal language: limitation states descriptive ecological audit | PASS |

## 三、关键复算结果

- 结构与字数：正文 2,997 词（Introduction 406、Methods 881、Results 1,013、Discussion 625、Conclusions 72）不超过 3,000 词上限，余量 3 词。摘要 194 词不含标签与 198 词含四标题。27 条文献按首现 1 至 27 全部被引，含 5 条 Annals 本刊自引（Busey、Ko、Gebreegziabher、Giesinger、Vyas）与 1 条 NCHS 源（Kochanek 2026，doi 10.15620/cdc/252471）。Supplementary Table A1 至 A9 均在正文引用。
- v2.1 修订：L67 叶层限制写明 196/736 = 26.63%（23.56 至 29.94）与 151/568 = 26.58%（23.12 至 30.37）。主定义 27.56% 与 27.63% 对叶层的差异为 0.93 与 1.05 百分点。L11 摘要 Conclusions 补 for matched causes，L87 补 In this scale comparison，L89 高信息子集限定 020、021、040 三类并改描述性措辞，L41 补 cause-cluster bootstrap 方法句并删 Kendall τ-b，L19 区分粗 PMR 与 NOMS 年龄调整 PMR，L63 对齐 Table 3 与 Figure 2 口径，L75 限定 12 个匹配单死因不含药物过量，L93 补适用边界句，L175 Table 1 表注改描述性二项区间表述。
- 主结果：37 类可分析死因，职业层 802 个配对与行业层 619 个配对。主定义 A 下职业层 PMR 判高 224（27.93%，95% CI 24.94 至 31.13），率判高 143（17.83%，15.34 至 20.63），不一致 221（27.56%，24.58 至 30.75），方向为两者皆高 73（9.10%）、仅 PMR 高 151（18.83%）、仅率高 70（8.73%）、皆不高 508（63.34%）。行业层 PMR 判高 165（26.66%，23.32 至 30.28），率判高 138（22.29%，19.19 至 25.74），不一致 171（27.63%，24.25 至 31.28），方向为 66（10.66%）、99（15.99%）、72（11.63%）、382（61.71%）。职业层 Spearman 中位 0.255（IQR 0.130 至 0.506，均值 0.298，最小 −0.255，最大 0.929，bootstrap 0.178 至 0.383），行业层 0.193（0.043 至 0.394，0.200，−0.605，0.708，0.101 至 0.336）。前五重合均值 1.78 与 2.14，前十重合 5.62 与 6.38，随机期望分别为 1.16、1.50、4.65、6.00。
- 敏感性：定义 B 不一致职业 222（27.68%，24.70 至 30.88）与行业 162（26.17%，22.86 至 29.77），定义 C 为 321（40.02%，36.69 至 43.46）与 277（44.75%，40.88 至 48.69），定义 D 为 305（38.03%）与 262（42.33%），定义 E 为 339（42.27%）与 260（42.00%），定义 F 行业为 172（27.79%，24.40 至 31.44）。定义 B 方向为职业 159 对 63、行业 106 对 56。cause-cluster bootstrap（10,000 次，seed 20261227）区间 23.46 至 32.03 与 23.62 至 31.57。
- 稳健性：叶层 34 类死因 196/736 与 151/568 不一致，比例 26.63% 与 26.58%。率 CI 相对宽度小于 50% 的配对中 51/203（25.12%，19.66 至 31.51）与 64/231（27.71%，22.33 至 33.81）不一致。死因死亡数不少于 50 的 66 个职业配对中 33 个（50.0%）不一致（020 为 8/22、021 为 14/22、040 为 11/22），行业层自杀 5/18（27.78%）。行业 18 组全因参照相关 0.775、中位绝对对数差 0.170、符号一致 88.89%。聚合率等价性中位差 0.3、最大差 6.1（009 号死因）、36/38 区间重叠。
- 机制与示例：职业层自杀 020 的 Spearman 0.811（n=22，p=5.00×10−6，中位绝对对数差 0.242，符号一致 90.91%），行业层自杀 0.775（n=18，p=1.58×10−4，0.164，83.33%），021 为 0.684（p=4.50×10−4，0.265，72.73%），040 为 0.596（p=3.44×10−3，0.298，72.73%），四个 p 值仅改格式为三位有效数字科学计数，与结果 JSON 复算一致。粗 PMR 与发布年龄调整 PMR 相关 0.559，中位绝对差 26.45 点，范围 −65.9 至 +57.3，Computer and Mathematical 为 212.9 对 170.0。Table 3 六个示例配对的 PMR、率、95% CI、All 参照与秩均与 `results_stage2.json` 一致。
- 计数表闭合：职业层 PMR 全因死亡 2,368,072、行业层 2,116,628（差 251,444），职业层率表 All Occupations 人口 166,316,260，行业率表 All Industries 人口 257,699,707、19 组人口和 166,316,253（差 91,383,454），自杀死亡 38,689 与 38,356，行业 PMR 自杀合计 39,335 比率表多 979（等于 Military 自杀 979），行业 PMR Military 全因 30,238。045 药物过量 2023 年 All Occupations 率 46.1（45.5 至 46.7）、76,578 例。
- 外部基准：NCHS Table 5 解析值与源表 18 个检查值逐项一致（全因粗率 922.9、年龄调整率 750.5，心脏 162.1、肿瘤 141.8、意外 62.3、慢性下呼吸道 33.4、阿尔茨海默 27.7、糖尿病 22.4、肾炎 13.1、慢性肝病 13.0、新冠 11.9、自杀 14.1、流感与肺炎 10.9、高血压 10.1、药物所致 32.4）。NOMS 21 个顶层死因 All Occupations 年龄调整率合计 4,628.8，对 NCHS 750.5 为 6.17 倍。计数表隐含全因粗率 2,368,072 / 166,316,260 × 100,000 = 1,423.8，对 NCHS 922.9 为 1.54 倍。12 个匹配单死因比值 2.52 至 7.57，中位 6.64，其中 10 个为 6.16 至 7.57（慢性肝病 3.68，自杀 2.52）。合并机动车事故 033（31.8）与其他事故 039（162.3）为 194.1，对 NCHS 意外伤害 62.3 为 3.12 倍。045 药物过量 46.1 对 NCHS 药物所致 32.4 为 1.42 倍（定义不同，仅作近似对照）。对数比值与逐死因分歧率的 Spearman 相关职业层 −0.303（正文写 −0.30）、行业层 −0.157（正文写 −0.16），n=12。Table A9 十五行数值与表注闭合式逐格一致。

## 四、发现与处理

全部 163 项检查通过（0 FAIL），未发现数字不一致，稿件无需改动，v2.1 稿 SHA-256 保持 `c5cfb555…`。核对期间只调整脚本内 3 处匹配写法：两处叶层 token 更新为 196 of 736 与 151 of 568，一处派生数值集合补入 0.93 与 1.05 百分点，注释与统计口径未改，复跑后全部通过。

## 五、边界

1. 本脚本只读稿件、原始数据与结果文件，未改 `Manuscript_en_v2.1_Annals.md`、`Manuscript_en_v2_Annals.md`、`Supplementary_Table_A9_Annals_v2.md`、`Manuscript_en_v1_JOEM.md`、`Appendix_en_v2_JOH.md`、原始数据与阶段 2 结果、STROBE v2、门 A v2 校样、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md。
2. 未投稿、未上锁，R-05 保持未完成。下一步 STROBE v2.1、门 A v2.1 逐页校样与逐页目检，随后门 B v2.1 复评（至少 2 家含至少 1 家 v2 首轮未参与新厂商）确认 P0 保持清零，再门 C、writing-gate、paper_quality_gate、公开仓库同步匿名回读、投稿包与阶段 6 投稿就绪检查记录。
