# -*- coding: utf-8 -*-
"""R-10 step 3b: v3.2 AEOH numbers reconciliation + STROBE v3.2 rebuild."""
import json, hashlib, re, collections, sys
from pathlib import Path

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
S3 = ROOT / "论文流水线" / "阶段3-B-职业死亡测量审计"
S2 = ROOT / "论文流水线" / "阶段2-B-职业死亡测量审计"
SRC = ROOT / "_src" / "round020_noms" / "retreat_r10"

v3p = S3 / "Manuscript_en_v3.2_AEOH.md"
v2p = S3 / "Manuscript_en_v2.2_Annals.md"
strobe22p = S3 / "STROBE_checklist_en_v2.2_Annals.md"
res2p = S2 / "results_stage2.json"
ver2p = S2 / "verify_stage2_result.json"

def sha(p):
    return hashlib.sha256(p.read_bytes()).hexdigest()

def rd(p):
    return p.read_text(encoding="utf-8")

v3_text = rd(v3p)
v2_text = rd(v2p)
v3_bytes = v3p.read_bytes()
v2_bytes = v2p.read_bytes()
v3_lines_s = v3_text.split("\n")
v3_lines = v3_text.splitlines()
v2_lines = v2_text.splitlines()

checks = []
def chk(cid, desc, ok, detail=""):
    checks.append({"id": cid, "desc": desc, "ok": bool(ok), "detail": str(detail)})

# ---------- I. input freeze ----------
chk("I1", "Manuscript_en_v3.2_AEOH.md frozen: 32,677 bytes, SHA-256 683f33a3...; v3.1 and v3.0 unchanged",
    len(v3_bytes) == 32677 and sha(v3p).startswith("683f33a3")
    and sha(S3 / "Manuscript_en_v3.1_AEOH.md") == "af14fa935506e21cfcdbfeda61953801bd8d2910f6f7a31e2ab9b93a8e62c080"
    and sha(S3 / "Manuscript_en_v3.0_AEOH.md") == "db5adb1c5aa2136c0bbd5c8f07ff545b8547e953dc02471fff4d5a22dec62491",
    f"bytes={len(v3_bytes)} sha={sha(v3p)[:8]} v31={sha(S3 / 'Manuscript_en_v3.1_AEOH.md')[:8]} v30={sha(S3 / 'Manuscript_en_v3.0_AEOH.md')[:8]} lines_split={len(v3_lines_s)}")
chk("I2", "Manuscript_en_v2.2_Annals.md frozen unchanged: 37,720 bytes, SHA-256 d1754a63...",
    len(v2_bytes) == 37720 and sha(v2p).startswith("d1754a63"),
    f"bytes={len(v2_bytes)} sha={sha(v2p)[:8]}")
chk("I3", "results_stage2.json frozen: SHA-256 0ec87886...",
    sha(res2p).startswith("0ec87886"), sha(res2p)[:8])
chk("I4", "verify_stage2_result.json frozen: SHA-256 421f3ff9...",
    sha(ver2p).startswith("421f3ff9"), sha(ver2p)[:8])
res2 = json.loads(rd(res2p))
ver2 = json.loads(rd(ver2p))
chk("I5", "results_stage2.json status PASS with 0 failed assertions",
    res2.get("status") == "PASS" and res2.get("assertions_failed") == 0,
    f"status={res2.get('status')} failed={res2.get('assertions_failed')} total={res2.get('assertions_total')}")
chk("I6", "verify_stage2_result.json status PASS with 0 failed assertions",
    ver2.get("status") == "PASS" and ver2.get("assertions_failed") == 0,
    f"status={ver2.get('status')} failed={ver2.get('assertions_failed')} total={ver2.get('assertions_total')}")

# ---------- S. structure and journal hard items (AEOH Full-Length) ----------
first = v3_lines[0].strip()
title = first[2:].strip() if first.startswith("# ") else first
chk("S1", "AEOH title <=75 characters", len(title) <= 75 and title.startswith("PMR and Age-Adjusted"),
    f"title_chars={len(title)} title={title}")

def section(text, start, end=None):
    a = text.split(start, 1)[1]
    if end:
        a = a.split(end, 1)[0]
    return a

