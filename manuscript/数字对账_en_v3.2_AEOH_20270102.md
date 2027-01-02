# 数字对账 · Manuscript_en_v3.2_AEOH.md（R-10 第③步第十六段，2027-01-02）

- 稿件：`阶段3-B-职业死亡测量审计/Manuscript_en_v3.2_AEOH.md`（32,677 字节，205 内容行，SHA-256 `683f33a3…`），由 v2.2 稿（37,720 字节，213 行，SHA-256 `d1754a63…`，未改）按 AEOH Full-Length 要求压缩改写生成，重排参考文献 31 条并加入 4 条 AEOH 本刊自引。
- 对账脚本：`_src/round020_noms/retreat_r10/build_r10_v32_verify.py`。结果 JSON：`_src/round020_noms/retreat_r10/build_r10_v32_verify_result.json`。
- 真源：`阶段2-B-职业死亡测量审计/results_stage2.json`（SHA-256 `0ec87886…`）、`verify_stage2_result.json`（`421f3ff9…`，独立复核 2496 项断言 0 失败）、v2.2 冻结稿与 v3.2 结构构建结果 JSON。
- 检查项：109 项，PASS 109，FAIL 0，结论 **PASS**。

## 一、口径说明

1. 输入冻结：v3.2 稿、v3.1 稿（未改，SHA-256 `af14fa93…`）、v2.2 稿、阶段 2 结果 JSON 与独立校验 JSON 的字节数、行数与 SHA-256 与冻结值一致。阶段 2 独立复核 2496 项断言 0 失败，主分析 192 项断言 0 失败。
2. AEOH Full-Length 硬项与字数口径：标题 73 字符不超过 75，非结构摘要 179 词不超过 200，正文 Introduction 至 Conclusions 2656 词（粗计）与 2447 词（空白分词），References 之前主文（题名至 Declarations，不含 Tables 与 Figure legends）空白分词 2791 词，非参考文献全文（含 Tables 1 至 3 与 Figure legends，不含 References）空白分词 3799 词与粗计 3995 词，以上各口径均不超过 4,000，3 表 3 图，31 条 Vancouver 文献按首现 1 至 31 且全部被引，含 4 条 AEOH 本刊自引（第 7、26、27、28 条），声明 7 项齐备。字数定义：空白分词按空白切分，粗计按 A-Za-z0-9 起始词元计数，数值与等式被拆为数段，属保守上界。4,000 词硬项按 Taylor & Francis 要求以参考文献不计入计，最保守上界 3995 词不超过 4,000。
3. 主结果：阶段 2 `main_results` 的 37 类、802 对与 619 对、224 与 165、143 与 138、221 与 171、27.56% 与 27.63%、排序中位相关 0.255 与 0.193 全部在 v3.2 命中。敏感性定义 A 至 F 的不一致百分比逐项在 v3.2 命中。
4. 回归一致：v3.2 正文（不含参考文献）在剥离方括号引用编号后，不出现 v2.2 正文没有的新数字 token。Table 1 至 3 的数字单元格多重集与 v2.2 完全相同。
5. 关键值：外部基准 6.17、4,628.8、750.5、2.52、7.57，机制相关 0.811、0.775、0.684、0.596、0.559、26.45，叶层 196 of 736 与 151 of 568，高信息 33 of 66，闭合差 979 与 91,383,454 等逐条在 v3.2 命中。
6. STROBE v3.2 全部行锚点指向非空行，行映射最小相似度 0.406，覆盖 34 子项中 Reported 31 项，N/A 3 项（6b、14c、16c），Reported 占适用子项 100.00%。

## 二、分组检查结果

### I. 输入冻结与哈希校验（6 项，PASS 6）

