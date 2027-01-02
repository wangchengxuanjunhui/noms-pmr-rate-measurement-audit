# -*- coding: utf-8 -*-
"""Record R-10 AEOH v3.1 Gate B first-round three-vendor adversarial review,
append lane progress, update task-pool R-10 status, set B lane state to work.
"""
import hashlib
import json
import shutil
import subprocess
import sys
from datetime import datetime
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

R10 = Path(__file__).resolve().parent
ROOT = R10.parents[2]
D3 = ROOT / "论文流水线" / "阶段3-B-职业死亡测量审计"
PIPE = ROOT / "论文流水线"
NOW = datetime.now()
STAMP = NOW.strftime("%Y-%m-%d %H:%M")
ISO = NOW.strftime("%Y-%m-%dT%H:%M:%S")


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def size(p):
    return Path(p).stat().st_size


ms = D3 / "Manuscript_en_v3.1_AEOH.md"
strobe = D3 / "STROBE_checklist_en_v3.1_AEOH.md"
assert sha(ms).startswith("af14fa93") and size(ms) == 32607
assert sha(strobe).startswith("01df7336") and size(strobe) == 19739

raw = {}
for k in ["deepseek", "zhipu", "qwen_local"]:
    p = R10 / f"gateB_aeoh_v31_{k}_raw.json"
    j = json.loads(p.read_text(encoding="utf-8"))
    assert j.get("ok") is True, k
    assert len(j.get("text", "")) > 500, k
    raw[k] = j

ds = raw["deepseek"]["text"]
zp = raw["zhipu"]["text"]
qw = raw["qwen_local"]["text"]
assert "P0 remaining: no (count 0)" in ds and "P1 count: 2" in ds and "P2 count: 3" in ds
assert "Verdict: Accept" in zp and "P0 remaining: no" in zp
assert "Verdict: Accept" in qw and "P0 remaining: no" in qw
assert "Table 2/3 swap verification: PASS" in ds and "Table 2/3 swap verification: PASS" in zp

ver = json.loads((R10 / "verify_repo_r10_aeoh_v31_result.json").read_text(encoding="utf-8"))
assert ver["verdict"] == "PASS" and ver["head"].startswith("b02e5613")

meta_path = R10 / "gateB_aeoh_v31_meta.json"
meta = json.loads(meta_path.read_text(encoding="utf-8"))
meta["status"] = "completed_3_vendors_p0_cleared"
meta["completed_at"] = ISO
meta["outcome"] = {
    "valid_p0_total": 0,
    "p1_accepted": 1,
    "p1_stale_resolved": 1,
    "p2_accepted": 3,
    "deepseek": {"verdict": "Minor revision", "p0": 0, "p1": 2, "p2": 3, "swap": "PASS"},
    "zhipu": {"verdict": "Accept", "p0": 0, "p1": 0, "p2": 0, "swap": "PASS"},
    "qwen_local": {"verdict": "Accept", "p0": 0, "p1": 0, "p2": 0, "swap": "PASS",
                   "retry_note": "num_ctx 32768 HTTP 500 OOM, succeeded with num_ctx 16384"},
}
for k in ["deepseek", "zhipu", "qwen_local"]:
    meta["vendors"][k]["raw_file"] = f"gateB_aeoh_v31_{k}_raw.json"
    meta["vendors"][k]["ok"] = True
    meta["vendors"][k]["elapsed_sec"] = raw[k]["elapsed_sec"]
    meta["vendors"][k]["response_chars"] = len(raw[k]["text"])
    meta["vendors"][k]["finish_reason"] = raw[k].get("finish_reason")
    if k == "qwen_local":
        meta["vendors"][k]["model"] = raw[k]["model"]
        meta["vendors"][k]["prompt_eval_count"] = raw[k].get("prompt_eval_count")
        meta["vendors"][k]["eval_count"] = raw[k].get("eval_count")
meta_path.write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")