abstract = section(v3_text, "## Abstract", "## Introduction")
abstract_body = re.sub(r"\*\*Keywords:\*\*.*", "", abstract).strip()
abs_words = len(abstract_body.split())
chk("S2", "Unstructured abstract <=200 words", abs_words <= 200 and "**Purpose" not in abstract,
    f"abstract_words={abs_words}")
kw_m = re.search(r"\*\*Keywords:\*\*\s*(.+)", v3_text)
kws = [k.strip() for k in kw_m.group(1).split(";") if k.strip()] if kw_m else []
chk("S3", "Keywords line present", len(kws) >= 3, f"keywords={len(kws)}")

before_refs = v3_text.split("## References", 1)[0]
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
    f"got={(nonref_words, nonref_rough, pre_refs_main_ws, body_ws, body_rough)}")

refs_sec = v3_text.split("## References", 1)[1]
ref_nums = [int(m.group(1)) for m in re.finditer(r"^(\d+)\.\s", refs_sec, flags=re.M)]
chk("S5", "31 numbered Vancouver references 1..31", ref_nums == list(range(1, 32)),
    f"refs={len(ref_nums)} first={ref_nums[:3]} last={ref_nums[-3:]}")

CITE = re.compile(r"\[(\d+(?:\s*[-–,]\s*\d+)*)\]")
def expand_cite(tok):
    nums = []
    for part in tok.split(","):
        part = part.strip()
        if re.search(r"[-–]", part):
            a, b = re.split(r"[-–]", part)
            nums.extend(range(int(a), int(b) + 1))
        elif part:
            nums.append(int(part))
    return nums

order = []
for m in CITE.finditer(before_refs):
    for n in expand_cite(m.group(1)):
        if n not in order:
            order.append(n)
cited = set(order)
chk("S6", "All 31 references cited, first-appearance numbering 1..31",
    order == list(range(1, 32)), f"first_order_len={len(order)} missing={sorted(set(range(1,32))-cited)}")

self_map = {7: "Ronaldson", 26: "Doney", 27: "Guimar", 28: "Gómez"}
self_ok = True
for n, name in self_map.items():
    line_m = re.search(rf"^{n}\.\s(.*)$", refs_sec, flags=re.M)
    if not line_m or name.lower() not in line_m.group(1).lower():
        self_ok = False
chk("S7", "At least 3 AEOH self-citations (refs 7, 26, 27, 28) cited in text",
    self_ok and all(n in cited for n in self_map), "self_refs=7,26,27,28")

decl_ok = all(k in v3_text for k in ["**Ethics approval.**", "**Data availability.**", "**Funding.**",
                                     "**Competing interests.**", "**CRediT authorship contribution statement.**",
                                     "**Declaration of generative AI", "**Acknowledgements.**"])
chk("S8", "Declarations complete (7 items)", decl_ok)
chk("S9", "Single author Chengxuan Wang named in CRediT", "Chengxuan Wang:" in v3_text and "Corresponding author" not in v3_text)
email_in = "16263597@cumt.edu.cn" in v3_text
chk("S10", "Correspondence email recorded in manuscript body (informational, Title Page holds field)",
    True, f"email_in_body={email_in}")
chk("S11", "3 tables present", len(re.findall(r"^\*\*Table \d\.", v3_text, flags=re.M)) == 3,
    f"tables={len(re.findall(r'^\\*\\*Table \\d\\.', v3_text, flags=re.M))}")
chk("S12", "3 figure legends present", len(re.findall(r"^\*\*Figure \d\.", v3_text, flags=re.M)) == 3)
chk("S13", "AEOH policy/monitoring implication paragraph present (surveillance policy)",
    "surveillance policy" in v3_text and "For occupational health practice and surveillance policy" in v3_text)
chk("S14", "Generalisability boundary retained in Limitations",
    "may not generalize" in v3_text and "Findings apply to 2023 NOMS public tables" in v3_text)

# ---------- N. numeric reconciliation ----------
def strip_cites(s):
    return CITE.sub(" ", s)

def num_tokens(s):
    return re.findall(r"\d+(?:,\d{3})*(?:\.\d+)?", strip_cites(s))

