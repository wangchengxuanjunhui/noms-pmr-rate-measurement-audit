# -*- coding: utf-8 -*-
import json, os, shutil, hashlib, datetime, io, sys
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
root = r"C:\Users\ThinkBook\Desktop\MyAIWork"
doc_rel = r"论文流水线\阶段3-B-职业死亡测量审计\目标刊推荐_改投_R-10_池外候选筛查第二组_20270102.md"
doc = os.path.join(root, doc_rel)
src = os.path.join(root, "_src", "round020_noms", "retreat_r10", os.path.basename(doc_rel))
os.makedirs(os.path.dirname(src), exist_ok=True)
shutil.copyfile(doc, src)
data = open(doc, "rb").read()
print("doc bytes", len(data), "sha256", hashlib.sha256(data).hexdigest()[:16], "copy equal", open(src, "rb").read() == data)

# 1) registry append
reg = os.path.join(root, "期刊登记表.md")
add = """

## 2027-01-02 候选登记与复核（R-10 池外候选第二组筛查）

> 用途：退稿处理车道 R-10 第②步第二段第二组池外候选筛查。定刊记录见 `论文流水线/阶段3-B-职业死亡测量审计/目标刊推荐_改投_R-10_池外候选筛查第二组_20270102.md`。来源为 2027-01-02 官方页直读与第三方二手，二手项已标待核，10 刊在投锁均 0。

| 刊名 | 出版方 | 收录库 | JCR 分区 | 中科院分区 | 是否 Top | 最新 IF（年度） | APC | 审稿周期 | 核验日期 | 状态 |
|---|---|---|---|---|---|---|---|---|---|---|
| Health Science Reports | Wiley（eISSN 2398-8835） | ESCI（LetPub 日本与 Scilit 2027-01-02，个别二手写 SCIE 属冲突，按 ESCI 从严） | —（ESCI 不计 JCR Q） | 待核（x-mol 医学 4 区二手） | 否 | 2.9（2025，Wiley 主页 2027-01-02 与 x-mol） | USD 3,890（Wiley 官网 APC 页摘要 2027-01-02） | 首决 80 天，接受率 50%（Wiley 主页 2027-01-02） | 2027-01-02 | 排除（ESCI 非 SCIE，在投锁 0） |
| BMJ Public Health | BMJ（eISSN 2753-4294） | 未列 SCIE，Indexed by 只列 DOAJ、Google Scholar、PubMed Central（官方 About 2027-01-02） | 待核 | 待核 | 否 | 1.7（2025，官方） | 待核（OA） | 无外审首决 14 天，外审后 147 天，接受率 29%（官方） | 2027-01-02 | 排除（未列 SCIE，在投锁 0） |
| Environmental Health Insights | SAGE（eISSN 1178-6302） | ESCI 与 PMC 与 Scopus 与 DOAJ（SAGE 官方 2027-01-02） | — | 待核 | 否 | 待核 | USD 3,200（官方） | 首决 9 天，审稿 52 天，接受率 27.0%（官方） | 2027-01-02 | 排除（ESCI 非 SCIE，在投锁 0） |
| SAGE Open Medicine | SAGE（eISSN 2050-3121） | ESCI 与 PMC（SAGE 官方 2027-01-02） | — | 待核 | 否 | 待核 | 待核（OA） | 首决 5 天，审稿 49 天，接受率 12.4%（官方） | 2027-01-02 | 排除（ESCI 非 SCIE，在投锁 0） |
| Preventive Medicine Reports | Elsevier（eISSN 2211-3355） | 官方 Insights 未列 SCIE（只列 Scopus、DOAJ、PMC、SJR、SNIP），LetPub 2027-01-02 列 SCIE Q2 149/443 待 Clarivate 复核 | Q2（2025，二手 LetPub） | 待核（x-mol 医学 3 区二手） | 否 | 2.8（2025，官方 Insights 2027-01-02） | USD 3,020（官方） | 首决 3 天，外审后 53 天，至录用 109 天，接受率 11%（官方） | 2027-01-02 | 已核部分（scope 要求近五年健康数据，不列首选，在投锁 0） |
| Clinical Epidemiology and Global Health | Elsevier（eISSN 2213-3984） | 未列 SCIE，官方 Insights 只列 Scopus、DOAJ、SJR、SNIP | 待核 | 待核 | 否 | 1.9（2025，官方 Insights） | USD 2,640（官方） | 外审后 51 天，至录用 125 天，接受率 17%（官方） | 2027-01-02 | 排除（未列 SCIE，scope 偏临床与发展中国家，在投锁 0） |
| Public Health in Practice | Elsevier（eISSN 2666-5352） | ESCI（官方 Insights 2027-01-02，未列 SCIE） | — | 待核 | 否 | 2.2（2025，官方 Insights） | USD 2,730（官方） | 首决 43 天，外审后 147 天，至录用 208 天（官方） | 2027-01-02 | 排除（ESCI 非 SCIE，在投锁 0） |
| Dialogues in Health | Elsevier（eISSN 2772-6533） | 未列 SCIE，官方 Insights 只列 DOAJ、Scopus、PMC | — | 待核 | 否 | 无 JIF（CiteScore 3.6，官方） | USD 1,800（官方） | 首决 6 天，外审后 48 天，至录用 135 天（官方） | 2027-01-02 | 排除（未列 SCIE 且无 JIF，在投锁 0） |
| Journal of Occupational Rehabilitation | Springer（ISSN 1053-0487，eISSN 1573-3688） | SSCI 与 SCOPUS 与 Medline 等，未列 SCIE（Springer 官方 2027-01-02） | 待核 | 待核 | 否 | 2.7（2025，官网） | 待核（混合路线） | 待核 | 2027-01-02 | 排除（SSCI 非 SCIE，scope 偏工伤康复，在投锁 0） |
| Journal of Epidemiology | Japan Epidemiological Association（ISSN 0917-5040，eISSN 1349-9092） | SCIE（LetPub 二手 Q2 2027-01-02，J-STAGE 公开信息页 2027-01-02 直读 IF 2.7） | Q2（2025，二手） | 待核 | 否 | 2.7（2025，J-STAGE 2027-01-02 直读） | JPY 180,000（二手 LetPub，DOAJ 历史记 120,000，待官方 APC 页核） | 待核（官网 jeaweb.jp 超时，Guide for Authors PDF 2021 版可读，Original Articles 限 3,500 词） | 2027-01-02 | 第一顺位待复核候选（在投锁 0） |
- 2027-01-02 补注（R-10 池外候选第二组）：上表 10 刊中 8 刊排除，1 刊不列首选，Journal of Epidemiology 列第一顺位待复核候选。下一步单次复核 JE 官方 APC 页与 ScholarOne 门户并与 AEOH 做三问终选。
"""
reg_txt = open(reg, encoding="utf-8").read()
if "R-10 池外候选第二组筛查" not in reg_txt:
    with open(reg, "a", encoding="utf-8") as f:
        f.write(add)
    print("registry appended")
