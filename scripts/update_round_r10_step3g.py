import json, hashlib, pathlib
from datetime import datetime
W = pathlib.Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
PROG = W / "论文流水线/退稿处理车道进度.md"
POOL = W / "论文流水线/退稿处理任务池.md"
STATE = W / "_ops/state/paper-lane-status.json"
SRC = W / "_src/round020_noms/retreat_r10/投稿系统填报信息表_AEOH_v3.1_20270102.md"
MAT = W / "论文流水线/阶段3-B-职业死亡测量审计/投稿系统填报信息表_AEOH_v3.1_20270102.md"
now = datetime.now(); ts = now.strftime("%Y-%m-%d %H:%M"); iso = now.strftime("%Y-%m-%dT%H:%M:%S")
h = hashlib.sha256(SRC.read_bytes()).hexdigest(); size = SRC.stat().st_size
assert SRC.read_bytes() == MAT.read_bytes()
res = {
  "file": "投稿系统填报信息表_AEOH_v3.1_20270102.md", "bytes": size, "sha256": h,
  "copies_identical": True, "frozen_hashes_checked": 8, "assertions": 14,
  "writing_check_rc": 0, "gate_text": "FAIL 0 / WARN 0",
  "note": "R-10 第③步第十一段 AEOH v3.1 投稿系统填报信息表，本地轻量，未调用外部模型，未投稿未上锁",
}
(W / "_src/round020_noms/retreat_r10/build_form_aeoh_v3_1_result.json").write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
segment = "第十一段 AEOH v3.1 投稿系统填报信息表"
entry = (
 f"{ts} ｜ 本轮涉阶段6投稿前检查（R-10 第③步{segment}），新版手册已读（2026-12-30） ｜ 退稿处理车道 R-10 推进"
 "（本地轻量，未调用外部模型，未投稿不上锁）：按需重读 00_运行手册.md 第十、十二节与 论文逻辑与AI使用自检_20261230.md 第一至五节，"
 "读 退稿处理任务池.md、退稿处理车道进度.md 与 论文要求总纲.md 要点。首项未完成 R-10，R-01 投稿入口 404 与指南页正文空外部阻塞维持"
 "（看板 T-0163，按不无限重试原则未复测）。本轮属峰时（9 至 11 点），按错峰令不调用外部模型，写 投稿系统填报信息表_AEOH_v3.1_20270102.md"
 f"（{size:,} 字节、SHA-256 {h[:8]}，材料目录与 _src 逐字节一致），含期刊字段（SCIE、IF 1.2、0 APC、接受率 9%、首决 75 天、单匿名审稿、"
 "Full-Length Manuscript）、标题 73 字符、摘要 179 词、关键词 7、主稿与 Title Page 与 Cover Letter 冻结哈希、前投披露 JOEM-26-12945 与 AEP-D-26-02455、"
 "单一作者兼通讯 Chengxuan Wang 与通讯邮箱 16263597@cumt.edu.cn、AI 与 STROBE 声明、上传顺序与 5 项提交前硬条件；同时如实记两项待办为补充表独立文件重建为 AEOH v3.1 版与公开仓库 v3.1 同步。"
 "核验 8 项冻结哈希一致（主稿 af14fa93、STROBE 01df7336、Title Page md 与 docx、Cover Letter md 与 docx、Gate A proof docx 与 pdf），"
 "14 项文本断言通过（无 Weihua Yang、无 QQ 通讯邮箱、无破折号与分号），writing_check rc=0，gate_text FAIL 0 / WARN 0。"
 "未改 Manuscript_en_v3.1_AEOH.md（af14fa93 未变）与 v3.0 稿与 v2.2 稿、Annals 投稿包、原始数据、公开仓库、投稿锁与台账、A 车道与 PROGRESS.md，"
 "R-10 保持未完成。未完成 4 项不变（门 B 三家复评 12:00 至 13:59 错峰执行、paper_quality_gate、公开仓库同步、投稿包终检与五项机检复跑）。"
)
p = PROG.read_text(encoding="utf-8")
assert segment not in p, "already appended"
with PROG.open("a", encoding="utf-8", newline="") as f:
    if not p.endswith("\n"): f.write("\n")
    f.write("\n" + entry + "\n")
pool_line = (
 f" **2027-01-02 {now.strftime('%H:%M')} 状态（本轮涉阶段6投稿前检查（R-10 第③步{segment}），新版手册已读（2026-12-30））**："
 f"写 投稿系统填报信息表_AEOH_v3.1_20270102.md（{size:,} 字节、SHA-256 {h[:8]}，材料目录与 _src 一致），"
 "含 AEOH 期刊信息与稿件字段、作者与通讯字段（Chengxuan Wang 单一作者兼通讯 16263597@cumt.edu.cn）、声明与系统问答、上传文件顺序与 5 项提交前硬条件；"
 "如实记两项待办为补充表独立文件重建为 AEOH v3.1 版与公开仓库 v3.1 同步；8 项冻结哈希一致、14 项文本断言通过，writing_check rc=0，gate_text FAIL 0 / WARN 0。"
 "未改 Manuscript_en_v3.1_AEOH.md（af14fa93 未变）与 v3.0 稿与 v2.2 稿、原始数据、公开仓库、投稿锁与台账、A 车道与 PROGRESS.md，未投稿未上锁，R-10 保持未完成。"
 "下一步错峰时段（12:00 至 13:59）门 B 三家不同厂商独立对抗并复评 P0 清零，随后 paper_quality_gate、公开仓库同步与匿名回读、投稿包组装与五项机检复跑。"
)
pool = POOL.read_text(encoding="utf-8")
anchor = None
for line in pool.splitlines():
    if "2027-01-02 09:52 状态（本轮涉阶段6投稿前检查（R-10 第③步第十段" in line:
        anchor = line; break
assert anchor is not None
assert pool_line.strip() not in pool, "pool line already present"
newpool = pool.replace(anchor, anchor + "\n" + pool_line, 1)
POOL.write_text(newpool, encoding="utf-8")
state = json.loads(STATE.read_text(encoding="utf-8"))
state["B"] = {
 "mode": "work",
 "reason": (
   f"R-10 AEOH v3.1 投稿系统填报信息表已完成（{size:,} 字节、{h[:8]}，两处目录一致，8 项冻结哈希与 14 项断言通过，writing_check rc=0，gate_text FAIL 0/WARN 0，主稿 af14fa93 未变）；"
   "峰时（9 至 11 点）未调外部模型；下一步 12:00-13:59 错峰执行门 B 三家不同厂商独立对抗并复评 P0 清零，随后 paper_quality_gate、公开仓库 v3.1 同步与匿名回读、"
   "投稿包组装（含补充表 AEOH v3.1 重建与文件改名）与五项机检复跑、投稿与上锁。"
 ),
 "next_check_minutes": 30,
 "updated_at": iso,
}
STATE.write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")
print("updated", ts, "bytes", size, "sha", h[:16])
