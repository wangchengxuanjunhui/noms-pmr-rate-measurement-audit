# -*- coding: utf-8 -*-
import hashlib, json, shutil, time
from pathlib import Path

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
STAGE = ROOT / "论文流水线" / "阶段3-B-职业死亡测量审计"
SRC = ROOT / "_src" / "round020_noms" / "retreat_r10"
PROG = ROOT / "论文流水线" / "退稿处理车道进度.md"
STATUS = ROOT / "_ops" / "state" / "paper-lane-status.json"

def sha256(p: Path):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def now_str():
    return time.strftime("%Y-%m-%d %H:%M")

selfcheck_add = """

## 2027-01-02 R-10 AEOH v3.1 论证链自检（Manuscript_en_v3.1_AEOH.md，新版手册已读（2026-12-30））

对象：Archives of Environmental & Occupational Health 改投稿件 v3.1（205 行，32,607 字节，SHA-256 `af14fa93…`），前序版本 v2.2 Annals、v3.0 AEOH 均保留未改。本文件在 v2.2 Annals 论证链基础上追加 AEOH v3.1 核查，科学结论与数字未变。

### 一句话贡献

在 2023 年 NOMS 全量公开表中量化 PMR 与年龄调整死亡率两套并列表的归类分歧（定义 A 下职业 27.56% 与行业 27.63% 的原因组对高归类不一致）、排序一致性弱（中位 Spearman 0.255 与 0.193）与相对 NCHS 全国年龄调整率的水平放大（21 个顶层率合计 6.17 倍，12 个匹配单一原因 2.52 至 7.57 倍），提出监测报表同时呈现两指标与置信区间、注明各结论所依指标并记录分母与标准人口的规范含义。

### 核心结论与证据表

| 结论（对应位置） | 证据（表/图/结果文件/行号） | 基准与条件 | 竞争性解释及处理 | 结论强度与边界 |
|---|---|---|---|---|
| 约每四对原因组对一对高归类不一致（L53、L77、摘要 L5） | Table 1 L143 至 L167，Figure 1 L197，数字对账 v3.1 断言 | 定义 A，37 个可分析原因，802 职业对与 619 行业对，2023 年 18 至 90 岁公开表 | 仅定义 A 所致：定义 B 至 F 敏感性 L61 与 Table 3 L182 与 Figure 3 L201 显示分歧随口径变化但方向一致 | 描述性生态审计，不能重算年龄调整，L85 适用边界 |
| 组间排序一致性弱且部分原因秩相关为负（L57） | Table 1 L161，Figure 1 L197，补充表 A2 | 定义 A，各原因最多 22 职业组与 18 行业组 | 小组数不稳定：Wilson 区间与 bootstrap 处理，Methods L33 至 L41 | 仅限 2023 公开表与所纳入原因 |
| NOMS 率水平显著高于全国年龄调整率（L69、L81） | Table A9，NCHS Table 5 外部基准 JSON，数字对账第 8 组断言 | 21 个顶层率合计 4,628.8 对 NCHS 全因 750.5，粗率对照 1,423.8 对 922.9 | 分母为 CPS 当前就业人口且年龄截断 18 至 90，标准人口未公布，粗率比值 1.54 作外部对照 | 不可归因于单一原因，不写因果 |
| 机制示例：自杀 PMR 与全因死亡比同向（L65） | Figure 2 L199，Table 2 L169，数字对账 | 定义 A，22 职业组对数相关 0.811 与 18 行业组 0.775 | 小样本相关，以符号一致 90.91% 与绝对对数差中位 0.242 佐证 | 单原因示例，不外推全部原因 |
| 监测报表应同时呈现两指标与 CI 并注明分母与标准人口（L83、L89） | 上述四项证据与 L85 局限 | 2023 年 NOMS 公开表与 NCHS 对照 | 规范含义而非因果推断 | 处方性建议，边界为描述性证据 |

### 假设是否预先锁定

- 主要假设、主要结局与分析计划：阶段 2 分析计划锁定定义 A 为主定义、定义 B 至 F 为敏感性、37 个可分析原因与 802 职业对与 619 行业对，v3.0 与 v3.1 改写未改动任何主分析口径与数字。
- 探索性分析单独标注：高信息配对（66 职业对中 33 不一致）、自杀机制示例与 12 原因 NCHS 对照均在正文或补充表标注为敏感性、示例或外部对照。

### 不利与阴性结果

- 报告位置：L61 定义 C 将不一致率推高至 40.02% 与 44.75%，L57 秩相关为负的职业原因 6 个与行业原因 9 个，L73 职业与行业全因死亡数差 251,444 与行业 All Industries 人口格空缺，L85 局限集中一节。全部如实报告，未删不利结果，未事后换口径。

### 方法复现清单

- 数据来源、筛选与预处理：290 份 NOMS 缓存响应（273 JSON，17 HTML，访问 2026-12-27，逐件 SHA-256），18 至 90 岁、50 州与 DC、42 个原因中 37 个可分析（3 个组级、34 个叶级）。
- 划分、参数、调参与指标依据：定义 A 至 F、Wilson 95% CI、Spearman 与 Kendall、bootstrap 10,000 次（seed 20261227）、NCHS Table 5 外部基准、STROBE v3.1、数字对账 v3.1 108 项断言 0 失败。
- 随机种子、环境与代码仓库：seed 20261227，Python 3.14，公开仓库 https://github.com/wangchengxuanjunhui/noms-pmr-rate-measurement-audit（L95）。

### 反防御性写作五问

1. 优势有数据支撑吗？有，五项主结论逐条对应表格、图与数字对账断言。
2. 限制集中写一次且准确吗？是，局限集中 L85 一节，具体列举不可重算年龄调整、不可调整个体协变量、不可估计暴露反应关系与生态设计边界。
3. 是否隐藏阴性或不利结果？未隐藏，定义 C 更高不一致、负秩相关与全因死亡数差额均报告。
4. 是否事后改口径？未改，阶段 2 主定义与敏感性口径预先锁定，v3.0 与 v3.1 只改题名长度、摘要压缩、AEOH 政策含义段与表号顺序。
5. 每个实验都有论证职责吗？有，主表量化分歧，定义敏感性排除口径依赖，高信息配对排除小分母解释，外部基准提供水平对照，机制示例说明分歧来源。

### AEOH v3.1 版式与门禁状态

- 硬项实测：标题 73 字符，非结构摘要 179 词，非参考文献全文 3,794 词与粗计 3,990 词，31 条文献含 4 条 AEOH 本刊自引（编号 7、26、27、28），Table 1 至 3，Figure 1 至 3，Supplementary Table A1 至 A9。
- 已过机检：check_table_citations.py PASS（主表首次引用顺序 1、2、3），数字对账 v3.1 108 项断言 0 失败，STROBE v3.1 Reported 31 与 N/A 3 与覆盖率 31/31 等于 100.0%，Gate A 校样 21 页逐页目检 PASS，门 C 机械检查 9 件 FAIL 0 与 WARN 0，writing-gate 主稿 PASS（AI 率 37.1 low），writing_check 8 件通过。
- 未完成门禁：门 B 至少 3 家不同厂商独立对抗并复评 P0 清零（外部调用安排在错峰时段）、paper_quality_gate、公开仓库同步与匿名回读、投稿包与三项作者机检复跑。全过后才提交，拿稿号立即上锁并记投稿台账与进度与看板。
"""

