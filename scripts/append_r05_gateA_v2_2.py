# -*- coding: utf-8 -*-
"""Append R-05 v2.2 Gate A record updates to the progress files."""
import hashlib
import sys
from datetime import datetime
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
WS = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
ROOT = WS / "论文流水线"
S3 = ROOT / "阶段3-B-职业死亡测量审计"
now = datetime.now().strftime("%Y-%m-%d %H:%M")

arg = S3 / "论证链自检.md"
ai = S3 / "AI使用记录.md"
rec = S3 / "退稿处理记录_R-05_20261230.md"
pool = ROOT / "退稿处理任务池.md"
prog = ROOT / "退稿处理车道进度.md"

# 1) 论证链自检.md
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
if "门 A v2.2" not in t:
    t = t.rstrip("\n") + "\n" + line + "\n"
    arg.write_text(t, encoding="utf-8", newline="\n")
    print("updated", arg.name, len(t.encode("utf-8")), hashlib.sha256(t.encode("utf-8")).hexdigest())
else:
    print("skip", arg.name, "(already recorded)")

# 2) AI使用记录.md
t = ai.read_text(encoding="utf-8")
row = ("| v2.2 门 A 校样与逐页目检（Annals of Epidemiology 标准） | DeepSeek Harness 代理，Python 3.14 脚本 make_gate_a_v2_2.py 与 "
       "build_gate_a_proof_en_v2_2_Annals.py 与 render_gate_a_pages_annals_v2_2.py 与 verify_gate_a_proof_en_v2_2_Annals.py | "
       "以冻结 Manuscript_en_v2.2_Annals.md 为源生成 GateA_proof_Manuscript_en_v2.2_Annals.docx（2,878,133 字节 b034cd2e…）与 "
       ".pdf（22 页 586,789 字节 bd3ce830…），110 dpi 渲染 22 页拼 11 张两页版图逐页目检，写 门A_逐页目检记录_en_v2.2_Annals_2026-12-31.md"
       "（8,250 字节 0e30294c…） | 核验 28 项断言 0 失败 PASS，22 页逐页 read_image 目检版式 PASS，单一作者措辞在位且旧复数表述与 "
       "Weihua Yang 清零，源稿 SHA-256 未变，记录 writing_check 通过，gate_text FAIL 0 / WARN 0，writing-gate PASS（AI 率 56.5 low） | "
       "是，GateA_proof_Manuscript_en_v2.2_Annals 校样与门 A 记录 |\n")
if "v2.2 门 A 校样与逐页目检" not in t:
    t = t.rstrip("\n") + "\n" + row
    ai.write_text(t, encoding="utf-8", newline="\n")
    print("updated", ai.name, len(t.encode("utf-8")), hashlib.sha256(t.encode("utf-8")).hexdigest())
else:
    print("skip", ai.name, "(already recorded)")

