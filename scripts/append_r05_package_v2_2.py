# -*- coding: utf-8 -*-
"""Append R-05 v2.2 submission package build/verify records to the progress files (2026-12-31)."""
import hashlib
import sys
from datetime import datetime
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
WS = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
ROOT = WS / "论文流水线"
S3 = ROOT / "阶段3-B-职业死亡测量审计"
R05 = ROOT / "_src" / "round020_noms" / "retreat_r05"
now = datetime.now().strftime("%Y-%m-%d %H:%M")


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


arg = S3 / "论证链自检.md"
ai = S3 / "AI使用记录.md"
rec = S3 / "退稿处理记录_R-05_20261230.md"
pool = ROOT / "退稿处理任务池.md"
prog = ROOT / "退稿处理车道进度.md"

# sanity: frozen hashes of files this round relies on
assert sha(S3 / "Manuscript_en_v2.2_Annals.md") == "d1754a63ff693455dfca6cf0477d3b0df7d3e83a764936212220eb498342411a"
assert sha(S3 / "投稿包_Annals_v2.2" / "UPLOAD_MANIFEST.json") == "aa72b04b72c7e588e02dcd5509f651d5139e46018b750d6e99549ad141b12fd1"
assert sha(S3 / "投稿包_Annals_v2.2" / "Manuscript_en_v2.2_Annals.docx") == "4b8ccabefa13e93a4f3d05354e991ef9ea80e084b9c896198c8b1f1fa4f5da67"
assert sha(R05 / "verify_submission_package_annals_v2_2_result.json") == "6fb45779ab9c619d91ec488ba632cd21709b2c24db9d6fdaf48c63e9929d47df"
assert sha(S3 / "投稿包_Annals_v2.2组装与核验记录_2026-12-31.md") == "c1adddc1276b03d09eff1647b1566269647d715f79f2ece43531911eed366239"
assert sha(S3 / "投稿系统填报信息表_Annals_v2.2_2026-12-31.md") == "f44622f0c3ad83afd2fe44a42824ec0ce0491bf892d24181b49c8ebd343e39ff"

# 1) 论证链自检.md
t = arg.read_text(encoding="utf-8")
line = ("- 阶段 6 投稿材料单一作者同步进展（2026-12-31，v2.2 投稿包重建与核验）：按 2026-12-30 新版手册强制重读令重读 "
        "00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md 后，重建 投稿包_Annals_v2.2（13 件上传件合计 14,782,911 字节，"
        "UPLOAD_MANIFEST.json 4,000 字节、SHA-256 aa72b04b…）。主稿 Manuscript_en_v2.2_Annals.docx（2,878,226 字节、SHA-256 4b8ccabe…，"
        "22 页，与 Gate A proof v2.2 逐段逐表逐图一致，连续行号 2 至 450，3 表 137 个非空单元格，3 幅内嵌图，核心作者为空），"
        "Title Page（38,079 字节、51e8964d…，1 页 462 词，单一作者兼通讯 Chengxuan Wang）、Cover Letter（38,071 字节、0f46a8b1…，"
        "1 页 566 词，第一人称，披露 AEP-D-26-02449 已撤稿与单一作者重投）、Highlights（36,412 字节、6fa04581…，1 页 4 条）、"
        "Table 1 至 3（37,820 与 37,248 与 37,786 字节，2bff3354… 与 9b6885e8… 与 93b9b802…，与 v2.2 稿及 v2.1 表体逐格一致）、"
        "Figure 1 至 3（1200 dpi TIFF 哈希与源图一致）、Supplementary Appendix（64,795 字节、11f8fe2d…，8 页 11 表 A1 至 A8，表体与 v2.1 一致，"
        "页首为 Manuscript_en_v2.2_Annals.md 与 31 December 2026）、Supplementary Table A9（38,778 字节、259f558e…，16×5 表体一致）、"
        "STROBE checklist（47,032 字节、bc15704a…，4 页两表，Reported 31 与 N/A 3 与适用覆盖 31/31 = 100.0%）。新建 "
        "Supplementary_Appendix_Annals_v2.2_2026-12-31.md（32,428 字节、297 行、4b4f4ab4…，只改第 5 行稿件指针与日期）与 "
        "Highlights_Annals_v2.2_2026-12-31.md（309 字节、31ed2e2d…，内容与 v2.1 一致）。核验：verify_submission_package_annals_v2_2.py "
        "315 项断言 0 失败 PASS，verify_en_v2_2_annals_authorship 24 项与 verify_strobe_v2_2_annals 72 项与 "
        "verify_gate_a_proof_en_v2_2_Annals 28 项均 0 失败，check_correspondence_email PASS（14 文件），paper_quality_gate PASS 100/100"
        "（06:35），gate_text 16 件均 FAIL 0 / WARN 0，writing-gate 13 件 PASS 与 STROBE 两件 PASS_WITH_WARN（非阻断），writing_check 6 件通过。"
        "修正 投稿系统填报信息表_Annals_v2.2_2026-12-31.md 两处预填过时规格（2 至 451 改 2 至 450，4 表改 3 表）与清单状态"
        "（13,075 字节、f44622f0…），写 投稿包_Annals_v2.2组装与核验记录_2026-12-31.md（10,538 字节、c1adddc1…）。"
        "未改稿件源稿与上游文件、公开仓库、投稿锁与投稿台账、A 车道文件，未投稿未上锁，R-05 保持未完成。"
        "下一步公开仓库同步 v2.2 并匿名回读，随后重新投稿并上锁。")
