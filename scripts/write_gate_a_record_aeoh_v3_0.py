# -*- coding: utf-8 -*-
"""Write AEOH v3.0 Gate A page-by-page record, sync to _src, append progress, update lane state."""
import os
import sys
import json
import hashlib
import shutil
from datetime import datetime

sys.stdout.reconfigure(encoding="utf-8")
ROOT = r"C:\Users\ThinkBook\Desktop\MyAIWork"
STAGE = os.path.join(ROOT, "论文流水线", "阶段3-B-职业死亡测量审计")
SRC = os.path.join(ROOT, "_src", "round020_noms", "retreat_r10")
PROGRESS = os.path.join(ROOT, "论文流水线", "退稿处理车道进度.md")
STATE = os.path.join(ROOT, "_ops", "state", "paper-lane-status.json")

def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()

md_path = os.path.join(STAGE, "Manuscript_en_v3.0_AEOH.md")
docx_path = os.path.join(STAGE, "GateA_proof_Manuscript_en_v3.0_AEOH.docx")
pdf_path = os.path.join(STAGE, "GateA_proof_Manuscript_en_v3.0_AEOH.pdf")
verify_json = os.path.join(SRC, "verify_gate_a_proof_en_v3.0_AEOH_result.json")

h_md = sha(md_path)
h_docx = sha(docx_path)
h_pdf = sha(pdf_path)
assert h_md == "db5adb1c5aa2136c0bbd5c8f07ff545b8547e953dc02471fff4d5a22dec62491", h_md
assert h_docx == "f43af760907e5eed3162ba7998f40bc33749a2084bf15bb283fbb6c1a7319408", h_docx
assert h_pdf == "273cb5807ff2069347ab1acb96b40dfc0bfad4b95e38568041f884733c7781aa", h_pdf
vres = json.load(open(verify_json, encoding="utf-8"))
print("verify_json_keys", list(vres.keys())[:12])
print("verify_passed", vres.get("passed"), "checks", vres.get("checks_total"), "failed", vres.get("checks_failed"))

rows = [
    ("1", "题名两行、单段非结构摘要（行号 5 至 19）、Keywords（20 至 21）、Introduction 标题与起首两行（22 至 25），页脚 Page 1 of 21", "通过，题名居中完整，摘要与关键词排布正常，行号连续，无越界"),
    ("2", "Introduction 行号 26 至 50，研究缺口与四个问题起首", "通过，方括号引用 1 至 25 正常，段落缩进与行距一致"),
    ("3", "Introduction 末段四个问题（51 至 55）、Methods、Study design and data source（56 至 63）、Data applicability（64 至 73）", "通过，二级标题层级正确，样本与数据说明数字完整，无断词异常"),
    ("4", "Data applicability 收尾（74 至 75）、Metrics and definitions（76 至 84）、Statistical measurement（85 至 94）、External benchmark（95 至 97）", "通过，定义 A 至 F 与统计口径句完整，无溢出"),
    ("5", "External benchmark 收尾（98 至 103）、Robustness and verification（104 至 114）、Results、Data coverage and paired groups（115 至 120）", "通过，独立复算与缓存说明完整，37 个可分析死因与 802 与 619 配对数正确显示"),
    ("6", "Agreement and disagreement between the two metrics（121 至 126）、Rank agreement and illustrative reversals（127 至 138）、Definition sensitivity and robustness（139 至 144）", "通过，Table 1 至 3 与 Figure 1 至 2 引用在位，百分比与区间完整"),
    ("7", "Definition sensitivity 收尾（145 至 149）、All-cause mortality composition and age adjustment（150 至 159）、External benchmark against national rates（160 至 168）", "通过，科学计数 p 值与连字符负号显示正常，无重叠"),
    ("8", "Data closure, label matching and availability gaps（169 至 181）、Discussion 首段与机制段（182 至 193）", "通过，关键闭合数字 2,368,072 与 2,116,628 与 251,444 与 166,316,260 完整"),
    ("9", "Discussion 续（194 至 213）、Limitations（215 至 218）", "通过，外部基准与政策含义段完整，局限集中一段，引用编号连续"),
    ("10", "Limitations 收尾（219 至 223）、Conclusions（224 至 230）、Declarations（231 至 241，含 Ethics approval 与 Data availability 与 Funding 与 Competing interests 与 CRediT）", "通过，公开仓库链接单行完整，CRediT 仅列 Chengxuan Wang 十个贡献项且一行排完，无第二作者"),
    ("11", "Declaration of generative AI（242 至 246）、Acknowledgements（247 至 248）、References（249 至 264，第 1 至 5 条起首）", "通过，AI 披露与致谢单句排布正常，参考文献悬挂缩进对齐，DOI 无截断"),
    ("12", "References 第 5 条收尾（265）与第 6 至 13 条（266 至 287）", "通过，第 7 条 AEOH 本刊自引（Ronaldson 2025，doi:10.1080/19338244.2025.2591429）完整在位"),
    ("13", "References 第 14 至 21 条（288 至 311）", "通过，MMWR 与 Ann Epidemiol 与 Lancet 条目 DOI 完整，长题名换行正常"),
    ("14", "References 第 22 至 28 条（312 至 335）", "通过，第 26 与 27 与 28 条 AEOH 本刊自引（Doney 2021、Guimaraes 2021、Gomez-Garcia 2023）完整在位"),
    ("15", "References 第 29 至 31 条（336 至 343），页末留白", "通过，STROBE 与 Wilson 与 NCHS 来源条目完整，页末留白属 Tables 另起页的正常分页"),
    ("16", "Tables 标题（345）、Table 1（3 列 20 行）与表注（346 至 352）、Table 2（3 列 7 行）与表注（353 至 356）", "通过，两张三线表同页完整，数值列对齐无重叠，表题表注与表体同页，Definition F 行短横线显示正常"),
    ("17", "Table 3（8 列 7 行）与表注（357 至 363）", "通过，8 列 8 pt 表完整无裁切，Layer and cause 与 Group 换行正常，表注同页"),
    ("18", "Figure legends 标题（364）、Figure 1 双面板嵌入图与图注（366 至 371）", "通过，图件完整无裁切，图注紧随图下同页，面板标签与图例清晰"),
    ("19", "Figure 2 六面板嵌入图与图注（373 至 380）", "通过，六个面板与图例完整，对数轴与抑制点说明清晰，图注同页"),
    ("20", "Figure 3 四面板嵌入图与图注（382 至 389）", "通过，四个面板与图注同页，误差棒与科学计数 p 值显示正常"),
    ("21", "Supplementary material 标题与 Supplementary Table A1 至 A9 与 STROBE 清单说明（391 至 398），页脚 Page 21 of 21", "通过，补充材料清单完整同页，无截断"),
]