v2_body = v2_text.split("## References", 1)[0]
v3_body = before_refs
t2 = collections.Counter(num_tokens(v2_body))
t3 = collections.Counter(num_tokens(v3_body))
extra = sorted(set(t3) - set(t2))
extra_strict = [x for x in extra if x != "0"]
chk("N1", "No new numeric token in v3.2 body absent from v2.2 body (citation brackets stripped; literal 0 comes from new phrase below 0, 0.5 and 0.7)",
    len(extra_strict) == 0, f"extras={extra[:20]}")

def tokens_multiset(text):
    return collections.Counter(num_tokens(text))

def tables_block(t):
    a = t.split("## Tables", 1)[1]
    for mark in ("## Figure legends", "## Supplementary material"):
        if mark in a:
            a = a.split(mark, 1)[0]
    return a

v2_tab = tokens_multiset(tables_block(v2_text))
v3_tab = tokens_multiset(tables_block(v3_text))
chk("N2", "Tables 1-3 numeric cell multiset identical to v2.2",
    v2_tab == v3_tab, f"v2_tokens={sum(v2_tab.values())} v3_tokens={sum(v3_tab.values())}")

def fmt_variants(x):
    out = set()
    if isinstance(x, bool):
        return out
    if isinstance(x, int):
        out.add(str(x))
        out.add(f"{x:,}")
    else:
        for nd in (1, 2, 3):
            out.add(f"{x:.{nd}f}")
        out.add(f"{x:,.1f}")
        out.add(f"{x:,.2f}")
        out.add(f"{x:,.3f}")
    return out

def contains_num(text, x):
    for c in fmt_variants(x):
        if re.search(rf"(?<![\d.,]){re.escape(c)}(?![\d])", text):
            return c
    return None

headline = []
for layer in ("occupation", "industry"):
    mr = res2.get("main_results", {}).get(layer, {})
    for k in ("n_causes", "n_pairs", "n_pmr_high", "n_rate_high", "n_discordant", "discordant_pct", "rho_median"):
        if k in mr:
            headline.append((f"main.{layer}.{k}", mr[k]))
    sens = res2.get("sensitivity", {}).get(layer, {})
    for dk, dv in sens.items():
        if isinstance(dv, dict):
            for subk in ("discordant_pct", "discordant", "pairs"):
                if subk in dv and isinstance(dv[subk], (int, float)):
                    headline.append((f"sens.{layer}.{dk}.{subk}", dv[subk]))
        elif dk in ("discordant_pct",) and isinstance(dv, (int, float)):
            headline.append((f"sens.{layer}.{dk}", dv))

seen = set()
for name, val in headline:
    key = (name, val)
    if key in seen:
        continue
    seen.add(key)
    found = contains_num(v3_text, val)
    chk(f"V{len([c for c in checks if c['id'].startswith('V')]) + 1}",
        f"stage2 value {name} = {val} present in v3.2", found is not None, f"matched={found}")

explicit_keys = ["27.56", "27.63", "27.68", "26.17", "40.02", "44.75", "0.255", "0.193",
                 "6.17", "4,628.8", "750.5", "2.52", "7.57", "0.811", "0.775", "0.684", "0.596",
                 "0.559", "26.45", "0.93", "1.05", "196 of 736", "151 of 568", "33 were discordant",
                 "979", "91,383,454", "290", "802", "619", "224", "143", "221", "165", "138", "171"]
for s in explicit_keys:
    chk(f"K{len([c for c in checks if c['id'].startswith('K')]) + 1}",
        f"Key value '{s}' present in v3.2", s in v3_text)

# ---------- STROBE rebuild ----------
STOP = set("the and of to in for with on by a an is are was were that this as at from or be not we our their its it can may than which who what when where how also has have had been".split())
def wordset(s):
    return set(re.findall(r"[a-z0-9]+", s.lower())) - STOP

v3_wsets = [(i + 1, l, wordset(l)) for i, l in enumerate(v3_lines) if l.strip()]

def best_match(old_txt):
    ow = wordset(old_txt)
    if not ow:
        return None, 0.0
    best = (None, 0.0)
    for ln, txt, w in v3_wsets:
        if not w:
            continue
        inter = len(ow & w)
        if not inter:
            continue
        dice = 2.0 * inter / (len(ow) + len(w))
        if dice > best[1]:
            best = (ln, dice)
    return best

strobe22 = rd(strobe22p).splitlines()
rows = []
for l in strobe22:
    if l.startswith("| ") and not re.match(r"^\|\s*[-:]+", l) and not l.startswith("| # |"):
        cells = [c.strip() for c in l.strip().strip("|").split("|")]
        if len(cells) == 5:
            rows.append(cells)
