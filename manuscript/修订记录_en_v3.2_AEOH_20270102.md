# 修订记录 · Manuscript_en_v3.2_AEOH.md（R-10 第③步第十六段，2027-01-02）

- 新版手册已读（2026-12-30）：本轮涉阶段 4 改稿与阶段 6 投稿前检查，按需重读 00_运行手册.md 第十、十二节与 论文逻辑与AI使用自检_20261230.md 第一至五节，读 论文要求总纲.md、退稿处理任务池.md 与 退稿处理车道进度.md 要点。
- 对象：退稿处理车道 R-10，阶段3-B-职业死亡测量审计，AEOH 改投稿。
- 触发：对抗自审（Gate B）v3.1 首轮 DeepSeek 主对抗审稿提出 P1-2 字数口径表述不一致与 P2-1 至 P2-3 三项澄清，Zhipu 与本地 Alibaba Qwen 均判 Accept，三家有效 P0 合计 0。主控裁决 P1-2 与 P2-1 至 P2-3 均采纳为 v3.2 小修。
- 修法（仅措辞，不改数字、表图、文献与结论）：
  1. P2-1（L57）：改为 Table 2 lists six illustrative pairs，并增句 Figure 2 shows five of these pairs and adds occupation assault as a complementary panel，写清 Table 2 与 Figure 2 互补关系。
  2. P2-2（L69）：21 个顶层 NOMS 率加总改为 21 cause-specific rates，并注明 an algebraic composite, not an official all-cause rate。
  3. P2-3（L65）：18 组行业参照三值逐项标注为 Spearman 0.775、median absolute log difference 0.170 与 sign agreement 88.89%。
  4. P1-2：统一字数定义并写明计入范围。Introduction 至 Conclusions 正文 2,656 词（粗计）与 2,447 词（空白分词），References 之前主文（题名至 Declarations，不含 Tables 与 Figure legends）2,791 词（空白分词），非参考文献全文（含 Tables 1 至 3 与 Figure legends，不含 References）3,799 词（空白分词）与 3,995 词（粗计，保守上界），各口径均不超过 4,000。4,000 词硬项按 Taylor & Francis 要求以参考文献不计入计，粗计按 A-Za-z0-9 起始词元计数，属保守上界。
  5. 为保留字数余量，Supplementary material 清单由 78 词压缩为 55 词，A1 至 A9 编号与附录全文不变。
- 产物：`Manuscript_en_v3.2_AEOH.md`（205 行，32,677 字节，SHA-256 `683f33a3e6d1d3cc4a9852f577f918b28f14de01e15fd616ebdc71706fc6a546`），阶段3目录与 `_src/round020_noms/retreat_r10` 两处逐字节一致，修订脚本 `revise_en_v3.2_AEOH.py` 21 项断言 0 失败。v3.1 稿 SHA-256 `af14fa93…`（32,607 字节）与 v3.0 稿 SHA-256 `db5adb1c…` 未变。
- 复检一：`check_table_citations.py` 对阶段3目录最新稿 PASS，主表首次引用顺序 [1, 2, 3]，歧义表号 0 处。
- 复检二：`build_r10_v32_verify.py` 数字对账与 STROBE v3.2 重跑 109 项断言 0 失败。`数字对账_en_v3.2_AEOH_20270102.md`（13,498 字节，SHA-256 `71f62d153b0e19bc97255a6f926e23f8a22133bdf5e35f293119007d2d54a17e`），`STROBE_checklist_en_v3.2_AEOH.md`（21,010 字节，SHA-256 `64fd776e48ad9c89e786da61705f28e1cee2a873a64e5e3e1b721ca10dbce5cf`），34 子项中 Reported 31、N/A 3（6b、14c、16c）、Partial 0、Pending 0，适用子项覆盖率 31/31=100.0%，33 个行锚点映射最小相似度 0.406，锚点警告 0。
- 复检三：writing_check 对主稿与数字对账与 STROBE 均通过（破折号 0、分号 0、省略号 0、AI 腔无），gate_text 对三件均 FAIL 0 / WARN 0。
- 经验库学习应用（对照 退稿返修意见库.md 与 经验库学习摘要.md）：
  1. 根因 G（编辑初筛，读者优先级与版面有限）→ 把字数和体例硬项按官方要求逐条定义并前置锁定，避免编辑以硬项不合规直接退稿。
  2. 根因 C（scope 与读者群契合）→ 本次只改措辞与口径，不改主张强度、数字与结论，维持 AEOH 职业与环境健康监测读者对应。
  3. 体例与表引用教训（Table 编号与首次引用顺序）→ 保持 Table 2 与 Table 3 编号不变，`check_table_citations.py` 复跑 PASS。
  4. 多模型独立审稿分歧处理 → 三家不同厂商独立审稿后逐条裁决，P1-2 与 P2 全部采纳并在稿件与记录中逐条落实。
  5. 要求文档硬项与门禁复跑 → 字数统一口径后重跑数字对账 109 项与 STROBE 34 项与 check_table_citations 与 writing_check 与 gate_text。
- 未改：`Manuscript_en_v3.1_AEOH.md`、`Manuscript_en_v3.0_AEOH.md`、`Manuscript_en_v2.2_Annals.md`、Annals 投稿包、阶段 2 原始数据、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md。未投稿未上锁，R-10 保持未完成。
- 下一步：按 v3.2 重建 Gate A 校样并逐页目检（21 页），重跑门 C 与 paper_quality_gate，随后错峰时段做门 B v3.2 确认复评（至少 2 家，含 1 家 v3.1 未参与厂商），再组装投稿包、复跑五项机检并投稿上锁。
