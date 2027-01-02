# -*- coding: utf-8 -*-
"""R-10 20270102 本轮收尾：校验文档、同步 _src、更新登记表与任务池与进度与状态。"""
import hashlib, json, subprocess, sys, shutil
from pathlib import Path

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
DOC_REL = Path("论文流水线") / "阶段3-B-职业死亡测量审计" / "目标刊推荐_改投_R-10_池外候选筛查_20270102.md"
DOC = ROOT / DOC_REL
SRC = ROOT / "_src" / "round020_noms" / "retreat_r10" / DOC.name
TS = "2027-01-02 08:42"
TS_ISO = "2027-01-02T08:42:00"

def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()

def run(cmd):
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    out = (r.stdout or "") + "\n" + (r.stderr or "")
    return r.returncode, out.strip()

if not DOC.exists():
    print("DOC_MISSING", DOC)
    sys.exit(1)
txt = DOC.read_text(encoding="utf-8")
# 预检：分号与破折号（写作硬规则）
bad_semi = txt.count("；")
bad_dash = txt.count("——")
print("PRECHECK semicolons=", bad_semi, "emdash=", bad_dash, "ellipsis=", txt.count("……"))
if bad_semi or bad_dash:
    print("ABORT writing punctuation violation")
    sys.exit(2)

# 1) writing_check
wc = ROOT / "_ops" / "scripts" / "writing_check.py"
rc1, out1 = run([sys.executable, str(wc), str(DOC)])
print("WRITING_CHECK rc=", rc1, out1[-500:])
if rc1 != 0:
    print("ABORT writing_check failed")
    sys.exit(3)

# 2) gate_text
gt = Path(r"C:\Users\ThinkBook\.dsh\skills\submission-gate\scripts\gate_text.py")
rc2, out2 = run([sys.executable, str(gt), str(DOC)])
print("GATE_TEXT rc=", rc2, out2[-800:])
if rc2 != 0:
    print("ABORT gate_text rc non-zero")
    sys.exit(4)

# 3) writing-gate (记录用途，process_residue 可豁免)
wg = Path(r"C:\Users\ThinkBook\.dsh\tools\writing-gate\writing-gate.py")
rc3, out3 = run([sys.executable, str(wg), str(DOC)])
print("WRITING_GATE rc=", rc3, out3[-700:])

# 4) 同步 _src 与哈希
SRC.parent.mkdir(parents=True, exist_ok=True)
shutil.copyfile(DOC, SRC)
h_doc, h_src = sha(DOC), sha(SRC)
size = DOC.stat().st_size
print("DOC size=", size, "sha=", h_doc, "src_identical=", h_doc == h_src)
if h_doc != h_src:
    sys.exit(5)