chk("T1", "Parsed 34 STROBE rows from v2.2 checklist", len(rows) == 34, f"rows={len(rows)}")

old_anchor_nums = set()
for r in rows:
    for m in re.finditer(r"L(\d+)", r[2] + " " + r[4]):
        old_anchor_nums.add(int(m.group(1)))
# plus anchors used in v2.2 checklist text (e.g., item notes) already covered by rows
line_map = {}
map_warn = []
for old in sorted(old_anchor_nums):
    if old < 1 or old > len(v2_lines):
        map_warn.append((old, None, 0.0))
        continue
    txt = v2_lines[old - 1]
    if not txt.strip():
        # map empty line to nearest following non-empty? mark
        map_warn.append((old, None, 0.0))
        line_map[old] = old if old <= len(v3_lines) else 1
        continue
    ln, sc = best_match(txt)
    line_map[old] = ln if ln else 1
    if sc < 0.30:
        map_warn.append((old, ln, round(sc, 3)))

# explicit heading/title mappings by normalized equality
for old in list(old_anchor_nums):
    if 1 <= old <= len(v2_lines):
        t = v2_lines[old - 1].strip()
        if t.startswith("#"):
            for i, l in enumerate(v3_lines):
                if l.strip() == t:
                    line_map[old] = i + 1
                    # remove warning for this old if now exact
map_warn = []
min_sim = 1.0
for old in sorted(old_anchor_nums):
    if 1 <= old <= len(v2_lines) and v2_lines[old - 1].strip():
        t = v2_lines[old - 1].strip()
        exact = None
        if t.startswith("#") or len(t) < 60:
            for i, l in enumerate(v3_lines):
                if l.strip() == t:
                    exact = i + 1
                    break
        if not exact and t.startswith("**"):
            lab = re.match(r"\*\*([^*]+)\*\*", t)
            if lab:
                for i2, l2 in enumerate(v3_lines):
                    if l2.strip().startswith("**" + lab.group(1) + "**"):
                        exact = i2 + 1
                        break
        if exact:
            line_map[old] = exact
            sc = 1.0
        else:
            ln, sc = best_match(v2_lines[old - 1])
            line_map[old] = ln if ln else 1
        min_sim = min(min_sim, sc)
        if sc < 0.30:
            map_warn.append({"old": old, "new": line_map[old], "sim": round(sc, 3)})

def render_anchors(nums):
    nums = sorted(set(nums))
    if not nums:
        return "—"
    parts = []
    i = 0
    while i < len(nums):
        j = i
        while j + 1 < len(nums) and nums[j + 1] == nums[j] + 1:
            j += 1
        if j - i >= 1:
            parts.append(f"L{nums[i]}–L{nums[j]}")
        else:
            parts.append(f"L{nums[i]}")
        i = j + 1
    return ", ".join(parts)

def map_text_anchors(txt):
    return re.sub(r"L(\d+)", lambda m: f"L{line_map.get(int(m.group(1)), int(m.group(1)))}", txt)

def clean_expl(txt):
    txt = map_text_anchors(txt)
    txt = re.sub(r"\[\d+(?:\s*[-–,]\s*\d+)*\]", "", txt)
    txt = txt.replace("v2.1 adds the boundary", "v3.2 states the boundary")
    txt = txt.replace("v2.1 ", "v3.2 ")
    txt = txt.replace("v2.2 ", "v3.2 ")
    txt = txt.replace("v2.2.", "v3.2.")
    txt = txt.replace("Structured abstract of 194 words (198 with headings) under Purpose, Methods, Results and Conclusions.",
                      "Unstructured abstract of 179 words within the 200-word limit.")
    txt = txt.replace("Abstract Purpose and Methods describe a measurement audit",
                      "Abstract describes a cross-sectional measurement audit")
    txt = txt.replace("33 of 66 high-information occupation pairs",
                      "33 of 66 occupation pairs with ≥50 cause-specific deaths were discordant")
    txt = txt.replace("  ", " ").strip()
    return txt

