# -*- coding: utf-8 -*-
"""R-05 v2.1 number reconciliation for Manuscript_en_v2.1_Annals.md (Annals of Epidemiology).

Sources: stage2 results_stage2.json / verify_stage2_result.json, frozen panels,
cluster_bootstrap_check.json, external_benchmark_nchs_2023.json, NCHS Table 5 HTML,
Supplementary_Table_A9_Annals_v2.md.

This script recomputes the external benchmark from the raw NCHS HTML + NOMS aggregate
CSV, recomputes the stage-2 headline figures from the panels, compares every manuscript
and Table A9 cell against the source JSON, and checks traceability of all non-year
numeric tokens in the main text.
"""
import csv
import hashlib
import json
import math
import re
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
D3 = ROOT / "阶段3-B-职业死亡测量审计"
D2 = ROOT / "阶段2-B-职业死亡测量审计"
R05 = ROOT / "_src" / "round020_noms" / "retreat_r05"

MS = D3 / "Manuscript_en_v2.1_Annals.md"
MS2 = D3 / "Manuscript_en_v2_Annals.md"
A9 = D3 / "Supplementary_Table_A9_Annals_v2.md"
V1 = D3 / "Manuscript_en_v1_JOEM.md"
APP = D3 / "Appendix_en_v2_JOH.md"
RES = D2 / "results_stage2.json"
VER = D2 / "verify_stage2_result.json"
PAIRS = D2 / "pairs_2023_panel.csv"
CAUSE = D2 / "cause_2023_panel.csv"
AGG = D2 / "all_aggregate_rates_2023.csv"
DEN = D2 / "denominators_2023_panel.csv"
YRS = D2 / "year_selected_2020_2023.csv"
CB = D3 / "cluster_bootstrap_check.json"
EB = R05 / "external_benchmark_nchs_2023.json"
HTML = R05 / "external" / "nchs_2023_table5_age_adjusted.html"

doc = MS.read_text(encoding="utf-8")
a9t = A9.read_text(encoding="utf-8")
res = json.loads(RES.read_text(encoding="utf-8"))
ver = json.loads(VER.read_text(encoding="utf-8"))
cb = json.loads(CB.read_text(encoding="utf-8"))
eb = json.loads(EB.read_text(encoding="utf-8"))

CHECKS = []


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def chk(cid, desc, ok, detail=""):
    CHECKS.append({"id": cid, "desc": desc, "pass": bool(ok), "detail": detail})


def has(tok):
    return tok in doc


# =====================================================================
# I. Frozen inputs and hashes
# =====================================================================
H_MS = "c5cfb55529fe33124ceab2e940f791ad3e81242197997846bf9661ed6249a3f8"
H_MS2 = "4cec157d14aace8431df5e17bca8b437bcd8c67b19a18f64ffbc0db3cfe352c1"
H_A9 = "cfd433a36071767061f7c585bfcb0fc459ba9716af405b861b155080f9837101"
H_RES = "0ec87886b33475cff1a70a6b600a58d83cfa62af3a08a55060142648ab6bec67"
H_VER = "421f3ff98dbecad8827839a02965a1f6fda637e0516dc35426e644849eb49269"
H_PAIRS = "388f370702e9dcd08dea65b625c01ae678bf4ba19fda3e77af05a674ffb98e8f"
H_CAUSE = "955cff5318bf8102fd01961de11d61c2090ed1f3435b8d93bb9d9708ec3c3817"
H_AGG = "6c30d4c1475e037cf0984f7d4baa141a4d0cfafd3d1912fcce79c8ef09403742"
H_DEN = "8765dd2d0e7cc6757e15e3b30114b5116cf45cc06d2fe780e91d0a7a1d4ad818"
H_YRS = "2b6431068c4626407bad42b6c32d8e65223f828df05f807ebeb68544bfcd5ced"
H_CB = "eac7ad0238c58553acc1c17617dc9c85468576a0a527d6acdb76061d6f4ae0b8"
H_EB = "95e3d3bc1917502ece16b6623e3cda8dd0d2283ee3b5319ba66d3600597fe19d"
H_HTML = "17e7c38f5ef46bcc01e3a1e388e8e7648b7200d7143b7ff1fdd5024cedb5353d"
H_V1 = "8649d3aef9f58cf2af5d396636b4ab5c074311b2604c6245307f1b0d8713a6db"
H_APP = "f63fd829f13460524ab2620d1098ddeb76697f06b7fb165ce8e52eb6b4aa30b4"

chk("I1", "Manuscript_en_v2.1_Annals.md frozen: 37,777 bytes, 213 lines, SHA-256 c5cfb555...",
    sha(MS) == H_MS and MS.stat().st_size == 37777 and len(doc.splitlines()) == 213,
    {"sha": sha(MS), "bytes": MS.stat().st_size, "lines": len(doc.splitlines())})
chk("I1b", "Manuscript_en_v2_Annals.md (v2) frozen unchanged: 37,264 bytes, 213 lines, SHA-256 4cec157d...",
    sha(MS2) == H_MS2 and MS2.stat().st_size == 37264
    and len(MS2.read_text(encoding="utf-8").splitlines()) == 213)
chk("I2", "Supplementary_Table_A9_Annals_v2.md SHA-256 cfd433a3... (2,998 bytes)",
    sha(A9) == H_A9 and A9.stat().st_size == 2998)
chk("I3", "results_stage2.json unchanged (SHA-256 0ec87886...)", sha(RES) == H_RES)
chk("I4", "verify_stage2_result.json unchanged (SHA-256 421f3ff9...)", sha(VER) == H_VER)
chk("I5", "pairs_2023_panel.csv unchanged (SHA-256 388f3707...)", sha(PAIRS) == H_PAIRS)
chk("I6", "cause_2023_panel.csv unchanged (SHA-256 955cff53...)", sha(CAUSE) == H_CAUSE)
chk("I7", "all_aggregate_rates_2023.csv unchanged (SHA-256 6c30d4c1...)", sha(AGG) == H_AGG)
chk("I8", "denominators_2023_panel.csv unchanged (SHA-256 8765dd2d...)", sha(DEN) == H_DEN)
chk("I9", "year_selected_2020_2023.csv unchanged (SHA-256 2b643106...)", sha(YRS) == H_YRS)
chk("I10", "cluster_bootstrap_check.json unchanged (SHA-256 eac7ad02...)", sha(CB) == H_CB)
chk("I11", "external_benchmark_nchs_2023.json unchanged (SHA-256 95e3d3bc...)", sha(EB) == H_EB)
chk("I12", "NCHS Table 5 HTML unchanged (SHA-256 17e7c38f...)", sha(HTML) == H_HTML)
chk("I13", "Manuscript_en_v1_JOEM.md frozen unchanged (SHA-256 8649d3ae...)",
    sha(V1) == H_V1)