ai_add = """

## 2027-01-02 R-10 AEOH v3.0 与 v3.1（Manuscript_en_v3.1_AEOH.md，新版手册已读（2026-12-30））

> 对象：退稿处理车道 R-10，阶段3-B-职业死亡测量审计，Archives of Environmental & Occupational Health 改投稿件 v3.0 与 v3.1。目标刊要求 AI 使用在 Declarations 中披露，作者承担全部责任。

| 用途 | 工具/模型/版本 | 输入与产出 | 人工核验方式与结果 | 是否用于稿件 |
|---|---|---|---|---|
| 选刊与本刊自引核验 | DeepSeek Harness 代理，cite_batch 与 cite_export，AEOH 官方页面与文献检索 | 选定 AEOH 为主要改投目标，预核 AEOH 近五年 4 条本刊文献 Doney 2021、Guimarães 2021、Gómez-García 2023、Ronaldson 2025，编号 7、26、27、28 | cite_batch 4 条 4 ok，cite_export 取注册库元数据，全部正文实质引用，选刊记录与投稿前检查记录第三节至第四节 | 是，References 编号 7、26、27、28 |
| 实质内容升级与英文写作（v3.0） | DeepSeek deepseek-flash 与 deepseek-v4-pro 辅助改写结构、压缩摘要与正文、补 AEOH 政策与监测含义段，未生成任何数据、文献或结论 | 由 v2.2 Annals 稿与阶段 2 结果构建 v3.0 稿（206 行，32,607 字节，标题 73 字符，摘要 179 词，正文 2,628 词），新增 AEOH 政策与监测含义段，保留 A 至 F 六定义、Table 1 至 3、Figure 1 至 3、Table A1 至 A9 与 NCHS 外部对照 | build_en_v3.0_AEOH.py 8 项结构断言 0 失败，数字对账 v3.0 108 项断言 0 失败，writing_check 通过，gate_text FAIL 0 与 WARN 0，v2.2 稿未改 | 是，Manuscript_en_v3.0_AEOH.md 全文 |
| 表引用顺序小修（v3.1） | DeepSeek Harness 代理，Python 3.14 脚本 revise_en_v3.1_AEOH.py | 互换 Table 2 与 Table 3 编号与表块次序，两表块均 13 行，行号与数字零改动，生成 Manuscript_en_v3.1_AEOH.md（205 行，32,607 字节，SHA-256 af14fa93…） | revise_en_v3.1_AEOH.py 21 项断言 0 失败，check_table_citations.py PASS（首次引用顺序 1、2、3，歧义表号 0 处） | 是，Manuscript_en_v3.1_AEOH.md |
| 数字对账与 STROBE 重建（v3.1） | DeepSeek Harness 代理，Python 3.14 脚本 build_r10_v31_verify.py 与 STROBE 构建核验 | 数字对账 v3.1（12,440 字节，b0835b4b…）108 项断言，STROBE v3.1（19,739 字节，01df7336…）34 子项 Reported 31 与 N/A 3，覆盖率 31/31 等于 100.0% | 数字对账 108 项断言 0 失败，STROBE 33 锚点最小相似度 0.406 与警告 0，第 12e 表号同步 Table 3 | 是，数字对账与 STROBE v3.1 |
| 排版校样与 Gate A 逐页目检（v3.1） | Python 3.14 python-docx 与 Word COM 与 pymupdf，DeepSeek 辅助编写构建与核验脚本 | GateA_proof_Manuscript_en_v3.1_AEOH.docx 2,876,992 字节（9b7522df…）与 PDF 578,260 字节（c6e10f12…，21 页） | verify_gate_a_proof_en_v3.1_AEOH.py 30 项断言 0 失败，第 16 与 17 页表页逐页目检 PASS，源稿 af14fa93… 未变 | 否，校样与门 A 记录 |
| 门 C 机械检查与 writing-gate 初检（v3.1） | gate_text.py、writing-gate.py、writing_check.py | 9 件交付与记录文件 gate_text FAIL 0 与 WARN 0，主稿 writing-gate PASS（AI 率 37.1 low，AI 腔 0，防御性 1 非阻断），writing_check 8 件通过 | 记录 门C_机械检查记录_AEOH_v3.1_20270102.md（4,133 字节，SHA-256 0d603415…），5 件内部记录 18 处 process_residue 按用途豁免 | 是，门禁记录，未改正文 |
| 独立对抗审稿（门 B） | 待执行，安排在错峰时段（12:00 至 13:59 或 18:00 后），至少 3 家不同厂商 | 尚未调用 | 尚未执行，不预先记录结果，未完成前不提交 | 否 |

## 披露声明

- 目标刊要求：Archives of Environmental & Occupational Health（Taylor & Francis）Instructions for authors（2027-01-02 直读）要求披露生成式 AI 使用与用途，AI 不得列为作者，作者对稿件内容负责。
- 稿件声明原文：Manuscript_en_v3.1_AEOH.md L103 写明准备过程中使用 DeepSeek 模型（deepseek-v4-pro 与 deepseek-flash）与其他大语言模型作为编码、数字对账、语言编辑与独立对抗审稿助手，全部数字对源表核验、全部文献经 DOI 注册库核验，作者对最终稿件负全责。
- 未用于稿件的内容：AI 未生成原始数据，未编造文献或 DOI，未替代统计复算，未替代 NCHS 外部数据的直读核验。

## 责任

- 作者确认与核验：2026-12-31 11:00 作者飞书回复全权授权流水线自主推进并确认英文 SCI(E) 单一作者兼通讯 Chengxuan Wang（16263597@cumt.edu.cn）。v3.1 全部数字、文献与结论由独立脚本核验，未另记作者逐段手工阅读签署，投稿前按投稿前检查记录与门禁流程执行。
- 独立复核状态：阶段 2 独立复核 2,496 项与主分析 192 项断言 0 失败沿用 v2 系列记录（源表与阶段 2 结果未改），v3.1 数字对账 108 项 0 失败，STROBE v3.1 Reported 31 与 N/A 3 与覆盖率 31/31 等于 100.0%，Gate A 校样 30 项断言 0 失败与 21 页逐页目检 PASS，check_table_citations PASS，check_correspondence_email PASS，check_sole_author_scie 沿用最新投稿包 PASS。门 B 至少 3 家不同厂商复评待错峰执行，随后 paper_quality_gate、公开仓库同步、投稿包与三项作者机检复跑。
- 记录人：退稿处理车道 B 车道自动代理。记录日期：2027-01-02。
"""

