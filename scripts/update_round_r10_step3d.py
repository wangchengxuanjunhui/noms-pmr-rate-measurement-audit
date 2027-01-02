# -*- coding: utf-8 -*-
import hashlib, json, os, shutil, datetime

ROOT = r"C:\Users\ThinkBook\Desktop\MyAIWork"
STAGE = os.path.join(ROOT, "论文流水线", "阶段3-B-职业死亡测量审计")
SRC = os.path.join(ROOT, "_src", "round020_noms", "retreat_r10")
NOW = datetime.datetime.now().strftime("%Y-%m-%d %H:%M:%S")
TS = NOW[:16]

def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()

# 1) update precheck record
pc = os.path.join(STAGE, "投稿前检查记录_AEOH_v3.1_20270102.md")
t = open(pc, encoding="utf-8").read()
old80 = "| 8 | 体例合期刊要求，门 A 逐页目检、门 B 至少 3 家厂商、门 C 通过 | 部分 | 门 A 21 页 PASS。门 B 三家复评、门 C 与 paper_quality_gate 待办 |"
new80 = "| 8 | 体例合期刊要求，门 A 逐页目检、门 B 至少 3 家厂商、门 C 通过 | 部分 | 门 A 21 页 PASS，门 C 与 writing-gate v3.1 初检 PASS（见 门C_机械检查记录_AEOH_v3.1_20270102.md，Gate B 定稿后复跑）。门 B 三家复评、paper_quality_gate 与公开仓库待办 |"
old102 = "3. 五个硬门槛机检状态：数字对账 PASS（108 项断言）。表引用顺序 PASS（v3.1 修订后复检 [1, 2, 3]）。匿名化与文档属性、作者与通讯邮箱、要求文档三项部分完成并列入第七节待办，全过前不投。"
new102 = "3. 五个硬门槛机检状态：数字对账 PASS（108 项断言）。表引用顺序 PASS（v3.1 修订后复检 [1, 2, 3]）。门 C 机械检查 9 件 FAIL 0 / WARN 0，writing-gate 主稿与 STROBE 与数字对账 3 件 PASS，writing_check 8 件通过（见 门C_机械检查记录_AEOH_v3.1_20270102.md，Gate B 定稿后复跑）。匿名化与文档属性、作者与通讯邮箱、要求文档三项部分完成并列入第七节待办，全过前不投。"
old108 = "- 当前判定：v3.1 稿件内容与 AEOH scope 及全部直读硬项一致，表引用顺序小修完成并复检 PASS，数字对账 108 项与 STROBE 31/31 重跑 0 失败，Gate A 校样 v3.1 重建并独立核验 30 项 0 失败、第 16 与 17 页表页复检 PASS，创新性评估 36/40 已就绪。"
new108 = old108[:-1] + "，门 C 机械检查 9 件与 writing-gate 初检 PASS（Gate B 定稿后复跑）。"
old109 = "- 投稿前未完成 5 项：① 门 B 至少 3 家不同厂商独立对抗并复评 P0 清零（外部模型调用安排错峰时段）。② 门 C 与 writing-gate。③ paper_quality_gate。④ 公开仓库同步与匿名回读。⑤ 投稿包（Title Page、Cover Letter、填报信息表、上传件）、AI使用记录与论证链自检 v3.1 同步与三项作者机检复跑。"
new109 = "- 投稿前未完成 4 项（本轮已完成原第②项初检，见 门C_机械检查记录_AEOH_v3.1_20270102.md）：① 门 B 至少 3 家不同厂商独立对抗并复评 P0 清零（外部模型调用安排错峰时段）。② paper_quality_gate。③ 公开仓库同步与匿名回读。④ 投稿包（Title Page、Cover Letter、填报信息表、上传件）、AI使用记录与论证链自检 v3.1 同步与三项作者机检复跑。"
old110 = "- 结论：本轮不投。5 项全部 PASS 后才提交，拿稿号立即上锁并记投稿台账与 PROGRESS 与看板。"
new110 = "- 结论：本轮不投。4 项全部 PASS 后才提交，拿稿号立即上锁并记投稿台账与 PROGRESS 与看板。"
old111 = "- 本轮未改 `Manuscript_en_v3.0_AEOH.md`（db5adb1c… 未变）、v2.2 稿、原始数据、公开仓库、投稿锁与投稿台账、A 车道与 PROGRESS.md，未投稿未上锁，R-10 保持未完成。"
new111 = "- 本轮未改 `Manuscript_en_v3.1_AEOH.md`（af14fa93… 未变）与 `Manuscript_en_v3.0_AEOH.md`（db5adb1c… 未变）、v2.2 稿、原始数据、公开仓库、投稿锁与投稿台账、A 车道与 PROGRESS.md，未投稿未上锁，R-10 保持未完成。"
for o, n in [(old80, new80), (old102, new102), (old108, new108), (old109, new109), (old110, new110), (old111, new111)]:
    assert o in t, "missing: " + o[:50]
    t = t.replace(o, n, 1)
open(pc, "w", encoding="utf-8", newline="\n").write(t)

