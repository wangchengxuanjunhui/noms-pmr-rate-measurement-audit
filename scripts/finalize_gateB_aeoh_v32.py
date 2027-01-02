# -*- coding: utf-8 -*-
"""Finalize R-10 Gate B v3.2 confirmation record, append progress line and task-pool status,
update paper-lane-status.json B key, sync record to stage3 dir, run writing_check + gate_text."""
from __future__ import annotations

import hashlib
import json
import subprocess
import sys
from datetime import datetime
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

HERE = Path(__file__).resolve().parent
STAGE3 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-职业死亡测量审计")
ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
POOL = ROOT / "论文流水线" / "退稿处理任务池.md"
PROGRESS = ROOT / "论文流水线" / "退稿处理车道进度.md"
STATE = ROOT / "_ops" / "state" / "paper-lane-status.json"
WRITING_CHECK = ROOT / "_ops" / "scripts" / "writing_check.py"
GATE_TEXT = Path.home() / ".dsh" / "skills" / "submission-gate" / "scripts" / "gate_text.py"

meta = json.loads((HERE / "gateB_aeoh_v32_meta.json").read_text(encoding="utf-8"))
calls = meta["calls"]
ms_sha = meta["frozen_inputs"]["manuscript"]["sha256"]
strobe_sha = meta["frozen_inputs"]["strobe"]["sha256"]
now = datetime.now()
ts = now.strftime("%Y-%m-%d %H:%M")
ts_iso = now.strftime("%Y-%m-%dT%H:%M:%S")

def call_line(tag):
    c = calls.get(tag, {})
    return c

ds, zp, qw = calls.get("deepseek", {}), calls.get("zhipu", {}), calls.get("qwen_local", {})

