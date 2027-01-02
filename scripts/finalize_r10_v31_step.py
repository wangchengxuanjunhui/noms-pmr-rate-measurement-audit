# -*- coding: utf-8 -*-
"""Finalize R-10 v3.1 step: records, progress, task pool, lane status."""
import hashlib
import json
import re
import shutil
import sys
from datetime import datetime
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
S3 = ROOT / "论文流水线" / "阶段3-B-职业死亡测量审计"
SRC = ROOT / "_src" / "round020_noms" / "retreat_r10"
PIPE = ROOT / "论文流水线"
NOW = datetime.now()
TS = NOW.strftime("%Y-%m-%d %H:%M")
TS_ISO = NOW.strftime("%Y-%m-%dT%H:%M:%S")

def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()

def sz(p):
    return Path(p).stat().st_size

V30 = S3 / "Manuscript_en_v3.0_AEOH.md"
V31 = S3 / "Manuscript_en_v3.1_AEOH.md"
NUM31 = S3 / "数字对账_en_v3.1_AEOH_20270102.md"
STB31 = S3 / "STROBE_checklist_en_v3.1_AEOH.md"
DOCX = S3 / "GateA_proof_Manuscript_en_v3.1_AEOH.docx"
PDF = S3 / "GateA_proof_Manuscript_en_v3.1_AEOH.pdf"
REC = S3 / "修订记录_en_v3.1_AEOH_20270102.md"
PRE30 = S3 / "投稿前检查记录_AEOH_v3.0_20270102.md"
PRE31 = S3 / "投稿前检查记录_AEOH_v3.1_20270102.md"

# --- sanity checks on artifacts ---
assert sha(V30).startswith("db5adb1c") and sz(V30) == 32607
assert sha(V31) == "af14fa935506e21cfcdbfeda61953801bd8d2910f6f7a31e2ab9b93a8e62c080"
v31_sha = sha(V31)
num_sha, num_sz = sha(NUM31), sz(NUM31)
stb_sha, stb_sz = sha(STB31), sz(STB31)
docx_sha, docx_sz = sha(DOCX), sz(DOCX)
pdf_sha, pdf_sz = sha(PDF), sz(PDF)

# verify proof PDF page count and DOCX body text via python-docx
import fitz
pdf_doc = fitz.open(str(PDF))
assert len(pdf_doc) == 21, len(pdf_doc)
from docx import Document
doc = Document(str(DOCX))
all_paras = "\n".join(p.text for p in doc.paragraphs)
for t in doc.tables:
    for row in t.rows:
        for cell in row.cells:
            all_paras += "\n" + cell.text
assert "Table 2 and Figure 2" in all_paras
assert "Table 3, Figure 3A" in all_paras
assert "Table 3 and Figure 2" not in all_paras
assert "Table 2, Figure 3A" not in all_paras
print("DOCX/PDF proof text and page checks OK")

# --- 1) revision record ---
rec = f"""# 修订记录 · Manuscript_en_v3.1_AEOH.md（R-10 第③步第五段，2027-01-02）

- 对象：退稿处理车道 R-10，阶段3-B-职业死亡测量审计，AEOH 改投稿。
- 触发：v3.0 投稿前检查记录第五节第 13 项 `check_table_citations.py` FAIL，主表首次引用顺序 [1, 3, 2]，Table 3 在 Table 2 前被引（Results L57 对 L59）。
- 修法：互换 Table 2 与 Table 3 的编号与表块次序。Table 2 改为 Illustrative cause-group pairs（原 Table 3，正文 L57 首次引用），Table 3 改为 Discordance under alternative classification definitions（原 Table 2，正文 L61 首次引用）。两表块均为 13 行，行号、字节数与全部数字内容不变，仅表题与两处正文表号改动。
- 产物：`Manuscript_en_v3.1_AEOH.md`（205 行，32,607 字节，SHA-256 `{v31_sha[:8]}…`），材料目录与 `_src/round020_noms/retreat_r10` 两处逐字节一致；修订脚本 `revise_en_v3.1_AEOH.py`，21 项断言 0 失败；v3.0 稿 SHA-256 `db5adb1c…` 未变。
- 复检一：`check_table_citations.py` 对阶段3目录最新稿 PASS，主表首次引用顺序 [1, 2, 3]，歧义表号 0 处。
- 复检二：`build_r10_v31_verify.py` 数字对账与 STROBE v3.1 重跑 108 项断言 0 失败。数字对账文档 `数字对账_en_v3.1_AEOH_20270102.md`（{num_sz:,} 字节，SHA-256 `{num_sha[:8]}…`）。STROBE 清单 `STROBE_checklist_en_v3.1_AEOH.md`（{stb_sz:,} 字节，SHA-256 `{stb_sha[:8]}…`），34 子项中 Reported 31、N/A 3、Partial 0、Pending 0，适用子项覆盖率 31/31=100.0%，33 个行锚点映射最小相似度 0.406，锚点警告 0；12e 说明中的定义敏感性表号同步改为 Table 3。
- 复检三：Gate A 校样 v3.1 重建为 `GateA_proof_Manuscript_en_v3.1_AEOH.docx`（{docx_sz:,} 字节，SHA-256 `{docx_sha[:8]}…`）与 `GateA_proof_Manuscript_en_v3.1_AEOH.pdf`（{pdf_sz:,} 字节，SHA-256 `{pdf_sha[:8]}…`，21 页），独立核验 30 项断言 0 失败；表页版式目检第 16 页（Table 1 与 Table 2 同页，8 列表格无裁切无重叠，表注完整）与第 17 页（Table 3 表头表注完整）PASS。页数 21 不变，其余页版式与 v3.0 一致。
- 未改：`Manuscript_en_v3.0_AEOH.md`、`Manuscript_en_v2.2_Annals.md`、阶段 2 原始结果、Annals 投稿包、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md。未投稿未上锁，R-10 保持未完成。
- 下一步：门 B 至少 3 家不同厂商独立对抗并复评 P0 清零（错峰时段执行），随后门 C、writing-gate、paper_quality_gate、公开仓库同步与投稿包终检。
"""
REC.write_bytes(rec.encode("utf-8"))
shutil.copy2(REC, SRC / REC.name)
print("wrote", REC.name, len(rec.encode("utf-8")), "sha", sha(REC)[:8])