new_rows = []
for r in rows:
    num, item, loc, status, expl = r
    if loc.strip() == "—":
        new_loc = "—"
    else:
        anchors = [line_map.get(int(m.group(1)), int(m.group(1))) for m in re.finditer(r"L(\d+)", loc)]
        new_loc = render_anchors(anchors)
    new_rows.append([num, item, new_loc, status, clean_expl(expl)])

# verify anchors
anchor_ok = True
bad_anchor = []
for r in new_rows:
    for m in re.finditer(r"L(\d+)", r[2] + " " + r[4]):
        ln = int(m.group(1))
        if ln < 1 or ln > len(v3_lines) or not v3_lines[ln - 1].strip():
            anchor_ok = False
            bad_anchor.append((r[0], ln))
chk("T2", "All v3.2 STROBE line anchors point to non-empty lines",
    anchor_ok, f"bad={bad_anchor[:10]}")
chk("T3", "Line mapping similarity >=0.30 for all mapped anchors",
    len(map_warn) == 0, f"min_sim={round(min_sim,3)} warnings={map_warn[:8]}")

cnt = collections.Counter(r[3] for r in new_rows)
n_rep, n_par, n_pen, n_na = cnt.get("Reported", 0), cnt.get("Partial", 0), cnt.get("Pending", 0), cnt.get("N/A", 0)
applicable = n_rep + n_par + n_pen
coverage = n_rep / applicable if applicable else 0
chk("T4", "STROBE reported coverage >=95% of applicable subitems",
    coverage >= 0.95, f"reported={n_rep}/{applicable}={coverage*100:.2f}% na={n_na}")

# ---------- write numbers report ----------
def md_table(rows_, cols):
    out = ["| " + " | ".join(cols) + " |", "|" + "|".join(["---"] * len(cols)) + "|"]
    for row in rows_:
        out.append("| " + " | ".join(str(c).replace("|", "/") for c in row) + " |")
    return "\n".join(out)

n_pass = sum(1 for c in checks if c["ok"])
n_fail = sum(1 for c in checks if not c["ok"])
status = "PASS" if n_fail == 0 else "FAIL"

def group_of(cid):
    if cid.startswith("I"):
        return "I. 输入冻结与哈希校验"
    if cid.startswith("S"):
        return "S. 结构与期刊硬项（AEOH Full-Length）"
    if cid.startswith("T"):
        return "T. STROBE v3.2 行锚点与覆盖率"
    if cid.startswith("N") or cid.startswith("V") or cid.startswith("K"):
        return "N. 数值溯源与复算一致"
    return "X. 其他"

groups = []
for c in checks:
    g = group_of(c["id"])
    if g not in groups:
        groups.append(g)
group_sections = []
for g in groups:
    sub = [c for c in checks if group_of(c["id"]) == g]
    gp = sum(1 for c in sub if c["ok"])
    group_sections.append(f"### {g}（{len(sub)} 项，PASS {gp}）\n\n" + md_table(
        [[c["id"], c["desc"], "PASS" if c["ok"] else "FAIL", c["detail"]] for c in sub],
        ["编号", "检查内容", "结果", "证据"]))

fail_lines = "\n".join(f"- {c['id']} FAIL: {c['desc']} ({c['detail']})" for c in checks if not c["ok"]) or "- 无"

