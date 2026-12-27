# JOEM 官方 About the Journal 与 Information for Authors 直读核验

> 日期：2026-12-27 ｜ 对象：阶段3-B-职业死亡测量审计（B-22 移交稿，美国 NOMS 2023 职业死亡 PMR 与年龄调整死亡率分歧测量审计，JOH v2 冻结稿）｜ 状态：官方 scope 文本与作者须知原文已取得并存档，scope 五维逐条对照完成，未改稿、未投稿

## 一、获取路径与官方原文存档

- 直接访问 journals.lww.com/joem 的 About the Journal、Instructions for Authors 与首页，本地 HTTP 请求与有界面 Chrome 会话均返回 HTTP 403 Cloudflare 安全验证页（页面标题“请稍候…”，Ray ID a707460a59e8982c 等，2026-12-27 17:21 至 17:23）。
- 改经 Ovid 期刊门户 `https://www.ovid.com/jnls/joem`（有界面 Chrome 会话，profile default，17:24 至 17:28），从 About Journal 菜单进入官方 About the Journal 页面 `https://www.ovid.com/jnls/joem/pages/about-the-journal`，从 For Authors 菜单取得官方作者须知 PDF 直链 `https://edmgr.ovid.com/joem/accounts/ifauth.pdf`（题名 Information for Authors，Effective Dec 2026，23 页，1,151,733 字节）。
- 官方 Ovid 期刊首页（2026-12-27 读取）显示：Current Issue: December 2026，Volume 68，Issue 12，Editor-in-Chief: Paul W. Brandt-Rauf, MD, ScD, DrPH，Print ISSN 1076-2752，Online ISSN 1536-5948，Frequency: 12 issues / year，Ranking: PUBLIC, ENVIRONMENTAL & OCCUPATIONAL HEALTH: 341/443，Impact Factor: 1.4。
- 官方原文与文本抽取结果存档到 `阶段3-B-职业死亡测量审计/官方快照_JOEM/`，抓取清单 `JOEM官方原文抓取清单_20261227.json` 记录来源 URL、字节数与 SHA-256（表 1）。

**表 1. JOEM 官方原文存档**

| 文件 | 字节 | SHA-256 | 来源 |
|---|---:|---|---|
| JOEM_About_the_Journal_20261227.txt | 4,242 | c364d9d503e111720cc07346065b07eabe09296e13d0b59099831538f3139ba2 | https://www.ovid.com/jnls/joem/pages/about-the-journal |
| JOEM_Information_for_Authors_Effective_Dec2026.pdf | 1,151,733 | b24aea24a5274ddb6c4fbe344fa7b73c97cc5cfb9712b374cd84d87e8a873bbb | https://edmgr.ovid.com/joem/accounts/ifauth.pdf |
| JOEM_Information_for_Authors_Effective_Dec2026.txt | 91,553 | ee1b356dfed10df73c6ae4cd32b0ae86307e6a052dc472e2aadfcd29e66704b4 | 由官方 PDF 经 pypdf 抽取 |

## 二、About the Journal 原文与收录信息

以下四段为 Ovid 官方 About the Journal 页面（2026-12-27 读取）原文：

> Journal of Occupational and Environmental Medicine is an indispensable guide to good health in the workplace for physicians, nurses, advanced practice providers, and researchers. In-depth, clinically oriented research articles and technical reports keep occupational and environmental medicine specialists up-to-date on new medical developments in the prevention, diagnosis, and rehabilitation of environmentally induced conditions and work-related injuries and illnesses.

> The Journal of Occupational and Environmental Medicine is an excellent source for new ideas, concepts, techniques, and procedures that can be readily applied in the industrial or commercial employment setting.

> Official Journal of the American College of Occupational and Environmental Medicine.

> Indexing: Journal of Occupational and Environmental Medicine is indexed in MEDLINE/PUBMED, SCOPUS, Biological Abstracts, BIOSIS Previews, Current Contents Clinical Medicine, Essential Science Indicators, Science Citation Index Expanded, and EBSCO A-Z.

