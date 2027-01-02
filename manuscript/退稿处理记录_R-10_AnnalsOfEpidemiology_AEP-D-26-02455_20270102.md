# Annals of Epidemiology 退稿处理记录（退稿处理车道 R-10）

- 处理轮次：2027-01-02 08:37（北京时间，第①步根因复盘与能力更新，本轮不涉阶段4/5/6，未改稿）
- 稿件：阶段3-B-职业死亡测量审计《Divergence between proportionate mortality ratios and age-adjusted rates in US occupational mortality surveillance, 2023: a cross-sectional measurement audit of the National Occupational Mortality Surveillance system》（英文稿 v2.2，单一作者兼通讯 Chengxuan Wang，通讯邮箱 16263597@cumt.edu.cn）
- 原投稿：Annals of Epidemiology（Elsevier，SCIE，JCR Q1 PEOH 93/443 二手来源，中科院 2025 医学 3 区，非 Top，订阅 0 APC），稿号 AEP-D-26-02455，2026-12-31 07:15（北京时间）经 Editorial Manager 提交，2027-01-02 07:49 收到退稿决定信

## 一、退稿邮件核验

- 邮件：发件人 Annals of Epidemiology <em@editorialmanager.com>，时间 Fri, 01 Jan 2027 23:49:31 +0000（北京时间 2027-01-02 07:49），主题「Decision on submission to Annals of Epidemiology」，学校邮箱 INBOX UID 268。
- 原文存档：`_src/round020_noms/annals_reject_20270102/AEP-D-26-02455_reject_email_学校邮箱_INBOX_268.txt`（1,307 字节，SHA-256 7b4dabf944f43ca2…）。
- 决定原话：Your manuscript has been reviewed by two members of the editorial board of Annals of Epidemiology. I am sorry to inform you that its priority rating was not sufficiently high to warrant our accepting it for publication. We receive more manuscripts than we can publish and, as a result, we are forced to make priority decisions.（中略）even informative papers have to be rejected on occasion.（中略）Thus we have no reviewers' comments to forward to you.（Jennifer Evans, PhD, Managing Editor）
- 判定：两位编委编辑初筛退稿，未送外审，无审稿意见。同批学校邮箱 UID 267 为 Elsevier Transfer 推荐信，按转投提醒件不单独处置。

## 二、解锁与台账核对

- 在投锁：`_ops/submission-locks.json` 中 AEP-D-26-02455 对应锁 state=released，locked_at 2026-12-31T07:14:11，released_at 2027-01-02T08:34:35，release_reason 记为「退稿（Annals of Epidemiology AEP-D-26-02455，2027-01-02 07:49 编辑初筛退稿，无审稿意见）」，锁文件 updated 2027-01-02T08:34:35。
- 投稿台账：`投稿台账.md` 已记 AEP-D-26-02455 投稿与 2027-01-02 08:34 退稿行（第 1780 行）。
- 一稿一刊：锁已释放，可进入改投选刊。说明：2027-01-02 07:51 `mail_auto_process` 曾把该决定信误判为投稿成功，因主题 Decision on submission 与正文 Thank you for submitting 同时出现，上一轮已修复 `check_mail.refine_category` 退稿正则（补 not sufficiently high to warrant、warrant our accepting、priority rating was not sufficiently high、priority decisions 四句）并补录本项。

## 三、根因对照《退稿返修意见库》

- 根因 G（编辑初筛直接拒，未送外审，优先级与版面有限）兼 C（读者群契合度不足）。
- 同稿 4 天内第二次编辑初筛退稿：前次 JOEM-26-12945（2026-12-29 22:34，原话 not likely to be a high priority for the majority of JOEM readers 与 exceedingly large volume of submissions and limited publication space），本次 AEP-D-26-02455（priority rating was not sufficiently high，space limitations）。两刊均无外审意见。
- 与 R-05 复盘对照：R-05 当时已按根因 G+C 落地「选刊补读者群优先级一问，测量审计类稿优先投流行病学与公共卫生方法读者刊」，并按此改投 Annals of Epidemiology，同时 v2 新增 NCHS 2023 全国年龄调整死亡率外部基准、正文压缩至 2,926 词。本次退稿说明补外部基准与换到流行病学综合刊仍不足以通过编辑初筛，优先评级的判断依据是稿件对读者的增量价值与版面竞争。
- 触发换刊冻结：按 `质量标准.md` 第六节第 5 条（2027-01-01 R-08 教训）与意见库第三节第 16 条，同一稿件连续 2 次编辑初筛退稿不得直接换刊照投，须先完成实质内容升级，再重新定刊与重过全部门禁。

## 四、本次教训 → 能力更新

1. 换刊冻结适用于跨刊连续初筛退稿：同一稿件在任意两家期刊连续两次编辑初筛退稿（含新颖性、意义、读者优先级、版面限制类措辞）即触发，不得以「已换过一次刊，也补过外部基准」为由绕过实质升级。已写入 `质量标准.md` 第六节第 5 条与意见库第三节第 17 条。
2. 编辑初筛视角五问写进换刊冻结稿件的新刊选刊与投稿前检查记录：① 一句话贡献是否超越描述性测量审计，② 是否给出决策量或可操作含义（如监测口径修正、覆盖缺口量级、报告优先级），③ 主表是否已有最笨合理基准对照，④ 是否有独立外部验证或外部对照，⑤ 目标刊读者群与近 2–3 年是否实际发表同类测量审计或监测统计研究。五问任一答不出，不进入投稿包阶段。
3. 选刊核对新增回避与同题发表记录：本稿回避 Annals of Epidemiology 与 JOEM，并把「目标刊近 2–3 年是否实际发表同类测量审计或监测统计文章」由选刊加分项升为硬核对项，与 R-05 读者群优先级一问合并执行。
4. 分类器缺口已修补：`check_mail.refine_category` 已补题述四句退稿措辞，并确认主题含 Decision on submission 且正文无录用措辞时不再误判投稿成功。同类 priority rating 措辞见于 Elsevier 系 Editorial Manager 编辑决定信，后续由 `mail_auto_process` 兜底退稿处置。

## 五、下一步（第②步三问重新定刊）

- 按三问比较表（录用率、审稿速度、门槛，含 APC 栏，优先无 APC）从 `期刊候选池.md` 极低门槛 SCI(E) 冲刺池与已登记期刊重新定刊，排除在投锁定刊、回避 Annals of Epidemiology 与 JOEM，完成 Aims & Scope 原文逐条对照、要求文档核对、在投锁与台账复核、本刊自引 ≥3 条核实。
- 第③步按新刊标准在 v2.2 基础上做实质内容升级（创新性 ≥36/40、总分 ≥90、≥3 项稳健性含外部对照、主表最笨合理基准对照、门 B ≥3 家不同厂商复评 P0 清零、STROBE ≥95%、数字对账 0 失败、门 A 逐页、门 C 与 paper_quality_gate、writing-gate PASS、公开仓库一致）。
- 本轮未改 Manuscript_en_v2.2_Annals.md、投稿包、原始数据、公开仓库、投稿锁与台账、A 车道与 PROGRESS.md，未投稿未上锁，R-10 保持未完成。
