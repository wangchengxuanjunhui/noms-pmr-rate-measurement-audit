# -*- coding: utf-8 -*-
import hashlib, json, shutil
from datetime import datetime
from pathlib import Path

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
STAGE = BASE / "论文流水线" / "阶段3-B-职业死亡测量审计"
REC = STAGE / "退稿处理记录_R-10_AnnalsOfEpidemiology_AEP-D-26-02455_20270102.md"
SRC_DIR = BASE / "_src" / "round020_noms" / "retreat_r10"
SRC_DIR.mkdir(parents=True, exist_ok=True)
shutil.copy2(REC, SRC_DIR / REC.name)

data = REC.read_bytes()
sha = hashlib.sha256(data).hexdigest()
size = len(data)
now = datetime.now()
ts = now.strftime("%Y-%m-%d %H:%M")
ts_iso = now.strftime("%Y-%m-%dT%H:%M:%S")

# 1) task pool: insert status line after R-10 line
pool = BASE / "论文流水线" / "退稿处理任务池.md"
lines = pool.read_text(encoding="utf-8").splitlines()
idx = next(i for i, l in enumerate(lines) if l.startswith("- [ ] R-10 "))
status = (
    f" **{ts} 状态（本轮不涉阶段4/5/6，未改稿）**：第①步根因复盘与能力更新完成，写 "
    f"退稿处理记录_R-10_AnnalsOfEpidemiology_AEP-D-26-02455_20270102.md（{size} 字节、SHA-256 {sha[:8]}…，材料目录与 _src 一致），"
    "核验退稿邮件原文（学校邮箱 INBOX UID 268，两位编委编辑初筛退稿，未送外审，无审稿意见）与在投锁 released（2027-01-02T08:34:35）与投稿台账，"
    "对照 退稿返修意见库.md 判根因 G（版面与优先级有限）兼 C（读者群契合度），确认与 JOEM-26-12945 构成同稿 4 天内第二次编辑初筛退稿，"
    "触发 质量标准.md 第六节第 5 条换刊冻结；落成能力更新：换刊冻结扩展至跨刊连续初筛退稿，新增编辑初筛视角五问（贡献超越描述性测量审计、决策量或可操作含义、主表最笨合理基准对照、独立外部验证或外部对照、目标刊读者群与近 2–3 年同类研究发表记录），"
    "选刊同题发表记录升为硬核对项，本稿回避 Annals of Epidemiology 与 JOEM，分类器 priority rating 缺口已由 check_mail.refine_category 修复；"
    "同步 质量标准.md 第六节第 5 条与 退稿返修意见库.md 第一节统计与第二节记录与第三节第 17 条并重跑 experience_brief.py。"
    "未改 Manuscript_en_v2.2_Annals.md、投稿包、原始数据、公开仓库、投稿锁与台账、A 车道与 PROGRESS.md，未投稿未上锁，R-10 保持未完成。"
    "下一步第②步按三问比较表重新定刊（从 期刊候选池.md 极低门槛 SCI(E) 冲刺池选，回避 Annals of Epidemiology 与 JOEM，scope 原文与要求文档逐条对照、在投锁与台账复核、本刊自引 ≥3 条），随后第③步实质内容升级。"
)
assert not lines[idx + 1].strip().startswith("- [") if idx + 1 < len(lines) else True
if "第①步根因复盘与能力更新完成" not in "\n".join(lines[max(0, idx-2):idx+3]):
    lines.insert(idx + 1, status)
    pool.write_text("\n".join(lines) + "\n", encoding="utf-8")
else:
    print("task pool status already present")

