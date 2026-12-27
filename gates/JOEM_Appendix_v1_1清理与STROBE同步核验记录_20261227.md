# JOEM Appendix v1.1 清理与 STROBE v1.1 同步核验记录

> 日期：2026-12-27 ｜ 对象：阶段3-B-职业死亡测量审计（B-22 移交稿，美国 NOMS 2023 职业死亡 PMR 与年龄调整死亡率分歧测量审计，JOEM v1）｜ 目标期刊：Journal of Occupational and Environmental Medicine（Original Article）｜ 状态：内部路径清理与 STROBE 引用同步完成，重建件通过文本表格与锚点核验，门 A 变更页目检通过，未投稿

## 一、改动范围与冻结源哈希

以 18:05 冻结的 `Appendix_en_v1_JOEM.md`（32,481 字节，297 行，SHA-256 56bf7fba1e347da6761c854abd2366cb2d34ca8b0c752884e5f2ac2af014d205）与 `STROBE_checklist_en_v1_JOEM.md`（16,013 字节，58 行，SHA-256 aae071e485eca5e1ca2b66b0089f1f94302792afeccc7a76c34231b25ee91c57）为源，生成 v1.1 两个源文件，v1 原文件保持冻结未改。

- `Appendix_en_v1_1_JOEM.md`，32,472 字节，297 行，SHA-256 f53fe8412bc2be04a4c5944df9598df4e50bc308aec5784714c8c4e0b4227525。仅第 137 行改写一处，即 Table A4 的 Note 末段原句含内部工作目录与 Stage 2 结果文件名，改为 “Full definitions and assertions are documented in the public analysis repository (see Data Availability Statement).” 其余 296 行逐字一致。
- `STROBE_checklist_en_v1_1_JOEM.md`，16,019 字节，58 行，SHA-256 b3dec43fcd36acb611d018d1d55697fdec4f1b6f84b89bd49c9e30189b3b3a5e。仅第 3、54、58 行将 Appendix 源文件名引用由 `Appendix_en_v1_JOEM.md` 改为 `Appendix_en_v1_1_JOEM.md`，共 3 处，其余 55 行逐字一致，34 个子项与状态未改。

## 二、重建 Word 与 PDF 及核验

以 `build_joem_sdc_v1_1.py` 调用 18:05 的构建函数，对两份 v1.1 源稿重建 Word 与 PDF：

- `JOEM_Appendix_SDC2_v1_1.docx`，64,906 字节，SHA-256 a70310e40b88840bb8462470db8c734500889eb456fa31695afba68768fc5626，与 `JOEM_Appendix_SDC2_v1_1.pdf`，8 页，480,725 字节，SHA-256 a646e1850824f53b635dc644a7d4beffe852c755029018f30704e6910a75d357。11 张表维度与源稿一致，依次为 43×8、38×14、12×8、13×6、5×8、23×10、12×3、11×7、3×3、31×9、39×6。
- `JOEM_STROBE_SDC1_v1_1.docx`，44,991 字节，SHA-256 d96b09561bcdc7c5f46efd8a1f8e368b057a90cc7b67a95a4d5e3d53b2f4a2ac，与 `JOEM_STROBE_SDC1_v1_1.pdf`，3 页，231,857 字节，SHA-256 01947f417fd422520891542694527168d92f2f37296888d291c549bfec4a15ab。2 张表维度为 35×5 与 5×3。

核验结果全部通过：Appendix 正文 23 行在 PDF 文本层无缺失，11 张表 1,955 个单元格全部命中。STROBE 正文 9 行无缺失，2 张表 190 个单元格全部命中。两份 PDF 文本中无中文汉字、无 `阶段2-B-职业死亡测量审计`、`results_stage2.json`、`verify_stage2_result.json` 等内部标识，无 markdown 语法残留。源稿构建前后 SHA-256 一致，v1 两份源稿哈希未变。元数据存 `_src/round020_noms/a_lane_stage6_20261227/joem_v1_1/build_joem_sdc_v1_1_meta.json`。