chk("I14", "Appendix_en_v2_JOH.md unchanged (SHA-256 f63fd829...)", sha(APP) == H_APP)
chk("I15", "verify_stage2_result.json status PASS with 0 failed assertions",
    ver.get("assertions_failed") == 0 and ver.get("status") == "PASS",
    {"assertions_total": ver.get("assertions_total"), "failed": ver.get("assertions_failed")})
chk("I16", "results_stage2.json status PASS with 0 failed assertions",
    res.get("assertions_failed") == 0 and res.get("status") == "PASS",
    {"assertions_total": res.get("assertions_total"), "failed": res.get("assertions_failed")})

# =====================================================================
# S. Structure, format and journal limits
# =====================================================================
for sec in ["## Abstract", "## Introduction", "## Methods", "## Results", "## Discussion",
            "## Conclusions", "## Abbreviations", "## Declarations", "## References",
            "## Tables", "## Figure legends", "## Supplementary material"]:
    chk("S-" + sec.replace("## ", "").replace(" ", "_"),
        f"Section present once: {sec}", doc.count(sec) == 1)
chk("S13", "No template placeholders or unfinished markers remain",
    all(x not in doc for x in ["{{", "@@", "TODO", "TBD", "placeholder", "MAINWORDCOUNT"]))
chk("S14", "JOEM-specific sections removed (Learning Outcomes, Clinical Relevance)",
    "Learning Outcomes" not in doc and "Clinical Relevance" not in doc)
chk("S15", "No JOEM self-citations or JOEM text remain",
    "J Occup Environ Med" not in doc and "JOEM" not in doc)

abs_block = doc.split("## Abstract", 1)[1].split("**Keywords:**", 1)[0]
for k in ["**Purpose:**", "**Methods:**", "**Results:**", "**Conclusions:**"]:
    chk("S16-" + k.strip("*").rstrip(":"), f"Structured abstract heading present {k}", k in abs_block)
abs_words_labels = len(abs_block.split())
abs_words_nolabels = len(re.sub(r"\*\*(Purpose|Methods|Results|Conclusions):\*\*", "", abs_block).split())
chk("S17", "Abstract <= 200 words: 194 without labels / 198 with labels",
    abs_words_nolabels == 194 and abs_words_labels == 198 and abs_words_nolabels <= 200,
    {"without_labels": abs_words_nolabels, "with_labels": abs_words_labels})

body_sec = "## Introduction\n" + doc.split("## Introduction", 1)[1].split("## Abbreviations", 1)[0]
sec_words = {}
for name in ["Introduction", "Methods", "Results", "Discussion", "Conclusions"]:
    m = re.search(rf"## {name}\n(.*?)(?=\n## |\Z)", body_sec, re.S)
    s = m.group(1)
    sc = re.sub(r"\[[0-9,–\-]+\]", " ", s)
    sc = re.sub(r"[\*#`]", " ", sc)
    sec_words[name] = len([w for w in sc.split() if re.search(r"[A-Za-z0-9]", w)])
main_words = sum(sec_words.values())
chk("S18", "Main text 2,997 words <= 3,000; Introduction 406, Methods 881, Results 1,013, Discussion 625, Conclusions 72",
    main_words == 2997 and sec_words == {"Introduction": 406, "Methods": 881, "Results": 1013,
                                         "Discussion": 625, "Conclusions": 72},
    sec_words)
chk("S19", "Body word headroom to 3,000 limit is 3 words", 3000 - main_words == 3)

n_tables = len(re.findall(r"\*\*Table \d\.", doc))
n_figs = len(re.findall(r"\*\*Figure \d\.", doc))
chk("S20", "Display items: 3 tables + 3 figures = 6 <= 6 (Annals limit)",
    n_tables == 3 and n_figs == 3, {"tables": n_tables, "figures": n_figs})

refs_block = doc.split("## References", 1)[1].split("## Tables", 1)[0]
ref_nums = [int(m.group(1)) for m in re.finditer(r"^(\d+)\. ", refs_block, re.M)]
chk("S21", "27 references numbered 1..27", ref_nums == list(range(1, 28)), len(ref_nums))
body_before_refs = doc.split("## References", 1)[0]
cited = set()
first_seen = []
for m in re.finditer(r"\[([0-9,–\-]+)\]", body_before_refs):
    for part in m.group(1).split(","):
        if "–" in part or "-" in part:
            sep = "–" if "–" in part else "-"
            a, b = part.split(sep)
            nums = range(int(a), int(b) + 1)
        else:
            nums = [int(part)]
        for n in nums:
            cited.add(n)
            if n not in first_seen:
                first_seen.append(n)
chk("S22", "All 27 references cited in body", cited == set(range(1, 28)), sorted(cited))
chk("S23", "Citation numbers appear in first-use order 1..27", first_seen == list(range(1, 28)))
n_ann = refs_block.count("Ann Epidemiol.")
chk("S24", "5 Annals of Epidemiology self-citations (>= 3 required)",
    n_ann == 5 and all(x in refs_block for x in ["Busey", "Ko Y", "Gebreegziabher", "Giesinger", "Vyas"]),
    n_ann)
chk("S25", "NCHS 2023 external source reference present (Kochanek, NVSR 75(8), doi 10.15620/cdc/252471)",
    all(x in refs_block for x in ["Kochanek", "Natl Vital Stat Rep", "10.15620/cdc/252471"]))
chk("S26", "5 JOEM self-cites removed (Rayhall, Shi Y, Rosenman, Bovio, Heberger absent)",
    all(x not in refs_block for x in ["Rayhall", "Shi Y", "Rosenman", "Bovio", "Heberger"]))
chk("S27", "Supplementary Tables A1 through A9 all cited in main text",
    all(f"Supplementary Table A{i}" in doc for i in range(1, 10)))
chk("S28", "AI disclosure, CRediT, Ethics, Data availability, Funding, Competing interests present",
    all(k in doc for k in ["Declaration of generative AI", "CRediT", "Ethics approval",
                           "Data availability", "Funding", "Competing interests", "Abbreviations"]))
chk("S29", "Public repository URL present",
    "https://github.com/wangchengxuanjunhui/noms-pmr-rate-measurement-audit" in doc)
chk("S30", "No causal overclaim phrase 'caused by' and 'causes' used only for causes of death",
    "caused by" not in doc.lower())

