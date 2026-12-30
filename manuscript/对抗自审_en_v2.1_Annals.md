# Gate B 对抗自审记录 · Manuscript_en_v2.1_Annals.md（v2.1 复评，Annals of Epidemiology 改投）

> 日期：2026-12-30 ｜ 对象：`Manuscript_en_v2.1_Annals.md`（37,777 字节，213 行，SHA-256 c5cfb55529fe33124ceab2e940f791ad3e81242197997846bf9661ed6249a3f8），Annals of Epidemiology 改投版 v2.1，3 表 3 图，27 条 Vancouver 方括号文献，正文 2,997 词，摘要 194 词不含标题与 198 词含标题，7 关键词。
> 背景：v2 首轮由 DeepSeek `deepseek-v4-pro`、智谱 `zai-org/GLM-5.3`、阿里 `Qwen/Qwen3.6-35B-A3B`、ByteDance `Seed-OSS-36B-Instruct` 四家不同厂商独立对抗，四家一致 No P0 remains，5 条文本 P1 与采信 P2 已转入 v2.1 小修，1 条投稿包流程 P1 归 U5。本记录为 v2.1 修订后的复评，规则为至少 2 家不同厂商且含至少 1 家 v2 首轮未参与的新厂商。
> 审稿厂商与角色：DeepSeek（`deepseek-v4-pro`，v2 首轮参与，主验证兼对抗复评）、inclusionAI（`inclusionAI/Ling-flash-2.0` 经 SiliconFlow，v2 首轮未参与的新厂商，快速独立验证）。Moonshot（`Pro/moonshotai/Kimi-K2.6` 经 SiliconFlow，v2 首轮未参与的新厂商）按计划并行调用，2400.2 秒客户端读超时，未取得回复，按不无限重试原则不重试，如实记录。有效回复 2 家不同厂商，含 1 家 v2 首轮未参与新厂商 Ling，满足复评门槛。
> 结论：有效 2 家均 **No P0 remains** 且 P0 none。DeepSeek 与 Ling 均判 Minor revision（DeepSeek 的 Minor revision 仅指投稿包流程项，Ling 所提 2 条 P1 经核对 1 条为误读、1 条不采纳并写明理由）。v2 首轮采信的 5 条文本 P1 与采信 P2 全部经两家逐条核对判 Fixed = yes，未发现新引入的错误或数字变化。Gate B v2.1 复评通过，P0 清零成立。

## 一、调用记录

| 厂商/角色 | 模型与端点 | Prompt（字节 / SHA-256 前 16 位） | 原始回答 | 耗时 | 结论 |
|---|---|---|---|---:|---|
| DeepSeek · 主验证兼对抗复评（v2 首轮参与） | `deepseek-v4-pro`，api.deepseek.com | `gateB_en_v2.1_Annals_prompt_deepseek.txt`（66,516 / `71431e68640459f8`） | `gateB_en_v2.1_Annals_deepseek_raw.json`（8,719 字节，7,843 字） | 121.7 s | Minor revision（pre-submission process only），P0 none，1 条流程 P1，3 条 P2，No P0 remains |
| inclusionAI Ling · 新厂商快速独立验证 | `inclusionAI/Ling-flash-2.0`，SiliconFlow | `gateB_en_v2.1_Annals_prompt_ling.txt`（66,733 / `1b8e2da762f7c571`） | `gateB_en_v2.1_Annals_ling_raw.json`（6,993 字节，6,209 字） | 48.5 s | Minor revision，P0 none，2 条 P1（经核对 1 条误读 1 条不采纳），2 条 P2，No P0 remains |
| Moonshot Kimi · 新厂商独立对抗 | `Pro/moonshotai/Kimi-K2.6`，SiliconFlow | `gateB_en_v2.1_Annals_prompt_kimi.txt`（67,084 / `338a659daa54e2e6`） | `gateB_en_v2.1_Annals_kimi_raw.json`（379 字节，无回复文本） | 2,400.2 s | 超时失败，`ok=false`，`TimeoutError('The read operation timed out')`，不计入有效回复 |

- 有效两家调用均为 `finish_reason=stop` 与 `ok=True`，无报错，无空返回。回复文本另存 `gateB_en_v2.1_Annals_<vendor>_text.txt`，元数据 `gateB_en_v2.1_Annals_meta.json`。
- 构造脚本 `_src/round020_noms/retreat_r05/build_gateB_en_v21_Annals_prompt.py`，并行调用脚本 `run_gateB_en_v21_Annals_all.py`，收集脚本 `collect_gateB_en_v21_Annals_meta.py`。Prompt 均含 Annals 期刊背景与硬项、研究摘要、v1 JOEM 退稿与改投背景、V2 到 V2.1 修订清单（8 项）、v2.1 关键数值、v2.1 门禁证据、统一指令与带 L### 行号前缀的 v2.1 全文。两家独立调用，互不引用。
- 审稿前稿件 SHA-256 `c5cfb555…` 与审稿后一致，未改稿。

