# -*- coding: utf-8 -*-
"""Build STROBE_checklist_en_v2_Annals.md for Manuscript_en_v2_Annals.md and
verify every line anchor against the frozen manuscript (Annals of Epidemiology)."""
import hashlib
import io
import json
import re
import sys

BASE = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-职业死亡测量审计"
MANU = BASE + r"\Manuscript_en_v2_Annals.md"
APP = BASE + r"\Appendix_en_v2_JOH.md"
A9 = BASE + r"\Supplementary_Table_A9_Annals_v2.md"
OUT = BASE + r"\STROBE_checklist_en_v2_Annals.md"
RES = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round020_noms\retreat_r05\build_strobe_v2_annals_result.json"

checks = []
fails = []


def check(cond, msg):
    checks.append({"name": msg, "pass": bool(cond)})
    if not cond:
        fails.append(msg)


raw = open(MANU, "rb").read()
text = raw.replace(b"\r\n", b"\n").decode("utf-8")
lines = text.splitlines()
sha = hashlib.sha256(raw).hexdigest()
check(sha == "4cec157d14aace8431df5e17bca8b437bcd8c67b19a18f64ffbc0db3cfe352c1",
      "manuscript SHA-256 is the frozen v2 value")
check(len(raw) == 37264, f"manuscript bytes {len(raw)} == 37264")
check(len(lines) == 213, f"manuscript line count {len(lines)} == 213")

app_raw = open(APP, "rb").read()
app_text = app_raw.replace(b"\r\n", b"\n").decode("utf-8")
a9_text = open(A9, "rb").read().replace(b"\r\n", b"\n").decode("utf-8")
check(hashlib.sha256(app_raw).hexdigest() == "f63fd829f13460524ab2620d1098ddeb76697f06b7fb165ce8e52eb6b4aa30b4",
      "Appendix_en_v2_JOH.md SHA-256 frozen")
for i in range(1, 9):
    check(f"Table A{i}" in app_text, f"appendix contains Table A{i}")
check("Supplementary Table A9" in a9_text and "Not applicable" in text, "A9 and N/A token exist")

# Abstract and structure counts
abs_block = text.split("## Abstract", 1)[1].split("**Keywords:**", 1)[0]
abs_words_labels = len(abs_block.split())
abs_words_nolabels = len(re.sub(r"\*\*(Purpose|Methods|Results|Conclusions):\*\*", "", abs_block).split())
check(abs_words_nolabels == 191, f"abstract words without headings {abs_words_nolabels} == 191")
check(abs_words_labels == 195, f"abstract words with headings {abs_words_labels} == 195")
check(all(k in abs_block for k in ["**Purpose:**", "**Methods:**", "**Results:**", "**Conclusions:**"]),
      "abstract uses Purpose/Methods/Results/Conclusions headings")

kw_line = [l for l in lines if l.startswith("**Keywords:**")][0]
kw = [k.strip() for k in kw_line.split("**Keywords:**", 1)[1].split(";") if k.strip()]
check(len(kw) == 7, f"keyword count {len(kw)} == 7")

refs = [l for l in lines if re.match(r"^\d+\. ", l)]
check(len(refs) == 27 and refs[0].startswith("1. ") and refs[-1].startswith("27. "),
      f"references numbered 1..27, count={len(refs)}")
check(refs[24].startswith("25. von Elm E") and "STROBE" in refs[24], "reference 25 is the STROBE statement")
annals_idx = [i + 1 for i, r in enumerate(refs) if "Ann Epidemiol" in r]
check(annals_idx == [6, 12, 13, 14, 24], f"Annals of Epidemiology self-citations {annals_idx}")
check("Kochanek" in refs[26], "reference 27 is the NCHS source")

tables = [i + 1 for i, l in enumerate(lines) if l.startswith("**Table ")]
figs = [i + 1 for i, l in enumerate(lines) if l.startswith("**Figure ")]
check(tables == [151, 177, 190], f"table captions {tables}")
check(figs == [205, 207, 209], f"figure legends {figs}")