# 3) 退稿处理记录_R-05
t = rec.read_text(encoding="utf-8")
sec = f"""## 二十二、第③步单一作者署名同步第三项 Gate A v2.2 校样与逐页目检（{now}）

按 2026-12-30 新版手册强制重读令重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md 后，对 Annals of Epidemiology v2.2 单一作者稿重出门 A 校样并逐页目检。

- 源稿：`Manuscript_en_v2.2_Annals.md`（213 行、37,720 字节、SHA-256 `d1754a63ff693455dfca6cf0477d3b0df7d3e83a764936212220eb498342411a`，构建前后未变）。
- 校样：`GateA_proof_Manuscript_en_v2.2_Annals.docx`（2,878,133 字节、SHA-256 `b034cd2efbb36716664c0bc151e65010b97132f1ed03db844a2081b05f81d38c`）与 `.pdf`（22 页、586,789 字节、SHA-256 `bd3ce8306a6152a33c47b43dcd2c31550d9a38bd5d39eda7fc5c86be97e02e17`）。版式仍为 A4、2.54 cm 边距、Times New Roman 12 pt、正文与参考文献与图注双倍行距、三线表单倍行距、页脚 Page X of 22，连续行号 2 至 450 共 449 个（CRediT 行不再换行，第 113 行之后行号较 v2.1 前移 1 行）。3 表 137 个非空单元格与 Markdown 逐格一致，3 幅英文图位于第 19 至 21 页且嵌入字节与 `figures_joem_1200` 源 PNG 一致。
- 构建与核验：`_src/round020_noms/retreat_r05/make_gate_a_v2_2.py` 与 `build_gate_a_proof_en_v2_2_Annals.py`（117 项文本检查与 29 项缺项检查全部通过，元数据 `gate_a_proof_en_v2_2_Annals_meta.json`），`render_gate_a_pages_annals_v2_2.py` 输出 `gate_a_pages_annals_v2_2` 22 张单页与 11 张两页版图，`verify_gate_a_proof_en_v2_2_Annals.py` 28 项断言 0 失败 PASS（结果 `verify_gate_a_proof_en_v2_2_Annals_result.json`）。
- 目检：22 页全部 read_image 逐页看完，第 12 页 Competing interests 单数句与 CRediT 仅列 Chengxuan Wang 十项贡献，第 13 页 AI 声明 The author used 与 The author takes full responsibility 及 Acknowledgements 单数句在位，Weihua Yang 与旧复数表述清零，无溢出、无跨页断表、无表注图注分离。记录 `门A_逐页目检记录_en_v2.2_Annals_2026-12-31.md`（8,250 字节、43 行、SHA-256 `0e30294c…`），writing_check 通过、gate_text FAIL 0 / WARN 0、writing-gate PASS（AI 率 56.5 low）。
- 边界与下一步：未改 v2.2 与 v2.1 与 v2 稿、STROBE v2 与 v2.1 与 v2.2、数字对账、Table A9、v1 JOEM 稿、原始数据与阶段 2 结果、图件源数据、Gate A v2.1 校样、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未建 v2.2 投稿包，未投稿未上锁，R-05 保持未完成。下一步重建 投稿包_Annals_v2.2 并核验。
"""
if "二十二、第③步单一作者署名同步第三项" not in t:
    t = t.rstrip("\n") + "\n\n" + sec
    rec.write_text(t, encoding="utf-8", newline="\n")
    print("updated", rec.name, len(t.encode("utf-8")), hashlib.sha256(t.encode("utf-8")).hexdigest())
else:
    print("skip", rec.name, "(already recorded)")

# 4) task pool R-05 note
t = pool.read_text(encoding="utf-8")
note = (f" **{now} 第③步单一作者署名同步第三项完成：重出 Gate A v2.2 校样并逐页目检。"
        "写 门A_逐页目检记录_en_v2.2_Annals_2026-12-31.md（8,250 字节、0e30294c…），生成 GateA_proof_Manuscript_en_v2.2_Annals.docx"
        "（2,878,133 字节、b034cd2e…）与 .pdf（22 页、586,789 字节、bd3ce830…），连续行号 2 至 450 共 449 个，3 表 137 单元格逐格一致，"
        "3 图位于 p19 至 p21，verify 28 项断言 0 失败 PASS，22 页 110 dpi 逐页 read_image 目检 PASS，单一作者措辞在位、Weihua Yang 与旧复数表述清零。"
        "门 A 记录 writing_check 通过、gate_text FAIL 0 / WARN 0、writing-gate PASS（AI 率 56.5 low）。未改 Manuscript_en_v2.2_Annals.md"
        "（37,720 字节、d1754a63… 未变）与下游大件、公开仓库、投稿锁与投稿台账、A 车道文件，未建 v2.2 投稿包，未投稿未上锁，R-05 保持未完成。"
        "下一步重建 投稿包_Annals_v2.2 并核验。**")
marker_pool = "- [ ] R-05 JOEM-26-12945 退稿"
lines = t.splitlines()
idx = None
for i, l in enumerate(lines):
    if l.startswith(marker_pool):
        idx = i
        break
assert idx is not None, "R-05 line not found"
assert "第③步单一作者署名同步第三项完成" not in lines[idx], "already appended"
lines[idx] = lines[idx].rstrip() + note
t = "\n".join(lines) + ("\n" if t.endswith("\n") else "")
pool.write_text(t, encoding="utf-8", newline="\n")
print("updated", pool.name, len(t.encode("utf-8")), hashlib.sha256(t.encode("utf-8")).hexdigest())

