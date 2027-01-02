# -*- coding: utf-8 -*-
"""Write the AEOH v3.1 Title Page / Cover Letter record, append progress, update
task pool status line and the B-lane state file."""
import hashlib
import json
from pathlib import Path

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
R10 = ROOT / "_src" / "round020_noms" / "retreat_r10"
STAGE3 = ROOT / "论文流水线" / "阶段3-B-职业死亡测量审计"
PROG = ROOT / "论文流水线" / "退稿处理车道进度.md"
POOL = ROOT / "论文流水线" / "退稿处理任务池.md"
STATE = ROOT / "_ops" / "state" / "paper-lane-status.json"


def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()


files = {
    "Title_Page_AEOH_v3.1_20270102.md": None,
    "Title_Page_AEOH_v3.1_20270102.docx": None,
    "Cover_Letter_AEOH_v3.1_20270102.md": None,
    "Cover_Letter_AEOH_v3.1_20270102.docx": None,
}
for fn in files:
    a, b = R10 / fn, STAGE3 / fn
    assert a.exists() and b.exists(), fn
    assert a.read_bytes() == b.read_bytes(), fn
    files[fn] = {"bytes": a.stat().st_size, "sha256": sha(a)}
    a_md = R10 / fn
ms_sha = sha(R10 / "Manuscript_en_v3.1_AEOH.md")
assert ms_sha.startswith("af14fa93"), ms_sha

record = f"""# Title Page 与 Cover Letter 制作与核验记录 · AEOH v3.1（R-10，2027-01-02）

> 对象：退稿处理车道 R-10，阶段3-B-职业死亡测量审计，投稿包第一件（Title Page 与 Cover Letter）。
> 依据：2026-12-30 新版手册第十、十二节与 `论文逻辑与AI使用自检_20261230.md`、`论文要求总纲.md`、`投稿前检查记录_AEOH_v3.1_20270102.md`。
> 主稿冻结件：`Manuscript_en_v3.1_AEOH.md`（32,607 字节，SHA-256 `{ms_sha}`，本记录未改主稿）。

## 一、产物与哈希（材料目录与阶段3目录逐字节一致）

| 文件 | 字节 | SHA-256 |
|---|---|---|
| Title_Page_AEOH_v3.1_20270102.md | {files['Title_Page_AEOH_v3.1_20270102.md']['bytes']} | `{files['Title_Page_AEOH_v3.1_20270102.md']['sha256']}` |
| Title_Page_AEOH_v3.1_20270102.docx | {files['Title_Page_AEOH_v3.1_20270102.docx']['bytes']} | `{files['Title_Page_AEOH_v3.1_20270102.docx']['sha256']}` |
| Cover_Letter_AEOH_v3.1_20270102.md | {files['Cover_Letter_AEOH_v3.1_20270102.md']['bytes']} | `{files['Cover_Letter_AEOH_v3.1_20270102.md']['sha256']}` |
| Cover_Letter_AEOH_v3.1_20270102.docx | {files['Cover_Letter_AEOH_v3.1_20270102.docx']['bytes']} | `{files['Cover_Letter_AEOH_v3.1_20270102.docx']['sha256']}` |

构建脚本：`build_titlepage_coverletter_AEOH_v3_1.py`（结果 JSON `build_titlepage_coverletter_AEOH_v3_1_result.json`）。

## 二、输入冻结断言（脚本实测，全部通过）

- 标题 73 字符（AEOH 上限 75）：`PMR and Age-Adjusted Rate Disagreement in US Occupational Mortality, 2023`，与 L1 逐字一致。
- 摘要 179 词（非结构，上限 200），关键词 7 个与 L7 一致，参考文献 31 条；STROBE 为第 29 条参考文献，清单随补充材料提交。
- 稿件硬项：非参考文献 3,794 词（上限 4,000），Introduction 至 Conclusions 2,628 词，3 表、3 图、4 条 AEOH 本刊自引；数字 27.56%、27.63%、40.02%、44.75%、6.64、4,628.8、750.5、2.52 至 7.57 均见摘要或正文。

## 三、Title Page 内容核对（对照 Instructions for authors 第 5、12 条与单匿名审稿）

- 文章类型：Full-Length Manuscript（官方要求第 1 条用词）。
- 单一作者兼通讯：Chengxuan Wang，ORCID 0009-0002-9609-2968，单位 School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China。
- 通讯邮箱 16263597@cumt.edu.cn，全文无 Weihua Yang，无他人邮箱与 QQ 邮箱。
- 声明项齐全：CRediT、生成式 AI 披露、Funding None、Competing interests 无、Ethics 不适用（公开聚合数据）、Data availability 公开仓库链接、STROBE、Acknowledgements（NIOSH）。声明内容与主稿 L93 至 L105 一致。
- 文章计量栏：3,794 词（不含参考文献）、摘要 179 词、正文 2,628 词、3 表、3 图、31 条参考文献含 4 条 AEOH 文章。

## 四、Cover Letter 内容核对

- 明写 scope 契合，逐字引用 AEOH Aims & Scope 原文四条：connecting environmental and occupational conditions to human health、the health effects of occupational exposures、the environmental determinants of disease、discussion that places findings in the broader context of public health, policy, and sustainability。
- 缺口与贡献：未见前人跨全部 2023 死因与职业、行业两层审计 PMR 与年龄调整率分类与排序分歧；802 职业配对与 619 行业配对；外部 NCHS 基准 2.52 至 7.57。
- 主要结果数字与摘要逐一一致，未超证据下因果结论。
- 前投历史如实披露：JOEM-26-12945 与 AEP-D-26-02455 均为编辑初筛退稿、未送外审，本稿按 AEOH 要求重写标题、摘要与政策含义段，并声明未一稿多投。
- 作者陈述：单一作者兼通讯、ORCID、学校邮箱、Funding None、Competing interests 无、伦理不适用、AI 披露、公开仓库链接。
- 无撤稿/撤回/撤销类邮件内容，未发任何邮件。

## 五、机检结果

| 检查 | 对象 | 结果 |
|---|---|---|
| 构建断言 | 主稿冻结哈希、标题 73、摘要 179、关键词 7、文献 31、内容关键词与两处目录逐字节一致 | 全部通过，0 失败 |
| writing_check.py | Title Page md、Cover Letter md | rc=0（破折号 0、分号 0、省略号 0、AI 腔词无） |
| gate_text.py | 四件（两 md 两 docx） | 各 FAIL 0 / WARN 0 |
| writing-gate.py | 四件（两 md 两 docx） | 各 PASS，无阻断项无警告项 |

## 六、本轮边界与下一步

- 未调用外部模型、未改主稿（af14fa93… 未变）与 v3.0 稿、v2.2 稿、Annals 投稿包、原始数据、公开仓库、投稿锁与台账、A 车道与 PROGRESS.md，未投稿未上锁，R-10 保持未完成。
- 下一段：投稿系统填报信息表；随后错峰时段（12:00 至 13:59 或 18:00 后）执行门 B 至少 3 家不同厂商独立对抗并复评 P0 清零，随后 paper_quality_gate、公开仓库同步与匿名回读、投稿包组装与三项作者机检复跑，并把本件同步进投稿前检查记录。
"""
for d in (R10, STAGE3):
    (d / "TitlePage_CoverLetter_AEOH_v3.1_制作核验记录_20270102.md").write_bytes(record.encode("utf-8"))
