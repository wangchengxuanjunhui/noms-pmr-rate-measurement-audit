# 修订记录 · Manuscript_en_v3.1_AEOH.md（R-10 第③步第五段，2027-01-02）

- 对象：退稿处理车道 R-10，阶段3-B-职业死亡测量审计，AEOH 改投稿。
- 触发：v3.0 投稿前检查记录第五节第 13 项 `check_table_citations.py` FAIL，主表首次引用顺序 [1, 3, 2]，Table 3 在 Table 2 前被引（Results L57 对 L59）。
- 修法：互换 Table 2 与 Table 3 的编号与表块次序。Table 2 改为 Illustrative cause-group pairs（原 Table 3，正文 L57 首次引用），Table 3 改为 Discordance under alternative classification definitions（原 Table 2，正文 L61 首次引用）。两表块均为 13 行，行号、字节数与全部数字内容不变，仅表题与两处正文表号改动。
- 产物：`Manuscript_en_v3.1_AEOH.md`（205 行，32,607 字节，SHA-256 `af14fa93…`），材料目录与 `_src/round020_noms/retreat_r10` 两处逐字节一致。修订脚本 `revise_en_v3.1_AEOH.py`，21 项断言 0 失败。v3.0 稿 SHA-256 `db5adb1c…` 未变。
- 复检一：`check_table_citations.py` 对阶段3目录最新稿 PASS，主表首次引用顺序 [1, 2, 3]，歧义表号 0 处。
- 复检二：`build_r10_v31_verify.py` 数字对账与 STROBE v3.1 重跑 108 项断言 0 失败。数字对账文档 `数字对账_en_v3.1_AEOH_20270102.md`（12,440 字节，SHA-256 `b0835b4b…`）。STROBE 清单 `STROBE_checklist_en_v3.1_AEOH.md`（19,739 字节，SHA-256 `01df7336…`），34 子项中 Reported 31、N/A 3、Partial 0、Pending 0，适用子项覆盖率 31/31=100.0%，33 个行锚点映射最小相似度 0.406，锚点警告 0。12e 说明中的定义敏感性表号同步改为 Table 3。
- 复检三：Gate A 校样 v3.1 重建为 `GateA_proof_Manuscript_en_v3.1_AEOH.docx`（2,876,992 字节，SHA-256 `9b7522df…`）与 `GateA_proof_Manuscript_en_v3.1_AEOH.pdf`（578,260 字节，SHA-256 `c6e10f12…`，21 页），独立核验 30 项断言 0 失败。表页版式目检第 16 页（Table 1 与 Table 2 同页，8 列表格无裁切无重叠，表注完整）与第 17 页（Table 3 表头表注完整）PASS。页数 21 不变，其余页版式与 v3.0 一致。
- 未改：`Manuscript_en_v3.0_AEOH.md`、`Manuscript_en_v2.2_Annals.md`、阶段 2 原始结果、Annals 投稿包、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md。未投稿未上锁，R-10 保持未完成。
- 下一步：门 B 至少 3 家不同厂商独立对抗并复评 P0 清零（错峰时段执行），随后门 C、writing-gate、paper_quality_gate、公开仓库同步与投稿包终检。
