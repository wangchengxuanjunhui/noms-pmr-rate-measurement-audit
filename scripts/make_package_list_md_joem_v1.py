# -*- coding: utf-8 -*-
"""Render 投稿包_JOEM_v1_清单.md from the machine manifest 投稿包清单_JOEM_v1.json."""
import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
STAGE3 = BASE / "论文流水线" / "阶段3-B-职业死亡测量审计"
PKG = STAGE3 / "投稿包_JOEM_v1"
MAN = json.loads((PKG / "投稿包清单_JOEM_v1.json").read_text(encoding="utf-8"))
OUT = STAGE3 / "投稿包_JOEM_v1_清单.md"

pages = {
    "JOEM_Submission_Manuscript_v1.pdf": 12,
    "JOEM_Title_Page_v1.pdf": 1,
    "JOEM_Clinical_Relevance_v1.pdf": 1,
    "JOEM_Table1_v1.pdf": 1,
    "JOEM_Table2_v1.pdf": 1,
    "JOEM_Table3_v1.pdf": 1,
    "JOEM_Appendix_SDC2_v1_1.pdf": 8,
    "JOEM_STROBE_SDC1_v1_1.pdf": 3,
    "Cover_Letter_JOEM_v1.pdf": 1,
}

lines = []
lines.append("# 投稿包清单 · Journal of Occupational and Environmental Medicine v1")
lines.append("")
lines.append("> 日期：2026-12-27 ｜ 项目：阶段3-B-职业死亡测量审计（B-22，美国 NOMS 2023 职业死亡 PMR 与年龄调整死亡率分歧测量审计）｜ 目标刊：Journal of Occupational and Environmental Medicine（Lippincott Williams & Wilkins 代表 American College of Occupational and Environmental Medicine，ISSN 1076-2752，eISSN 1536-5948，SCIE、MEDLINE/PUBMED、SCOPUS 等，Ovid 官方期刊页 2026-12-27 显示 Impact Factor 1.4、Ranking 341/443，JCR Q4 与中科院医学 4 区为二手待核，非 Top 待核，投稿不收费，订阅路线 0 APC，官方称平均首决 3 周以内）｜ 文章类型：Original Article ｜ 状态：投稿包已就绪，待按 Editorial Manager 流程以订阅路线提交，尚未投稿、未上锁、未记投稿台账。")
lines.append("")
lines.append("目录：`论文流水线/阶段3-B-职业死亡测量审计/投稿包_JOEM_v1/`")
lines.append("")
lines.append("机器可读清单：`投稿包清单_JOEM_v1.json`（%d 个文件的字节数与 SHA-256，以及冻结源稿哈希、图件元数据）。" % MAN["file_count"])
lines.append("")
lines.append("## 一、文件清单")
lines.append("")
lines.append("| 编号 | 文件 | 角色 | 字节 | SHA-256 |")
lines.append("|---:|---|---|---:|---|")
for i, f in enumerate(MAN["files"], 1):
    role = f["role"].replace("|", "/")
    if f["file"].endswith(".pdf"):
        role += "，%d 页" % pages.get(f["file"], 0)
    lines.append("| %d | `%s` | %s | %s | `%s` |" % (
        i, f["file"], role, format(f["bytes"], ","), f["sha256"]))
lines.append("")
lines.append("## 二、冻结源稿（未改动）")
lines.append("")
lines.append("| 源稿 | SHA-256 |")
lines.append("|---|---|")
for k, v in MAN["sources"].items():
    lines.append("| `%s` | `%s` |" % (k, v["sha256"]))
lines.append("")
lines.append("## 三、图件说明（JOEM 1200 dpi 线图要求）")
lines.append("")
lines.append("- JOEM 作者须知 Digital Artwork Guideline Checklist 要求 Diagrams, drawings, graphs, and other line art 为矢量或至少 1200 dpi，TIFF、EPS 或 MS Office 格式，单文件上传且不嵌入正文。")
lines.append("- 原 `figures/` 下 600 dpi PNG/TIFF 为冻结成果，未改动。本包使用 `figures_joem_1200/` 下同源同版式重渲染的 1200 dpi 版本（脚本 `论文流水线/_src/round020_noms/stage3/make_figures_noms_joem1200.py`，输入为冻结的 Stage 2 面板与结果文件，Figure1 至 3 的 `*_source.csv` 与 `figures/` 下对应文件逐字节一致）。")
lines.append("- 上传用 `Figure1.tif`、`Figure2.tif`、`Figure3.tif`（1200 dpi，宽 8728、8586、9196 px），同名 PNG 仅作预览，不用于上传。")
lines.append("")
lines.append("## 四、上传顺序建议（JOEM Editorial Manager，订阅路线）")
lines.append("")
lines.append("1. Cover Letter：`Cover_Letter_JOEM_v1.pdf`（1 页）。")
lines.append("2. Title Page：`JOEM_Title_Page_v1.docx`（或同名 PDF，1 页，唯一含作者信息的文件，审稿人不可见）。")
lines.append("3. Full manuscript：`JOEM_Submission_Manuscript_v1.docx`（或同名 PDF，12 页，盲化，含 Structured Abstract、Keywords、Learning Outcomes、正文、Limitations、References、Figure legends 与 SDC 清单）。")
lines.append("4. Clinical Relevance：`JOEM_Clinical_Relevance_v1.docx`（43 词，单独文件）。")
lines.append("5. Tables：`JOEM_Table1_v1.docx`、`JOEM_Table2_v1.docx`、`JOEM_Table3_v1.docx`（各自独立 Word 表格文件）。")
lines.append("6. Figures：`Figure1.tif`、`Figure2.tif`、`Figure3.tif`（1200 dpi TIFF，按 Figure 1 至 3 顺序上传并填 Caption）。")
lines.append("7. SDC 1：`JOEM_STROBE_SDC1_v1_1.pdf`（3 页，或同名 docx）。")
lines.append("8. SDC 2：`JOEM_Appendix_SDC2_v1_1.pdf`（8 页，或同名 docx）。")
lines.append("9. 系统字段：Original Article，作者 Chengxuan Wang（Corresponding Author），单位 School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China，工作邮箱 16263597@cumt.edu.cn，ORCID 0009-0002-9609-2968，无基金，无利益冲突，伦理不适用（公开聚合数据），AI 使用按 Title Page 原文披露，订阅路线不选 OA，印刷彩图转黑白。")
lines.append("10. 正文数字与结构以 `verify_joem_v1_result.json`（269 项通过）、`verify_strobe_joem_v1_1.json`（46 项通过）与 `verify_submission_package_joem_v1.json`（140 项通过）为准，本刊自引 5 条为文献 11、21 至 24（DOI 已核实）。")
OUT.write_text("\n".join(lines) + "\n", encoding="utf-8")
print(str(OUT), OUT.stat().st_size)
