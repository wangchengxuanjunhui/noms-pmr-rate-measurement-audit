# Gate C 机械检查记录 · JOEM v1

> 日期：2026-12-27 ｜ 工具：`C:\Users\ThinkBook\.dsh\skills\submission-gate\scripts\gate_text.py` ｜ 对象：阶段3-B-职业死亡测量审计 JOEM v1 与 v1.1 投稿件共 12 份（9 份 docx 与 3 份 md）｜ 结论：12 份文本均 **FAIL 0 / WARN 0**，可交付。

## 一、执行记录

| 文件 | 字符数 | FAIL | WARN | 结论 | 人工核对提示 |
|---|---:|---:|---:|---|---|
| JOEM_Submission_Manuscript_v1.docx | 36,874 | 0 | 0 | 可交付 | 1 条口径提示为行业层 165 of 619 与 171 与 27.63% 句，已人工复核与 Abstract 及 Table 1 一致 |
| JOEM_Title_Page_v1.docx | 3,254 | 0 | 0 | 可交付 | 无 |
| JOEM_Clinical_Relevance_v1.docx | 353 | 0 | 0 | 可交付 | 无 |
| JOEM_Table1_v1.docx | 653 | 0 | 0 | 可交付 | 无 |
| JOEM_Table2_v1.docx | 410 | 0 | 0 | 可交付 | 无 |
| JOEM_Table3_v1.docx | 569 | 0 | 0 | 可交付 | 无 |
| JOEM_Appendix_SDC2_v1_1.docx | 6,399 | 0 | 0 | 可交付 | 无 |
| JOEM_STROBE_SDC1_v1_1.docx | 2,685 | 0 | 0 | 可交付 | 无 |
| Cover_Letter_JOEM_v1.docx | 4,443 | 0 | 0 | 可交付 | 无 |
| Manuscript_en_v1_JOEM.md | 38,144 | 0 | 0 | 可交付 | 与 docx 主稿同口径 |
| Appendix_en_v1_1_JOEM.md | 32,025 | 0 | 0 | 可交付 | 与 docx 附录同口径 |
| STROBE_checklist_en_v1_1_JOEM.md | 15,888 | 0 | 0 | 可交付 | 与 docx 清单同口径 |

- 输出日志：`论文流水线/_src/round020_noms/a_lane_stage6_20261227/joem_gateC/gate_text_<文件名>.txt` 与 `gateC_summary.json`（18:30 生成）。
- 该提示为 gate_text 对数字口径的提示项，不计 WARN。人工逐项核对：165 of 619 为行业层 PMR 高分类数，138 为率分类数，171 为不一致数，27.63% 为 171/619，99+72+66+382=619，与 Abstract、Results、Table 1 与 Appendix A3 完全一致。

## 二、检查项核对

- **表格吞正文**：主稿 `JOEM_Submission_Manuscript_v1.docx` 内嵌表格 0 个，Table 1 至 3 为独立 Word 表格文件（20×3、7×3、7×8），Appendix v1.1 为 11 张独立表（1,955 格），STROBE v1.1 为 2 张表（190 格），门 A 28 页逐页目检与 v1.1 变更页复检均已通过。
- **有 bibitem 无 cite / 有 cite 无 bibitem**：主稿 26 条参考文献连续编号 [1] 至 [26]，全部在正文被引用，无躺尸文献与漏引，`verify_joem_v1.py` 的连续编号、首现顺序与全引用断言通过，JOEM 本刊自引 5 条为文献 11、21、22、23、24，JOH 自引 0 条。
- **摘要数字正文缺失**：Abstract 的 290、37、802、619、27.56%、27.63%、0.255、0.193、33 of 66、40.02%、44.75% 均在正文与表格可回查，`verify_joem_v1.py` 的 231 项 Stage 2 数字 token 对账通过。
- **图缺失**：3 张图文件齐全（`figures_joem_1200/` 下 1200 dpi TIFF 与 PNG，供 JOEM 上传），主稿 Figure legends 与正文 Figure 1 至 3 call-out 齐全，`verify_submission_package_joem_v1.json` 140 项断言确认 1200 dpi、像素尺寸与来源 CSV 一致。
- **未完成标记残留**：12 份文本中无未完成标记或 Markdown 残留。
- **口径清单**：290 份缓存响应、37 个可分析死因、802 个职业层配对与 619 个行业层配对为标签匹配后的可用配对，非独立样本，正文与附录均说明，50 例死亡以上的 66 个职业层配对中 33 个不一致（50.0%），与 Results、Table A4 一致，已人工复核。
- **数字对账**：`verify_joem_v1.py` 18:30 复跑 269 项断言 0 失败（Stage 2 校验 2,496 项 0 失败，结果 `verify_joem_v1_result.json`），`verify_strobe_joem_v1_1.py` 18:30 复跑 46 项断言 0 失败（STROBE 33/33 适用子项覆盖 100%，33/34 全部子项 97.1%），`verify_submission_package_joem_v1.py` 140 项断言 0 失败。

## 三、备注

- Gate C 为机械检查，不替代 Gate A 逐页目检与 Gate B 多家厂商对抗自审。门 A 记录见 `JOEM投稿Word与PDF制作及门A逐页目检记录_20261227.md` 与 `JOEM_Appendix_v1_1清理与STROBE同步核验记录_20261227.md`，门 B 记录见 `对抗自审_JOEM_v1.md`。
- 任何后续改稿须重新运行 `gate_text.py` 并更新本记录与数字对账结果。