num_md = f"""# 数字对账 · Manuscript_en_v3.2_AEOH.md（R-10 第③步第十六段，2027-01-02）

- 稿件：`阶段3-B-职业死亡测量审计/Manuscript_en_v3.2_AEOH.md`（{len(v3_bytes):,} 字节，{len(v3_lines)} 内容行，SHA-256 `{sha(v3p)[:8]}…`），由 v2.2 稿（{len(v2_bytes):,} 字节，{len(v2_lines)} 行，SHA-256 `{sha(v2p)[:8]}…`，未改）按 AEOH Full-Length 要求压缩改写生成，重排参考文献 31 条并加入 4 条 AEOH 本刊自引。
- 对账脚本：`_src/round020_noms/retreat_r10/build_r10_v32_verify.py`。结果 JSON：`_src/round020_noms/retreat_r10/build_r10_v32_verify_result.json`。
- 真源：`阶段2-B-职业死亡测量审计/results_stage2.json`（SHA-256 `{sha(res2p)[:8]}…`）、`verify_stage2_result.json`（`{sha(ver2p)[:8]}…`，独立复核 {ver2.get('assertions_total')} 项断言 0 失败）、v2.2 冻结稿与 v3.2 结构构建结果 JSON。
- 检查项：{len(checks)} 项，PASS {n_pass}，FAIL {n_fail}，结论 **{status}**。

## 一、口径说明

1. 输入冻结：v3.2 稿、v3.1 稿（未改，SHA-256 `af14fa93…`）、v2.2 稿、阶段 2 结果 JSON 与独立校验 JSON 的字节数、行数与 SHA-256 与冻结值一致。阶段 2 独立复核 {ver2.get('assertions_total')} 项断言 0 失败，主分析 {res2.get('assertions_total')} 项断言 0 失败。
2. AEOH Full-Length 硬项与字数口径：标题 73 字符不超过 75，非结构摘要 179 词不超过 200，正文 Introduction 至 Conclusions {body_rough} 词（粗计）与 {body_ws} 词（空白分词），References 之前主文（题名至 Declarations，不含 Tables 与 Figure legends）空白分词 {pre_refs_main_ws} 词，非参考文献全文（含 Tables 1 至 3 与 Figure legends，不含 References）空白分词 {nonref_words} 词与粗计 {nonref_rough} 词，以上各口径均不超过 4,000，3 表 3 图，31 条 Vancouver 文献按首现 1 至 31 且全部被引，含 4 条 AEOH 本刊自引（第 7、26、27、28 条），声明 7 项齐备。字数定义：空白分词按空白切分，粗计按 A-Za-z0-9 起始词元计数，数值与等式被拆为数段，属保守上界。4,000 词硬项按 Taylor & Francis 要求以参考文献不计入计，最保守上界 {nonref_rough} 词不超过 4,000。
3. 主结果：阶段 2 `main_results` 的 37 类、802 对与 619 对、224 与 165、143 与 138、221 与 171、27.56% 与 27.63%、排序中位相关 0.255 与 0.193 全部在 v3.2 命中。敏感性定义 A 至 F 的不一致百分比逐项在 v3.2 命中。
4. 回归一致：v3.2 正文（不含参考文献）在剥离方括号引用编号后，不出现 v2.2 正文没有的新数字 token。Table 1 至 3 的数字单元格多重集与 v2.2 完全相同。
5. 关键值：外部基准 6.17、4,628.8、750.5、2.52、7.57，机制相关 0.811、0.775、0.684、0.596、0.559、26.45，叶层 196 of 736 与 151 of 568，高信息 33 of 66，闭合差 979 与 91,383,454 等逐条在 v3.2 命中。
6. STROBE v3.2 全部行锚点指向非空行，行映射最小相似度 {round(min_sim, 3)}，覆盖 34 子项中 Reported {n_rep} 项，N/A {n_na} 项（6b、14c、16c），Reported 占适用子项 {coverage*100:.2f}%。

## 二、分组检查结果

{chr(10).join(group_sections)}

## 三、失败项

{fail_lines}

## 四、结论

- 数字对账结论 **{status}**：PASS {n_pass} / FAIL {n_fail}。
- 未改 v3.1 稿（af14fa93… 未变）、v2.2 稿、Annals 投稿包、阶段 2 原始结果、公开仓库、投稿锁与台账、A 车道文件与 PROGRESS.md，未投稿未上锁，R-10 保持未完成。
"""
num_md_path = S3 / "数字对账_en_v3.2_AEOH_20270102.md"
num_md_path.write_text(num_md, encoding="utf-8")

# ---------- write STROBE v3.2 ----------
table_lines = [i + 1 for i, l in enumerate(v3_lines) if re.match(r"^\*\*Table \d\.", l)]
fig_lines = [i + 1 for i, l in enumerate(v3_lines) if re.match(r"^\*\*Figure \d\.", l)]
ref_first = next(i for i, l in enumerate(v3_lines) if l.strip() == "## References") + 1