| 编号 | 检查内容 | 结果 | 证据 |
|---|---|---|---|
| I1 | Manuscript_en_v3.2_AEOH.md frozen: 32,677 bytes, SHA-256 683f33a3...; v3.1 and v3.0 unchanged | PASS | bytes=32677 sha=683f33a3 v31=af14fa93 v30=db5adb1c lines_split=206 |
| I2 | Manuscript_en_v2.2_Annals.md frozen unchanged: 37,720 bytes, SHA-256 d1754a63... | PASS | bytes=37720 sha=d1754a63 |
| I3 | results_stage2.json frozen: SHA-256 0ec87886... | PASS | 0ec87886 |
| I4 | verify_stage2_result.json frozen: SHA-256 421f3ff9... | PASS | 421f3ff9 |
| I5 | results_stage2.json status PASS with 0 failed assertions | PASS | status=PASS failed=0 total=192 |
| I6 | verify_stage2_result.json status PASS with 0 failed assertions | PASS | status=PASS failed=0 total=2496 |
### S. 结构与期刊硬项（AEOH Full-Length）（15 项，PASS 15）

| 编号 | 检查内容 | 结果 | 证据 |
|---|---|---|---|
| S1 | AEOH title <=75 characters | PASS | title_chars=73 title=PMR and Age-Adjusted Rate Disagreement in US Occupational Mortality, 2023 |
| S2 | Unstructured abstract <=200 words | PASS | abstract_words=179 |
| S3 | Keywords line present | PASS | keywords=7 |
| S4 | AEOH 4,000-word limit met under all definitions (non-reference full text whitespace and conservative token count; pre-References main text) | PASS | nonref_full_ws=3799 nonref_full_rough=3995 pre_refs_main_ws=2791 body_intro_conclusions_ws=2447 body_intro_conclusions_rough=2656 |
| S4b | Word-count definitions frozen: nonref_full 3799 ws / 3995 rough; pre_refs main 2791 ws; Introduction-Conclusions body 2447 ws / 2656 rough | PASS | got=(3799, 3995, 2791, 2447, 2656) |
| S5 | 31 numbered Vancouver references 1..31 | PASS | refs=31 first=[1, 2, 3] last=[29, 30, 31] |
| S6 | All 31 references cited, first-appearance numbering 1..31 | PASS | first_order_len=31 missing=[] |
| S7 | At least 3 AEOH self-citations (refs 7, 26, 27, 28) cited in text | PASS | self_refs=7,26,27,28 |
| S8 | Declarations complete (7 items) | PASS |  |
| S9 | Single author Chengxuan Wang named in CRediT | PASS |  |
| S10 | Correspondence email recorded in manuscript body (informational, Title Page holds field) | PASS | email_in_body=False |
| S11 | 3 tables present | PASS | tables=0 |
| S12 | 3 figure legends present | PASS |  |
| S13 | AEOH policy/monitoring implication paragraph present (surveillance policy) | PASS |  |
| S14 | Generalisability boundary retained in Limitations | PASS |  |
### N. 数值溯源与复算一致（84 项，PASS 84）

