# Gate B 对抗自审记录 · JOEM v1 投稿稿（B-22，NOMS 2023 测量审计）

> 日期：2026-12-27 ｜ 对象：`Manuscript_en_v1_JOEM.md`（38,265 字节，162 行，SHA-256 8649d3aef9f58cf2af5d396636b4ab5c074311b2604c6245307f1b0d8713a6db）＋ `Appendix_en_v1_1_JOEM.md`（32,472 字节，297 行，SHA-256 f53fe8412bc2be04a4c5944df9598df4e50bc308aec5784714c8c4e0b4227525）＋ `STROBE_checklist_en_v1_1_JOEM.md`（16,019 字节，58 行，SHA-256 b3dec43fcd36acb611d018d1d55697fdec4f1b6f84b89bd49c9e30189b3b3a5e）。主稿 4,079 词，摘要 133 词，关键词 6 个，Learning Outcomes 3 条，26 条文献，3 表 3 图（表按 JOEM 要求为独立上传文件，未放入审稿 prompt，表内容由 `verify_joem_v1_result.json` 60/60、21/21、56/56 格逐格核验）。
> 审稿厂商与角色：DeepSeek（`deepseek-v4-pro`，对抗复审，此前审过 JOH 版本）、智谱（`glm-4-flash`，复核）、Kimi（`Pro/moonshotai/Kimi-K2.6`，SiliconFlow，独立对抗，新视角）、ByteDance Seed（`ByteDance-Seed/Seed-OSS-36B-Instruct`，SiliconFlow，压缩版独立审稿）。
> 结论：四家均 P0 none 且 `P0_REMAINS: no`。DeepSeek 为 Minor revision（P1 none，5 条 P2），智谱为 Accept（2 条 P1 经裁决不成立），Seed 为 Accept（P1 none，1 条 P2），Kimi 为 Major revision（P0 none，5 条 P1 逐条裁决，4 条 P2）。Q4 scope 判定 3 家 clear fit、1 家 borderline，裁决为 clear fit。Gate B JOEM v1 通过。

## 一、调用记录

| 厂商/角色 | 模型与端点 | Prompt（字符数 / SHA-256 前 16 位） | 原始回答 | 耗时 | 结论 |
|---|---|---|---|---:|---|
| DeepSeek · 对抗复审 | `deepseek-v4-pro`，api.deepseek.com | `gateB_joem_v1_prompt_deepseek.txt`（94,339 / `b4903068d880d6af`） | `gateB_joem_v1_deepseek_raw.json`（5,422 字节，4,602 字） | 182.0 s | Minor revision，P0 none，P1 none，P0_REMAINS: no |
| 智谱 · 复核 | `glm-4-flash`，open.bigmodel.cn | `gateB_joem_v1_prompt_zhipu.txt`（91,605 / `ced96f5fd1ad56c2`） | `gateB_joem_v1_zhipu_raw.json`（4,154 字节，3,685 字） | 13.5 s | Accept，P0 none，P1 2 条经裁决不成立，P0_REMAINS: no |
| Kimi · 独立对抗 | `Pro/moonshotai/Kimi-K2.6`，SiliconFlow | `gateB_joem_v1_prompt_kimi.txt`（94,137 / `63356a7214d59b6b`） | `gateB_joem_v1_kimi_raw.json`（9,712 字节，8,877 字） | 390.7 s | Major revision，P0 none，P1 5 条，P0_REMAINS: no |
| ByteDance Seed · 压缩版独立审稿 | `ByteDance-Seed/Seed-OSS-36B-Instruct`，SiliconFlow | `gateB_joem_v1_prompt_seed.txt`（5,655 / `df42bc97a77add93`） | `gateB_joem_v1_seed_raw.json`（3,582 字节，2,859 字） | 34.4 s | Accept，P0 none，P1 none，P0_REMAINS: no |

- 四家独立调用，互不引用，原始回答保留在阶段 3 目录，未人工改写。Prompt 构造脚本与并行调用脚本存 `_src/round020_noms/a_lane_stage6_20261227/joem_gateB_v1/`（`build_gateB_joem_prompt.py`、`run_gateB_joem_all.py`）。
- DeepSeek、智谱、Kimi 收到 JOEM v1 主稿全文、Appendix v1.1 全文与 STROBE 清单 v1.1。Seed 因上下文与速度使用压缩版 prompt（含全部主结果、敏感性、稳健性、闭合与限制）。
- 与 JOH 版审稿不同点：按 JOEM 官方 Information for Authors（Effective Dec 2026）核验摘要 135 词上限、关键词 5 至 7、Learning Outcomes 2 至 3 条、盲法、JOEM 本刊自引与无 JOH 自引、SDC 分件与 scope。

## 二、四问回答摘要

