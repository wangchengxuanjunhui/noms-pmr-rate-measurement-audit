# -*- coding: utf-8 -*-
"""Generate 数字对账_en_v2.1_Annals_2026-12-30.md from check_numbers_en_v2_1_Annals_result.json."""
import json
from pathlib import Path

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
D3 = ROOT / "阶段3-B-职业死亡测量审计"
R05 = ROOT / "_src" / "round020_noms" / "retreat_r05"
res = json.loads((R05 / "check_numbers_en_v2_1_Annals_result.json").read_text(encoding="utf-8"))
checks = res["checks"]

groups = [
    ("I", "I. 输入冻结与哈希校验", lambda i: i.startswith("I")),
    ("S", "S. 结构与期刊格式（Annals 硬项）", lambda i: i.startswith("S")),
    ("V", "V. v2.1 采信修订落实（P1 与 P2）", lambda i: i.startswith("V")),
    ("A", "A. 主结果分类与排序", lambda i: i.startswith("A")),
    ("B", "B. 定义敏感性（Table 2）", lambda i: i.startswith("B")),
    ("C", "C. 稳健性与高信息子集", lambda i: i.startswith("C")),
    ("D", "D. 机制、示例与闭合", lambda i: i.startswith("D")),
    ("E", "E. 外部基准（NCHS 2023 独立复算）", lambda i: i.startswith("E")),
    ("T", "T. 数字溯源与摘要核对", lambda i: i.startswith("T")),
]

