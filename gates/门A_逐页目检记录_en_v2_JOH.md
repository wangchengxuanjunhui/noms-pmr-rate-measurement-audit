# Gate A 逐页目检记录 · Manuscript_en_v2_JOH.md 与 Appendix_en_v2_JOH.md

> 日期：2026-12-27 ｜ 方法：`_src/round020_noms/stage3/build_gate_a_proof_v2.py` 生成 A4 Word 校样并经 Word COM 导出 PDF；`render_gate_a_pages_v2.py` 以 110 dpi 渲染全部页面为 PNG，逐页 `read_image` 目检。
> 主稿：`GateA_proof_Manuscript_en_v2_JOH.pdf` 12 页（206,550 字节，SHA-256 `6b91ecbf750a1b692c1ea130f8fb7bdd82ea923c5d6c30051a39d217235bf030`；DOCX 56,068 字节，SHA-256 `56fd1eeb3d1391db4ea5fdf6032f085726507638dcfade544f50b2915a1ebb64`）。
> 附录：`GateA_proof_Appendix_en_v2_JOH.pdf` 9 页（495,881 字节，SHA-256 `486efa73df712cb9230eb32deb776919fbc6a8e7e0d212db9457021a74fdd8ad`；DOCX 63,615 字节，SHA-256 `2c2d0afc24dcd150e0a6369b928fc038339c227e89ed893c5eb34bd93ebd6189`）。
> PDF 文本抽取核对：主稿 61/61，附录 21/21；无占位符、TODO、反引号残留（`_src/round020_noms/stage3/gate_a_proof_v2_meta.json`）。
> 最终校样在修正 Supplementary material 的 v2 文件名与 Appendix 首页 Manuscript 文件名后重建，并重新渲染检查第 12 页与附录第 1 页；其余页面文本无改动。

## 主稿逐页目检（12 页）

| PDF 页 | 内容 | 目检结果 |
|---:|---|---|
| 1 | 标题页、作者/单位/通讯、Word count 3,963、Display items、Abstract（242 词）、Keywords | PASS。标题、邮箱、ORCID 完整；摘要四段与关键词无截断；无溢出或重叠。 |
| 2 | Key points（133 词）、Introduction 前两段与第三段开头 | PASS。Key points 三段标题与词数符合 JOH；正文单栏、行距正常；引用编号清晰。 |
| 3 | Introduction 末段、Methods（Study design; Cause categories） | PASS。2023 年 50 州与 DC、2020/2021 覆盖说明完整；“Housewife” 标注为 platform label；available-case 句自然续页。 |
| 4 | Methods（Metrics and definitions; Statistical measurement; all-cause composition check 开头） | PASS。定义 A–F、固定阈值说明、Wilson 与 bootstrap 说明、平均秩/四分位、identity 说明均清晰；无越界。 |
| 5 | Methods 末段、Results 开头、Table 1 上半 | PASS。Robustness 与 Python 说明完整；Table 1 三列正常；cluster bootstrap 句在正文；无单元格溢出。 |
| 6 | Table 1 续与 Note、Rank agreement、Table 2 | PASS。Table 1 续页表头正确；随机期望 sentence 与 Table 2 完整；Table 2 六行定义均在页内。 |
| 7 | Table 3 与 Note、Definition sensitivity and robustness | PASS。Table 3 八列较紧但可读；Note 说明 tie rank；B 方向与 33/66 说明完整；无重叠/裁剪。 |
| 8 | All-cause mortality composition 与 age adjustment、Data closure、Discussion 开头 | PASS。identity 措辞、p 值 nominal 说明、闭合数值与 045 gap 完整；无越界。 |
| 9 | Discussion 主体（机制、实践含义、平台问题、国际可迁移性） | PASS。段落完整；ref [23] 已不在 healthy-worker 句；transferability 段完整；无重复或防御性套话。 |
| 10 | Discussion 末段、Conclusions、Conflict of interest、Data availability、Study funding、Ethics approval、Acknowledgements | PASS。全部声明齐备；GitHub URL 与 NIOSH URL 换行完整；无截断。 |
| 11 | Author contributions、Use of AI、References 1–16 | PASS。AI 披露具体；Vancouver 编号与悬挂缩进正常；DOI 完整。 |
| 12 | References 17–27、Figure legends 1–3、Supplementary material（v2 文件名） | PASS。文献 17–27 与三条图注完整；Supplementary material 已为 Appendix_en_v2_JOH.md / STROBE_checklist_en_v2_JOH.md；无图缺失。 |

## 附录逐页目检（9 页）

| PDF 页 | 内容 | 目检结果 |
|---:|---|---|
| 1 | 附录标题（Manuscript_en_v2_JOH.md）、说明、Table A1（001–025） | PASS。标题与文件名已为 v2；表头与列宽正常；长死因名换行不截断。 |
| 2 | Table A1 续（026–045）与 Note、Table A2（001–011） | PASS。Table A1 表头重复；排除原因清晰；A2 列头与数值完整。 |
| 3 | Table A2 续（012–041）与 Note、Table A3 表头 | PASS。表头重复；37 类死因完整；A3 表头在页末、表格次页续，无内容丢失。 |
| 4 | Table A3 全部、Table A4 上半 | PASS。A3 六定义 11 行完整；A3 Note 标明 F 为 cross-universe benchmark；A4 行高较大但可读。 |
| 5 | Table A4 续与 Note、Table A5 标题、A5.1、A5.2 标题 | PASS。A4 Note 含随机期望与 cluster bootstrap；A5 标题改为 All-cause composition check；A5.1 四行完整。 |
| 6 | A5.2 续（22 个职业组）与 Note、Table A6 开头 | PASS。表头重复；22 行完整；A6 开头正常。 |
| 7 | Table A6 续、Excluded causes、Special labels、Note、Table A7 开头 | PASS。闭合审计与排除清单完整；A7 跨页前表头完整。 |
| 8 | Table A7 续（020–045）与 Note、Table A8 开头（001–013） | PASS。表头重复；pooled 行与破折号正确；A8 开始正常。 |
| 9 | Table A8 续（011–045）与 Note | PASS。38 类合计率对照完整；045/002 CI overlap 为 No；页末自然留白。 |

## 结论

- 主稿 12 页、附录 9 页共 21 页逐页目检全部 PASS；未发现表格吞正文、表头错位、符号/表格溢出、图片缺失、文本重叠或截断。
- 已知但不构成缺陷：Table 1 跨 5–6 页、附录 Table A4 的“Other result”列行高较大；分页表头由 Word 重复，内容完整。
- 校样由源 Markdown 直接转换，未改动任何数字、词句或表格单元格；源文件与产物 SHA-256 见 `gate_a_proof_v2_meta.json`。本记录对应最终 `Manuscript_en_v2_JOH.md` 与 `Appendix_en_v2_JOH.md`。
