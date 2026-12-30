# Annals of Epidemiology v2.1 投稿包组装与核验记录（R-05，2026-12-30）

> 日期：2026-12-30 ｜ 车道：退稿处理车道 R-05 ｜ 对象：`阶段3-B-职业死亡测量审计/Manuscript_en_v2.1_Annals.md`（Annals of Epidemiology, Original article）｜ 依据：Annals of Epidemiology 官方 Guide for Authors（2026-12-30 直读，摘录见 `_src/round020_noms/retreat_r05/noms_sources_20261230.md`）、质量标准.md 第六节、2026-12-30 新版手册强制重读令（已完整重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md）、2026-12-27 作者署名修订规则、2026-12-28 用户令。
> 期刊信息：Annals of Epidemiology（Elsevier，ISSN 1047-2797，eISSN 1873-2585），SCIE，JCR Q1 PEOH 93/443（二手待核），中科院 2025 医学 3 区，非 Top，订阅路线 0 APC（可选 OA APC USD 3,630），官方周期首决 12 天、外审后决定 66 天、投稿到录用 110 天，来源与查询日期见 目标刊推荐_改投_AnnalsOfEpidemiology_20261230.md 与 期刊登记表.md。

## 一、产物与哈希

投稿包目录 `阶段3-B-职业死亡测量审计/投稿包_Annals_v2.1/` 共 13 件加 `UPLOAD_MANIFEST.json`（3,915 字节，SHA-256 `8d07ef7e4de0`），合计 14,782,632 字节。源稿 `Manuscript_en_v2.1_Annals.md`（213 行，37,777 字节，SHA-256 `c5cfb555…`）构建前后未变，Gate A proof（SHA-256 `338178a1…`）与 v2 稿（`4cec157d…`）未变。

| 文件 | 规格 | SHA-256 前缀 |
|---|---|---|
| `Manuscript_en_v2.1_Annals.docx` | 单 Word 提交稿，2,878,241 字节，22 页，内容与 Gate A proof 逐段一致 | `b78420cbe8ab` |
| `Title_Page_Annals_v2.1_2026-12-30.docx` | Title Page，1 页 461 词 | `9c09f6245735` |
| `Cover_Letter_Annals_2026-12-30.docx` | Cover Letter，1 页 525 词 | `a552ae02f44e` |
| `Highlights_Annals_v2.1_2026-12-30.docx` | Highlights，1 页，4 条 | `d438b8a1a45d` |
| `Table1_Annals_v2.1.docx`、`Table2_Annals_v2.1.docx`、`Table3_Annals_v2.1.docx` | 3 件可编辑 Word 表，各 1 页，20×3、7×3、7×8 | `a789697ce5e7`、`70bf2ad211aa`、`f381a278f8e8` |
| `Figure1.tif`、`Figure2.tif`、`Figure3.tif` | 3 件 1200 dpi TIFF，8728×3935、8586×6671、9196×6652 px | `59cb19f24f7e`、`40b18dfa54a1`、`77dcd9e84961` |
| `Supplementary_Appendix_Annals_v2.1_2026-12-30.docx` | 补充附录，8 页，11 表（A1 至 A8） | `0d3f2d7bf22d` |
| `Supplementary_Table_A9_Annals_v2.docx` | 补充表 A9，1 页，16×5 表 | `390f67d625a6` |
| `STROBE_checklist_en_v2.1_Annals.docx` | STROBE 清单，4 页，7×3 与 35×5 两表 | `8e417d9c1837` |
| `UPLOAD_MANIFEST.json` | 13 件文件清单与哈希 | `8d07ef7e4de0` |

新增 4 个阶段 3 源文件：`Title_Page_Annals_v2.1_2026-12-30.md`（3,782 字节，SHA-256 `d5069d19…`）、`Cover_Letter_Annals_2026-12-30.md`（3,605 字节，SHA-256 `e40cb50e…`）、`Highlights_Annals_v2.1_2026-12-30.md`（309 字节，SHA-256 `31ed2e2d…`）、`Supplementary_Appendix_Annals_v2.1_2026-12-30.md`（32,428 字节、297 行，SHA-256 `0a22d236…`）。

补充附录来源与三处最小改动：以 `Appendix_en_v2_JOH.md`（32,440 字节，297 行，SHA-256 `f63fd829…`，未改）为源，仅改页首稿件与目标刊与日期（改为 Manuscript_en_v2.1_Annals.md、Annals of Epidemiology (Original article)、30 December 2026）、3 处 analysable 改 analyzable、Table A4 表注中内部路径一句改为指向公开分析仓库，其余逐字一致，行数仍为 297 行。原 `Appendix_en_v2_JOH.md` 页首残留旧目标刊 Journal of Occupational Health 与内部路径，直接入包会暴露旧刊标识，此次不改旧稿、另建 Annals 版解决。

## 二、单 Word 提交稿与元数据

- Annals 指南规定新投稿可用单一 Word 或 PDF 文件供评审，本包以 Gate A proof DOCX 为底稿，只重写 docProps/core.xml 的标题与主题（改为正式题名与 Annals of Epidemiology Original Article v2.1 submission manuscript），其余压缩包条目逐字节一致，正文段落、3 张表与 3 幅内嵌图与 proof 逐项一致。作者元数据为空，无修订痕迹与批注。连续行号 2 至 451，22 页。
- 主稿保留 v2.1 的 Declarations（含 CRediT 两位作者、AI 声明、数据可得性仓库链接）。Annals 为 single anonymized review（审稿人匿名），作者信息可见，无需去标识化，另佩 Title Page 供编辑部元数据与署名。

## 三、Cover Letter 与 Highlights