- 页面另列编辑部邮箱 joem@kwglobal.com 与出版方 Lippincott Williams & Wilkins（Wolters Kluwer）。Information for Authors 开篇写明与该刊与 American College of Occupational and Environmental Medicine (ACOEM) 的办刊关系，并写“There are no fees associated with submission to JOEM unless the Open Access (OA) option is selected during submission in Editorial Manager”，以及“JOEM offers a fast turnaround for authors with the average time for initial decisions in under 3 weeks!”。
- 收录库：出版社官方 Indexing 列表含 Science Citation Index Expanded（SCIE）、MEDLINE/PUBMED、SCOPUS、Current Contents Clinical Medicine 等（Ovid About the Journal 页，2026-12-27 直读）。分区与影响因子：Ovid 期刊首页显示 Ranking 341/443（Public, Environmental & Occupational Health）与 Impact Factor 1.4（2026-12-27 读取）。此前二手记录为 JCR Q4、343/445、2025 JIF 1.40 与中科院医学 4 区，JCR 年度与中科院分区仍以 Clarivate 与官方分区表复核为准（待核），非 Top 待核。

## 三、Information for Authors（Effective Dec 2026）关键硬项

表 2 摘录与 B-22 改稿直接相关的 Original Article 要求，全部出自上述官方 PDF（页码按 PDF 页序号）：

**表 2. JOEM Original Article 官方要求摘录**

| 项目 | 官方原文要求 | PDF 位置 |
|---|---|---|
| 文章类型 | Original Article：Word Count 一栏为 No Limit，Structured Abstract 135 Words 上限，Learning Outcomes 为 Yes，Structured Headings，Keywords 为 Yes，Clinical Significance 为 Yes，Figures and Tables 为 Yes，SDC 为 Yes，OA 可选 | 第 4 页表 JOEM Article Types and Required Parameters |
| 摘要 | “A Structured Abstract of no more than 135 words must appear at the beginning of the manuscript”，四标题为 Objective、Methods、Results、Conclusions，投稿系统 metadata 中的摘要须与正文摘要完全一致 | 第 8 页 |
| 关键词 | “provide 5 to 7 keywords that match those keywords entered in the metadata during submission” | 第 8 页 |
| Learning Outcomes | 正文 Introduction 之前列 2 至 3 条单句、bullet 形式的 SMART Learning Outcomes | 第 8 页 |
| Clinical Significance | “Authors must submit a statement of 50 words or less describing the significance to clinical practice of the information being presented in a separate file at the time of submission” | 第 8 页 |
| Clinical Relevance | 投稿组件清单第 4 项 Clinical Relevance 为单独一个文件，另标 Clinical Relevance 为 Mandatory, Separate Upload | 第 5 页与第 7 页 |
| 投稿组件 | Cover letter 一文件，Title Page 一文件，Full manuscript 一文件（含 Structured Abstract、Keywords、Bulleted Learning Outcomes、页码、Introduction、Methods、Results、Discussion/Conclusion、Limitations、Figure Legends），Clinical Relevance 一文件，Tables、Figures、SDC 按需分文件 | 第 5 页 |
| Title Page | 单独文件，是唯一可写作者信息的页面，不在审稿人可见文件中。须含完整题名、作者姓名（姓, 名）、最高学位与 ORCID、单位、通讯作者工作地址与工作邮箱（不写个人电话与住址）、基金、利益冲突、作者具体贡献（建议 CRediT）、哪位作者逐条核对全部参考文献真实性、EQUATOR 指南说明、AI 使用详细声明（未用 AI 须明确说明）、伦理披露与不超过 50 字符的 Running Head | 第 5 至 7 页 |
| 盲法 | 初始投稿的正文与 Methods 中的伦理、机构等信息须完全盲化，Title Page 单独上传且审稿人不可见 | 第 5 至 7 页 |
| 参考文献 | 连续编号并按正文首次引用顺序排列，任何满足该要求的样式均可，列出前六位作者，科学文献须带 DOI 超链接，参考文献另页双倍行距 | 第 8 至 9 页 |
| 表格 | 不超过 7 个，每表单独一个文件在 Tables 栏上传，须用文字处理软件的表格功能制作，不得把表格嵌入正文或贴为图片，正文要有 call-out，超出可放 SDC | 第 9 页 |
| 图件 | 正文图不超过 7 张，单独上传，格式为 TIFF、EPS、MS Office 或高分辨率 PDF，不得嵌在正文，正文要有 call-out，Figure Legends 紧随 References | 第 7 页与第 10 页 |
| 彩图费用 | 在线彩图免费，印刷彩图首张 750 美元、每增一张 150 美元，作者可声明印刷转黑白以避免费用 | 第 10 页 |
| 报告规范 | 观察性研究须遵循 STROBE，并在 Title Page 的 Acknowledgements 写明，同时把清单作为 SDC 的 PDF 上传，正文通常在 Methods 处有 call-out | 第 7 页 |
| 数据与 AI | 数据可用性与 AI 使用声明写入 Title Page 的 Acknowledgements，AI 不能列为作者 | 第 5 至 7 页，第 19 至 20 页 |
| 投稿系统 | Editorial Manager（https://www.editorialmanager.com/joem/default2.asp），全体作者须填写在线 COI/CTF，全部作者需 ORCID | 第 1 与第 5 页 |
| 费用与 OA | 投稿不收费，仅当在 Editorial Manager 选择 OA 选项时才产生费用，OA 费用可在返修阶段上传后于 EM 的 View Publication Charges 查看。订阅路线无强制 APC | 第 1 页与第 21 页 |
| 审稿周期 | 官方称平均首次决定时间在 3 周以内 | 第 1 页 |
| Visual Abstract | 修订阶段才要求，按 JOEM 模板单独上传 | 第 4 页与第 7 页 |