# 2) append progress line
prog_txt = (
    f"\n{ts} ｜ 本轮不涉阶段4/5/6（R-10 第①步根因复盘与能力更新，未改稿），新版手册按需未重读 ｜ "
    "退稿处理车道 R-10 推进：读 退稿处理任务池.md、退稿处理车道进度.md 与 论文要求总纲.md 要点。"
    "首项未完成 R-10，R-01 投稿入口 404 与指南页正文空外部阻塞维持（看板 T-0163，按不无限重试原则未复测）。"
    "R-10 根因复盘完成：核对退稿邮件原文（Annals of Epidemiology <em@editorialmanager.com>，Fri, 01 Jan 2027 23:49:31 +0000 即北京时间 2027-01-02 07:49，学校邮箱 INBOX UID 268，主题 Decision on submission to Annals of Epidemiology，原文存档 1,307 字节 SHA-256 7b4dabf9…），"
    "Managing Editor Jennifer Evans 原话 priority rating was not sufficiently high to warrant our accepting it for publication，两位编委编辑初筛退稿、未送外审、无审稿意见；"
    "在投锁 AEP-D-26-02455 state=released（locked_at 2026-12-31T07:14:11，released_at 2027-01-02T08:34:35），投稿台账第 1780 行已记退稿，一稿一刊正常。"
    "对照 退稿返修意见库.md：根因 G（编辑初筛，优先级与版面有限）兼 C（读者群契合度），同稿 4 天内第二次编辑初筛退稿（前次 JOEM-26-12945，2026-12-29，同根因 G+C），R-05 当时补外部基准与改投 Annals 仍未过初筛，"
    "触发 质量标准.md 第六节第 5 条换刊冻结，不得 v2.2 原稿换刊照投。能力更新："
    f"写 退稿处理记录_R-10_AnnalsOfEpidemiology_AEP-D-26-02455_20270102.md（{size} 字节、SHA-256 {sha[:8]}…，材料目录与 _src/round020_noms/retreat_r10 一致，writing_check 通过、破折号 0、分号 0、AI 腔 0），"
    "更新 质量标准.md 第六节第 5 条（换刊冻结扩展至跨刊连续初筛退稿，含读者优先级与版面限制措辞，新增编辑初筛视角五问），更新 退稿返修意见库.md 第一节截至 2027-01-02 与 G 类次数 6 改 7 加 AEP-D-26-02455、第二节 2027-01-02 条目、第三节第 17 条，并重跑 experience_brief.py 刷新经验库摘要。"
    "未改 Manuscript_en_v2.2_Annals.md、Annals 投稿包、原始数据、公开仓库、投稿锁与台账、A 车道与 PROGRESS.md，未投稿未上锁，R-10 保持未完成。"
    "下一步第②步三问重新定刊（回避 Annals of Epidemiology 与 JOEM，从 期刊候选池.md 极低门槛 SCI(E) 冲刺池选，Aims & Scope 原文逐条对照、要求文档核对、在投锁与台账复核、本刊自引 ≥3 条），随后第③步按新刊标准做实质内容升级。"
)
prog = BASE / "论文流水线" / "退稿处理车道进度.md"
with prog.open("a", encoding="utf-8") as f:
    f.write(prog_txt)

# 3) status json
st_path = BASE / "_ops" / "state" / "paper-lane-status.json"
st = json.loads(st_path.read_text(encoding="utf-8"))
st["B"] = {
    "mode": "work",
    "reason": "R-10 第①步根因复盘与能力更新完成（根因 G+C，同稿 4 天内第二次编辑初筛退稿，触发换刊冻结，质量标准第六节第 5 条与意见库第三节第 17 条已补跨刊连续退稿与编辑初筛视角五问）；下一步第②步三问重新定刊（回避 Annals of Epidemiology 与 JOEM，从极低门槛 SCI(E) 冲刺池选，scope 原文与要求文档逐条对照、在投锁与台账复核、本刊自引≥3 条），随后第③步实质内容升级；R-01 投稿入口 404 外部阻塞维持（看板 T-0163）",
    "next_check_minutes": 30,
    "updated_at": ts_iso,
}
st_path.write_text(json.dumps(st, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")

print(json.dumps({"record_bytes": size, "record_sha256": sha, "ts": ts}, ensure_ascii=False))
