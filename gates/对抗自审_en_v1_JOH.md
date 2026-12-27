# Gate B 对抗自审记录 · Manuscript_en_v1_JOH.md（v1）

> 日期：2026-12-27 ｜ 对象：`Manuscript_en_v1_JOH.md` + `Appendix_en_v1_JOH.md`（SHA-256 见 `gateB_en_v1_*` 与 `_src/round020_noms/stage3/gateB_en_v1_prompt_*.txt`）
> 规则：至少 3 家不同厂商独立作答；指定至少 1 家对抗角色、至少 1 家复核角色；逐条记录 prompt、原始回答、模型与时间；本轮实际运行 4 家厂商（DeepSeek、智谱 GLM、Moonshot Kimi、本机 Alibaba Qwen）。
> 结论：4 家均 **P0_REMAINS: no**；DeepSeek 与 Kimi 判 Major revision（无 P0，有多项 P1），智谱 Accept，本机 Qwen Minor revision。v1 不直接投稿，按 P1/P2 修订为 v2 后复评。

## 一、调用记录

| 厂商/角色 | 模型与端点 | Prompt 文件（字符数 / SHA-256 前 16 位） | 原始回答 | 耗时 | 结论 |
|---|---|---|---|---:|---|
| DeepSeek · 对抗角色 | `deepseek-v4-pro`，api.deepseek.com | `gateB_en_v1_prompt_deepseek.txt`（79,061 / `adb77697b447b3e4`） | `gateB_en_v1_deepseek_raw.json`（9,182 字节，8,295 字） | 286.5 s | Major revision；P0 none；P0_REMAINS: no |
| 智谱 · 复核角色 | `glm-4-flash`，open.bigmodel.cn | `gateB_en_v1_prompt_zhipu.txt`（78,931 / `fb08f544b38c6177`） | `gateB_en_v1_zhipu_raw.json`（3,971 字节，3,495 字） | 10.2 s | Accept；P0 none；P0_REMAINS: no |
| Moonshot Kimi · 独立对抗（第三家） | `Pro/moonshotai/Kimi-K2.6`，SiliconFlow | `gateB_en_v1_prompt_kimi.txt`（78,852 / `99a4fb81f8f821aa`） | `gateB_en_v1_kimi_raw.json`（10,000+ 字节，7,676 字） | 570.6 s | Major revision；P0 none；P0_REMAINS: no |
| Alibaba Qwen · 独立对抗（第四家，本机离线） | `qwen2.5:7b`，Ollama 本机 | `gateB_en_v1_prompt_qwen_local.txt`（4,222 字符，摘要版 prompt） | `gateB_en_v1_qwenlocal_raw.json`（1,843 字，eval_count 354） | 79.5 s | Minor revision；P0 none；P0_REMAINS: no |

- Prompt 中作者邮箱已脱敏；三个全文 prompt 含完整 v1 稿件与 Appendix A1–A8；本机 Qwen 因上下文限制使用 4,222 字符摘要版 prompt（信息与 v1 一致，非全文）。
- 原始回答均保存在阶段 3 目录；未人工改写原文。下列归纳与原文逐条可回查。

## 二、四问回答摘要

