# -*- coding: utf-8 -*-
"""Build Manuscript_en_v2.1_Annals.md: v2 plus Gate B v2 accepted P1/P2 revisions.

Input : 阶段3-B-职业死亡测量审计/Manuscript_en_v2_Annals.md (frozen, SHA-256 4cec157d...)
Output: 阶段3-B-职业死亡测量审计/Manuscript_en_v2.1_Annals.md
Rules : only the accepted P1 items (P1-1, P1-2, P1-3, P1-4, P1-6 part) and accepted
        P2 items (P2-1, P2-2, P2-3, P2-4, P2-5, P2-6, P2-7, P2-9, P2-11, P2-12, P2-13)
        from 对抗自审_en_v2_Annals.md are applied. No numbers change except p-value
        formatting (same values) and the added leaf denominators 736/568 from stage 2.
"""
import hashlib
import re
from pathlib import Path

OUT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-职业死亡测量审计")
SRC = OUT / "Manuscript_en_v2_Annals.md"
DST = OUT / "Manuscript_en_v2.1_Annals.md"
H_V2 = "4cec157d14aace8431df5e17bca8b437bcd8c67b19a18f64ffbc0db3cfe352c1"


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


assert sha(SRC) == H_V2, "v2 manuscript unchanged expected"
t = SRC.read_text(encoding="utf-8")
applied = []


def rep(old, new, count=1, tag=""):
    global t
    n = t.count(old)
    assert n == count, (tag, old[:70], n, count)
    t = t.replace(old, new)
    applied.append({"tag": tag, "old": old, "new": new, "count": count})


# P2-7 US spelling + P2-7 uniform p-value format (same numeric values)
rep("analysable", "analyzable", 6, "P2-7 analysable")
rep("Analysable", "Analyzable", 1, "P2-7 Analysable")
rep("summarised", "summarized", 1, "P2-7 summarised")
rep("summarises", "summarizes", 1, "P2-7 summarises")
rep("colour", "color", 1, "P2-7 colour")

# P1-2 abstract Conclusions: matched causes qualifier
rep(
    "and NOMS rate levels are 2.5 to 7.6 times national rates. Reports should present both metrics with CIs",
    "and NOMS rate levels are 2.5 to 7.6 times national rates for matched causes. Reports should present both metrics with CIs",
    1,
    "P1-2 abstract matched causes",
)

# P2-2 PMR definition: crude formula vs NOMS age-adjusted PMR
rep(
    "A PMR is the proportion of deaths due to a cause in a group divided by the corresponding proportion among all workers, multiplied by 100 [3]; its denominator is all-cause deaths in that group,",
    "A crude PMR is the proportion of deaths due to a cause in a group divided by the corresponding proportion among all workers, multiplied by 100; NOMS publishes an age-adjusted PMR [3]. Its denominator is all-cause deaths in that group,",
    1,
    "P2-2 crude vs age-adjusted PMR",
)

# P2-5 recent studies wording
rep(
    "Recent NOMS studies often report one metric only:",
    "Recent studies often report one metric only:",
    1,
    "P2-5 recent studies",
)

# P2-3 remove unreported Kendall tau-b
rep(
    "we computed Spearman rank correlation and Kendall τ-b between PMR and rate rankings, summarized cause-level correlations",
    "we computed Spearman rank correlation between PMR and rate rankings, summarized cause-level correlations",
    1,
    "P2-3 remove Kendall",
)

# P1-3 add cause-cluster bootstrap method sentence
rep(
    "A bootstrap 95% CI for the median correlation used 10,000 resamples of the 37 cause-level correlations (seed 20261227). We counted groups shared by top-five and top-ten lists",
    "A bootstrap 95% CI for the median correlation used 10,000 resamples of the 37 cause-level correlations (seed 20261227). A cause-cluster bootstrap (10,000 resamples of 37 causes, seed 20261227) gave descriptive 95% intervals for the discordance percentage. We counted groups shared by top-five and top-ten lists",
    1,
    "P1-3 cause-cluster bootstrap method",
)

# P2-4 Table 3 / Figure 2 wording
rep(
    "Table 3 and Figure 2 show six illustrative pairs.",
    "Table 3 lists six illustrative pairs and Figure 2 six illustrative cause layers.",
    1,
    "P2-4 Table 3 Figure 2",
)

# P1-4 cite Supplementary Table A3
rep(
    "(Table 2, Figure 3A). The All Occupations industry reference",
    "(Table 2, Figure 3A, Supplementary Table A3). The All Occupations industry reference",
    1,
    "P1-4 cite Table A3",
)

# P1-1 leaf-cause denominators 736 / 568
rep(
    "Restriction to the 34 leaf causes gave 196 discordant occupation pairs (26.63%; 23.56–29.94) and 151 industry pairs (26.58%; 23.12–30.37).",
    "Restriction to the 34 leaf causes gave 196 of 736 discordant occupation pairs (26.63%; 23.56–29.94) and 151 of 568 industry pairs (26.58%; 23.12–30.37).",
    1,
    "P1-1 leaf denominators",
)