# 1) append selfcheck
p_sc = STAGE / "论证链自检.md"
t_sc = p_sc.read_text(encoding="utf-8")
assert "R-10 AEOH v3.1 论证链自检" not in t_sc
p_sc.write_text(t_sc.rstrip() + "\n" + selfcheck_add, encoding="utf-8")

# 2) append AI record
p_ai = STAGE / "AI使用记录.md"
t_ai = p_ai.read_text(encoding="utf-8")
assert "R-10 AEOH v3.0 与 v3.1" not in t_ai
p_ai.write_text(t_ai.rstrip() + "\n" + ai_add, encoding="utf-8")

# 3) edit precheck record
p_pc = STAGE / "投稿前检查记录_AEOH_v3.1_20270102.md"
t_pc = p_pc.read_text(encoding="utf-8")

sc_bytes, sc_hash = p_sc.stat().st_size, sha256(p_sc)
ai_bytes, ai_hash = p_ai.stat().st_size, sha256(p_ai)

anchor = "| 选刊与三问 | 目标刊推荐_改投_R-10_三问终选定刊_AEOH_20270102.md | 9,030 字节，SHA-256 `a0572f5c` | 定 AEOH |\n"
assert anchor in t_pc
new_rows = anchor + (
    f"| 论证链自检 | 论证链自检.md | {sc_bytes:,} 字节，SHA-256 `{sc_hash[:8]}` | v3.1 章节追加，新版手册接入 |\n"
    f"| AI使用记录 | AI使用记录.md | {ai_bytes:,} 字节，SHA-256 `{ai_hash[:8]}` | v3.1 章节追加，AI 披露核对 |\n"
)
t_pc = t_pc.replace(anchor, new_rows, 1)