| 四问 | DeepSeek | 智谱 | Kimi | 本机 Qwen |
|---|---|---|---|---|
| Q1 一句话贡献 | 量化 2023 NOMS 37 类死因、802 职业配对与 619 行业配对中 PMR 与年龄调整率的分类与排序分歧，并盘点平台缺口 | 量化 NOMS 中 PMR 与年龄调整率的分歧，提示单用任一指标的风险 | 量化分歧频率、方向、排序相关并记录平台缺口 | 揭示 PMR 与率在 2023 NOMS 的显著分歧，提示解读需谨慎 |
| Q2 相对最笨基准 | 优于只报单指标；Table 1 给出核心比较；属实质性监测方法审计，但仍是数据质量/测量贡献而非新职业风险发现 | 显著优于单指标；主表给出比较；贡献实质 | 优于单指标，但 Table 1 汇总过度、细节在 Appendix A2；贡献偏数据质量清单与描述基线 | 显著优于单指标，主表有比较，非单纯数据质量清单 |
| Q3 结论是否超证据 | 是：机制相关被写成解释性证据；“similar patterns across high-information” 过度概括 | 否，认为结论有证据支持 | 是：机制段把近似代数恒等式写成机制解释；“不应只报一个指标”的实践建议超出单年 NOMS 证据 | 是：认为结论句强于证据（但其引用的句子并非 v1 原文，属幻觉引用，不据此改稿） |
| Q4 JOH 是否收 | Borderline：符合方法与职业健康监测 scope、格式合规，但纯美国平台审计、无因果问题 | Clear fit | Borderline：纯美国技术审计，缺国际可迁移性讨论 | Fit |

## 三、问题清单与逐条处置

### P0
- 四家均明确 **P0: none / P0_REMAINS: no**。无需 P0 修复；仍按 P1/P2 修订为 v2。

### P1（逐条）

| 编号 | 提出方 | 问题 | 处置（v2） |
|---|---|---|---|
| P1-1 | DeepSeek、Kimi、本机 Qwen（部分） | 定义 A 用 PMR 下限 >100 对率下限 > All 点估计，不对称；把 All 率当已知；建议用 B 或说明不对称影响 | v2 Methods 明确 A 是固定阈值描述规则、不是正式率差检验；同时报告 B 严格区间定义及 B 下方向（PMR-only 159 vs 63 职业；106 vs 56 行业）；保留 A 为先验主定义（阶段 2 预锁定）并说明 B 结果一致。未改用 B 为主定义，理由：阶段 2 分析计划与全部结果均以 A 预锁定，改主定义会破坏预注册一致性；已充分报告 B 与方向，P1 实质回应。 |
| P1-2 | DeepSeek、Kimi | 全因死亡构成分析是近似代数恒等式，不能当独立机制证据；p 值易被误读 | v2 Results 改为 internal consistency check，明说 crude 为代数恒等、年龄调整后近似；p 值标注 nominal/non-independent；Discussion、Figure 3 图注、Appendix Table A5 标题改为 all-cause composition check；保留年龄调整残差作为非平凡量。 |
| P1-3 | DeepSeek、Kimi | 高信息组 33/66 = 50.0% 与 27.56% 不相似，不能写 similar patterns | v2 Abstract/Results/Conclusions 均改正：删除 “similar patterns across high-information subsets”；明确 50.0% 高于主估计、集中于 3 类死因、不与总体 27.56% 一致，但说明分歧不限于小样本或抑制格。 |
| P1-4 | DeepSeek、Kimi | 分析条件于可得/匹配格，非全部目标格 | v2 Methods 增加 available-case 声明：估计仅描述可见、标签匹配的配对，不是全部可能 cause-group cells 的随机样本；Appendix A1/A6 给缺失矩阵与排除清单；Discussion 保留 suppression/missing 限制。 |
| P1-5 | DeepSeek、Kimi | 37 类死因不独立；对 37 个 cause-level 相关做 bootstrap 95% CI 无效 | v2 保留描述性重采样区间但明确标注为 descriptive、不是 population sampling interval；新增 cause-cluster bootstrap（按 37 类死因重采样 10,000 次，seed 20261227）给总体不一致率区间：职业 23.46–32.03、行业 23.62–31.57，较 Wilson 更宽；Table 1 行名改为 descriptive。未删除 Wilson 区间，因报告为可见配对的描述性精度并加集群 bootstrap 作敏感性。 |
| P1-6 | DeepSeek | 定义 F 用 All Occupations 作行业参照是跨层比较，不可解释 | v2 Methods、Table 2 注、Appendix A3 注均改为 cross-universe benchmark，不是 like-for-like industry reference；保留为预锁定敏感性并明确其局限。 |
| P1-7 | Kimi | 纯美国 NOMS 审计缺国际可迁移性讨论，对 JOH 国际读者兴趣不足 | v2 Discussion 新增一段：框架适用于任何同时发布 PMR 与率的监测系统，只要标签、CI 与分母定义有文档；日本与欧洲系统可在统一分类后应用；同时保留美国平台审计的定位。 |

