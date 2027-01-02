# -*- coding: utf-8 -*-
import hashlib, json, shutil, subprocess, sys, datetime
from pathlib import Path

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
S3 = ROOT / "论文流水线" / "阶段3-B-职业死亡测量审计"
SRC = ROOT / "_src" / "round020_noms" / "retreat_r10"

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

# copy innovation doc to stage3
innov = SRC / "创新性评估_AEOH_v3_20270102.md"
shutil.copy2(innov, S3 / innov.name)
assert sha(innov) == sha(S3 / innov.name)

docs = [S3 / "数字对账_en_v3.0_AEOH_20270102.md",
        S3 / "STROBE_checklist_en_v3.0_AEOH.md",
        S3 / "创新性评估_AEOH_v3_20270102.md"]
wc = ROOT / "_ops" / "scripts" / "writing_check.py"
gt = Path(r"C:\Users\ThinkBook\.dsh\skills\submission-gate\scripts\gate_text.py")
gate_results = {}
for d in docs:
    out = {}
    for name, cmd in (("writing_check", [sys.executable, str(wc), str(d)]),
                      ("gate_text", [sys.executable, str(gt), str(d)])):
        r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
        lines = [l for l in (r.stdout + "\n" + r.stderr).splitlines() if l.strip()]
        out[name] = {"rc": r.returncode, "tail": lines[-4:]}
    gate_results[d.name] = out
print("GATES:")
for k, v in gate_results.items():
    print(k, json.dumps(v, ensure_ascii=False))

# append progress line
now = datetime.datetime.now()
ts = now.strftime("%Y-%m-%d %H:%M")
h_num = sha(S3 / "数字对账_en_v3.0_AEOH_20270102.md")
h_str = sha(S3 / "STROBE_checklist_en_v3.0_AEOH.md")
h_inn = sha(S3 / "创新性评估_AEOH_v3_20270102.md")
sizes = {p.name: p.stat().st_size for p in docs}
wc_summary = "; ".join(f"{k} writing_check rc={v['writing_check']['rc']} gate_text rc={v['gate_text']['rc']}" for k, v in gate_results.items())
line = (
    f"{ts} ｜ 本轮涉阶段4改稿（R-10 第③步第二段 v3.0 数字对账与 STROBE 重建与创新性评估更新），新版手册已读（2026-12-30） ｜ "
    "退稿处理车道 R-10 推进（本地轻量，未投稿不上锁）：按需重读 00_运行手册.md 第十、十二节与 论文逻辑与AI使用自检_20261230.md 第二至五节，"
    "读 退稿处理任务池.md、退稿处理车道进度.md 与 论文要求总纲.md 要点。首项未完成 R-10，R-01 投稿入口 404 与指南页正文空外部阻塞维持（看板 T-0163，按不无限重试原则未复测）。"
    f"写 数字对账_en_v3.0_AEOH_20270102.md（{sizes['数字对账_en_v3.0_AEOH_20270102.md']:,} 字节、SHA-256 {h_num[:8]}…，材料目录与 _src/round020_noms/retreat_r10 两处一致），"
    "108 项断言 0 失败（输入冻结 6 项与 AEOH 硬项 14 项与 v2.2 回归无新数字 token 2 项与阶段 2 主结果与敏感性 headline 40 项与关键值 35 项与 STROBE 锚点覆盖率 4 项），"
    "标题 73 字符不超过 75，非结构摘要 179 词不超过 200，正文 3,794 词空白分词不超过 4,000，31 条文献按首现 1 至 31 全部被引含 4 条 AEOH 本刊自引（第 7、26、27、28 条），Table 1 至 3 数字多重集与 v2.2 相同，唯一新增数字 token 为 0 来自新表述 below 0, 0.5 and 0.7 thresholds。"
    f"写 STROBE_checklist_en_v3.0_AEOH.md（{sizes['STROBE_checklist_en_v3.0_AEOH.md']:,} 字节、SHA-256 {h_str[:8]}…，两处一致），34 子项 Reported 31 项与 N/A 3 项（6b、14c、16c）与 Partial 0 与 Pending 0，Reported 覆盖率 31/31=100.0%，33 个 v2.2 旧行锚点经段落 Dice 映射最小相似度 0.406、0 警告，全部锚点指向 v3.0 非空行，引用方括号编号已从说明列移除以免旧编号误引。"
    f"写 创新性评估_AEOH_v3_20270102.md（{sizes['创新性评估_AEOH_v3_20270102.md']:,} 字节、SHA-256 {h_inn[:8]}…，两处一致），AEOH 改投目标实质自评 36/40 达门槛（研究空白 9、贡献增量 9、最接近 3 篇 9、最笨基准 9），新增政策与监测含义增量与 4 条 AEOH 本刊自引定位，含经验库学习应用 4 条（根因 G 换刊冻结与编辑初筛五问、根因 C scope 契合、本刊自引硬门槛、要求文档硬项前置）。"
    f"文档门禁：{wc_summary}。"
    "未改 Manuscript_en_v3.0_AEOH.md（db5adb1c… 未变）与 v2.2 稿与 Annals 投稿包、原始数据、公开仓库、投稿锁与台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-10 保持未完成；状态 B 记 work，"
    "下一步第③步第三段 v3.0 模板重排与投稿前检查记录，随后门 B 三家复评、门 A 逐页、门 C、paper_quality_gate、公开仓库与投稿包终检。"
)
prog = ROOT / "论文流水线" / "退稿处理车道进度.md"
with prog.open("a", encoding="utf-8") as f:
    f.write("\n" + line + "\n")

# update lane state B key
st = ROOT / "_ops" / "state" / "paper-lane-status.json"
data = json.loads(st.read_text(encoding="utf-8"))
data["B"] = {
    "mode": "work",
    "reason": "R-10 第③步第二段完成：v3.0 数字对账 PASS 108/108、STROBE v3.0 覆盖 31/31=100%、创新性 36/40；下一步 v3.0 模板重排与投稿前检查记录，随后门 B/门 A/门 C/paper_quality_gate/公开仓库与投稿包",
    "next_check_minutes": 30,
    "updated_at": now.strftime("%Y-%m-%dT%H:%M:%S"),
}
st.write_text(json.dumps(data, ensure_ascii=False, indent=2), encoding="utf-8")
print("PROGRESS_APPENDED lines=", len(prog.read_text(encoding="utf-8").splitlines()))
print("STATE_B=", json.dumps(data["B"], ensure_ascii=False))
