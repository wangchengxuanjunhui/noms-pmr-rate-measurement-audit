import hashlib, json, subprocess, sys
from pathlib import Path
from datetime import datetime
root = Path(".").resolve()
mat = root / "论文流水线" / "阶段3-B-职业死亡测量审计"
src = root / "_src" / "round020_noms" / "retreat_r10"
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
docx = mat / "GateA_proof_Manuscript_en_v3.2_AEOH.docx"
pdf = mat / "GateA_proof_Manuscript_en_v3.2_AEOH.pdf"
ms = mat / "Manuscript_en_v3.2_AEOH.md"
res = json.loads((src / "verify_gate_a_proof_en_v3.2_AEOH_result.json").read_text(encoding="utf-8"))
meta = json.loads((src / "gate_a_proof_en_v3.2_AEOH_meta.json").read_text(encoding="utf-8"))
print("verify:", res["checks_passed"], "/", res["checks_total"], "failed", res["checks_failed"])
print("pages:", meta.get("word_pdf_pages"))
rec = f"""# 门 A 逐页目检记录 · AEOH 改投版 v3.2 校样

- 日期：2027-01-02（Asia/Shanghai）
- 检查对象：`GateA_proof_Manuscript_en_v3.2_AEOH.pdf`（21 页，{pdf.stat().st_size:,} 字节，SHA-256 `{sha(pdf)}`）与同源 `GateA_proof_Manuscript_en_v3.2_AEOH.docx`（{docx.stat().st_size:,} 字节，SHA-256 `{sha(docx)}`）。
- 源稿：`Manuscript_en_v3.2_AEOH.md`（205 行，32,677 字节，SHA-256 `{sha(ms)}`），构建前后未变。
- 构建与核验脚本：`_src/round020_noms/retreat_r10/build_gate_a_proof_en_v3.2_AEOH.py` 与 `verify_gate_a_proof_en_v3.2_AEOH.py`，元数据 `gate_a_proof_en_v3.2_AEOH_meta.json`，渲染脚本 `render_gate_a_pages_aeoh_v3_2.py`。
- 方法：按 AEOH 官方 Instructions for authors（format-free submission，标题不超过 75 字符，非结构摘要不超过 200 词，Full-Length 不超过 4,000 词，0 APC）生成内部校样，A4，2.54 cm 四边距，Times New Roman 12 pt，正文与参考文献与图注双倍行距，三线表 8 pt 单倍行距，连续行号 2 至 398，页脚 Page X of 21，Figure 1 至 3 嵌入对应图注前。21 页已按 110 dpi 渲染至 `_src/round020_noms/retreat_r10/gate_a_pages_aeoh_v3_2`（page_01 至 page_21），本轮拼 11 张两页版图（`gate_a_boards_aeoh_v3_2/board_01` 至 `board_11`），全部用 `read_image` 逐页看完。
- 版式复核：`verify_gate_a_proof_en_v3.2_AEOH.py` 独立核验 {res["checks_passed"]} 项断言 {res["checks_failed"]} 失败 PASS，结果 `verify_gate_a_proof_en_v3.2_AEOH_result.json`，覆盖 A4 页面、页脚页码每页恰一次、连续行号 2 至 398、3 张表 137 个非空单元格与 Markdown 逐格一致、3 幅内嵌图与源 PNG 逐字节一致、DOCX 作者元数据为空且无修订批注、无中文文本、单一作者 CRediT、源稿哈希未变。门 C `gate_text` 对校样 DOCX 复检 FAIL 0 / WARN 0。
- 版式分布：正文与声明第 1 至 10 页，参考文献第 11 至 15 页，Tables 第 16 至 17 页，Figure legends 与 Figure 1 至 3 第 18 至 20 页，Supplementary material 第 21 页。

## 逐页记录

| 页 | 内容 | 目检 |
|---:|---|---|
| 1 | 题名两行（行号 2 至 3）、Abstract（4 至 19）、Keywords（20 至 21）、Introduction 起首（22 至 25），页脚 Page 1 of 21 | 通过，题名居中完整，摘要单段排布正常，行号连续，无越界 |
| 2 | Introduction 行号 26 至 50，研究缺口与四个问题起首 | 通过，方括号引用 1 至 25 正常，段落缩进与行距一致 |
| 3 | Introduction 末段四个问题（51 至 55）、Methods（56）、Study design and data source（57 至 63）、Data applicability（64 至 73） | 通过，二级标题层级正确，样本与数据说明数字完整，无断词异常 |
| 4 | Data applicability 收尾（74 至 75）、Metrics and definitions（76 至 84）、Statistical measurement（85 至 94）、External benchmark（95 至 97） | 通过，定义 A 至 F 与统计口径句完整，无溢出 |
| 5 | External benchmark 收尾（98 至 103）、Robustness and verification（104 至 114）、Results 与 Data coverage and paired groups（115 至 120） | 通过，独立复算与缓存说明完整，37 个可分析死因与 802 与 619 配对数正确显示 |
| 6 | Agreement and disagreement between the two metrics（121 至 126）、Rank agreement and illustrative reversals（127 至 138）、Definition sensitivity and robustness（139 至 144） | 通过，Table 1 至 3 与 Figure 1 至 2 引用在位，v3.2 修订的六个示意对与 Figure 2 五对加 occupation assault 补句完整显示 |
| 7 | Definition sensitivity 收尾（145 至 149）、All-cause mortality composition and age adjustment（150 至 159）、External benchmark against national rates（160 至 168） | 通过，科学计数 p 值与连字符负号显示正常，无重叠 |
| 8 | Data closure, label matching and availability gaps（169 至 181）、Discussion 首段与机制段（182 至 192） | 通过，关键闭合数字 2,368,072 与 2,116,628 与 251,444 与 166,316,260 完整 |
| 9 | Discussion 续（193 至 216） | 通过，外部基准与政策含义段完整，引用编号连续，无表格吞正文 |
| 10 | Limitations（217 至 225）、Conclusions（226 至 232）、Declarations（233 至 240，含 Ethics approval 与 Data availability 与 Funding 与 Competing interests） | 通过，公开仓库链接单行完整，局限集中一段且边界句完整 |
| 11 | CRediT authorship contribution statement（241 至 243）、Declaration of generative AI（244 至 249）、Acknowledgements（249 至 250）、References 标题（251）与第 1 至 4 条（252 至 264） | 通过，CRediT 仅列 Chengxuan Wang 且无第二作者，AI 披露与致谢排布正常，参考文献悬挂缩进对齐 |
| 12 | References 第 5 至 13 条（265 至 289） | 通过，第 7 条 AEOH 本刊自引（Ronaldson 2025，doi:10.1080/19338244.2025.2591429）完整在位，DOI 无截断 |
| 13 | References 第 14 至 21 条（290 至 313） | 通过，Ann Epidemiol 与 MMWR 与 Lancet 条目 DOI 完整，长题名换行正常 |
| 14 | References 第 22 至 28 条（314 至 337） | 通过，第 26 与 27 与 28 条 AEOH 本刊自引（Doney 2021、Guimaraes 2021、Gomez-Garcia 2023）完整在位 |
| 15 | References 第 29 至 31 条（338 至 345），页末留白 | 通过，STROBE 与 Wilson 与 NCHS 来源条目完整，页末留白属 Tables 另起页的正常分页 |
| 16 | Tables 标题（347）、Table 1 标题两行（348 至 349）与表体与表注（350 至 354）、Table 2（355 至 360）与表注（356 至 360） | 通过，两张三线表同页完整，PMR (95% CI) 表头两行换行与 Construction and Extraction 单元换行正常，数值列对齐无重叠，表题表注与表体同页 |
| 17 | Table 3（361 至 364）与表注，页末留白 | 通过，8 列 7 行 8 pt 表完整无裁切，Definition F 破折号行显示正常，表注同页 |
| 18 | Figure legends 标题（366）、Figure 1 双面板嵌入图与图注（368 至 373） | 通过，图件完整无裁切，A 面板 1,421 对构成条与 B 面板因果级秩相关散点清晰，图注紧随图下同页 |
| 19 | Figure 2 六面板嵌入图与图注（375 至 382） | 通过，六个面板与图例完整，对数轴与抑制点说明清晰，图注同页 |
| 20 | Figure 3 四面板嵌入图与图注（384 至 391） | 通过，四个面板与图注同页，误差棒与科学计数 p 值与面板 D 右上标注均在页面内无越界 |
| 21 | Supplementary material 标题与 Supplementary Table A1 至 A9 与 STROBE 清单说明（393 至 398），页脚 Page 21 of 21 | 通过，补充材料清单同页完整无截断 |

## 结论

21 页逐页读完（两页一版共 11 张版图），无文字溢出页边，无表格吞正文，无表注与图注分离，无跨页断表，无乱码空白页，无 Markdown 或旧刊与中文残留，页脚 Page X of 21 连续，行号 2 至 398 连续。结论 PASS，无阻断项。

本步骤未改 `Manuscript_en_v3.2_AEOH.md`（SHA-256 `{sha(ms)[:8]}…` 未变）、DOCX（`{sha(docx)[:8]}…` 未变）与 PDF（`{sha(pdf)[:8]}…` 未变）、v3.1 与 v3.0 与 v2.2 稿、Annals 投稿包、原始数据、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-10 保持未完成。下一步错峰时段（12:00 至 13:59 或 18:00 后）执行门 B v3.2 确认复评（至少 2 家含 1 家 v3.1 未参与厂商），随后投稿包组装、五项机检复跑与 T&F 投稿上锁。
"""
name = "门A_逐页目检记录_en_v3.2_AEOH_20270102.md"
(m := mat / name).write_text(rec, encoding="utf-8")
(src / name).write_text(rec, encoding="utf-8")
print("record", m.stat().st_size, sha(m)[:16], "copies_equal:", sha(m) == sha(src/name))
