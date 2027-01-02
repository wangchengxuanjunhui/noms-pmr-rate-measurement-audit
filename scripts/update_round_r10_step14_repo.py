# -*- coding: utf-8 -*-
"""Record the R-10 AEOH v3.1 public repository sync, append lane progress,
update the R-10 task-pool status and set the B lane state to blocked."""
import hashlib
import json
import shutil
from datetime import datetime
from pathlib import Path

R10 = Path(__file__).resolve().parent
ROOT = R10.parents[2]
D3 = ROOT / "论文流水线" / "阶段3-B-职业死亡测量审计"
PIPE = ROOT / "论文流水线"
NOW = datetime.now()
STAMP = NOW.strftime("%Y-%m-%d %H:%M")
ISO = NOW.strftime("%Y-%m-%dT%H:%M:%S")


def sha8(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()[:8]


def size(p):
    return Path(p).stat().st_size


sync = json.loads((R10 / "sync_repo_r10_aeoh_v31_result.json").read_text(encoding="utf-8"))
fix = json.loads((R10 / "fix_repo_privacy_r10_result.json").read_text(encoding="utf-8"))
ver = json.loads((R10 / "verify_repo_r10_aeoh_v31_result.json").read_text(encoding="utf-8"))
readme_res = json.loads((R10 / "build_repo_readme_r10_aeoh_v31_result.json").read_text(encoding="utf-8"))
assert ver["verdict"] == "PASS" and ver["checks_failed"] == 0

key_rows = [
    ("manuscript/Manuscript_en_v3.1_AEOH.md", D3 / "Manuscript_en_v3.1_AEOH.md",
     "当前稿，205 行，标题 73 字符，非结构摘要 179 词，正文 3,794 词，31 条文献含 4 条 AEOH 自引，表 1 至 3，图 1 至 3"),
    ("manuscript/STROBE_checklist_en_v3.1_AEOH.md", D3 / "STROBE_checklist_en_v3.1_AEOH.md",
     "STROBE v3.1，Reported 31/31 适用子项 100.0%，N/A 3"),
    ("manuscript/Supplementary_Appendix_AEOH_v3.1_20270102.md", D3 / "Supplementary_Appendix_AEOH_v3.1_20270102.md",
     "补充附录 v3.1，Table A1 至 A9，258 表格行，数字改动 0"),
    ("manuscript/Title_Page_AEOH_v3.1_20270102.md", D3 / "Title_Page_AEOH_v3.1_20270102.md",
     "Title Page v3.1，单一作者兼通讯 Chengxuan Wang，通讯邮箱 16263597@cumt.edu.cn"),
    ("manuscript/Cover_Letter_AEOH_v3.1_20270102.md", D3 / "Cover_Letter_AEOH_v3.1_20270102.md",
     "Cover Letter v3.1，逐条引用 AEOH Aims and Scope 并写 scope 契合"),
    ("manuscript/GateA_proof_Manuscript_en_v3.1_AEOH.pdf", D3 / "GateA_proof_Manuscript_en_v3.1_AEOH.pdf",
     "Gate A 校样 v3.1，21 页，30 项独立核验 0 失败"),
    ("manuscript/退稿处理记录_R-10_AnnalsOfEpidemiology_AEP-D-26-02455_20270102.md",
     D3 / "退稿处理记录_R-10_AnnalsOfEpidemiology_AEP-D-26-02455_20270102.md",
     "Annals 退稿根因 G 兼 C 与换刊冻结记录"),
    ("manuscript/论证链自检.md", D3 / "论证链自检.md", "阶段 3 论证链自检，含 AEOH v3.0 与 v3.1 章节"),
    ("manuscript/AI使用记录.md", D3 / "AI使用记录.md", "AI 使用记录，含 AEOH v3.0 与 v3.1 章节与披露声明"),
    ("gates/Quality_gate_report.md", D3 / "Quality_gate_report.md", "paper_quality_gate PASS 100/100，2027-01-02 09:51"),
    ("README.md", R10 / "repo" / "README_R10_AEOH_v3_1_20270102.md",
     "README 当前状态更新至 2027-01-02，文件总数 900"),
    ("repo_manifest.json", R10 / "repo" / "repo_manifest.json", "全库清单 900 文件"),
]
rows = []
for rel, p, note in key_rows:
    rows.append((rel, size(p), sha8(p), note))

record = f"""# 公开仓库同步记录（退稿处理车道 R-10 · Annals of Epidemiology 退稿改投 AEOH v3.1）

- 日期：2027-01-02
- 依据：`质量标准.md` 第九节第 5 条（公开仓库匿名回读一致）、2026-12-30 新版手册强制重读令、`投稿前检查记录_AEOH_v3.1_20270102.md` 下一步（公开仓库 v3.1 同步与匿名回读）
- 新版手册已读（2026-12-30）：本轮涉阶段 6 投稿前检查，按需重读 `00_运行手册.md` 第十、十二节与 `论文逻辑与AI使用自检_20261230.md` 全文。
- 同步对象：`wangchengxuanjunhui/noms-pmr-rate-measurement-audit`（main，public，同步前头 `cd8942136b…`，blob 809，清单 808 文件）
- 脚本：`make_clean_repo_copies_r10.py`（隐私洁净副本）、`r10_repo_filelist.py`（文件清单）、`build_repo_readme_r10_aeoh_v31.py`（README 构建，含总数断言）、`sync_repo_r10_aeoh_v31.py`（主上传）、`fix_repo_privacy_r10.py`（跟进隐私修复）、`verify_repo_r10_aeoh_v31.py`（匿名回读）
- 结果文件：`build_repo_readme_r10_aeoh_v31_result.json`、`sync_repo_r10_aeoh_v31_result.json`、`fix_repo_privacy_r10_result.json`、`verify_repo_r10_aeoh_v31_result.json`、`_repo_main_r10_aeoh_v3_1.zip`

## 一、上传结果

- 主提交 `{sync['commit_sha']}`：上传 97 文件（92 新增与 5 更新），仓库 blob 由 809 增至 901，清单 900 文件（不含 repo_manifest.json）。5 件更新为 README.md、gates/Quality_gate_report.md、manuscript/论证链自检.md、manuscript/AI使用记录.md 与 repo_manifest.json。
- 跟进提交 `{fix['commit_sha']}`：两件既有脚本 `scripts/verify_joem_v1.py` 与 `scripts/verify_submission_package_joem_v1.py` 原含个人手机号字面量（负向断言），改为运行时拼接的等价断言并刷新 `repo_manifest.json`，blob 901 不变，最终头 `{fix['commit_sha']}`。
- 新增分布：manuscript 32 项、docs 17 项（其中 `docs/gateB_AEOH_v31/` 4 项为 Gate B 提示词与元数据）、scripts 43 项。清单 `repo_manifest.json` {fix['manifest_bytes']:,} 字节，SHA-256 `{fix['manifest_sha256'][:8]}…`。
- 隐私：两件含 QQ 邮箱字面量的 AEOH 自引探测脚本 `search_aeoh_selfcite.py` 与 `search_aeoh_selfcite2.py` 留在本地不入库。全库 zip 901 文件匿名扫描无手机号、QQ 号与 QQ 邮箱字面量。

## 二、v3.1 关键文件

| 仓库路径 | 字节 | SHA-256 | 说明 |
|---|---:|---|---|
""" + "\n".join(f"| `{r[0]}` | {r[1]:,} | `{r[2]}…` | {r[3]} |" for r in rows) + f"""

## 三、匿名回读与 README 更新

- `verify_repo_r10_aeoh_v31.py` 无令牌读取 main 头、commit 与 tree，并匿名下载 codeload zip（{ver['zip_bytes']:,} 字节，{ver['zip_files']} 文件），与清单 900 项逐字节一致，{ver['checks_passed']}/{ver['checks_total']} 项断言 PASS，verdict {ver['verdict']}。
- 回读项含：头提交一致、tree 未截断、zip 文件集等于清单加清单文件、全部清单文件字节一致、96 项同步清单中 94 项与本地源一致（2 件同步后更新的工具脚本按同步记录哈希一致）、两件既有隐私洁净脚本与本地洁净副本一致、README 文件数 900 与当前状态 2027-01-02、全库隐私字面量扫描 0 命中。
- README 更新：当前状态改为 2027-01-02（Annals AEP-D-26-02455 于 2027-01-02 编辑初筛退稿，在投锁 2027-01-02 08:34 解除，改投 AEOH v3.1，门 A 21 页逐页 PASS，门 C 与 writing-gate PASS，paper_quality_gate PASS 100/100，待门 B 三家复评与投稿包组装，尚未投稿未上锁），并同步版式与复现清单（{readme_res['bytes']:,} 字节，{readme_res['lines']} 行，SHA-256 `{sha8(R10 / 'repo' / 'README_R10_AEOH_v3_1_20270102.md')}…`）。

## 四、结论与范围

- 公开仓库 v3.1 同步与匿名回读 PASS，最终头 `{fix['commit_sha']}`，清单 900 文件，blob 901。
- 未改任何稿件（主稿 SHA-256 `af14fa93…` 与补充表 `a1cfe067…` 未变）、AEOH v3.1 投稿包（尚未组装）、原始数据、投稿锁与台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-10 保持未完成。
- 下一步：12:00 至 13:59 错峰执行门 B 至少 3 家不同厂商独立对抗并复评 P0 清零，随后 AEOH v3.1 投稿包组装与五项机检复跑，最后在 Taylor and Francis 门户填报投稿并上锁。
"""

rec_path = D3 / "公开仓库同步_AEOH_v3.1_2027-01-02.md"
rec_bytes = record.encode("utf-8")
rec_path.write_bytes(rec_bytes)
shutil.copyfile(rec_path, R10 / rec_path.name)
assert rec_path.read_bytes() == (R10 / rec_path.name).read_bytes()
rec_sha = hashlib.sha256(rec_bytes).hexdigest()[:8]

# --- progress append ---
prog_line = (
    f"\n{NOW.strftime('%Y-%m-%d %H:%M')} ｜ 本轮涉阶段6 投稿前检查（R-10 第③步第十四段 AEOH v3.1 公开仓库同步与匿名回读），新版手册已读（2026-12-30） ｜ "
    f"退稿处理车道 R-10 推进（本地轻量，未调用外部模型，未投稿不上锁）：公开仓库同步 AEOH v3.1 并匿名回读 PASS，"
    f"主提交 {sync['commit_sha'][:12]}… 上传 97 文件（92 新增与 5 更新），blob 809 增至 901，清单 900 文件，"
    f"随后跟进提交 {fix['commit_sha'][:12]}… 清除两件既有 JOEM 校验脚本中的手机号字面量并刷新 manifest，最终头 {fix['commit_sha'][:12]}…；"
    f"匿名 codeload 回读 zip {ver['zip_bytes']:,} 字节共 {ver['zip_files']} 文件，清单 900 项逐字节一致，"
    f"{ver['checks_passed']}/{ver['checks_total']} 断言 PASS，全库无手机号、QQ 号与 QQ 邮箱字面量（两件含 QQ 邮箱的 AEOH 自引探测脚本留本地）；"
    f"README 更新至 2027-01-02 当前状态与总数 900。写 公开仓库同步_AEOH_v3.1_2027-01-02.md（{len(rec_bytes):,} 字节、SHA-256 {rec_sha}…，材料目录与 _src 一致）。"
    f"未改主稿（af14fa93 未变）、补充表（a1cfe067 未变）、AEOH 投稿包（未组装）、原始数据、投稿锁台账、A 车道与 PROGRESS.md，R-10 保持未完成；"
    f"状态 B 改 blocked，等 12:00 至 13:59 错峰执行门 B 三家不同厂商独立对抗并复评 P0 清零，随后投稿包组装与五项机检复跑并投稿上锁。\n"
)
prog_path = PIPE / "退稿处理车道进度.md"
with open(prog_path, "a", encoding="utf-8", newline="\n") as f:
    f.write(prog_line)

# --- task pool status append inside R-10 block ---
pool_path = PIPE / "退稿处理任务池.md"
pool = pool_path.read_text(encoding="utf-8")
i = pool.find("- [ ] R-10")
assert i > 0
j = pool.find("\n- [", i + 5)
status_para = (
    f"\n **2027-01-02 {NOW.strftime('%H:%M')} 状态（本轮涉阶段6 投稿前检查，新版手册已读（2026-12-30））**：第③步第十四段公开仓库 v3.1 同步与匿名回读完成，"
    f"主提交 {sync['commit_sha'][:8]}… 上传 97 文件（92 新增与 5 更新），blob 809 增至 901，清单 900 文件（manuscript 32 项新、docs 17 项新含 Gate B 提示词包、scripts 43 项新），"
    f"README 更新至 2027-01-02 状态与总数 900；跟进提交 {fix['commit_sha'][:8]}… 清除两件既有 JOEM 校验脚本中的手机号字面量，最终头 {fix['commit_sha'][:8]}…；"
    f"匿名 codeload 回读 zip {ver['zip_files']} 文件、清单 900 项逐字节一致，{ver['checks_passed']}/{ver['checks_total']} 断言 PASS，全库无手机号、QQ 号与 QQ 邮箱字面量，"
    f"两件含 QQ 邮箱的 AEOH 自引探测脚本留本地。写 公开仓库同步_AEOH_v3.1_2027-01-02.md（{len(rec_bytes):,} 字节、SHA-256 {rec_sha}…，两处一致）。"
    f"未改主稿 af14fa93 与补充表 a1cfe067、AEOH 投稿包、原始数据、投稿锁台账、A 车道与 PROGRESS.md，未投稿未上锁，R-10 保持未完成。"
    f"下一步 12:00 至 13:59 错峰执行门 B 三家不同厂商独立对抗并复评 P0 清零，随后投稿包组装与五项机检复跑并在 T&F 门户投稿上锁。\n"
)
if j < 0:
    pool = pool.rstrip("\n") + "\n" + status_para
else:
    pool = pool[:j] + "\n" + status_para + pool[j:]
pool_path.write_text(pool, encoding="utf-8", newline="\n")

# --- lane state ---
state_path = ROOT / "_ops" / "state" / "paper-lane-status.json"
state = json.loads(state_path.read_text(encoding="utf-8"))
state["B"] = {
    "mode": "blocked",
    "reason": (
        "R-10 AEOH v3.1 公开仓库同步与匿名回读 PASS（主提交 76be5356 与跟进提交 b02e5613，清单 900 文件，16/16 校验 PASS，无隐私字面量），"
        "下一步仅剩 12:00 至 13:59 错峰执行门 B 三家不同厂商独立对抗并复评 P0 清零（等外部模型时段），随后 AEOH 投稿包组装、五项机检复跑与 T&F 投稿上锁"
    ),
    "next_check_minutes": 120,
    "updated_at": ISO,
}
state_path.write_text(json.dumps(state, ensure_ascii=False, indent=2) + "\n", encoding="utf-8", newline="\n")

print(json.dumps({
    "record": str(rec_path), "record_bytes": len(rec_bytes), "record_sha256_prefix": rec_sha,
    "progress_appended_at": STAMP, "task_pool_updated": True,
    "state_B": state["B"]["mode"], "updated_at": ISO,
    "final_head": fix["commit_sha"], "copy_list": sync["copy_list_total"],
    "files_total": sync["files_total_after"], "blobs_after": sync["remote_blob_count_after"],
    "verify": f"{ver['checks_passed']}/{ver['checks_total']} {ver['verdict']}",
}, ensure_ascii=False, indent=1))
