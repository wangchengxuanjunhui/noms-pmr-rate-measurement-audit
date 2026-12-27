# JOEM Cover Letter v1 与投稿包 v1 制作及核验记录

> 日期：2026-12-27 ｜ 对象：阶段3-B-职业死亡测量审计（B-22 移交稿，美国 NOMS 2023 职业死亡 PMR 与年龄调整死亡率分歧测量审计，JOEM v1）｜ 目标期刊：Journal of Occupational and Environmental Medicine（Original Article）｜ 状态：Cover Letter v1、1200 dpi 图件与投稿包已生成，门 C 与数字对账通过，投稿包独立核验 140 项通过，未投稿、未上锁、未推飞书

## 一、冻结源稿与哈希不变性

以下源稿与投稿 Word/PDF 在本步骤前后哈希一致，未改动任何文字、数字、标点或表格单元格：

- Manuscript_en_v1_JOEM.md，38,265 字节，SHA-256 8649d3aef9f58cf2af5d396636b4ab5c074311b2604c6245307f1b0d8713a6db
- Title_Page_JOEM.md，3,372 字节，SHA-256 0b225cddf0ab023949c59618a9eb3d67f1b127c7b56f49bfc2e4c75f148867c8
- Clinical_Relevance_JOEM.md，357 字节，SHA-256 c62008aca38b3684b57c2fd8192bbf5f8d00765038a5a8fc81db783628bb79b1
- Table1_JOEM.md、Table2_JOEM.md、Table3_JOEM.md 与 Appendix_en_v1_1_JOEM.md、STROBE_checklist_en_v1_1_JOEM.md 哈希均与 18:12 记录一致
- JOEM_Submission_Manuscript_v1.docx e3b2d41e…d2f0cd 与 .pdf 8b4727ad…0ae31、JOEM_Title_Page_v1、JOEM_Clinical_Relevance_v1、JOEM_Table1 至 Table3、JOEM_Appendix_SDC2_v1_1、JOEM_STROBE_SDC1_v1_1 的 Word 与 PDF 哈希均与 18:08、18:12 记录一致

## 二、Cover Letter v1

按 JOEM Information for Authors（Effective Dec 2026）Cover Letter 条目制作，单独文件，定位 Editorial Manager 的 Cover Letter 上传项。

| 文件 | 字节 | SHA-256 | 页数 |
|---|---:|---|---:|
| Cover_Letter_JOEM_v1.md | 4,899 | 5f5cb464c20db6aecb0cedc2305acb3e7004e8b585d74ac45c3f75ac320d3571 | 源稿 |
| Cover_Letter_JOEM_v1.docx | 37,636 | 2a09a90cfd83246c40edddefb5d5dccc0f4a3102cb8b22a1197a11c703b16fb6 | 1 |
| Cover_Letter_JOEM_v1.pdf | 96,185 | 2c54d4091c749f1409253c7af407e01920aac81642a022e976aed24f05bcc531 | 1 |

- 生成脚本 `论文流水线/_src/round020_noms/a_lane_stage6_20261227/joem_pkg/build_cover_letter_joem_v1.py`，元数据 `cover_letter_joem_v1_meta.json` 与纯文本 `cover_letter_joem_v1.txt` 同存 joem_pkg 目录。
- 内容逐项对应 JOEM 官方要求与 2026-12-27 scope 规则：题名与主稿首行逐字一致，Original Article，致 Editor-in-Chief，落款日期 27 December 2026。主要投稿理由写明 NOMS 2023 年 290 份缓存响应、37 个可分析死因、802 个职业层配对与 619 个行业层配对的横断面测量审计，以及 27.56%、27.63%、0.255、0.193、33 of 66、40.02%、44.75% 等主结果。scope 契合引用 JOEM 官方 About the Journal 原文四个片段，分别为 In-depth, clinically oriented research articles and technical reports、occupational and environmental medicine specialists、work-related injuries and illnesses、new ideas, concepts, techniques, and procedures that can be readily applied in the industrial or commercial employment setting。写明 JOEM 本刊自引 5 条为文献 11 与 21 至 24，并点出 Rayhall and Hawkins 与 Shi et al.。体量口径为 4,079 词主文、133 词结构化摘要、6 个关键词、3 条 Learning Outcomes、43 词单独 Clinical Relevance、3 表、3 图、26 条文献、SDC 1 与 SDC 2。原创与未发表与未在他刊在审声明按官方原句表述，另含单一作者、无基金、无利益冲突、伦理不适用（公开聚合数据无个体标识）、AI 使用披露（DeepSeek Harness）、公开仓库链接、订阅路线不选 OA、印刷彩图转黑白与无第三方许可声明。未提供推荐审稿人，不编造姓名。
- `verify_cover_letter_joem_v1.py` 73 项断言 73 通过 0 失败（`verify_cover_letter_joem_v1.json`）。检查覆盖题名在 md、docx 与 PDF 逐字命中，四段 scope 引文在 docx 与官方 About 原文快照同时命中，5 条 JOEM 自引 DOI 在主稿存在且 J Occup Environ Med 文献恰为 5 条，全部数字 token 可在冻结源稿与核验文件回查，冻结源稿哈希不变，首页 1 页。
- 门 A：`cover_letter_joem_v1_pages/page01.png` 以 110 dpi 渲染，read_image 目检 1 页，抬头、正文与落款完整，无溢出、无裁切、无乱码、无空白孤页。