## 四、scope 五维逐条对照（稿件为 Manuscript_en_v2_JOH.md，未改）

**表 3. B-22 与 JOEM 官方 scope 条文对照**

| 维度 | JOEM 官方原文条文 | B-22 稿件对应位置与内容 | 判定 |
|---|---|---|---|
| 研究问题 | “In-depth, clinically oriented research articles and technical reports keep occupational and environmental medicine specialists up-to-date on new medical developments in the prevention, diagnosis, and rehabilitation of environmentally induced conditions and work-related injuries and illnesses.” 与 “new ideas, concepts, techniques, and procedures that can be readily applied in the industrial or commercial employment setting.” | Introduction 第二段与末段提出 NOMS 同时公布 PMR 与年龄调整死亡率，问 2023 年 37 个可分析死因在 22 个职业组与 18 个行业组上的高分类分歧、排序相关与口径稳健性。属于职业死亡监测指标的技术与方法学问题 | 对应「techniques and procedures」与「work-related injuries and illnesses」条文 |
| 数据与人群 | “work-related injuries and illnesses” 与办刊对象 “physicians, nurses, advanced practice providers, and researchers”，期刊定位 “good health in the workplace” | Methods 的 Study design, setting and ethics 与 Cause categories, group pairing and exclusions：NIOSH Worker Health Charts 2023 年 NOMS 公开聚合表，全美 50 州与哥伦比亚特区 18 至 90 岁死者，按民用职业组与配对行业组 | 对应工作相关死亡监测人群与职业、行业分组 |
| 方法 | “research articles and technical reports” | Methods：横断面测量审计，290 份 NOMS 缓存响应，定义 A 至 F 六种分类规则，Wilson 95% 置信区间，Spearman 与 Kendall 相关，10,000 次自助重抽样，独立重算脚本，遵循 STROBE | 对应研究论文与技术报告 |
| 结论与意义 | “keep occupational and environmental medicine specialists up-to-date” 与 “readily applied in the industrial or commercial employment setting” | Conclusions 与 Discussion：报告应同时给出两种指标与 95% 置信区间，不用 PMR 排名替代风险排名，数据管理方应披露缺失表与标签不一致。直接服务职业健康监测人员的报告实践 | 对应职业健康监测实践应用 |
| 研究类型与栏目 | Original Article：无字数上限，结构化摘要 135 词，Learning Outcomes，Clinical Significance，图与表各不超过 7 | 原创研究稿，JOH v2 为 Original Article，正文 3,963 词，摘要 250 词，6 关键词，27 条文献，3 图 3 表 | 类型可投 Original Article，格式须按 JOEM 转换 |

