# -*- coding: utf-8 -*-
"""Derive check_numbers_en_v2_1_Annals.py from the frozen v2 reconciliation script.

Every replacement asserts an exact hit count so the v2 logic is carried over
verbatim except for the v2.1 manuscript hash, word counts, p-value formatting
and the accepted P1/P2 revision assertions.
"""
from pathlib import Path

R05 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round020_noms\retreat_r05")
src = (R05 / "check_numbers_en_v2_Annals.py").read_text(encoding="utf-8")

REPL = [
    ('"""R-05 v2 number reconciliation for Manuscript_en_v2_Annals.md (Annals of Epidemiology).',
     '"""R-05 v2.1 number reconciliation for Manuscript_en_v2.1_Annals.md (Annals of Epidemiology).'),
    ('MS = D3 / "Manuscript_en_v2_Annals.md"',
     'MS = D3 / "Manuscript_en_v2.1_Annals.md"\nMS2 = D3 / "Manuscript_en_v2_Annals.md"'),
    ('H_MS = "4cec157d14aace8431df5e17bca8b437bcd8c67b19a18f64ffbc0db3cfe352c1"',
     'H_MS = "c5cfb55529fe33124ceab2e940f791ad3e81242197997846bf9661ed6249a3f8"\nH_MS2 = "4cec157d14aace8431df5e17bca8b437bcd8c67b19a18f64ffbc0db3cfe352c1"'),
    ('''chk("I1", "Manuscript_en_v2_Annals.md frozen: 37,264 bytes, 213 lines, SHA-256 4cec157d...",
    sha(MS) == H_MS and MS.stat().st_size == 37264 and len(doc.splitlines()) == 213,
    {"sha": sha(MS), "bytes": MS.stat().st_size, "lines": len(doc.splitlines())})''',
     '''chk("I1", "Manuscript_en_v2.1_Annals.md frozen: 37,777 bytes, 213 lines, SHA-256 c5cfb555...",
    sha(MS) == H_MS and MS.stat().st_size == 37777 and len(doc.splitlines()) == 213,
    {"sha": sha(MS), "bytes": MS.stat().st_size, "lines": len(doc.splitlines())})
chk("I1b", "Manuscript_en_v2_Annals.md (v2) frozen unchanged: 37,264 bytes, 213 lines, SHA-256 4cec157d...",
    sha(MS2) == H_MS2 and MS2.stat().st_size == 37264
    and len(MS2.read_text(encoding="utf-8").splitlines()) == 213)'''),
    ('''chk("S17", "Abstract <= 200 words: 191 without labels / 195 with labels",
    abs_words_nolabels == 191 and abs_words_labels == 195 and abs_words_nolabels <= 200,
    {"without_labels": abs_words_nolabels, "with_labels": abs_words_labels})''',
     '''chk("S17", "Abstract <= 200 words: 194 without labels / 198 with labels",
    abs_words_nolabels == 194 and abs_words_labels == 198 and abs_words_nolabels <= 200,
    {"without_labels": abs_words_nolabels, "with_labels": abs_words_labels})'''),
    ('''chk("S18", "Main text 2,926 words <= 3,000; Introduction 401, Methods 866, Results 996, Discussion 591, Conclusions 72",
    main_words == 2926 and sec_words == {"Introduction": 401, "Methods": 866, "Results": 996,
                                         "Discussion": 591, "Conclusions": 72},
    sec_words)
chk("S19", "Body word headroom to 3,000 limit is 74 words", 3000 - main_words == 74)''',
     '''chk("S18", "Main text 2,997 words <= 3,000; Introduction 406, Methods 881, Results 1,013, Discussion 625, Conclusions 72",
    main_words == 2997 and sec_words == {"Introduction": 406, "Methods": 881, "Results": 1013,
                                         "Discussion": 625, "Conclusions": 72},
    sec_words)
chk("S19", "Body word headroom to 3,000 limit is 3 words", 3000 - main_words == 3)'''),
    ('''chk("S30", "No causal overclaim phrase 'caused by' and 'causes' used only for causes of death",
    "caused by" not in doc.lower())''',
     '''chk("S30", "No causal overclaim phrase 'caused by' and 'causes' used only for causes of death",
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
    and round(27.56 - 26.63, 2) == 0.93 and round(27.63 - 26.58, 2) == 1.05)'''),
    ('chk("D1", "Occ suicide mechanism: rho 0.811, n=22, p=5.0e-6, median abs log diff 0.242, sign 90.91%",',
     'chk("D1", "Occ suicide mechanism: rho 0.811, n=22, p=5.00e-6, median abs log diff 0.242, sign 90.91%",'),
    ('    and all(x in doc for x in ["0.811", "5.0×10−6", "0.242", "90.91%"]))',
     '    and all(x in doc for x in ["0.811", "5.00×10−6", "0.242", "90.91%"]))'),
    ('chk("D2", "Ind suicide mechanism: rho 0.775, n=18, p=1.58e-4, 0.164, 83.33%",',
     'chk("D2", "Ind suicide mechanism: rho 0.775, n=18, p=1.58e-4, 0.164, 83.33%",'),
    ('    and all(x in doc for x in ["0.775", "1.58×10−4", "0.164", "83.33%"]))',
     '    and all(x in doc for x in ["0.775", "1.58×10−4", "0.164", "83.33%"]))'),
    ('chk("D3", "Occ neoplasm mechanism: rho 0.684, p=4.5e-4, 0.265, 72.73%",',
     'chk("D3", "Occ neoplasm mechanism: rho 0.684, p=4.50e-4, 0.265, 72.73%",'),
    ('    and all(x in doc for x in ["0.684", "4.5×10−4", "0.265", "72.73%"]))',
     '    and all(x in doc for x in ["0.684", "4.50×10−4", "0.265", "72.73%"]))'),
    ('chk("D4", "Occ other diseases mechanism: rho 0.596, p=0.003441, 0.298, 72.73%",',
     'chk("D4", "Occ other diseases mechanism: rho 0.596, p=3.44e-3, 0.298, 72.73%",'),
    ('    and all(x in doc for x in ["0.596", "0.003441", "0.298", "72.73%"]))',
     '    and all(x in doc for x in ["0.596", "3.44×10−3", "0.298", "72.73%"]))'),
    ('derived = (" 1.58 9.1 " + " ".join(str(x) for x in [5.0, 4.5]) + " ")',
     'derived = " 1.58 5.00 4.50 3.44 0.93 1.05 9.1 "'),
    ('''for layer, tag, n, pct, lo, hi, tok in [("occupation", "occ", 196, 26.63, 23.56, 29.94,
                                         "196 discordant occupation pairs (26.63%; 23.56–29.94)"),
                                        ("industry", "ind", 151, 26.58, 23.12, 30.37,
                                         "151 industry pairs (26.58%; 23.12–30.37)")]:''',
     '''for layer, tag, n, pct, lo, hi, tok in [("occupation", "occ", 196, 26.63, 23.56, 29.94,
                                         "196 of 736 discordant occupation pairs (26.63%; 23.56–29.94)"),
                                        ("industry", "ind", 151, 26.58, 23.12, 30.37,
                                         "151 of 568 industry pairs (26.58%; 23.12–30.37)")]:'''),
    ('chk("T1", "Every non-year numeric token in the main text traces to stage2 results, cluster bootstrap, external benchmark JSON, Table A9, Appendix, v1 or derived p-value formatting",',
     'chk("T1", "Every non-year numeric token in the v2.1 main text traces to stage2 results, cluster bootstrap, external benchmark JSON, Table A9, Appendix, v1 or derived p-value formatting",'),
    ('(R05 / "check_numbers_en_v2_Annals_result.json").write_text(',
     '(R05 / "check_numbers_en_v2_1_Annals_result.json").write_text('),
    ('"manuscript": "Manuscript_en_v2_Annals.md",',
     '"manuscript": "Manuscript_en_v2.1_Annals.md",'),
]

out = src
for old, new in REPL:
    n = out.count(old)
    assert n == 1, f"expected 1 hit, got {n}: {old[:80]!r}"
    out = out.replace(old, new)

(R05 / "check_numbers_en_v2_1_Annals.py").write_text(out, encoding="utf-8", newline="\n")
print("wrote check_numbers_en_v2_1_Annals.py", len(out.encode("utf-8")), "bytes",
      len(out.splitlines()), "lines", len(REPL), "replacements")
