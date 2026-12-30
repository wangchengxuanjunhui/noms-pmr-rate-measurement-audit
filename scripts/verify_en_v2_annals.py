# -*- coding: utf-8 -*-
"""Verify Manuscript_en_v2_Annals.md (R-05, Annals of Epidemiology Original Article standard)."""
import hashlib, json, re
from pathlib import Path

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
D = ROOT / "阶段3-B-职业死亡测量审计"
R05 = ROOT / "_src" / "round020_noms" / "retreat_r05"
p = D / "Manuscript_en_v2_Annals.md"
text = p.read_text(encoding="utf-8")
sha = hashlib.sha256(p.read_bytes()).hexdigest()
asserts = []


def ok(cond, msg):
    if not cond:
        raise AssertionError(msg)
    asserts.append(msg)


# structure
for h in ["## Abstract", "## Introduction", "## Methods", "## Results", "## Discussion",
          "## Conclusions", "## Abbreviations", "## Declarations", "## References",
          "## Tables", "## Figure legends", "## Supplementary material"]:
    ok(text.count(h) == 1, f"section once: {h}")
ok("{{" not in text and "@@" not in text, "no unresolved citation placeholders")
ok("Learning Outcomes" not in text and "Clinical Relevance" not in text, "JOEM sections removed")
ok("J Occup Environ Med" not in text and "JOEM" not in text, "JOEM self-citations removed")

# abstract
abs_block = text.split("## Abstract", 1)[1].split("**Keywords:**", 1)[0]
for k in ["Purpose:", "Methods:", "Results:", "Conclusions:"]:
    ok(k in abs_block, f"abstract heading {k}")
abs_words = len(re.sub(r"\*\*", "", abs_block).split())
ok(abs_words <= 200, f"abstract words <= 200 (got {abs_words})")

# body counts
body = "## Introduction\n" + text.split("## Introduction", 1)[1].split("## Abbreviations", 1)[0]
secs = {}
for name in ["Introduction", "Methods", "Results", "Discussion", "Conclusions"]:
    pat = rf"## {name}\n(.*?)(?=\n## |\Z)"
    m = re.search(pat, body, re.S)
    ok(m is not None, f"body section present {name}")
    s = m.group(1)
    s_clean = re.sub(r"\[[0-9,–\-]+\]", " ", s)
    s_clean = re.sub(r"[\*#`]", " ", s_clean)
    secs[name] = len([w for w in s_clean.split() if re.search(r"[A-Za-z0-9]", w)])
total = sum(secs.values())
ok(total <= 3000, f"body words <= 3000 (got {total})")
ok(total >= 2800, f"body words reasonable (got {total})")
ok(secs["Introduction"] >= 300 and secs["Discussion"] >= 450, "substantive intro/discussion")

# refs
refs_block = text.split("## References", 1)[1].split("## Tables", 1)[0]
ref_nums = re.findall(r"^(\d+)\. ", refs_block, re.M)
ok(len(ref_nums) == 27, f"27 references (got {len(ref_nums)})")
ok([int(x) for x in ref_nums] == list(range(1, 28)), "references numbered 1..27")
body_before_refs = text.split("## References", 1)[0]
cited = [int(x) for x in re.findall(r"\[(\d+)(?:[–\-](\d+))?(?:,(\d+))?[^\]]*\]", body_before_refs) for x in [x[0]]]
# robust citation parse
cited_set = set()
for m in re.finditer(r"\[([0-9,–\-]+)\]", body_before_refs):
    for part in m.group(1).split(","):
        if "–" in part or "-" in part:
            sep = "–" if "–" in part else "-"
            a, b = part.split(sep)
            cited_set.update(range(int(a), int(b) + 1))
        else:
            cited_set.add(int(part))
ok(cited_set == set(range(1, 28)), f"all 27 refs cited (got {sorted(cited_set)})")
# first appearance order = 1..27
seen = []
for m in re.finditer(r"\[([0-9,–\-]+)\]", body_before_refs):
    for part in m.group(1).split(","):
        nums = []
        if "–" in part or "-" in part:
            sep = "–" if "–" in part else "-"
            a, b = part.split(sep)
            nums = list(range(int(a), int(b) + 1))
        else:
            nums = [int(part)]
        for n in nums:
            if n not in seen:
                seen.append(n)