lines = []
lines.append("# 数字对账 · Manuscript_en_v2.1_Annals.md（R-05 第③步 v2.1，2026-12-30）")
lines.append("")
lines.append("- 稿件：`阶段3-B-职业死亡测量审计/Manuscript_en_v2.1_Annals.md`（213 行，37,777 字节，SHA-256 `c5cfb55529fe33124ceab2e940f791ad3e81242197997846bf9661ed6249a3f8`），由 `Manuscript_en_v2_Annals.md`（37,264 字节，213 行，SHA-256 `4cec157d14aace8431df5e17bca8b437bcd8c67b19a18f64ffbc0db3cfe352c1`，未改）24 处行内替换生成，落实门 B v2 首轮采信的 5 条文本 P1 与 10 项 P2 小修。")
lines.append("- 对账脚本：`_src/round020_noms/retreat_r05/check_numbers_en_v2_1_Annals.py`（由 `check_numbers_en_v2_Annals.py` 经 `build_check_numbers_v2_1.py` 20 处断言替换生成）。结果 JSON：`_src/round020_noms/retreat_r05/check_numbers_en_v2_1_Annals_result.json`。")
lines.append("- 真源：`阶段2-B-职业死亡测量审计/results_stage2.json`（SHA-256 `0ec87886…`）、`verify_stage2_result.json`（`421f3ff9…`）、冻结面板 `pairs_2023_panel.csv`、`cause_2023_panel.csv`、`all_aggregate_rates_2023.csv`、`denominators_2023_panel.csv`、`year_selected_2020_2023.csv`、`cluster_bootstrap_check.json`（`eac7ad02…`）、`external_benchmark_nchs_2023.json`（`95e3d3bc…`）、NCHS Table 5 HTML（1,127,584 字节，SHA-256 `17e7c38f5ef46bcc01e3a1e388e8e7648b7200d7143b7ff1fdd5024cedb5353d`）、`Supplementary_Table_A9_Annals_v2.md`（2,998 字节，SHA-256 `cfd433a3…`）。未改动数字另以 `Manuscript_en_v1_JOEM.md`（`8649d3ae…`）与 `Appendix_en_v2_JOH.md`（`f63fd829…`）作溯源集。")
lines.append("- 检查项：163 项，PASS 163，FAIL 0，结论 **PASS**。")
lines.append("")
lines.append("## 一、检查范围与口径")
lines.append("")
lines.append("1. 输入冻结：v2.1 稿（37,777 字节、213 行、SHA-256 c5cfb555…）、v2 稿（37,264 字节、213 行、SHA-256 4cec157d… 未变）、Table A9、阶段 2 结果 JSON、阶段 2 校验 JSON、五件冻结面板、cluster bootstrap JSON、外部基准 JSON、NCHS Table 5 HTML、v1 JOEM 稿与 Appendix_en_v2_JOH.md 的字节数、行数与 SHA-256 全部与冻结值一致。阶段 2 独立复核 2,496 项断言 0 失败，主分析 192 项断言 0 失败。")
lines.append("2. 结构与期刊硬项：Annals of Epidemiology Original article 口径，正文 2,997 词不超过 3,000 词（余量 3 词），结构摘要 194 词不含标签与 198 词含四标题不超过 200 词，3 表 3 图共 6 件不超过 6 件，27 条 Vancouver 方括号文献按首现 1 至 27 且全部被引，含 5 条 Annals 本刊自引，Supplementary Table A1 至 A9 均在正文被引，JOEM 专有段与 5 条 JOEM 自引已清零。")
lines.append("3. v2.1 采信修订：对门 B v2 首轮 5 条文本 P1 与采信 P2 项逐条确认在位，并确认旧拼写、旧 p 值格式、Kendall τ-b 与被替换旧表述清零，叶层分母、差异百分点与三位有效数字科学计数由脚本复算一致。")
lines.append("4. 主结果与敏感性：Table 1 与 Table 2 的每个数值单元格、分类方向、排序相关、bootstrap 区间、前五与前十重合均值与随机期望、定义 B 至 F 计数与 Wilson 区间全部与 `results_stage2.json` 及 `cluster_bootstrap_check.json` 逐项比对。")
lines.append("5. 稳健性与闭合：叶层死因、率 CI 相对宽度小于 50%、死因死亡数不少于 50 的高信息子集、行业 18 组全因参照、聚合率等价性、6 个示例配对（Table 3）、全因构成机制与计数表闭合 12 个数值逐项比对。")
lines.append("6. 外部基准：从 NCHS Table 5 原始 HTML 重新解析 2023 年年龄调整率与粗率（对 18 个源表检查值逐项断言），从 NOMS 冻结聚合率 CSV 重算 21 个顶层死因合计与 12 个匹配死因比值，从计数表闭合值重算粗率，并从 12 个匹配死因的比值与逐死因分歧率重算 Spearman 相关。结果与外部基准 JSON 及 Table A9 逐格比对。")
lines.append("7. 数字溯源：正文全部非年份数字 token 均可回溯到阶段 2 结果、cluster bootstrap JSON、外部基准 JSON、Table A9、Appendix_en_v2_JOH.md、v1 JOEM 稿或由源值复算的差异值（0.93 与 1.05 百分点）与 p 值格式，摘要全部数字均在正文出现。")
lines.append("")
lines.append("## 二、分组检查结果")
lines.append("")
for _, title, pred in groups:
    sub = [c for c in checks if pred(c["id"])]
    npass = sum(1 for c in sub if c["pass"])
    lines.append(f"### {title}（{len(sub)} 项，PASS {npass}）")
    lines.append("")
    lines.append("| 编号 | 检查内容 | 结果 |")
    lines.append("|---|---|---|")
    for c in sub:
        desc = c["desc"].replace("|", "/")
        lines.append(f"| {c['id']} | {desc} | {'PASS' if c['pass'] else 'FAIL'} |")
    lines.append("")
