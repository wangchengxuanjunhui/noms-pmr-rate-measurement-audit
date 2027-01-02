import hashlib, json, pathlib
from datetime import datetime

W = pathlib.Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
PROG = W / "论文流水线/退稿处理车道进度.md"
POOL = W / "论文流水线/退稿处理任务池.md"
STATE = W / "_ops/state/paper-lane-status.json"
MAT = W / "论文流水线/阶段3-B-职业死亡测量审计"
SRC = W / "_src/round020_noms/retreat_r10"
OUT = MAT / "Supplementary_Appendix_AEOH_v3.1_20270102.md"
REC = MAT / "Supplementary_AEOH_v3.1_重建记录_20270102.md"

sha = lambda p: hashlib.sha256(p.read_bytes()).hexdigest()
assert OUT.read_bytes() == (SRC / OUT.name).read_bytes()
assert REC.read_bytes() == (SRC / REC.name).read_bytes()
h_out = sha(OUT)
h_rec = sha(REC)
size_out = OUT.stat().st_size
size_rec = REC.stat().st_size
assert h_out.startswith("a1cfe067") and h_rec.startswith("1df7471d")

now = datetime.now()
ts = now.strftime("%Y-%m-%d %H:%M")
iso = now.strftime("%Y-%m-%dT%H:%M:%S")
segment = "第十二段 AEOH v3.1 补充表独立文件重建"

entry = (
    f"{ts} ｜ 本轮涉阶段6投稿前检查（R-10 第③步{segment}），新版手册已读（2026-12-30） ｜ "
    "退稿处理车道 R-10 推进（本地轻量，未调用外部模型，未投稿不上锁）："
    "按需重读 00_运行手册.md 第十、十二节与 论文逻辑与AI使用自检_20261230.md 第一至五节，"
    "读 退稿处理任务池.md、退稿处理车道进度.md 与 论文要求总纲.md 要点。首项未完成 R-10，"
    "R-01 投稿入口 404 与指南页正文空外部阻塞维持（看板 T-0163，按不无限重试原则未复测）。"
    f"写 Supplementary_Appendix_AEOH_v3.1_20270102.md（{size_out:,} 字节、319 行、SHA-256 {h_out[:8]}，"
    "材料目录与 _src 逐字节一致），由冻结附录 v2.2（32,428 字节、4b4f4ab4）与 Table A9（2,998 字节、cfd433a3）重建，"
    "只改第 3 行副标题为 AEOH 主稿题名、第 5 行稿件指针与期刊名与日期、Table A9 并入并统一为 ### Table A9 格式，"
    "A1 至 A8 其余行逐字保留，A9 表体逐字保留，数字改动 0。"
    f"构建脚本 build_supp_aeoh_v31.py 341 项断言 0 失败，258 个表格行与来源逐行相等，A1 至 A9 标题各 1 次，"
    "旧标识 Annals 与 v2.2 与 31 December 2026 与 Original article 全文 0 命中，来源哈希未变。"
    f"写 Supplementary_AEOH_v3.1_重建记录_20270102.md（{size_rec:,} 字节、SHA-256 {h_rec[:8]}，两处一致），"
    "writing_check 通过、gate_text 对附录与记录均 FAIL 0 与 WARN 0、writing-gate 附录 PASS（AI 率 54.9 low，防御性 0，AI 腔 0）。"
    "未改 Manuscript_en_v3.1_AEOH.md（af14fa93 未变）与 STROBE 与 Gate A 校样与 Title Page 与 Cover Letter 与投稿系统填报信息表、"
    "原始数据、公开仓库、投稿锁与台账、A 车道与 PROGRESS.md，R-10 保持未完成。"
    "下一步峰时继续本地轻量推进 paper_quality_gate 与五项机检复跑或公开仓库 v3.1 同步，"
    "12:00 至 13:59 错峰执行门 B 三家不同厂商复评 P0 清零，随后投稿包组装与投稿上锁。"
)

p = PROG.read_text(encoding="utf-8")
assert segment not in p, "already appended"
with PROG.open("a", encoding="utf-8", newline="") as f:
    if not p.endswith("\n"):
        f.write("\n")
    f.write("\n" + entry + "\n")

pool_line = (
    f" **{now.strftime('%Y-%m-%d')} {now.strftime('%H:%M')} 状态（本轮涉阶段6投稿前检查（R-10 第③步{segment}），"
    "新版手册已读（2026-12-30））**："
    f"写 Supplementary_Appendix_AEOH_v3.1_20270102.md（{size_out:,} 字节、319 行、SHA-256 {h_out[:8]}，材料目录与 _src 一致），"
    "并入 Table A9，只改副标题与稿件指针与期刊名与日期与表号格式，A1 至 A8 其余行与 A9 表体逐字保留，数字改动 0，"
    "341 项断言 0 失败，258 个表格行一致；写重建记录（"
    f"{size_rec:,} 字节、{h_rec[:8]}），writing_check 通过、gate_text FAIL 0 与 WARN 0、writing-gate PASS（AI 率 54.9 low）。"
    "未改 Manuscript_en_v3.1_AEOH.md（af14fa93 未变）与 STROBE 与 Gate A 校样与 Title Page 与 Cover Letter 与投稿系统表、"
    "原始数据、公开仓库、投稿锁与台账、A 车道与 PROGRESS.md，未投稿未上锁，R-10 保持未完成。"
    "下一步峰时本地 paper_quality_gate 与五项机检复跑或公开仓库 v3.1 同步，12:00 至 13:59 错峰门 B 三家不同厂商复评 P0 清零，"
    "随后投稿包组装与投稿上锁。"
)
pool = POOL.read_text(encoding="utf-8")
anchor = None
for line in pool.splitlines():
    if "2027-01-02 09:48 状态（本轮涉阶段6投稿前检查（R-10 第③步第十一段" in line:
        anchor = line
        break
assert anchor is not None, "anchor not found"
assert pool_line.strip() not in pool, "pool line already present"
POOL.write_text(pool.replace(anchor, anchor + "\n" + pool_line, 1), encoding="utf-8")

state = json.loads(STATE.read_text(encoding="utf-8"))
state["B"] = {
    "mode": "work",
    "reason": (
        f"R-10 AEOH v3.1 补充表独立文件重建完成（{size_out:,} 字节、319 行、{h_out[:8]}，A1 至 A9 并入，"
        "数字改动 0，341 项断言 0 失败，两处目录一致，writing_check rc=0，gate_text FAIL 0/WARN 0，writing-gate PASS，"
        "主稿 af14fa93 与 STROBE 与 Gate A 校样未变）；峰时未调外部模型；"
        "下一步本地 paper_quality_gate 与五项机检复跑、公开仓库 v3.1 同步与匿名回读，"
        "12:00-13:59 错峰门 B 三家不同厂商独立对抗并复评 P0 清零，随后投稿包组装与投稿上锁。"
    ),
    "next_check_minutes": 30,
    "updated_at": iso,
}
STATE.write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")
print("updated", ts, size_out, h_out[:16], size_rec, h_rec[:16])