- Cover Letter 1 页 525 词（Word 统计），含 Annals Aims & Scope 原文两句（Population based methods to describe health and disease and their determinants 与 Assessments of local and state public health data and programs using epidemiologic methods），按公开与二手数据政策写清 (i) 数据集适用性与 (ii) 关键数据复杂性与处理（290 份缓存响应、42 类死因至 37 类可分析、4 类空表、药物过量 PMR 2020 至 2023 年为空、24 与 23 组及 18 个匹配行业组、CPS 在业人群分母与未公布标准人口、六种预设定义与叶层与高信息子集与闭合审计与 NCHS 尺度比较），并披露 JOEM-26-12945 于 2026-12-29 编辑初筛退稿与改写增量，不写资助与作者声明与推荐审稿人。
- Highlights 4 条，字符数（含空格）78、68、67、70，均不超过 85：第 1 条 PMR 与率在 27.6% 配对上分类不一致，第 2 条中位 Spearman 相关 0.255 与 0.193，第 3 条匹配死因率为 NCHS 的 2.5 至 7.6 倍，第 4 条两种指标与置信区间与分母应一并报告。

## 四、表、图、补充附录、Table A9 与 STROBE

- Table 1 至 Table 3 由 v2.1 稿 Markdown 生成可编辑 Word 表，逐格回比一致，共 137 个非空单元格（60 与 21 与 56），表题表注与表体各 1 页。Table 2 与 Table 3 的列宽与左对齐沿用源表对齐。
- Figure 1 至 Figure 3 为 figures_joem_1200 源 TIFF 原样复制，哈希一致，1200 dpi，均高于 Annals 线图 1000 dpi 门槛。
- 补充附录 8 页 11 表覆盖 A1 至 A8，表体单元格与源稿一致。Table A9 DOCX 为 16×5 表且与 Markdown 逐格一致，含 4628.8 对 750.5 与 6.17 与 17e7c38f 溯源句。STROBE DOCX 两表 7×3 与 35×5，Reported 31 与 N/A 3 与适用子项 31/31 = 100.0%，与 STROBE v2.1 源稿一致，无作者标识词。

## 五、核验结果

1. 构建：`_src/round020_noms/retreat_r05/build_annals_v2_1_submission_package.py` 一次构建，元数据 `submission_package_annals_v2_1_build_meta.json`，源稿哈希未变。
2. 机器核验：`verify_submission_package_annals_v2_1.py` 256 项断言 0 失败 PASS，结果 `verify_submission_package_annals_v2_1_result.json`。覆盖冻结源哈希、清单与 13 件文件哈希、单 Word 稿与 Gate A proof 的 zip 条目与文本与表与图一致性、Title Page 与 Cover Letter 关键字段与禁用词、Highlights 字数、3 表 137 格与 Markdown 逐格一致、3 图哈希与 1200 dpi 与像素尺寸、附录 11 表与无旧刊与无内部路径与无中文、Table A9 逐格、STROBE 两表与身份词 0 命中、Word 导出页数、4 个新 md 无全角分号与无中文破折号与无电话。
3. 文本门禁：`gate_text` 对 4 个新 md 与投稿包 10 件 docx（含主稿）共 14 件全部 FAIL 0 / WARN 0，`writing-gate` 13 件 PASS、STROBE DOCX 为 PASS_WITH_WARN（AI 率 60.8 low，无阻断项），`writing_check` 4 个新 md 全部通过（破折号 0 分号 0 AI 腔无），日志存 `_src/round020_noms/retreat_r05/logs/`，汇总 `package_gates_annals_v2_1_summary.json`。
4. 版式目检：Word 导出 PDF 后，110 dpi 渲染并 read_image 逐页看 Title Page 1 页、Cover Letter 1 页、Highlights 1 页、Table 1 与 2 与 3、Appendix 第 1 至 2 页、Table A9、STROBE 第 1 页。首轮发现 Title Page 排至 2 页、Table A9 表头 NOMS/NCHS 断行，调整 Title Page 字号与边距至 1 页、加宽 Table A9 末列后重渲复看 PASS。
5. 新规文件维护：`论证链自检.md`（34,209 字节，SHA-256 `7aef1f55…`）与 `AI使用记录.md`（15,736 字节，SHA-256 `12bd344a…`）已更新，两件 writing_check 通过、gate_text FAIL 0 / WARN 0，`verify_new_rule_files_r05_20261230.py` 84 项断言 0 失败 PASS。writing-gate 对两件运行记为既有 process_residue 过程用语（论证链 3 处、AI使用记录 2 处，与门 C 记录按文件用途豁免一致，未新增）。
6. 本记录门禁：writing_check 通过，gate_text FAIL 0 / WARN 0，writing-gate PASS（无阻断项无警告项）。

## 六、边界与下一步

未改 `Manuscript_en_v2.1_Annals.md`（SHA-256 `c5cfb555…` 未变）、`Manuscript_en_v2_Annals.md`（`4cec157d…` 未变）、Gate A proof DOCX 与 PDF、STROBE v2.1 源稿、Table A9 源稿、Appendix_en_v2_JOH.md、原始数据与阶段 2 结果、数字对账、门 A 至门 C 记录、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-05 保持未完成。

下一步写阶段 6 投稿就绪检查记录，含 Annals Aims & Scope 逐条对应、退稿返修意见库第四节 10 项退稿风险自查与 R-05 读者群补问、在投锁与台账复核、投稿系统与材料分栏与文件命名（Elsevier Editorial Manager）、全链门禁汇总与 AI 披露条款直读，并把新增 Annals 附录与投稿包记录补同步公开仓库后匿名回读，随后按 Editorial Manager 流程提交，拿稿号立即上锁、记投稿台账、追加 PROGRESS.md 并同步看板 T-0086。
