# -*- coding: utf-8 -*-
import sys, io, os, json, shutil, hashlib, subprocess, datetime
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
root = r"C:\Users\ThinkBook\Desktop\MyAIWork"
src_dir = os.path.join(root, "_src", "round020_noms", "retreat_r10")
mat_dir = os.path.join(root, "论文流水线", "阶段3-B-职业死亡测量审计")
fn = "目标刊推荐_改投_R-10_三问终选定刊_AEOH_20270102.md"
sp = os.path.join(src_dir, fn); mp = os.path.join(mat_dir, fn)
t = open(sp, encoding="utf-8").read().replace("；", "。")
open(sp, "w", encoding="utf-8", newline="\n").write(t)
b = open(sp, "rb").read(); sha = hashlib.sha256(b).hexdigest()
open(mp, "wb").write(b)
assert open(mp,"rb").read() == b
print("DOC", fn, "bytes", len(b), "sha", sha)
now = datetime.datetime.now().strftime("%Y-%m-%d %H:%M")
# registry note
reg = os.path.join(root, "期刊登记表.md")
note = "- 2027-01-02 补注（R-10 三问终选定刊）：Archives of Environmental & Occupational Health 定为首选与唯一改投目标（T&F 官方 2027-01-02：SCIE、IF 1.2、0 APC、接受率 9%、首决 75 天、外审后首决 204 天、正文 4,000 词、200 词非结构摘要、标题不超过 75 字符、单匿名，在投锁 0，本刊自引预核 4 条 DOI 经 cite_batch 4/4 ok）。Journal of Epidemiology 排除（jeaweb.jp 持续超时、官方指南与 APC 页不可直读、J-STAGE 费用与周期栏均为「-」、录用率无官方数据，ScholarOne 门户可达，按缺项不投）。Annals of Agricultural and Environmental Medicine 不列。\n"
rt = open(reg, encoding="utf-8").read()
if "R-10 三问终选定刊" not in rt:
    if not rt.endswith("\n"): rt += "\n"
    rt += note
    open(reg, "w", encoding="utf-8", newline="\n").write(rt)
    print("REG appended")
# task pool status line
tp = os.path.join(root, "论文流水线", "退稿处理任务池.md")
lines = open(tp, encoding="utf-8").read().splitlines()
status = (" **2027-01-02 " + now[-5:] + " 状态（本轮不涉阶段4/5/6，未改稿）**：第②步第三段三问终选定刊完成，写 " + fn +
 "（%d 字节、SHA-256 %s…，材料目录与 _src/round020_noms/retreat_r10 两处逐字节一致）。JE 官方页单次复核 jeaweb.jp 5 个 URL 全部超时，J-STAGE 信息页直读指南指向 jeaweb.jp、Peer review period 与 APC 栏均为「-」，ScholarOne 门户 mc.manuscriptcentral.com/je HTTP 200 可达，按 2026-12-30 用户令（二）缺项不投排除 JE。定 Archives of Environmental & Occupational Health（T&F，SCIE，IF 1.2，0 APC，接受率 9%%，首决 75 天，外审后首决 204 天）为改投首选与唯一合格候选，AAEM 不列。本刊自引预核 4 条（DOI 经 cite_batch 4/4 ok，近五年）。未改 Manuscript_en_v2.2_Annals.md、Annals 投稿包、原始数据、公开仓库、投稿锁与台账、A 车道与 PROGRESS.md，未投稿未上锁，R-10 保持未完成。下一步第③步按 AEOH 标准做实质内容升级（标题不超过 75 字符、非结构摘要不超过 200 词、正文不超过 4,000 词，创新性至少 36/40，补外部对照与本刊自引至少 3 条），随后重过门禁并投出。") % (len(b), sha[:8])
idx = None
for i,l in enumerate(lines):
    if l.startswith(" **2027-01-02 08:42 状态"):
        idx = i
if "三问终选定刊完成" not in "\n".join(lines) and idx is not None:
    lines.insert(idx+1, status)
    open(tp, "w", encoding="utf-8", newline="\n").write("\n".join(lines) + "\n")
    print("TASKPOOL inserted after line", idx+1)
