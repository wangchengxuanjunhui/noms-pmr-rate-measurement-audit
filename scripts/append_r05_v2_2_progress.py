# -*- coding: utf-8 -*-
"""Append R-05 v2.2 sole-author revision progress to lane progress and new-rule files."""
import hashlib
import io
import os
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

ROOT = r"C:\Users\ThinkBook\Desktop\MyAIWork"
S3 = os.path.join(ROOT, "论文流水线", "阶段3-B-职业死亡测量审计")
PROG = os.path.join(ROOT, "论文流水线", "退稿处理车道进度.md")
ARG = os.path.join(S3, "论证链自检.md")
AI = os.path.join(S3, "AI使用记录.md")

H = "d1754a63ff693455dfca6cf0477d3b0df7d3e83a764936212220eb498342411a"
MS = os.path.join(S3, "Manuscript_en_v2.2_Annals.md")
assert hashlib.sha256(open(MS, "rb").read()).hexdigest() == H, "v2.2 hash mismatch"

prog_line = (
    "- 2026-12-31 06:21 ｜ 新版手册已读（2026-12-30）｜ 退稿处理车道 R-05 推进：完整重读 00_运行手册.md 第十节与第十二节及 论文逻辑与AI使用自检_20261230.md。"
    "首项未完成 R-01 投稿入口仍为外部阻塞（看板 T-0163 在案，按不无限重试原则未复测），推进 R-05 第③步单一作者署名更正第一项："
    "写 阶段3-B-职业死亡测量审计/Manuscript_en_v2.2_Annals.md（213 行、37,499 字符、37,720 字节，SHA-256 d1754a63…），"
    "由冻结 v2.1 稿（SHA-256 c5cfb555… 未变）经 build_en_v2_2_annals_authorship.py 32 项断言 0 失败生成，只改 L111、L113、L115、L117 四行："
    "Competing interests 改单数主体，CRediT 删去第二作者 Supervision 与 Writing – review & editing 只保留 Chengxuan Wang 十项贡献，"
    "AI 使用声明主体与责任改单数，Acknowledgements 改单数，Weihua Yang 全文清零。"
    "摘要 194 与 198 词、正文 2,997 词（Introduction 406、Methods 881、Results 1,013、Discussion 625、Conclusions 72）、27 条文献与 3 表 3 图及全部科学数字零改动。"
    "verify_en_v2_2_annals_authorship.py 24 项断言 0 失败 PASS，writing_check 通过（31,959 字，破折号 0 分号 0 省略号 0 AI 腔无），"
    "gate_text FAIL 0 / WARN 0，writing-gate PASS（AI 率 39.0 low，防御性命中 1 非阻断，AI 腔 0）。按新版手册同步更新 论证链自检.md 与 AI使用记录.md。"
    "未改 v2.1 稿与 v2 稿与 v1 JOEM 稿、Title Page、Cover Letter、STROBE v2.1、数字对账、门 A 校样、投稿包、公开仓库、投稿锁与投稿台账、A 车道文件，"
    "未投稿未上锁，R-05 保持未完成。下一步同步 Title Page、Cover Letter、STROBE v2.2 与投稿系统填报信息表，重出投稿包并清理旧投稿发送记录的通讯邮箱冲突，"
    "重过 check_correspondence_email 与 paper_quality_gate 后重新投稿。"
)

arg_line = (
    "\n\n- 阶段 6 投稿后修订进展（2026-12-31，v2.2 单一作者署名更正）：按 2026-12-30 用户令（四）与 2026-12-31 06:16 R-05 重开要求，"
    "写 Manuscript_en_v2.2_Annals.md（213 行、37,499 字符、37,720 字节、SHA-256 d1754a63…），由冻结 v2.1 稿（SHA-256 c5cfb555… 未变）"
    "只改 L111、L113、L115、L117 四行，Competing interests、CRediT、AI 使用声明与 Acknowledgements 改为 Chengxuan Wang 单一作者表述，"
    "Weihua Yang 清零，摘要 194 与 198 词与正文 2,997 词与 27 条文献与 3 表 3 图及全部数字零改动。"
    "build_en_v2_2_annals_authorship.py 32 项断言与 verify_en_v2_2_annals_authorship.py 24 项断言 0 失败 PASS，writing_check 通过，gate_text FAIL 0 / WARN 0，"
    "writing-gate PASS（AI 率 39.0 low，防御性 1 非阻断，AI 腔 0）。论证链、核心结论—证据表与假设锁定未变，本轮只改作者声明主体。"
    "未改 v2.1 稿与下游文件，未投稿未上锁，R-05 保持未完成。下一步同步 Title Page、Cover Letter、STROBE v2.2、投稿系统填报信息表、投稿包与公开仓库并重过全部投稿前门禁后重新投稿。"
)

ai_line = (
    "\n\n## 2026-12-31 R-05 单一作者署名更正（v2.2）\n\n"
    "| 用途 | 工具/模型/版本 | 输入与产出 | 人工核验方式与结果 | 是否用于稿件 |\n"
    "|---|---|---|---|---|\n"
    "| 单一作者署名更正（v2.2） | DeepSeek Harness 代理，Python 3.14 脚本 build_en_v2_2_annals_authorship.py 与 verify_en_v2_2_annals_authorship.py | "
    "由冻结 Manuscript_en_v2.1_Annals.md（SHA-256 c5cfb555… 未变）只改 L111、L113、L115、L117 四行生成 Manuscript_en_v2.2_Annals.md"
    "（213 行、37,499 字符、37,720 字节、SHA-256 d1754a63…），Competing interests、CRediT、AI 使用声明与 Acknowledgements 改为 Chengxuan Wang 单一作者表述，"
    "Weihua Yang 清零，科学内容与数字零改动 | build 32 项与 verify 24 项断言 0 失败 PASS，writing_check 通过（31,959 字，破折号 0 分号 0），"
    "gate_text FAIL 0 / WARN 0，writing-gate PASS（AI 率 39.0 low，防御性 1 非阻断，AI 腔 0） | 是，Manuscript_en_v2.2_Annals.md 全文 |\n"
)

for path, text in [(PROG, "\n" + prog_line + "\n"), (ARG, arg_line), (AI, ai_line)]:
    old = io.open(path, encoding="utf-8").read()
    assert text.strip() not in old, f"entry already present in {os.path.basename(path)}"
    io.open(path, "a", encoding="utf-8", newline="\n").write(text)
    new = io.open(path, encoding="utf-8").read()
    print(os.path.basename(path), "old_len", len(old), "new_len", len(new), "sha", hashlib.sha256(new.encode("utf-8")).hexdigest()[:16])