old_pending = "- 投稿前未完成 4 项（本轮已完成原第②项初检，见 门C_机械检查记录_AEOH_v3.1_20270102.md）：① 门 B 至少 3 家不同厂商独立对抗并复评 P0 清零（外部模型调用安排错峰时段）。② paper_quality_gate。③ 公开仓库同步与匿名回读。④ 投稿包（Title Page、Cover Letter、填报信息表、上传件）、AI使用记录与论证链自检 v3.1 同步与三项作者机检复跑。"
new_pending = "- 投稿前未完成 4 项（本轮已完成原第②项初检与第④项中论证链自检和 AI 使用记录 v3.1 同步，见 门C_机械检查记录_AEOH_v3.1_20270102.md）：① 门 B 至少 3 家不同厂商独立对抗并复评 P0 清零（外部模型调用安排错峰时段）。② paper_quality_gate。③ 公开仓库同步与匿名回读。④ 投稿包（Title Page、Cover Letter、填报信息表、上传件）与三项作者机检复跑。"
assert old_pending in t_pc
t_pc = t_pc.replace(old_pending, new_pending, 1)

old_judg = "- 当前判定：v3.1 稿件内容与 AEOH scope 及全部直读硬项一致，表引用顺序小修完成并复检 PASS，数字对账 108 项与 STROBE 31/31 重跑 0 失败，Gate A 校样 v3.1 重建并独立核验 30 项 0 失败、第 16 与 17 页表页复检 PASS，创新性评估 36/40 已就绪，门 C 机械检查 9 件与 writing-gate 初检 PASS（Gate B 定稿后复跑）。"
new_judg = old_judg + f"论证链自检.md 与 AI使用记录.md 已追加 AEOH v3.1 章节（{sc_bytes:,} 字节 SHA-256 `{sc_hash[:8]}` 与 {ai_bytes:,} 字节 SHA-256 `{ai_hash[:8]}`）。"
assert old_judg in t_pc
t_pc = t_pc.replace(old_judg, new_judg, 1)