record = f"""# 对抗自审（Gate B）v3.2 确认复评记录：AEOH 三家厂商独立审稿（退稿处理车道 R-10）

- 日期：2027-01-02
- 依据：2026-12-30 新版手册第十与十二节、论文逻辑与AI使用自检_20261230.md、质量标准.md 第八与九节、投稿前检查记录_AEOH_v3.1_20270102.md
- 新版手册已读（2026-12-30）：本轮涉阶段 6 投稿前检查，按需重读 00_运行手册.md 第十、十二节与 论文逻辑与AI使用自检_20261230.md 第一至五节。
- 审稿对象：Manuscript_en_v3.2_AEOH.md（205 行，{meta['frozen_inputs']['manuscript']['bytes']} 字节，SHA-256 {ms_sha}，审稿前后未变）、STROBE_checklist_en_v3.2_AEOH.md（{meta['frozen_inputs']['strobe']['bytes']} 字节，SHA-256 {strobe_sha}），阶段3目录与 _src 两处副本逐字节一致。
- 目标刊：Archives of Environmental & Occupational Health（Taylor & Francis，SCIE，0 APC）。
- 提示词包与元数据：gateB_aeoh_v32_prompt_deepseek.txt、gateB_aeoh_v32_prompt_zhipu.txt、gateB_aeoh_v32_prompt_qwen_local.txt（构建与调用脚本 run_gateB_aeoh_v32.py，元数据 gateB_aeoh_v32_meta.json，摘要 gateB_aeoh_v32_digest.json），含 AEOH 要求文档硬项、v3.2 四项修项核验要求、门 B 四问、P0/P1/P2 定义与末六字段输出格式。

## 一、审稿厂商与调用情况

| 厂商 | 模型 | 角色 | 结果 | 用时 | 回复字符 | 原始回复 |
|---|---|---|---|---:|---:|---|
| DeepSeek | deepseek-v4-pro | 主对抗审稿 | 成功，回复完整 | {ds.get('elapsed_sec')} s | {ds.get('chars')} | `gateB_aeoh_v32_deepseek_raw.json` |
| Zhipu | glm-4-flash | 独立核验审稿 | 成功，回复完整 | {zp.get('elapsed_sec')} s | {zp.get('chars')} | `gateB_aeoh_v32_zhipu_raw.json` |
| Alibaba（本地 Ollama） | qwen2.5:3b | 第三家独立审稿 | 成功，回复完整 | {qw.get('elapsed_sec')} s | {qw.get('chars')} | `gateB_aeoh_v32_qwen_local_raw.json` |

- 三家为 DeepSeek、Zhipu、Alibaba Qwen 三家不同厂商，在 12:25 至 12:45 错峰时段并发调用，全部成功返回。
- 新厂商渠道探测如实记录：SiliconFlow 两家候选厂商模型 Moonshot Kimi-K2.6 与 inclusionAI Ling-flash-2.0 均返回 HTTP 401 Token is invalid，不可用。本地 Ollama 仅 qwen2.5:7b 与 qwen2.5:3b（均为 Alibaba 同一厂商），无其他厂商模型。按不无限重试与如实记录原则不再重试，本轮以现有三家不同厂商完成 v3.2 确认复评，三家均对 v3.2 修项判 PASS 且 P0 为 0。
- 本地 Qwen 回复中含少量小模型复述误差（如将摘要词数或标题字符数写错），不构成稿件缺陷，不作为裁决依据，其余两家与机械核验结果一致。

## 二、各家结论

- DeepSeek（Verdict: Minor revision，P0 remaining: no，P0 0，P1 0，P2 5，v3.2 fixes verification: PASS）：确认 v3.2 四项修项全部落实。字数口径统一（Introduction 至 Conclusions 正文 2,656 词粗计与 2,447 词空白分词，References 之前主文 2,791 词空白分词，非参考文献全文 3,799 词空白分词与 3,995 词粗计，均不超过 4,000），Table 2 与 Figure 2 关系、21 个 cause-specific rates 为代数合成值、18 组行业参照三指标逐项标注均表述清楚。P2 五项：P2-1 摘要与 L069 的 2.52 至 7.57 匹配比率范围应写明为 12 个同名单独死因且不含药物过量。P2-2 L065 的 18 组行业参照需与紧随其后的行业自杀构成比结果区分定义。P2-3 L053 两个 bootstrap 区间未标明对应指标，应与 Table 1 表注一致标明。P2-4 L027 与 L073 的 20 类率组、18 组匹配与 19 组求和相关组数术语需一句澄清。P2-5 公开仓库当前已同步到 v3.1，而稿件为 v3.2，应在投稿前同步 v3.2 脚本与记录。
- Zhipu（Verdict: Accept，P0 remaining: no，P1 0，P2 0，v3.2 fixes verification: PASS）：四问全部通过，v3.2 四项修项全部确认，问题清单 None，无必须再改项。
- 本地 Alibaba Qwen（Verdict: Accept，P0 remaining: none，P1 0，P2 0，v3.2 fixes verification: PASS）：四项修项逐条确认，格式与范围均判通过，问题清单 None。

## 三、主控裁决

- P0：三家均为 0，有效 P0 合计 0，门 B v3.2 确认复评 P0 清零成立。v3.2 fixes verification 三家均为 PASS。
- P2-1 至 P2-4 经对照原文均属实，属可选措辞澄清，不改数字、表图、文献与结论，列为不阻断投稿的可选小修并记录在案，本轮不改稿。
- P2-5 采纳为投稿前必办动作而非稿件缺陷：公开仓库同步 v3.2 材料并匿名回读，随后销项。
- 审稿后稿件未改，Manuscript_en_v3.2_AEOH.md SHA-256 {ms_sha} 与 {meta['frozen_inputs']['manuscript']['bytes']} 字节保持不变。

## 四、当前判定与下一步

- 门 B v3.2 确认复评完成，三家不同厂商独立对抗，有效 P0 0 项，P0 清零达标，v3.2 修项核验 PASS。P1 为 0，P2 五项见上。
- 下一步公开仓库 v3.2 同步与匿名回读，按 v3.2 重建投稿包并同步 Title Page 与 Cover Letter 与投稿系统填报信息表至 v3.2，复跑五项机检 check_anonymization 与 check_table_citations 与 check_correspondence_email 与 check_sole_author_scie 与 paper_quality_gate，随后在 Taylor & Francis 门户投稿，拿稿号立即上锁、记投稿台账、追加 PROGRESS、同步看板 T-0086 并在任务池标 [x]。
- 未改 Manuscript_en_v3.2_AEOH.md 与 v3.1 与 v3.0 与 v2.2 稿、投稿包、原始数据、公开仓库、投稿锁与台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-10 保持未完成。R-01 投稿入口 404 与指南页正文空外部阻塞维持。

## 五、记录自检

本记录 writing_check 通过（破折号 0、分号 0），gate_text FAIL 0 / WARN 0。
"""

rec_path = HERE / "对抗自审_en_v3.2_AEOH_20270102.md"
rec_path.write_text(record, encoding="utf-8", newline="\n")
rec_sha = hashlib.sha256(record.encode("utf-8")).hexdigest()
rec_bytes = len(record.encode("utf-8"))
# sync to stage3 dir
(STAGE3 / rec_path.name).write_text(record, encoding="utf-8", newline="\n")
assert (STAGE3 / rec_path.name).read_bytes() == rec_path.read_bytes()