# --- 2) precheck record v3.1 derived from v3.0 ---
lines = PRE30.read_text(encoding="utf-8").splitlines()
out = []
for ln in lines:
    s = ln
    if s.startswith("# 投稿前检查记录"):
        s = s.replace("v3.0 单一作者版", "v3.1 单一作者版")
    if s.startswith("> 对象：退稿处理车道 R-10"):
        s = ("> 对象：退稿处理车道 R-10，阶段3-B-职业死亡测量审计，稿件 "
             "`Manuscript_en_v3.1_AEOH.md`（205 行，32,607 字节，SHA-256 `af14fa93…`）。")
    if s.startswith("> 前置记录："):
        s = s.rstrip("。") + "、`修订记录_en_v3.1_AEOH_20270102.md`。"
    if s.startswith("| 主稿 |"):
        s = f"| 主稿 | Manuscript_en_v3.1_AEOH.md | 32,607 字节，SHA-256 `{v31_sha[:8]}` | 冻结，表引用顺序小修 |"
    if s.startswith("| Gate A proof DOCX |"):
        s = f"| Gate A proof DOCX | GateA_proof_Manuscript_en_v3.1_AEOH.docx | {docx_sz:,} 字节，SHA-256 `{docx_sha[:8]}` | 已重建 |"
    if s.startswith("| Gate A proof PDF |"):
        s = f"| Gate A proof PDF | GateA_proof_Manuscript_en_v3.1_AEOH.pdf | {pdf_sz:,} 字节，SHA-256 `{pdf_sha[:8]}`，21 页 | 已重建 |"
    if s.startswith("| 模板重排记录 |"):
        s = "| 模板重排记录 | AEOH_v3.0_模板重排记录_20270102.md 与 修订记录_en_v3.1_AEOH_20270102.md | 版式未变，v3.1 校样重建并独立核验 30 项 0 失败 | 完成 |"
    if s.startswith("| 门 A 逐页目检记录 |"):
        s = "| 门 A 逐页目检记录 | 门A_逐页目检记录_en_v3.0_AEOH_20270102.md 与 修订记录_en_v3.1_AEOH_20270102.md | v3.0 21 页 PASS，v3.1 第 16 与 17 页表页复检 PASS | PASS |"
    if s.startswith("| 数字对账 |"):
        s = f"| 数字对账 | 数字对账_en_v3.1_AEOH_20270102.md | {num_sz:,} 字节，SHA-256 `{num_sha[:8]}` | 108 项断言 0 失败 |"
    if s.startswith("| STROBE 清单 |"):
        s = f"| STROBE 清单 | STROBE_checklist_en_v3.1_AEOH.md | {stb_sz:,} 字节，SHA-256 `{stb_sha[:8]}` | Reported 31，N/A 3，Partial 0，Reported 覆盖率 31/31=100.0%，33/34=97.1% |"
    if s.startswith("| 维度 | 原文条目 | 稿件 v3.0 对应位置与内容 |"):
        s = s.replace("稿件 v3.0", "稿件 v3.1")
    if s.startswith("| 编号 | 官方要求 | v3.0 现状 |"):
        s = s.replace("v3.0 现状", "v3.1 现状")
    if s.startswith("| 10 | 参考文献 |"):
        s = s.replace("合规（表引用顺序另见第五节第 13 项 FAIL）", "合规（表引用顺序已随 v3.1 修正，见第五节第 13 项 PASS）")
    if s.startswith("| 11 | 作者信息与署名 |"):
        s = s.replace("v3.0 的 Title Page", "v3.1 的 Title Page")
    if s.startswith("| 13 | 表引用顺序与称谓机检 |"):
        s = ("| 13 | 表引用顺序与称谓机检 | PASS | v3.1 互换 Table 2 与 Table 3 编号与表块次序后，"
             "check_table_citations.py PASS，主表首次引用顺序 [1, 2, 3]，歧义表号 0 处，数字对账 108 项与 STROBE 31/31 重跑 0 失败 |")
    if s.startswith("3. 五个硬门槛机检状态："):
        s = ("3. 五个硬门槛机检状态：数字对账 PASS（108 项断言）。表引用顺序 PASS（v3.1 修订后复检 [1, 2, 3]）。"
             "匿名化与文档属性、作者与通讯邮箱、要求文档三项部分完成并列入第七节待办，全过前不投。")
    out.append(s)