## 三、JOEM 1200 dpi 图件补齐

- JOEM Information for Authors（第 10 页 Digital Artwork Guideline Checklist）要求 Diagrams, drawings, graphs, and other line art 必须为矢量或至少 1200 dpi，TIFF、EPS 或 MS Office 格式，单文件上传且不嵌入正文。此前冻结的 `figures/` 下 Figure 1 至 3 为 600 dpi，对应 JOH 版与公开仓库现状，未达 JOEM 线图 1200 dpi 硬项。
- 新建 `论文流水线/_src/round020_noms/stage3/make_figures_noms_joem1200.py`（由 `make_figures_noms.py` 复制并把输出目录改为 `figures_joem_1200`、dpi 改为 1200，数据、版式、配色、代码不动），以冻结的 Stage 2 面板与结果文件重渲染，生成 `阶段3-B-职业死亡测量审计/figures_joem_1200/` 下 Figure1 至 Figure3 的 PNG、TIFF、`*_source.csv` 与 `figure_sources.json`。
- 尺寸与分辨率：Figure1 8728×3935 px（3,428,762 字节，SHA-256 59cb19f2…0ce465），Figure2 8586×6671 px（3,945,224 字节，40b18dfa…7ec93），Figure3 9196×6652 px（4,154,678 字节，77dcd9e8…1d673），三张 TIFF 均为 1200.0 dpi、TIFF LZW 压缩。三张图已用 read_image 目检：分面标签、坐标轴、数值标注与图例完整，无重叠、无裁切、无乱码。
- 同源核对：Figure1 至 3 的 `*_source.csv` 与新目录对应文件逐字节一致，旧 `figures/` 下全部文件哈希与 `figure_sources.json` 一致，未改动。上传用 TIFF，PNG 仅作预览。

## 四、投稿包 v1

目录 `阶段3-B-职业死亡测量审计/投稿包_JOEM_v1/`，共 24 个文件加机器清单 `投稿包清单_JOEM_v1.json`（10,929 字节，SHA-256 3c48075a…eaf8d2）。文字清单 `阶段3-B-职业死亡测量审计/投稿包_JOEM_v1_清单.md`（10,411 字节，SHA-256 e9aa7f8a…f348）。

- 主稿与声明：JOEM_Submission_Manuscript_v1.docx 与 .pdf（12 页，盲化，0 内嵌表）、JOEM_Title_Page_v1.docx 与 .pdf（1 页）、JOEM_Clinical_Relevance_v1.docx 与 .pdf（1 页，43 词）。
- 表格：JOEM_Table1_v1、JOEM_Table2_v1、JOEM_Table3_v1 的 docx 与 pdf（各 1 页，20×3、7×3、7×8，Table 3 横向）。
- 补充材料：JOEM_Appendix_SDC2_v1_1.docx 与 .pdf（8 页，11 表 1,955 格，内部路径已清理）、JOEM_STROBE_SDC1_v1_1.docx 与 .pdf（3 页，2 表 190 格，33/33 适用子项覆盖 100%）。
- 投稿信：Cover_Letter_JOEM_v1.docx 与 .pdf（1 页）。
- 图件：Figure1 至 Figure3 的 TIFF（1200 dpi，上传用）与 PNG（1200 dpi，预览用）。
- 构建脚本 `build_submission_package_joem_v1.py` 与清单生成脚本 `make_package_list_md_joem_v1.py` 存 joem_pkg 目录。复制前逐项校验冻结源稿哈希，复制后逐件校验逐字节一致，并核对 9 份 PDF 页数依次为 12、1、1、1、1、1、8、3、1。
- 独立核验 `verify_submission_package_joem_v1.py` 140 项断言 140 通过 0 失败（`verify_submission_package_joem_v1.json`）。覆盖包内文件集合与清单一致，24 个文件逐个 SHA-256，复制件与阶段目录源文件逐字节一致，9 份 PDF 页数，主稿盲化与 0 内嵌表与 26 条文献 1 至 26 连续与无 JOH 残留，Title Page 必填项与 38 字符 Running Head 与办公室工作电话且无个人手机，表格维度，Appendix 11 表 1,955 格与无内部路径与无中文，STROBE 2 表与覆盖率与 v1.1 引用，Cover Letter 各声明，图件 1200 dpi 与像素尺寸与来源 CSV 一致，旧 600 dpi 图件哈希未变。