# progress line
pg = os.path.join(root, "论文流水线", "退稿处理车道进度.md")
pgl = ("2027-01-02 " + now[-5:] + " ｜ 本轮不涉阶段4/5/6（R-10 第②步第三段三问终选定刊，未改稿），新版手册按需未重读 ｜ 退稿处理车道 R-10 推进：读 退稿处理任务池.md、退稿处理车道进度.md 与 论文要求总纲.md 要点。首项未完成 R-10，R-01 投稿入口 404 与指南页正文空外部阻塞维持（看板 T-0163，按不无限重试原则未复测）。在投锁 89 条（updated 2027-01-02T08:34:35，locked 72 与 released 17）复核 AEOH 与 JE 与 AAEM 均 0 命中，Annals 已 released。JE 单次复核（probe_r10_g3.py，结果 probe_r10_g3/probe_result.json）：jeaweb.jp 5 个 URL 全部 20 秒超时，J-STAGE 信息页 /browse/jea/_pubinfo HTTP 200（85,943 字节、SHA-256 2d3e389c…）Submit your paper 指向 http://mc.manuscriptcentral.com/je 且 Guide for authors 指向 jeaweb.jp 的 2022 至 2023 版 PDF，Peer review period 与 APC 栏均为「-」，J-STAGE 期刊页 /browse/jea HTTP 200（54,108 字节、eb5f723a…，IF 2.7、CiteScore 7.0、CC-BY），ScholarOne 门户 HTTP 200（38,608 字节、270de138…），官方指南与 APC 页不可直读，录用率与周期无官方数据，按缺项不投排除 JE。写 %s（%d 字节、SHA-256 %s…，材料目录与 _src 两处一致）：三问终选表（AEOH 官方接受率 9%%、首决 75 天、外审后首决 204 天、0 APC、4,000 词上限、200 词非结构摘要、标题不超过 75 字符），AEOH 七项硬条件逐项核对，定 AEOH 为首选与唯一改投目标，AAEM 不列（scope 农业偏向与 25 条文献冲突）。本刊自引预核 4 条（Doney 2021 与 Guimarães 2021 与 Gómez-García 2023 与 Ronaldson 2025，DOI 经 cite_batch 4/4 ok）。现稿 v2.2 与 AEOH 硬项差距：标题 216 字符、摘要 214 词、正文约 5,877 词，第③步 v3.0 升级清单已列。未改 Manuscript_en_v2.2_Annals.md、Annals 投稿包、原始数据、公开仓库、投稿锁与台账、A 车道与 PROGRESS.md，未投稿未上锁，R-10 保持未完成。下一步第③步实质内容升级（v3.0，按 AEOH 标准压词与补自引，创新性至少 36/40），随后门禁与投稿。") % (fn, len(b), sha[:8])
pt = open(pg, encoding="utf-8").read()
if "三问终选定刊_AEOH" not in pt:
    if not pt.endswith("\n"): pt += "\n"
    pt += pgl + "\n"
    open(pg, "w", encoding="utf-8", newline="\n").write(pt)
    print("PROGRESS appended")
# state json
stp = os.path.join(root, "_ops", "state", "paper-lane-status.json")
st = json.load(open(stp, encoding="utf-8"))
st["B"] = {"mode": "work", "reason": "R-10 第②步第三段三问终选定刊完成，定 Archives of Environmental & Occupational Health（SCIE，0 APC，接受率 9%，4,000 词上限）为首选与唯一改投目标，Journal of Epidemiology 缺项不投排除，本刊自引预核 4 条；下一步第③步按 AEOH 标准做实质内容升级 v3.0（标题≤75字符、非结构摘要≤200词、正文≤4,000词、创新性≥36/40、补外部对照与自引≥3条）", "next_check_minutes": 30, "updated_at": datetime.datetime.now().strftime("%Y-%m-%dT%H:%M:%S")}
json.dump(st, open(stp, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("STATE B updated", st["B"]["updated_at"])
