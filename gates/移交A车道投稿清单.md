# 移交 A 车道投稿清单 · 阶段3-B-职业死亡测量审计

> 日期：2026-12-27 ｜ 状态：阶段 3 全部完成，等待 A 车道按本清单投稿。B 车道未投稿、未上锁、未改共享台账/锁/看板/PROGRESS.md/PENDING.md。
> 目标刊：**Journal of Occupational Health（JOH）**（首选）；备选 Occupational Medicine；保底 International Journal of Occupational Medicine and Environmental Health。详见 `目标刊推荐.md`。
> 标题：Divergence between proportionate mortality ratios and age-adjusted mortality rates in US occupational mortality surveillance, 2023: a cross-sectional measurement audit of the National Occupational Mortality Surveillance system

## 1. 投稿文件（阶段 3 目录 `论文流水线/阶段3-B-职业死亡测量审计/`）

| 用途 | 文件 | 状态 / 核验 |
|---|---|---|
| 主稿 | `Manuscript_en_v2_JOH.md` | 3,963 词、242 词摘要、133 词 Key points、6 关键词、27 文献、3 表 3 图；最终定稿 |
| 附录 | `Appendix_en_v2_JOH.md` | Tables A1–A8；与主稿引用一致 |
| STROBE | `STROBE_checklist_en_v2_JOH.md` | 33/33 适用子项 100% Reported |
| Cover letter | `Cover_Letter_JOH.md` | 可直接转 Word/PDF；投稿前补日期/签名如需 |
| Gate A 校样 | `GateA_proof_Manuscript_en_v2_JOH.pdf`、`GateA_proof_Appendix_en_v2_JOH.pdf`（及 DOCX） | 主稿 12 页 + 附录 9 页，逐页 PASS |
| 图件 | `figures/Figure1.png/.tif`、`Figure2.png/.tif`、`Figure3.png/.tif` | 600 dpi；`verify_figures_result.json` 36/36 PASS；含源 CSV 与脚本 |
| 目标刊与 scope | `目标刊推荐.md`、`投稿前检查记录_JOH.md` | Aims & Scope 原文五维对照已写入；本刊自引 5 条；格式硬项逐条通过 |
| 创新性评估 | `创新性评估.md` | 实质自评 34/40，四要素齐备 |
| 质量门禁记录 | `门A_逐页目检记录_en_v2_JOH.md`、`对抗自审_en_v1_JOH.md`、`对抗自审_en_v2_JOH.md`、`门C_机械检查记录_en_v2_JOH.md`、`writing_gate_记录_en_v2_JOH.md`、`Quality_gate_report.md`、`Numbers_traceability.md` | 全部门禁 PASS；说明见各文件 |
| 数字与引用核验 | `verify_numbers_en_v2_result.json`（229/229）、`cluster_bootstrap_check.json`、`本刊自引核验.json`、`参考文献核验_en_v1.json` | 0 失败；25 DOI 文献 VERIFIED、2 官方网页单列；自引 5/5 VERIFIED |
| 公开仓库 | `https://github.com/wangchengxuanjunhui/noms-pmr-rate-measurement-audit` | 见 `public_repo_readback.json`（匿名 codeload zip 逐文件 SHA-256 一致） |
| 阶段 2 支撑数据 | `../阶段2-B-职业死亡测量审计/`（CSV、results_stage2.json、verify_stage2_result.json、build_meta.json 等） | 主分析 192 项、独立复核 2,496 项断言 0 失败 |
| 缓存原始数据 | `../_src/round020_noms/_cache/`（290 文件） | 逐文件 SHA-256 见 `build_meta.json` 与公开仓库 |

## 2. 门禁结果摘要（供 A 车道复核，不必重做）

