# -*- coding: utf-8 -*-
"""Write AEOH v3.0 pre-submission check record, run gates, sync to _src, append progress, update pool and lane state."""
import hashlib
import json
import shutil
import subprocess
import sys
from datetime import datetime
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
D3 = BASE / "论文流水线" / "阶段3-B-职业死亡测量审计"
SRC = BASE / "_src" / "round020_noms" / "retreat_r10"
PROG = BASE / "论文流水线" / "退稿处理车道进度.md"
POOL = BASE / "论文流水线" / "退稿处理任务池.md"
STATUS = BASE / "_ops" / "state" / "paper-lane-status.json"
WC = BASE / "_ops" / "scripts" / "writing_check.py"
GT = Path(r"C:\Users\ThinkBook\.dsh\skills\submission-gate\scripts\gate_text.py")
NOW = datetime.now()
TS = NOW.strftime("%Y-%m-%d %H:%M")
ISO = NOW.strftime("%Y-%m-%dT%H:%M:%S")


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def desc(name):
    p = D3 / name
    return f"{p.stat().st_size:,} 字节，SHA-256 `{sha(p)[:8]}`"


ms = D3 / "Manuscript_en_v3.0_AEOH.md"
docx = D3 / "GateA_proof_Manuscript_en_v3.0_AEOH.docx"
pdf = D3 / "GateA_proof_Manuscript_en_v3.0_AEOH.pdf"
strobe = D3 / "STROBE_checklist_en_v3.0_AEOH.md"
nums = D3 / "数字对账_en_v3.0_AEOH_20270102.md"
innov = D3 / "创新性评估_AEOH_v3_20270102.md"
gatea = D3 / "门A_逐页目检记录_en_v3.0_AEOH_20270102.md"
layout = D3 / "AEOH_v3.0_模板重排记录_20270102.md"
upg = D3 / "v3.0内容升级记录_R-10_AEOH_20270102.md"
pick = D3 / "目标刊推荐_改投_R-10_三问终选定刊_AEOH_20270102.md"

assert sha(ms) == "db5adb1c5aa2136c0bbd5c8f07ff545b8547e953dc02471fff4d5a22dec62491", sha(ms)
assert sha(docx).startswith("f43af760"), sha(docx)
assert sha(pdf).startswith("273cb580"), sha(pdf)
assert sha(strobe).startswith("6c0bf1aa"), sha(strobe)
assert sha(nums).startswith("460a53c7"), sha(nums)
assert sha(innov).startswith("3ffb6afb"), sha(innov)
assert sha(gatea).startswith("18f103e0"), sha(gatea)