| 四问 | DeepSeek | 智谱 | Kimi | Seed |
|---|---|---|---|---|
| Q1 一句话贡献 | 可复现测量审计，量化 2023 NOMS 公开表中 PMR 与年龄调整率分类与排序分歧频率并记录平台缺口 | 量化 NOMS 中 PMR 与年龄调整率分歧，证明两指标分类与排序不同 | 量化 2023 NOMS 表中 PMR 与年龄调整率分类与排序分歧的频率、方向与定义敏感性，并记录平台可得性与标签匹配缺口 | 量化 PMR 与年龄调整死亡率在美国 NOMS 中的实质分歧，说明对监测有效性的含义 |
| Q2 相对最笨基准 | 明显优于单指标基准，Table 1 直接给出双指标对照，属实质性数据质量与方法技术报告 | 显著优于单指标基准，主表给出对照，贡献实质 | 显著优于单指标排序，跨 37 死因与两层系统交叉比较，但认为贡献本质是测量方法学清单 | 远超单指标基准，主表给出比较，属实质贡献 |
| Q3 结论是否超证据 | 无实质过度，仅 Discussion 的 "applies to any surveillance system" 略宽 | 不超，结论谨慎且与结果对应 | 称存在数处超出：摘要结论的建议性表述、高信息子集、Discussion 政策句、Learning Outcome 第 3 条 | 不超，限制已明示，无过度表述 |
| Q4 JOEM 是否收 | clear fit | clear fit | borderline，认为缺少临床或预防实践的明确桥梁 | clear fit |

## 三、分歧逐条裁决

### 3.1 P0

四家均 **P0: none** 且 **P0_REMAINS: no**，P0 清零。

### 3.2 P1 逐条

- **DeepSeek：P1 none。Seed：P1 none。**
- **智谱 P1-1（Title Page 的 Running Head 超过 50 字符）**：裁决不成立。智谱收到的是盲化审稿文件，未含 Title Page。`Title_Page_JOEM.md` 的 Running Head 为 "PMR vs age-adjusted rates in NOMS 2023"，38 字符，符合不超过 50 字符的要求，`verify_joem_v1_result.json` 已断言通过。
- **智谱 P1-2（摘要 133 词需核对格式）**：裁决不成立。摘要实测 133 词，不超过 135 词上限，四标题 Objective、Methods、Results、Conclusions 齐全，`verify_joem_v1_result.json` 的 `word_counts.abstract` 为 133，格式核验通过。
- **Kimi P1-1（池化 Wilson 区间在集群依赖下无效）**：裁决不成立为阻断缺陷。Table 1 注已写明 "Percentages are of paired observations, Wilson 95% CIs describe the spread across available pairs and are not cluster-adjusted, the cause-cluster bootstrap intervals are given in the text"，正文报告 cause-cluster bootstrap 区间 23.46–32.03 与 23.62–31.57，Methods 也写明 median correlation bootstrap 是 descriptive resampling summary, not a population sampling interval。Kimi 未收到独立 Table 1 文件，因此其“未标注依赖”的前提对完整投稿包不成立。可选润色：在 Methods 正文补一句 Wilson 不调整集群依赖，记为 P2 级，不阻断投稿。
- **Kimi P1-2（定义 A 的区间对点估计不对称、未充分论证）**：裁决不成立为缺陷。定义 A 的两个参照值由指标定义决定，PMR 零假设参照 100，率参照 All 聚合点估计，且正文明确称 A 为 fixed-threshold descriptive rule, not a formal test of a rate difference，定义 B 至 F 的全部结果与方向均已报告（B 为 27.68% 与 26.17%，C 为 40.02% 与 44.75%，D 为 38.03% 与 42.33%，E 为 42.27% 与 42.00%，F 为 27.79%），主结论方向稳定。把 B 改为主定义属分析计划偏好，现有的预设主定义加全套敏感性表已足够透明。可选在 Methods 补一句说明 A 与 B 参照差异，记为 P2 级。
- **Kimi P1-3（高信息子集被过度解读）**：部分成立但仅达 P2 措辞级。Results 已写明 33/66 集中于三个死因并给出分项计数（020 为 8/22，021 为 14/22，040 为 11/22），Conclusions 表述为最高信息职业子集分歧更大（33 of 66），未外推至全部 37 死因。摘要 Results 句 "Among 66 occupation pairs with at least 50 cause-specific deaths, 33 were discordant" 未附三死因限定，与 DeepSeek P2-5 同一问题。裁决为 P2 摘要措辞点，非 P1 结论过度。摘要现为 133 词，距 135 词上限余 2 词，A 车道可在不改数字前提下决定是否微调措辞，未改冻结稿。
- **Kimi P1-4（代数恒等式被呈现为经验发现）**：裁决不成立。Methods 与 Results 明确称 internal consistency check，粗率下 partly algebraic，年龄调整后 approximate，且写明 p 值 describe the fit of a partly algebraic identity and are not independent hypothesis tests，未宣称独立发现。该点已在 JOH v2 修订中处理。
- **Kimi P1-5（对 JOEM 的临床转化偏弱、scope 契合不足）**：与其他三家分歧，裁决 clear fit。JOEM 官方 Aims & Scope 明确包含 "technical reports" 与 "new ideas, concepts, techniques, and procedures that can be readily applied in the industrial or commercial employment setting"。稿件 Discussion 有面向 analysts、editors、communications staff 的实务段落，提出不得把 PMR 排序当作最高风险名单、应同时报告两种指标与置信区间、应注明所依据指标。独立 Clinical Relevance 文件 43 词，点明 occupational health professionals 与具体做法。JOEM 已发表 NOMS 与职业死亡监测相关研究（本稿文献 21 至 24）。Kimi 建议的临床桥梁写法将写入 Cover Letter 的 scope 契合段，作为加分表达，不构成 P1 缺陷。