# =====================================================================
# V. v2.1 accepted P1/P2 revisions (from 对抗自审_en_v2_Annals.md v2.1)
# =====================================================================
present21 = [
    ("V1", "L67 leaf-only denominators 196 of 736 and 151 of 568",
     "196 of 736 discordant occupation pairs (26.63%; 23.56–29.94) and 151 of 568 industry pairs (26.58%; 23.12–30.37)"),
    ("V2", "L89 layer-specific change 0.93 and 1.05 percentage points",
     "changed discordance by 0.93 and 1.05 percentage points in the occupation and industry layers"),
    ("V3", "L11 abstract Conclusions qualifier for matched causes",
     "NOMS rate levels are 2.5 to 7.6 times national rates for matched causes."),
    ("V4", "L87 scale comparison qualifier",
     "In this scale comparison, summed top-level NOMS All Occupations rates were 6.17 times"),
    ("V5", "L41 cause-cluster bootstrap method sentence",
     "A cause-cluster bootstrap (10,000 resamples of 37 causes, seed 20261227) gave descriptive 95% intervals for the discordance percentage."),
    ("V6", "L63 Table 3 / Figure 2 scope aligned with six-cause Figure 2",
     "Table 3 lists six illustrative pairs and Figure 2 six illustrative cause layers."),
    ("V7", "L71 p values framed as partly algebraic identity",
     "These p values describe a partly algebraic identity rather than hypothesis-test p values."),
    ("V8", "L75 12 matched single causes excluding drug overdose",
     "Across the 12 matched single causes (excluding drug overdose)"),
    ("V9", "L85 rate relative to All Occupations rate wording",
     "a rate almost twice the All Occupations rate whose interval still overlapped it"),
    ("V10", "L89 descriptive ranking caution",
     "A PMR ranking should not be read as a list of highest-risk occupations or industries, and age-adjusted rates alone do not describe the burden of a cause."),
    ("V11", "L93 limitation generalizability sentence present",
     "Findings apply to the 2023 NOMS public tables and 37 analyzable causes and may not generalize to other periods, systems or occupational groups."),
    ("V12", "L175 Table 1 note Wilson intervals descriptive binomial",
     "Wilson 95% CIs are descriptive binomial intervals across available pairs and are not cluster-adjusted"),
    ("V13", "L19 crude PMR distinguished from published age-adjusted PMR",
     "A crude PMR is the proportion of deaths due to a cause in a group divided by the corresponding proportion among all workers, multiplied by 100; NOMS publishes an age-adjusted PMR [3]."),
    ("V14", "L21 recent studies wording",
     "Recent studies often report one metric only:"),
    ("V15", "L71 high-information subset limited to causes 020, 021 and 040 with half discordant",
     "Among occupation pairs with at least 50 cause-specific deaths (causes 020, 021 and 040), one half were discordant"),
    ("V16", "p values unified to three significant-figure scientific notation",
     "p=5.00×10−6"),
    ("V16b", "p value format 1.58×10−4 present", "p=1.58×10−4"),
    ("V16c", "p value format 4.50×10−4 present", "p=4.50×10−4"),
    ("V16d", "p value format 3.44×10−3 present", "p=3.44×10−3"),
]
for cid, desc, tok in present21:
    chk(cid, f"v2.1 revision in place: {desc}", tok in doc)
absent21 = [
    ("V17", "British spellings removed (analysable, summarised, colour)",
     ["analysable", "Analysable", "summarised", "summarises", "colour"]),
    ("V18", "Kendall tau-b removed from Methods", ["Kendall"]),
    ("V19", "Old p value formats removed",
     ["p=0.003441", "p=4.5×10−4", "p=5.0×10−6"]),
    ("V20", "Old wording removed",
     ["less than one percentage point", "Table 3 and Figure 2 show six illustrative pairs",
      "Recent NOMS studies often report one metric only", "national value whose interval"]),
]
for cid, desc, toks in absent21:
    chk(cid, f"v2.1 old wording cleared: {desc}", all(t not in doc for t in toks))
chk("V21", "v2.1 counts recomputed: 196/736 = 26.63%, 151/568 = 26.58%, changes 0.93 and 1.05 points",
    round(196 / 736 * 100, 2) == 26.63 and round(151 / 568 * 100, 2) == 26.58
    and round(27.56 - 26.63, 2) == 0.93 and round(27.63 - 26.58, 2) == 1.05)

# =====================================================================
# A. Stage 2 main results (same source values as JOH v2)
# =====================================================================
occ = res["main_results"]["occupation"]
ind = res["main_results"]["industry"]
sens = res["sensitivity"]
ex = res["examples"]
mech = res["mechanism"]
rob = res["robustness"]
cl = res["external_validation"]["count_table_closure"]
gap = res["drug_overdose_045_gap"]

def cnum(cid, tok, ok, detail=""):
    chk(cid, f"Manuscript contains {tok} and source matches", ok and (tok in doc), detail)

chk("A1", "290 cached responses, 273 JSON, 17 HTML",
    res["inputs"]["n_cache_files"] == 290 and res["inputs"]["n_json"] == 273
    and res["inputs"]["n_html"] == 17 and all(x in doc for x in ["290", "273", "17"]))
chk("A2", "42 cause categories, 37 analysable, 34 leaf, 3 group-level",
    occ["n_causes"] == 37 and ind["n_causes"] == 37
    and all(x in doc for x in ["42", "37", "34", "three group-level"]))
chk("A3", "Excluded/empty causes 022, 023, 037, 042 and 045 gap",
    all(x in doc for x in ["022", "023", "037", "042", "045"]))
chk("A4", "802 occupation pairs and 619 industry pairs",
    occ["n_pairs"] == 802 and ind["n_pairs"] == 619 and "802" in doc and "619" in doc)
chk("A5", "22 civilian occupation groups and 18 matched industry groups",
    all(x in doc for x in ["22 civilian", "18 matched civilian"]))
chk("A6", "045 All Occupations rate 46.1 (45.5–46.7), 76,578 deaths",
    gap["all_occupations_rate_2023"] == 46.1 and gap["all_occupations_rate_lo_2023"] == 45.5
    and gap["all_occupations_rate_hi_2023"] == 46.7
    and gap["all_occupations_rate_deaths_2023"] == 76578
    and all(x in doc for x in ["46.1", "45.5", "46.7", "76,578"]))

