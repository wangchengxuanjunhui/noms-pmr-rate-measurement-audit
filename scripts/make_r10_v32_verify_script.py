# -*- coding: utf-8 -*-
"""Generate build_r10_v32_verify.py from build_r10_v31_verify.py with v3.2 anchors and unified word-count definitions."""
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
SRC = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\_src\round020_noms\retreat_r10")
src = (SRC / "build_r10_v31_verify.py").read_text(encoding="utf-8")

# 1) global version/file replacements
src = src.replace("v3.1", "v3.2").replace("v31", "v32")

# 2) frozen input block (post-global version)
old_i1 = '''chk("I1", "Manuscript_en_v3.2_AEOH.md frozen: 32,607 bytes, SHA-256 af14fa93...; v3.0 unchanged",
    len(v3_bytes) == 32607 and sha(v3p).startswith("af14fa93")
    and sha(S3 / "Manuscript_en_v3.0_AEOH.md") == "db5adb1c5aa2136c0bbd5c8f07ff545b8547e953dc02471fff4d5a22dec62491",
    f"bytes={len(v3_bytes)} sha={sha(v3p)[:8]} v30={sha(S3 / 'Manuscript_en_v3.0_AEOH.md')[:8]} lines_split={len(v3_lines_s)}")'''
new_i1 = '''chk("I1", "Manuscript_en_v3.2_AEOH.md frozen: 32,677 bytes, SHA-256 683f33a3...; v3.1 and v3.0 unchanged",
    len(v3_bytes) == 32677 and sha(v3p).startswith("683f33a3")
    and sha(S3 / "Manuscript_en_v3.1_AEOH.md") == "af14fa935506e21cfcdbfeda61953801bd8d2910f6f7a31e2ab9b93a8e62c080"
    and sha(S3 / "Manuscript_en_v3.0_AEOH.md") == "db5adb1c5aa2136c0bbd5c8f07ff545b8547e953dc02471fff4d5a22dec62491",
    f"bytes={len(v3_bytes)} sha={sha(v3p)[:8]} v31={sha(S3 / 'Manuscript_en_v3.1_AEOH.md')[:8]} v30={sha(S3 / 'Manuscript_en_v3.0_AEOH.md')[:8]} lines_split={len(v3_lines_s)}")'''
assert src.count(old_i1) == 1, "I1 block not found"
src = src.replace(old_i1, new_i1, 1)

# 3) S4 word-count block
old_s4 = '''before_refs = v3_text.split("## References", 1)[0]
nonref_words = len(before_refs.split())
chk("S4", "Main text within AEOH 4,000-word limit (whitespace count, pre-References)",
    nonref_words <= 4000, f"nonref_words_ws={nonref_words}")'''
new_s4 = r'''before_refs = v3_text.split("## References", 1)[0]
pre_refs_main_ws = len(before_refs.split())
body_txt = "## Introduction" + v3_text.split("## Introduction", 1)[1].split("## Declarations", 1)[0]
body_ws = len(body_txt.split())
body_rough = len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'\-]*", body_txt))
rs_i = v3_text.index("## References")
rt_i = v3_text.index("## Tables")
nonref_full = v3_text[:rs_i] + v3_text[rt_i:]
nonref_words = len(nonref_full.split())
nonref_rough = len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'\-]*", nonref_full))
chk("S4", "AEOH 4,000-word limit met under all definitions (non-reference full text whitespace and conservative token count; pre-References main text)",
    nonref_words <= 4000 and nonref_rough <= 4000 and pre_refs_main_ws <= 4000,
    f"nonref_full_ws={nonref_words} nonref_full_rough={nonref_rough} pre_refs_main_ws={pre_refs_main_ws} body_intro_conclusions_ws={body_ws} body_intro_conclusions_rough={body_rough}")
chk("S4b", "Word-count definitions frozen: nonref_full 3799 ws / 3995 rough; pre_refs main 2791 ws; Introduction-Conclusions body 2447 ws / 2656 rough",
    (nonref_words, nonref_rough, pre_refs_main_ws, body_ws, body_rough) == (3799, 3995, 2791, 2447, 2656),
    f"got={(nonref_words, nonref_rough, pre_refs_main_ws, body_ws, body_rough)}")'''
assert src.count(old_s4) == 1, "S4 block not found"
src = src.replace(old_s4, new_s4, 1)

# 4) numbers report title, input freeze sentence, hard-item sentence, conclusion line
src = src.replace("# 数字对账 · Manuscript_en_v3.2_AEOH.md（R-10 第③步第二段，2027-01-02）",
                  "# 数字对账 · Manuscript_en_v3.2_AEOH.md（R-10 第③步第十六段，2027-01-02）", 1)
old_l1 = "1. 输入冻结：v3.2 稿、v2.2 稿、阶段 2 结果 JSON 与独立校验 JSON 的字节数、行数与 SHA-256 与冻结值一致。"
new_l1 = "1. 输入冻结：v3.2 稿、v3.1 稿（未改，SHA-256 `af14fa93…`）、v2.2 稿、阶段 2 结果 JSON 与独立校验 JSON 的字节数、行数与 SHA-256 与冻结值一致。"
assert src.count(old_l1) == 1, "freeze sentence not found"
src = src.replace(old_l1, new_l1, 1)

