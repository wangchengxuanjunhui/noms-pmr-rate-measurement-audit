# -*- coding: utf-8 -*-
"""Update lane progress, task pool and lane status for R-10 step 3a (v3.0 upgrade)."""
import datetime
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
ROOT = r"C:\Users\ThinkBook\Desktop\MyAIWork"
now = datetime.datetime.now()
ts = now.strftime("%Y-%m-%d %H:%M")
iso = now.strftime("%Y-%m-%dT%H:%M:%S")

progress_path = os.path.join(ROOT, "论文流水线", "退稿处理车道进度.md")
pool_path = os.path.join(ROOT, "论文流水线", "退稿处理任务池.md")
state_path = os.path.join(ROOT, "_ops", "state", "paper-lane-status.json")

progress_line = (
    f"{ts} ｜ 本轮涉阶段4改稿（按 AEOH 标准做 v3.0 实质内容升级），新版手册已读（2026-12-30） ｜ "
    "退稿处理车道 R-10 推进（第③步第一段 v3.0 实质内容升级，本地轻量，未投稿不上锁）：按需重读 00_运行手册.md 第十、十二节与 论文逻辑与AI使用自检_20261230.md 第二至五节，读 退稿处理任务池.md、退稿处理车道进度.md 与 论文要求总纲.md 要点。首项未完成 R-10，R-01 投稿入口 404 与指南页正文空外部阻塞维持（看板 T-0163，按不无限重试原则未复测）。写 Manuscript_en_v3.0_AEOH.md（32,607 字节、206 行、SHA-256 db5adb1c…）：标题 PMR and Age-Adjusted Rate Disagreement in US Occupational Mortality, 2023 共 73 字符（≤75），非结构摘要 179 词（≤200），非参考文献全文 3,794 词（空白分词）与 3,990 词（measure_v22 同口径粗计）均 ≤4,000，正文 Introduction 至 Conclusions 2,628 词；保留 A 至 F 六种定义、Table 1 至 3、Figure 1 至 3、Supplementary Table A1 至 A9 与 NCHS 外部对照全部数字证据，新增 AEOH 政策与监测含义段；参考文献 31 条（原 27 条），新增 4 条 AEOH 本刊自引并经 cite_batch 4/4 ok 与 cite_export 取元数据（Ronaldson 2025 编号 7、Doney 2021 编号 26、Guimarães 2021 编号 27、Gómez-García 2023 编号 28，Introduction 与 Discussion 实质引用），引用编号按首次出现重排且 31 条全部被引；Declarations 压缩为 136 词并保留 AI 与利益冲突披露。构建脚本 build_en_v3.0_AEOH.py 45,193 字节 b07a9fc4… 与正文源 body_v3.0_AEOH.txt 24,871 字节 f5589cb2… 与结果 json，8 项结构断言全部通过；writing_check 通过（破折号 0、分号 0、省略号 0、AI 腔无），gate_text FAIL 0 / WARN 0。写 v3.0内容升级记录_R-10_AEOH_20270102.md（3,965 字节、8b7f2f45…，材料目录与 _src/round020_noms/retreat_r10 两处逐字节一致），writing_check 通过、gate_text FAIL 0 / WARN 0。未改 v2.2 稿（37,720 字节 d1754a63… 未变）与 Annals 投稿包、原始数据、公开仓库、投稿锁与台账、A 车道与 PROGRESS.md，未投稿未上锁，R-10 保持未完成；状态 B 记 work，下一步第③步第二段按 v3.0 重建数字对账与 STROBE 并更新创新性评估至至少 36/40，随后门 B 三家复评、门 A、门 C、paper_quality_gate、公开仓库、投稿包与投稿。"
)

pool_line = (
    f" **{ts} 状态（新版手册已读（2026-12-30））**：第③步第一段 v3.0 实质内容升级完成，写 Manuscript_en_v3.0_AEOH.md（32,607 字节、206 行、SHA-256 db5adb1c…）：标题 73 字符（≤75）、非结构摘要 179 词（≤200）、非参考文献全文 3,794 词（粗计 3,990）均 ≤4,000、正文 2,628 词；保留 A 至 F 六种定义、Table 1 至 3、Figure 1 至 3、Supplementary Table A1 至 A9 与 NCHS 外部对照全部数字证据，新增 AEOH 政策与监测含义段；参考文献 31 条含 4 条 AEOH 本刊自引（编号 7、26、27、28，DOI 经 cite_batch 4/4 ok 与 cite_export 验真），引用编号按首次出现重排且 31 条全部被引；Declarations 136 词保留 AI 与利益冲突披露；构建脚本 build_en_v3.0_AEOH.py 与正文源 body_v3.0_AEOH.txt 与结果 json，8 项结构断言全部通过，writing_check 通过、gate_text FAIL 0 / WARN 0；写 v3.0内容升级记录_R-10_AEOH_20270102.md（3,965 字节、8b7f2f45…，材料目录与 _src 一致）。未改 v2.2 稿（d1754a63… 未变）与 Annals 投稿包、原始数据、公开仓库、投稿锁与台账、A 车道与 PROGRESS.md，未投稿未上锁，R-10 保持未完成。下一步第③步第二段按 v3.0 重建数字对账与 STROBE 并更新创新性评估至至少 36/40，随后门 B 三家复评、门 A、门 C、paper_quality_gate、公开仓库、投稿包与投稿。"
)

# 1. append progress
old = open(progress_path, encoding="utf-8").read()
if not old.endswith("\n"):
    old += "\n"
with open(progress_path, "w", encoding="utf-8", newline="\n") as f:
    f.write(old + progress_line + "\n")

# 2. insert task pool status before R-01 item
lines = open(pool_path, encoding="utf-8").read().splitlines()
idx = next(i for i, l in enumerate(lines) if l.strip().startswith("- [ ] R-01"))
# insert after the last R-10 line (immediately before R-01)
if pool_line.strip() in "\n".join(lines):
    raise SystemExit("pool status already present")
lines.insert(idx, pool_line)
with open(pool_path, "w", encoding="utf-8", newline="\n") as f:
    f.write("\n".join(lines) + "\n")

# 3. state json B
state = json.load(open(state_path, encoding="utf-8"))
state["B"] = {
    "mode": "work",
    "reason": "R-10 第③步第一段 v3.0 实质内容升级完成：Manuscript_en_v3.0_AEOH.md 标题 73 字符、非结构摘要 179 词、非参考文献全文 3,794 词（粗计 3,990）≤4,000、31 条参考文献含 4 条 AEOH 本刊自引，六定义与全部数字证据保留并新增政策含义，writing_check 通过、gate_text FAIL 0/WARN 0；下一步重建数字对账 v3.0 与 STROBE v3.0、更新创新性评估至 ≥36/40",
    "next_check_minutes": 30,
    "updated_at": iso,
}
with open(state_path, "w", encoding="utf-8", newline="\n") as f:
    json.dump(state, f, ensure_ascii=False, indent=1)
    f.write("\n")

print("progress_lines", len(open(progress_path, encoding="utf-8").read().splitlines()))
print("pool_lines", len(lines))
print("state_updated_at", iso)
print("files_ok", os.path.exists(progress_path), os.path.exists(pool_path), os.path.exists(state_path))
