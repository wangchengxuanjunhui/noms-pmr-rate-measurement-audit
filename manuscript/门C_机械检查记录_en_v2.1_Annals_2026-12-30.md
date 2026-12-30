# 门 C 机械检查、writing-gate 与质量门禁记录 · Annals of Epidemiology 改投版 v2.1（2026-12-30）

- 稿件：`Manuscript_en_v2.1_Annals.md`（213 行，LF 字符 37,554，磁盘字节 37,777，SHA-256 c5cfb55529fe33124ceab2e940f791ad3e81242197997846bf9661ed6249a3f8）
- 配套材料：`Supplementary_Table_A9_Annals_v2.md`、`STROBE_checklist_en_v2.1_Annals.md`、`GateA_proof_Manuscript_en_v2.1_Annals.docx` 与 `.pdf`、`数字对账_en_v2.1_Annals_2026-12-30.md`、`门A_逐页目检记录_en_v2.1_Annals_2026-12-30.md`、`对抗自审_en_v2.1_Annals.md`、`修订记录_en_v2.1_Annals_2026-12-30.md`、`创新性评估_Annals_v2_20261230.md`、`目标刊推荐_改投_AnnalsOfEpidemiology_20261230.md`、`论证链自检.md` 与 `AI使用记录.md`，共 12 件
- 工具：`gate_text.py`、`writing-gate.py`、`writing_check.py`、`paper_quality_gate.py`
- 运行脚本：`_src/round020_noms/retreat_r05/run_gateC_v2_1_Annals.py`
- 校验脚本：`_src/round020_noms/retreat_r05/check_gateC_en_v2_1_Annals.py`
- 校验结果：`_src/round020_noms/retreat_r05/check_gateC_en_v2_1_Annals_result.json`

## 一、四项检查结果

| 工具 | 输出 | 结果 |
|---|---|---|
| gate_text（12 件） | `_src/round020_noms/retreat_r05/logs/gate_text_gateC_v2.1_*.txt` | 12 件均 FAIL 0 / WARN 0，结论可交付 |
| writing-gate（12 件） | `_src/round020_noms/retreat_r05/logs/writing_gate_gateC_v2.1_*.txt` | 交付与记录层 9 件 PASS 或 PASS_WITH_WARN 且无阻断项，3 件内部工作记录的阻断项全部为 process_residue 过程词（按文件用途豁免） |
| writing_check（11 件 Markdown） | `_src/round020_noms/retreat_r05/logs/writing_check_gateC_v2.1_*.txt` | 11 件全部通过，破折号 0，分号 0，省略号 0 |
| paper_quality_gate | `Quality_gate_report.md` 与 `_src/round020_noms/retreat_r05/logs/paper_quality_gate_v2.1.txt` | 创新性 40/40，学术性 30/30，论文质量 30/30，总分 100/100，结论 PASS，2026-12-30 19:38 生成 |

### 1.1 writing-gate 明细

| 文件 | 字数 | AI 率 | 防御性命中 | AI 腔命中 | 判定 |
|---|---:|---:|---:|---:|---|
| `Manuscript_en_v2.1_Annals.md` | 37,554 | 39.0（low） | 1 | 0 | PASS |
| `Supplementary_Table_A9_Annals_v2.md` | 2,951 | 10.9（low） | 0 | 0 | PASS |
| `STROBE_checklist_en_v2.1_Annals.md` | 20,579 | 59.2（low） | 6 | 0 | PASS_WITH_WARN |
| `GateA_proof_Manuscript_en_v2.1_Annals.docx` | 37,241 | 34.4（low） | 1 | 0 | PASS |
| `数字对账_en_v2.1_Annals_2026-12-30.md` | 20,630 | 54.3（low） | 2 | 0 | PASS |
| `门A_逐页目检记录_en_v2.1_Annals_2026-12-30.md` | 4,968 | 58.3（low） | 2 | 0 | PASS |
| `对抗自审_en_v2.1_Annals.md` | 6,893 | 55.5（low） | 0 | 0 | PASS |
| `修订记录_en_v2.1_Annals_2026-12-30.md` | 4,665 | 58.2（low） | 1 | 0 | PASS |
| `目标刊推荐_改投_AnnalsOfEpidemiology_20261230.md` | 18,768 | 56.4（low） | 5 | 0 | PASS_WITH_WARN |
| `创新性评估_Annals_v2_20261230.md` | 5,299 | 51.4（low） | 1 | 0 | FAIL（process_residue 1 处） |
| `论证链自检.md` | 17,302 | 52.8（low） | 10 | 0 | FAIL（process_residue 4 处） |
| `AI使用记录.md` | 8,571 | 54.9（low） | 3 | 0 | FAIL（process_residue 2 处） |

