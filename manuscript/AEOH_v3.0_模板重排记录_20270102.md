# AEOH v3.0 模板重排记录（R-10 第③步第三段）

> 日期：2027-01-02 ｜ 车道：退稿处理车道 R-10 ｜ 目标刊：Archives of Environmental & Occupational Health（Taylor & Francis，SCIE，订阅 0 APC）
> 新版手册已读（2026-12-30）：本轮重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md 第二至五节。

## 一、依据与版式

- AEOH 官方 Instructions for authors 2027-01-02 直读写明 format-free submission（格式自由投稿），Full-Length 不超过 4,000 词（含摘要，参考文献不计），200 词非结构摘要，标题不超过 75 字符（见 目标刊推荐_改投_R-10_三问终选定刊_AEOH_20270102.md）。
- 本轮按 T&F 格式自由投稿要求生成内部校样 Gate A proof，只做排版与结构校验，不改正文任何词、数字、标点与表格单元格。
- 版式：A4，2.54 cm 四边距，Times New Roman 12 pt，正文与参考文献与图注双倍行距，三线表内单倍行距，左侧连续行号 2 至 398，页脚 Page X of 21，表与图注与补充材料前分页，Figure 1 至 3 内嵌在对应图注前。

## 二、输入与输出

- 源稿：`Manuscript_en_v3.0_AEOH.md`，205 行，32,607 字节，SHA-256 `db5adb1c5aa2136c0bbd5c8f07ff545b8547e953dc02471fff4d5a22dec62491`，构建前后未变。
- 校样 DOCX：`GateA_proof_Manuscript_en_v3.0_AEOH.docx`，2,876,946 字节，SHA-256 `f43af760907e5eed3162ba7998f40bc33749a2084bf15bb283fbb6c1a7319408`。
- 校样 PDF：`GateA_proof_Manuscript_en_v3.0_AEOH.pdf`，578,091 字节，SHA-256 `273cb5807ff2069347ab1acb96b40dfc0bfad4b95e38568041f884733c7781aa`，21 页，Word 统计 4,517 词。
- 构建脚本：`_src/round020_noms/retreat_r10/build_gate_a_proof_en_v3.0_AEOH.py`，元数据 `gate_a_proof_en_v3.0_AEOH_meta.json`。
- 独立核验脚本：`_src/round020_noms/retreat_r10/verify_gate_a_proof_en_v3.0_AEOH.py`，结果 `verify_gate_a_proof_en_v3.0_AEOH_result.json`。

## 三、结构与核验结果

- 结构：7 个一级标题与 6 个二级标题齐备，Abstract 与 Introduction 至 Conclusions 与 Declarations 与 References 与 Tables 与 Figure legends 与 Supplementary material 按序，3 表 3 图 31 条参考文献。
- 表格：3 张三线表，维度 3×20、3×7、8×7，137 个非空单元格，与源 Markdown 逐格一致。
- 图件：3 幅内嵌图与 `figures_joem_1200` 源 PNG 逐字节一致，分别位于第 18、19、20 页各 1 幅。
- 文本核对：构建脚本 99 项必需字符串 99/99 命中，22 项禁用串 22/22 无命中，覆盖摘要与结果关键值、4 条 AEOH 本刊自引与全部声明。
- 独立核验：30 项断言 0 失败 PASS，含 A4 页面、页脚页码每页恰一次、连续行号 2 至 398、DOCX 作者元数据为空、无修订与批注、无中文文本、单一作者 CRediT、源稿哈希未变。
- 文档门禁：本记录 writing_check 通过，gate_text FAIL 0 与 WARN 0。

## 四、边界与下一步

- 未改 `Manuscript_en_v3.0_AEOH.md` 与 v2.2 稿与 Annals 投稿包与原始数据与公开仓库与投稿锁与投稿台账与 A 车道与 PROGRESS.md，未投稿未上锁，R-10 保持未完成。
- 下一步：写 AEOH v3.0 投稿前检查记录，并做门 A 逐页目检（21 页）、门 B 三家不同厂商复评、门 C 与 paper_quality_gate，随后公开仓库同步与投稿包终检。