if "v2.2 投稿包重建与核验" not in t:
    t = t.rstrip("\n") + "\n" + line + "\n"
    arg.write_text(t, encoding="utf-8", newline="\n")
    print("updated", arg.name, len(t.encode("utf-8")), hashlib.sha256(t.encode("utf-8")).hexdigest())
else:
    print("skip", arg.name, "(already recorded)")

# 2) AI使用记录.md
t = ai.read_text(encoding="utf-8")
row = ("| v2.2 投稿包重建与核验（Annals of Epidemiology 标准） | DeepSeek Harness 代理，Python 3.14 脚本 "
       "make_r05_v2_2_package_sources.py 与 build_annals_v2_2_submission_package.py 与 verify_submission_package_annals_v2_2.py 与 "
       "run_package_gates_annals_v2_2.py 与 render_package_pages_annals_v2_2.py | 以冻结 Manuscript_en_v2.2_Annals.md（d1754a63… 未变）"
       "与 Gate A proof v2.2（b034cd2e… 未变）重建 投稿包_Annals_v2.2 13 件上传件（14,782,911 字节）与 UPLOAD_MANIFEST.json"
       "（4,000 字节 aa72b04b…），主稿 22 页 5,337 词与 proof 逐段逐表逐图一致，单一作者措辞在位，Weihua Yang 清零。"
       "新建附录 v2.2 与 Highlights v2.2 两件源 md，修正填报信息表两处过时规格，写 投稿包_Annals_v2.2组装与核验记录_2026-12-31.md"
       "（10,538 字节 c1adddc1…） | verify 315 项断言 0 失败 PASS，上游三项复核 24 与 72 与 28 项 0 失败，"
       "check_correspondence_email PASS（14 文件），paper_quality_gate PASS 100/100（06:35），gate_text 16 件 FAIL 0 / WARN 0，"
       "writing-gate 13 件 PASS 与 STROBE PASS_WITH_WARN（非阻断），writing_check 6 件通过，23 个关键页 110 dpi 逐页目检 PASS | "
       "是，投稿包_Annals_v2.2 主稿与全部上传件及记录 |\n")
if "v2.2 投稿包重建与核验" not in t:
    t = t.rstrip("\n") + "\n" + row
    ai.write_text(t, encoding="utf-8", newline="\n")
    print("updated", ai.name, len(t.encode("utf-8")), hashlib.sha256(t.encode("utf-8")).hexdigest())
else:
    print("skip", ai.name, "(already recorded)")