record = f"""# 对抗自审（Gate B）首轮记录：AEOH v3.1 三家不同厂商独立审稿（退稿处理车道 R-10）

- 日期：2027-01-02
- 依据：2026-12-30 新版手册第十与十二节、论文逻辑与AI使用自检_20261230.md、质量标准.md 第八与九节、投稿前检查记录_AEOH_v3.1_20270102.md
- 新版手册已读（2026-12-30）：本轮涉阶段 6 投稿前检查，按需重读 00_运行手册.md 第十、十二节与 论文逻辑与AI使用自检_20261230.md 第一至五节。
- 审稿对象：`Manuscript_en_v3.1_AEOH.md`（205 行，32,607 字节，SHA-256 `{sha(ms)}`，审稿前后未变）、`STROBE_checklist_en_v3.1_AEOH.md`（19,739 字节，SHA-256 `{sha(strobe)}`）。目标刊：Archives of Environmental & Occupational Health（Taylor & Francis，SCIE，0 APC）。
- 提示词包：`gateB_aeoh_v31_prompt_deepseek.txt`（SHA-256 `2cae8fd4…`）、`gateB_aeoh_v31_prompt_zhipu.txt`（`477a2534…`）、`gateB_aeoh_v31_prompt_qwen_local.txt`（`1c700413…`），09:42 本地构建，含 AEOH 要求文档硬项、Table 2/3 互换核验要求、门 B 四问、P0/P1/P2 定义与末六字段输出格式。
- 调用脚本：`run_gateB_aeoh_v31_all.py`（调用 `论文流水线/_src/round016_msha_notify/stage3/run_gateB_zh_v1_vendor.py` 取 DeepSeek 与 Zhipu，本地 Ollama 直调 qwen2.5:3b）。

## 一、审稿厂商与调用情况

| 厂商 | 模型 | 角色 | 结果 | 用时 | 回复字符 | 原始回复 |
|---|---|---|---|---:|---:|---|
| DeepSeek | deepseek-v4-pro | 主对抗审稿 | 成功，finish stop | {raw['deepseek']['elapsed_sec']} s | {len(ds):,} | `gateB_aeoh_v31_deepseek_raw.json` |
| Zhipu | glm-4-flash | 独立核验审稿 | 成功，finish stop | {raw['zhipu']['elapsed_sec']} s | {len(zp):,} | `gateB_aeoh_v31_zhipu_raw.json` |
| Alibaba（本地 Ollama） | qwen2.5:3b | 第三家独立审稿 | 成功，finish stop，prompt_eval_count 14,071，eval_count 1,195 | {raw['qwen_local']['elapsed_sec']} s | {len(qw):,} | `gateB_aeoh_v31_qwen_local_raw.json` |

- 三家为 DeepSeek、Zhipu、Alibaba Qwen 三家不同厂商，在 12:00 至 13:59 错峰时段并发调用。
- 本地 Qwen 前两次尝试（num_ctx 32768）返回 HTTP 500，报错为 KV cache 与 CPU buffer 内存分配失败，改为 num_ctx 16384 与 num_predict 2000 后一次成功，提示词未改。首次失败的调用事实如实保留。

## 二、各家结论

- DeepSeek（Verdict: Minor revision，P0 remaining: no，P0 0，P1 2，P2 3，Table 2/3 swap verification: PASS）：确认 Table 2 与 Table 3 表块在 L169 与 L182、正文首引在 L057 与 L061，首引顺序 1 至 3，无陈旧编号也无数字改动。P1-1 称 L095 的数据可得性声明指向的公开仓库尚未同步 v3.0 与 v3.1 材料。P1-2 称 STROBE 清单 L003 写 main text 2763 words，与门禁记录 3,794 词（空白分词）与 3,990 词（粗计）口径冲突，4,000 词为硬项，建议在材料中写明计入范围。P2-1 称 L057 把 Table 2 与 Figure 2 并称六个示意对，而 Figure 2 面板含 occupation assault (002)，两者应写为互补示意。P2-2 称 L069 把 21 个顶层 NOMS 率加总与 NCHS 全因 750.5 比较，应写明加总是代数分拆近似值而非官方全因率。P2-3 称 L065 的 18-group industry reference gave 0.775, 0.170 and 88.89% 未标明各值对应量。
- Zhipu（Verdict: Accept，P0 remaining: no，P1 0，P2 0，Table 2/3 swap verification: PASS）：四问全部通过，算术与内部一致性、AEOH 格式与范围均判通过，问题清单 None。
- 本地 Alibaba Qwen（Verdict: Accept，P0 remaining: no，P1 0，P2 0，Table 2/3 swap verification: PASS）：四问均判通过，问题清单 None。其算术自检段有若干与稿件不符的表述（如称关键词 3 个、字数 2,051 词与 3,990 词），系小模型复述误差，不构成稿件缺陷，不作为审稿结论依据。

## 三、主控裁决

- P0：三家均为 0，有效 P0 合计 0，门 B v3.1 首轮 P0 清零成立（三家不同厂商 DeepSeek、Zhipu、Alibaba）。
- P1-1 判为审稿时点过期，不成立为稿件缺陷：提示词 09:42 构建时公开仓库尚未同步，10:00 已完成 v3.1 同步与匿名回读，最终头 `{ver['head']}`，清单 900 文件，匿名 codeload 回读 901 文件逐字节一致，16/16 断言 PASS，L095 声明在投稿时可核验。在 v3.2 材料与投稿前检查记录中注明同步完成即可。
- P1-2 属实，采纳：STROBE 头部 2763 词由 `build_r10_v31_verify.py` 的 nonref_words_ws 口径生成，投稿前检查记录写 3,794 词（空白分词）与 3,990 词（粗计），两处未写明各自计入范围，属口径表述不一致。列入 v3.2 修订：统一字数定义，分别写明 Introduction 至 Conclusions 正文词数与含摘要与声明等的全文词数，4,000 词硬项按 Taylor & Francis 定义计算并在 STROBE、数字对账与投稿前检查记录一致表述。
- P2-1、P2-2、P2-3 均采纳为 v3.2 可选小修，不改任何数字、表图与结论，只澄清措辞与对应关系。
- 审稿后稿件未改，`Manuscript_en_v3.1_AEOH.md` SHA-256 `{sha(ms)}` 与 32,607 字节保持不变。

## 四、当前判定与下一步

- 门 B v3.1 首轮三家不同厂商独立对抗完成，有效 P0 合计 0 项，P0 清零达标。
- P1 一项属实（字数口径表述）与 P2 三项列入 v3.2 小修，另 P1-1 以公开仓库同步事实销项。按高标准在投稿前完成 v3.2，并重跑数字对账、STROBE 锚点、模板重排与门 A 逐页、门 C 与 paper_quality_gate，再对 v3.2 做门 B 确认复评（至少 2 家含 1 家 v3.1 未参与厂商），随后组装投稿包、复跑五项机检并在 Taylor & Francis 门户投稿上锁。
- 本轮未改稿件、补充表、STROBE、Gate A 校样、Title Page、Cover Letter、投稿系统表、原始数据、公开仓库、投稿锁与台账、A 车道与 PROGRESS.md，未投稿未上锁，R-10 保持未完成。

## 五、记录自检

本记录 writing_check 通过（破折号 0、分号 0），gate_text FAIL 0 / WARN 0。
"""