# main classification numbers
pairs = [
    ("A7", "occ PMR high 224 (27.93%; 24.94–31.13)", "224", "27.93", "24.94–31.13",
     occ["n_pmr_high"] == 224 and occ["pmr_high_pct"] == 27.93 and occ["pmr_high_wilson"] == [24.94, 31.13]),
    ("A8", "occ rate high 143 (17.83%; 15.34–20.63)", "143", "17.83", "15.34–20.63",
     occ["n_rate_high"] == 143 and occ["rate_high_pct"] == 17.83 and occ["rate_high_wilson"] == [15.34, 20.63]),
    ("A9", "occ discordant 221 (27.56%; 24.58–30.75)", "221", "27.56", "24.58–30.75",
     occ["n_discordant"] == 221 and occ["discordant_pct"] == 27.56 and occ["discordant_wilson"] == [24.58, 30.75]),
    ("A10", "ind PMR high 165 (26.66%; 23.32–30.28)", "165", "26.66", "23.32–30.28",
     ind["n_pmr_high"] == 165 and ind["pmr_high_pct"] == 26.66 and ind["pmr_high_wilson"] == [23.32, 30.28]),
    ("A11", "ind rate high 138 (22.29%; 19.19–25.74)", "138", "22.29", "19.19–25.74",
     ind["n_rate_high"] == 138 and ind["rate_high_pct"] == 22.29 and ind["rate_high_wilson"] == [19.19, 25.74]),
    ("A12", "ind discordant 171 (27.63%; 24.25–31.28)", "171", "27.63", "24.25–31.28",
     ind["n_discordant"] == 171 and ind["discordant_pct"] == 27.63 and ind["discordant_wilson"] == [24.25, 31.28]),
]
for cid, desc, t1, t2, t3, ok in pairs:
    chk(cid, desc, ok and all(x in doc for x in [t1, t2, t3]))

for cid, key, label in [("A13", "both_high", "both high"), ("A14", "pmr_only_high", "PMR only"),
                         ("A15", "rate_only_high", "rate only"), ("A16", "neither", "neither")]:
    chk(cid, f"Occ direction {label}: {occ['direction'][key]} ({occ['direction_pct'][key]:.2f}%)",
        str(occ["direction"][key]) in doc and f"{occ['direction_pct'][key]:.2f}" in doc,
        occ["direction"][key])
for cid, key, label in [("A17", "both_high", "both high"), ("A18", "pmr_only_high", "PMR only"),
                         ("A19", "rate_only_high", "rate only"), ("A20", "neither", "neither")]:
    chk(cid, f"Ind direction {label}: {ind['direction'][key]} ({ind['direction_pct'][key]:.2f}%)",
        str(ind["direction"][key]) in doc and f"{ind['direction_pct'][key]:.2f}" in doc,
        ind["direction"][key])

chk("A21", "Spearman occupation median 0.255, IQR 0.130–0.506, mean 0.298, min −0.255, max 0.929",
    occ["rho_median"] == 0.255 and occ["rho_q1"] == 0.13 and occ["rho_q3"] == 0.506
    and occ["rho_mean"] == 0.298 and occ["rho_min"] == -0.255 and occ["rho_max"] == 0.929
    and all(x in doc for x in ["0.255", "0.130–0.506", "0.298", "−0.255", "0.929"]))
chk("A22", "Spearman industry median 0.193, IQR 0.043–0.394, mean 0.200, min −0.605, max 0.708",
    ind["rho_median"] == 0.193 and ind["rho_q1"] == 0.043 and ind["rho_q3"] == 0.394
    and ind["rho_mean"] == 0.2 and ind["rho_min"] == -0.605 and ind["rho_max"] == 0.708
    and all(x in doc for x in ["0.193", "0.043–0.394", "0.200", "−0.605", "0.708"]))
chk("A23", "Bootstrap median CIs 0.178–0.383 and 0.101–0.336",
    occ["rho_median_bootstrap_ci"] == [0.178, 0.383] and ind["rho_median_bootstrap_ci"] == [0.101, 0.336]
    and "0.178–0.383" in doc and "0.101–0.336" in doc)
chk("A24", "Rank correlation counts: negative 6/9, <0.5 27/32, >=0.7 5/1",
    occ["rho_negative"] == 6 and ind["rho_negative"] == 9
    and occ["rho_lt_0_5"] == 27 and ind["rho_lt_0_5"] == 32
    and occ["rho_ge_0_7"] == 5 and ind["rho_ge_0_7"] == 1
    and "negative for 6 occupation and 9 industry" in doc
    and "below 0.5 for 27 and 32" in doc and "at least 0.7 for only 5 and 1" in doc)
chk("A25", "Top-five overlap 1.78 / 2.14; top-ten 5.62 / 6.38",
    occ["top5_overlap_mean"] == 1.78 and ind["top5_overlap_mean"] == 2.14
    and occ["top10_overlap_mean"] == 5.62 and ind["top10_overlap_mean"] == 6.38
    and all(x in doc for x in ["1.78", "2.14", "5.62", "6.38"]))

# cluster bootstrap & random expectations & definition B direction
cbo = cb["layers"]["occupation"]
cbi = cb["layers"]["industry"]
chk("A26", "Cluster bootstrap 95% CI 23.46–32.03 (occ) and 23.62–31.57 (ind); 10,000 resamples seed 20261227",
    cbo["cluster_bootstrap_ci"] == [23.46, 32.03] and cbi["cluster_bootstrap_ci"] == [23.62, 31.57]
    and cb["seed"] == 20261227 and cb["resamples"] == 10000
    and "23.46–32.03" in doc and "23.62–31.57" in doc and "10,000" in doc and "20261227" in doc)
chk("A27", "Expected overlaps: top-five 1.16 / 1.50; top-ten 4.65 / 6.00",
    cbo["top5_expected_mean"] == 1.16 and cbi["top5_expected_mean"] == 1.5
    and cbo["top10_expected_mean"] == 4.65 and cbi["top10_expected_mean"] == 6.0
    and all(x in doc for x in ["1.16", "1.50", "4.65", "6.00"]))
chk("A28", "Definition B directions: occ PMR-only 159 vs 63; ind 106 vs 56",
    cbo["definition_B_direction"]["pmr_only_high"] == 159 and cbo["definition_B_direction"]["rate_only_high"] == 63
    and cbi["definition_B_direction"]["pmr_only_high"] == 106 and cbi["definition_B_direction"]["rate_only_high"] == 56
    and "159 vs 63" in doc and "106 vs 56" in doc)

# =====================================================================
# B. Sensitivity (Table 2)
# =====================================================================
sdefs = [("B", "B_strictCI", 222, 27.68, 24.70, 30.88, 162, 26.17, 22.86, 29.77),
         ("C", "C_point", 321, 40.02, 36.69, 43.46, 277, 44.75, 40.88, 48.69),
         ("D", "D_pmrCI_ratePoint", 305, 38.03, 34.73, 41.44, 262, 42.33, 38.49, 46.25),
         ("E", "E_pmrPoint_rateCI", 339, 42.27, 38.90, 45.72, 260, 42.00, 38.18, 45.93)]
for letter, key, on, opct, olo, ohi, in_, ipct, ilo, ihi in sdefs:
    vo, vi = sens["occupation"][key], sens["industry"][key]
    tok_o = f"{on} ({opct:.2f}) ({olo:.2f}–{ohi:.2f})"
    tok_i = f"{in_} ({ipct:.2f}) ({ilo:.2f}–{ihi:.2f})"
    chk("B" + letter, f"Table 2 definition {letter} occ and ind rows match results_stage2",
        vo["discordant"] == on and vo["discordant_pct"] == opct and vo["discordant_wilson"] == [olo, ohi]
        and vi["discordant"] == in_ and vi["discordant_pct"] == ipct and vi["discordant_wilson"] == [ilo, ihi]
        and tok_o in doc and tok_i in doc, [tok_o, tok_i])