# 3) 退稿处理记录_R-05 section 二十三
t = rec.read_text(encoding="utf-8")
sec = f"""## 二十三、第③步单一作者署名同步第四项 Annals v2.2 投稿包重建与核验（{now}）

按 2026-12-30 新版手册强制重读令重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md 后，对 Annals of Epidemiology v2.2 单一作者稿重建投稿包并完成全链核验。

- 投稿包：`阶段3-B-职业死亡测量审计/投稿包_Annals_v2.2/` 共 13 件上传件加 `UPLOAD_MANIFEST.json`，合计 14,782,911 字节，清单 4,000 字节、SHA-256 `aa72b04b72c7e588e02dcd5509f651d5139e46018b750d6e99549ad141b12fd1`。
- 主稿：`Manuscript_en_v2.2_Annals.docx`（2,878,226 字节、SHA-256 `4b8ccabe…`，22 页 5,337 词），由 Gate A proof v2.2 DOCX 只重写 core.xml 标题与主题得到，其余压缩包条目逐字节一致，段落、3 表与 3 幅内嵌图与 proof 逐项一致，连续行号 2 至 450，3 表 137 个非空单元格，作者与最后修改者元数据为空，单一作者措辞全部在位，Weihua Yang 与旧复数表述清零。
- 其余上传件：Title Page（38,079 字节、51e8964d…，1 页 462 词）、Cover Letter（38,071 字节、0f46a8b1…，1 页 566 词）、Highlights（36,412 字节、6fa04581…，1 页 4 条）、Table 1 至 3（37,820 与 37,248 与 37,786 字节，2bff3354… 与 9b6885e8… 与 93b9b802…，与 v2.2 Markdown 与 v2.1 表体逐格一致，共 137 个非空单元格）、Figure 1 至 3（1200 dpi TIFF，8728×3935、8586×6671、9196×6652 px，哈希与源图一致）、Supplementary Appendix（64,795 字节、11f8fe2d…，8 页 11 表 A1 至 A8，表体与 v2.1 逐格一致，页首为 Manuscript_en_v2.2_Annals.md 与 31 December 2026，无 v2.1 与 30 December 2026 残留）、Supplementary Table A9（38,778 字节、259f558e…，1 页 16×5 表，表体与 Markdown 及 v2.1 一致，哈希变化仅因核心标题改记 v2.2）、STROBE checklist（47,032 字节、bc15704a…，4 页，7×3 与 35×5 两表，Reported 31 与 N/A 3，适用覆盖 31/31 = 100.0%，身份词 0 命中）。
- 新建源文件：`Supplementary_Appendix_Annals_v2.2_2026-12-31.md`（32,428 字节、297 行、4b4f4ab4…，由 v2.1 附录逐行比对仅第 5 行改两处稿件指针与日期），`Highlights_Annals_v2.2_2026-12-31.md`（309 字节、31ed2e2d…，内容与 v2.1 一致）。修正 `投稿系统填报信息表_Annals_v2.2_2026-12-31.md` 两处预填过时规格与清单状态（改后 13,075 字节、f44622f0…），把连续行号 2 至 451 改为 2 至 450、4 表对象改为 3 表对象，并写入清单哈希与字节数。写 `投稿包_Annals_v2.2组装与核验记录_2026-12-31.md`（10,538 字节、c1adddc1…）。
- 核验：`verify_submission_package_annals_v2_2.py` 315 项断言 0 失败 PASS（结果 `verify_submission_package_annals_v2_2_result.json` 33,974 字节、6fb45779…），`verify_en_v2_2_annals_authorship.py` 24 项、`verify_strobe_v2_2_annals.py` 72 项、`verify_gate_a_proof_en_v2_2_Annals.py` 28 项均 0 失败 PASS。硬门槛 `check_correspondence_email.py` PASS（14 个文件明示通讯邮箱 16263597@cumt.edu.cn，0 个非指定邮箱），`paper_quality_gate.py` PASS 100/100（2026-12-31 06:35，`Quality_gate_report.md` 296 字节、SHA-256 `44be734d…`）。文本门禁 `gate_text` 16 件均 FAIL 0 / WARN 0，`writing-gate` 13 件 PASS 与 STROBE 两件 PASS_WITH_WARN（STROBE md 6 处 limitation_marker 与 v2.1 一致，STROBE docx AI 率 60.8 略高于 60，均非阻断），`writing_check` 6 件通过。
- 版式目检：渲染 10 份 PDF 的 23 个关键页，110 dpi 拼 12 张版图后全部 read_image 看完，结论 PASS。Title Page 与 Cover Letter 各 1 页无溢出，主稿 22 页，第 12 页 Competing interests 与 CRediT 单作者表述在位，第 13 页 AI 声明与 Acknowledgements 单数句在位，第 22 页补充材料清单至行号 450 完整，附录页首为 v2.2 指针与 31 December 2026，STROBE 4 页两表完整。
- 边界与下一步：未改 `Manuscript_en_v2.2_Annals.md`（37,720 字节、d1754a63… 未变）、v2.1 与 v2 稿、Gate A proof v2.2 DOCX 与 PDF、STROBE v2.1 与 v2.2 源稿、Table A9 源稿、v2.1 投稿包与 UPLOAD_MANIFEST.json、原始数据与阶段 2 结果、数字对账、门 A 至门 C 记录、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-05 保持未完成。下一步公开仓库同步 v2.2 并匿名回读，随后按 Elsevier Editorial Manager 重新投稿并上锁。
"""
if "二十三、第③步单一作者署名同步第四项" not in t:
    t = t.rstrip("\n") + "\n\n" + sec
    rec.write_text(t, encoding="utf-8", newline="\n")
    print("updated", rec.name, len(t.encode("utf-8")), hashlib.sha256(t.encode("utf-8")).hexdigest())