### P2（逐条）

| 编号 | 提出方 | 问题 | 处置（v2） |
|---|---|---|---|
| P2-1 | DeepSeek | top-list overlap 未与随机期望比较 | v2 Results 增加随机排序期望（k²/n）：top-five 期望 1.16（职业）/1.50（行业），top-ten 4.65/6.01；观察到 1.78/2.14 与 5.62/6.38；明说行业 top-ten 接近随机。Appendix A4 注同步。 |
| P2-2 | DeepSeek | 并列秩与四分位方法未说明 | v2 Methods 说明平均秩处理并列、四分位线性插值；Table 3 注已有并列时确定性标签序。 |
| P2-3 | DeepSeek | Wilson CI 可被误读为抽样变异 | v2 Methods 与 Table 1 注明为 available pairs 的描述性精度，非 cluster-adjusted；另报 cause-cluster bootstrap。 |
| P2-4 | DeepSeek | ref 23（Kanamori）不支持 healthy worker survivor effect | v2 Discussion 该句删去 [23]，仅留 [10]；Kanamori 仍在引言作为 employment history 死亡研究引用。 |
| P2-5 | DeepSeek | All Industries 人口异常未解释 | v2 Results 写明 aggregate cell 无法由组行重建、分母总体未在平台文档说明；未使用该格计算粗率。 |
| P2-6 | DeepSeek | “under a primary and alternative definitions” 语法；22/18 组易误读为所有死因均有最大值 | v2 Abstract 改为 “under primary and alternative definitions” 和 “up to 22 / up to 18”；作者单位等未变。 |
| P2-7 | Kimi | ref 20（Lancet Oncol 2026;27(1):79-89）日期似未来 | 已核 Crossref：DOI 10.1016/S1470-2045(25)00593-5，2026;27(1):79-89，记录与年份真实；保留并写入 `参考文献核验_en_v1.json`。 |
| P2-8 | Kimi | “Housewife” 未标明为平台原始标签 | v2 Methods 改为 platform label "Housewife"（加引号并注明平台标签）。 |
| P2-9 | Kimi | AI 使用披露过于笼统 | v2 Use of AI 明确用于 Python 分析脚本、数字对账、参考文献格式核查与英文语言编辑；研究设计、分类定义、数据解释、最终措辞与全部数字由作者对照冻结数据核查。 |
| P2-10 | 本机 Qwen | 认为结论句 “The significant discrepancies...” 超出证据 | 该句不在 v1 原文（Qwen 摘要 prompt 未给全文，属模型自拟句）；不据此改稿；但其“限制结论强度”的方向已由 v2 机制/高信息组修订覆盖。 |
| P2-11 | 本机 Qwen | 政策/实践含义可更详细 | v2 Discussion 的实践含义段与 transferability 段扩写，已覆盖。 |

## 四、结论与后续

- **v1 Gate B 结论：无 P0，P0_REMAINS: no；多家判 Major revision，未直接送投稿。**
- 所有实质性 P1 与 P2 已在 v2 修订或给出不改理由（A 主定义因预锁定保持；F 作为 cross-universe 敏感性保留）。
- v2 复评：DeepSeek（对抗复审）、智谱（复核）、新厂商 ByteDance Seed（独立对抗）三家；Kimi 已在 v1 使用，故 v2 新厂商为 ByteDance Seed。复评结果写入 `对抗自审_en_v2_JOH.md`。
- 本记录不改稿件数字；所有原始回答与 prompt 保留在阶段 3 目录，供 A 车道投稿前复核。