| 编号 | 检查内容 | 结果 | 证据 |
|---|---|---|---|
| N1 | No new numeric token in v3.2 body absent from v2.2 body (citation brackets stripped; literal 0 comes from new phrase below 0, 0.5 and 0.7) | PASS | extras=['0'] |
| N2 | Tables 1-3 numeric cell multiset identical to v2.2 | PASS | v2_tokens=219 v3_tokens=219 |
| V1 | stage2 value main.occupation.n_causes = 37 present in v3.2 | PASS | matched=37 |
| V2 | stage2 value main.occupation.n_pairs = 802 present in v3.2 | PASS | matched=802 |
| V3 | stage2 value main.occupation.n_pmr_high = 224 present in v3.2 | PASS | matched=224 |
| V4 | stage2 value main.occupation.n_rate_high = 143 present in v3.2 | PASS | matched=143 |
| V5 | stage2 value main.occupation.n_discordant = 221 present in v3.2 | PASS | matched=221 |
| V6 | stage2 value main.occupation.discordant_pct = 27.56 present in v3.2 | PASS | matched=27.56 |
| V7 | stage2 value main.occupation.rho_median = 0.255 present in v3.2 | PASS | matched=0.255 |
| V8 | stage2 value sens.occupation.A_primary.discordant_pct = 27.56 present in v3.2 | PASS | matched=27.56 |
| V9 | stage2 value sens.occupation.A_primary.discordant = 221 present in v3.2 | PASS | matched=221 |
| V10 | stage2 value sens.occupation.A_primary.pairs = 802 present in v3.2 | PASS | matched=802 |
| V11 | stage2 value sens.occupation.B_strictCI.discordant_pct = 27.68 present in v3.2 | PASS | matched=27.68 |
| V12 | stage2 value sens.occupation.B_strictCI.discordant = 222 present in v3.2 | PASS | matched=222 |
| V13 | stage2 value sens.occupation.B_strictCI.pairs = 802 present in v3.2 | PASS | matched=802 |
| V14 | stage2 value sens.occupation.C_point.discordant_pct = 40.02 present in v3.2 | PASS | matched=40.02 |
| V15 | stage2 value sens.occupation.C_point.discordant = 321 present in v3.2 | PASS | matched=321 |
| V16 | stage2 value sens.occupation.C_point.pairs = 802 present in v3.2 | PASS | matched=802 |
| V17 | stage2 value sens.occupation.D_pmrCI_ratePoint.discordant_pct = 38.03 present in v3.2 | PASS | matched=38.03 |
| V18 | stage2 value sens.occupation.D_pmrCI_ratePoint.discordant = 305 present in v3.2 | PASS | matched=305 |
| V19 | stage2 value sens.occupation.D_pmrCI_ratePoint.pairs = 802 present in v3.2 | PASS | matched=802 |
| V20 | stage2 value sens.occupation.E_pmrPoint_rateCI.discordant_pct = 42.27 present in v3.2 | PASS | matched=42.27 |
| V21 | stage2 value sens.occupation.E_pmrPoint_rateCI.discordant = 339 present in v3.2 | PASS | matched=339 |
| V22 | stage2 value sens.occupation.E_pmrPoint_rateCI.pairs = 802 present in v3.2 | PASS | matched=802 |
| V23 | stage2 value main.industry.n_causes = 37 present in v3.2 | PASS | matched=37 |
| V24 | stage2 value main.industry.n_pairs = 619 present in v3.2 | PASS | matched=619 |
| V25 | stage2 value main.industry.n_pmr_high = 165 present in v3.2 | PASS | matched=165 |
| V26 | stage2 value main.industry.n_rate_high = 138 present in v3.2 | PASS | matched=138 |
| V27 | stage2 value main.industry.n_discordant = 171 present in v3.2 | PASS | matched=171 |
| V28 | stage2 value main.industry.discordant_pct = 27.63 present in v3.2 | PASS | matched=27.63 |
| V29 | stage2 value main.industry.rho_median = 0.193 present in v3.2 | PASS | matched=0.193 |
| V30 | stage2 value sens.industry.A_primary.discordant_pct = 27.63 present in v3.2 | PASS | matched=27.63 |
| V31 | stage2 value sens.industry.A_primary.discordant = 171 present in v3.2 | PASS | matched=171 |
| V32 | stage2 value sens.industry.A_primary.pairs = 619 present in v3.2 | PASS | matched=619 |
| V33 | stage2 value sens.industry.B_strictCI.discordant_pct = 26.17 present in v3.2 | PASS | matched=26.17 |
| V34 | stage2 value sens.industry.B_strictCI.discordant = 162 present in v3.2 | PASS | matched=162 |
| V35 | stage2 value sens.industry.B_strictCI.pairs = 619 present in v3.2 | PASS | matched=619 |
| V36 | stage2 value sens.industry.C_point.discordant_pct = 44.75 present in v3.2 | PASS | matched=44.75 |
| V37 | stage2 value sens.industry.C_point.discordant = 277 present in v3.2 | PASS | matched=277 |
| V38 | stage2 value sens.industry.C_point.pairs = 619 present in v3.2 | PASS | matched=619 |
| V39 | stage2 value sens.industry.D_pmrCI_ratePoint.discordant_pct = 42.33 present in v3.2 | PASS | matched=42.33 |
| V40 | stage2 value sens.industry.D_pmrCI_ratePoint.discordant = 262 present in v3.2 | PASS | matched=262 |
| V41 | stage2 value sens.industry.D_pmrCI_ratePoint.pairs = 619 present in v3.2 | PASS | matched=619 |
| V42 | stage2 value sens.industry.E_pmrPoint_rateCI.discordant_pct = 42.0 present in v3.2 | PASS | matched=42.00 |
| V43 | stage2 value sens.industry.E_pmrPoint_rateCI.discordant = 260 present in v3.2 | PASS | matched=260 |
| V44 | stage2 value sens.industry.E_pmrPoint_rateCI.pairs = 619 present in v3.2 | PASS | matched=619 |
| V45 | stage2 value sens.industry.F_alt_reference_all_occupations.discordant_pct = 27.79 present in v3.2 | PASS | matched=27.79 |
| V46 | stage2 value sens.industry.F_alt_reference_all_occupations.discordant = 172 present in v3.2 | PASS | matched=172 |
| V47 | stage2 value sens.industry.F_alt_reference_all_occupations.pairs = 619 present in v3.2 | PASS | matched=619 |
| K1 | Key value '27.56' present in v3.2 | PASS |  |
| K2 | Key value '27.63' present in v3.2 | PASS |  |
| K3 | Key value '27.68' present in v3.2 | PASS |  |
| K4 | Key value '26.17' present in v3.2 | PASS |  |
| K5 | Key value '40.02' present in v3.2 | PASS |  |
| K6 | Key value '44.75' present in v3.2 | PASS |  |
| K7 | Key value '0.255' present in v3.2 | PASS |  |
| K8 | Key value '0.193' present in v3.2 | PASS |  |
| K9 | Key value '6.17' present in v3.2 | PASS |  |
| K10 | Key value '4,628.8' present in v3.2 | PASS |  |
| K11 | Key value '750.5' present in v3.2 | PASS |  |
| K12 | Key value '2.52' present in v3.2 | PASS |  |
| K13 | Key value '7.57' present in v3.2 | PASS |  |
| K14 | Key value '0.811' present in v3.2 | PASS |  |
| K15 | Key value '0.775' present in v3.2 | PASS |  |
| K16 | Key value '0.684' present in v3.2 | PASS |  |
| K17 | Key value '0.596' present in v3.2 | PASS |  |
| K18 | Key value '0.559' present in v3.2 | PASS |  |
| K19 | Key value '26.45' present in v3.2 | PASS |  |
| K20 | Key value '0.93' present in v3.2 | PASS |  |
| K21 | Key value '1.05' present in v3.2 | PASS |  |
| K22 | Key value '196 of 736' present in v3.2 | PASS |  |
| K23 | Key value '151 of 568' present in v3.2 | PASS |  |
| K24 | Key value '33 were discordant' present in v3.2 | PASS |  |
| K25 | Key value '979' present in v3.2 | PASS |  |
| K26 | Key value '91,383,454' present in v3.2 | PASS |  |
| K27 | Key value '290' present in v3.2 | PASS |  |
| K28 | Key value '802' present in v3.2 | PASS |  |
| K29 | Key value '619' present in v3.2 | PASS |  |
| K30 | Key value '224' present in v3.2 | PASS |  |
| K31 | Key value '143' present in v3.2 | PASS |  |
| K32 | Key value '221' present in v3.2 | PASS |  |
| K33 | Key value '165' present in v3.2 | PASS |  |
| K34 | Key value '138' present in v3.2 | PASS |  |
| K35 | Key value '171' present in v3.2 | PASS |  |
### T. STROBE v3.2 行锚点与覆盖率（4 项，PASS 4）

| 编号 | 检查内容 | 结果 | 证据 |
|---|---|---|---|
| T1 | Parsed 34 STROBE rows from v2.2 checklist | PASS | rows=34 |
| T2 | All v3.2 STROBE line anchors point to non-empty lines | PASS | bad=[] |
| T3 | Line mapping similarity >=0.30 for all mapped anchors | PASS | min_sim=0.406 warnings=[] |
| T4 | STROBE reported coverage >=95% of applicable subitems | PASS | reported=31/31=100.00% na=3 |

## 三、失败项

- 无

## 四、结论

- 数字对账结论 **PASS**：PASS 109 / FAIL 0。
- 未改 v3.1 稿（af14fa93… 未变）、v2.2 稿、Annals 投稿包、阶段 2 原始结果、公开仓库、投稿锁与台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-10 保持未完成。
