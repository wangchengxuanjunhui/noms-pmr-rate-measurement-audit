# AEOH v3.1 补充材料重建记录（R-10 改投，2027-01-02）

新版手册已读（2026-12-30）。本轮属阶段 6 投稿前检查，峰时（9 至 11 点）本地轻量推进，未调用外部模型，未投稿未上锁。

## 一、目的与来源

按 `投稿系统填报信息表_AEOH_v3.1_20270102.md` 所列待办，把补充表独立文件由 Annals v2.2 版重建为 AEOH v3.1 版。只改标题、期刊名、稿件指针与表号格式，不改任何数字。

- 来源一：`Supplementary_Appendix_Annals_v2.2_2026-12-31.md`，32,428 字节，SHA-256 `4b4f4ab4b1dd33c24b2bf8387cd61fea822ff41ec13ee15c1bb608198538b0fd`，含 Table A1 至 A8。
- 来源二：`Supplementary_Table_A9_Annals_v2.md`，2,998 字节，SHA-256 `cfd433a36071767061f7c585bfcb0fc459ba9716af405b861b155080f9837101`，含 Table A9。
- 构建脚本：`_src/round020_noms/retreat_r10/build_supp_aeoh_v31.py`，结果 `build_supp_aeoh_v3_1_result.json`。

## 二、输出与改动

- 输出：`Supplementary_Appendix_AEOH_v3.1_20270102.md`，35,680 字节，319 行，SHA-256 `a1cfe0674191a4fa02ee92c326cae6fdb9dd53a3505df57df8542b2c1dfdaa82`。阶段 3 目录与 `_src/round020_noms/retreat_r10/` 两处逐字节一致。
- 改动一：第 3 行副标题改为 AEOH 主稿题名 `PMR and Age-Adjusted Rate Disagreement in US Occupational Mortality, 2023`。
- 改动二：第 5 行稿件指针改为 `Manuscript_en_v3.1_AEOH.md`，目标刊改为 `Archives of Environmental & Occupational Health (Full-Length Manuscript)`，日期改为 `2 January 2027`。
- 改动三：Table A9 并入同一补充附录，按 A1 至 A8 相同格式设为 `### Table A9. ...`，表体与表注逐字保留。A1 至 A8 除第 3 与第 5 行外全部行逐字保留。

## 三、核验

- 构建断言 341 项全部通过，0 失败。
- 来源文件哈希与字节数未变。本稿 258 个表格行与来源 A1 至 A8 加 A9 的表格行逐行相等。
- Table A1 至 A9 标题各出现 1 次，旧标识 `Annals`、`v2.2`、`31 December 2026`、`Original article` 全文 0 命中。
- 数字改动 0 处，两处副本逐字节一致。

## 四、门禁

- `writing_check.py`：通过，破折号 0，分号 0，省略号 0。
- `gate_text.py`：FAIL 0，WARN 0，结论可交付。
- `writing-gate.py`：PASS，AI 率 54.9（low），防御性命中 0，AI 腔命中 0，超长句为表注提示项。

## 五、未改项与下一步

未改 `Manuscript_en_v3.1_AEOH.md`（SHA-256 `af14fa93` 未变）、STROBE 清单、Gate A 校样、Title Page、Cover Letter、投稿系统填报信息表、原始数据、公开仓库、投稿锁与投稿台账、A 车道与 PROGRESS.md，R-10 保持未完成。

下一步在 12:00 至 13:59 错峰时段执行门 B 三家不同厂商独立对抗并复评 P0 清零，随后 paper_quality_gate、五项机检复跑、公开仓库 v3.1 同步与匿名回读、投稿包组装并将本补充附录转为 DOCX 后投稿与上锁。