record = f"""# 投稿前检查记录（投稿就绪检查）· Archives of Environmental & Occupational Health 改投 v3.0 单一作者版（R-10，2027-01-02）

> 对象：退稿处理车道 R-10，阶段3-B-职业死亡测量审计，稿件 `Manuscript_en_v3.0_AEOH.md`（205 行，32,607 字节，SHA-256 `db5adb1c…`）。
> 本轮为第③步第四段阶段 6 投稿前检查记录编写，未投稿、未上锁。依据 2026-12-30 新版手册第十与第十二节、论文逻辑与AI使用自检 2026-12-30、论文要求总纲、退稿返修意见库第四节 14 项与经验库学习摘要第五节五问。
> 前置记录：`退稿处理记录_R-10_AnnalsOfEpidemiology_AEP-D-26-02455_20270102.md`、`目标刊推荐_改投_R-10_三问终选定刊_AEOH_20270102.md`、`v3.0内容升级记录_R-10_AEOH_20270102.md`。

## 一、期刊信息（含收录库与分区，来源与查询日期）

- 刊名与出版方：Archives of Environmental & Occupational Health（AEOH），Taylor & Francis，ISSN 1933-8244。
- 收录库：SCIE（登记表第 111 行 2026-12-18 已核，T&F 官方 Aims & Scope 页 Abstracting and indexing 列 Science Citation Index，2027-01-02 直读记录）。
- 分区：JCR 分区待核（上述官方页未列），中科院 2025 医学 4 区为 X-MOL 二手待核，非 Top。CiteScore 4.4 Q2，2025 IF 1.2，5 年 IF 1.8（T&F 官方 2027-01-02）。
- 费用：订阅路线 0 APC，开放获取可选（T&F 官方 2027-01-02）。
- 录用率与速度：接受率 9%，投稿至首决平均 75 天，外审后首决平均 204 天，录用到上线平均 15 天（T&F 官方 2027-01-02）。
- 在投锁与台账：`_ops/submission-locks.json` updated 2027-01-02T08:34:35 共 89 条（locked 72，released 17），AEOH 0 命中，投稿台账无 AEOH 记录，无 A 车道预留。回避 Annals of Epidemiology（AEP-D-26-02455 已 released）与 Journal of Occupational and Environmental Medicine。
- 三问比较表：见 `目标刊推荐_改投_R-10_三问终选定刊_AEOH_20270102.md`（AEOH 与 Journal of Epidemiology、Annals of Agricultural and Environmental Medicine 三刊比较，含 APC 栏，AEOH 定为首选与唯一改投目标）。

## 二、稿件与配套材料清单（截至 2027-01-02 09:24 冻结件）

| 材料 | 文件 | 规模与哈希 | 状态 |
|---|---|---|---|
| 主稿 | Manuscript_en_v3.0_AEOH.md | {desc("Manuscript_en_v3.0_AEOH.md")} | 冻结 |
| Gate A proof DOCX | GateA_proof_Manuscript_en_v3.0_AEOH.docx | {desc("GateA_proof_Manuscript_en_v3.0_AEOH.docx")} | 已生成 |
| Gate A proof PDF | GateA_proof_Manuscript_en_v3.0_AEOH.pdf | {desc("GateA_proof_Manuscript_en_v3.0_AEOH.pdf")}，21 页 | 已生成 |
| 模板重排记录 | AEOH_v3.0_模板重排记录_20270102.md | {desc("AEOH_v3.0_模板重排记录_20270102.md")} | 完成，独立核验 30 项 0 失败 |
| 门 A 逐页目检记录 | 门A_逐页目检记录_en_v3.0_AEOH_20270102.md | {desc("门A_逐页目检记录_en_v3.0_AEOH_20270102.md")} | PASS，21 页逐页 |
| 数字对账 | 数字对账_en_v3.0_AEOH_20270102.md | {desc("数字对账_en_v3.0_AEOH_20270102.md")} | 108 项断言 0 失败 |
| STROBE 清单 | STROBE_checklist_en_v3.0_AEOH.md | {desc("STROBE_checklist_en_v3.0_AEOH.md")} | Reported 31，N/A 3，Partial 0，Reported 覆盖率 31/31=100.0%，33/34=97.1% |
| 创新性评估 | 创新性评估_AEOH_v3_20270102.md | {desc("创新性评估_AEOH_v3_20270102.md")} | 实质自评 36/40（四维各 9/10） |
| 内容升级记录 | v3.0内容升级记录_R-10_AEOH_20270102.md | {desc("v3.0内容升级记录_R-10_AEOH_20270102.md")} | 完成 |
| 选刊与三问 | 目标刊推荐_改投_R-10_三问终选定刊_AEOH_20270102.md | {desc("目标刊推荐_改投_R-10_三问终选定刊_AEOH_20270102.md")} | 定 AEOH |

稿件硬项实测：标题 73 字符（不超过 75），摘要 179 词非结构（不超过 200），非参考文献全文 3,794 词（空白分词）与 3,990 词（粗计，均不超过 4,000），正文 Introduction 至 Conclusions 2,628 词，关键词 7 个，参考文献 31 条按首现 1 至 31 连续且全部被引，Table 1 至 3，Figure 1 至 3，Supplementary Table A1 至 A9 与 STROBE 清单。4 条 AEOH 本刊自引为编号 7（Ronaldson 2025）、26（Doney 2021）、27（Guimarães 2021）、28（Gómez-García 2023），DOI 经 cite_batch 4/4 ok 与 cite_export 验真。

## 三、Aims & Scope 原文逐条对应（T&F 官方 Aims & Scope 页，2027-01-02 直读）

原文引文：

> Founded in 1919 as the Journal of Industrial Hygiene and later known as the Archives of Environmental Health, AEOH has been at the forefront of research connecting environmental and occupational conditions to human health. AEOH addresses timely and impactful topics such as the health effects of occupational exposures, the environmental determinants of disease, and the psychosocial factors shaping modern workplaces. The journal publishes high-quality international research across disciplines central to environmental and occupational health, including epidemiology, toxicology and occupational exposures, with discussion that places findings in the broader context of public health, policy, and sustainability.

| 维度 | 原文条目 | 稿件 v3.0 对应位置与内容 | 是否对应 |
|---|---|---|---|
| 研究问题与主题 | connecting environmental and occupational conditions to human health | 题目 L1、Introduction L11 至 L17，2023 年美国 NOMS 职业死亡监测中 PMR 与年龄调整死亡率的分歧测量审计 | 对应 |
| 职业暴露健康效应 | the health effects of occupational exposures | Methods L21 至 L25，NOMS 职业与行业死亡证明分类，37 类可分析死因，802 个职业配对与 619 个行业配对 | 对应 |
| 环境与职业决定因素 | the environmental determinants of disease | Methods L21 至 L25 与 L37 至 L39，行业与职业分类、CPS 分母与标准人口、NCHS 2023 全国年龄调整率外部基准 | 对应 |
| 现代工作场所社会心理因素 | the psychosocial factors shaping modern workplaces | 不作独立维度，不引申。自杀（020）作为 37 类死因之一进入分析（Table 1、Results L55 至 L57），不宣称社会心理机制 | 原为 such as 举例，不适用 |
| 学科范围 | including epidemiology, toxicology and occupational exposures | epidemiology 与 occupational exposures 直接对应，Methods L33 统计测量，Results L47 至 L73 | 对应 |
| 政策与可持续含义 | discussion that places findings in the broader context of public health, policy, and sustainability | Discussion L81 职业健康实践与监测报表建议，Conclusions L89 报告规范，落在职业死亡监测政策与公共卫生实践 | 对应 |

scope 判定：研究问题、数据、方法、结论四项均可对到 Aims & Scope 原文明列条目，无需引申。投稿信待写，须明写上述 scope 契合。

## 四、Author Guidelines 要求文档逐条核对表（T&F Instructions for authors，2027-01-02 直读）

| 编号 | 官方要求 | v3.0 现状 | 是否合规 | 对应位置与证据 |
|---|---|---|---|---|
| 1 | Full-Length Manuscripts 不超过 4,000 词（含摘要，参考文献不计入） | 非参考文献 3,794 词（空白分词）与 3,990 词（粗计） | 合规 | 数字对账记录第 3 节与构建脚本断言 |
| 2 | 非结构摘要不超过 200 词 | 179 词单段非结构摘要 | 合规 | 摘要 L5，数字对账断言 |
| 3 | 标题不超过 75 字符 | 73 字符 `PMR and Age-Adjusted Rate Disagreement in US Occupational Mortality, 2023` | 合规 | 题目 L1 |
| 4 | format-free submission（格式自由投稿） | 主稿与 Gate A proof 按 A4、2.54 cm 边距、Times New Roman 12 pt、双倍行距、三线表、连续行号 | 合规 | `AEOH_v3.0_模板重排记录_20270102.md` |
| 5 | 单匿名审稿（single-anonymized） | 主稿不设双盲去标识，CRediT 署名 Chengxuan Wang（L101），单位与通讯邮箱待单列 Title Page | 合规，Title Page 待建 | L101 与第七节待办 |
| 6 | 披露生成式 AI 使用 | L103 写明 DeepSeek 等模型用于代码、数字对账、语言编辑与对抗审稿，全部数字回源与文献经 DOI 注册库核验，作者负全责 | 合规 | L103 |
| 7 | 利益冲突声明 | L99 为 None declared | 合规 | L99 |
| 8 | 数据共享政策 | L95 给出公开仓库链接与数据清单 | 合规 | L95 |
| 9 | 基金与伦理 | L97 为 None，L93 伦理审批不适用（公开聚合数据） | 合规 | L93 与 L97 |
| 10 | 参考文献 | 31 条编号文献按正文首现 1 至 31 连续且全部被引，保留 DOI | 合规（表引用顺序另见第五节第 13 项 FAIL） | L107 至 L139，数字对账 |
| 11 | 本刊自引至少 3 条（用户令硬门槛，近五年且正文实质引用） | 4 条（编号 7、26、27、28），DOI 经 cite_batch 4/4 ok 与 cite_export 验真 | 合规 | L11、L13、L77、L79、L131 等 |
| 12 | 单一作者兼通讯与通讯邮箱 | Chengxuan Wang 单一作者，通讯邮箱 16263597@cumt.edu.cn 待写入 Title Page 与系统字段 | 待完成，存量机检 PASS | check_correspondence_email.py PASS（阶段3目录 21 件明示记录） |
| 13 | 图表与补充材料 | 3 表（L143 至 L193）、3 图注（L197 至 L201）、Supplementary Table A1 至 A9 与 STROBE 清单（L203 至 L205） | 合规 | STROBE 31/31=100.0%，Gate A 21 页逐页 PASS |

## 五、退稿风险自查清单（退稿返修意见库第四节 14 项逐项结论）

| 序号 | 自查问题 | 结论 | 依据 |
|---|---|---|---|
| 1 | 一句话贡献、最接近 3 篇（DOI 核实）差异与最笨合理基准对照在主表 | 是 | `创新性评估_AEOH_v3_20270102.md` 第三节至第五节 |
| 2 | 创新性实质自评不低于 36/40，近五年同题文献已查 | 是 | 创新性评估 36/40（四维各 9/10） |
| 3 | Aims & Scope 原文逐条对应到稿件位置，投稿信写明 scope 契合 | 部分是 | 本记录第三节已写，投稿信待写 |
| 4 | 摘要每个数字正文可查，数字对账 0 失败，跨节一致 | 是 | 数字对账 108 项断言 0 失败 |
| 5 | 核心前提与分母与字段定义有一手依据 | 是 | Methods L21 至 L41 引 [3,4,31]，NOMS 与 NCHS 官方来源 |
| 6 | 敏感性至少 3 项含外部对照，结论措辞不超证据 | 是 | 定义 A 至 F、高信息配对、NCHS 外部基准，Limitations L85 与 Conclusions L89 措辞受限 |
| 7 | 上传件身份词与双盲件 | 不适用 | AEOH 为单匿名审稿，无双盲要求。主稿无单位与邮箱，仓库链接为公开数据声明 |
| 8 | 体例合期刊要求，门 A 逐页目检、门 B 至少 3 家厂商、门 C 通过 | 部分 | 门 A 21 页 PASS。门 B 三家复评、门 C 与 paper_quality_gate 待办 |
| 9 | 三问比较表已填、首选明确、本刊自引至少 3 条、在投锁无冲突 | 是 | 三问终选记录、4 条自引、在投锁 0 命中 |
| 10 | 目标刊近 3 年未发同题 | 是（检索范围内） | AEOH 近五年检索到 4 条相关文献，未见 PMR 与年龄调整率分歧审计同题（检索见选刊记录）。投稿前以标题关键词再复核一次 |
| 11 | 作者信息与署名 | 部分 | check_correspondence_email PASS，check_sole_author_scie 对最新投稿包 PASS。v3.0 的 Title Page、Cover Letter、填报信息表与投稿包待建后重跑三项 |
| 12 | 匿名化与文档属性机检 | 待办 | 单匿名无需双盲去标识。DOCX 属性与元数据在投稿包阶段以 check_anonymization 与 DOCX 卫生脚本机检 |
| 13 | 表引用顺序与称谓机检 | FAIL | check_table_citations.py FAIL：主表首次引用顺序 [1, 3, 2]，Table 3 在 Table 2 前被引（Results L57 对 L59）。须 v3.1 小修，方案见第七节 |
| 14 | 返修自动处置 | 是（机制） | 2027-01-01 机制已上线，本轮无需返修 |

## 六、经验库学习应用与五问回答

经验库学习应用（历史根因到本轮措施）：

1. 根因 G 编辑初筛优先级不足（同稿 4 天内 JOEM 与 Annals 两次编辑初筛退稿）→ 执行换刊冻结并做 v3.0 实质改写，新增职业健康实践与监测报表规范含义，回应编辑初筛五问中的贡献超越描述性审计、决策含义与外部验证三项。
2. 根因 C 读者群契合度 → 按 AEOH 职业与环境健康实践读者重定位，Discussion L81 与 Conclusions L89 直接写监测报表规范，Aims & Scope 第四条落在原文。
3. 根因 A 与 B 新颖性与证据强度 → 保留 A 至 F 六种定义、高信息配对与 NCHS 2023 外部基准，创新性 36/40，数字对账 108 项断言 0 失败，STROBE 31/31。
4. 体例与硬项类 → 标题 73 字符、摘要 179 词非结构、正文小于 4,000 词、AEOH 自引 4 条全部前置核验，数字对账断言已锁定 S1 硬项口径。
5. 期刊自引硬门槛 → 4 条近五年 AEOH 文献经 cite_batch 与 cite_export 核验后正文实质引用。

落笔前五问：

1. 最像 3 条历史根因：G 编辑初筛优先级不足、C 读者群契合、A 新颖性，对应措施见上。
2. scope 逐条位置：本记录第三节。
3. 五个硬门槛机检状态：数字对账 PASS（108 项断言）。表引用顺序 FAIL（第五节第 13 项）。匿名化与文档属性、作者与通讯邮箱、要求文档三项部分完成并列入第七节待办，全过前不投。
4. 审稿人三问预演：贡献一句话见创新性评估第三节，基准对照见第五节，结论强度见 Limitations L85 与 Conclusions L89。
5. 若本轮再退稿的第一条能力更新预案：若 AEOH 仍编辑初筛退稿，把编辑初筛视角五问与同题发表记录核对升为选刊脚本硬门槛，并在投稿前检查记录固化。

## 七、当前判定、阻断项与下一步

- 当前判定：稿件内容与 AEOH scope 及全部直读硬项一致，门 A 21 页逐页 PASS，数字对账、STROBE 与创新性评估已就绪。
- 投稿前未完成 6 项：① 表引用顺序 FAIL，须 v3.1 小修（将 Table 2 与 Table 3 互换编号，或调整正文首次引用顺序，同步数字对账、STROBE、Gate A 校样与门 A 复检）。② 门 B 至少 3 家不同厂商独立对抗并复评 P0 清零。③ 门 C 与 writing-gate。④ paper_quality_gate。⑤ 公开仓库同步与匿名回读。⑥ 投稿包（Title Page、Cover Letter、填报信息表、上传件）、AI使用记录与论证链自检 v3.0 同步与三项作者机检复跑。
- 结论：本轮不投。6 项全部 PASS 后才提交，拿稿号立即上锁并记投稿台账与 PROGRESS 与看板。
- 本轮未改 `Manuscript_en_v3.0_AEOH.md`（db5adb1c… 未变）、v2.2 稿、原始数据、公开仓库、投稿锁与投稿台账、A 车道与 PROGRESS.md，未投稿未上锁，R-10 保持未完成。
"""

