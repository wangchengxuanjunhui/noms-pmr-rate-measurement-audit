import json, subprocess, hashlib, os
from pathlib import Path
from datetime import datetime
root = Path(".").resolve()
mat = root/"论文流水线"/"阶段3-B-职业死亡测量审计"
src = root/"_src"/"round020_noms"/"retreat_r10"
rec = mat/"门A_逐页目检记录_en_v3.2_AEOH_20270102.md"
wc = subprocess.run(["python", r"_ops/scripts/writing_check.py", str(rec)], capture_output=True, text=True, encoding="utf-8", errors="replace")
print("writing_check rc=", wc.returncode, (wc.stdout or wc.stderr).strip()[-300:])
gt = subprocess.run(["python", os.path.expanduser(r"~/.dsh/skills/submission-gate/scripts/gate_text.py"), str(rec)], capture_output=True, text=True, encoding="utf-8", errors="replace")
print("gate_text rc=", gt.returncode, (gt.stdout or gt.stderr).strip()[-200:])
# hashes unchanged check
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
assert sha(mat/"Manuscript_en_v3.2_AEOH.md").startswith("683f33a3")
assert sha(mat/"GateA_proof_Manuscript_en_v3.2_AEOH.docx").startswith("bcb05e13")
assert sha(mat/"GateA_proof_Manuscript_en_v3.2_AEOH.pdf").startswith("c51a0e3c")
now = datetime.now().strftime("%Y-%m-%d %H:%M")
recsha = sha(rec)[:8]
prog = root/"论文流水线"/"退稿处理车道进度.md"
line = f"\n{now} ｜ 本轮涉阶段6 投稿前检查（R-10 第③步第十八段 AEOH v3.2 门A 21 页逐页目检），新版手册已读（2026-12-30） ｜ 退稿处理车道 R-10 推进（本地轻量，未调用外部模型，未投稿不上锁）：按需重读 00_运行手册.md 第十、十二节与 论文逻辑与AI使用自检_20261230.md 第一至五节，读 退稿处理任务池.md、退稿处理车道进度.md 与 论文要求总纲.md 要点。首项未完成 R-10，R-01 投稿入口 404 与指南页正文空外部阻塞维持（看板 T-0163，按不无限重试原则未复测）。对 v3.2 Gate A 校样（DOCX bcb05e13…、PDF c51a0e3c…、21 页、源稿 683f33a3…）逐页目检：110 dpi 渲染的 page_01 至 page_21 拼 11 张两页版图（gate_a_boards_aeoh_v3_2），全部 read_image 逐页看完，21 页无文字溢出页边、无表格吞正文、无表注与图注分离、无跨页断表、无乱码与旧刊或中文残留，页脚 Page X of 21 连续、行号 2 至 398 连续，Table 1 与 Table 2 同页完整（v3.2 修订的六个示意对与 Figure 2 五对加 occupation assault 补句显示无误）。写 门A_逐页目检记录_en_v3.2_AEOH_20270102.md（{rec.stat().st_size:,} 字节、SHA-256 {recsha}…，材料目录与 _src 逐字节一致），writing_check rc=0、gate_text FAIL 0 / WARN 0。未改 v3.2 源稿（683f33a3 未变）、Gate A 校样 DOCX（bcb05e13 未变）与 PDF（c51a0e3c 未变）、v3.1 与 v3.0 与 v2.2 稿、Annals 投稿包、原始数据、公开仓库、投稿锁与台账、A 车道与 PROGRESS.md，未投稿未上锁，R-10 保持未完成，状态 B 记 work。下一步错峰时段执行门 B v3.2 确认复评（至少 2 家含 1 家 v3.1 未参与厂商），随后投稿包组装、五项机检复跑与 T&F 投稿上锁。\n"
with prog.open("a", encoding="utf-8") as f: f.write(line)
pool = root/"论文流水线"/"退稿处理任务池.md"
txt = pool.read_text(encoding="utf-8")
anchor = "- [ ] R-01 《安全与环境学报》"
assert txt.count(anchor) == 1
entry = f" **{now} 状态（本轮涉阶段6 投稿前检查，R-10 第③步第十八段 AEOH v3.2 门 A 逐页目检，新版手册已读（2026-12-30））**：21 页 Gate A 校样（DOCX bcb05e13…、PDF c51a0e3c…、21 页、源稿 683f33a3…）逐页 read_image 目检完成（110 dpi 渲染 page_01 至 page_21 拼 11 张两页版图全部看完），页脚 Page X of 21 与行号 2 至 398 连续，无溢出与裁切与错位与乱码与旧刊残留，Table 1 与 Table 2 同页完整，判 PASS 无阻断项。写 门A_逐页目检记录_en_v3.2_AEOH_20270102.md（{rec.stat().st_size:,} 字节、SHA-256 {recsha}…，材料目录与 _src 一致），writing_check rc=0、gate_text FAIL 0 / WARN 0。未改 v3.2 源稿（683f33a3 未变）与校样与旧稿与原始数据与公开仓库与投稿锁台账与 A 车道与 PROGRESS.md，未投稿未上锁，R-10 保持未完成。下一步错峰时段门 B v3.2 确认复评（至少 2 家含 1 家 v3.1 未参与厂商），随后投稿包组装与五项机检复跑与 T&F 投稿上锁。\n\n"
txt = txt.replace(anchor, entry + anchor, 1)
pool.write_text(txt, encoding="utf-8")
st = root/"_ops"/"state"/"paper-lane-status.json"
d = json.loads(st.read_text(encoding="utf-8"))
d["B"] = {
  "mode": "work",
  "reason": f"R-10 AEOH v3.2 门 A 21 页逐页目检完成并写记录（{recsha}…，PASS 无阻断项，writing_check rc=0，gate_text FAIL0/WARN0），冻结哈希 683f33a3/bcb05e13/c51a0e3c 未变；下一步错峰时段门 B v3.2 确认复评（至少 2 家含 1 家 v3.1 未参与厂商），随后投稿包组装、五项机检复跑与 T&F 投稿上锁；R-01 投稿入口 404 外部阻塞维持。",
  "next_check_minutes": 30,
  "updated_at": datetime.now().strftime("%Y-%m-%dT%H:%M:%S")
}
st.write_text(json.dumps(d, ensure_ascii=False, indent=2), encoding="utf-8")
print("pool lines:", len(txt.splitlines()), "progress appended, state updated", d["B"]["updated_at"])
