# 门 C 机械检查与 writing-gate 记录 · Archives of Environmental & Occupational Health 改投版 v3.1（R-10，2027-01-02）

- 稿件：`Manuscript_en_v3.1_AEOH.md`（205 行，32,607 字节，SHA-256 af14fa935506…）
- 配套材料：`STROBE_checklist_en_v3.1_AEOH.md`（19,739 字节，SHA-256 01df7336cfb7…）、`数字对账_en_v3.1_AEOH_20270102.md`（12,440 字节，SHA-256 b0835b4b360e…）、`GateA_proof_Manuscript_en_v3.1_AEOH.docx`（2,876,992 字节，SHA-256 9b7522df…）与 `.pdf`（578,260 字节，SHA-256 c6e10f12…，21 页）、`投稿前检查记录_AEOH_v3.1_20270102.md`、`创新性评估_AEOH_v3_20270102.md`、`修订记录_en_v3.1_AEOH_20270102.md`、`门A_逐页目检记录_en_v3.0_AEOH_20270102.md`、`目标刊推荐_改投_R-10_三问终选定刊_AEOH_20270102.md`
- 工具：`gate_text.py`（门 C 机械检查）、`writing-gate.py`、`writing_check.py`
- 日志目录：`_src/round020_noms/retreat_r10/logs/`（`gate_text_AEOH_v3.1_*.txt`、`writing_gate_AEOH_v3.1_*.txt`、`writing_check_AEOH_v3.1_*.txt`）

## 一、gate_text（门 C）9 件结果

| 文件 | 结论 |
|---|---|
| `Manuscript_en_v3.1_AEOH.md` | FAIL 0 / WARN 0，可交付 |
| `STROBE_checklist_en_v3.1_AEOH.md` | FAIL 0 / WARN 0，可交付 |
| `数字对账_en_v3.1_AEOH_20270102.md` | FAIL 0 / WARN 0，可交付 |
| `投稿前检查记录_AEOH_v3.1_20270102.md` | FAIL 0 / WARN 0，可交付 |
| `创新性评估_AEOH_v3_20270102.md` | FAIL 0 / WARN 0，可交付 |
| `修订记录_en_v3.1_AEOH_20270102.md` | FAIL 0 / WARN 0，可交付 |
| `门A_逐页目检记录_en_v3.0_AEOH_20270102.md` | FAIL 0 / WARN 0，可交付 |
| `目标刊推荐_改投_R-10_三问终选定刊_AEOH_20270102.md` | FAIL 0 / WARN 0，可交付 |
| `GateA_proof_Manuscript_en_v3.1_AEOH.docx` | FAIL 0 / WARN 0，可交付 |

## 二、writing-gate 与 writing_check 结果

| 文件 | AI 率 | 防御性命中 | AI 腔 | writing-gate 判定 | writing_check |
|---|---:|---:|---:|---|---|
| `Manuscript_en_v3.1_AEOH.md` | 37.1（low） | 1 | 0 | PASS，无阻断项无警告项 | 通过 |
| `STROBE_checklist_en_v3.1_AEOH.md` | 58.9（low） | 5 | 0 | PASS，无阻断项无警告项 | 通过 |
| `数字对账_en_v3.1_AEOH_20270102.md` | 56.5（low） | 1 | 0 | PASS，无阻断项无警告项 | 通过 |
| `投稿前检查记录_AEOH_v3.1_20270102.md` | 58.2（low） | 13 | 0 | FAIL，11 处阻断项全部为 process_residue | 通过 |
| `创新性评估_AEOH_v3_20270102.md` | 53.7（low） | 3 | 0 | FAIL，3 处阻断项全部为 process_residue | 通过 |
| `修订记录_en_v3.1_AEOH_20270102.md` | 54.4（low） | 1 | 0 | FAIL，1 处阻断项为 process_residue | 通过 |
| `门A_逐页目检记录_en_v3.0_AEOH_20270102.md` | 56.9（low） | 4 | 0 | FAIL，1 处阻断项为 process_residue | 通过 |
| `目标刊推荐_改投_R-10_三问终选定刊_AEOH_20270102.md` | 54.1（low） | 2 | 0 | FAIL，2 处阻断项全部为 process_residue | 通过 |

- 交付正文、STROBE 与数字对账 3 件 writing-gate 均 PASS，主稿 AI 率 37.1（≤40）、AI 腔 0，防御性命中 1 为非阻断单点。
- 5 件内部工作记录的阻断项合计 18 处，全部为 `process_residue` 过程用语（「本轮」「投稿前」），无自黑免责类阻断，按 writing-gate 文件用途豁免办理，不改字。
- 8 件 Markdown writing_check 全部通过，破折号 0、分号 0。

## 三、结论与范围

- 结论：AEOH v3.1 门 C 机械检查 9 件全部 FAIL 0 / WARN 0，writing-gate 交付 3 件 PASS（内部记录 5 件仅过程词按用途豁免），writing_check 8 件通过；本轮为本地轻量初检，Gate B 复评定稿后须对最终稿复跑 gate_text 与 writing-gate。
- 本轮未改 `Manuscript_en_v3.1_AEOH.md`（af14fa93… 未变）与 `Manuscript_en_v3.0_AEOH.md`（db5adb1c… 未变）、原始数据、公开仓库、投稿锁与台账、A 车道与 PROGRESS.md，未投稿未上锁，R-10 保持未完成。
- 下一步：错峰时段执行门 B 至少 3 家不同厂商独立对抗并复评 P0 清零，随后 paper_quality_gate、公开仓库同步与投稿包终检。
