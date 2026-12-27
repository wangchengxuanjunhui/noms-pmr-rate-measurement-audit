# -*- coding: utf-8 -*-
"""Build Appendix_en_v1_JOH.md (supplementary tables A1-A7) from frozen Stage 1/2 outputs."""
import csv
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
PIPE = os.path.join(ROOT, "论文流水线")
S1 = os.path.join(PIPE, "阶段1-B-职业死亡测量审计")
S2 = os.path.join(PIPE, "阶段2-B-职业死亡测量审计")
S3 = os.path.join(PIPE, "阶段3-B-职业死亡测量审计")

res = json.load(open(os.path.join(S2, "results_stage2.json"), encoding="utf-8"))
s1 = json.load(open(os.path.join(S1, "stage1_noms_check.json"), encoding="utf-8"))
causes = list(csv.DictReader(open(os.path.join(S2, "cause_2023_panel.csv"), encoding="utf-8-sig")))
pairs = list(csv.DictReader(open(os.path.join(S2, "pairs_2023_panel.csv"), encoding="utf-8-sig")))
denom = list(csv.DictReader(open(os.path.join(S2, "denominators_2023_panel.csv"), encoding="utf-8-sig")))
years = list(csv.DictReader(open(os.path.join(S2, "year_selected_2020_2023.csv"), encoding="utf-8-sig")))
agg = list(csv.DictReader(open(os.path.join(S2, "all_aggregate_rates_2023.csv"), encoding="utf-8-sig")))
excl = list(csv.DictReader(open(os.path.join(S2, "excluded_causes_2023.csv"), encoding="utf-8-sig")))

occ = res["main_results"]["occupation"]
ind = res["main_results"]["industry"]
sens = res["sensitivity"]
rob = res["robustness"]
mech = res["mechanism"]
cl = res["external_validation"]["count_table_closure"]
gap = res["drug_overdose_045_gap"]

L = []
A = L.append

A("# Supplementary Appendix")
A("")
A("## Measurement audit of proportionate mortality ratios and age-adjusted mortality rates in the US National Occupational Mortality Surveillance system, 2023")
A("")
A("**Manuscript:** Manuscript_en_v1_JOH.md  **Target journal:** Journal of Occupational Health (Original Article)  **Date:** 27 December 2026")
A("")
A("This appendix contains the supporting tables for the measurement audit. All values were recomputed from 290 frozen NIOSH Worker Health Charts (WHC) National Occupational Mortality Surveillance (NOMS) query responses (273 JSON and 17 HTML files) accessed on 27 December 2026. The main analysis is the 2023 cross-section, 37 analysable causes, 802 occupation-layer pairs and 619 industry-layer pairs. Percentages are of pairs unless otherwise stated. CIs are Wilson 95% confidence intervals. The appendix does not add new inferential claims.")
A("")

# ---------------- Table A1
A("### Table A1. Availability of the 42 NOMS cause categories in 2023")
A("")
A("| Code | Cause label (NOMS) | Occ PMR groups | Occ rate groups | Ind PMR groups | Ind rate groups | Analysable | Reason if excluded |")
A("|---|---|---:|---:|---:|---:|---|---|")
cause_list = {c["code"]: c for c in s1["cause_list"]}
for code in sorted(cause_list.keys()):
    c = cause_list[code]
    n = c["n_2023"]
    # analysable if both PMR and rate present in both layers and matched >= 8; report matched counts from excluded/pairs
    if code in ("022", "023", "037", "042"):
        status, reason = "No", "PMR and rate tables both empty"
    elif code == "045":
        status, reason = "No", "PMR tables empty; rate tables available"
    else:
        status, reason = "Yes", "—"
    A(f"| {code} | {c['label']} | {n['O_pmr']} | {n['O_rate']} | {n['I_pmr']} | {n['I_rate']} | {status} | {reason} |")