- **创新性**：实质自评 34/40 ≥ 34。
- **数字对账**：229/229 断言 0 失败（`verify_numbers_en_v2.py`）。
- **图件**：36/36 通过，3 图均为 600 dpi PNG + TIFF。
- **门 A**：主稿 12 页 + 附录 9 页逐页 `read_image` 目检 PASS；无表格吞正文、表头错位、溢出、截断或图缺失。
- **门 B**：v1 四家厂商（DeepSeek、智谱、Kimi、Alibaba 本机 Qwen）P0 全 none，DeepSeek/Kimi Major revision；按 P1/P2 修订为 v2 后，**v2 三家复评（DeepSeek 复审、智谱复核、新厂商 ByteDance Seed）全部 P0_REMAINS: no，P0 none、P1 none**；Seed 与智谱 Accept，DeepSeek Minor revision（仅 9 条 P2 文字建议）。详见 `对抗自审_en_v1_JOH.md`、`对抗自审_en_v2_JOH.md`。
- **门 C**：主稿、附录、STROBE 三份 `gate_text.py` 全部 **FAIL 0 / WARN 0**。
- **writing-gate**：主稿 PASS（AI 41.9，low）、附录 PASS（52.0，low）、STROBE PASS（53.3，low）。
- **paper_quality_gate**：100/100 PASS。
- **STROBE**：33/33 适用子项 Reported = 100%。
- **本刊自引**：5 条（≥3），均 `reference_verify` VERIFIED 且正文实引。
- **公开仓库**：匿名回读全部一致，记录见 `public_repo_readback.json`；仓库内含稿件 v2、附录、STROBE、图、派生数据、290 缓存、脚本与门禁记录，无个体数据。

## 3. A 车道投稿前必须做（B 车道不做）

1. **确认 APC**：JOH 非会员 USD 1,250（约 ¥9,703）超过 5,000 元，须作者确认费用路径/机构转换协议/waiver；未确认前不付款、不勾选付款。若作者不接受，按 `目标刊推荐.md` 改用 Occupational Medicine（需压到 3,000 词、双盲改格式）或 IJOMEH。
2. **复核最新 Author Guidelines 与 APC**：OUP 页面 2026-12-27 直连 403，本轮依据 OUP/J-STAGE 检索快照；投稿前用官网最新页确认摘要 ≤250、正文 ≤4,000、Key points ≤250、参考文献 ≤40、图表 ≤6、APC 与 waiver。
3. **可选 P2 润色**：`对抗自审_en_v2_JOH.md` 第 3 节列 9 条 P2 文字建议（不改数字/结论）；若采纳，须重跑 Gate A/C、writing-gate 与数字对账并更新记录。
4. **提交并上锁记账**：在 JOH 投稿系统提交（Cover Letter、主稿、Appendix、STROBE、图件、可选 cover letter docx）；取得稿号后立即执行 `python _ops/scripts/submission_lock.py add --kind journal --title "<标题>" --outlet "Journal of Occupational Health" --ref "<稿号>" --file "<稿件文件>"`，写 `投稿台账.md` 与看板（A 车道职责）。
5. **共享登记表**：B 车道只读 `期刊登记表.md`；A 车道可按最新官方来源补登/复核 JOH 分区与 APC，不改本目录的核验结论。
6. **不重复投**：同一时间只投一家；若 JOH 退稿，按备选顺序复核 scope/格式后再投，不并行。

## 4. 边界与未决事项

- 未投稿、未上锁、未改 `_ops/submission-locks.json`、`投稿台账.md`、`PROGRESS.md`、`PENDING.md`、看板、`期刊登记表.md` 与任何 A 车道目录。
- 未决（外部）：JOH 官网 2026-12-27 直连 403（用检索快照与 J-STAGE）；APC 超 5,000 元须作者确认；JOH 接受率未公开（待核）。
- 公开仓库名称与稿件 Data availability statement 一致：`noms-pmr-rate-measurement-audit`；仓库匿名回读结果见 `public_repo_readback.json`。
- B 车道任务池 `B-22` 已标 [x]；`LANE_B_PROGRESS.md` 已追加本轮记录。下一步由 A 车道按本清单投稿；B 车道无未完成任务。