# 5) progress file
t = prog.read_text(encoding="utf-8")
pl = (f"- {now} ｜ 新版手册已读（2026-12-30）｜ 退稿处理车道 R-05 推进：完整重读 00_运行手册.md 第十节与第十二节及 "
      "论文逻辑与AI使用自检_20261230.md。首项未完成 R-01 投稿入口仍为外部阻塞（看板 T-0163 在案，按不无限重试原则未复测），"
      "推进 R-05 第③步单一作者署名同步第三项（Annals of Epidemiology 标准）：按 2026-12-30 用户令（四）重出门 A v2.2 校样并逐页目检。"
      "写 _src/round020_noms/retreat_r05/make_gate_a_v2_2.py 与 build_gate_a_proof_en_v2_2_Annals.py（由 v2.1 构建脚本派生并新增单一作者措辞核验项）"
      "与 render_gate_a_pages_annals_v2_2.py 与 verify_gate_a_proof_en_v2_2_Annals.py，生成 GateA_proof_Manuscript_en_v2.2_Annals.docx"
      "（2,878,133 字节、SHA-256 b034cd2e…）与 .pdf（22 页、586,789 字节、SHA-256 bd3ce830…），源稿 Manuscript_en_v2.2_Annals.md"
      "（37,720 字节、d1754a63…）未变。版式 A4 与 2.54 cm 边距与 Times New Roman 12 pt 与双倍行距与三线表单倍行距，连续行号 2 至 450 共 449 个"
      "（CRediT 行不再换行，第 113 行之后行号较 v2.1 前移 1 行），页脚 Page X of 22 每页 1 次，3 表 137 个非空单元格与 v2.2 Markdown 逐格一致，"
      "3 幅英文图位于第 19 至 21 页且嵌入字节与 figures_joem_1200 源 PNG 一致，22 页内容锚点命中，单一作者措辞全部在位"
      "（The author declares no competing interests、CRediT 仅 Chengxuan Wang 十项贡献、The author used 与 The author takes full responsibility、"
      "The author thanks），Weihua Yang 与旧复数表述清零。verify_gate_a_proof_en_v2_2_Annals.py 28 项断言 0 失败 PASS，22 页 110 dpi "
      "渲染并拼 11 张两页版图后全部 read_image 逐页看完，版式 PASS。写 门A_逐页目检记录_en_v2.2_Annals_2026-12-31.md（8,250 字节、43 行、"
      "SHA-256 0e30294c…），writing_check 通过（4,569 字，破折号 0 分号 0 省略号 0 AI 腔无）、gate_text FAIL 0 / WARN 0、writing-gate PASS"
      "（AI 率 56.5 low，防御性命中 2 非阻断，AI 腔 0）。按新规同步 论证链自检.md 与 AI使用记录.md 并写退稿处理记录第二十二节与任务池 R-05 子条。"
      "未改 Manuscript_en_v2.2_Annals.md（d1754a63… 未变）与 v2.1 与 v2 稿、STROBE v2 与 v2.1 与 v2.2、数字对账、Table A9、v1 JOEM 稿、"
      "原始数据与阶段 2 结果、图件源数据、Gate A v2.1 校样、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未建 v2.2 投稿包，"
      "未投稿未上锁，R-05 保持未完成。下一步重建 投稿包_Annals_v2.2 并核验，随后公开仓库同步 v2.2 并匿名回读，最后按 Elsevier Editorial Manager "
      "重新投稿并上锁。")
if t.endswith("\n\n"):
    t = t.rstrip("\n") + "\n" + pl + "\n"
elif t.endswith("\n"):
    t = t + pl + "\n"
else:
    t = t + "\n" + pl + "\n"
prog.write_text(t, encoding="utf-8", newline="\n")
print("updated", prog.name, len(t.encode("utf-8")), hashlib.sha256(t.encode("utf-8")).hexdigest())
print("done at", now)
