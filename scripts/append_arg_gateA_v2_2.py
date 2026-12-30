# -*- coding: utf-8 -*-
"""Append the R-05 v2.2 Gate A entry to 论证链自检.md only."""
import hashlib
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
arg = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-职业死亡测量审计\论证链自检.md")
t = arg.read_text(encoding="utf-8")
line = ("- 阶段 5 审改进展（2026-12-31，门 A v2.2）：写 `门A_逐页目检记录_en_v2.2_Annals_2026-12-31.md`（8,250 字节、43 行、"
        "SHA-256 0e30294c…），生成 `GateA_proof_Manuscript_en_v2.2_Annals.docx`（2,878,133 字节、SHA-256 b034cd2e…）与 `.pdf`"
        "（22 页、586,789 字节、SHA-256 bd3ce830…），构建脚本 `_src/round020_noms/retreat_r05/build_gate_a_proof_en_v2_2_Annals.py`"
        "（由 v2.1 构建脚本经 `make_gate_a_v2_2.py` 派生并新增单一作者措辞核验项），核验脚本 `verify_gate_a_proof_en_v2_2_Annals.py`"
        "（28 项断言 0 失败 PASS，结果 `verify_gate_a_proof_en_v2_2_Annals_result.json`），渲染脚本 `render_gate_a_pages_annals_v2_2.py`。"
        "版式 A4 与 2.54 cm 边距与 Times New Roman 12 pt 与正文和参考文献和图注双倍行距与三线表单倍行距、连续行号 2 至 450 共 449 个"
        "（CRediT 行不再换行，第 113 行之后行号较 v2.1 前移 1 行）、页脚 Page X of 22 每页 1 次，3 表 137 个非空单元格与 v2.2 Markdown "
        "逐格一致且表题表注同页，3 幅英文图位于第 19 至 21 页且嵌入字节与 figures_joem_1200 源 PNG 一致，22 页内容锚点命中，"
        "v2.2 单一作者措辞全部在位（Competing interests 的 The author declares、CRediT 仅 Chengxuan Wang 十项贡献、AI 声明 "
        "The author used 与 The author takes full responsibility、Acknowledgements 的 The author thanks），旧复数表述与 Weihua Yang "
        "清零，模板与旧刊标记 0 命中，PDF 文本中文 0 字符，DOCX 核心作者为空且无修订批注。全部 22 页 110 dpi 渲染并拼 11 张两页版图"
        "后用 read_image 逐页看完结论 PASS，无溢出、无跨页断表、无表注图注分离。门 A 记录 writing_check 通过（4,569 字，破折号 0 "
        "分号 0 省略号 0 AI 腔无）、gate_text FAIL 0 / WARN 0、writing-gate PASS（AI 率 56.5 low，防御性命中 2 非阻断，AI 腔 0）。"
        "未改 `Manuscript_en_v2.2_Annals.md`（37,720 字节、SHA-256 d1754a63… 未变）、`Manuscript_en_v2.1_Annals.md`（c5cfb555… 未变）、"
        "`Manuscript_en_v2_Annals.md`（4cec157d… 未变）、STROBE v2 与 v2.1 与 v2.2、数字对账、Table A9、v1 JOEM 稿、原始数据与阶段 2 结果、"
        "图件源数据、Gate A v2.1 校样、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未建 v2.2 投稿包，未投稿未上锁，"
        "R-05 保持未完成。下一步重建 投稿包_Annals_v2.2 并核验。")
if "门A_逐页目检记录_en_v2.2_Annals" not in t:
    t = t.rstrip("\n") + "\n" + line + "\n"
    arg.write_text(t, encoding="utf-8", newline="\n")
    print("updated", arg.name, len(t.encode("utf-8")), hashlib.sha256(t.encode("utf-8")).hexdigest())
else:
    print("skip", arg.name, "(already recorded)")
