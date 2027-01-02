#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Append R-10 step 3f progress line and update B-lane status JSON."""

from __future__ import annotations

import json
from datetime import datetime
from pathlib import Path

WORK = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
PROGRESS = WORK / "论文流水线" / "退稿处理车道进度.md"
STATUS = WORK / "_ops" / "state" / "paper-lane-status.json"

now = datetime.now()
ts = now.strftime("%Y-%m-%d %H:%M")
iso = now.strftime("%Y-%m-%dT%H:%M:%S")

entry = (
    f"{ts} ｜ 本轮涉阶段6投稿前检查（R-10 第③步第九段 AEOH v3.1 门B提示词包本地重建与磁盘核验），"
    "新版手册已读（2026-12-30） ｜ 退稿处理车道 R-10 推进（本地轻量，未投稿不上锁）：按需重读 00_运行手册.md 第十、十二节"
    "与 论文逻辑与AI使用自检_20261230.md 第一至五节，读 退稿处理任务池.md、退稿处理车道进度.md 与 论文要求总纲.md 要点。"
    "首项未完成 R-10，R-01 投稿入口 404 与指南页正文空外部阻塞维持（看板 T-0163，按不无限重试原则未复测）。"
    f"{now.strftime('%H:%M')} 属峰时（9 至 11 点），按错峰令本轮不调用外部模型。核验发现上一轮 09:38 进度与状态记录的三件提示词、"
    "run_gateB_aeoh_v31.py 与 meta 在磁盘缺失，本轮实测重建：写 run_gateB_aeoh_v31.py 并运行，生成 "
    "gateB_aeoh_v31_prompt_deepseek.txt（62,943 字符、63,221 字节、SHA-256 2cae8fd4…）、"
    "gateB_aeoh_v31_prompt_zhipu.txt（62,924 字符、63,202 字节、SHA-256 477a2534…）、"
    "gateB_aeoh_v31_prompt_qwen_local.txt（42,759 字符、42,967 字节、SHA-256 1c700413…）与 "
    "gateB_aeoh_v31_meta.json（1,712 字节，status=prompts_built_not_launched）。"
    "构建脚本断言冻结输入通过：主稿 Manuscript_en_v3.1_AEOH.md 32,607 字节 SHA-256 af14fa93…，"
    "STROBE_checklist_en_v3.1_AEOH.md 19,739 字节 SHA-256 01df7336…。提示词抽检全部命中：AEOH 目标刊要求与 Aims & Scope 原文、"
    "v3.0 至 v3.1 表号互换核验、四问、P0/P1/P2 严重度定义与末六字段输出格式；DeepSeek 与 Zhipu 含 STROBE 全文，qwen_local 仅主稿。"
    "未调用外部模型接口，未改 Manuscript_en_v3.1_AEOH.md 与 v3.0 与 v2.2 稿、原始数据、公开仓库、投稿锁与台账、A 车道与 PROGRESS.md，"
    "R-10 保持未完成。未完成 4 项不变（门 B 三家复评 12:00 至 13:59 错峰执行、paper_quality_gate、公开仓库同步、投稿包与三项作者机检）。"
)

old = PROGRESS.read_text(encoding="utf-8")
if "第九段 AEOH v3.1 门B提示词包本地重建与磁盘核验" in old:
    raise SystemExit("progress line already present")
with PROGRESS.open("a", encoding="utf-8", newline="") as fh:
    if not old.endswith("\n"):
        fh.write("\n")
    fh.write("\n" + entry + "\n")

state = json.loads(STATUS.read_text(encoding="utf-8"))
state["B"] = {
    "mode": "work",
    "reason": (
        "R-10 AEOH v3.1 门B三厂商提示词包已本地实测重建并校核（run_gateB_aeoh_v31.py，"
        "deepseek 62,943 字符 2cae8fd4…、zhipu 62,924 字符 477a2534…、qwen_local 42,759 字符 1c700413…，"
        "meta status=prompts_built_not_launched，主稿 af14fa93 与 STROBE 01df7336 冻结）；峰时未调外部模型；"
        "下一步可本地推进投稿包（Title Page、Cover Letter、填报信息表）与 paper_quality_gate 预检，"
        "12:00-13:59 错峰执行门B三家复评，随后公开仓库同步、投稿包终检与三项作者机检复跑。"
    ),
    "next_check_minutes": 30,
    "updated_at": iso,
}
STATUS.write_text(json.dumps(state, ensure_ascii=False, indent=2), encoding="utf-8")

print("progress_appended_at:", ts)
print("status_updated_at:", iso)