p_pc.write_text(t_pc, encoding="utf-8")
pc_bytes, pc_hash = p_pc.stat().st_size, sha256(p_pc)

# 4) copy to _src
for p in (p_sc, p_ai, p_pc):
    shutil.copy2(p, SRC / p.name)

# 5) append progress line
ts = time.strftime("%Y-%m-%d %H:%M")
prog_line = (
    f"\n{ts} ｜ 本轮涉阶段6投稿前检查（R-10 第③步第七段 AEOH v3.1 论证链自检与 AI 使用记录同步），新版手册已读（2026-12-30） ｜ "
    "退稿处理车道 R-10 推进（本地轻量，未投稿不上锁）：按需重读 00_运行手册.md 第十、十二节与 论文逻辑与AI使用自检_20261230.md 第二至五节，读 退稿处理任务池.md、退稿处理车道进度.md 与 论文要求总纲.md 要点。"
    "首项未完成 R-10，R-01 投稿入口 404 与指南页正文空外部阻塞维持（看板 T-0163，按不无限重试原则未复测）。"
    f"为阶段3目录 论证链自检.md 追加 AEOH v3.1 章节（一句话贡献、核心结论与证据表 5 行、假设锁定、不利结果、方法复现、反防御性写作五问、AEOH 版式与门禁状态），更新为 {sc_bytes:,} 字节、SHA-256 {sc_hash[:12]}…；"
    f"为 AI使用记录.md 追加 AEOH v3.0 与 v3.1 章节（7 行用途表含门 B 待执行为否、AEOH AI 披露声明、责任与独立复核状态），更新为 {ai_bytes:,} 字节、SHA-256 {ai_hash[:12]}…；"
    "两件与 投稿前检查记录_AEOH_v3.1_20270102.md 在阶段3目录与 _src/round020_noms/retreat_r10 两处逐字节一致；"
    f"投稿前检查记录_AEOH_v3.1_20270102.md 第二节补两件规模与哈希、第七节当前判定补记且未完成第④项收窄为投稿包与三项作者机检复跑，更新为 {pc_bytes:,} 字节、SHA-256 {pc_hash[:12]}…。"
    "未改 Manuscript_en_v3.1_AEOH.md（af14fa93… 未变）与 v3.0 稿（db5adb1c… 未变）、v2.2 稿、原始数据、公开仓库、投稿锁与台账、A 车道与 PROGRESS.md，未投稿未上锁，R-10 保持未完成；"
    "状态 B 记 work，下一步错峰时段（12:00 至 13:59 或 18:00 后）执行门 B 至少 3 家不同厂商独立对抗并复评 P0 清零，随后 paper_quality_gate、公开仓库同步、投稿包与三项作者机检复跑。"
)
pt = PROG.read_text(encoding="utf-8")
PROG.write_text(pt.rstrip() + "\n" + prog_line + "\n", encoding="utf-8")

# 6) update state
st = json.loads(STATUS.read_text(encoding="utf-8"))
st["B"] = {
    "mode": "work",
    "reason": "R-10 AEOH v3.1 第③步第七段完成：论证链自检.md 与 AI使用记录.md 追加 AEOH v3.1 章节并同步投稿前检查记录与 _src，三件 writing_check 与 gate_text 待本轮复检，未完成 4 项收窄为门B三家复评、paper_quality_gate、公开仓库同步、投稿包与三项作者机检。下一步错峰（12:00-13:59 或 18:00 后）执行门B。",
    "next_check_minutes": 30,
    "updated_at": time.strftime("%Y-%m-%dT%H:%M:%S"),
}
STATUS.write_text(json.dumps(st, ensure_ascii=False, indent=2), encoding="utf-8")

res = {
    "selfcheck": {"bytes": sc_bytes, "sha256": sc_hash},
    "ai_record": {"bytes": ai_bytes, "sha256": ai_hash},
    "precheck": {"bytes": pc_bytes, "sha256": pc_hash},
    "progress_appended_at": ts,
}
(SRC / "update_r10_step3e_selfcheck_ai_result.json").write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
print(json.dumps(res, ensure_ascii=False))
