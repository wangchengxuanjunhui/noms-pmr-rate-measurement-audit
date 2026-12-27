# writing-gate 记录 · Manuscript_en_v2_JOH.md

> 日期：2026-12-27 ｜ 工具：`C:\Users\ThinkBook\.dsh\tools\writing-gate\writing-gate.py` ｜ 对象：主稿、附录、STROBE 清单三份
> 结论：三份均 **PASS**（无阻断项、无警告项）；AI 率 41.9 / 52.0 / 53.3，均低于 60 的上限（也远低于 75 阻断线）。

## 执行结果

| 文件 | 字符数 | 段数 | AI 率 | 防御性命中 | AI 腔命中 | 判定 | 原始输出 |
|---|---:|---:|---:|---:|---:|---|---|
| `Manuscript_en_v2_JOH.md` | 44,156 | 95 | 41.9（low） | 0 | 0 | PASS | `writing_gate_Manuscript_en_v2_JOH_v2.txt` |
| `Appendix_en_v2_JOH.md` | 31,973 | 34 | 52.0（low） | 0 | 0 | PASS | `writing_gate_Appendix_en_v2_JOH_v2.txt` |
| `STROBE_checklist_en_v2_JOH.md` | 12,484 | 8 | 53.3（low） | 3 | 0 | PASS | `writing_gate_STROBE_checklist_en_v2_JOH_v2.txt` |

## 说明

- 主稿提示项主要为超长句（学术写作常见），无阻断项；AI 率 41.9 为 low，主要因数字密集与固定方法学句式，未以改写数字或引用换取降率。
- 附录 AI 率 52.0 为 low，提示项为表格 Note 的超长句；内容为可回查表格与说明，未改数字。
- STROBE 清单防御性命中 3 条为“limitation”字样（清单本身在讨论限制项），非正文防御性写作；判定 PASS。
- 三份均在本轮 v2 成稿后重新运行，输出文件已落盘。若后续改稿，须重跑并更新记录。