txt = "\n".join(out) + "\n"
marker = "## 七、当前判定、阻断项与下一步"
idx = txt.index(marker)
tail = f"""{marker}

- 当前判定：v3.1 稿件内容与 AEOH scope 及全部直读硬项一致，表引用顺序小修完成并复检 PASS，数字对账 108 项与 STROBE 31/31 重跑 0 失败，Gate A 校样 v3.1 重建并独立核验 30 项 0 失败、第 16 与 17 页表页复检 PASS，创新性评估 36/40 已就绪。
- 投稿前未完成 5 项：① 门 B 至少 3 家不同厂商独立对抗并复评 P0 清零（外部模型调用安排错峰时段）。② 门 C 与 writing-gate。③ paper_quality_gate。④ 公开仓库同步与匿名回读。⑤ 投稿包（Title Page、Cover Letter、填报信息表、上传件）、AI使用记录与论证链自检 v3.1 同步与三项作者机检复跑。
- 结论：本轮不投。5 项全部 PASS 后才提交，拿稿号立即上锁并记投稿台账与 PROGRESS 与看板。
- 本轮未改 `Manuscript_en_v3.0_AEOH.md`（db5adb1c… 未变）、v2.2 稿、原始数据、公开仓库、投稿锁与投稿台账、A 车道与 PROGRESS.md，未投稿未上锁，R-10 保持未完成。
"""
txt = txt[:idx] + tail
PRE31.write_bytes(txt.encode("utf-8"))
shutil.copy2(PRE31, SRC / PRE31.name)
print("wrote", PRE31.name, len(txt.encode("utf-8")), "sha", sha(PRE31)[:8])

# --- 3) progress line ---
progress_line = (
    f"{TS} ｜ 本轮涉阶段6投稿前检查（R-10 第③步第五段 AEOH v3.1 表引用顺序小修与复检），新版手册已读（2026-12-30）｜ "
    f"退稿处理车道 R-10 推进（本地轻量，未投稿不上锁）：写 Manuscript_en_v3.1_AEOH.md（205 行、32,607 字节、SHA-256 {v31_sha[:8]}…），"
    "互换 Table 2 与 Table 3 编号与表块次序，两表块均 13 行，行号与数字零改动，21 项断言 0 失败；"
    "check_table_citations.py PASS（主表首次引用顺序 [1, 2, 3]，歧义表号 0 处）；"
    f"build_r10_v31_verify.py 数字对账 108 项断言 0 失败（{num_sz:,} 字节、{num_sha[:8]}…），"
    f"STROBE v3.1（{stb_sz:,} 字节、{stb_sha[:8]}…）Reported 31、N/A 3，覆盖率 31/31=100.0%，12e 表号同步 Table 3；"
    f"Gate A 校样 v3.1 重建 DOCX（{docx_sz:,} 字节、{docx_sha[:8]}…）与 PDF（{pdf_sz:,} 字节、{pdf_sha[:8]}…，21 页），"
    "独立核验 30 项 0 失败，第 16 与 17 页表页逐页目检 PASS；写 修订记录_en_v3.1_AEOH_20270102.md 与 投稿前检查记录_AEOH_v3.1_20270102.md；"
    "未改 v3.0 稿（db5adb1c… 未变）、v2.2 稿、原始数据、公开仓库、投稿锁与台账、A 车道与 PROGRESS.md，R-10 保持未完成；"
    "下一步错峰执行门 B 至少 3 家不同厂商独立复评 P0 清零，随后门 C、writing-gate、paper_quality_gate、公开仓库同步与投稿包终检。"
)
prog_p = PIPE / "退稿处理车道进度.md"
ptxt = prog_p.read_text(encoding="utf-8").rstrip("\n") + "\n\n" + progress_line + "\n"
prog_p.write_bytes(ptxt.encode("utf-8"))
print("progress appended")