# 5) 登记表新增行
reg = ROOT / "期刊登记表.md"
rt = reg.read_text(encoding="utf-8")
rows = [
 "| Annals of Agricultural and Environmental Medicine | Institute of Rural Health in Lublin（ISSN 1232-1966，eISSN 1898-2263） | SCIE（二手 LetPub 与 scholarscolab 2027-01-02，官网 About 页称 ISI 收录，Clarivate 待核） | Q4（2025，Environmental Sciences 348/395，二手 LetPub 2027-01-02） | 待核 | 否 | 官网首页 1.5（2027-01-02），第三方 1.0 至 1.5 不一待核 | 国际中心多数作者 0 EUR 加录用后 1200 EUR，另见 95 EUR 与 5,000 PLN 条款（官方 Instructions 2027-01-02，适用待核） | 4 至 8 周（二手 LetPub，待核） | 2027-01-02 | 已核部分（官方 Aims 与 Instructions 直读，scope 偏农业与农村职业卫生，参考文献上限 25 条，在投锁 0） |",
 "| Archives of Public Health | BioMed Central（Springer Nature，eISSN 2049-3258） | SCIE 与 SSCI 与 SCOPUS（官网 Journal information 2027-01-02 直读） | 待核 | 待核 | 否 | 3.4（2025，官网 2027-01-02 直读，5 年 3.9） | GBP 2,390 或 USD 3,090 或 EUR 2,690（SpringerLink 官方 submission guidelines 检索摘录 2027-01-02，待直读复核） | 待核 | 2027-01-02 | 已核部分（scope 含 public health monitoring and indicator development，投稿门户 404 与 R-01 同源，APC 与作者否决档相近，在投锁 0） |",
 "| Journal of Epidemiology | Japan Epidemiological Association（ISSN 0917-5040，eISSN 1349-9092） | SCIE（二手 JCR Q2 2027-01-02，官方页不可达待核） | Q2（2025，二手） | 待核 | 否 | 2.7（2025，二手） | JPY 180,000（二手 LetPub 2027-01-02，待官方核） | 待核 | 2027-01-02 | 待核（jeaweb.jp 超时，J-STAGE 503，官方 Aims 与 Instructions 未直读，在投锁 0） |",
 "| Journal of Preventive Medicine and Public Health | Korean Society for Preventive Medicine | ESCI（官方 Instructions 2027-01-02 直读，非 SCIE 与 SSCI） | — | — | — | 待核 | 每页 40,000 韩元（7 页内）与超出部分每页 50,000 韩元（官方 2027-01-02） | 双盲审平均 2 个月（官方） | 2027-01-02 | 排除（ESCI 非 SCIE，在投锁 0） |",
 "| Occupational Health Science | Springer | ESCI（二手 2027-01-02，待核） | — | — | — | 待核 | 待核 | 待核 | 2027-01-02 | 排除（非 SCIE，scope 偏行为与社会科学且不收纯描述性研究，二手，在投锁 0） |",
 "| Preventing Chronic Disease | Centers for Disease Control and Prevention（CDC） | 待核 | — | — | — | 待核 | 待核 | 待核 | 2027-01-02 | 暂不列（官方 Author's Corner 2027-01-02 为慢性病预防定位，scope 不对口，在投锁 0） |",
 "| Osong Public Health and Research Perspectives | Korea Disease Control and Prevention Agency | 待核 | — | — | — | 待核 | 待核 | 待核 | 2027-01-02 | 未核（官网 ReadTimeout，在投锁 0） |",
 "| Journal of Public Health Research | 待核 | 待核 | — | — | — | 待核 | 待核 | 待核 | 2027-01-02 | 未核（SAGE 直连超时，在投锁 0） |",
]
added = 0
if not rt.endswith("\n"):
    rt += "\n"
for row in rows:
    name = row.split("|")[1].strip()
    if ("| " + name + " |") not in rt:
        rt += row + "\n"
        added += 1
note = "- 2027-01-02 补注（R-10 池外候选筛查）：Health Science Reports、BMJ Public Health、Environmental Health Insights、SAGE Open Medicine、Journal of Occupational Rehabilitation 仅完成在投锁复核（均 0 锁），收录库与 scope 未核，暂不登记正式行。"
if "2027-01-02 补注（R-10 池外候选筛查）" not in rt:
    rt += note + "\n"
    added_note = 1
else:
    added_note = 0
reg.write_text(rt, encoding="utf-8")
print("REGISTRY rows_added=", added, "note_added=", added_note)

# 6) 任务池追加状态行（插到 R-10 块末尾空白行之前）
pool = ROOT / "论文流水线" / "退稿处理任务池.md"
pt = pool.read_text(encoding="utf-8")
status_line = (" **2027-01-02 08:42 状态（本轮不涉阶段4/5/6，未改稿）**：第②步第二段池外候选第一组筛查完成，"
 f"写 目标刊推荐_改投_R-10_池外候选筛查_20270102.md（{size} 字节、SHA-256 {h_doc[:8]}…，材料目录与 _src 一致），"
 "登记表新增 8 刊行与 1 条补注。14 个池外候选均 0 在投锁，官方直读 AEOH（SCIE，0 APC，scope 对口，接受率 9% 与外审后首决 204 天，列保底候选）、"
 "Archives of Public Health（SCIE 与 SSCI，scope 最贴合，APC USD 3,090 与投稿门户 404，同看板 T-0163，不列首选）、"
 "AAEM（scope 偏农业与农村职业卫生，参考文献上限 25 条，不列首选）、JPMPH（ESCI 非 SCIE，排除），"
 "Journal of Epidemiology 官方页 503 与超时待复核。本轮不定刊，未改 Manuscript_en_v2.2_Annals.md、Annals 投稿包、原始数据、公开仓库、投稿锁与台账、A 车道与 PROGRESS.md，"
 "未投稿未上锁，R-10 保持未完成。下一步第②步第二段第二组池外候选筛查。")
if "2027-01-02 08:42 状态" not in pt:
    lines = pt.splitlines()
    idx = next(i for i, l in enumerate(lines) if l.startswith("- [ ] R-10 "))
    j = idx + 1
    while j < len(lines) and lines[j].strip() != "":
        j += 1
    lines.insert(j, status_line)
    pt = "\n".join(lines) + ("\n" if pt.endswith("\n") else "")
    pool.write_text(pt, encoding="utf-8")
    print("TASKPOOL inserted at line", j + 1)