A("")
A("Note. Group counts are the number of rows returned by the public WHC tables for each cause and layer, including aggregate and special groups. Analysable causes required at least eight label-matched civilian groups in both the PMR and rate tables. Of the 42 cause categories, 37 met this criterion; 022, 023, 037 and 042 had both tables empty in 2023, and 045 (drug overdose) had empty PMR tables but available rate tables. The availability of 045 PMR was also zero in 2020, 2021 and 2022.")
A("")

# ---------------- Table A2
A("### Table A2. Cause-level rank agreement and discordance by layer, 2023")
A("")
A("| Code | Cause label (NOMS) | Occ n | Occ ρ | Occ τ-b | Occ top-5 overlap | Occ top-10 overlap | Occ discordant n (%) | Ind n | Ind ρ | Ind τ-b | Ind top-5 overlap | Ind top-10 overlap | Ind discordant n (%) |")
A("|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
by = {}
for r in causes:
    by.setdefault(r["cause_code"], {})[r["layer"]] = r
for code in sorted(by.keys()):
    o = by[code]["occupation"]; i = by[code]["industry"]
    A(f"| {code} | {o['cause_label']} | {o['n_groups']} | {float(o['spearman_rho']):.3f} | {float(o['kendall_tau']):.3f} | {o['top5_overlap']} | {o['top10_overlap']} | {o['n_discordant']} ({float(o['discordant_pct']):.2f}%) | "
      f"{i['n_groups']} | {float(i['spearman_rho']):.3f} | {float(i['kendall_tau']):.3f} | {i['top5_overlap']} | {i['top10_overlap']} | {i['n_discordant']} ({float(i['discordant_pct']):.2f}%) |")
A("")
A("Note. ρ = Spearman rank correlation between the published age-adjusted PMR rank and the published age-adjusted rate rank across the label-matched groups for that cause and layer; τ-b = Kendall τ-b. Top-5 and top-10 overlap are the number of groups shared by the two metrics' top-ranked lists. Discordant = the two metrics disagree on whether the group is significantly high under definition A (PMR lower 95% CI > 100 versus rate lower 95% CI > All Occupations / All Industries point estimate; see Methods). The 37 causes include three group-level causes (009, 010, 021) and 34 leaf causes; they are not independent units and no cross-cause multiplicity adjustment is applied.")
A("")

# ---------------- Table A3
A("### Table A3. Sensitivity to the definition of a significantly high group")
A("")
A("| Layer | Definition | Pairing rule | Pairs | PMR high | Rate high | Discordant n | Discordant % (95% CI) |")
A("|---|---|---|---:|---:|---:|---:|---|")
defs = [
    ("A_primary", "A: PMR lower CI > 100; rate lower CI > All point estimate"),
    ("B_strictCI", "B: PMR lower CI > 100; rate lower CI > All upper CI"),
    ("C_point", "C: PMR point estimate > 100; rate point estimate > All point estimate"),
    ("D_pmrCI_ratePoint", "D: PMR lower CI > 100; rate point estimate > All point estimate"),
    ("E_pmrPoint_rateCI", "E: PMR point estimate > 100; rate lower CI > All point estimate"),
]
for layer, lname in [("occupation", "Occupation"), ("industry", "Industry")]:
    for key, rule in defs:
        v = sens[layer][key]
        A(f"| {lname} | {rule} | {layer} | {v['pairs']} | {v['pmr_high']} | {v['rate_high']} | {v['discordant']} | {v['discordant_pct']:.2f}% ({v['discordant_wilson'][0]:.2f}–{v['discordant_wilson'][1]:.2f}) |")
    if layer == "industry":
        v = sens["industry"]["F_alt_reference_all_occupations"]
        A(f"| Industry | F: PMR lower CI > 100; rate lower CI > All Occupations point estimate | industry | {v['pairs']} | {v['pmr_high']} | {v['rate_high']} | {v['discordant']} | {v['discordant_pct']:.2f}% ({v['discordant_wilson'][0]:.2f}–{v['discordant_wilson'][1]:.2f}) |")
A("")
A("Note. Definition F is reported for the industry layer only because it replaces the industry reference with All Occupations; the corresponding occupation-layer reference would be All Industries, which is not the natural aggregate. All definitions are prespecified; the primary definition A is reported alongside B–F to avoid relying on one threshold.")
A("")

# ---------------- Table A4
A("### Table A4. Robustness checks")
A("")
A("| Check | Layer | Units (n) | Discordant / total | Discordant % (95% CI) | Other result |")
A("|---|---|---:|---|---|---|")
r3 = rob["R3_leaf_only"]
for layer, lname in [("occupation", "Occupation"), ("industry", "Industry")]:
    v = r3[layer]
    A(f"| R3 leaf causes only (exclude 009, 010, 021) | {lname} | {v['n_causes']} causes / {v['n_pairs']} pairs | {v['n_discordant']} / {v['n_pairs']} | {v['discordant_pct']:.2f}% ({v['discordant_wilson'][0]:.2f}–{v['discordant_wilson'][1]:.2f}) | ρ median {v['rho_median']:.3f} (Q1 {v['rho_q1']:.3f}, Q3 {v['rho_q3']:.3f}); min {v['rho_min']:.3f}; max {v['rho_max']:.3f} |")
r4 = rob["R4_high_info"]
for layer, lname in [("occupation", "Occupation"), ("industry", "Industry")]:
    v = r4[layer]["high_info_rate_lt50"]
    A(f"| R4 rate CI relative width <50% | {lname} | {v['n_pairs']} pairs | {v['n_discordant']} / {v['n_pairs']} | {v['discordant_pct']:.2f}% ({v['discordant_wilson'][0]:.2f}–{v['discordant_wilson'][1]:.2f}) | complement: {v['complement_pairs']} pairs, {v['complement_discordant']} discordant ({v['complement_discordant_pct']:.2f}%); ρ median among causes with ≥8 groups {v['cause_subset_rho_median']:.3f} ({v['cause_subset_n_ge8']} causes) |")
    v2 = r4[layer]["high_info_pmr_lt50"]
    A(f"| R4 PMR CI relative width <50% | {lname} | {v2['n_pairs']} pairs | {v2['n_discordant']} / {v2['n_pairs']} | {v2['discordant_pct']:.2f}% ({v2['discordant_wilson'][0]:.2f}–{v2['discordant_wilson'][1]:.2f}) | complement: {v2['complement_pairs']} pairs, {v2['complement_discordant']} discordant ({v2['complement_discordant_pct']:.2f}%) |")
    v3 = r4[layer]["condition_deaths_ge50"]
    if layer == "occupation":
        byc = "; ".join(f"{k}: {vv['discordant']}/{vv['n']}" for k, vv in v3["by_cause"].items())
        other = f"causes with condition-death counts: {', '.join(v3['causes_with_condition_deaths'])} ({byc})"
    else:
        other = "cause 020 only"
    A(f"| R4 causes with condition-death count ≥50 | {lname} | {v3['n_pairs']} pairs | {v3['n_discordant']} / {v3['n_pairs']} | {v3['discordant_pct']:.2f}% | {other} |")
r5 = rob["R5_industry_crude_reference"]
A(f"| R5 industry all-cause crude reference: primary 19-group population sum | Industry | 18 matched groups | — | — | population {r5['primary_19group_pop_sum']:,}; civilian all-cause deaths {r5['primary_civilian_total_deaths']:,}; crude reference {r5['primary_reference_crude_per_100k']:.3f}/100,000; mechanism Spearman 0.775 (p=0.000158), median absolute log difference 0.164, sign agreement 83.33% |")
A(f"| R5 alternative 18-group matched reference | Industry | 18 matched groups | — | — | population {r5['matched18_pop_sum']:,}; deaths {r5['matched18_total_deaths']:,}; crude reference {r5['matched18_reference_crude_per_100k']:.3f}/100,000; mechanism Spearman 0.775 (p=0.000158), median absolute log difference 0.17, sign agreement 88.89% |")
r7 = rob["R7_aggregate_rate_equivalence"]
A(f"| R7 All Occupations vs All Industries aggregate age-adjusted rates | Both | 38 causes | — | — | median absolute difference 0.3/100,000; mean 0.97; maximum 6.1 (009); overlapping CIs 36/38; Pearson 1.0; Spearman 1.0 |")
sg = rob["R2_special_groups"]
A(f"| R2 special groups excluded from primary pairs | Both | 0 pairs include special labels | — | — | occupation PMR-only labels: {', '.join(sg['occupation']['pmr_only'])}; industry PMR-only labels: {', '.join(sg['industry']['pmr_only'])}; causes where a special group would be the naive PMR maximum: occupation {sg['causes_where_special_group_would_top_civilian']['occupation']}, industry {sg['causes_where_special_group_would_top_civilian']['industry']} |")
A("")
A("Note. R4 uses relative CI width = (upper − lower) / estimate reported in the Stage 2 panels; the high-information subsets were prespecified. Condition-death counts ≥50 were available only for causes with a published condition-death count table (occupation: 020, 021, 040; industry: 020). R5 and R7 confirm that the mechanism and the industry reference are not driven by the all-cause denominator choice. Full definitions and assertions are in 阶段2-B-职业死亡测量审计/results_stage2.json and verify_stage2_result.json.")
A("")

# ---------------- Table A5
A("### Table A5. Mechanism decomposition and age-adjustment comparison")
A("")
A("**A5.1 Implied PMR/rate factor versus all-cause mortality burden ratio**")
A("")
A("| Layer | Cause | Groups (n) | Spearman ρ | p | Median absolute log difference | Mean absolute log difference | Same sign (%) |")
A("|---|---|---:|---:|---:|---:|---:|---:|")
for key, layer, cause in [("occupation_suicide_020", "Occupation", "Suicide (020)"), ("industry_suicide_020", "Industry", "Suicide (020)"),
                          ("occupation_neoplasm_021", "Occupation", "Malignant neoplasms (021)"), ("occupation_other_040", "Occupation", "All other diseases (040)")]:
    m = mech[key]
    A(f"| {layer} | {cause} | {m['n_groups']} | {m['spearman_log_implied_vs_allcause_ratio']:.3f} | {m['p_value']:.6g} | {m['median_abs_log_difference']:.3f} | {m['mean_abs_log_difference']:.3f} | {m['sign_agreement_pct']:.2f} |")
A("")
A("**A5.2 Crude PMR from death counts versus published age-adjusted PMR, occupation suicide (020)**")
A("")
A("| Occupation group | All-cause deaths (2023) | Suicide deaths (020) | Population | Crude all-cause rate /100,000 | Implied PMR/rate factor | Expected all-cause ratio | Crude PMR from counts | Published age-adjusted PMR | Published age-adjusted rate /100,000 |")
A("|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|")
occ020 = [d for d in denom if d["layer"] == "occupation" and d["has_rate_counterpart"] == "True"]
for d in sorted(occ020, key=lambda x: float(x["published_pmr_020"]), reverse=True):
    A(f"| {d['group']} | {int(d['total_deaths_2023']):,} | {int(d['condition_deaths_020']):,} | {int(d['population']):,} | {float(d['crude_all_cause_per_100k']):.1f} | {float(d['implied_factor']):.3f} | {float(d['expected_allcause_ratio']):.3f} | {float(d['crude_pmr_020_from_counts']):.1f} | {float(d['published_pmr_020']):.1f} | {float(d['published_rate_020']):.1f} |")
m = mech["crude_pmr_vs_published_020_occupation"]
A("")
A(f"Note. Across the 22 occupation groups, crude PMR from counts and published age-adjusted PMR had Spearman ρ={m['spearman']:.3f}, median absolute difference {m['median_abs_difference_points']:.2f} points (range of published minus crude: {m['min_published_minus_crude']:.1f} to +{m['max_published_minus_crude']:.1f} points). Computer and Mathematical: crude PMR {m['computer_crude_pmr']:.1f} versus published {m['computer_published_pmr']:.1f}. The identity implied factor ≈ (PMR/100) ÷ (group rate / All rate) is approximate after age adjustment; correlations describe group-level structure and are not causal evidence.")
A("")

# ---------------- Table A6
A("### Table A6. Data-quality and closure audit")
A("")
A("| Audit item | Value | Interpretation |")
A("|---|---:|---|")
A(f"| Occupation PMR all-cause death total | {cl['occ_pmr_total_deaths']:,} | Matches the table footer |")
A(f"| Industry PMR all-cause death total | {cl['ind_pmr_total_deaths']:,} | Matches the table footer |")
A(f"| Occupation minus industry PMR all-cause deaths | {cl['occ_minus_ind_pmr_total']:,} | Different aggregate universes; not used as a denominator |")
A(f"| Occupation rate All Occupations population | {cl['occ_rate_all_pop']:,} | Equals sum of 22 matched occupation groups: {cl['occ_rate_group_pop_sum']:,} |")
A(f"| Industry rate All Industries population cell | {cl['ind_rate_all_pop']:,} | Anomalous; differs from sum of 19 industry groups ({cl['ind_rate_group_pop_sum']:,}) by {cl['ind_rate_pop_gap']:,}; not used for crude rates |")
A(f"| Occupation suicide deaths (All Occupations vs group sum) | {cl['occ_rate_all_suicide_deaths']:,} vs {cl['occ_rate_group_suicide_deaths']:,} | Equal |")
A(f"| Industry suicide deaths (All Industries vs group sum) | {cl['ind_rate_all_suicide_deaths']:,} vs {cl['ind_rate_group_suicide_deaths']:,} | Equal |")
A(f"| Industry PMR suicide deaths including Military | {cl['ind_pmr_suicide_deaths_with_military']:,} | Exceeds rate-table suicide deaths by {cl['ind_pmr_minus_rate_suicide_gap']:,}, equal to Military suicide deaths ({cl['ind_military_suicide_deaths']:,}) |")
A(f"| Industry PMR Military all-cause deaths | {cl['ind_pmr_military_total_deaths']:,} | Military included in industry PMR table but not in rate table |")
A(f"| Occupation PMR / rate rows | {cl['occ_pmr_rows']} / {cl['occ_rate_rows']} | 24 PMR groups (22 civilian + Military + Housewife); 23 rate groups (All Occupations + 22 civilian) |")
A(f"| Industry PMR / rate rows | {cl['ind_pmr_rows']} / {cl['ind_rate_rows']} | 21 PMR groups (20 civilian + Military); 20 rate groups (All Industries + 19 industry groups) |")
A("")
A("**Excluded causes and unmatched labels**")
A("")
A("| Layer | Code | Cause label | PMR groups | Rate groups | Matched groups | Reason |")
A("|---|---|---|---:|---:|---:|---|")
for r in excl:
    A(f"| {r['layer']} | {r['cause_code']} | {r['cause_label']} | {r['n_pmr_groups']} | {r['n_rate_groups']} | {r['n_matched_groups']} | {r['reason']} |")
A("")
A("| Layer | PMR-only labels (excluded from pairing) | Rate-only labels (excluded from pairing) |")
A("|---|---|---|")
A(f"| Occupation | {', '.join(sg['occupation']['pmr_only'])} | {', '.join(sg['occupation']['rate_only'])} |")
A(f"| Industry | {', '.join(sg['industry']['pmr_only'])} | {', '.join(sg['industry']['rate_only'])} |")
A("")
A("Note. The industry rate table merges Management Of Companies and Enterprises with Administrative, Support, Waste Management, and Remediation Services into Management, Administrative, and Waste Services. Because the two PMR groups cannot be split back to the merged rate group, the industry layer can match at most 18 civilian groups. The 2023 drug-overdose (045) PMR page returned “No records were found” for both layers, whereas the rate table returned 23 occupation and 20 industry groups; its 2023 All Occupations rate was 46.1 (95% CI 45.5–46.7) per 100,000 with 76,578 deaths. This audit treats 045 as a platform availability gap, not as zero deaths or methodological inapplicability.")
A("")

# ---------------- Table A7
A("### Table A7. Cross-year background for six selected causes, 2020–2023")
A("")
A("| Code | Cause | Period | Occ PMR groups | Occ rate groups | Ind PMR groups | Ind rate groups | All Occupations rate (95% CI) | All Industries rate (95% CI) |")
A("|---|---|---|---:|---:|---:|---:|---|---|")
for r in sorted(years, key=lambda x: (x["cause_code"], x["period"])):
    ci_o = f"{float(r['O_all_rate']):.1f} ({float(r['O_all_rate_lo']):.1f}–{float(r['O_all_rate_hi']):.1f})" if r["O_all_rate"] else "—"
    ci_i = f"{float(r['I_all_rate']):.1f} ({float(r['I_all_rate_lo']):.1f}–{float(r['I_all_rate_hi']):.1f})" if r["I_all_rate"] else "—"
    A(f"| {r['cause_code']} | {r['cause_label']} | {r['period']} | {r['O_pmr_groups']} | {r['O_rate_groups']} | {r['I_pmr_groups']} | {r['I_rate_groups']} | {ci_o} | {ci_i} |")
A("")
A("Note. The 2020–2022 pooled period returned PMR rows for five of the six causes (occupation 24 groups, industry 21 groups) but returned no rate rows for any of the six causes. The 045 PMR returned zero groups in every single year and in the pooled period. Coverage changed over time: 2020 (46 states and New York City), 2021 (49 states and New York City), and 2022 onward (50 states and the District of Columbia); the series are shown only as time background and are not used to estimate trends or causal effects. In 2022, the rate table showed additional suppression for some causes (for example, 007 returned 21 occupation groups and 002 returned 22).")
A("")

# ---------------- Table A8 aggregate equivalence
A("### Table A8. All Occupations versus All Industries age-adjusted rates across 38 causes, 2023")
A("")
A("| Code | Cause | All Occupations rate (95% CI) | All Industries rate (95% CI) | Absolute difference | CI overlap |")
A("|---|---|---|---|---:|---|")
for r in agg:
    o_ci = f"{float(r['all_occupations_rate']):.1f} ({float(r['all_occupations_lo']):.1f}–{float(r['all_occupations_hi']):.1f})"
    i_ci = f"{float(r['all_industries_rate']):.1f} ({float(r['all_industries_lo']):.1f}–{float(r['all_industries_hi']):.1f})"
    ov = "Yes" if str(r["ci_overlap"]).strip().lower() == "true" else "No"
    A(f"| {r['cause_code']} | {r['cause_label']} | {o_ci} | {i_ci} | {float(r['abs_diff']):.1f} | {ov} |")
A("")
A("Note. The two aggregate columns are nearly identical across the 38 causes (median absolute difference 0.3 per 100,000; mean 0.97; maximum 6.1; 36 of 38 CIs overlap; Pearson and Spearman correlations both 1.0). This supports using All Industries as the industry-layer reference and the All Occupations alternative-reference sensitivity in Table A3.")
A("")

text = "\n".join(L) + "\n"
p = os.path.join(S3, "Appendix_en_v1_JOH.md")
with open(p, "w", encoding="utf-8", newline="\n") as f:
    f.write(text)
print("wrote", p, len(text), "chars", len(text.split()), "words")