# Main text word counts by section (same rules as check_numbers_en_v2_Annals.py)
body_sec = "## Introduction\n" + text.split("## Introduction", 1)[1].split("## Abbreviations", 1)[0]
sec_words = {}
for name in ["Introduction", "Methods", "Results", "Discussion", "Conclusions"]:
    m = re.search(rf"## {name}\n(.*?)(?=\n## |\Z)", body_sec, re.S)
    s = m.group(1)
    sc = re.sub(r"\[[0-9,–\-]+\]", " ", s)
    sc = re.sub(r"[\*#`]", " ", sc)
    sec_words[name] = len([w for w in sc.split() if re.search(r"[A-Za-z0-9]", w)])
main_words = sum(sec_words.values())
check(main_words == 2926, f"main text words {main_words} == 2926")
check(sec_words == {"Introduction": 401, "Methods": 866, "Results": 996, "Discussion": 591, "Conclusions": 72},
      f"section word counts {sec_words}")
check(3000 - main_words == 74, "headroom to 3,000-word limit == 74")

ROWS = [
    ("1a",
     "Indicate the study design in the title or abstract with a commonly used term",
     "L1, L5–L11",
     "Reported",
     "Title states \"a cross-sectional measurement audit of the National Occupational Mortality Surveillance system\". Abstract Purpose and Methods describe a measurement audit of 290 cached NOMS responses comparing PMRs and age-adjusted mortality rates. No causal terms."),
    ("1b",
     "Provide an informative and balanced summary of what was done and found in the abstract",
     "L3–L11",
     "Reported",
     "Structured abstract of 191 words (195 with headings) under Purpose, Methods, Results and Conclusions. Reports 290 cached responses, 37 analysable causes, 802 occupation pairs, 619 industry pairs, discordance 27.56% and 27.63% under the primary definition, median Spearman correlations 0.255 and 0.193, 33 of 66 high-information occupation pairs, point-estimate definitions 40.02% and 44.75%, top-level NOMS sum 4,628.8 versus 750.5 nationally, matched cause ratios 2.52 to 7.57 (median 6.64) and a cautious conclusion."),
    ("2",
     "Explain the scientific background and rationale for the investigation",
     "L17–L23",
     "Reported",
     "NOMS and Worker Health Charts background and death-certificate coding limits [1–6]. PMR versus rate definitions, CPS workforce denominator, healthy worker survivor effect and time-scale choice [3,7–14]. Recent NOMS and occupational mortality studies [15–24]. Explicit gap at L23: earlier work did not quantify disagreement across the current full cause list and both layers, nor compare published rate levels with national rates."),
    ("3",
     "State specific objectives, including any prespecified hypotheses",
     "L23",
     "Reported",
     "Four descriptive questions: (1) how often PMRs and age-adjusted rates disagree on the high classification and in which direction; (2) rank correlation and top-list appearances; (3) persistence under alternative definitions and in high-information groups; (4) how all-cause composition and NOMS rate levels relative to national rates condition interpretation, and what availability gaps affect comparison. No causal hypothesis."),
    ("4",
     "Present key elements of study design early in the paper",
     "L1, L27–L33, L37–L49",
     "Reported",
     "Cross-sectional measurement audit of publicly available 2023 NOMS aggregate tables. 290 cached responses, 37 causes, 802 occupation pairs, 619 industry pairs. Aggregate data only, no individual identifiers. Definition A and alternatives B–F, statistical measurement, external benchmark and robustness checks described before the Results."),
    ("5",
     "Describe the setting, locations, and relevant dates, including periods of recruitment, exposure, follow-up, and data collection",
     "L29",
     "Reported",
     "US national NOMS tables from NIOSH Worker Health Charts accessed on 27 December 2026. 2023 cross-section includes decedents aged 18–90 years from 50 states and the District of Columbia. Earlier 2020–2022 coverage and cross-year description are background only (L49, L79, L93)."),
    ("6a",
     "Give the eligibility criteria, and the sources and methods of selection of participants",
     "L29, L33",
     "Reported",
     "All 42 public 2023 cause categories screened. Paired exact label matches in both PMR and rate tables. Excluded All Occupations, All Industries, Military and Housewife from primary pairs. Causes 022, 023, 037 and 042 were empty in both tables and 045 had an empty PMR table with rate available. A cause was analysable if at least eight matched groups had both metrics, giving 802 occupation pairs and 619 industry pairs."),
    ("6b",
     "For matched studies, give matching criteria and number of exposed and unexposed",
     "—",
     "N/A",
     "No matched exposed/unexposed design. The analysis compares two published metrics within the same aggregate cause-group cell (L33, L37)."),
    ("7",
     "Clearly define all outcomes, exposures, predictors, potential confounders, and effect modifiers",
     "L33, L37–L41",
     "Reported",
     "Outcomes: PMR high, rate high, discordant, direction category. PMR and age-adjusted rate taken as published with 95% CIs. All-cause mortality ratio and implied PMR-to-rate factor defined through the composition identity (L41). Definition A and alternatives B–F defined (L37). No exposure variable or individual confounder adjustment. NOMS rate denominator and standard-population limits described at L33."),
    ("8",
     "Give diagnostic criteria, if applicable",
     "L37",
     "Reported",
     "Definition A: PMR lower 95% confidence limit above 100 and rate lower 95% confidence limit above the published All Occupations (occupation layer) or All Industries (industry layer) point estimate. B strict interval comparison. C point estimate for both. D and E mixed interval-point rules. F industry All Occupations reference. Discordant = one metric classifies the group high and the other does not. Fixed-threshold descriptive rule, not a formal test; all definitions prespecified."),
    ("9",
     "Describe any efforts to address potential sources of bias",
     "L33, L49, L79, L93",
     "Reported",
     "Label-match and special-group audit (L33). Leaf-only analysis, high-information subsets (relative CI width and cause-specific death counts), alternative industry reference, cross-year availability audit and closure arithmetic (L49, L79). Independent re-verification script with its own parser and implementations and six live queries (L49). Limitations include death-certificate coding, suppression and missing tables (L93)."),
    ("10",
     "Explain how the study size was arrived at",
     "L33, L55",
     "Reported",
     "Full census of public 2023 NOMS tables: 42 cause categories screened, 37 analysable causes, 802 occupation pairs and 619 industry pairs. No sampling or power calculation."),
    ("11",
     "Explain how quantitative variables were handled in the analyses",
     "L37, L41",
     "Reported",
     "PMR and rate analysed as published (age-adjusted). Wilson 95% CIs for percentages; Spearman rank correlation and Kendall τ-b; bootstrap median interval (10,000 resamples, seed 20261227); relative CI width (upper limit minus lower limit)/estimate; log transforms for composition correlations. No imputation; missing cells not treated as zero (L33, L79)."),
    ("12a",
     "Describe all statistical methods, including those used to control for confounding",
     "L37–L49",
     "Reported",
     "All methods described: classification rules A–F, Wilson CIs [26], cause-level rank correlations, top-list overlap versus random expectation k squared over n, cluster bootstrap, log implied-factor correlation, crude versus published PMR comparison, external NCHS benchmark [27], closure arithmetic and independent script. Python 3.14 with standard libraries and NumPy (L49). Descriptive design, no confounding control claimed."),
    ("12b",
     "Describe any methods used to examine subgroups and interactions",
     "L33, L49, L67",
     "Reported",
     "Subgroups: occupation versus industry layers; 34 leaf versus 37 all causes; rate CI relative width below 50% or at least 50 cause-specific deaths; six illustrative causes; industry reference restricted to 18 matched groups; six selected causes across years. No interaction tests claimed."),
    ("12c",
     "Explain how missing data were addressed",
     "L33, L55, L79",
     "Reported",
     "Excluded causes and empty tables listed (L33, L79). Availability gaps: drug overdose (045) PMR empty in 2020–2023 with rate table populated; causes 022, 023, 037 and 042 empty in both 2023 tables; 2020–2022 pooled period returned PMR rows only. Label merger limited industry matches to 18 groups. No missing value treated as zero; visible label-matched pairs only (Supplementary Tables A1, A6, A7)."),
    ("12d",
     "Explain how account was taken of sampling strategy and, if appropriate, weighting",
     "L29, L41, L175",
     "Reported",
     "Aggregate administrative and registry tables, no individual sampling and no survey weights. Percentages are over paired observations; Wilson 95% CIs describe the spread across available pairs and are not cluster-adjusted, and the cause-cluster bootstrap interval is reported separately (Table 1 note L175)."),
    ("12e",
     "Describe any sensitivity analyses",
     "L37, L49, L67, L71, L79",
     "Reported",
     "Definitions B–F; leaf-only; high-information subsets; industry alternative reference; industry all-cause reference restricted to 18 matched groups; All Occupations versus All Industries aggregate comparison; cross-year background. Quantitative results reported: Definition B 27.68% and 26.17%; Definition C 40.02% and 44.75% (L67, Table 2)."),
    ("13a",
     "Report numbers of individuals/units at each stage of the study",
     "L29, L33, L55",
     "Reported",
     "290 cached responses (273 JSON, 17 HTML). 42 cause categories to 37 analysable. 802 occupation pairs from 22 civilian groups and 619 industry pairs from 18 matched civilian groups. Availability of all 42 causes in Supplementary Table A1 and closure totals in Supplementary Table A6."),
    ("13b",
     "Report reasons for non-participation at each stage",
     "L33, L55, L79",
     "Reported",
     "Five excluded causes and reasons: 022, 023, 037 and 042 empty in both tables; 045 PMR empty while rate available. Industry label merger limited matched groups to 18. Military and Housewife appear in PMR tables only. 2020–2022 pooled period returned PMR only (Supplementary Tables A1, A6, A7)."),
    ("13c",
     "Consider use of a flow diagram",
     "L33, L55, L79",
     "Reported",
     "No individual-level flow applies. Cause and group selection reported as counts in text and Supplementary Table A1; availability of all 42 cause categories tabulated."),
    ("14a",
     "Give characteristics of study participants and information on exposures and potential confounders",
     "L55–L79",
     "Reported",
     "Cause availability, group counts, PMR and age-adjusted rate values with 95% CIs by cause and group, classification shares, rank correlations, all-cause composition denominators, external benchmark, closure audit and cross-year background (Tables 1–3 and Figures 1–3; Supplementary Tables A1–A9)."),
    ("14b",
     "Indicate the number of participants with missing data for each variable of interest",
     "L33, L55, L79",
     "Reported",
     "Empty tables by cause and layer: 045 PMR empty in 2020–2023 while its rate table was populated; 022, 023, 037 and 042 empty in both 2023 tables; 2020–2022 pooled period returned PMR rows only; label merger and special groups reduced matched groups. Suppression noted in Limitations (L93) (Supplementary Tables A1, A6, A7)."),
    ("14c",
     "Summarise follow-up time",
     "—",
     "N/A",
     "Cross-sectional 2023 NOMS tables, no individual follow-up. Earlier 2020–2022 coverage and the cross-year series are descriptive background only (L29, L49, L79, L93)."),
    ("15",
     "Report numbers of outcome events or summary measures over time",
     "L55–L79",
     "Reported",
     "Main 2023 counts and percentages for 802 occupation pairs and 619 industry pairs (L59). Definition sensitivity (L67), cause-level rank correlation and discordance (L63), robustness checks (L67), all-cause composition (L71), external benchmark (L75), closure audit (L79). Tables 1–3; Figures 1–3; Supplementary Tables A2–A9."),
    ("16a",
     "Give unadjusted estimates and, if applicable, confounder-adjusted estimates and their precision",
     "L59–L79, L175",
     "Reported",
     "Unadjusted descriptive estimates of published age-adjusted PMR and rate with Wilson 95% CIs, Spearman rank correlations, bootstrap 95% intervals and p values for composition correlations. External benchmark ratios with 95% CIs from NOMS tables (L75). No confounder-adjusted model."),
    ("16b",
     "Report category boundaries when continuous variables were categorized",
     "L33, L37, L49, L67",
     "Reported",
     "42 cause categories; 37 analysable; 34 leaf; 3 group-level; 22 civilian occupation groups; 18 matched civilian industry groups; definition thresholds A–F; high-information thresholds of relative CI width below 50% or at least 50 cause-specific deaths."),
    ("16c",
     "If applicable, consider translating estimates of relative risk into absolute risk",
     "—",
     "N/A",
     "No relative risk, exposure denominator or population at risk was estimated. PMRs and age-adjusted rates are reported as published; the manuscript states that it does not estimate causal effects (L23, L93)."),
    ("17",
     "Report other analyses done, such as subgroup analyses, interaction analyses, sensitivity analyses",
     "L49, L67, L71, L75, L79",
     "Reported",
     "Seven prespecified robustness checks, definition sensitivity, leaf-only and high-information subsets, industry alternative reference, cross-year background, aggregate rate equivalence, closure audit, composition check, external benchmark and independent re-verification (Supplementary Tables A3–A9)."),
    ("18",
     "Summarise key results with reference to study objectives",
     "L97",
     "Reported",
     "Conclusions summarise disagreement on the high classification for roughly one in four cause-group pairs, weak ranking, rate levels 2.5 to 7.6 times national age-adjusted rates for matched causes, and reporting implications."),
    ("19",
     "Discuss limitations, including sources of potential bias and imprecision",
     "L93",
     "Reported",
     "Descriptive ecological audit; no recomputation of age adjustment; no individual adjustment for age, sex, race and ethnicity, education or tenure; death-certificate coding; 37 non-independent causes; suppression and missing tables; 2020–2022 coverage changes; no trend; NCHS benchmark ages and standard-population differences; no causal effect."),
    ("20",
     "Give a cautious overall interpretation of results considering objectives, limitations, multiplicity, similar studies, and other evidence",
     "L83–L91",
     "Reported",
     "Interpreted as measurement properties of publicly reported tables, not evidence that one metric is correct (L83). Compared with PMR theory [7,9], occupational epidemiology [11–14] and coding or denominator limits [5,6,24]. No causal or risk-ranking claim. Recommendations bounded to reporting practice (L89, L91)."),
    ("21",
     "Discuss the generalisability (external validity) of the study results",
     "L83, L87, L93",
     "Partial",
     "Boundaries are stated: findings are descriptive properties of the 2023 NOMS public tables (L83), NOMS rates should not be read as conventional U.S. population death rates (L87), and ratios are scale comparisons rather than individual-level validation (L93). No explicit generalisability paragraph on other surveillance systems, years or countries appears in the v2 text. Partial."),
    ("22",
     "Give the source of funding and the role of funders for the present study",
     "L105–L117",
     "Reported",
     "Declarations in the manuscript: Ethics approval not applicable (L105); Data availability with public repository URL (L107); Funding: no specific grant (L109); Competing interests: none (L111); CRediT contributions (L113); generative AI declaration (L115); Acknowledgements with no external funding (L117)."),
]