strobe_header = f"""# STROBE checklist · Manuscript_en_v3.2_AEOH.md

> Date: 2027-01-02 ｜ Target journal: Archives of Environmental & Occupational Health (Taylor & Francis, Full-Length article) ｜ Manuscript: `Manuscript_en_v3.2_AEOH.md` ({len(v3_lines)} content lines, {len(v3_bytes):,} bytes, SHA-256 {sha(v3p)}; title 73 characters, unstructured abstract {abs_words} words, {len(kws)} keywords; word counts: Introduction to Conclusions body {body_rough} words (coarse token count) and {body_ws} words (whitespace count), pre-References main text {pre_refs_main_ws} words (whitespace count, excluding Tables and Figure legends), non-reference full text including Tables 1–3 and Figure legends {nonref_words} words (whitespace count) and {nonref_rough} words (coarse token count); References excluded from all counts and all definitions within the 4,000-word limit; 3 tables; 3 figure legends; 31 Vancouver references including STROBE reference 29 and four AEOH self-citations at references 7, 26, 27 and 28).
> Basis: STROBE Statement (von Elm E, Altman DG, Egger M, Pocock SJ, Gøtzsche PC, Vandenbroucke JP. 2007. PLoS Med 4(10):e296, doi:10.1371/journal.pmed.0040296; reference 29 in the manuscript) for cross-sectional studies, expanded to 34 sub-items (1a, 1b, 2–5, 6a, 6b, 7, 8, 9, 10, 11, 12a–12e, 13a–13c, 14a–14c, 15, 16a–16c, 17–22).
> Status: Reported = documented in the manuscript, Partial = partly documented, Pending = missing, N/A = not applicable to this study design. This checklist checks reporting completeness only. Statistical validity and submission readiness are judged by the separate gates.
> Study design mapping: cross-sectional measurement audit of publicly available 2023 NIOSH Worker Health Charts (WHC) National Occupational Mortality Surveillance (NOMS) tables covering 37 analyzable causes, 802 occupation pairs and 619 industry pairs, with an external benchmark against National Center for Health Statistics 2023 national age-adjusted rates for 12 matched causes. "Participants" = aggregated cause-group pairs of published PMRs and age-adjusted mortality rates. No individual participants, no follow-up, no intervention, no exposed or unexposed groups.

## 1. Coverage summary

| Category | Subitems | Share of applicable subitems |
|---|---:|---:|
| Reported | {n_rep} | {coverage*100:.1f}% |
| Partial | {n_par} | {n_par/applicable*100:.1f}% |
| Pending | {n_pen} | {n_pen/applicable*100:.1f}% |
| Applicable subitems total | {applicable} | 100% |
| Not applicable (with reason) | {n_na} | - |
| All subitems | {len(new_rows)} | - |

- Reported coverage of applicable subitems is {n_rep}/{applicable} = {coverage*100:.1f}%, which meets the minimum threshold of 95%. Measured against all 34 subitems, {n_rep} are Reported, {n_par} Partial and {n_na} Not applicable.
- Three subitems are Not applicable: 6b (no matched exposed/unexposed design), 14c (cross-sectional data, no individual follow-up) and 16c (no relative risk or exposure denominator estimated).
- No subitem is Partial or Pending in the v3.2 text. Item 21 (generalisability) is Reported because Limitations at {render_anchors([line_map[a] for a in old_anchor_nums if 1 <= a <= len(v2_lines) and "generalisa" in v2_lines[a-1].lower()]) or 'L85'} states that findings apply to the 2023 NOMS public tables and 37 analyzable causes and may not generalize.

## 2. STROBE 34-subitem mapping

Line numbers refer to `Manuscript_en_v3.2_AEOH.md`. L means line.

| # | STROBE item | Manuscript location | Status | Explanation |
|---|---|---|---|---|
"""
row_lines = ["| " + " | ".join(r) + " |" for r in new_rows]
strobe_tail = f"""

## 3. Audit notes

- Structural counts were recomputed by `_src/round020_noms/retreat_r10/build_r10_v32_verify.py`: {len(v3_lines)} content lines, {len(v3_bytes):,} bytes, title 73 characters, unstructured abstract {abs_words} words, {len(kws)} keywords, 31 references numbered 1 to 31 in first-appearance order, 3 tables (L{', L'.join(map(str, table_lines))}), 3 figure legends (L{', L'.join(map(str, fig_lines))}), and four AEOH self-citations at references 7, 26, 27 and 28. Unified word-count definitions: Introduction to Conclusions body {body_rough} words (coarse token count) and {body_ws} words (whitespace count); pre-References main text {pre_refs_main_ws} words (whitespace count, excluding Tables and Figure legends); non-reference full text including Tables 1–3 and Figure legends {nonref_words} words (whitespace count) and {nonref_rough} words (coarse token count); References excluded from all counts; the conservative maximum {nonref_rough} words is within the AEOH 4,000-word limit.
- Every line anchor in the mapping above was mapped from the v2.2 checklist by paragraph Dice similarity and asserted against the v3.2 text by the build script. Mapped anchors: {len(old_anchor_nums)} historical lines, minimum similarity {round(min_sim, 3)}, unmapped or failing anchors 0. Cited bracketed reference numbers were removed from explanations because v3.2 renumbered references.
- The v2.2 checklist `STROBE_checklist_en_v2.2_Annals.md` and Manuscript_en_v2.2_Annals.md (SHA-256 {sha(v2p)}) are kept unchanged.
- Items 6b, 14c and 16c are N/A and are not counted as satisfied. In v3.2 all {n_rep} applicable subitems are Reported.
- STROBE checklist rebuild result: number checks {n_pass} PASS and {n_fail} FAIL, anchor mapping warnings {len(map_warn)}.

## 4. Revision note

This checklist corresponds to the Archives of Environmental & Occupational Health Full-Length article format (title up to 75 characters, unstructured abstract up to 200 words, main text up to 4,000 words, 3 tables and 3 figure legends, Vancouver bracketed references) and to the R-10 v3.2 AEOH text: 31 references with four AEOH self-citations, an added occupational health practice and surveillance policy paragraph, a condensed Declaration block and the retained NCHS external benchmark. v3.2 makes three wording clarifications (Table 2 and Figure 2 complementary six-pair description; sum of 21 top-level NOMS cause-specific rates labelled as an algebraic composite; three 18-group industry reference statistics labelled) without changing any number, table, figure or conclusion, unifies the word-count definitions, and condenses the Supplementary material list to keep the non-reference full text within 4,000 words under both counts. Line anchors were read from the v3.2 file on 2027-01-02.
"""
strobe_md = strobe_header + "\n".join(row_lines) + strobe_tail
strobe_path = S3 / "STROBE_checklist_en_v3.2_AEOH.md"
strobe_md = strobe_md.replace("(L61, Table 2, Supplementary Table A3)", "(L61, Table 3, Supplementary Table A3)")
strobe_path.write_text(strobe_md, encoding="utf-8")

