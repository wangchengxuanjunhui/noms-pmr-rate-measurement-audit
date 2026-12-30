# -*- coding: utf-8 -*-
"""Verify Manuscript_en_v2.1_Annals.md (R-05, Annals of Epidemiology standard).

Checks: structure, journal limits (<=3,000 words; abstract <=200 words; 6 display items;
27 Vancouver refs with 5 Annals self-citations), accepted P1/P2 revisions implemented,
old wording cleared, and linkage to the frozen v2 hash.
"""
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
D = ROOT / "阶段3-B-职业死亡测量审计"
R05 = ROOT / "_src" / "round020_noms" / "retreat_r05"
P2 = D / "Manuscript_en_v2_Annals.md"
P = D / "Manuscript_en_v2.1_Annals.md"
H_V2 = "4cec157d14aace8431df5e17bca8b437bcd8c67b19a18f64ffbc0db3cfe352c1"
asserts = []


def ok(cond, msg):
    if not cond:
        raise AssertionError(msg)
    asserts.append(msg)


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


text = P.read_text(encoding="utf-8")
sha21 = sha(P)
ok(sha(P2) == H_V2, "v2 manuscript unchanged (SHA-256 4cec157d...)")

# structure
for h in ["## Abstract", "## Introduction", "## Methods", "## Results", "## Discussion",
          "## Conclusions", "## Abbreviations", "## Declarations", "## References",
          "## Tables", "## Figure legends", "## Supplementary material"]:
    ok(text.count(h) == 1, f"section once: {h}")
ok("{{" not in text and "@@" not in text, "no unresolved citation placeholders")
ok("Learning Outcomes" not in text and "Clinical Relevance" not in text, "JOEM sections removed")
ok("J Occup Environ Med" not in text and "JOEM" not in text, "JOEM self-citations removed")
ok("placeholder" not in text and "TODO" not in text and "TBD" not in text, "no unfinished markers")

# abstract
abs_block = text.split("## Abstract", 1)[1].split("**Keywords:**", 1)[0]
for k in ["Purpose:", "Methods:", "Results:", "Conclusions:"]:
    ok(k in abs_block, f"abstract heading {k}")
abs_wo = len(re.sub(r"\*\*(Purpose|Methods|Results|Conclusions):\*\*", "", abs_block).split())
abs_wl = len(abs_block.split())
ok(abs_wo == 194 and abs_wl == 198, f"abstract words 194 without labels / 198 with labels (got {abs_wo}/{abs_wl})")
ok(abs_wl <= 200, "abstract words <= 200 with labels")

# body counts (same convention as v2 check_numbers)
body_sec = "## Introduction\n" + text.split("## Introduction", 1)[1].split("## Abbreviations", 1)[0]
secs = {}
for name in ["Introduction", "Methods", "Results", "Discussion", "Conclusions"]:
    m = re.search(rf"## {name}\n(.*?)(?=\n## |\Z)", body_sec, re.S)
    ok(m is not None, f"body section present {name}")
    s = m.group(1)
    s_clean = re.sub(r"\[[0-9,–\-]+\]", " ", s)
    s_clean = re.sub(r"[\*#`]", " ", s_clean)
    secs[name] = len([w for w in s_clean.split() if re.search(r"[A-Za-z0-9]", w)])
total = sum(secs.values())
ok(secs == {"Introduction": 406, "Methods": 881, "Results": 1013, "Discussion": 625, "Conclusions": 72},
   f"section words match build (got {secs})")
ok(total == 2997 and total <= 3000, f"body words 2,997 <= 3,000 (got {total})")
ok(3000 - total == 3, "headroom to 3,000 limit is 3 words")

# refs
refs_block = text.split("## References", 1)[1].split("## Tables", 1)[0]
ref_nums = [int(m.group(1)) for m in re.finditer(r"^(\d+)\. ", refs_block, re.M)]
ok(ref_nums == list(range(1, 28)), "27 references numbered 1..27")
body_before_refs = text.split("## References", 1)[0]
cited_set = set()
seen = []
for m in re.finditer(r"\[([0-9,–\-]+)\]", body_before_refs):
    for part in m.group(1).split(","):
        if "–" in part or "-" in part:
            sep = "–" if "–" in part else "-"
            a, b = part.split(sep)
            nums = list(range(int(a), int(b) + 1))
        else:
            nums = [int(part)]
        for n in nums:
            cited_set.add(n)
            if n not in seen:
                seen.append(n)
ok(cited_set == set(range(1, 28)), "all 27 refs cited")
ok(seen == list(range(1, 28)), "citation numbers appear in first-use order 1..27")
n_ann = refs_block.count("Ann Epidemiol.")
ok(n_ann == 5, f"5 Annals of Epidemiology self-citations (got {n_ann})")
for kw in ["Busey", "Ko Y", "Gebreegziabher", "Giesinger", "Vyas"]:
    ok(kw in refs_block, f"Annals self-cite {kw}")
for kw in ["Kochanek", "Natl Vital Stat Rep", "10.15620/cdc/252471"]:
    ok(kw in refs_block, f"NCHS 2023 external source {kw}")
ok("Rayhall" not in refs_block and "Shi Y" not in refs_block and "Rosenman" not in refs_block
   and "Bovio" not in refs_block and "Heberger" not in refs_block, "5 JOEM self-cites removed")