ITEM_ORDER = ["1a", "1b", "2", "3", "4", "5", "6a", "6b", "7", "8", "9", "10", "11",
              "12a", "12b", "12c", "12d", "12e", "13a", "13b", "13c", "14a", "14b",
              "14c", "15", "16a", "16b", "16c", "17", "18", "19", "20", "21", "22"]
check(len(ROWS) == 34, f"row count {len(ROWS)} == 34")
check([r[0] for r in ROWS] == ITEM_ORDER, "STROBE subitem identifiers complete and in order")
for r in ROWS:
    check(len(r) == 5, f"row {r[0]} has 5 cells")
check("|" not in "".join(c for r in ROWS for c in r), "no pipe characters inside row cells")

statuses = [r[3] for r in ROWS]
cnt_rep = statuses.count("Reported")
cnt_part = statuses.count("Partial")
cnt_pend = statuses.count("Pending")
cnt_na = statuses.count("N/A")
check((cnt_rep, cnt_part, cnt_pend, cnt_na) == (30, 1, 0, 3),
      f"status counts {(cnt_rep, cnt_part, cnt_pend, cnt_na)} == (30, 1, 0, 3)")
applicable = 34 - cnt_na
check(applicable == 31, f"applicable subitems {applicable} == 31")
pct_app = round(100 * cnt_rep / applicable, 1)
pct_all = round(100 * cnt_rep / 34, 1)
check(pct_app == 96.8, f"reported coverage of applicable subitems {pct_app} == 96.8")
check(pct_app >= 95.0, "reported coverage >= 95%")
check(pct_all == 88.2, f"reported share of all 34 subitems {pct_all} == 88.2")