ok(seen == list(range(1, 28)), "citation numbers appear in first-use order 1..27")
# Annals self-cites: 5 entries with Ann Epidemiol.
n_ann = refs_block.count("Ann Epidemiol.")
ok(n_ann == 5, f"5 Annals of Epidemiology self-citations (got {n_ann})")
for kw in ["Busey", "Ko Y", "Gebreegziabher", "Giesinger", "Vyas"]:
    ok(kw in refs_block, f"Annals self-cite {kw}")
for kw in ["Kochanek", "Natl Vital Stat Rep", "10.15620/cdc/252471"]:
    ok(kw in refs_block, f"NCHS 2023 external source {kw}")
ok("Rayhall" not in refs_block and "Shi Y" not in refs_block and "Rosenman" not in refs_block
   and "Bovio" not in refs_block and "Heberger" not in refs_block, "5 JOEM self-cites removed")

# key numbers
nums = ["27.56", "27.63", "0.255", "0.193", "221", "171", "802", "619", "224", "143", "165", "138",
        "40.02", "44.75", "4,628.8", "750.5", "6.17", "6.64", "2.52", "7.57", "1.54", "1,423.8", "922.9",
        "0.811", "0.775", "0.684", "0.596", "0.559", "26.45", "2,368,072", "2,116,628", "251,444",
        "166,316,260", "257,699,707", "166,316,253", "91,383,454", "39,335", "38,356", "38,689",
        "979", "30,238", "76,578", "46.1", "45.5–46.7", "1.78", "2.14", "5.62", "6.38", "33", "66",
        "50.0", "26.63", "26.58", "27.68", "26.17", "27.79", "212.9", "170.0"]
for n in nums:
    ok(n in text, f"key number present: {n}")

# external benchmark json consistency
eb = json.loads((R05 / "external_benchmark_nchs_2023.json").read_text(encoding="utf-8"))
ok(eb["all_cause"]["noms_top_level_21_sum"] == 4628.8, "json top sum")
ok(eb["all_cause"]["ratio_age_adjusted"] == 6.17, "json all-cause ratio")
ok(eb["median_ratio_12"] == 6.64 and eb["min_ratio"] == 2.52 and eb["max_ratio"] == 7.57, "json matched ratios")
ok(eb["all_cause"]["noms_crude_all_cause"] == 1423.8 and eb["all_cause"]["ratio_crude"] == 1.54, "json crude ratio")
ok(eb["accidents_combined"]["ratio"] == 3.12 and eb["drug_overdose_approx"]["ratio"] == 1.42, "json accidents/drug ratios")
ok(eb["corr_logratio_occupation_discordance"]["spearman"] == -0.303, "json corr occ")
ok(eb["corr_logratio_industry_discordance"]["spearman"] == -0.157, "json corr ind")
ok("−0.30 occupation" in text and "−0.16 industry" in text, "correlations rounded in text")

# tables present
ok("Table 1. PMR and age-adjusted rate classifications" in text, "Table 1")
ok("Table 2. Discordance under alternative classification definitions" in text, "Table 2")
ok("Table 3. Illustrative cause-group pairs" in text, "Table 3")
ok("placeholder" not in text, "no placeholder text")
ok("260 (42.00) (38.18–45.93)" in text, "Table 2 E industry CI exact")
ok("Supplementary Table A9" in text, "A9 cited")
ok(text.count("Supplementary Table A") >= 9, "supplementary tables referenced")

# declarations
for k in ["Ethics approval", "Data availability", "Funding", "Competing interests", "CRediT",
          "Declaration of generative AI", "Abbreviations"]:
    ok(k in text, f"declaration present: {k}")
ok("https://github.com/wangchengxuanjunhui/noms-pmr-rate-measurement-audit" in text, "repo URL")

res = {"file": str(p), "sha256": sha, "bytes": len(p.read_bytes()), "lines": len(text.splitlines()),
       "abstract_words_with_headings": abs_words, "body_words": total, "section_words": secs,
       "n_references": 27, "annals_self_cites": n_ann, "assertions_passed": len(asserts)}
(R05 / "verify_en_v2_annals_result.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(res, ensure_ascii=False))
