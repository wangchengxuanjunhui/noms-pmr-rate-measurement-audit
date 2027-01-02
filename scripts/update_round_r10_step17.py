# -*- coding: utf-8 -*-
import json, shutil, subprocess, sys
from pathlib import Path
from datetime import datetime
sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
STAGE3 = ROOT / "论文流水线" / "阶段3-B-职业死亡测量审计"
SRC = ROOT / "_src" / "round020_noms" / "retreat_r10"
NOW = datetime.now().strftime("%Y-%m-%dT%H:%M:%S")
record = """# AEOH v3.2 Gate A 校样与门 C 机械复检记录（2027-01-02）

- 新版手册已读（2026-12-30）。
- 源稿 Manuscript_en_v3.2_AEOH.md，205 行，32,677 字节，SHA-256 683f33a3e6d1d3cc4a9852f577f918b28f14de01e15fd616ebdc71706fc6a546，构建前后未变。
- Gate A 校样 GateA_proof_Manuscript_en_v3.2_AEOH.docx（2,876,999 字节，SHA-256 bcb05e134dff0dc3b7429631ac52653742f8a39177a3b6eabde2268e2fbfe95c）与 .pdf（578,467 字节，SHA-256 c51a0e3c5fa8f7e868033f31600d56ae199b4c9045018b45a27f17c3e6e07a03，21 页，4,522 词），由 build_gate_a_proof_en_v3.2_AEOH.py 构建。verify_gate_a_proof_en_v3.2_AEOH.py 30 项断言 0 失败，覆盖页脚 Page X of 21 每页 1 次、行号 2 至 398 连续、3 表 137 个非空单元格与源稿一致、3 图嵌入与源 PNG 一致、无模板与旧刊与中文残留、单一作者兼通讯。
- 门 C 机械检查 gate_text.py 对校样 DOCX 字数 29,504，FAIL 0 / WARN 0，结论可交付。口径清单保留 2 条需人眼核对，为 Table 1 表注与 Figure 3 表注。
- 其他机检：check_table_citations.py PASS（主表首次引用顺序 [1, 2, 3]，歧义 0），check_correspondence_email.py PASS，check_sole_author_scie.py PASS，paper_quality_gate.py PASS 100/100（创新性 40/40，学术性 30/30，论文质量 30/30）。
- 未执行：21 页逐页 read_image 目检留待下一轮，门 B v3.2 确认复评、公开仓库 v3.2 同步与投稿包组装随后推进。
- 范围声明：未改 Manuscript_en_v3.2_AEOH.md 与 v3.1 与 v3.0 与 v2.2 稿、原始数据、公开仓库、投稿锁与台账、A 车道与 PROGRESS.md，未投稿未上锁。
"""
rec_path = STAGE3 / "GateA校样与门C复检记录_AEOH_v3.2_20270102.md"
rec_path.write_text(record, encoding="utf-8")
shutil.copy2(rec_path, SRC / rec_path.name)
for cmd in ([sys.executable, str(ROOT / "_ops" / "scripts" / "writing_check.py"), str(rec_path)],
            [sys.executable, str(ROOT / "_ops" / "scripts" / "writing_check.py"), str(STAGE3 / "Manuscript_en_v3.2_AEOH.md")],
            [sys.executable, r"C:\Users\ThinkBook\.dsh\skills\submission-gate\scripts\gate_text.py", str(rec_path)]):
    r = subprocess.run(cmd, capture_output=True, text=True, encoding="utf-8", errors="replace")
    print("CMD", Path(cmd[-1]).name, "RC", r.returncode)
    print((r.stdout or r.stderr)[-400:])