# Anchor validation: every Lx or Lx–Ly must be in range; each row must hit its keyword.
KEYWORDS = {
    "1a": "cross-sectional measurement audit", "1b": "27.56", "2": "Few studies compare",
    "3": "how often PMRs and age-adjusted rates disagree", "4": "290", "5": "27 December 2026",
    "6a": "42 cause categories", "7": "Wilson", "8": "Definition B", "9": "prespecified",
    "10": "802 occupation pairs", "11": "10,000 resamples", "12a": "Python 3.14", "12b": "34 leaf",
    "12c": "Availability gaps", "12d": "not cluster-adjusted", "12e": "27.68", "13a": "290",
    "13b": "045", "13c": "Supplementary Table A1", "14a": "Table 1", "14b": "empty",
    "15": "Table 1", "16a": "95% CI", "16b": "42 cause categories", "17": "prespecified",
    "18": "roughly one in four", "19": "descriptive ecological audit",
    "20": "not evidence that one metric is correct", "21": "should not be read", "22": "no specific grant",
}


def parse_lines(loc):
    out = []
    for m in re.finditer(r"L(\d+)(?:\s*[–\-]\s*L?(\d+))?", loc):
        lo = int(m.group(1))
        hi = int(m.group(2)) if m.group(2) else lo
        out.append((lo, hi))
    return out