rec_name = "投稿前检查记录_AEOH_v3.0_20270102.md"
rec_d = D3 / rec_name
rec_s = SRC / rec_name
rec_d.write_text(record, encoding="utf-8")
rec_s.write_bytes(rec_d.read_bytes())
assert rec_d.read_bytes() == rec_s.read_bytes()

# run writing_check and gate_text
r1 = subprocess.run([sys.executable, str(WC), str(rec_d)], capture_output=True, text=True, encoding="utf-8", errors="replace")
r2 = subprocess.run([sys.executable, str(GT), str(rec_d)], capture_output=True, text=True, encoding="utf-8", errors="replace")
print("writing_check rc=", r1.returncode)
print((r1.stdout or "").strip()[-700:])
print("gate_text rc=", r2.returncode)
print((r2.stdout or "").strip()[-500:])
print("record", rec_d.stat().st_size, sha(rec_d)[:8], "synced", rec_s.stat().st_size)

# progress line
line = (
    f"{TS} ｜ 本轮涉阶段6投稿前检查（R-10 第③步第四段 AEOH v3.0 投稿前检查记录），新版手册已读（2026-12-30）"
    f" ｜ 退稿处理车道 R-10 推进（本地轻量，未投稿不上锁）：按需重读 00_运行手册.md 第十、十二节与 "
    f"论文逻辑与AI使用自检_20261230.md 第二至五节，读 退稿处理任务池.md、退稿处理车道进度.md 与 论文要求总纲.md 要点。"
    f"首项未完成 R-10，R-01 投稿入口 404 与指南页正文空外部阻塞维持（看板 T-0163，按不无限重试原则未复测）。"
    f"写 {rec_name}（{rec_d.stat().st_size:,} 字节、SHA-256 {sha(rec_d)[:8]}…，材料目录与 _src/round020_noms/retreat_r10 两处逐字节一致）："
    f"第一节 AEOH 期刊信息（SCIE 登记表第 111 行 2026-12-18 已核，T&F 官方 2027-01-02 直读 IF 1.2、CiteScore 4.4 Q2、0 APC、接受率 9%、首决 75 天、外审后首决 204 天，JCR 分区与中科院分区待核，在投锁 89 条 0 命中、台账与 A 车道无占用、回避 Annals 与 JOEM）；"
    f"第二节 10 件冻结材料清单与哈希（主稿 db5adb1c…、Gate A proof DOCX f43af760… 与 PDF 273cb580… 21 页、STROBE 6c0bf1aa…、数字对账 460a53c7… 108 项断言、创新性 3ffb6afb… 36/40、门A 18f103e0…）；"
    f"第三节 Aims & Scope 原文全文引用与五维逐条对应（职业暴露健康效应、环境决定因素、学科范围、政策与可持续含义均对应，社会心理因素按 such as 举例不引申）；"
    f"第四节 T&F Instructions for authors 2027-01-02 直读 13 条要求逐条写要求与现状与是否合规（4,000 词、200 词非结构摘要、75 字符题名、format-free、单匿名、生成式 AI 披露、利益冲突、数据共享、基金与伦理、31 条文献、4 条本刊自引、单一作者与通讯邮箱待 Title Page、3 表 3 图与 A1 至 A9 与 STROBE）；"
    f"第五节 退稿风险自查 14 项逐项（11 是，2 部分，1 不适用，2 待办，1 FAIL）；"
    f"第六节经验库学习应用 5 条与五问回答；第七节判定与 6 项阻断。"
    f"本轮机检发现新阻断：check_table_citations.py FAIL（主表首次引用顺序 [1, 3, 2]，Table 3 在 Table 2 前被引，L57 对 L59），须 v3.1 小修（Table 2 与 Table 3 互换编号或调整首次引用顺序并同步数字对账、STROBE 与 Gate A 校样复检）；"
    f"check_correspondence_email.py PASS（阶段3目录 21 件明示记录），check_sole_author_scie.py PASS（对最新投稿包 Annals v2.2）。"
    f"writing_check rc={r1.returncode}，gate_text rc={r2.returncode}。记录含经验库学习应用 5 条与五问 5 条。"
    f"未改 Manuscript_en_v3.0_AEOH.md（db5adb1c… 未变）与 v2.2 稿与 Annals 投稿包与原始数据与公开仓库与投稿锁台账与 A 车道与 PROGRESS.md，未投稿未上锁，R-10 保持未完成；状态 B 记 work，"
    f"下一步 R-10 第③步第五段 v3.1 表引用顺序小修并重跑数字对账与 STROBE 与 Gate A 复检，随后错峰时段门 B 三家不同厂商复评与门 C 与 paper_quality_gate 与公开仓库同步与投稿包终检。"
)
old = PROG.read_text(encoding="utf-8")
if line not in old:
    with PROG.open("a", encoding="utf-8") as f:
        f.write("\n" + line + "\n")