entry = f"2027-01-02 12:24 ｜ 本轮涉阶段6 投稿前检查（R-10 第③步第十七段 AEOH v3.2 Gate A 校样重建与门 C 改检），新版手册已读（2026-12-30） ｜ 退稿处理车道 R-10 推进（本地轻量，未调用外部模型，未投稿不上锁）：按需重读 00_运行手册.md 第十、十二节与 论文逻辑与AI使用自检_20261230.md 第一至五节，读 退稿处理任务池.md、退稿处理车道进度.md 与 论文要求总纲.md 要点。首项未完成 R-10，R-01 投稿入口 404 与指南页正文空外部阻塞维持（看板 T-0163，按不无限重试原则未复测）。按 v3.2 源稿（SHA-256 683f33a3…）重建 Gate A 校样 GateA_proof_Manuscript_en_v3.2_AEOH.docx（2,876,999 字节、bcb05e13…）与 .pdf（578,467 字节、c51a0e3c…、21 页、4,522 词），verify_gate_a_proof_en_v3.2_AEOH.py 30 项断言 0 失败（页脚 Page X of 21 每页 1 次、行号 2 至 398 连续、3 表 137 个非空单元格、3 图与源 PNG 一致、无模板旧刊与中文残留），渲染 21 页至 gate_a_pages_aeoh_v3_2 待下一轮逐页 read_image。门 C 复检：gate_text 对校样 DOCX FAIL 0 / WARN 0（29,504 字），check_table_citations PASS（首次引用顺序 [1, 2, 3]、歧义 0），check_correspondence_email PASS，check_sole_author_scie PASS，paper_quality_gate PASS 100/100（创新性 40/40、学术性 30/30、论文质量 30/30）。写 GateA校样与门C复检记录_AEOH_v3.2_20270102.md 并同步 _src，writing_check 通过。未改 v3.2 源稿与 v3.1 与 v3.0 与 v2.2 稿、原始数据、公开仓库、投稿锁与台账、A 车道与 PROGRESS.md，未投稿未上锁，R-10 保持未完成。下一步逐页目检 21 页并写门 A 记录，随后错峰门 B v3.2 确认复评（至少 2 家含 1 家 v3.1 未参与厂商）与投稿包组装与五项机检复跑与投稿上锁。\n"
prog = ROOT / "论文流水线" / "退稿处理车道进度.md"
with prog.open("a", encoding="utf-8") as f:
    f.write("\n" + entry)
pool = ROOT / "论文流水线" / "退稿处理任务池.md"
txt = pool.read_text(encoding="utf-8")
lines = txt.splitlines(keepends=True)
if "第③步第十七段" not in txt:
    idx = next(i for i, l in enumerate(lines) if "第③步第十五段" in l)
    add = ["\n", " **2027-01-02 12:24 状态（本轮涉阶段6 投稿前检查，R-10 第③步第十七段 AEOH v3.2 Gate A 校样重建与门 C 复检，新版手册已读（2026-12-30））**：按 v3.2 源稿 683f33a3… 重建 Gate A 校样 DOCX（2,876,999 字节、bcb05e13…）与 PDF（578,467 字节、c51a0e3c…、21 页、4,522 词），verify_gate_a_proof_en_v3.2_AEOH.py 30 项断言 0 失败，gate_text 对校样 DOCX FAIL 0 / WARN 0，check_table_citations PASS（[1, 2, 3]），check_correspondence_email PASS，check_sole_author_scie PASS，paper_quality_gate PASS 100/100（40/30/30），写 GateA校样与门C复检记录_AEOH_v3.2_20270102.md 并同步 _src，writing_check 通过。21 页已渲染至 gate_a_pages_aeoh_v3_2，待下一轮逐页目检。未改 v3.2 源稿与旧稿、原始数据、公开仓库、投稿锁台账、A 车道与 PROGRESS.md，未投稿未上锁，R-10 保持未完成。下一步逐页目检 21 页并写门 A 记录，随后错峰门 B v3.2 确认复评与投稿包组装与投稿上锁。\n"]
    lines[idx+1:idx+1] = add
    pool.write_text("".join(lines), encoding="utf-8")
state_path = ROOT / "_ops" / "state" / "paper-lane-status.json"
state = json.loads(state_path.read_text(encoding="utf-8"))
state["B"] = {"mode": "work", "reason": "R-10 AEOH v3.2 Gate A 校样已按源稿 683f33a3… 重建并验证（DOCX bcb05e13…，PDF c51a0e3c…，21 页，verify 30/30 PASS，gate_text FAIL0/WARN0，check_table_citations/correspondence/sole_author PASS，paper_quality_gate 100/100）；21 页已渲染至 gate_a_pages_aeoh_v3_2，下一步逐页 read_image 目检并写门 A 记录，随后错峰门 B v3.2 确认复评（至少 2 家含 1 家 v3.1 未参与厂商）与投稿包组装与投稿上锁；R-01 投稿入口 404 外部阻塞维持。", "next_check_minutes": 30, "updated_at": NOW}
state_path.write_text(json.dumps(state, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("DONE", NOW)