# display items and supplementary
n_tables = len(re.findall(r"\*\*Table \d\.", text))
n_figs = len(re.findall(r"\*\*Figure \d\.", text))
ok(n_tables == 3 and n_figs == 3, "3 tables + 3 figures = 6 display items")
ok(all(f"Supplementary Table A{i}" in text for i in range(1, 10)), "Supplementary Tables A1 through A9 all cited")
ok("Table 1. PMR and age-adjusted rate classifications" in text, "Table 1 title")
ok("Table 2. Discordance under alternative classification definitions" in text, "Table 2 title")
ok("Table 3. Illustrative cause-group pairs" in text, "Table 3 title")
ok("260 (42.00) (38.18–45.93)" in text, "Table 2 E industry CI exact")

# key numbers and new values
for n in ["27.56", "27.63", "0.255", "0.193", "221", "171", "802", "619", "224", "143", "165", "138",
          "40.02", "44.75", "4,628.8", "750.5", "6.17", "6.64", "2.52", "7.57", "1.54", "1,423.8", "922.9",
          "0.811", "0.775", "0.684", "0.596", "0.559", "26.45", "2,368,072", "2,116,628", "251,444",
          "166,316,260", "257,699,707", "166,316,253", "91,383,454", "39,335", "38,356", "38,689",
          "979", "30,238", "76,578", "46.1", "45.5–46.7", "1.78", "2.14", "5.62", "6.38", "33", "66",
          "50.0", "26.63", "26.58", "27.68", "26.17", "27.79", "212.9", "170.0", "736", "568", "0.93", "1.05"]:
    ok(n in text, f"key number present: {n}")
ok(round(196 / 736 * 100, 2) == 26.63, "196/736 = 26.63%")
ok(round(151 / 568 * 100, 2) == 26.58, "151/568 = 26.58%")
ok(round(27.56 - 26.63, 2) == 0.93 and round(27.63 - 26.58, 2) == 1.05, "layer discordance changes 0.93 and 1.05 points")

# accepted P1/P2 revisions present
must_present = [
    "covering 37 analyzable causes",
    "NOMS rate levels are 2.5 to 7.6 times national rates for matched causes",
    "A crude PMR is the proportion of deaths",
    "NOMS publishes an age-adjusted PMR [3]",
    "Recent studies often report one metric only",
    "we computed Spearman rank correlation between PMR and rate rankings, summarized cause-level correlations",
    "A cause-cluster bootstrap (10,000 resamples of 37 causes, seed 20261227) gave descriptive 95% intervals for the discordance percentage.",
    "Table 3 lists six illustrative pairs and Figure 2 six illustrative cause layers.",
    "(Table 2, Figure 3A, Supplementary Table A3)",
    "196 of 736 discordant occupation pairs (26.63%; 23.56–29.94) and 151 of 568 industry pairs (26.58%; 23.12–30.37)",
    "p=5.00×10−6", "p=1.58×10−4", "p=4.50×10−4", "p=3.44×10−3",
    "These p values describe a partly algebraic identity rather than hypothesis-test p values.",
    "Across the 12 matched single causes (excluding drug overdose)",
    "a rate almost twice the All Occupations rate whose interval still overlapped it",
    "In this scale comparison, summed top-level NOMS All Occupations rates were 6.17 times",
    "A PMR ranking should not be read as a list of highest-risk occupations or industries, and age-adjusted rates alone do not describe the burden of a cause.",
    "Among occupation pairs with at least 50 cause-specific deaths (causes 020, 021 and 040), one half were discordant",
    "changed discordance by 0.93 and 1.05 percentage points in the occupation and industry layers",
    "Findings apply to the 2023 NOMS public tables and 37 analyzable causes and may not generalize to other periods, systems or occupational groups.",
    "Wilson 95% CIs are descriptive binomial intervals across available pairs and are not cluster-adjusted",
    "for matched causes.", "p=5.00×10−6. (C) Same comparison",
]
for s in must_present:
    ok(s in text, f"v2.1 accepted change present: {s[:70]}")

# old wording cleared
must_absent = [
    "analysable", "Analysable", "summarised", "summarises", "colour", "Kendall",
    "p=0.003441", "p=4.5×10−4", "p=5.0×10−6",
    "less than one percentage point", "national value whose interval",
    "Table 3 and Figure 2 show six illustrative pairs",
    "Recent NOMS studies often report one metric only",
    "Analysts, editors and communications staff should not turn a PMR ranking",
    "Across the 12 matched single causes, NOMS rates",
]
for s in must_absent:
    ok(s not in text, f"old wording cleared: {s[:70]}")

# declarations and repo
for k in ["Ethics approval", "Data availability", "Funding", "Competing interests", "CRediT",
          "Declaration of generative AI", "Abbreviations"]:
    ok(k in text, f"declaration present: {k}")
ok("https://github.com/wangchengxuanjunhui/noms-pmr-rate-measurement-audit" in text, "repo URL")
ok("Supplementary Table A9" in text, "A9 cited")

res = {
    "date": "2026-12-30",
    "file": str(P),
    "sha256": sha21,
    "bytes": P.stat().st_size,
    "lines": len(text.splitlines()),
    "abstract_words_without_labels": abs_wo,
    "abstract_words_with_labels": abs_wl,
    "body_words": total,
    "section_words": secs,
    "headroom": 3000 - total,
    "n_references": 27,
    "annals_self_cites": 5,
    "display_items": {"tables": 3, "figures": 3},
    "assertions_passed": len(asserts),
}
(R05 / "verify_en_v2_1_annals_result.json").write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
print("OK assertions", len(asserts))
print(json.dumps(res, ensure_ascii=False))