bad_anchors = []
missing_kw = []
for r in ROWS:
    item, loc = r[0], r[2]
    if loc == "—":
        continue
    hits = []
    for lo, hi in parse_lines(loc):
        if lo < 1 or hi > len(lines) or lo > hi:
            bad_anchors.append((item, loc))
        else:
            hits.extend(range(lo, hi + 1))
    kw = KEYWORDS[item]
    hay = "\n".join(lines[i - 1] for i in sorted(set(hits)))
    if kw.lower() not in hay.lower():
        missing_kw.append((item, kw))
check(not bad_anchors, f"all line anchors in range 1-213: {bad_anchors}")
check(not missing_kw, f"keyword anchors found: {missing_kw}")

# Supplementary table cross-checks in v2 text
for i in range(1, 10):
    tok = f"Supplementary Table A{i}" if i < 9 else "Supplementary Table A9"
    check(tok in text, f"v2 manuscript cites {tok}")

doc = []
doc.append("# STROBE checklist · Manuscript_en_v2_Annals.md")
doc.append("")
doc.append("> Date: 2026-12-30 ｜ Target journal: Annals of Epidemiology (Elsevier, Original article) ｜ Manuscript: `Manuscript_en_v2_Annals.md` (213 lines, 37,264 bytes, SHA-256 4cec157d14aace8431df5e17bca8b437bcd8c67b19a18f64ffbc0db3cfe352c1; structured abstract 191 words, 195 with headings, under Purpose/Methods/Results/Conclusions; 7 keywords; main text 2,926 words; 3 tables; 3 figure legends; 27 Vancouver references, including the STROBE statement as reference 25 and five Annals of Epidemiology self-citations at references 6, 12, 13, 14 and 24).")
doc.append("> Basis: STROBE Statement (von Elm E, Altman DG, Egger M, Pocock SJ, Gøtzsche PC, Vandenbroucke JP. 2007. PLoS Med 4(10):e296, doi:10.1371/journal.pmed.0040296; reference 25 in the manuscript) for cross-sectional studies, expanded to 34 sub-items (1a, 1b, 2–5, 6a, 6b, 7, 8, 9, 10, 11, 12a–12e, 13a–13c, 14a–14c, 15, 16a–16c, 17–22).")
doc.append("> Status: Reported = documented in the manuscript, Partial = partly documented, Pending = missing, N/A = not applicable to this study design. This checklist checks reporting completeness only; statistical validity and submission readiness are judged by the separate gates.")
doc.append("> Study design mapping: cross-sectional measurement audit of publicly available aggregate 2023 NIOSH Worker Health Charts (WHC) National Occupational Mortality Surveillance (NOMS) tables covering 37 analysable causes, 802 occupation pairs and 619 industry pairs, with an external benchmark against National Center for Health Statistics 2023 national age-adjusted rates for 12 matched causes. \"Participants\" = aggregated cause-group pairs of published PMRs and age-adjusted mortality rates; no individual participants, no follow-up, no intervention, no exposed or unexposed groups.")
doc.append("")
doc.append("## 1. Coverage summary")
doc.append("")
doc.append("| Category | Subitems | Share of applicable subitems |")
doc.append("|---|---:|---:|")
doc.append(f"| Reported | {cnt_rep} | {pct_app}% |")
doc.append(f"| Partial | {cnt_part} | {round(100 * cnt_part / applicable, 1)}% |")
doc.append(f"| Pending | {cnt_pend} | 0.0% |")
doc.append(f"| Applicable subitems total | {applicable} | 100% |")
doc.append(f"| Not applicable (with reason) | {cnt_na} | - |")
doc.append("| All subitems | 34 | - |")
doc.append("")
doc.append(f"- Reported coverage of applicable subitems is {cnt_rep}/{applicable} = {pct_app}%, which meets the minimum threshold of 95%. Measured against all 34 subitems, {cnt_rep} are Reported ({pct_all}%), {cnt_part} is Partial and {cnt_na} are Not applicable.")
doc.append("- Three subitems are Not applicable: 6b (no matched exposed/unexposed design), 14c (cross-sectional data, no individual follow-up) and 16c (no relative risk or exposure denominator estimated).")
doc.append("- One subitem is Partial: 21 (generalisability). The boundaries of the 2023 NOMS public tables and the scale-comparison status of the external benchmark are stated (L83, L87, L93), but the v2 text contains no explicit paragraph on applicability to other surveillance systems, years or countries. No subitem is Pending.")
doc.append("")
doc.append("## 2. STROBE 34-subitem mapping")
doc.append("")
doc.append("Line numbers refer to `Manuscript_en_v2_Annals.md`. L means line.")
doc.append("")
doc.append("| # | STROBE item | Manuscript location | Status | Explanation |")
doc.append("|---|---|---|---|---|")
for r in ROWS:
    doc.append("| " + " | ".join(r) + " |")
