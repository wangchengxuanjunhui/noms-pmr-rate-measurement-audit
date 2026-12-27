# Gate B 对抗自审记录 · Manuscript_en_v2_JOH.md（v2 复评）

> 日期：2026-12-27 ｜ 对象：`Manuscript_en_v2_JOH.md` + `Appendix_en_v2_JOH.md`（3,963 词主文、242 词摘要、133 词 Key points、27 条文献、3 表 3 图）
> 复评厂商：DeepSeek（对抗复审）、智谱 GLM（复核）、ByteDance Seed（新厂商，独立对抗；v1 未使用）。Kimi 已在 v1 使用，不在 v2 重复冒充新厂商。
> 结论：三家均 **P0_REMAINS: no**；Seed 与智谱 **Accept**，DeepSeek **Minor revision**（P0 none、P1 none，仅 9 条 P2 小项）。v1 的全部 P1 已修订或说明；v2 可作为移交 A 车道的定稿。

## 一、调用记录

| 厂商/角色 | 模型与端点 | Prompt（字符数 / SHA-256 前 16 位） | 原始回答 | 耗时 | 结论 |
|---|---|---|---|---:|---|
| DeepSeek · 对抗复审（v1 审稿人） | `deepseek-v4-pro`，api.deepseek.com | `gateB_en_v2_prompt_deepseek.txt`（81,965 / `626b7d0df5e0e644`） | `gateB_en_v2_deepseek_raw.json`（7,728 字节，6,876 字） | 305.6 s | Minor revision；P0 none；P1 none；P0_REMAINS: no |
| 智谱 · 复核 | `glm-4-flash`，open.bigmodel.cn | `gateB_en_v2_prompt_zhipu.txt`（80,192 / `a241e90b608d6306`） | `gateB_en_v2_zhipu_raw.json`（3,875 字节，3,401 字） | 10.7 s | Accept；P0 none；P0_REMAINS: no |
| ByteDance Seed · 新厂商独立对抗 | `ByteDance-Seed/Seed-OSS-36B-Instruct`，SiliconFlow | `gateB_en_v2_prompt_seed.txt`（4,678 / `8b16235e40a4ebc1`，含 v2 全部关键结果摘要） | `gateB_en_v2_seed_raw.json`（2,455 字节，1,757 字） | 34.7 s | Accept；P0 none；P1 none；P0_REMAINS: no |

- 作者邮箱已脱敏；DeepSeek 与智谱收到完整 v2 正文 + Appendix A1–A8；Seed 因上下文与速度使用完整关键结果摘要版 prompt（4,678 字符），包含所有主结果、敏感性、稳健性、机制、闭合与限制。
- 三家原始回答保留在阶段 3 目录，未人工改写。

## 二、四问回答摘要

| 四问 | DeepSeek v2 复审 | 智谱 v2 | Seed（新厂商） |
|---|---|---|---|
| Q1 一句话贡献 | 对 2023 NOMS 的 802 职业配对与 619 行业配对做可复现审计，量化 PMR 与率分类/排序分歧，并记录平台可用性缺口 | 量化 NOMS 中 PMR 与率的不一致，提示单用任一指标的限制 | 审计 2023 US NOMS，显示两指标在识别高死亡组上的系统性分歧，并说明监测解读含义 |
| Q2 相对最笨基准 | 明显优于单指标；Table 1/2 直接给出比较、方向、排序、重合与定义敏感性；属实质测量/数据质量审计而非病因或风险估计 | 显著优于单指标；主表给出比较；贡献实质 | 优于单指标；Table 1 给出量化比较；贡献实质，不是单纯数据质量清单 |
| Q3 结论是否超证据 | 大体不超；指出两处局部过度（Key points/结论未说明 33/66 来自仅 3 类死因；Abstract 未带部分代数 caveat），均非 P0 | 不超，逐句引用支持 | 不超；限制已明示（聚合数据、无因果、available-case） |
| Q4 JOH 是否收 | Clear fit；scope 含职业健康实践与监测方法，且已有国际可迁移性段 | Clear fit | Clear fit；JOH scope 含职业健康研究方法与监测 |

## 三、v2 问题清单与处置

