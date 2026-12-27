# -*- coding: utf-8 -*-
"""Verify STROBE_checklist_en_v1_JOEM.md against Manuscript_en_v1_JOEM.md, Appendix_en_v1_JOEM.md and Title_Page_JOEM.md."""
import io, json, os, re, hashlib, sys

BASE = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-职业死亡测量审计"
STROBE = os.path.join(BASE, "STROBE_checklist_en_v1_1_JOEM.md")
MS = os.path.join(BASE, "Manuscript_en_v1_JOEM.md")
APP = os.path.join(BASE, "Appendix_en_v1_1_JOEM.md")
TP = os.path.join(BASE, "Title_Page_JOEM.md")
OUT = os.path.join(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round020_noms\a_lane_stage6_20261227\joem_v1_1", "verify_strobe_joem_v1_1.json")

def sha(p):
    h = hashlib.sha256()
    with open(p, "rb") as f:
        for chunk in iter(lambda: f.read(65536), b""):
            h.update(chunk)
    return h.hexdigest()

strobe_text = io.open(STROBE, encoding="utf-8").read()
ms_text = io.open(MS, encoding="utf-8").read()
app_text = io.open(APP, encoding="utf-8").read()
tp_text = io.open(TP, encoding="utf-8").read()
ms_lines = ms_text.splitlines()
app_lines = app_text.splitlines()
tp_lines = tp_text.splitlines()

checks = []
def chk(name, cond, detail=""):
    checks.append({"id": name, "pass": bool(cond), "detail": detail})

def wc(s):
    return len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'’\-–—×−.%/]*|[ρτ]", s))

# 1. file integrity / header facts
chk("file_sha_strobe", True, sha(STROBE))
chk("ms_lines_162", len(ms_lines) == 162, f"lines={len(ms_lines)}")
chk("app_lines_297", len(app_lines) == 297, f"lines={len(app_lines)}")
chk("tp_lines_45", len(tp_lines) == 45, f"lines={len(tp_lines)}")

# references count and key refs
ref_section = ms_text.split("## References", 1)[1].split("## Figure legends", 1)[0]
ref_nums = re.findall(r"(?m)^(\d+)\. ", ref_section)
chk("refs_26", len(ref_nums) == 26 and ref_nums == [str(i) for i in range(1, 27)], f"count={len(ref_nums)}")
chk("strobe_is_ref25", "von Elm E" in ref_section and "25. von Elm E" in ref_section, "")
chk("wilson_is_ref26", "26. Wilson EB" in ref_section, "")
joem_refs = [int(n) for n, line in zip(ref_nums, [l for l in ref_section.splitlines() if re.match(r"^\d+\. ", l)]) if "J Occup Environ Med" in line]
chk("joem_selfcites_11_21_24", joem_refs == [11, 21, 22, 23, 24], f"joem_refs={joem_refs}")
chk("no_joh_refs", "J Occup Health" not in ref_section, "")

# 2. parse table rows
item_order = ["1a","1b","2","3","4","5","6a","6b","7","8","9","10","11","12a","12b","12c","12d","12e",
              "13a","13b","13c","14a","14b","14c","15","16a","16b","16c","17","18","19","20","21","22"]
rows = []
for line in strobe_text.splitlines():
    m = re.match(r"^\|\s*([0-9]+[a-e]?)\s*\|", line)
    if m and m.group(1) in item_order:
        parts = [p.strip() for p in line.strip().strip("|").split("|")]
        if len(parts) >= 5:
            rows.append(parts)
chk("row_count_34", len(rows) == 34, f"rows={len(rows)}")
chk("item_order_exact", [r[0] for r in rows] == item_order, f"ids={[r[0] for r in rows]}")
statuses = {r[0]: r[3] for r in rows}
reported = [k for k, v in statuses.items() if v == "Reported"]
na = [k for k, v in statuses.items() if v == "N/A"]
partial = [k for k, v in statuses.items() if v == "Partial"]
pending = [k for k, v in statuses.items() if v == "Pending"]
chk("reported_33", len(reported) == 33, f"reported={len(reported)}")
chk("na_1_6b", na == ["6b"], f"na={na}")
chk("no_partial_pending", not partial and not pending, f"partial={partial} pending={pending}")
chk("summary_text_33_100", "33/33 = 100%" in strobe_text and "33/34 = 97.1%" in strobe_text, "")

# 3. anchor validation: every Lx or Lx–Ly in column 3 must exist in manuscript (or Title Page after 'Title Page');
# rows citing appendix tables must point at existing A1–A8 tokens.
appendix_tokens = set(re.findall(r"Table A\d+(?:\.\d+)?", app_text))
chk("appendix_a1_a8_present", all(f"Table A{i}" in app_text for i in range(1, 9)), "")
bad_anchors = []
for r in rows:
    loc = r[2]
    tp_part = ""
    ms_part = loc
    if "Title Page" in loc:
        tp_part = loc.split("Title Page", 1)[1]
        ms_part = loc.split("Title Page", 1)[0]
    for part, lineset, tag in [(ms_part, ms_lines, "MS"), (tp_part, tp_lines, "TP")]:
        for m in re.finditer(r"L(\d+)(?:\s*[–-]\s*L?(\d+))?", part):
            lo = int(m.group(1)); hi = int(m.group(2)) if m.group(2) else lo
            if hi > len(lineset) or lo < 1:
                bad_anchors.append((r[0], tag, m.group(0)))
    for s in re.findall(r"Table A\d+(?:\.\d+)?", loc):
        if s not in appendix_tokens:
            bad_anchors.append((r[0], "APP", s))
chk("anchors_in_range", not bad_anchors, f"bad={bad_anchors}")

# 4. key content anchors: the cited manuscript range must contain the expected keyword
def lines_in(loc, lineset):
    out = []
    for m in re.finditer(r"L(\d+)(?:\s*[–-]\s*L?(\d+))?", loc):
        lo = int(m.group(1)); hi = int(m.group(2)) if m.group(2) else lo
        out.extend(range(lo, min(hi, len(lineset)) + 1))
    return out

keyword_expect = {
    "1a": "cross-sectional measurement audit", "1b": "27.56", "2": "healthy worker",
    "3": "four descriptive questions", "4": "290", "5": "27 December 2026",
    "6a": "42 cause categories", "7": "Wilson", "8": "Definition B", "9": "prespecified",
    "10": "802 occupation pairs", "11": "Wilson", "12a": "Python 3.14", "12b": "34 leaf",
    "12c": "unmatched", "12d": "aggregate", "12e": "27.68", "13a": "290",
    "13b": "045", "13c": "Table A1", "14a": "Table 1", "14b": "empty",
    "14c": "cross-section", "15": "27.93", "16a": "95% CI", "16b": "42 cause categories",
    "16c": "individual risk", "17": "prespecified seven robustness checks", "18": "33 of 66",
    "19": "Suppression", "20": "measurement audit", "21": "harmonising",
}
missing_kw = []
for r in rows:
    item = r[0]
    if item in ("6b", "22"):
        continue
    kw = keyword_expect[item]
    idxs = lines_in(r[2], ms_lines)
    hay = "\n".join(ms_lines[i-1] for i in idxs)
    if kw.lower() not in hay.lower():
        missing_kw.append((item, kw))
chk("keyword_anchors", not missing_kw, f"missing={missing_kw}")

# item 22: manuscript ethics line + title page declarations
idx22 = lines_in("L37", ms_lines)
hay22 = "\n".join(ms_lines[i-1] for i in idx22).lower()
tp_hay = "\n".join(tp_lines[i-1] for i in lines_in("L21–L41", tp_lines))
chk("item22_ms_ethics", "no ethics approval or consent was required" in hay22, "")
chk("item22_tp_funding", "NONE DECLARED" in tp_hay and "No funding or other support was received" in tp_hay, "")
chk("item22_tp_data_repo", "github.com/wangchengxuanjunhui/noms-pmr-rate-measurement-audit" in tp_hay, "")
chk("item22_tp_ai", "DeepSeek Harness" in tp_hay, "")

# appendix tokens
for i in range(1, 9):
    chk(f"appendix_token_A{i}", f"Table A{i}" in app_text, "")

# 5. counts in header and summary
abstract = ms_text.split("## Abstract", 1)[1].split("**Keywords:**", 1)[0]
chk("abstract_words_133", wc(abstract) == 133, f"wc={wc(abstract)}")
chk("abstract_sections", all(s in abstract for s in ["**Objective:**", "**Methods:**", "**Results:**", "**Conclusions:**"]), "")
learning = ms_text.split("## Learning Outcomes", 1)[1].split("## Introduction", 1)[0]
chk("learning_outcomes_3_bullets", len(re.findall(r"(?m)^- ", learning)) == 3, "")
kw_line = [l for l in ms_lines if l.startswith("**Keywords:**")][0]
chk("keywords_6", len([k for k in kw_line.split("**Keywords:**",1)[1].split(";") if k.strip()]) == 6, "")
chk("header_lines_162", "162 lines" in strobe_text, "")
chk("header_words_4079", "4,079 main-text words" in strobe_text, "")
chk("header_abstract_133", "133-word structured abstract" in strobe_text, "")
chk("header_refs_26", "26 references" in strobe_text, "")
chk("header_a1_a8", "A1–A8" in strobe_text, "")
chk("header_title_page", "Title_Page_JOEM.md" in strobe_text, "")
chk("verification_basis", "line anchors read from `Manuscript_en_v1_JOEM.md` (162 lines)" in strobe_text and "Title_Page_JOEM.md` (45 lines)" in strobe_text, "")
chk("sdc1_reference", "SDC 1" in strobe_text and "see Checklist, SDC 1" in ms_text, "")


# 6. v1.1 provenance checks
chk("strobe_refs_v1_1_appendix", strobe_text.count("Appendix_en_v1_1_JOEM.md") == 3 and "Appendix_en_v1_JOEM.md`" not in strobe_text.replace("Appendix_en_v1_1_JOEM.md`", ""), f"count={strobe_text.count('Appendix_en_v1_1_JOEM.md')}")
chk("appendix_no_internal_path", "阶段" not in app_text and "results_stage2" not in app_text and "verify_stage2" not in app_text, "")
chk("v1_appendix_hash_unchanged", sha(os.path.join(BASE, "Appendix_en_v1_JOEM.md")) == "56bf7fba1e347da6761c854abd2366cb2d34ca8b0c752884e5f2ac2af014d205", "")
chk("v1_strobe_hash_unchanged", sha(os.path.join(BASE, "STROBE_checklist_en_v1_JOEM.md")) == "aae071e485eca5e1ca2b66b0089f1f94302792afeccc7a76c34231b25ee91c57", "")
failed = [c for c in checks if not c["pass"]]
result = {
    "file": STROBE,
    "sha256": sha(STROBE),
    "manuscript_sha256": sha(MS),
    "appendix_sha256": sha(APP),
    "title_page_sha256": sha(TP),
    "checks_total": len(checks),
    "checks_failed": len(failed),
    "passed": len(failed) == 0,
    "checks": checks,
}
os.makedirs(os.path.dirname(OUT), exist_ok=True)
with io.open(OUT, "w", encoding="utf-8") as f:
    json.dump(result, f, ensure_ascii=False, indent=1)
print(f"checks={len(checks)} failed={len(failed)} passed={len(failed)==0}")
for c in failed:
    print("FAIL", c["id"], c["detail"])
sys.exit(0 if not failed else 1)