doc.append("")
doc.append("## 3. Audit notes")
doc.append("")
doc.append("- Structural counts were recomputed by `build_strobe_v2_annals.py`: 213 lines, abstract 191 words (195 with headings) under Purpose/Methods/Results/Conclusions, 7 keywords, 27 references numbered 1 to 27, 3 tables (L151, L177, L190), 3 figure legends (L205, L207, L209), main text 2,926 words (Introduction 401, Methods 866, Results 996, Discussion 591, Conclusions 72), and five Annals of Epidemiology self-citations (references 6, 12, 13, 14 and 24).")
doc.append("- Every line anchor in the mapping above is asserted against the manuscript text by `build_strobe_v2_annals.py` and re-checked by `verify_strobe_v2_annals.py`; any mismatch fails the build. Supplementary Tables A1–A8 are verified in the Supplementary Appendix (297 lines) and Supplementary Table A9 in its own file (21 lines).")
doc.append("- The checklist changes no manuscript value or conclusion. The frozen manuscript SHA-256 is 4cec157d14aace8431df5e17bca8b437bcd8c67b19a18f64ffbc0db3cfe352c1.")
doc.append("- Items 6b, 14c, 16c are N/A and are not counted as satisfied. Item 21 is Partial and is counted in the denominator.")
doc.append("")
doc.append("## 4. Revision note")
doc.append("")
doc.append("This checklist corresponds to the Annals of Epidemiology Original article format (main text limit 3,000 words, structured abstract up to 200 words, up to 6 display items, Vancouver bracketed references) and to the Annals v2 text: main text 2,926 words, abstract 191/195 words, 7 keywords, 3 tables, 3 figure legends, 27 references including five Annals of Epidemiology self-citations (references 6, 12, 13, 14 and 24) and the STROBE statement (reference 25), Supplementary Tables A1–A9. The explicit sentence on applicability to other surveillance systems is not present in the v2 text, so item 21 is Partial, and 14c and 16c are marked N/A. Line anchors were read from the v2 files on 2026-12-30.")
doc.append("")