# 2) copy new/updated files to _src
gc = os.path.join(STAGE, "门C_机械检查记录_AEOH_v3.1_20270102.md")
shutil.copy2(gc, os.path.join(SRC, "门C_机械检查记录_AEOH_v3.1_20270102.md"))
shutil.copy2(pc, os.path.join(SRC, "投稿前检查记录_AEOH_v3.1_20270102.md"))

h_gc = sha(gc)
h_pc = sha(pc)

entry_body = (
    f"第③步第六段 AEOH v3.1 门 C 机械检查与 writing-gate 初检完成（本地轻量，未投稿不上锁）："
    f"按需重读 00_运行手册.md 第十、十二节与 论文逻辑与AI使用自检_20261230.md 第二至五节，读 退稿处理任务池.md、退稿处理车道进度.md 与 论文要求总纲.md 要点。"
    f"首项未完成 R-01 投稿入口仍为外部阻塞（看板 T-0163 在案，按不无限重试原则未复测）。"
    f"写 门C_机械检查记录_AEOH_v3.1_20270102.md（{os.path.getsize(gc)} 字节、SHA-256 {h_gc[:12]}…，材料目录与 _src 一致）。"
    f"gate_text 9 件（Manuscript_en_v3.1_AEOH.md、STROBE_checklist_en_v3.1_AEOH.md、数字对账_en_v3.1_AEOH_20270102.md、投稿前检查记录、创新性评估、修订记录、门A逐页目检记录、目标刊推荐、GateA_proof DOCX）全部 FAIL 0 / WARN 0；"
    f"writing-gate 主稿 PASS（AI 率 37.1 low、AI 腔 0、防御性 1 非阻断）与 STROBE PASS（58.9 low）与数字对账 PASS（56.5 low），5 件内部工作记录 FAIL 的 18 处阻断项全部为 process_residue 过程用语、无自黑免责，按文件用途豁免不改字；writing_check 8 件全部通过（破折号 0、分号 0）。"
    f"投稿前检查记录_AEOH_v3.1_20270102.md 同步更新至 {os.path.getsize(pc)} 字节、SHA-256 {h_pc[:12]}…（材料目录与 _src 一致），原第②项门 C 与 writing-gate 标为初检 PASS（Gate B 定稿后复跑），未完成 4 项。"
    f"未改 Manuscript_en_v3.1_AEOH.md（af14fa93… 未变）与 v3.0 稿（db5adb1c… 未变）、v2.2 稿、原始数据、公开仓库、投稿锁与台账、A 车道与 PROGRESS.md，未投稿未上锁，R-10 保持未完成。"
    f"下一步错峰时段（12:00–13:59 或 18:00 后）执行门 B 至少 3 家不同厂商独立对抗并复评 P0 清零，随后 paper_quality_gate、公开仓库同步、投稿包与论证链自检/AI使用记录 v3.1 同步。"
)

# 3) append to progress file
prog = os.path.join(ROOT, "论文流水线", "退稿处理车道进度.md")
line = f"\n\n{TS} ｜ 本轮涉阶段6投稿前检查（R-10 第③步第六段 AEOH v3.1 门 C 与 writing-gate 初检），新版手册已读（2026-12-30） ｜ 退稿处理车道 R-10 推进（本地轻量，未投稿不上锁）：" + entry_body
with open(prog, "a", encoding="utf-8", newline="\n") as f:
    f.write(line)

# 4) append status to task pool
pool = os.path.join(ROOT, "论文流水线", "退稿处理任务池.md")
status_line = f"\n\n**{TS} 状态（本轮涉阶段6投稿前检查（R-10 第③步第六段 AEOH v3.1 门 C 与 writing-gate 初检），新版手册已读（2026-12-30））**：" + entry_body
with open(pool, "a", encoding="utf-8", newline="\n") as f:
    f.write(status_line)

# 5) update state json B
statep = os.path.join(ROOT, "_ops", "state", "paper-lane-status.json")
state = json.load(open(statep, encoding="utf-8"))
state["B"] = {
    "mode": "work",
    "reason": "R-10 AEOH v3.1 第③步第六段完成：门C机械检查9件 FAIL 0/WARN 0，writing-gate 主稿与STROBE与数字对账3件PASS，writing_check 8件通过，内部记录5件仅process_residue按用途豁免，投稿前检查记录已更新（4项未完成，初检Gate B后复跑）。下一步错峰时段（12:00–13:59 或 18:00 后）执行门B至少3家不同厂商独立复评P0清零，随后 paper_quality_gate、公开仓库同步、投稿包与论证链自检/AI使用记录v3.1同步；未投稿未上锁，R-10保持未完成。",
    "next_check_minutes": 30,
    "updated_at": datetime.datetime.now().strftime("%Y-%m-%dT%H:%M:%S"),
}
with open(statep, "w", encoding="utf-8", newline="\n") as f:
    json.dump(state, f, ensure_ascii=False, indent=2)

print("DONE", NOW)
print("gateC_sha", h_gc[:12], "size", os.path.getsize(gc))
print("precheck_sha", h_pc[:12], "size", os.path.getsize(pc))
print("progress_lines", len(open(prog, encoding="utf-8").read().splitlines()))
print("pool_lines", len(open(pool, encoding="utf-8").read().splitlines()))
print("state_B_updated", state["B"]["updated_at"])