# P2-7 uniform 3-significant-figure p-value format
rep("p=5.0×10−6", "p=5.00×10−6", 2, "P2-7 p 5.00e-6")
rep("p=4.5×10−4", "p=4.50×10−4", 1, "P2-7 p 4.50e-4")
rep("p=0.003441", "p=3.44×10−3", 1, "P2-7 p 3.44e-3")

# P1-6 p-value sentence clarified as non-hypothesis-test
rep(
    "These p values are descriptive of a partly algebraic identity.",
    "These p values describe a partly algebraic identity rather than hypothesis-test p values.",
    1,
    "P1-6 p values descriptive",
)

# P2-13 exclude drug overdose from matched-cause ratio range
rep(
    "Across the 12 matched single causes, NOMS rates were 2.52 to 7.57 times NCHS rates (median 6.64)",
    "Across the 12 matched single causes (excluding drug overdose), NOMS rates were 2.52 to 7.57 times NCHS rates (median 6.64)",
    1,
    "P2-13 exclude drug overdose",
)

# P2-6 All Occupations rate wording
rep(
    "a rate almost twice the national value whose interval still overlapped it",
    "a rate almost twice the All Occupations rate whose interval still overlapped it",
    1,
    "P2-6 All Occupations rate",
)

# P1-2 scale comparison qualifier in Discussion
rep(
    "The external benchmark adds a second caution. Summed top-level NOMS All Occupations rates were 6.17 times the NCHS all-cause age-adjusted rate, and matched cause ratios were 2.5 to 7.6.",
    "The external benchmark adds a second caution. In this scale comparison, summed top-level NOMS All Occupations rates were 6.17 times the NCHS all-cause age-adjusted rate, and matched cause ratios were 2.5 to 7.6.",
    1,
    "P1-2 scale comparison",
)

# P2-11 descriptive wording + P1-2/P2-1 high-information subset and two-layer change
rep(
    "Analysts, editors and communications staff should not turn a PMR ranking into a list of highest-risk occupations or industries, nor rely on age-adjusted rates alone to describe the burden of a cause.",
    "A PMR ranking should not be read as a list of highest-risk occupations or industries, and age-adjusted rates alone do not describe the burden of a cause.",
    1,
    "P2-11 descriptive wording",
)
rep(
    "Among occupation pairs with at least 50 cause-specific deaths, one half were discordant, and the leaf-cause restriction changed discordance by less than one percentage point.",
    "Among occupation pairs with at least 50 cause-specific deaths (causes 020, 021 and 040), one half were discordant, and the leaf-cause restriction changed discordance by 0.93 and 1.05 percentage points in the occupation and industry layers.",
    1,
    "P2-1 P1-2 high-info subset and layer changes",
)

# P2-9 generalisability boundary sentence in Limitations (STROBE item 21)
rep(
    "ratios are scale comparisons, not individual-level validation. No association identifies a causal effect.",
    "ratios are scale comparisons, not individual-level validation. Findings apply to the 2023 NOMS public tables and 37 analyzable causes and may not generalize to other periods, systems or occupational groups. No association identifies a causal effect.",
    1,
    "P2-9 limitations generalisability",
)

# P2-12 Table 1 note Wilson interval wording
rep(
    "Wilson 95% CIs describe the spread across available pairs and are not cluster-adjusted",
    "Wilson 95% CIs are descriptive binomial intervals across available pairs and are not cluster-adjusted",
    1,
    "P2-12 Wilson note wording",
)

# Final sanity: no remaining British spellings / old phrases
for bad in ["analysable", "Analysable", "summarised", "summarises", "colour", "Kendall",
            "p=0.003441", "p=4.5×10−4", "p=5.0×10−6", "less than one percentage point",
            "national value whose interval", "Table 3 and Figure 2 show six illustrative pairs"]:
    assert bad not in t, f"old token remains: {bad}"


def count_words(s):
    s = re.sub(r"\[[0-9,–\-]+\]", " ", s)
    s = re.sub(r"[\*#`]", " ", s)
    return len([w for w in s.split() if re.search(r"[A-Za-z0-9]", w)])


def stats(text):
    abs_block = text.split("## Abstract", 1)[1].split("**Keywords:**", 1)[0]
    abs_wl = len(abs_block.split())
    abs_wo = len(re.sub(r"\*\*(Purpose|Methods|Results|Conclusions):\*\*", "", abs_block).split())
    body = "## Introduction\n" + text.split("## Introduction", 1)[1].split("## Abbreviations", 1)[0]
    secs = {}
    for name in ["Introduction", "Methods", "Results", "Discussion", "Conclusions"]:
        m = re.search(rf"## {name}\n(.*?)(?=\n## |\Z)", body, re.S)
        secs[name] = count_words(m.group(1))
    return abs_wo, abs_wl, secs


DST.write_text(t, encoding="utf-8", newline="\n")
abs_wo, abs_wl, secs = stats(t)
total = sum(secs.values())
print("applied replacements:", len(applied))
print("abstract words without labels:", abs_wo, "with labels:", abs_wl)
print("section words:", secs)
print("main text words:", total, "headroom:", 3000 - total)
print("lines:", len(t.splitlines()), "bytes:", len(t.encode("utf-8")))
print("sha256:", sha(DST))