out_text = "\n".join(doc) + "\n"
for bad in ["Chengxuan", "Weihua", "cumt", "ORCID", "Xuzhou", "China University", "wangchengxuanjunhui",
            "16263597", "JOEM", "Journal of Occupational and Environmental Medicine", "AJIM",
            "Manuscript_en_v1_JOEM", "Manuscript_en_v2_JOH", "Appendix_en_v2_JOH.md"]:
    check(bad not in out_text, f"no residue {bad!r} in checklist")
for ch in ["；", "——"]:
    check(ch not in out_text, f"writing_check forbidden char {ch!r} absent")

io.open(OUT, "w", encoding="utf-8", newline="\n").write(out_text)

result = {
    "output": OUT,
    "output_bytes": len(out_text.encode("utf-8")),
    "output_lines": len(out_text.splitlines()),
    "manuscript_sha256": sha,
    "manuscript_lines": len(lines),
    "manuscript_bytes": len(raw),
    "abstract_words_without_headers": abs_words_nolabels,
    "abstract_words_with_headers": abs_words_labels,
    "keyword_count": len(kw),
    "reference_count": len(refs),
    "annals_self_citations": len(annals_idx),
    "tables": len(tables),
    "figures": len(figs),
    "main_text_words": main_words,
    "section_words": sec_words,
    "rows": len(ROWS),
    "status_counts": {"Reported": cnt_rep, "Partial": cnt_part, "Pending": cnt_pend, "N/A": cnt_na},
    "applicable_reported_pct": pct_app,
    "all_items_reported_pct": pct_all,
    "assertions": {"total": len(checks), "failed": len(fails), "fails": fails, "checks": checks},
}
io.open(RES, "w", encoding="utf-8", newline="\n").write(json.dumps(result, ensure_ascii=False, indent=2))
print("STROBE v2 written", OUT, "checks", len(checks), "fails", len(fails))
print("status", result["status_counts"], "coverage", pct_app, pct_all)
print("bytes", result["output_bytes"], "lines", result["output_lines"])
if fails:
    for f in fails:
        print("FAIL:", f)
    sys.exit(1)