rec_sha = sha(R10 / "TitlePage_CoverLetter_AEOH_v3.1_制作核验记录_20270102.md")
assert rec_sha == sha(STAGE3 / "TitlePage_CoverLetter_AEOH_v3.1_制作核验记录_20270102.md")

now = "2027-01-02 09:52"
progress = (
    f"\n{now} ｜ 本轮涉阶段6投稿前检查（R-10 第③步第十段 AEOH v3.1 Title Page 与 Cover Letter 制作），新版手册已读（2026-12-30）｜ "
    "退稿处理车道 R-10 推进（本地轻功，未调用外部模型，未投稿不上锁）：按需完整重读 00_运行手册.md 第十、十二节与 论文逻辑与AI使用自检_20261230.md 全文，读 论文要求总纲.md、退稿处理任务池.md 与 退稿处理车道进度.md。"
    "首项未完成 R-10，R-01 投稿入口 404 与指南页 500 外部阻塞维持（看板 T-0163，按不无限重试原则未复测）。"
    f"本段写 build_titlepage_coverletter_AEOH_v3_1.py 并运行，产出 Title_Page_AEOH_v3.1_20270102.md（2,580 字节、SHA-256 `d65b041e…`）与 .docx（12,296 字节、`04853190…`）、Cover_Letter_AEOH_v3.1_20270102.md（4,533 字节、`493da6ce…`）与 .docx（13,175 字节、`47b329cb…`），材料目录与阶段3目录两处逐字节一致；"
    "主稿冻结断言全过（af14fa93…，标题 73 字符、摘要 179 词、关键词 7、文献 31 条含 4 条 AEOH 自引、正文计量 3,794 词）。Title Page 含 Full-Length Manuscript、单一作者兼通讯 Chengxuan Wang、ORCID、单位、通讯邮箱 16263597@cumt.edu.cn、CRediT、AI 披露、Funding None、Competing 无、伦理不适用、公开仓库链接、STROBE 与致谢，无 Weihua Yang；Cover Letter 逐字引用 AEOH Aims & Scope 四条并写 scope 契合、缺口与贡献、与摘要一致的数字、前投 JOEM-26-12945 与 AEP-D-26-02455 编辑初筛退稿披露、未一稿多投与作者陈述，无撤销类邮件。"
    f"写 TitlePage_CoverLetter_AEOH_v3.1_制作核验记录_20270102.md（{len(record.encode('utf-8'))} 字节、SHA-256 `{rec_sha[:8]}…`，两处一致）；"
    "四项机检：构建断言 0 失败、writing_check rc=0、gate_text 四件 FAIL 0 / WARN 0、writing-gate 四件 PASS。"
    "未改 Manuscript_en_v3.1_AEOH.md（af14fa93… 未变）与 v3.0 稿、v2.2 稿、Annals 投稿包、原始数据、公开仓库、投稿锁与台账、A 车道与 PROGRESS.md，R-10 保持未完成。"
    "下一步本地写投稿系统填报信息表，错峰时段（12:00 至 13:59）执行门 B 三家不同厂商独立对抗并复评 P0 清零，随后 paper_quality_gate、公开仓库同步与投稿包终检与三项作者机检复跑。\n"
)
with PROG.open("a", encoding="utf-8") as f:
    f.write(progress)