## 三、STROBE 锚点同步核验

以 `verify_strobe_joem_v1_1.py` 对 `STROBE_checklist_en_v1_1_JOEM.md` 重跑核验，46 项断言 46 通过 0 失败，结果存 `_src/round020_noms/a_lane_stage6_20261227/joem_v1_1/verify_strobe_joem_v1_1.json`。要点如下：

- 清单 34 个子项按 1a 至 22 顺序齐全，Reported 33 条，N/A 1 条即 6b，Partial 0 与 Pending 0，适用子项覆盖 33/33 等于 100%，全部子项 33/34 等于 97.1%。
- 全部 Lx 与 Lx–Ly 行锚点在 `Manuscript_en_v1_JOEM.md` 162 行与 `Title_Page_JOEM.md` 45 行范围内，33 条关键词锚点全部命中，Appendix Table A1 至 A8 全部存在。
- 主稿 26 条文献连续编号且首现顺序连续，JOEM 本刊自引为文献 11、21、22、23、24 共 5 条，JOH 自引 0 条，STROBE 为文献 25，Wilson 为文献 26。
- 摘要 133 词且四标题齐全，Learning Outcomes 3 条 bullet，关键词 6 个，主稿伦理句、Title Page 基金、数据仓库链接与 AI 披露齐全。
- 清单中 Appendix 源文件名引用 3 处全部指向 `Appendix_en_v1_1_JOEM.md`，无旧文件名残留。Appendix v1.1 无内部路径。Appendix 与 STROBE 的 v1 源文件哈希与 18:05 记录一致。

## 四、门 A 变更页目检

以 `render_v1_1_pages.py` 按 110 dpi 将两份重建 PDF 渲染为 11 张页面 PNG，存放于 `阶段3-B-职业死亡测量审计/joem_v1_1_pages/`，索引 `render_index.json`。整页 PDF 文本层与 v1 逐页比对显示，其余 8 页文本完全一致，仅 Appendix 第 4 页与 STROBE 第 1 页与第 3 页文本存在差异。对上述 3 张变更页用 read_image 逐页目检：

- Appendix 第 4 页：Table A4 11 行表体完整，Note 已显示为公开分析仓库与 Data Availability Statement 指引，无内部路径与中文残留，表下方 Table A5 标题与 A5.1 表完整，页脚 Page 4 of 8。
- STROBE 第 1 页：标题、日期与 Basis 行、Status 与 Study design 段、子项表 1a 至 12a 完整，头部 Appendix 文件名为 `Appendix_en_v1_1_JOEM.md`，页脚 Page 1 of 3。
- STROBE 第 3 页：Summary 表 35×5 与 Reported 33、Partial 0、Pending 0、N/A 1 一致，覆盖率行与 Revision note 显示 `Appendix_en_v1_1_JOEM.md`，页脚 Page 3 of 3。

三页均无文字溢出页边、无表格吞正文、无跨页截断、无乱码、无 markdown 残留。

## 五、未改项与下一步

未改 `Manuscript_en_v1_JOEM.md`、`Title_Page_JOEM.md`、`Clinical_Relevance_JOEM.md`、`Table1_JOEM.md` 至 `Table3_JOEM.md`、`Appendix_en_v1_JOEM.md`、`STROBE_checklist_en_v1_JOEM.md`、JOEM v1 投稿 Word 与 PDF、JOH 版稿件与门禁记录、figures（三张 1200 dpi TIFF 图件）、公开仓库、投稿台账与在投锁，未投稿，未上锁，未推飞书。

下一步：按 JOEM Information for Authors 重做三家不同厂商的门 B 对抗审稿与复评 P0 清零、门 C 机械检查与数字对账，制作 JOEM 版 Cover Letter 与投稿包，复核最新在投锁与投稿台账后经 Editorial Manager 以订阅路线提交。