# --- 4) task pool R-10 status line ---
pool_p = PIPE / "退稿处理任务池.md"
plines = pool_p.read_text(encoding="utf-8").splitlines()
anchor_idx = None
for i, l in enumerate(plines):
    if l.startswith(" **2027-01-02 09:26 状态"):
        anchor_idx = i
        break
assert anchor_idx is not None, "R-10 09:26 anchor not found"
pool_line = (
    f" **{TS} 状态（本轮涉阶段6投稿前检查（R-10 第③步第五段 AEOH v3.1 表引用顺序小修与复检），新版手册已读（2026-12-30））**："
    f"第③步第五段 v3.1 小修与复检完成，写 Manuscript_en_v3.1_AEOH.md（205 行、32,607 字节、SHA-256 {v31_sha[:8]}…），"
    "互换 Table 2（Illustrative cause-group pairs）与 Table 3（Discordance under alternative classification definitions）编号与表块次序，"
    "两表块均 13 行，行号、字节数与数字零改动，revise_en_v3.1_AEOH.py 21 项断言 0 失败；"
    "check_table_citations.py PASS（首次引用顺序 [1, 2, 3]，歧义表号 0 处）；"
    f"build_r10_v31_verify.py 数字对账 108 项断言 0 失败（数字对账_en_v3.1_AEOH_20270102.md、{num_sz:,} 字节、{num_sha[:8]}…），"
    f"STROBE_checklist_en_v3.1_AEOH.md（{stb_sz:,} 字节、{stb_sha[:8]}…）Reported 31、N/A 3、Partial 0、Pending 0，覆盖率 31/31=100.0%，33 锚点最小相似度 0.406、警告 0，12e 定义敏感性表号改 Table 3；"
    f"Gate A 校样 v3.1 重建 GateA_proof_Manuscript_en_v3.1_AEOH.docx（{docx_sz:,} 字节、{docx_sha[:8]}…）与 .pdf（{pdf_sz:,} 字节、{pdf_sha[:8]}…、21 页），"
    "verify_gate_a_proof_en_v3.1_AEOH.py 30 项断言 0 失败，第 16 与 17 页表页逐页目检 PASS；"
    "写 修订记录_en_v3.1_AEOH_20270102.md 与 投稿前检查记录_AEOH_v3.1_20270102.md（材料目录与 _src 一致）；"
    "未改 Manuscript_en_v3.0_AEOH.md（db5adb1c… 未变）、v2.2 稿、Annals 投稿包、原始数据、公开仓库、投稿锁与台账、A 车道与 PROGRESS.md，未投稿未上锁，R-10 保持未完成。"
    "下一步错峰时段执行门 B 至少 3 家不同厂商独立对抗并复评 P0 清零，随后门 C、writing-gate、paper_quality_gate、公开仓库同步与投稿包终检。"
)
plines.insert(anchor_idx + 1, pool_line)
pool_p.write_bytes(("\n".join(plines) + "\n").encode("utf-8"))
print("task pool updated")

# --- 5) lane status JSON ---
state_p = ROOT / "_ops" / "state" / "paper-lane-status.json"
state = json.loads(state_p.read_text(encoding="utf-8"))
state["B"] = {
    "mode": "work",
    "reason": "R-10 第③步第五段 AEOH v3.1 表引用顺序小修完成并复检 PASS（check_table_citations [1,2,3]，数字对账 108 项 0 失败，STROBE 31/31=100%，Gate A 校样 v3.1 21 页 30 项核验 0 失败且第 16 与 17 页目检 PASS，投稿前检查记录 v3.1 已写）；下一步错峰时段（18:00 后）执行门 B 至少 3 家不同厂商独立复评 P0 清零，随后门 C、writing-gate、paper_quality_gate、公开仓库同步与投稿包终检；未投稿未上锁，R-10 保持未完成。",
    "next_check_minutes": 30,
    "updated_at": TS_ISO,
}
state_p.write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")
print("status updated", TS_ISO)
print("ALL DONE")