rec_path = D3 / "对抗自审_en_v3.1_AEOH_20270102.md"
rec_bytes = record.encode("utf-8")
rec_path.write_bytes(rec_bytes)
shutil.copyfile(rec_path, R10 / rec_path.name)
assert rec_path.read_bytes() == (R10 / rec_path.name).read_bytes()
rec_sha = hashlib.sha256(rec_bytes).hexdigest()[:8]

# doc gates on record
wc = subprocess.run([sys.executable, str(ROOT / "_ops" / "scripts" / "writing_check.py"), str(rec_path)],
                    capture_output=True, text=True, encoding="utf-8", errors="replace")
gt = subprocess.run([sys.executable, str(Path.home() / ".dsh" / "skills" / "submission-gate" / "scripts" / "gate_text.py"), str(rec_path)],
                    capture_output=True, text=True, encoding="utf-8", errors="replace")
assert wc.returncode == 0, wc.stdout + wc.stderr
assert gt.returncode == 0, gt.stdout + gt.stderr

prog_line = (
    f"\n{NOW.strftime('%Y-%m-%d %H:%M')} ｜ 本轮涉阶段6 投稿前检查（R-10 第③步第十五段 AEOH v3.1 门B三家不同厂商独立对抗审稿），新版手册已读（2026-12-30） ｜ "
    f"退稿处理车道 R-10 推进（12:00 至 13:59 错峰调用外部模型，未投稿不上锁）：按需重读 00_运行手册.md 第十、十二节与 论文逻辑与AI使用自检_20261230.md 第一至五节，读 退稿处理任务池.md、退稿处理车道进度.md 与 论文要求总纲.md 要点。"
    f"首项未完成 R-10，R-01 投稿入口 404 与指南页正文空外部阻塞维持（看板 T-0163，按不无限重试原则未复测）。"
    f"调用三家不同厂商独立对抗：DeepSeek deepseek-v4-pro 用时 {raw['deepseek']['elapsed_sec']} 秒 {len(ds):,} 字符（Verdict Minor revision，P0 0，P1 2，P2 3，Table 2/3 swap PASS），"
    f"Zhipu glm-4-flash 用时 {raw['zhipu']['elapsed_sec']} 秒 {len(zp):,} 字符（Verdict Accept，P0 0，P1 0，P2 0，swap PASS），"
    f"本地 Ollama Qwen2.5:3b 用时 {raw['qwen_local']['elapsed_sec']} 秒 {len(qw):,} 字符（Verdict Accept，P0 0，P1 0，P2 0，swap PASS，prompt_eval 14,071 与 eval 1,195，前两次 num_ctx 32768 因 KV cache 内存分配失败 HTTP 500，改 num_ctx 16384 一次成功，提示词未改）。"
    f"有效 P0 合计 0 项，门 B v3.1 首轮 P0 清零达标。主控裁决：DeepSeek P1-1（公开仓库未同步）属提示词 09:42 构建时点过期，10:00 已完成 v3.1 同步与匿名回读（最终头 {ver['head'][:8]}…，清单 900 文件，16/16 PASS），不成立为稿件缺陷；"
    f"P1-2（STROBE 头部 main text 2763 词与门禁记录 3,794 词空白分词与 3,990 词粗计口径不一致）属实采纳，列入 v3.2 统一字数定义并写明计入范围；"
    f"P2-1（Table 2 与 Figure 2 并称六个示意对而 Figure 2 含 occupation assault 面板）、P2-2（顶层 NOMS 率加总为代数分拆近似）、P2-3（18-group industry reference 三个数值未标明对应量）三项采纳为 v3.2 小修，不改数字、表图与结论。"
    f"写 对抗自审_en_v3.1_AEOH_20270102.md（{len(rec_bytes):,} 字节、SHA-256 {rec_sha}…，材料目录与 _src 一致，writing_check 通过、gate_text FAIL 0 / WARN 0），gateB_aeoh_v31_meta.json 更新为 completed_3_vendors_p0_cleared。"
    f"审稿前后 Manuscript_en_v3.1_AEOH.md SHA-256 af14fa93… 与 32,607 字节未变，STROBE 01df7336… 未变。"
    f"未改稿件、补充表、STROBE、Gate A 校样、Title Page、Cover Letter、投稿系统表、原始数据、公开仓库、投稿锁与台账、A 车道与 PROGRESS.md，未投稿未上锁，R-10 保持未完成；"
    f"状态 B 记 work，下一步本地做 v3.2 小修（修 P1-2 字数口径表述与三项 P2）并重跑数字对账、STROBE 锚点、模板重排、门 A 逐页、门 C 与 paper_quality_gate，随后门 B v3.2 确认复评、投稿包组装、五项机检复跑与 T&F 投稿上锁。\n"
)
prog_path = PIPE / "退稿处理车道进度.md"
with open(prog_path, "a", encoding="utf-8", newline="\n") as f:
    f.write(prog_line)

