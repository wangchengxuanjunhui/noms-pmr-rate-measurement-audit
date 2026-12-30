# -*- coding: utf-8 -*-
import io, hashlib
p = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\退稿处理任务池.md"
s = io.open(p, encoding="utf-8").read()
lines = s.splitlines(keepends=True)
note = " **2026-12-31 06:21 第③步单一作者署名更正第一项完成：按 2026-12-30 用户令（四）写 Manuscript_en_v2.2_Annals.md（213 行、37,499 字符、37,720 字节、SHA-256 d1754a63…），由冻结 v2.1 稿（SHA-256 c5cfb555… 未变）只改 L111、L113、L115、L117 四行，Competing interests、CRediT、AI 使用声明与 Acknowledgements 改为 Chengxuan Wang 单一作者表述，Weihua Yang 清零，摘要 194 与 198 词、正文 2,997 词、27 条文献、3 表 3 图与全部数字零改动。build_en_v2_2_annals_authorship.py 32 项断言与 verify_en_v2_2_annals_authorship.py 24 项断言 0 失败 PASS，writing_check 通过，gate_text FAIL 0 / WARN 0，writing-gate PASS（AI 率 39.0 low），论证链自检.md 与 AI使用记录.md 已同步。未改下游文件、未投稿未上锁，R-05 保持未完成，下一步同步 Title Page、Cover Letter、STROBE v2.2、投稿系统填报信息表与投稿包并重过 check_correspondence_email 与 paper_quality_gate 后重新投稿。**"
assert "2026-12-31 06:21 第③步单一作者署名更正第一项完成" not in s, "already present"
done = False
for i, ln in enumerate(lines):
    if ln.startswith("- [ ] R-05"):
        body = ln.rstrip("\r\n")
        ending = ln[len(body):]
        lines[i] = body + note + ending
        done = True
        break
assert done, "R-05 line not found"
s2 = "".join(lines)
io.open(p, "w", encoding="utf-8", newline="").write(s2)
print("updated task pool, len", len(s2), "sha", hashlib.sha256(s2.encode("utf-8")).hexdigest()[:16])