else:
    print("skip", rec.name, "(already recorded)")

# 4) task pool R-05 note
t = pool.read_text(encoding="utf-8")
note = (f" **{now} 第③步单一作者署名同步第四项完成：重建 投稿包_Annals_v2.2 并核验。"
        "13 件上传件合计 14,782,911 字节加 UPLOAD_MANIFEST.json（4,000 字节、aa72b04b…），主稿 Manuscript_en_v2.2_Annals.docx"
        "（2,878,226 字节、4b8ccabe…，22 页，与 Gate A proof v2.2 逐段逐表逐图一致，连续行号 2 至 450，3 表 137 单元格，3 图），"
        "Title Page（51e8964d…）与 Cover Letter（0f46a8b1…）单一作者兼通讯，附录 v2.2（11f8fe2d…）与 STROBE v2.2（bc15704a…）齐备。"
        "新建附录与 Highlights 两件 v2.2 源 md，修正投稿系统填报信息表两处过时规格（2 至 451 改 2 至 450，4 表改 3 表）与清单状态"
        "（13,075 字节、f44622f0…），写 投稿包_Annals_v2.2组装与核验记录_2026-12-31.md（10,538 字节、c1adddc1…）。"
        "verify_submission_package_annals_v2_2.py 315 项断言 0 失败 PASS，上游复核 24 与 72 与 28 项 0 失败，"
        "check_correspondence_email PASS（14 文件），paper_quality_gate PASS 100/100（06:35），gate_text 16 件 FAIL 0 / WARN 0，"
        "writing-gate 13 件 PASS 与 STROBE PASS_WITH_WARN 非阻断，writing_check 6 件通过，23 个关键页 110 dpi 逐页目检 PASS。"
        "未改 Manuscript_en_v2.2_Annals.md（d1754a63… 未变）与上游文件、公开仓库、投稿锁与投稿台账、A 车道文件，"
        "未投稿未上锁，R-05 保持未完成。下一步公开仓库同步 v2.2 并匿名回读，随后重新投稿并上锁。**")
marker_pool = "- [ ] R-05 JOEM-26-12945 退稿"
lines = t.splitlines()
idx = None
for i, l in enumerate(lines):
    if l.startswith(marker_pool):
        idx = i
        break
assert idx is not None, "R-05 line not found"
assert "第③步单一作者署名同步第四项完成" not in lines[idx], "already appended"
lines[idx] = lines[idx].rstrip() + note
t = "\n".join(lines) + ("\n" if t.endswith("\n") else "")
pool.write_text(t, encoding="utf-8", newline="\n")
print("updated", pool.name, len(t.encode("utf-8")), hashlib.sha256(t.encode("utf-8")).hexdigest())