- 边界说明：JOEM 的 About the Journal 未给出分条 Aims & Scope，仅有上述定位段落。本稿不是临床研究，也没有诊疗干预内容，对口依据集中在「research articles and technical reports」「work-related injuries and illnesses」「techniques and procedures」三条，并辅以该刊近 5 年 5 篇同题实证（Rayhall 2021 用 NOMS 与 PMR，Shi 2026 比例死亡研究，Rosenman 2025 州级职业死亡监测，Bovio 2021 职业人群肺癌死亡，Heberger 2024 工伤赔偿与 MSHA 数据对照，DOI 与 retraction clear 已在 `B22改投选刊核验_JOEM_20261227.md` 核实）。结论：scope 对照有原文条目逐项对应，未靠换关键词或泛泛引申，可按 JOEM 推进改稿，该刊列为 B-22 可投候选。

## 五、JOH v2 到 JOEM 的转换差距清单

**表 4. 改稿与投稿包差距**

| 项目 | JOEM 官方要求 | JOH v2 现状 | 转换动作 |
|---|---|---|---|
| Title Page | 单独文件，含题名、作者姓名字段、最高学位、ORCID、单位、通讯工作地址与工作邮箱、基金、COI、作者贡献、参考文献核对声明、EQUATOR 与 AI 声明、伦理披露、Running Head 不超过 50 字符 | 作者块写在主稿页首，无最高学位、工作电话、Running Head、参考文献核对声明与 EQUATOR 记录 | 新建 Title Page 文件，最高学位与工作电话字段按作者确认后填写，Running Head 不超过 50 字符 |
| 正文盲化 | 初始投稿正文与方法伦理信息须完全盲化 | 主稿页首含作者姓名、单位与邮箱 | 删除主稿页首作者块，作者信息只留 Title Page |
| 摘要 | 结构化，不超过 135 词，四标题 Objective、Methods、Results、Conclusions | 250 词，四标题 Objectives、Methods、Results、Conclusions | 压至 135 词以内并与投稿系统 metadata 完全一致 |
| 关键词 | 5 至 7 个，与 metadata 一致 | 6 个（occupational mortality、proportionate mortality ratio、age-adjusted mortality rate、surveillance、data quality、United States） | 保留 6 个并在系统逐字核对 |
| Learning Outcomes | Introduction 前 2 至 3 条单句 SMART bullet | 现为 JOH 三段式 Key points（133 词） | 改写为 2 至 3 条 Learning Outcomes，删除 Key points |
| Clinical Significance | 不超过 50 词，单独文件 | 无 | 新建单独文件，逐词计数不超过 50 词 |
| Tables | 不超过 7 个，每表单独文件，Word 表格功能制作，不嵌正文，正文 call-out | 3 张表嵌在主稿 md 中 | 拆成 Table 1 至 Table 3 三个单独 docx，主稿保留表号与 call-out |
| Figures | 不超过 7 张，单独文件，TIFF、EPS、MS Office 或 PDF，正文 call-out 与 Figure legends | figures/ 下 Figure1 至 Figure3 已有 600 dpi PNG 与 TIFF | 使用 TIFF 分文件上传，主稿保留 Figure legends 与 call-out |
| 彩图费用 | 在线彩图免费，印刷彩图首张 750 美元，每增一张 150 美元，可声明印刷转黑白 | 3 张彩色图，未声明 | 在投稿信与系统声明仅在线彩图、印刷转黑白，避免 1,050 美元印刷彩图费 |
| 参考文献 | 连续编号、前六位作者、DOI 超链接，样式满足要求即可 | 27 条连续编号文献，含 5 条 JOH 自引 | 按 JOEM 示例核对作者数与 DOI 链接，替换或增补并实质引用至少 3 条 JOEM 本刊自引（5 条已验证候选见选刊核验记录） |
| STROBE | 清单作为 SDC 的 PDF 上传，正文 Methods 有 call-out，Title Page 记录 EQUATOR | STROBE_checklist_en_v2_JOH.md | 制作 JOEM 版 STROBE 清单并转 PDF SDC，主稿 Methods 增加 call-out |
| SDC 附录 | SDC 为 PDF，不限数量，录用后不校样 | Appendix_en_v2_JOH.md，含 Tables A1 至 A8 | 转 PDF SDC 上传，正文保留 call-out |
| 页码与结构 | 页码必备，行号可选，章节为 Introduction、Methods、Results、Discussion/Conclusion、Limitations | JOH v2 主稿分节含 Conflict of interest 等声明，需按 JOEM 组件重排 | 重建 JOEM 版 Word 投稿件，加页码，声明移入 Title Page，主稿按 JOEM 组件顺序排版 |
| 费用与 OA | 投稿不收费，订阅路线无强制 APC，OA 仅在选择时产生费用并在修订阶段查看 | JOH 原为 APC 1,250 美元路线 | 投稿信写明订阅路线、不选 OA，无需作者支付确认，若选 OA 另核 APC 并请作者确认 |
| Cover Letter | 单独文件，写明投该刊的主要理由、稿件与数据未发表、无他刊在投，可推荐审稿人 | Cover_Letter_JOH.md | 新建 JOEM 版 Cover Letter，写明 scope 对应、零投稿费路径、未一稿多投与彩图印刷转黑白声明 |