## 五、门 C 与数字对账

- 详见 `门C_机械检查记录_JOEM_v1.md`。9 份 docx 与 3 份 md 共 12 份文本经 gate_text 全部 FAIL 0 / WARN 0，日志与汇总存 `论文流水线/_src/round020_noms/a_lane_stage6_20261227/joem_gateC/`。
- `verify_joem_v1.py` 18:30 复跑 269 项断言 0 失败，Stage 2 校验 2,496 项 0 失败，`verify_joem_v1_result.json`（37,753 字节，SHA-256 8c009690…6ea1a），`verify_strobe_joem_v1_1.py` 18:30 复跑 46 项断言 0 失败。
- 口径清单已人工核对：802 与 619 为标签匹配后的可用配对，非独立样本，165 of 619、138、171 与 27.63% 与 Abstract、Results 与 Table 1 一致，33 of 66 与 Appendix A4 一致。

## 六、在投锁与投稿台账复核

- 18:30 读取 `_ops/submission-locks.json`：updated 2026-12-27T17:10:16，共 66 条，locked 59、released 7，Journal of Occupational and Environmental Medicine 与 JOEM 均 0 命中。
- 读取 `投稿台账.md`：1,233 行，JOEM 仅 2 行历史提及（第 595 行他稿 JOEM-26-12868 于 2026-12-01 内审退稿，第 683 行同稿转投说明），本稿在投 0 条。
- 结果存 `joem_pkg/joem_lock_ledger_check.json`。同刊在投未决不再追加，B-30 目标 JOMT 与本稿无同刊冲突。

## 七、质量门禁复跑

- `paper_quality_gate.py` 于 18:31 复跑 PASS 100/100（创新性 40/40、学术性 30/30、论文质量 30/30），报告 `阶段3-B-职业死亡测量审计/Quality_gate_report.md`，日志 `joem_pkg/paper_quality_gate_stage3.txt`。
- 门 A 记录沿用 `JOEM投稿Word与PDF制作及门A逐页目检记录_20261227.md` 与 `JOEM_Appendix_v1_1清理与STROBE同步核验记录_20261227.md`，门 B 记录沿用 `对抗自审_JOEM_v1.md`，Cover Letter 1 页目检见本记录第二节。
- 门禁日志：Cover Letter 的 writing-gate 与 gate_text 日志存 `joem_pkg/writing_gate_cover_letter.txt` 与 `gate_text_cover_letter.txt`，writing-gate PASS（AI 率 15.3 low，无阻断无警告），gate_text FAIL 0 / WARN 0。
- 本记录、门 C 记录与清单 md 的自检日志存 `joem_pkg/` 对应 `writing_check_*.txt`、`gate_text_*.txt`、`writing_gate_*.txt` 与 `coverpkg_gate_summary.json`，三份均 writing_check 通过、gate_text FAIL 0 / WARN 0、writing-gate PASS。

## 八、未改与未做及下一步

- 未改 Manuscript_en_v1_JOEM.md、Title_Page_JOEM.md、Clinical_Relevance_JOEM.md、Table1_JOEM.md 至 Table3_JOEM.md、Appendix_en_v1_1_JOEM.md、STROBE_checklist_en_v1_1_JOEM.md、全部投稿 Word 与 PDF、JOH 版稿件与门禁记录、旧 600 dpi figures、公开仓库、投稿台账与在投锁，未投稿，未上锁，未推飞书。
- 下一步：把 JOEM v1 稿件、Cover Letter、1200 dpi 图件与核验记录同步公开仓库并匿名回读，建立 `JOEM_提交前检查记录_20261227.md`（含 JOEM Aims & Scope 原文与稿件位置对应、18 项格式硬项、门 A/B/C、数字对账、5 条本刊自引与 scope 核验、订阅路线费用口径），核对 JOEM Editorial Manager 账号与最新在投锁与投稿台账后按订阅路线提交，取得稿号立即上锁、记投稿台账、同步看板 T-0086 并按手册推飞书一次。无新硬阻塞。