# 5) progress file
t = prog.read_text(encoding="utf-8")
pl = (f"- {now} ｜ 新版手册已读（2026-12-30）｜ 退稿处理车道 R-05 推进：完整重读 00_运行手册.md 第十节与第十二节及 "
      "论文逻辑与AI使用自检_20261230.md。首项未完成 R-01 投稿入口仍为外部阻塞（看板 T-0163 在案，按不无限重试原则未复测），"
      "推进 R-05 第③步单一作者署名同步第四项（Annals of Epidemiology 标准）：重建 投稿包_Annals_v2.2 并核验。"
      "13 件上传件合计 14,782,911 字节加 UPLOAD_MANIFEST.json（4,000 字节、SHA-256 aa72b04b…），主稿 Manuscript_en_v2.2_Annals.docx"
      "（2,878,226 字节、SHA-256 4b8ccabe…，22 页 5,337 词，与 Gate A proof v2.2 逐段逐表逐图一致，连续行号 2 至 450，3 表 137 个非空单元格，"
      "3 幅内嵌图，核心作者为空，单一作者措辞在位），Title Page（38,079 字节、51e8964d…，1 页 462 词）与 Cover Letter"
      "（38,071 字节、0f46a8b1…，1 页 566 词）为单一作者兼通讯，Highlights（36,412 字节、6fa04581…），Table 1 至 3 与 v2.2 稿及 v2.1 表体逐格一致，"
      "Figure 1 至 3 1200 dpi 哈希一致，附录（64,795 字节、11f8fe2d…，8 页 11 表，表体与 v2.1 一致，页首 v2.2 与 31 December 2026），"
      "Table A9（38,778 字节、259f558e…，表体一致），STROBE（47,032 字节、bc15704a…，4 页两表，Reported 31 与 N/A 3，31/31 = 100.0%）。"
      "新建附录 v2.2 源 md（32,428 字节、297 行、4b4f4ab4…，只改第 5 行）与 Highlights v2.2 源 md（309 字节、31ed2e2d…），"
      "修正 投稿系统填报信息表_Annals_v2.2_2026-12-31.md 两处过时规格（2 至 451 改 2 至 450，4 表改 3 表）与清单状态（13,075 字节、f44622f0…），"
      "写 投稿包_Annals_v2.2组装与核验记录_2026-12-31.md（10,538 字节、c1adddc1…）。verify_submission_package_annals_v2_2.py "
      "315 项断言 0 失败 PASS，上游 verify_en_v2_2_annals_authorship 24 项与 verify_strobe_v2_2_annals 72 项与 "
      "verify_gate_a_proof_en_v2_2_Annals 28 项均 0 失败 PASS，check_correspondence_email PASS（14 文件），"
      "paper_quality_gate PASS 100/100（06:35，Quality_gate_report.md 296 字节、44be734d…），gate_text 16 件均 FAIL 0 / WARN 0，"
      "writing-gate 13 件 PASS 与 STROBE 两件 PASS_WITH_WARN 非阻断，writing_check 6 件通过，10 份 PDF 的 23 个关键页 110 dpi "
      "逐页 read_image 目检 PASS。未改 Manuscript_en_v2.2_Annals.md（37,720 字节、d1754a63… 未变）与 v2.1 与 v2 稿、Gate A proof v2.2、"
      "STROBE 与 Table A9 源稿、v2.1 投稿包、原始数据与阶段 2 结果、公开仓库、投稿锁与投稿台账、A 车道文件与 PROGRESS.md，"
      "未投稿未上锁，R-05 保持未完成。下一步公开仓库同步 v2.2 并匿名回读，随后按 Elsevier Editorial Manager 重新投稿并上锁。")
if t.endswith("\n\n"):
    t = t.rstrip("\n") + "\n" + pl + "\n"
elif t.endswith("\n"):
    t = t + pl + "\n"
else:
    t = t + "\n" + pl + "\n"
prog.write_text(t, encoding="utf-8", newline="\n")
print("updated", prog.name, len(t.encode("utf-8")), hashlib.sha256(t.encode("utf-8")).hexdigest())
print("done at", now)