status = (
    f"  **{now} 状态（本轮涉阶段6投稿前检查（R-10 第③步第十段 AEOH v3.1 Title Page 与 Cover Letter 制作），新版手册已读（2026-12-30））**："
    "写 Title_Page_AEOH_v3.1_20270102.md 与 .docx、Cover_Letter_AEOH_v3.1_20270102.md 与 .docx 及 制作核验记录（两处目录逐字节一致）；Title Page 含单一作者兼通讯 Chengxuan Wang 与通讯邮箱 16263597@cumt.edu.cn、CRediT、AI 披露、Funding、Competing、伦理、数据可用性、STROBE、致谢与计量栏，无 Weihua Yang；"
    "Cover Letter 逐字引用 AEOH Aims & Scope 四条、写缺口与贡献、结果数字与摘要一致、披露前投 JOEM-26-12945 与 AEP-D-26-02455 均为编辑初筛退稿、声明未一稿多投，无撤销类邮件；构建断言 0 失败，writing_check rc=0，gate_text 四件 FAIL 0 / WARN 0，writing-gate 四件 PASS。"
    "未改 Manuscript_en_v3.1_AEOH.md（af14fa93… 未变）与 v3.0 稿、v2.2 稿、Annals 投稿包、原始数据、公开仓库、投稿锁与台账、A 车道与 PROGRESS.md，未投稿未上锁，R-10 保持未完成；下一步写投稿系统填报信息表，错峰时段执行门 B 三家复评与 P0 清零，随后 paper_quality_gate、公开仓库同步、投稿包终检与三项作者机检复跑。\n"
)
pool = POOL.read_text(encoding="utf-8")
marker = "- [ ] R-01 《安全与环境学报》"
assert marker in pool and status not in pool
poo2 = pool.replace(marker, status + marker, 1)
POOL.write_text(poo2, encoding="utf-8")

st = json.loads(STATE.read_text(encoding="utf-8"))
st["B"] = {
    "mode": "work",
    "reason": (
        "R-10 AEOH v3.1 Title Page 与 Cover Letter 已制作并机检通过（md 与 docx 各 2 件，"
        "two dirs 一致；writing_check rc=0、gate_text FAIL 0/WARN 0、writing-gate 4/4 PASS，"
        "构建断言 0 失败，主稿 af14fa93 未变）；峰时（09:4x 至 11 点）未调外部模型；"
        "下一步本地写投稿系统填报信息表，12:00-13:59 错峰执行门 B 三家不同厂商独立对抗并复评 P0 清零，"
        "随后 paper_quality_gate、公开仓库同步与匿名回读、投稿包组装与三项作者机检复跑、投稿。"
    ),
    "next_check_minutes": 30,
    "updated_at": "2027-01-02T09:52:00",
}
STATE.write_text(json.dumps(st, ensure_ascii=False, indent=1), encoding="utf-8")

print("record_sha", rec_sha, "bytes", len(record.encode("utf-8")))
print("progress appended; pool updated; state B updated")
print(json.dumps(files, ensure_ascii=False, indent=1))