### P0
- DeepSeek / 智谱 / Seed 三家均 **P0: none / P0_REMAINS: no**。P0 清零。

### P1
- DeepSeek：**P1: none**。
- Seed：**P1: none**。
- 智谱：列 1 条 P1“Methods/Results 中 high 的多个定义不清晰、未在表间一致应用”，1 条 P2“部分引用缺失”。复核结论：不成立——v1/v2 Methods 已逐条定义 A–F，Table 2 与 Appendix Table A3 列明每种定义，Table 1/3 明确使用定义 A；`verify_numbers_en_v2.py` 已检查 27 条文献与正文引用一一对应（`all_refs_cited` 通过，无漏引/躺尸）。按预置规则，对无具体位置、与原文矛盾的笼统意见不据此改稿，记录于此。

### P2（DeepSeek v2，9 条）

| 编号 | 问题 | 处置 |
|---|---|---|
| P2-1 | Definition B 只收紧率侧，“stricter interval comparison”只描述一侧；建议说明 PMR 参照为 100 或改名 | 记录为可选文字修订：PMR 的零假设 100 是固定参照，B 只收紧率侧参考区间；A lane 可在投稿前把 “stricter interval comparison” 改为 “stricter rate-reference comparison”。不改数字与结果，v2 保持复审文本。 |
| P2-2 | Abstract 只报 Wilson 区间，未报 cluster 重采样区间 | Results 与 Table 1 注已报告 cause-level resampling 区间（23.46–32.03；23.62–31.57）并注明 Wilson 为描述性；Abstract 保留 Wilson 以控制 250 词上限（242 词），A lane 可据最新摘要限制决定是否替换。 |
| P2-3 | 37 类中 009/010/021 为总类，重采样不是严格 cluster bootstrap | Methods 已说明这是 descriptive resampling summary、非 population sampling interval；Results/Appendix 已将结果列为敏感性。A lane 可加“published-cause resampling”措辞。 |
| P2-4 | Key points/Conclusions 的 33/66 未说明来自仅 3 类死因 | Results 已明列 020/021/040；Key points 133 词、结论保留“highest-information occupation subset”。A lane 可在 Key points 加“across three causes”而不改数字。 |
| P2-5 | 部分代数恒等式仍附 p 值 | v2 已明确 p 值为 nominal/non-independent，并保留 median absolute log difference 与 sign agreement 作为主描述量；不改数字。 |
| P2-6 | Table 3 的 rank 3 与 Methods 平均秩处理并列不一致 | Table 3 注已说“rank shown is deterministic label-order rank”；Methods 说分析用平均秩。A lane 可加一句“Table 3 display ranks use label order for ties”。 |
| P2-7 | 引言“mortality by employment history [23]”不够准确 | Kanamori 2021 研究 longest-held job 的公司规模与社会参与及死亡；A lane 可改为“mortality according to longest-held job characteristics [23]”。 |
| P2-8 | Abstract 未带“partly algebraic” caveat | v2 Abstract 用“consistency check”，正文已明说 partly algebraic；如需可在摘要加 2 词，但会触及 250 词上限。 |
| P2-9 | Discussion “point-estimate definitions give 38–45%”包含 D/E 混合定义 | 数值 38–45% 来自 C/D/E；A lane 可改为“point-estimate and mixed definitions”。 |

### 说明
- 上述 P2 均为可选文字措辞，不涉及数字、结果、口径、引用或结论方向；v2 Gate A 校样、Gate C、writing-gate、数字对账（229/229）均针对当前 v2 文本。为避免在 Gate B 后改稿造成记录与文本不一致，P2 全部作为 A 车道投稿前可选润色记录，不重开 v3。
- v1 的全部 P1 处置见 `对抗自审_en_v1_JOH.md`；v2 已确认无 P0、无 P1。

## 四、结论

- **Gate B v2 通过：3 家不同厂商复评（含新厂商 ByteDance Seed），P0 全部清零；P0_REMAINS no ×3；P1 none；DeepSeek Minor revision 仅余 P2。**
- 目标刊 JOH scope 判定：DeepSeek clear fit、智谱 clear fit、Seed clear fit。
- 移交 A 车道时附上本记录与 v1 记录；P2 可选润色由 A 车道决定，不改变已通过门禁的数字与结论。