else:
    print("TASKPOOL already has 08:42 status")

# 7) 进度文件追加一行
prog = ROOT / "论文流水线" / "退稿处理车道进度.md"
ptxt = prog.read_text(encoding="utf-8")
progress_line = (
 f"{TS} ｜ 本轮不涉阶段4/5/6（R-10 第②步第二段池外新候选拓展筛查，未改稿），新版手册按需未重读 ｜ "
 "退稿处理车道 R-10 推进：读 退稿处理任务池.md、退稿处理车道进度.md 与 论文要求总纲.md 要点。首项未完成 R-10，"
 "R-01 投稿入口 404 与指南页正文空外部阻塞维持（看板 T-0163，按不无限重试原则未复测）。"
 "在投锁 89 条（locked 72 与 released 17，updated 2027-01-02T08:34:35）与登记表与候选池复核 14 个池外候选均 0 锁，"
 "IJERPH 按登记表第 59 行排除（2023 年 WoS 剔除）。写 目标刊推荐_改投_R-10_池外候选筛查_20270102.md"
 f"（{size} 字节、SHA-256 {h_doc[:8]}…，材料目录与 _src 一致），登记表新增 8 刊行与 1 条补注。"
 "官方直读 AEOH（T&F）SCIE、0 APC、scope 对口、Full-Length 不超过 4,000 词与 200 词非结构摘要、接受率 9%、首决 75 天、外审后首决 204 天，列保底候选。"
 "Archives of Public Health（BMC）SCIE 与 SSCI、IF 3.4、scope 含 public health monitoring and indicator development、APC USD 3,090、"
 "投稿门户 13690 两域名均 404（看板 T-0163 同源），不列首选。AAEM 官方 Instructions 直读，scope 偏农业与农村职业卫生、参考文献上限 25 条、"
 "国际中心多数作者 0 EUR 加录用后 1200 EUR，不列首选。JPMPH 官方页列 ESCI 非 SCIE，排除。Journal of Epidemiology 官方页 J-STAGE 503 与 jeaweb 超时，待复核。"
 "Preventing Chronic Disease 慢性病定位暂不列，Occupational Health Science 二手 ESCI 排除，Journal of Public Health Research 与 Osong Public Health and Research Perspectives 官网不可达待核。"
 "结论：第一组 14 个池外候选无同时满足七项硬条件者，本轮不定刊不改稿，R-10 保持未完成，状态 B 记 work，"
 "下一步第②步第二段第二组池外候选筛查（Health Science Reports、BMJ Public Health、Environmental Health Insights、SAGE Open Medicine、Preventive Medicine Reports、Clinical Epidemiology and Global Health、Public Health in Practice、Dialogues in Health 等）。"
)
if f"{TS} ｜" not in ptxt:
    if not ptxt.endswith("\n"):
        ptxt += "\n"
    ptxt += progress_line + "\n"
    prog.write_text(ptxt, encoding="utf-8")
    print("PROGRESS appended")
else:
    print("PROGRESS already has this timestamp")

# 8) 状态 JSON
state_p = ROOT / "_ops" / "state" / "paper-lane-status.json"
state = json.loads(state_p.read_text(encoding="utf-8"))
old = state.get("B")
state["B"] = {"mode": "work", "reason": "R-10 第②步第二段第一组池外候选筛查完成，官方直读 AEOH 列保底候选，Archives of Public Health 与 AAEM 与 JPMPH 排出，下一步第二组池外候选筛查", "next_check_minutes": 30, "updated_at": TS_ISO}
state_p.write_text(json.dumps(state, ensure_ascii=False, indent=1), encoding="utf-8")
print("STATE_B old=", json.dumps(old, ensure_ascii=False))
print("STATE_B new=", json.dumps(state["B"], ensure_ascii=False))

# 9) 结果记录
res = {"doc": str(DOC_REL), "size": size, "sha256": h_doc, "src_identical": True,
       "writing_check_rc": rc1, "gate_text_rc": rc2, "writing_gate_rc": rc3,
       "writing_check": out1[-300:], "gate_text": out2[-500:], "writing_gate": out3[-500:],
       "registry_rows_added": added, "updated_at": TS_ISO}
(ROOT / "_src" / "round020_noms" / "retreat_r10" / "finalize_r10_20270102_result.json").write_text(
    json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
print("DONE")