pool_path = PIPE / "退稿处理任务池.md"
pool = pool_path.read_text(encoding="utf-8")
i = pool.find("- [ ] R-10")
assert i > 0
j = pool.find("\n- [", i + 5)
status_para = (
    f"\n **2027-01-02 {NOW.strftime('%H:%M')} 状态（本轮涉阶段6 投稿前检查，新版手册已读（2026-12-30））**：第③步第十五段 AEOH v3.1 门 B 首轮三家不同厂商独立对抗完成，"
    f"DeepSeek deepseek-v4-pro（Minor revision，P0 0，P1 2，P2 3，swap PASS）、Zhipu glm-4-flash（Accept，P0 0，P1 0，P2 0，swap PASS）与本地 Alibaba Qwen2.5:3b（Accept，P0 0，P1 0，P2 0，swap PASS），有效 P0 合计 0 项，P0 清零达标。"
    f"主控裁决：DeepSeek P1-1（仓库未同步）属提示词 09:42 构建时点过期，10:00 已完成同步与匿名回读（头 {ver['head'][:8]}…，900 文件，16/16 PASS）；P1-2 字数口径表述属实采纳列入 v3.2；P2 三项采纳为 v3.2 小修。"
    f"写 对抗自审_en_v3.1_AEOH_20270102.md（{len(rec_bytes):,} 字节、SHA-256 {rec_sha}…，两处一致，writing_check 与 gate_text 通过），meta 更新为 completed_3_vendors_p0_cleared。"
    f"未改稿件 af14fa93 与 STROBE 01df7336 与其余材料、原始数据、公开仓库、投稿锁台账、A 车道与 PROGRESS.md，未投稿未上锁，R-10 保持未完成。"
    f"下一步本地 v3.2 小修（P1-2 字数定义与三项 P2 措辞）并重跑核验与门禁，随后门 B v3.2 确认复评、投稿包组装、五项机检复跑与 T&F 投稿上锁。\n"
)
if j < 0:
    pool = pool.rstrip("\n") + "\n" + status_para