# task pool: insert status before - [ ] R-01 line
pl = POOL.read_text(encoding="utf-8").splitlines()
idx = None
for i, s in enumerate(pl):
    if s.startswith("- [ ] R-01 《安全与环境学报》"):
        idx = i
        break
assert idx is not None
status_block = (
    f" **{NOW.strftime('%Y-%m-%d %H:%M')} 状态（本轮涉阶段6投稿前检查（R-10 第③步第四段 AEOH v3.0 投稿前检查记录），"
    f"新版手册已读（2026-12-30））**：写 {rec_name}（{rec_d.stat().st_size:,} 字节、SHA-256 {sha(rec_d)[:8]}…，材料目录与 _src 一致），"
    f"含 AEOH 期刊信息与 Aims & Scope 原文逐条对应与 T&F Instructions 13 条逐项核对与退稿风险自查 14 项与经验库学习应用与五问。"
    f"机检：check_table_citations.py FAIL（主表首次引用顺序 [1, 3, 2]，Table 3 在 Table 2 前被引），列为本轮新阻断，须 v3.1 小修后复检。"
    f"check_correspondence_email.py PASS，check_sole_author_scie.py PASS。"
    f"未改 Manuscript_en_v3.0_AEOH.md（db5adb1c… 未变）与 v2.2 稿与原始数据与公开仓库与投稿锁台账与 A 车道与 PROGRESS.md，未投稿未上锁，R-10 保持未完成。"
    f"下一步 v3.1 表引用顺序小修并重跑数字对账与 STROBE 与 Gate A 复检，随后门 B 三家不同厂商复评与门 C 与 paper_quality_gate 与公开仓库同步与投稿包终检。"
)
if status_block.strip() not in "\n".join(pl):
    pl.insert(idx, status_block)
    pl.insert(idx, "")
    POOL.write_text("\n".join(pl) + ("\n" if POOL.read_text(encoding="utf-8").endswith("\n") else ""), encoding="utf-8")

st = json.loads(STATUS.read_text(encoding="utf-8"))
st["B"] = {
    "mode": "work",
    "reason": "R-10 第③步第四段 AEOH v3.0 投稿前检查记录完成（含 Aims & Scope 原文逐条对应、T&F 指南 13 条逐项核对、退稿风险自查 14 项、经验库学习应用与五问），机检发现 check_table_citations FAIL（主表首次引用顺序 [1,3,2]）需 v3.1 小修；下一步 v3.1 表引用小修与数字对账/STROBE/Gate A 复检，随后错峰门 B 三家复评、门 C、paper_quality_gate、公开仓库与投稿包",
    "next_check_minutes": 30,
    "updated_at": ISO,
}
STATUS.write_text(json.dumps(st, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("status_B", st["B"]["mode"], st["B"]["updated_at"])
print("pool_lines", len(pl), "insert_idx", idx)