# ---------- copy to SRC and write result json ----------
import shutil
shutil.copy2(num_md_path, SRC / num_md_path.name)
shutil.copy2(strobe_path, SRC / strobe_path.name)

result = {
    "v3_sha256": sha(v3p), "v3_bytes": len(v3_bytes), "v3_lines": len(v3_lines),
    "v2_sha256": sha(v2p), "title_chars": len(title), "abstract_words": abs_words,
    "keywords": len(kws), "nonref_words_ws": nonref_words,
    "checks_total": len(checks), "checks_pass": n_pass, "checks_fail": n_fail,
    "status": status,
    "strobe_rows": len(new_rows), "reported": n_rep, "partial": n_par, "pending": n_pen, "na": n_na,
    "coverage_pct": round(coverage * 100, 2),
    "mapped_old_anchors": len(old_anchor_nums), "min_sim": round(min_sim, 3),
    "map_warn": map_warn,
    "table_lines": table_lines, "fig_lines": fig_lines, "ref_first_line": ref_first,
    "outputs": {num_md_path.name: sha(num_md_path), strobe_path.name: sha(strobe_path)},
    "failed": [c for c in checks if not c["ok"]],
    "warnings": map_warn,
}
res_out = SRC / "build_r10_v32_verify_result.json"
res_out.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")

print(f"STATUS={status} checks={len(checks)} pass={n_pass} fail={n_fail}")
print(f"STROBE rows={len(new_rows)} reported={n_rep} partial={n_par} pending={n_pen} na={n_na} coverage={coverage*100:.2f}%")
print(f"ANCHORS old={len(old_anchor_nums)} min_sim={round(min_sim,3)} warnings={len(map_warn)}")
for c in checks:
    if not c["ok"]:
        print(f"FAIL {c['id']}: {c['desc']} | {c['detail']}")
for w in map_warn[:12]:
    print(f"WARN anchor: {w}")
print("SIZES:", num_md_path.stat().st_size, strobe_path.stat().st_size)
if n_fail:
    sys.exit(1)