## 六、在投锁、投稿台账与候选冲突复核

- 2026-12-27 17:29 读取 `_ops/submission-locks.json`：updated 2026-12-27T17:10:16，共 66 条（locked 59、released 7），Journal of Occupational and Environmental Medicine 与 JOEM 均 0 命中，JOMT 亦 0 命中。
- `投稿台账.md` 共 1,233 行，JOEM 提及 2 行：第 595 行为他稿 JOEM-26-12868 于 2026-12-01 内审退稿的历史记录，第 683 行为同稿转投说明，均与本稿无关，本稿在投 0 条。
- B 车道 B-30 阶段3-B-血铅监测测量审计（目标刊 JOMT）仍在 B 车道阶段 3 进行，未移交 A 车道，与 JOEM 无同刊冲突。

## 七、结论与下一步

- 官方 About the Journal 与 Information for Authors（Effective Dec 2026）原文已取得并存档，scope 五维逐条有对应，JOEM 对 B-22 具备可投资格，无投稿费与强制 APC（订阅路线），官方称平均首次决定在 3 周内，Original Article 无字数上限。
- 下一步先在 JOEM 之外补备选与保底并重列三档，再按表 4 制作 JOEM 版转换稿与投稿包（Title Page、盲化主稿、135 词摘要、2 至 3 条 Learning Outcomes、5 至 7 关键词、50 词以内 Clinical Significance、表格与图件分文件、JOEM 本刊自引至少 3 条、JOEM 版 STROBE 与 Cover Letter），重过门 A、门 B、门 C、数字对账与 paper_quality_gate，复核最新在投锁与投稿台账后经 Editorial Manager 提交。
- 本次工作未改 Manuscript_en_v2_JOH.md、Appendix_en_v2_JOH.md、STROBE_checklist_en_v2_JOH.md、Cover_Letter_JOH.md、figures、Gate A 校样、门禁记录、公开仓库、投稿台账与在投锁，未投稿，未上锁，未推飞书，无新硬阻塞。
- 浏览器探测脚本与截图存档 `论文流水线/_src/round020_noms/a_lane_intake_20261227/joem_scope_probe/`（probe_joem.py、wait_joem.py、joem_menu_links.py、joem_about_page.py、build_joem_evidence.py 与截图），存档清单 `官方快照_JOEM/JOEM官方原文抓取清单_20261227.json`。