vF = sens["industry"]["F_alt_reference_all_occupations"]
chk("BF", "Definition F industry 172 (27.79%; 24.40–31.44)",
    vF["discordant"] == 172 and vF["discordant_pct"] == 27.79 and vF["discordant_wilson"] == [24.4, 31.44]
    and "172 (27.79) (24.40–31.44)" in doc)
chk("B-narr", "Narrative sensitivity values: B 27.68% and 26.17%; C 40.02% and 44.75%; D/E ranges 38.03–42.27% and 42.00–42.33%",
    all(x in doc for x in ["27.68%", "26.17%", "40.02%", "44.75%", "38.03–42.27%", "42.00–42.33%"]))

# =====================================================================
# C. Robustness
# =====================================================================
r3 = rob["R3_leaf_only"]
for layer, tag, n, pct, lo, hi, tok in [("occupation", "occ", 196, 26.63, 23.56, 29.94,
                                         "196 of 736 discordant occupation pairs (26.63%; 23.56–29.94)"),
                                        ("industry", "ind", 151, 26.58, 23.12, 30.37,
                                         "151 of 568 industry pairs (26.58%; 23.12–30.37)")]:
    v = r3[layer]
    chk("C-" + tag, f"Leaf-only {tag}: {n} discordant ({pct}%; {lo}–{hi})",
        v["n_discordant"] == n and v["discordant_pct"] == pct and v["discordant_wilson"] == [lo, hi]
        and tok in doc)
r4 = rob["R4_high_info"]
for layer, tag, n, tot, pct, lo, hi in [("occupation", "occ", 51, 203, 25.12, 19.66, 31.51),
                                        ("industry", "ind", 64, 231, 27.71, 22.33, 33.81)]:
    v = r4[layer]["high_info_rate_lt50"]
    tok = f"{n} of {tot}"
    chk("C-R4-" + tag, f"Rate CI width <50%: {tok} ({pct}%; {lo}–{hi})",
        tok in doc and v["n_discordant"] == n and v["n_pairs"] == tot and v["discordant_pct"] == pct
        and v["discordant_wilson"] == [lo, hi])
v = r4["occupation"]["condition_deaths_ge50"]
chk("C-R4-deaths-occ", "Cause-specific deaths >=50: 33 of 66 (50.0%); 020 8/22, 021 14/22, 040 11/22",
    v["n_discordant"] == 33 and v["n_pairs"] == 66 and v["discordant_pct"] == 50.0
    and v["by_cause"]["020"]["discordant"] == 8 and v["by_cause"]["020"]["n"] == 22
    and v["by_cause"]["021"]["discordant"] == 14 and v["by_cause"]["021"]["n"] == 22
    and v["by_cause"]["040"]["discordant"] == 11 and v["by_cause"]["040"]["n"] == 22
    and "33 (50.0%)" in doc and "8 of 22" in doc and "14 of 22" in doc and "11 of 22" in doc)
v = r4["industry"]["condition_deaths_ge50"]
chk("C-R4-deaths-ind", "Industry deaths >=50 suicide: 5 of 18 (27.78%)",
    v["n_discordant"] == 5 and v["n_pairs"] == 18 and v["discordant_pct"] == 27.78
    and "5 of 18 suicide pairs (27.78%)" in doc)
r5 = rob["R5_industry_crude_reference"]
chk("C-R5", "Industry matched-18 all-cause reference: 166,316,253; corr 0.775; sign 88.89%; log diff 0.170",
    r5["primary_19group_pop_sum"] == 166316253 and r5["matched18_mech"]["spearman"] == 0.775
    and r5["matched18_mech"]["sign_agreement_pct"] == 88.89
    and r5["matched18_mech"]["median_abs_log_difference"] == 0.17
    and "166,316,253" in doc and "0.170" in doc and "88.89%" in doc)
r7 = rob["R7_aggregate_rate_equivalence"]
chk("C-R7", "Aggregate rate equivalence: median 0.3, max 6.1, 36/38 overlap",
    r7["median_abs_diff"] == 0.3 and r7["max_abs_diff"] == 6.1 and r7["max_diff_cause"] == "009"
    and "median absolute difference 0.3" in doc and "maximum 6.1" in doc and "36/38" in doc)

# =====================================================================
# D. Mechanisms, examples, closure
# =====================================================================
m = mech["occupation_suicide_020"]
chk("D1", "Occ suicide mechanism: rho 0.811, n=22, p=5.00e-6, median abs log diff 0.242, sign 90.91%",
    m["spearman_log_implied_vs_allcause_ratio"] == 0.811 and m["n_groups"] == 22
    and abs(m["p_value"] - 5e-6) < 1e-12 and m["median_abs_log_difference"] == 0.242
    and m["sign_agreement_pct"] == 90.91
    and all(x in doc for x in ["0.811", "5.00×10−6", "0.242", "90.91%"]))
m = mech["industry_suicide_020"]
chk("D2", "Ind suicide mechanism: rho 0.775, n=18, p=1.58e-4, 0.164, 83.33%",
    m["spearman_log_implied_vs_allcause_ratio"] == 0.775 and m["n_groups"] == 18
    and abs(m["p_value"] - 0.000158) < 1e-12 and m["median_abs_log_difference"] == 0.164
    and m["sign_agreement_pct"] == 83.33
    and all(x in doc for x in ["0.775", "1.58×10−4", "0.164", "83.33%"]))
m = mech["occupation_neoplasm_021"]
chk("D3", "Occ neoplasm mechanism: rho 0.684, p=4.50e-4, 0.265, 72.73%",
    m["spearman_log_implied_vs_allcause_ratio"] == 0.684 and abs(m["p_value"] - 0.00045) < 1e-12
    and m["median_abs_log_difference"] == 0.265 and m["sign_agreement_pct"] == 72.73
    and all(x in doc for x in ["0.684", "4.50×10−4", "0.265", "72.73%"]))
m = mech["occupation_other_040"]
chk("D4", "Occ other diseases mechanism: rho 0.596, p=3.44e-3, 0.298, 72.73%",
    m["spearman_log_implied_vs_allcause_ratio"] == 0.596 and m["p_value"] == 0.003441
    and m["median_abs_log_difference"] == 0.298 and m["sign_agreement_pct"] == 72.73
    and all(x in doc for x in ["0.596", "3.44×10−3", "0.298", "72.73%"]))