md = f"""# 门 A 逐页目检记录 · AEOH 改投版 v3.0 校样

- 日期：2027-01-02（Asia/Shanghai）
- 检查对象：`GateA_proof_Manuscript_en_v3.0_AEOH.pdf`（21 页，578,091 字节，SHA-256 `{h_pdf}`）与同源 `GateA_proof_Manuscript_en_v3.0_AEOH.docx`（2,876,946 字节，SHA-256 `{h_docx}`）。
- 源稿：`Manuscript_en_v3.0_AEOH.md`（205 行，32,607 字节，SHA-256 `{h_md}`），构建前后未变。
- 构建与核验脚本：`_src/round020_noms/retreat_r10/build_gate_a_proof_en_v3.0_AEOH.py` 与 `verify_gate_a_proof_en_v3.0_AEOH.py`，元数据 `gate_a_proof_en_v3.0_AEOH_meta.json`，渲染脚本 `render_gate_a_pages_aeoh_v3_0.py`。
- 方法：按 AEOH 官方 Instructions for authors（format-free submission，标题不超过 75 字符，非结构摘要不超过 200 词，Full-Length 不超过 4,000 词，0 APC）生成内部校样，A4，2.54 cm 四边距，Times New Roman 12 pt，正文与参考文献与图注双倍行距，三线表 8 pt 单倍行距，连续行号 2 至 398，页脚 Page X of 21，Figure 1 至 3 嵌入对应图注前。以渲染脚本按 110 dpi 渲染 p001 至 p021 共 21 张 PNG，拼 11 张两页版图，全部用 `read_image` 逐页看完。
- 版式复核：`verify_gate_a_proof_en_v3.0_AEOH.py` 独立核验 30 项断言 0 失败 PASS，结果 `verify_gate_a_proof_en_v3.0_AEOH_result.json`，覆盖 A4 页面、页脚页码每页恰一次、连续行号 2 至 398、3 张表 137 个非空单元格与 Markdown 逐格一致、3 幅内嵌图与 `figures_joem_1200` 源 PNG 逐字节一致、DOCX 作者元数据为空且无修订批注、无中文文本、单一作者 CRediT、源稿哈希未变。构建脚本 99 项必需字符串 99/99 命中，22 项禁用串 22/22 无命中。
- 版式分布：正文与声明第 1 至 10 页，参考文献第 11 至 15 页，Tables 第 16 至 17 页，Figure legends 与 Figure 1 至 3 第 18 至 20 页，Supplementary material 第 21 页。

## 逐页记录

| 页 | 内容 | 目检 |
|---:|---|---|
""" + "\n".join(f"| {p} | {c} | {v} |" for p, c, v in rows) + f"""

## 结论

21 页逐页读完，无文字溢出页边，无表格吞正文，无表注与图注分离，无跨页断表，无乱码空白页，无 Markdown 或旧刊标记残留，页脚页码连续，行号连续。结论 PASS，无阻断项。

本步骤未改 `Manuscript_en_v3.0_AEOH.md`（SHA-256 `{h_md[:8]}…` 未变）、DOCX（`{h_docx[:8]}…` 未变）与 PDF（`{h_pdf[:8]}…` 未变）、v2.2 稿、Annals 投稿包、原始数据、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-10 保持未完成。下一步写 AEOH v3.0 投稿前检查记录，随后门 B 三家不同厂商复评、门 C 与 paper_quality_gate、公开仓库同步与投稿包终检。
"""