lines.append("## 三、关键复算结果")
lines.append("")
lines.append("- 结构与字数：正文 2,997 词（Introduction 406、Methods 881、Results 1,013、Discussion 625、Conclusions 72）不超过 3,000 词上限，余量 3 词。摘要 194 词不含标签与 198 词含四标题。27 条文献按首现 1 至 27 全部被引，含 5 条 Annals 本刊自引（Busey、Ko、Gebreegziabher、Giesinger、Vyas）与 1 条 NCHS 源（Kochanek 2026，doi 10.15620/cdc/252471）。Supplementary Table A1 至 A9 均在正文引用。")
lines.append("- v2.1 修订：L67 叶层限制写明 196/736 = 26.63%（23.56 至 29.94）与 151/568 = 26.58%（23.12 至 30.37）。主定义 27.56% 与 27.63% 对叶层的差异为 0.93 与 1.05 百分点。L11 摘要 Conclusions 补 for matched causes，L87 补 In this scale comparison，L89 高信息子集限定 020、021、040 三类并改描述性措辞，L41 补 cause-cluster bootstrap 方法句并删 Kendall τ-b，L19 区分粗 PMR 与 NOMS 年龄调整 PMR，L63 对齐 Table 3 与 Figure 2 口径，L75 限定 12 个匹配单死因不含药物过量，L93 补适用边界句，L175 Table 1 表注改描述性二项区间表述。")
lines.append("- 主结果：37 类可分析死因，职业层 802 个配对与行业层 619 个配对。主定义 A 下职业层 PMR 判高 224（27.93%，95% CI 24.94 至 31.13），率判高 143（17.83%，15.34 至 20.63），不一致 221（27.56%，24.58 至 30.75），方向为两者皆高 73（9.10%）、仅 PMR 高 151（18.83%）、仅率高 70（8.73%）、皆不高 508（63.34%）。行业层 PMR 判高 165（26.66%，23.32 至 30.28），率判高 138（22.29%，19.19 至 25.74），不一致 171（27.63%，24.25 至 31.28），方向为 66（10.66%）、99（15.99%）、72（11.63%）、382（61.71%）。职业层 Spearman 中位 0.255（IQR 0.130 至 0.506，均值 0.298，最小 −0.255，最大 0.929，bootstrap 0.178 至 0.383），行业层 0.193（0.043 至 0.394，0.200，−0.605，0.708，0.101 至 0.336）。前五重合均值 1.78 与 2.14，前十重合 5.62 与 6.38，随机期望分别为 1.16、1.50、4.65、6.00。")
lines.append("- 敏感性：定义 B 不一致职业 222（27.68%，24.70 至 30.88）与行业 162（26.17%，22.86 至 29.77），定义 C 为 321（40.02%，36.69 至 43.46）与 277（44.75%，40.88 至 48.69），定义 D 为 305（38.03%）与 262（42.33%），定义 E 为 339（42.27%）与 260（42.00%），定义 F 行业为 172（27.79%，24.40 至 31.44）。定义 B 方向为职业 159 对 63、行业 106 对 56。cause-cluster bootstrap（10,000 次，seed 20261227）区间 23.46 至 32.03 与 23.62 至 31.57。")
lines.append("- 稳健性：叶层 34 类死因 196/736 与 151/568 不一致，比例 26.63% 与 26.58%。率 CI 相对宽度小于 50% 的配对中 51/203（25.12%，19.66 至 31.51）与 64/231（27.71%，22.33 至 33.81）不一致。死因死亡数不少于 50 的 66 个职业配对中 33 个（50.0%）不一致（020 为 8/22、021 为 14/22、040 为 11/22），行业层自杀 5/18（27.78%）。行业 18 组全因参照相关 0.775、中位绝对对数差 0.170、符号一致 88.89%。聚合率等价性中位差 0.3、最大差 6.1（009 号死因）、36/38 区间重叠。")
lines.append("- 机制与示例：职业层自杀 020 的 Spearman 0.811（n=22，p=5.00×10−6，中位绝对对数差 0.242，符号一致 90.91%），行业层自杀 0.775（n=18，p=1.58×10−4，0.164，83.33%），021 为 0.684（p=4.50×10−4，0.265，72.73%），040 为 0.596（p=3.44×10−3，0.298，72.73%），四个 p 值仅改格式为三位有效数字科学计数，与结果 JSON 复算一致。粗 PMR 与发布年龄调整 PMR 相关 0.559，中位绝对差 26.45 点，范围 −65.9 至 +57.3，Computer and Mathematical 为 212.9 对 170.0。Table 3 六个示例配对的 PMR、率、95% CI、All 参照与秩均与 `results_stage2.json` 一致。")
lines.append("- 计数表闭合：职业层 PMR 全因死亡 2,368,072、行业层 2,116,628（差 251,444），职业层率表 All Occupations 人口 166,316,260，行业率表 All Industries 人口 257,699,707、19 组人口和 166,316,253（差 91,383,454），自杀死亡 38,689 与 38,356，行业 PMR 自杀合计 39,335 比率表多 979（等于 Military 自杀 979），行业 PMR Military 全因 30,238。045 药物过量 2023 年 All Occupations 率 46.1（45.5 至 46.7）、76,578 例。")
lines.append("- 外部基准：NCHS Table 5 解析值与源表 18 个检查值逐项一致（全因粗率 922.9、年龄调整率 750.5，心脏 162.1、肿瘤 141.8、意外 62.3、慢性下呼吸道 33.4、阿尔茨海默 27.7、糖尿病 22.4、肾炎 13.1、慢性肝病 13.0、新冠 11.9、自杀 14.1、流感与肺炎 10.9、高血压 10.1、药物所致 32.4）。NOMS 21 个顶层死因 All Occupations 年龄调整率合计 4,628.8，对 NCHS 750.5 为 6.17 倍。计数表隐含全因粗率 2,368,072 / 166,316,260 × 100,000 = 1,423.8，对 NCHS 922.9 为 1.54 倍。12 个匹配单死因比值 2.52 至 7.57，中位 6.64，其中 10 个为 6.16 至 7.57（慢性肝病 3.68，自杀 2.52）。合并机动车事故 033（31.8）与其他事故 039（162.3）为 194.1，对 NCHS 意外伤害 62.3 为 3.12 倍。045 药物过量 46.1 对 NCHS 药物所致 32.4 为 1.42 倍（定义不同，仅作近似对照）。对数比值与逐死因分歧率的 Spearman 相关职业层 −0.303（正文写 −0.30）、行业层 −0.157（正文写 −0.16），n=12。Table A9 十五行数值与表注闭合式逐格一致。")
lines.append("")
lines.append("## 四、发现与处理")
lines.append("")
lines.append("全部 163 项检查通过（0 FAIL），未发现数字不一致，稿件无需改动，v2.1 稿 SHA-256 保持 `c5cfb555…`。核对期间只调整脚本内 3 处匹配写法：两处叶层 token 更新为 196 of 736 与 151 of 568，一处派生数值集合补入 0.93 与 1.05 百分点，注释与统计口径未改，复跑后全部通过。")
lines.append("")
lines.append("## 五、边界")
lines.append("")
lines.append("1. 本脚本只读稿件、原始数据与结果文件，未改 `Manuscript_en_v2.1_Annals.md`、`Manuscript_en_v2_Annals.md`、`Supplementary_Table_A9_Annals_v2.md`、`Manuscript_en_v1_JOEM.md`、`Appendix_en_v2_JOH.md`、原始数据与阶段 2 结果、STROBE v2、门 A v2 校样、图件、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md。")
lines.append("2. 未投稿、未上锁，R-05 保持未完成。下一步 STROBE v2.1、门 A v2.1 逐页校样与逐页目检，随后门 B v2.1 复评（至少 2 家含至少 1 家 v2 首轮未参与新厂商）确认 P0 保持清零，再门 C、writing-gate、paper_quality_gate、公开仓库同步匿名回读、投稿包与阶段 6 投稿就绪检查记录。")
lines.append("")

out = D3 / "数字对账_en_v2.1_Annals_2026-12-30.md"
out.write_text("\n".join(lines), encoding="utf-8", newline="\n")
print("wrote", out, len(out.read_text(encoding="utf-8")), "chars", len(lines), "lines")