### 3.3 P2 清单与处置

| 编号 | 提出方 | 问题 | 位置 | 裁决与处置 |
|---|---|---|---|---|
| P2-1 | DeepSeek | 中位相关 bootstrap 区间在方法中描述但正文未见结果 | Methods 与 Results | Table 1 独立文件已报告 0.178–0.383 与 0.101–0.336（标注 descriptive），投稿包完整，并非缺失。可选在 Results 正文补引。 |
| P2-2 | DeepSeek | 摘要未明说 available-case 或 visible pairs | Abstract Methods | 正文 Methods 已写 Estimates are available-case。摘要 133/135 词，可选加 visible 或 available-case 一词，留 A 车道决定。 |
| P2-3 | DeepSeek | "the framework applies to any surveillance system" 略宽 | Discussion 末段 | 成立为轻微措辞，可改 "can be applied"。并入 Kimi P2-4 统一处理。 |
| P2-4 | DeepSeek | 定义 A 与 B 的参照不对称未明说 | Methods Metrics and definitions | 正文已称 A 为 fixed-threshold descriptive rule 并报告 B。可选加一句差异说明。 |
| P2-5 | DeepSeek | 摘要高信息结果缺三死因限定 | Abstract Results | 与 Kimi P1-3 同点，P2 摘要措辞，可选在词数内补 across three causes。 |
| P2-6 | Kimi | Learning Outcome 第 3 条为规范性表述 | Learning Outcomes | 可选改为 identify platform gaps 句式，属措辞偏好，非事实错误。 |
| P2-7 | Kimi | "close to chance" 依赖独立随机排序假设 | Results Rank agreement | 正文已写 Under random ordering (expected overlap k²/n)。可选补 assuming independence 一句。 |
| P2-8 | Kimi | 三个组级死因造成重复计数 | Methods 与 Limitations | Limitations 已写明 37 死因含 3 个组级与 34 个叶级、不独立，Results 已报 leaf-only 26.63% 与 26.58%。摘要未报 leaf-only，可选补充，非缺陷。 |
| P2-9 | Kimi | 向日本与欧洲系统的可迁移表述缺证据 | Discussion 末段 | 与 DeepSeek P2-3 同点，可改为 may be transferable pending harmonisation 的谨慎表述。 |
| P2-10 | Seed | 定义 F 的跨宇宙基准解释可再简练 | Methods 与 Table 2 注 | Methods 与 Table 2 注均已说明 F 为 cross-universe benchmark，非 like-for-like，无需改。 |

- 上述 P2 全部为文字表述层，不涉及数字、结果、口径、文献或结论方向。
- 冻结稿 `Manuscript_en_v1_JOEM.md` 及其 Word、PDF、Gate A 校样、`verify_joem_v1_result.json`、STROBE 锚点均针对当前 v1 文本。为避免 Gate B 后改稿造成记录与文本哈希不一致，P2 不重开 v2，由 A 车道在提交前决定是否做不改数字的措辞微调。若微调，须同步重算哈希并重跑 gate_text、writing-gate 与对应核验。

### 3.4 Q4 scope 与推荐等级分歧裁决

- Q4：DeepSeek、智谱、Seed 三家判 clear fit，Kimi 判 borderline。裁决为 clear fit，依据见 3.2 的 Kimi P1-5。Kimi 的临床桥梁建议写入 Cover Letter 的 scope 段。
- 总体推荐：DeepSeek 为 Minor revision（P1 none，仅 5 条 P2），智谱 Accept，Seed Accept，Kimi Major revision（5 条 P1 经逐条裁决均不成立为阻断缺陷或降为 P2）。四家 P0 全部清零，按质量标准门 B 通过。

## 四、结论

- **Gate B JOEM v1 通过：4 家不同厂商独立作答（DeepSeek、智谱、Kimi、ByteDance Seed），对抗角色为 DeepSeek、Kimi、Seed，复核角色为智谱，互不引用。P0 none ×4，P0_REMAINS no ×4，P1 经逐条裁决无阻断项。**
- 目标刊 JOEM scope 判定：clear fit（3 家 clear fit，1 家 borderline 经裁决为 clear fit）。
- 本记录可作为 JOEM v1 投稿的门 B 记录。下一步：重跑门 C 机械检查与数字对账，制作 JOEM 版 Cover Letter 与投稿包，复核最新在投锁与投稿台账，经 Editorial Manager 以订阅路线提交。