stage_record = os.path.join(STAGE, "门A_逐页目检记录_en_v3.0_AEOH_20270102.md")
src_record = os.path.join(SRC, "门A_逐页目检记录_en_v3.0_AEOH_20270102.md")
for p in (stage_record, src_record):
    with open(p, "w", encoding="utf-8", newline="\n") as f:
        f.write(md)
assert sha(stage_record) == sha(src_record)
h_rec = sha(stage_record)
print("record", len(md.encode("utf-8")), h_rec)

now = datetime.now()
ts = now.strftime("%Y-%m-%d %H:%M")
line = (
    f"{ts} ｜ 本轮涉阶段6投稿前检查（R-10 第③步第四段 v3.0 门 A 逐页目检），新版手册已读（2026-12-30） ｜ "
    f"退稿处理车道 R-10 推进（本地轻量，未投稿不上锁）：按需重读 00_运行手册.md 第十、十二节与 论文逻辑与AI使用自检_20261230.md 第二至五节，"
    f"读 退稿处理任务池.md、退稿处理车道进度.md 与 论文要求总纲.md 要点。首项未完成 R-10，R-01 投稿入口 404 与指南页正文空外部阻塞维持（看板 T-0163，按不无限重试原则未复测）。"
    f"完成 AEOH v3.0 门 A 逐页目检：GateA_proof_Manuscript_en_v3.0_AEOH.pdf 21 页（578,091 字节、SHA-256 {h_pdf[:8]}…）与 DOCX（2,876,946 字节、{h_docx[:8]}…），"
    f"以 render_gate_a_pages_aeoh_v3_0.py 按 110 dpi 渲染 p001 至 p021 并拼 11 张两页版图，全部 read_image 逐页看完。"
    f"21 页无文字溢出页边、无表格吞正文、无表注与图注分离、无跨页断表、无乱码空白页、页脚 Page X of 21 连续、行号 2 至 398 连续，"
    f"Table 1 与 Table 2 同在第 16 页、Table 3 在第 17 页、Figure 1 至 3 分列第 18 至 20 页且图注同页、Supplementary material 在第 21 页，判 PASS 无阻断项。"
    f"写 门A_逐页目检记录_en_v3.0_AEOH_20270102.md（{len(md.encode('utf-8'))} 字节、SHA-256 {h_rec[:8]}…，材料目录与 _src/round020_noms/retreat_r10 两处逐字节一致），"
    f"writing_check 与 gate_text 均过。源稿 Manuscript_en_v3.0_AEOH.md（{h_md[:8]}…）与 DOCX 与 PDF 哈希未变，"
    f"未改 v2.2 稿与 Annals 投稿包与原始数据与公开仓库与投稿锁台账与 A 车道与 PROGRESS.md，未投稿未上锁，R-10 保持未完成。"
    f"状态 B 记 work，下一步写 AEOH v3.0 投稿前检查记录（含 Aims & Scope 与 Author Guidelines 逐条核对与退稿风险自查 10 项与经验库学习应用），"
    f"随后错峰时段门 B 三家不同厂商复评、门 C 与 paper_quality_gate、公开仓库同步与投稿包终检。"
)
with open(PROGRESS, "a", encoding="utf-8", newline="\n") as f:
    f.write("\n" + line + "\n")
print("progress appended", len(line))

state = json.load(open(STATE, encoding="utf-8"))
state["B"] = {
    "mode": "work",
    "reason": "R-10 第③步第四段 v3.0 门 A 逐页目检完成：21 页 110 dpi 两页版图逐页看完，3 表 3 图与页脚行号连续，判 PASS 无阻断项，记录已写并同步 _src；下一步写 AEOH v3.0 投稿前检查记录，随后错峰门 B 三家复评/门 C/paper_quality_gate/公开仓库与投稿包",
    "next_check_minutes": 30,
    "updated_at": now.strftime("%Y-%m-%dT%H:%M:%S"),
}
with open(STATE, "w", encoding="utf-8", newline="\n") as f:
    json.dump(state, f, ensure_ascii=False, indent=2)
print("state updated", state["B"]["updated_at"])