## 二、四问回答摘要

| 四问 | DeepSeek | inclusionAI Ling |
|---|---|---|
| Q1 一句话贡献 | 可复现的定量审计，显示 NOMS 发布的 PMR 与年龄调整率在 2023 年约四分之一死因-组配对的高分类上不一致，且匹配死因的发布率水平明显高于全国率，有计数、相关、稳健性与外部基准支撑 | 量化 PMR 与率的分歧（职业 27.56%，行业 27.63%）、弱排序相关（中位 ρ 0.255 与 0.193）与外部基准（2.5 至 7.6 倍），有证据支撑 |
| Q2 相对最笨基准 | 明显强于「PMR 与率不同」的理论断言，含 802 与 619 配对、6 个预设定义、bootstrap 区间、前五与前十重合对照随机期望、高信息与叶层子集、闭合审计与外部 NCHS 基准 | 明显强于随机重合基准（前五 1.78 与 2.14 对随机 1.16 与 1.50），主分析含 NOMS 对 NCHS 率、分歧率与闭合核对 |
| Q3 结论是否超证据 | 不超。结论为描述性，明确不写因果或预防效果，L87 与 L93 写明 CPS 分母差、未公布标准人口、NCHS 全年龄基准差异、单年设计与缺失抑制，2.5 至 7.6 倍已用 for matched causes 与 scale comparison 限定 | 大体相称但认为 2.5 至 7.6 倍表述需注意 NOMS 分母为 CPS 在业人群与 NCHS 全人群差异，高信息子集由三类死因主导限制外推，无因果宣称，burden 一词可能被误读。对应限定已在 L11、L87、L93 与 L89 在位，未发现需改的硬伤 |
| Q4 Annals 是否收 | 会送审，符合公共卫生数据与流行病学方法范围及公开数据政策，硬项（2,997 词、摘要 194 与 198 词、7 关键词、6 件表图、27 条文献含 5 条本刊自引、声明、单一匿名审稿兼容）均满足 | 适合，硬项均满足，范围契合方法学审计与公开监测数据评估，无 JOEM 残留，声明与 AI 政策齐全 |

## 三、问题清单与逐条裁决

### P0

有效 2 家均 **P0: none** 且 **No P0 remains**，P0 清零。v2 首轮 4 家亦 P0 none，两轮合计 6 家不同厂商（DeepSeek、GLM-5.3、Qwen3.6、Seed、Ling 与超时的 Kimi 不计）无 P0 成立。

### P1（3 条，逐条裁决）

| 编号 | 提出方 | 问题 | 裁决与处置 |
|---|---|---|---|
| P1-1 | DeepSeek P1（流程项） | L107 Data availability 指向公开仓库，但仓库尚未同步到 v2.1 材料，提交材料前必须同步并做匿名回读 | 成立，属 U5 投稿包流程项而非稿件文本缺陷。排程为门 C 与 writing-gate 与 paper_quality_gate 复核之后：公开仓库同步到 v2.1 材料并匿名回读一致，再制作 Title Page、Cover Letter、投稿包与阶段 6 投稿就绪检查记录。v2 首轮 GLM 的同类流程 P1 已归 U5，此处并入 |
| P1-2 | Ling P1-1 | L089 的 "changed discordance by 0.93 and 1.05 percentage points" 缺单位，建议补 percentage points | 不采信（误读）。v2.1 L89 原文为 "changed discordance by 0.93 and 1.05 percentage points in the occupation and industry layers"，"percentage points" 已在句中（Ling 引文漏了该词）。稿件不改 |
| P1-3 | Ling P1-2 | L033 的 NOMS rate levels are not comparable with conventional population rates 埋在 Methods，建议移入摘要 Conclusions | 不采纳，记录为观察项。摘要 Conclusions L11 已写 "disclose denominator and platform gaps"，L87 与 L93 已写明 CPS 分母与未公布标准人口及 NCHS 全年龄基准的口径差异，L33 也已写 "we therefore added an external benchmark"。摘要 194 词不含标题与 198 词含标题，仅余 2 词，加入新句会超 200 词上限，且把方法限制句移入结论会削弱结论句。保留现状 |

### P2（5 条，逐条裁决）