old_l2 = "2. AEOH Full-Length 硬项：标题 73 字符不超过 75，非结构摘要 179 词不超过 200，正文空白分词 {nonref_words} 词不超过 4,000，3 表 3 图，31 条 Vancouver 文献按首现 1 至 31 且全部被引，含 4 条 AEOH 本刊自引（第 7、26、27、28 条），声明 7 项齐备。"
new_l2 = "2. AEOH Full-Length 硬项与字数口径：标题 73 字符不超过 75，非结构摘要 179 词不超过 200；正文 Introduction 至 Conclusions {body_rough} 词（粗计）与 {body_ws} 词（空白分词）；References 之前主文（题名至 Declarations，不含 Tables 与 Figure legends）空白分词 {pre_refs_main_ws} 词；非参考文献全文（含 Tables 1 至 3 与 Figure legends，不含 References）空白分词 {nonref_words} 词与粗计 {nonref_rough} 词，以上各口径均不超过 4,000；3 表 3 图，31 条 Vancouver 文献按首现 1 至 31 且全部被引，含 4 条 AEOH 本刊自引（第 7、26、27、28 条），声明 7 项齐备。字数定义：空白分词按空白切分；粗计按 A-Za-z0-9 起始词元计数，数值与等式被拆为数段，属保守上界。4,000 词硬项按 Taylor & Francis 要求以参考文献不计入计，最保守上界 {nonref_rough} 词不超过 4,000。"
assert src.count(old_l2) == 1, "hard item sentence not found"
src = src.replace(old_l2, new_l2, 1)

old_c = "- 未改 v2.2 稿、Annals 投稿包、阶段 2 原始结果、公开仓库、投稿锁与台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-10 保持未完成。"
new_c = "- 未改 v3.1 稿（af14fa93… 未变）、v2.2 稿、Annals 投稿包、阶段 2 原始结果、公开仓库、投稿锁与台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-10 保持未完成。"
assert src.count(old_c) == 1, "conclusion line not found"
src = src.replace(old_c, new_c, 1)

# 5) line-based replacements for STROBE header, audit note, revision note
lines = src.splitlines()
def replace_line(prefix, new_line):
    idx = [i for i, l in enumerate(lines) if l.startswith(prefix)]
    assert len(idx) == 1, (prefix, len(idx))
    lines[idx[0]] = new_line

replace_line(
    "> Date: 2027-01-02 ｜ Target journal: Archives of Environmental & Occupational Health",
    "> Date: 2027-01-02 ｜ Target journal: Archives of Environmental & Occupational Health (Taylor & Francis, Full-Length article) ｜ Manuscript: `Manuscript_en_v3.2_AEOH.md` ({len(v3_lines)} content lines, {len(v3_bytes):,} bytes, SHA-256 {sha(v3p)}; title 73 characters, unstructured abstract {abs_words} words, {len(kws)} keywords; word counts: Introduction to Conclusions body {body_rough} words (coarse token count) and {body_ws} words (whitespace count), pre-References main text {pre_refs_main_ws} words (whitespace count, excluding Tables and Figure legends), non-reference full text including Tables 1–3 and Figure legends {nonref_words} words (whitespace count) and {nonref_rough} words (coarse token count); References excluded from all counts and all definitions within the 4,000-word limit; 3 tables; 3 figure legends; 31 Vancouver references including STROBE reference 29 and four AEOH self-citations at references 7, 26, 27 and 28).",
)
replace_line(
    "- Structural counts were recomputed by `_src/round020_noms/retreat_r10/build_r10_v32_verify.py`:",
    "- Structural counts were recomputed by `_src/round020_noms/retreat_r10/build_r10_v32_verify.py`: {len(v3_lines)} content lines, {len(v3_bytes):,} bytes, title 73 characters, unstructured abstract {abs_words} words, {len(kws)} keywords, 31 references numbered 1 to 31 in first-appearance order, 3 tables (L{', L'.join(map(str, table_lines))}), 3 figure legends (L{', L'.join(map(str, fig_lines))}), and four AEOH self-citations at references 7, 26, 27 and 28. Unified word-count definitions: Introduction to Conclusions body {body_rough} words (coarse token count) and {body_ws} words (whitespace count); pre-References main text {pre_refs_main_ws} words (whitespace count, excluding Tables and Figure legends); non-reference full text including Tables 1–3 and Figure legends {nonref_words} words (whitespace count) and {nonref_rough} words (coarse token count); References excluded from all counts; the conservative maximum {nonref_rough} words is within the AEOH 4,000-word limit.",
)
replace_line(
    "This checklist corresponds to the Archives of Environmental & Occupational Health Full-Length article format",
    "This checklist corresponds to the Archives of Environmental & Occupational Health Full-Length article format (title up to 75 characters, unstructured abstract up to 200 words, main text up to 4,000 words, 3 tables and 3 figure legends, Vancouver bracketed references) and to the R-10 v3.2 AEOH text: 31 references with four AEOH self-citations, an added occupational health practice and surveillance policy paragraph, a condensed Declaration block and the retained NCHS external benchmark. v3.2 makes three wording clarifications (Table 2 and Figure 2 complementary six-pair description; sum of 21 top-level NOMS cause-specific rates labelled as an algebraic composite; three 18-group industry reference statistics labelled) without changing any number, table, figure or conclusion, unifies the word-count definitions, and condenses the Supplementary material list to keep the non-reference full text within 4,000 words under both counts. Line anchors were read from the v3.2 file on 2027-01-02.",
)

out = "\n".join(lines) + ("\n" if src.endswith("\n") else "")
(SRC / "build_r10_v32_verify.py").write_text(out, encoding="utf-8")
print("WROTE build_r10_v32_verify.py", len(out), "bytes")