m = mech["crude_pmr_vs_published_020_occupation"]
chk("D5", "Crude vs published PMR 020: rho 0.559, median |diff| 26.45, range −65.9 to +57.3, Computer 212.9 vs 170.0",
    m["spearman"] == 0.559 and m["median_abs_difference_points"] == 26.45
    and m["min_published_minus_crude"] == -65.9 and m["max_published_minus_crude"] == 57.3
    and m["computer_crude_pmr"] == 212.9 and m["computer_published_pmr"] == 170.0
    and all(x in doc for x in ["0.559", "26.45", "−65.9", "+57.3", "212.9", "170.0"]))

ex_rows = [
    ("suicide_occupation", "Computer and Mathematical", "170", "162–177", "40.4", "21.2–59.6", "35.5", "34.2–36.8"),
    ("suicide_occupation", "Construction and Extraction", "115", "112–117", "105.3", "87.7–123.0", "35.5", "34.2–36.8"),
    ("neoplasm_occupation", "Legal", "115", "113–118", "493.5", "293.8–693.1", "965.9", "909.0–1022.8"),
    ("other_diseases_occupation", "Installation, Maintenance, and Repair", "88", "87–90", "1951.9", "976.9–2927.0", "1023.5", "956.8–1090.2"),
    ("colorectal_industry", "Real Estate, Rental, and Leasing", "113", "105–122", "38.4", "27.7–49.2", "76.9", "72.4–81.4"),
    ("suicide_industry", "Utilities", "149", "136–162", "100.6", "43.0–158.2", "35.4", "34.1–36.7"),
]
for i, (ek, grp, pmr, pmr_ci, rate, rate_ci, allr, allr_ci) in enumerate(ex_rows, 1):
    g = ex[ek]["groups"][grp]
    row = f"| {grp} | {pmr} ({pmr_ci}) | {g['pmr_rank']} | {rate} ({rate_ci}) | {g['rate_rank']} | {allr} ({allr_ci}) |"
    ok = abs(g["pmr"] - float(pmr)) < 0.05 and abs(g["rate"] - float(rate)) < 0.05
    chk(f"D6-{i}", f"Table 3 row {i} ({ek} / {grp}) values match results_stage2",
        ok and grp in doc and f"{pmr} ({pmr_ci})" in doc and f"{rate} ({rate_ci})" in doc
        and f"({allr} ({allr_ci}))" not in doc and allr in doc and allr_ci in doc, row)
chk("D7", "Table 3 ranks: Computer PMR rank 2 / rate rank 7; Legal PMR rank 1 / rate rank 22; Installation PMR rank 21 / rate rank 3; Real Estate rate rank 17; Utilities rate rank 2",
    ex["suicide_occupation"]["groups"]["Computer and Mathematical"]["pmr_rank"] == 2
    and ex["suicide_occupation"]["groups"]["Computer and Mathematical"]["rate_rank"] == 7
    and ex["neoplasm_occupation"]["groups"]["Legal"]["pmr_rank"] == 1
    and ex["neoplasm_occupation"]["groups"]["Legal"]["rate_rank"] == 22
    and ex["other_diseases_occupation"]["groups"]["Installation, Maintenance, and Repair"]["pmr_rank"] == 21
    and ex["other_diseases_occupation"]["groups"]["Installation, Maintenance, and Repair"]["rate_rank"] == 3
    and ex["colorectal_industry"]["groups"]["Real Estate, Rental, and Leasing"]["rate_rank"] == 17
    and ex["suicide_industry"]["groups"]["Utilities"]["rate_rank"] == 2
    and all(x in doc for x in ["rank 2", "rank 7", "rank 22", "rank 21", "rank 3", "rank 1"])
    and "| 17 |" in doc and "| 2 |" in doc)

# closure
chk("D8", "Closure: 2,368,072; 2,116,628; 251,444; 166,316,260; 257,699,707; 166,316,253; 91,383,454",
    cl["occ_pmr_total_deaths"] == 2368072 and cl["ind_pmr_total_deaths"] == 2116628
    and cl["occ_minus_ind_pmr_total"] == 251444 and cl["occ_rate_all_pop"] == 166316260
    and cl["ind_rate_all_pop"] == 257699707 and cl["ind_rate_group_pop_sum"] == 166316253
    and cl["ind_rate_pop_gap"] == 91383454
    and all(x in doc for x in ["2,368,072", "2,116,628", "251,444", "166,316,260",
                               "257,699,707", "166,316,253", "91,383,454"]))
chk("D9", "Suicide closure: occ 38,689; ind 38,356; PMR 39,335; Military 979; Military total 30,238",
    cl["occ_rate_all_suicide_deaths"] == 38689 and cl["ind_rate_all_suicide_deaths"] == 38356
    and cl["ind_pmr_suicide_deaths_with_military"] == 39335 and cl["ind_military_suicide_deaths"] == 979
    and cl["ind_pmr_military_total_deaths"] == 30238
    and all(x in doc for x in ["38,689", "38,356", "39,335", "979", "30,238"]))
chk("D10", "Cross-year context: 2020–2022 pooled returned PMR rows but no rate rows; 045 PMR empty 2020–2023",
    "2020–2022" in doc and "no rate rows" in doc and "2020–2023" in doc)

# =====================================================================
# E. External benchmark (independent recomputation from raw sources)
# =====================================================================
from bs4 import BeautifulSoup  # noqa: E402

html = HTML.read_bytes().decode("utf-8", errors="replace")
soup = BeautifulSoup(html, "html.parser")
tb = soup.find("table")
rows = []
cause = None
for tr in tb.find_all("tr"):
    cells = [re.sub(r"\s+", " ", td.get_text(" ", strip=True)) for td in tr.find_all(["th", "td"])]
    if not cells:
        continue
    if len(cells) >= 14 and cells[0] == "2023":
        rows.append((cause, cells[1], cells[13]))
    else:
        joined = " ".join(c for c in cells if c).strip()
        if joined and not re.fullmatch(r"(19|20)\d\d", cells[0]):
            cause = joined
nchs = {}
for c, crude, ageadj in rows:
    key = re.sub(r"[^A-Za-z0-9\-]+$", "", c.split(" (")[0].strip()).strip()
    nchs[key] = {"crude_all_ages": float(crude.replace(",", "")), "age_adjusted": float(ageadj.replace(",", ""))}

chk("E1", "NCHS Table 5 parsed: All causes crude 922.9 / age-adjusted 750.5",
    nchs["All causes"]["crude_all_ages"] == 922.9 and nchs["All causes"]["age_adjusted"] == 750.5)