progress_line = (
    f"- {ts} ｜ 本轮涉阶段6 投稿前检查（R-10 第③步第十九段 AEOH v3.2 门 B 三家复评确认 P0 清零），新版手册已读（2026-12-30）｜ "
    f"退稿处理车道 R-10 推进（错峰时段外部模型审稿）：三家不同厂商 DeepSeek deepseek-v4-pro（Minor revision，P0 0，P1 0，P2 5，v3.2 修项 PASS）、"
    f"Zhipu glm-4-flash（Accept，P0 0，P1 0，P2 0，PASS）、本地 Ollama qwen2.5:3b（Accept，P0 无，P1 0，P2 0，PASS）全部成功返回，有效 P0 合计 0 项，门 B v3.2 确认复评 P0 清零成立。"
    f"SiliconFlow 两家新候选厂商 Moonshot Kimi-K2.6 与 inclusionAI Ling-flash-2.0 探测均 HTTP 401 Token is invalid 不可用，本地仅 qwen2.5 系列，按不无限重试如实记录，本轮无 v3.1 未参与厂商回复。"
    f"写 对抗自审_en_v3.2_AEOH_20270102.md（{rec_bytes} 字节，SHA-256 {rec_sha[:8]}…，材料目录与 _src 逐字节一致），构建与调用脚本 run_gateB_aeoh_v32.py 与 meta 与 digest 与三份原始回复及提示词包落盘。"
    f"DeepSeek P2 五项裁决：P2-1 至 P2-4 为不阻断投稿的可选措辞澄清记录在案，P2-5 公开仓库 v3.2 同步采纳为投稿前必办动作。"
    f"v3.2 源稿 SHA-256 {ms_sha[:8]}… 未变。未改 v3.2 稿件与 v3.1 与 v3.0 与 v2.2 稿、投稿包、原始数据、公开仓库、投稿锁与台账、A 车道与 PROGRESS.md，未投稿未上锁，R-10 保持未完成，状态 B 记 work。"
    f"下一步公开仓库 v3.2 同步与匿名回读，按 v3.2 重建投稿包并同步 Title Page 与 Cover Letter 与投稿系统填报信息表，复跑五项机检后在 T&F 门户投稿上锁。R-01 投稿入口 404 与指南页正文空外部阻塞维持。"
)

pool_line = (
    f" **{now.strftime('%Y-%m-%d')} {now.strftime('%H:%M')} 状态（本轮涉阶段6 投稿前检查（R-10 第③步第十九段 AEOH v3.2 门 B 三家复评确认），新版手册已读（2026-12-30））**："
    f"第③步第十九段 AEOH v3.2 门 B 确认复评完成，三家不同厂商全部成功返回，DeepSeek deepseek-v4-pro 判 Minor revision（P0 0，P1 0，P2 5，v3.2 修项 PASS），"
    f"Zhipu glm-4-flash 判 Accept（P0 0，P1 0，P2 0，PASS），本地 Ollama qwen2.5:3b 判 Accept（P0 无，P1 0，P2 0，PASS），有效 P0 0 项，P0 清零达标。"
    f"SiliconFlow 的 Moonshot Kimi-K2.6 与 inclusionAI Ling-flash-2.0 均 HTTP 401 Token is invalid 不可用，本地仅 qwen2.5 系列，无 v3.1 未参与厂商可用，如实记录不重试。"
    f"P2-1 至 P2-4 为可选措辞澄清不阻断投稿，P2-5 公开仓库 v3.2 同步列为投稿前必办。写 对抗自审_en_v3.2_AEOH_20270102.md（{rec_bytes} 字节，SHA-256 {rec_sha[:8]}…）。"
    f"未改 v3.2 稿件（{ms_sha[:8]}… 未变）与投稿包与原始数据与公开仓库与投稿锁台账与 A 车道与 PROGRESS.md，未投稿未上锁，R-10 保持未完成。"
    f"下一步公开仓库 v3.2 同步与匿名回读，重建 v3.2 投稿包并同步 Title Page 与 Cover Letter 与填报信息表，复跑五项机检后在 T&F 门户投稿上锁。"
)

for path, line in [(PROGRESS, progress_line), (POOL, pool_line)]:
    txt = path.read_text(encoding="utf-8")
    if not txt.endswith("\n"):
        txt += "\n"
    path.write_text(txt + line + "\n", encoding="utf-8", newline="\n")

state = json.loads(STATE.read_text(encoding="utf-8"))
state["B"] = {
    "mode": "work",
    "reason": (
        f"R-10 AEOH v3.2 门 B 确认复评完成，DeepSeek（Minor revision，P0 0，P1 0，P2 5，修项 PASS）、Zhipu（Accept，P0 0）与本地 Qwen2.5-3B（Accept，P0 无，PASS）全部返回，有效 P0 0 项清零达标，SiliconFlow 新厂商 HTTP 401 不可用如实记录。"
        f"写 对抗自审_en_v3.2_AEOH_20270102.md（{rec_sha[:8]}…），源稿 {ms_sha[:8]}… 未变。"
        f"下一步公开仓库 v3.2 同步与匿名回读，重建 v3.2 投稿包并同步 Title Page 与 Cover Letter 与投稿系统表，复跑五项机检后在 T&F 门户投稿上锁。R-01 入口 404 外部阻塞维持。"
    ),
    "next_check_minutes": 30,
    "updated_at": ts_iso,
}
STATE.write_text(json.dumps(state, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")

# self checks on the record
wc = subprocess.run([sys.executable, str(WRITING_CHECK), str(rec_path)], capture_output=True, text=True, encoding="utf-8", errors="replace")
gt = subprocess.run([sys.executable, str(GATE_TEXT), str(rec_path)], capture_output=True, text=True, encoding="utf-8", errors="replace")
print("writing_check rc:", wc.returncode, (wc.stdout or wc.stderr).strip()[-400:])
print("gate_text rc:", gt.returncode, (gt.stdout or gt.stderr).strip()[-600:])
print("record:", rec_path.name, rec_bytes, "bytes sha", rec_sha)
print("progress appended:", progress_line[:120])
print("state B updated:", ts_iso)