- 警告项：`STROBE_checklist_en_v2.1_Annals.md` 的 6 处 limitation_marker 均为 STROBE 第 19 项原文与局限表注，非阻断。`目标刊推荐_改投_AnnalsOfEpidemiology_20261230.md` 的 5 处 limitation_marker 均为该记录对期刊局限条目与稿件局限段的引述，非投稿正文，非阻断。
- 阻断项：3 件内部工作记录（创新性评估、论证链自检、AI使用记录）的阻断项全部为 process_residue，命中为阶段过程用语（创新性评估 L5，论证链自检 L5、L56、L59，AI使用记录 L31），合计 7 处。三件属内部工作记录而非投稿正文，按 writing-gate 的文件用途豁免办理，不改字。投稿正文、补充材料与 Gate A 校样共 4 件均无阻断项。

### 1.2 writing_check 与 paper_quality_gate 说明

- writing_check 对 11 件 Markdown 全部通过（破折号 0，分号 0，省略号 0，AI 腔词无）。`GateA_proof_Manuscript_en_v2.1_Annals.docx` 为二进制校样，writing_check 不适用。其文字与主稿 Markdown 一致，已由 `verify_gate_a_proof_en_v2_1_Annals.py` 27 项断言核验。
- `paper_quality_gate.py` 按 basename 读取阶段 1 的 `创新性评估.md`（实质自评 34/40，达到脚本阈值 ≥34）。本次改投 Annals 的 v2 创新性评估单独在 `创新性评估_Annals_v2_20261230.md`（实质自评 36/40，达到 2026-12-28 用户令改投目标 ≥36/40）。两件均已由 check 脚本核验，历史文件 `创新性评估.md` 未改。

## 二、结构与内容核验

- 213 行，LF 字符 37,554，磁盘字节 37,777。SHA-256 与数字对账、STROBE v2.1、门 A v2.1、门 B v2.1 记录一致。
- 摘要 194 词不含标签与 198 词含标签，均不超过 200 词上限。四标题 Purpose、Methods、Results、Conclusions 顺序正确。
- 正文 2,997 词，不超过 3,000 词上限且余 3 词。分节 Introduction 406、Methods 881、Results 1,013、Discussion 625、Conclusions 72。
- 关键词 7 个。27 条 Vancouver 文献按首现 1 至 27 连续编号且全部被引。Annals of Epidemiology 本刊自引 5 条（6、12、13、14、24，达到 ≥3 条要求）。NCHS 2023 外部源文献在位。5 条 JOEM 自引清零。
- 正文表 3 幅（Table 1 至 Table 3）与图注 3 条（Figure 1 至 Figure 3），表图合计 6 件，不超过 Annals 的 6 件上限。Supplementary Table A1 至 A9 全部被引。
- 声明块齐全：AI 使用声明、CRediT、Ethics approval、Data availability、Funding、Competing interests、Abbreviations。公开仓库 URL 在位。
- 无模板字段与未完成标记，无中文字符，无 JOEM 专有段与旧刊名称残留，无 caused by 因果越界表述。

## 三、口径核对

- gate_text 口径清单的提示项（样本量、分层与配对口径）已在 `数字对账_en_v2.1_Annals_2026-12-30.md` 163 项断言中逐项覆盖：802 与 619 为标签匹配后的可用配对，非独立样本。定义 A 判定阈值与 Wilson 描述性二项区间说明见 Table 1 表注（L175）与 Methods（L41）。
- 数字对账 163 项断言 0 失败 PASS（`check_numbers_en_v2_1_Annals_result.json`）。
- STROBE v2.1 清单 34 子项 Reported 31、Partial 0、Pending 0、N/A 3，适用子项覆盖率 31/31 = 100.0% 达到 95% 门槛。
- 门 A v2.1 校样 27 项断言 0 失败 PASS，22 页 110 dpi 逐页目检 PASS。门 B v2.1 复评有效 2 家不同厂商（DeepSeek 与 inclusionAI Ling）均 No P0 remains，P0 清零成立。

## 四、版本边界与单据

- 前序版本冻结：Manuscript_en_v2_Annals.md（4cec157d…）、Manuscript_en_v1_JOEM.md（8649d3ae…）、STROBE v2（f09f35d4…）、数字对账 v2（99c5a98d…）、门 A v2 记录与校样、门 B v2 记录、阶段 1 创新性评估.md（a655bdc1…）与 Appendix_en_v2_JOH.md（f63fd829…）哈希全部未变。
- 本记录未改稿件与任何冻结文件，paper_quality_gate 只更新 `Quality_gate_report.md`。
- 新版手册两项阶段 3 文件在位并已同步门 C 状态：`论证链自检.md` 与 `AI使用记录.md`，`verify_new_rule_files_r05_20261230.py` 84 项断言 0 失败 PASS。
- 未改公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-05 保持未完成。

## 五、结论

门 C 机械检查 12 件 FAIL 0 / WARN 0，writing-gate 交付与记录层 9 件 PASS 或 PASS_WITH_WARN 且无阻断项，writing_check 11 件通过，paper_quality_gate PASS 100/100。v2.1 稿件无需改动。下一步公开仓库同步 v2.1 材料并做匿名回读一致核验，随后制作投稿包与阶段 6 投稿就绪检查记录。