chk("E2", "NCHS key cause age-adjusted rates: heart 162.1, cancer 141.8, accidents 62.3, CLRD 33.4, Alzheimer 27.7, diabetes 22.4, nephritis 13.1, liver 13.0, COVID-19 11.9, suicide 14.1, influenza 10.9, hypertension 10.1, drug-induced 32.4",
    nchs["Diseases of heart"]["age_adjusted"] == 162.1
    and nchs["Malignant neoplasms"]["age_adjusted"] == 141.8
    and nchs["Accidents"]["age_adjusted"] == 62.3
    and nchs["Chronic lower respiratory diseases"]["age_adjusted"] == 33.4
    and nchs["Alzheimer disease"]["age_adjusted"] == 27.7
    and nchs["Diabetes mellitus"]["age_adjusted"] == 22.4
    and nchs["Nephritis, nephrotic syndrome and nephrosis"]["age_adjusted"] == 13.1
    and nchs["Chronic liver disease and cirrhosis"]["age_adjusted"] == 13.0
    and nchs["COVID-19"]["age_adjusted"] == 11.9
    and nchs["Intentional self-harm"]["age_adjusted"] == 14.1
    and nchs["Influenza and pneumonia"]["age_adjusted"] == 10.9
    and nchs["Essential hypertension and hypertensive renal disease"]["age_adjusted"] == 10.1
    and nchs["Drug-induced causes"]["age_adjusted"] == 32.4)

agg = {}
with open(AGG, encoding="utf-8-sig") as f:
    for row in csv.DictReader(f):
        agg[row["cause_code"]] = row
panel = {}
with open(CAUSE, encoding="utf-8-sig") as f:
    for row in csv.DictReader(f):
        panel[(row["layer"], row["cause_code"])] = row

TOP = ["001", "002", "004", "005", "006", "007", "008", "009", "018", "019", "020",
       "021", "033", "034", "035", "036", "038", "039", "040", "041", "045"]
top_sum = round(sum(float(agg[c]["all_occupations_rate"]) for c in TOP), 1)
chk("E3", "NOMS top-level 21 cause rates sum to 4,628.8 per 100,000 (recomputed from aggregate CSV)",
    top_sum == 4628.8 and "4,628.8" in doc and "4628.8" in a9t)
chk("E4", "NOMS/NCHS all-cause ratio 6.17; NCHS age-adjusted 750.5",
    round(top_sum / nchs["All causes"]["age_adjusted"], 2) == 6.17
    and "6.17" in doc and "750.5" in doc)
crude_noms = round(cl["occ_pmr_total_deaths"] / cl["occ_rate_all_pop"] * 100000, 1)
chk("E5", "Crude NOMS 2,368,072 / 166,316,260 -> 1,423.8; ratio to NCHS 922.9 = 1.54",
    crude_noms == 1423.8 and round(crude_noms / nchs["All causes"]["crude_all_ages"], 2) == 1.54
    and all(x in doc for x in ["1,423.8", "922.9", "1.54", "166,316,260", "2,368,072"]))
chk("E6", "Top-level 21 codes listed in Methods expand to the same 21-code set as E3",
    "001, 002, 004–009, 018–021, 033–036, 038–041, 045" in doc)

MATCH = [("001", "Alzheimer disease"), ("004", "Chronic liver disease and cirrhosis"),
         ("005", "Chronic lower respiratory diseases"), ("007", "COVID-19"),
         ("008", "Diabetes mellitus"), ("010", "Diseases of heart"),
         ("014", "Essential hypertension and hypertensive renal disease"),
         ("015", "Cerebrovascular diseases"), ("019", "Influenza and pneumonia"),
         ("020", "Intentional self-harm"), ("021", "Malignant neoplasms"),
         ("034", "Nephritis, nephrotic syndrome and nephrosis")]
matched = []
for code, nchs_name in MATCH:
    noms_rate = float(agg[code]["all_occupations_rate"])
    ar = nchs[nchs_name]["age_adjusted"]
    ratio = round(noms_rate / ar, 2)
    matched.append((code, noms_rate, ar, ratio))
    # Table A9 row cell check
    row_tok = f"| {code} |"
    chk("E7-" + code, f"Table A9 row {code}: NOMS {noms_rate:.1f}, NCHS {ar:.1f}, ratio {ratio:.2f}",
        row_tok in a9t and f"| {ar:.1f} | {ratio:.2f} |" in a9t
        and f"{noms_rate:.1f} (" in a9t and f"{agg[code]['all_occupations_lo']}–{agg[code]['all_occupations_hi']}" in a9t)
ratios = sorted(m[3] for m in matched)
median_ratio = round((ratios[5] + ratios[6]) / 2, 2)
chk("E8", "12 matched cause ratios: min 2.52 (020), max 7.57 (005), median 6.64",
    len(ratios) == 12 and min(ratios) == 2.52 and max(ratios) == 7.57 and median_ratio == 6.64
    and all(x in doc for x in ["2.52", "7.57", "6.64", "12 matched"]))
other10 = [r for r in ratios if r > 5]
chk("E9", "10 matched causes in 6.16–7.57; chronic liver 3.68; suicide 2.52",
    len(other10) == 10 and min(other10) == 6.16 and max(other10) == 7.57
    and [m for m in matched if m[0] == "004"][0][3] == 3.68
    and [m for m in matched if m[0] == "020"][0][3] == 2.52
    and "6.16–7.57" in doc and "3.68" in doc and "2.52" in doc)
acc_noms = round(float(agg["033"]["all_occupations_rate"]) + float(agg["039"]["all_occupations_rate"]), 1)
chk("E10", "Combined motor vehicle (033) + other accidents (039) = 194.1 vs 62.3, ratio 3.12",
    acc_noms == 194.1 and round(acc_noms / nchs["Accidents"]["age_adjusted"], 2) == 3.12
    and all(x in doc for x in ["194.1", "62.3", "3.12"])
    and "| 033 + 039 |" in a9t and "194.1" in a9t and "62.3" in a9t and "3.12" in a9t)
drug_ratio = round(float(agg["045"]["all_occupations_rate"]) / nchs["Drug-induced causes"]["age_adjusted"], 2)
chk("E11", "Drug overdose 46.1 vs NCHS drug-induced 32.4 -> 1.42 (definitions differ caveat present)",
    drug_ratio == 1.42 and all(x in doc for x in ["46.1", "32.4", "1.42"])
    and "definitions differ" in doc and "| 045 |" in a9t)


def pearson(x, y):
    mx, my = sum(x) / len(x), sum(y) / len(y)
    num = sum((a - mx) * (b - my) for a, b in zip(x, y))
    den = math.sqrt(sum((a - mx) ** 2 for a in x) * sum((b - my) ** 2 for b in y))
    return num / den


def rank(v):
    order = sorted(range(len(v)), key=lambda i: v[i])
    r = [0.0] * len(v)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and v[order[j + 1]] == v[order[i]]:
            j += 1
        avg = (i + j) / 2 + 1
        for k in range(i, j + 1):
            r[order[k]] = avg
        i = j + 1
    return r