| 编号 | 提出方 | 问题 | 裁决与处置 |
|---|---|---|---|
| P2-1 | DeepSeek P2-1 | 摘要与结论用 2.5 to 7.6，正文与表用 2.52 to 7.57，建议统一为两位小数 | 记录，不改。两位小数为正文与 Table A9 精确值，摘要与结论按惯例保留一位小数，舍入数值一致，L75 已给出 2.52 至 7.57 与中位 6.64。改动会把 2,997 词推到上限外风险，须重跑数字对账与门 A，收益低于保持已过门禁 |
| P2-2 | DeepSeek P2-2 | 正文 2,997 词对 3,000 词上限仅余 3 词，任何后续文字改动须重算字数 | 记录。v2.1 字数已由对账脚本与 STROBE v2.1 双重核对，后续不再改稿，若改必重跑 check_numbers 与 STROBE |
| P2-3 | DeepSeek P2-3 | L107 仓库 URL 是否需改出版社兼容存档链接 | 记录。维持现有公开仓库 URL，Data availability 与投稿信一致，Elsevier 若有存档要求待投稿系统核对时按官网原文处理 |
| P2-4 | Ling P2-1 | L004 摘要标题后多一行 | 不成立。属 Markdown 标题与正文间的正常空行，门 A v2.1 校样第 1 至 2 页逐页目检无异常空白与断行 |
| P2-5 | Ling P2-2 | L101 缩写表缺 CPS、ICD-10、NIOSH、WHC | 不成立（误读）。L101 原文已列 CI、CPS、ICD-10、NCHS、NIOSH、NOMS、PMR、STROBE、WHC 共 9 项，四词均在位 |

- 另记录 Ling 算术核对中的一条疑问：Table 1 的 PMR high 224 与 rate high 143 相加减 both high 73 得 294 不等于 224。该项为对表结构的误解：224 与 143 是两种指标各自判高的边际数，不是同一分类的互斥划分。互斥划分为 both 73 + PMR only 151 + rate only 70 + neither 508 = 802，行业层 66 + 99 + 72 + 382 = 619，正文 L59 与 Table 1 一致，无需改。

### V2 到 V2.1 修订核对

- DeepSeek 与 Ling 对 V2 到 V2.1 修订清单 8 项全部判 **Fixed = yes**，含叶层分母 736 与 568、0.93 与 1.05 百分点、摘要 for matched causes、L87 In this scale comparison、L41 cause-cluster bootstrap 方法句、L67 补引 Supplementary Table A3、L71 p 值非假设检验措辞、L89 三死因限定、L19 粗 PMR 与年龄调整 PMR 区分、L41 删 Kendall τ-b、L63 表 3 与图 2 口径一致、L21 措辞、L85 All Occupations rate、美式拼写与科学计数 p 值、L93 适用边界句、L89 描述性措辞、L175 Wilson 区间措辞、L75 排除药物过量说明。
- DeepSeek 明确写出 No unintended quantitative change beyond the revision list was found。Ling 未发现新引入错误。两家算术复算全部一致，摘要、正文与 Table 1 至 3 一致，字数与 6 件表图与 27 条文献（含 5 条本刊自引）均符合。

### 分歧与总体裁决

- Q4 scope 两家一致适合，结论强度两家一致认为相称，推荐等级两家均为 Minor revision，其中 DeepSeek 的 Minor revision 仅指投稿包流程项，Ling 的 2 条 P1 经核对 1 条误读、1 条不采纳。
- 按质量标准第八、九节，复评至少 2 家不同厂商且含至少 1 家新厂商确认 P0 清零。本次有效 2 家为 DeepSeek（v2 首轮参与）与新厂商 Ling（v2 首轮未参与），两家均 No P0 remains，P0 清零成立。第三家 Kimi 超时未回复，按不无限重试原则不重试。
- 稿件文本未改动，SHA-256 c5cfb555… 与审稿前一致。

## 四、结论

- **Gate B v2.1 复评通过：有效 2 家不同厂商（DeepSeek deepseek-v4-pro、inclusionAI Ling-flash-2.0，含 1 家 v2 首轮未参与新厂商 Ling）独立复评，P0 none ×2，No P0 remains ×2，P0 清零。** Kimi 2400.2 秒读超时未回复如实记录，不计入。
- 目标刊 Annals of Epidemiology scope 与硬项两家均判符合，v2 首轮的 5 条文本 P1 与采信 P2 已全部落实并判 Fixed = yes。
- 下一步：门 C 机械检查、writing-gate 与 paper_quality_gate 复核，随后公开仓库同步到 v2.1 材料并匿名回读一致（落实 U5 流程项 P1-1），再制作 Title Page、Cover Letter、投稿包与阶段 6 投稿就绪检查记录，终检后按邮件投稿流程提交。