else:
    print("registry already appended, skip")

# 2) progress append
prog = os.path.join(root, "论文流水线", "退稿处理车道进度.md")
now = datetime.datetime.now()
ts = now.strftime("%Y-%m-%d %H:%M")
line = ("\n%s ｜ 本轮不涉阶段4/5/6（R-10 第②步第二段第二组池外候选筛查，未改稿），新版手册按需未重读 ｜ "
        "退稿处理车道 R-10 推进：读 退稿处理任务池.md、退稿处理车道进度.md 与 论文要求总纲.md 要点。首项未完成 R-10，R-01 投稿入口 404 与指南页正文空外部阻塞维持（看板 T-0163，按不无限重试原则未复测）。"
        "第二组池外候选 10 刊直读并登记 期刊登记表.md：在投锁 89 条（updated 2027-01-02T08:34:35，locked 72 与 released 17）命中均为 0。"
        "8 刊排除：Health Science Reports（ESCI，APC USD 3,890）、BMJ Public Health（未列 SCIE）、Environmental Health Insights（ESCI，USD 3,200）、SAGE Open Medicine（ESCI）、Clinical Epidemiology and Global Health（未列 SCIE）、Public Health in Practice（ESCI，USD 2,730）、Dialogues in Health（未列 SCIE 且无 JIF）、Journal of Occupational Rehabilitation（SSCI 且 scope 偏工伤康复）。"
        "Preventive Medicine Reports 不列首选（官方要求近五年健康数据与现稿长期序列冲突，APC USD 3,020，接受率 11%%。）。"
        "Journal of Epidemiology 列第一顺位待复核候选（J-STAGE 公开信息页直读 IF 2.7 与 CiteScore 7.0，Guide for Authors 2021 版 Original Articles 限 3,500 词，APC JPY 180,000 二手待核，官网 jeaweb.jp 超时）。"
        "写 目标刊推荐_改投_R-10_池外候选筛查第二组_20270102.md（%d 字节、SHA-256 %s…，材料目录与 _src/round020_noms/retreat_r10 两处逐字节一致）。"
        "两组池外共 24 候选仍无同时满足七项硬条件者，可选面收窄为 Journal of Epidemiology、Archives of Environmental & Occupational Health（0 APC，接受率 9%%）与 Annals of Agricultural and Environmental Medicine。"
        "未改 Manuscript_en_v2.2_Annals.md、Annals 投稿包、原始数据、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-10 保持未完成。"
        "下一步第②步第三段三问终选：单次复核 JE 官方 APC 页与 ScholarOne 门户并核录用率，与 AEOH 比选后定刊，随后第③步实质升级。"
        % (ts, len(data), hashlib.sha256(data).hexdigest()[:8]))
with open(prog, "a", encoding="utf-8") as f:
    f.write(line)
print("progress appended")

# 3) state json
st_path = os.path.join(root, "_ops", "state", "paper-lane-status.json")
st = json.load(open(st_path, encoding="utf-8"))
st["B"] = {
    "mode": "work",
    "reason": "R-10 第②步第二段第二组池外候选筛查完成，10 刊中 8 排除，Preventive Medicine Reports 不列首选，Journal of Epidemiology 列第一顺位待复核候选，下一步三问终选定刊（JE 官方 APC 与门户复核对比 AEOH）",
    "next_check_minutes": 30,
    "updated_at": now.strftime("%Y-%m-%dT%H:%M:%S"),
}
json.dump(st, open(st_path, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print("state updated", st["B"]["updated_at"])
print("doc", len(data), hashlib.sha256(data).hexdigest())