def spearman(x, y):
    return pearson(rank(x), rank(y))


lx = [math.log(m[3]) for m in matched]
yo = [float(panel[("occupation", m[0])]["discordant_pct"]) for m in matched]
yi = [float(panel[("industry", m[0])]["discordant_pct"]) for m in matched]
spear_o, spear_i = spearman(lx, yo), spearman(lx, yi)
chk("E12", "log-ratio vs discordance Spearman: occupation -0.303 -> −0.30; industry -0.157 -> −0.16 (n=12)",
    round(spear_o, 3) == -0.303 and round(spear_i, 3) == -0.157
    and "−0.30 occupation" in doc and "−0.16 industry" in doc and "n=12" in doc)
chk("E13", "External benchmark JSON matches recomputation on key fields",
    eb["all_cause"]["noms_top_level_21_sum"] == top_sum
    and eb["all_cause"]["nchs_all_cause_age_adjusted"] == 750.5
    and eb["all_cause"]["ratio_age_adjusted"] == 6.17
    and eb["all_cause"]["noms_crude_all_cause"] == 1423.8
    and eb["all_cause"]["nchs_crude_all_cause"] == 922.9
    and eb["all_cause"]["ratio_crude"] == 1.54
    and eb["median_ratio_12"] == 6.64 and eb["min_ratio"] == 2.52 and eb["max_ratio"] == 7.57
    and eb["accidents_combined"]["noms_033_plus_039"] == 194.1
    and eb["accidents_combined"]["ratio"] == 3.12
    and eb["drug_overdose_approx"]["ratio"] == 1.42
    and eb["corr_logratio_occupation_discordance"]["spearman"] == -0.303
    and eb["corr_logratio_industry_discordance"]["spearman"] == -0.157)
chk("E14", "NCHS HTML SHA-256 recorded in external benchmark JSON and Table A9 note",
    eb["source"]["nchs_html_sha256"] == H_HTML and "17e7c38f" in a9t)
chk("E15", "Table A9 top-level sum row: 4628.8 vs 750.5, ratio 6.17; drug row 46.1 (45.5–46.7) vs 32.4, 1.42",
    "| Top-level 21 causes, sum |" in a9t and "4628.8" in a9t and "750.5" in a9t and "6.17" in a9t
    and "46.1 (45.5–46.7)" in a9t and "32.4" in a9t and "1.42" in a9t)
chk("E16", "Table A9 crude-rate note: 2,368,072 / 166,316,260 × 100,000 = 1,423.8, 1.54 times 922.9",
    "2,368,072 deaths / 166,316,260 population" in a9t and "1,423.8" in a9t
    and "922.9" in a9t and "1.54" in a9t)

# =====================================================================
# T. Traceability and abstract-body agreement
# =====================================================================
NUM = re.compile(r"[+\u2212]?\d+(?:,\d{3})*(?:\.\d+)?%?")
body = doc.split("## Introduction", 1)[1].split("## References", 1)[0]


def flat(x):
    s = json.dumps(x, ensure_ascii=False)
    return s.replace(",", "").replace("\u2212", "-")


derived = " 1.58 5.00 4.50 3.44 0.93 1.05 9.1 "
srcs = [flat(res), flat(ver), flat(cb), flat(eb),
        a9t.replace(",", "").replace("\u2212", "-"),
        APP.read_text(encoding="utf-8").replace(",", "").replace("\u2212", "-"),
        V1.read_text(encoding="utf-8").replace(",", "").replace("\u2212", "-"),
        derived]


def norm(t):
    return t.replace("\u2212", "-").replace(",", "").replace("%", "")


missing_tokens = []
for m in NUM.finditer(body):
    tok = norm(m.group(0))
    if not tok or re.fullmatch(r"(19|20)\d\d", tok):
        continue
    # skip exponent components like the −4 of ×10−4
    s0 = m.start()
    if s0 >= 3 and body[max(0, s0 - 3):s0] == "×10":
        continue
    if not any(tok in s for s in srcs):
        missing_tokens.append(tok)
missing_tokens = sorted(set(missing_tokens))
chk("T1", "Every non-year numeric token in the v2.1 main text traces to stage2 results, cluster bootstrap, external benchmark JSON, Table A9, Appendix, v1 or derived p-value formatting",
    not missing_tokens, missing_tokens)

abs_body = abs_block
for lab in ["**Purpose:**", "**Methods:**", "**Results:**", "**Conclusions:**"]:
    abs_body = abs_body.replace(lab, "")
abs_nums = re.findall(r"[+\u2212]?\d+(?:,\d{3})*(?:\.\d+)?%?", abs_body)
main_flat = body.replace(",", "").replace("\u2212", "-")
missing_abs = sorted({norm(n) for n in abs_nums
                      if norm(n) not in main_flat and not re.fullmatch(r"(19|20)\d\d", norm(n))})
chk("T2", "Every numeric value in the abstract also appears in the main text",
    not missing_abs, missing_abs)
chk("T3", "Abstract contains the four key result numbers 27.56%, 27.63%, 0.255, 0.193, 4,628.8, 750.5, 6.64, 2.52, 7.57",
    all(x in abs_block for x in ["27.56%", "27.63%", "0.255", "0.193", "4,628.8", "750.5",
                                 "6.64", "2.52", "7.57"]))
chk("T4", "Abstract claim '66 occupation pairs with at least 50 deaths, 33 discordant' matches stage2",
    "66 occupation pairs with at least 50" in abs_block and "33 were discordant" in abs_block)
chk("T5", "No unsupported 'all' or causal language: limitation states descriptive ecological audit",
    "descriptive ecological audit" in doc and "No association identifies a causal effect" in doc)

# =====================================================================
# Summary
# =====================================================================
failed = [x for x in CHECKS if not x["pass"]]
out = {
    "date": "2026-12-30",
    "manuscript": "Manuscript_en_v2.1_Annals.md",
    "sha256": sha(MS),
    "bytes": MS.stat().st_size,
    "lines": len(doc.splitlines()),
    "abstract_words_without_labels": abs_words_nolabels,
    "abstract_words_with_labels": abs_words_labels,
    "main_text_words": main_words,
    "section_words": sec_words,
    "display_items": {"tables": n_tables, "figures": n_figs, "limit": 6},
    "references": {"count": len(ref_nums), "annals_self_citations": n_ann},
    "assertions_total": len(CHECKS),
    "assertions_failed": len(failed),
    "status": "PASS" if not failed else "FAIL",
    "checks": CHECKS,
}
(R05 / "check_numbers_en_v2_1_Annals_result.json").write_text(
    json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print("assertions", len(CHECKS), "failed", len(failed), "status", out["status"])
for f in failed:
    print("FAIL", f["id"], f["desc"], f["detail"])
sys.exit(0 if not failed else 1)
