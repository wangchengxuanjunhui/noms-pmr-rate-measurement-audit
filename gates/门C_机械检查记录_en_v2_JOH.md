# Gate C 机械检查记录 · Manuscript_en_v2_JOH.md

> 日期：2026-12-27 ｜ 工具：`C:\Users\ThinkBook\.dsh\skills\submission-gate\scripts\gate_text.py` ｜ 对象：`Manuscript_en_v2_JOH.md`、`Appendix_en_v2_JOH.md`、`STROBE_checklist_en_v2_JOH.md`
> 结论：三份文本均 **FAIL 0 / WARN 0**，可交付。

## 执行记录

| 文件 | 字符数 | FAIL | WARN | 结论 | 人工核对提示 |
|---|---:|---:|---:|---|---|
| `Manuscript_en_v2_JOH.md` | 44,156 | 0 | 0 | 可交付（WARN 需人工判） | 2 条口径提示：行业层 PMR/率/不一致句；Table 1 注（定义 A 与 Wilson 说明）已人工复核，与 Abstract、Table 1、Appendix A3 一致 |
| `Appendix_en_v2_JOH.md` | 31,973 | 0 | 0 | 可交付（WARN 需人工判） | 无提示项 |
| `STROBE_checklist_en_v2_JOH.md` | 12,484 | 0 | 0 | 可交付（WARN 需人工判） | 1 条口径提示：item 11 定量变量与 bootstrap 说明，已人工复核与 Methods 一致 |

## 检查项核对

- **表格吞正文**：无；主稿 3 个表、附录 8 组表均为独立 Markdown 表，Gate A 校样逐页目检通过。
- **有 bibitem 无 cite / 有 cite 无 bibitem**：27 条参考文献全部在正文被引用（[1]–[27]），无躺尸文献、无漏引；`verify_numbers_en_v2.py` 的 `all_refs_cited` 断言通过。
- **摘要数字正文缺失**：Abstract 的 27.56%、27.63%、24.58–30.75、24.25–31.28、151 vs 70、99 vs 72、0.255、0.193、40.02%、44.75%、33/66、0.811、242 词、46.1 等均在正文/表格可回查。
- **图缺失**：3 个图文件齐全（PNG 与 TIFF，600 dpi），图注与正文编号对应；`verify_figures_result.json` 36/36 通过。
- **TODO 残留**：无 MAINWORDCOUNT、TODO、TBD、PLACEHOLDER。
- **口径清单**：种子/重复/样本量提示已逐条人工核对；802 与 619 为可用标签匹配配对数，非独立样本，正文与附录均明确说明。
- **数字对账**：`verify_numbers_en_v2.py` 229 项断言 0 失败（`verify_numbers_en_v2_result.json`），覆盖主结果、敏感性、稳健性、机制、闭合审计、词数/格式与自引计数。

## 备注

- Gate C 为机械检查，不替代 Gate A 逐页目检与 Gate B 多家厂商对抗自审；两者记录分别为 `门A_逐页目检记录_en_v2_JOH.md` 与 `对抗自审_en_v2_JOH.md`。
- 任何后续改稿须重新运行 `gate_text.py` 三份文本并更新本记录。