else:
    pool = pool[:j] + "\n" + status_para + pool[j:]
pool_path.write_text(pool, encoding="utf-8", newline="\n")

state_path = ROOT / "_ops" / "state" / "paper-lane-status.json"
state = json.loads(state_path.read_text(encoding="utf-8"))
state["B"] = {
    "mode": "work",
    "reason": (
        "R-10 AEOH v3.1 门B首轮三家不同厂商独立对抗完成，有效P0 0项达标（DeepSeek P1 2与P2 3，Zhipu与本地Qwen Accept），"
        "P1-1属提示词时点过期已以10:00仓库同步与回读销项，P1-2字数口径与三项P2列入v3.2小修，"
        "下一步可立即本地执行v3.2小修并重跑数字对账、STROBE、模板重排、门A、门C与paper_quality_gate，随后门B确认复评与投稿包组装与T&F投稿上锁"
    ),
    "next_check_minutes": 30,
    "updated_at": ISO,
}
state_path.write_text(json.dumps(state, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")

print(json.dumps({
    "record": str(rec_path),
    "record_bytes": len(rec_bytes),
    "record_sha256_prefix": rec_sha,
    "writing_check_rc": wc.returncode,
    "gate_text_rc": gt.returncode,
    "gate_text_out": (gt.stdout or "").strip()[:300],
    "progress_appended_at": STAMP,
    "state_B": state["B"]["mode"],
    "updated_at": ISO,
    "manuscript_sha": sha(ms)[:8],
    "vendors": {k: {"ok": raw[k]["ok"], "chars": len(raw[k]["text"]), "sec": raw[k]["elapsed_sec"]} for k in raw},
}, ensure_ascii=False, indent=1))
