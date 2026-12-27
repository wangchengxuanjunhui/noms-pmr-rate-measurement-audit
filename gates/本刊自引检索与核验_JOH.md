# 本刊自引检索与核验 · Journal of Occupational Health

> 日期：2026-12-27 ｜ 用途：`阶段3-B-职业死亡测量审计` 投稿 Journal of Occupational Health 的本刊自引核验记录 ｜ 规则：至少 3 条目标期刊自身文章，近 5 年优先，主题直接相关，经 DOI/Crossref/OpenAlex 核实并在正文实质引用。

## 一、检索执行

- 通过 Crossref REST API `container-title:Journal of Occupational Health` 与主题词检索（2026-12-27），复核 OUP / PubMed 记录；主题词包括 occupational mortality、occupational health surveillance、cause-specific mortality occupation、suicide occupation、occupational cancer burden、occupational class mortality。
- 另用 `paper_get` 读取 Dhungel 2021、Jang 2021、Kanamori 2021、Ling 2024、Messias 2024 的摘要与卷期页码；5 条均为 JOH 自身文章，无一条为其他期刊文章。
- 检索限制：OUP 页面直连返回 403，DOI 核验经 `reference_verify` 与 Crossref / PubMed 元数据完成；未查 Scopus、Web of Science 与 Embase。

## 二、核验清单（5 条）

| 编号 | 引文 | DOI | 年份 | 主题与在正文中的实质用途 | `reference_verify` |
|---|---|---|---|---|---|
| JOH-1 | Dhungel B, Murakami T, Wada K, Gilmour S. Mortality risks among blue- and white-collar workers: a time series study among Japanese men aged 25-64 years from 1980 to 2015. J Occup Health. 2021;63(1):e12215. | 10.1002/1348-9585.12215 | 2021 | 引言：说明职业别年龄标准化死亡率的长期监测研究存在，但只报率、未比较 PMR 与率。正文引用点：Introduction 第 2 段 | VERIFIED |
| JOH-2 | Jang J, Kim Y, Song J, Kim I. Occupation, work-related stress, and personal characteristics among suicide deaths with occupation-related compensation claims in Korea. J Occup Health. 2021;63(1):e12233. | 10.1002/1348-9585.12233 | 2021 | 引言：说明按职业报告年龄标准化自杀率与职业别差异已有研究，但未把 PMR 与率并列审计。正文引用点：Introduction 第 2 段 | VERIFIED |
| JOH-3 | Kanamori S, Kondo N, Takamiya T, Kikuchi H, Inoue S, Tsuji T, Kai Y, Muto G, Kondo K. Social participation and mortality according to company size of the longest-held job among older men in Japan: a 6-year follow-up study from the JAGES. J Occup Health. 2021;63(1):e12216. | 10.1002/1348-9585.12216 | 2021 | 讨论：说明职业/企业规模分组与全因死亡结局存在关联，为“全因死亡负担影响 PMR”的竞争性解释提供职业队列背景。正文引用点：Discussion 第 3 段 | VERIFIED |
| JOH-4 | Ling S, Zhou L, Wu Y, Zhang X, Han W, Cui L, Luan Z. Global, regional, and national burden of cancers attributable to occupational risks from 1990 to 2019. J Occup Health. 2024;66(1):uiae040. | 10.1093/joccuh/uiae040 | 2024 | 引言：说明职业风险归因癌症的年龄标准化死亡负担研究；本文的恶性肿瘤（021）是 NOMS 主要死因之一。正文引用点：Introduction 第 2 段 | VERIFIED |
| JOH-5 | Messias E, Azasu EK, Nayeem N, Lin PI, Grucza RA. Suicide deaths by occupation skill level and educational attainment in the United States. J Occup Health. 2024;67(1):uiae078. | 10.1093/joccuh/uiae078 | 2024 | 引言：说明美国近年用 NOMS 之外的死亡数据按职业技能等级分析自杀死亡，但只报 association/rate，未比较 PMR 与率。正文引用点：Introduction 第 2 段 | VERIFIED |

## 三、计数与结论

- 本刊自引计数：**5 条**（≥3 条门槛）。
- 全部 5 条为 2021–2024 年（近 5 年），主题直接涉及职业死亡、职业别死亡率或职业死亡监测指标，均在正文实质引用，不在参考文献表躺尸。
- 全部 5 条经 `reference_verify` 返回 VERIFIED（2026-12-27），并已核对 Crossref 的作者、年份、卷期与 DOI；`本刊自引核验.json` 保存逐条记录。
- 边界：JOH 的 Reference 上限为 40 条，本文总参考文献约 27 条，其中 5 条为 JOH 自引；无硬凑与非实质引用。
