# Title Page 与 Cover Letter 制作与核验记录 · AEOH v3.1（R-10，2027-01-02）

> 对象：退稿处理车道 R-10，阶段3-B-职业死亡测量审计，投稿包第一件（Title Page 与 Cover Letter）。
> 依据：2026-12-30 新版手册第十、十二节与 `论文逻辑与AI使用自检_20261230.md`、`论文要求总纲.md`、`投稿前检查记录_AEOH_v3.1_20270102.md`。
> 主稿冻结件：`Manuscript_en_v3.1_AEOH.md`（32,607 字节，SHA-256 `af14fa935506e21cfcdbfeda61953801bd8d2910f6f7a31e2ab9b93a8e62c080`，本记录未改主稿）。

## 一、产物与哈希（材料目录与阶段3目录逐字节一致）

| 文件 | 字节 | SHA-256 |
|---|---|---|
| Title_Page_AEOH_v3.1_20270102.md | 2580 | `d65b041e9f81066f5146fc1cb7f9c25da4e42b67d0ec36e1a3be78fe0ae53216` |
| Title_Page_AEOH_v3.1_20270102.docx | 12296 | `048531908341d5326c05857942b63b0d7223b4ec864b7fff17b97166b6fa43aa` |
| Cover_Letter_AEOH_v3.1_20270102.md | 4533 | `493da6ce2cbd9f68fdacabd92929ceb6da4d267de20908d91410fd0d9a616750` |
| Cover_Letter_AEOH_v3.1_20270102.docx | 13175 | `47b329cb1389197fc8844279fe19f6fc04b0f19f5b47264345bb60502c612286` |

构建脚本：`build_titlepage_coverletter_AEOH_v3_1.py`（结果 JSON `build_titlepage_coverletter_AEOH_v3_1_result.json`）。

## 二、输入冻结断言（脚本实测，全部通过）

- 标题 73 字符（AEOH 上限 75）：`PMR and Age-Adjusted Rate Disagreement in US Occupational Mortality, 2023`，与 L1 逐字一致。
- 摘要 179 词（非结构，上限 200），关键词 7 个与 L7 一致，参考文献 31 条，STROBE 为第 29 条参考文献，清单随补充材料提交。
- 稿件硬项：非参考文献 3,794 词（上限 4,000），Introduction 至 Conclusions 2,628 词，3 表、3 图、4 条 AEOH 本刊自引，数字 27.56%、27.63%、40.02%、44.75%、6.64、4,628.8、750.5、2.52 至 7.57 均见摘要或正文。

## 三、Title Page 内容核对（对照 Instructions for authors 第 5、12 条与单匿名审稿）

- 文章类型：Full-Length Manuscript（官方要求第 1 条用词）。
- 单一作者兼通讯：Chengxuan Wang，ORCID 0009-0002-9609-2968，单位 School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China。
- 通讯邮箱 16263597@cumt.edu.cn，全文无 Weihua Yang，无他人邮箱与 QQ 邮箱。
- 声明项齐全：CRediT、生成式 AI 披露、Funding None、Competing interests 无、Ethics 不适用（公开聚合数据）、Data availability 公开仓库链接、STROBE、Acknowledgements（NIOSH）。声明内容与主稿 L93 至 L105 一致。
- 文章计量栏：3,794 词（不含参考文献）、摘要 179 词、正文 2,628 词、3 表、3 图、31 条参考文献含 4 条 AEOH 文章。

## 四、Cover Letter 内容核对

- 明写 scope 契合，逐字引用 AEOH Aims & Scope 原文四条：connecting environmental and occupational conditions to human health、the health effects of occupational exposures、the environmental determinants of disease、discussion that places findings in the broader context of public health, policy, and sustainability。
- 缺口与贡献：未见前人跨全部 2023 死因与职业、行业两层审计 PMR 与年龄调整率分类与排序分歧，802 职业配对与 619 行业配对，外部 NCHS 基准 2.52 至 7.57。
- 主要结果数字与摘要逐一一致，未超证据下因果结论。
- 前投历史如实披露：JOEM-26-12945 与 AEP-D-26-02455 均为编辑初筛退稿、未送外审，本稿按 AEOH 要求重写标题、摘要与政策含义段，并声明未一稿多投。
- 作者陈述：单一作者兼通讯、ORCID、学校邮箱、Funding None、Competing interests 无、伦理不适用、AI 披露、公开仓库链接。
- 无撤稿/撤回/撤销类邮件内容，未发任何邮件。

## 五、机检结果

| 检查 | 对象 | 结果 |
|---|---|---|
| 构建断言 | 主稿冻结哈希、标题 73、摘要 179、关键词 7、文献 31、内容关键词与两处目录逐字节一致 | 全部通过，0 失败 |
| writing_check.py | Title Page md、Cover Letter md | rc=0（破折号 0、分号 0、省略号 0、AI 腔词无） |
| gate_text.py | 四件（两 md 两 docx） | 各 FAIL 0 / WARN 0 |
| writing-gate.py | 四件（两 md 两 docx） | 各 PASS，无阻断项无警告项 |

## 六、本轮边界与下一步

- 未调用外部模型、未改主稿（af14fa93… 未变）与 v3.0 稿、v2.2 稿、Annals 投稿包、原始数据、公开仓库、投稿锁与台账、A 车道与 PROGRESS.md，未投稿未上锁，R-10 保持未完成。
- 下一段：投稿系统填报信息表，随后错峰时段（12:00 至 13:59 或 18:00 后）执行门 B 至少 3 家不同厂商独立对抗并复评 P0 清零，随后 paper_quality_gate、公开仓库同步与匿名回读、投稿包组装与三项作者机检复跑，并把本件同步进投稿前检查记录。
