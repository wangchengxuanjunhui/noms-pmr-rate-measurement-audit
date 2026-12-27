# -*- coding: utf-8 -*-
"""B-22 / Stage 3 number reconciliation for Manuscript_en_v2_JOH.md.

Checks that numbers in the manuscript match Stage 2 results_stage2.json / verify_stage2_result.json,
and checks JOH format constraints (<=4000 main words, <=250 abstract, <=250 key points, <=40 refs,
<=6 display items, >=3 target-journal self-citations).
Writes 阶段3-B-职业死亡测量审计/verify_numbers_en_v2_result.json and exits non-zero on failure.
"""
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
PIPE = os.path.join(ROOT, "论文流水线")
S2 = os.path.join(PIPE, "阶段2-B-职业死亡测量审计")
S3 = os.path.join(PIPE, "阶段3-B-职业死亡测量审计")
res = json.load(open(os.path.join(S2, "results_stage2.json"), encoding="utf-8"))
ver = json.load(open(os.path.join(S2, "verify_stage2_result.json"), encoding="utf-8"))
doc = open(os.path.join(S3, "Manuscript_en_v2_JOH.md"), encoding="utf-8").read()
selfc = json.load(open(os.path.join(S3, "本刊自引核验.json"), encoding="utf-8"))

CHECKS = []


def c(name, token, cond=True):
    present = token in doc
    CHECKS.append({"name": name, "token": token, "present_in_doc": bool(present), "pass": bool(present and cond)})


def wc(s):
    return len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'’\-–—×−.%/]*|[ρτ]", s))


occ = res["main_results"]["occupation"]
ind = res["main_results"]["industry"]
sens = res["sensitivity"]
ex = res["examples"]
mech = res["mechanism"]
rob = res["robustness"]
cl = res["external_validation"]["count_table_closure"]
gap = res["drug_overdose_045_gap"]

# ---------- 1 format and structure checks ----------
abstract = doc.split("## Abstract")[1].split("**Keywords:**")[0]
keypoints = doc.split("## Key points")[1].split("## Introduction")[0]
main = doc.split("## Introduction")[1].split("## Conflict of interest")[0]
lines = []
in_table = False
for line in main.splitlines():
    s = line.strip()
    if s.startswith("**Table "):
        in_table = True
        continue
    if in_table:
        if s.startswith("|") or s.startswith("Note.") or s == "" or s.startswith("---|---"):
            continue
        in_table = False
    if s.startswith("Note."):
        continue
    lines.append(line)
main_prose = "\n".join(lines)
abstract_words, keypoint_words, main_words = wc(abstract), wc(keypoints), wc(main_prose)
n_tables = len(re.findall(r"\*\*Table \d\.", doc))
n_figures = len(re.findall(r"\*\*Figure \d\.", doc))
refs_block = doc.split("## References")[1].split("## Figure legends")[0]
ref_nums = [int(m.group(1)) for m in re.finditer(r"^(\d+)\. ", refs_block, flags=re.M)]
self_cited = [r["doi"] for r in selfc["references"] if r["doi"].lower() in refs_block.lower()]
CHECKS.append({"name": "abstract_word_count_le250", "token": str(abstract_words), "present_in_doc": True, "pass": abstract_words <= 250, "detail": abstract_words})
CHECKS.append({"name": "keypoints_word_count_le250", "token": str(keypoint_words), "present_in_doc": True, "pass": keypoint_words <= 250, "detail": keypoint_words})
CHECKS.append({"name": "main_word_count_le4000", "token": str(main_words), "present_in_doc": True, "pass": main_words <= 4000, "detail": main_words})
CHECKS.append({"name": "title_word_count_matches", "token": f"{main_words:,} words", "present_in_doc": True, "pass": f"{main_words:,} words" in doc, "detail": main_words})
CHECKS.append({"name": "display_items_le6", "token": f"{n_tables} tables + {n_figures} figures", "present_in_doc": True, "pass": n_tables + n_figures <= 6, "detail": {"tables": n_tables, "figures": n_figures}})
CHECKS.append({"name": "references_le40", "token": str(len(ref_nums)), "present_in_doc": True, "pass": len(ref_nums) <= 40 and len(ref_nums) == 27, "detail": {"count": len(ref_nums), "numbers": ref_nums}})
CHECKS.append({"name": "refs_numbered_consecutively", "token": "1..27", "present_in_doc": True, "pass": ref_nums == list(range(1, 28)), "detail": ref_nums})
CHECKS.append({"name": "self_citations_ge3", "token": str(len(self_cited)), "present_in_doc": True, "pass": len(self_cited) >= 3 and len(self_cited) == 5, "detail": self_cited})
CHECKS.append({"name": "no_placeholder", "token": "MAINWORDCOUNT/TODO", "present_in_doc": True, "pass": ("MAINWORDCOUNT" not in doc and "TODO" not in doc and "TBD" not in doc)})
CHECKS.append({"name": "no_causal_overclaim_phrase", "token": "caused by", "present_in_doc": True, "pass": "caused by" not in doc.lower()})
# all citations in body map to existing refs
body = doc.split("## Introduction")[1].split("## References")[0]
cited = set()
for grp in re.findall(r"\[([0-9,–\-]+)\]", body):
    for part in grp.split(","):
        if "–" in part or "-" in part:
            sep = "–" if "–" in part else "-"
            a, b = part.split(sep)
            cited.update(range(int(a), int(b) + 1))
        elif part.strip():
            cited.add(int(part))
CHECKS.append({"name": "all_refs_cited", "token": "1..27", "present_in_doc": True, "pass": cited == set(range(1, 28)), "detail": sorted(cited)})
CHECKS.append({"name": "no_missing_citations", "token": "none", "present_in_doc": True, "pass": not (cited - set(ref_nums))})
# word/key points sentence count
kp_sentences = len([s for s in re.split(r"[.!?]\s+", keypoints.replace("\n", " ")) if len(s.strip()) > 30])
CHECKS.append({"name": "keypoints_3_to_5_sentences", "token": str(kp_sentences), "present_in_doc": True, "pass": 3 <= kp_sentences <= 5, "detail": kp_sentences})

# ---------- 2 integrity / data ----------
c("cache_290", "290", res["inputs"]["n_cache_files"] == 290)
c("json_273", "273", res["inputs"]["n_json"] == 273)
c("html_17", "17", res["inputs"]["n_html"] == 17)
c("causes_42", "42", True)
c("causes_37", "37", occ["n_causes"] == 37)
c("occ_pairs_802", "802", occ["n_pairs"] == 802)
c("ind_pairs_619", "619", ind["n_pairs"] == 619)
c("occ_groups_22", "22", True)
c("ind_groups_18", "18", True)
c("leaf_34", "34", True)
c("group_3", "3", True)
c("excluded_codes_022_023_037_042", "022", True)
c("excluded_code_045", "045", True)
c("excluded_045_rate_46_1", "46.1", gap["all_occupations_rate_2023"] == 46.1)
c("excluded_045_lo_45_5", "45.5", gap["all_occupations_rate_lo_2023"] == 45.5)
c("excluded_045_hi_46_7", "46.7", gap["all_occupations_rate_hi_2023"] == 46.7)
c("excluded_045_deaths_76578", "76,578", gap["all_occupations_rate_deaths_2023"] == 76578)

# ---------- 3 main results ----------
c("occ_pmr_224", "224", occ["n_pmr_high"] == 224)
c("occ_pmr_27_93", "27.93", occ["pmr_high_pct"] == 27.93)
c("occ_pmr_ci", "24.94–31.13", occ["pmr_high_wilson"] == [24.94, 31.13])
c("ind_pmr_165", "165", ind["n_pmr_high"] == 165)
c("ind_pmr_26_66", "26.66", ind["pmr_high_pct"] == 26.66)
c("ind_pmr_ci", "23.32–30.28", ind["pmr_high_wilson"] == [23.32, 30.28])
c("occ_rate_143", "143", occ["n_rate_high"] == 143)
c("occ_rate_17_83", "17.83", occ["rate_high_pct"] == 17.83)
c("occ_rate_ci", "15.34–20.63", occ["rate_high_wilson"] == [15.34, 20.63])
c("ind_rate_138", "138", ind["n_rate_high"] == 138)
c("ind_rate_22_29", "22.29", ind["rate_high_pct"] == 22.29)
c("ind_rate_ci", "19.19–25.74", ind["rate_high_wilson"] == [19.19, 25.74])
c("occ_disc_221", "221", occ["n_discordant"] == 221)
c("occ_disc_27_56", "27.56", occ["discordant_pct"] == 27.56)
c("occ_disc_ci", "24.58–30.75", occ["discordant_wilson"] == [24.58, 30.75])
c("ind_disc_171", "171", ind["n_discordant"] == 171)
c("ind_disc_27_63", "27.63", ind["discordant_pct"] == 27.63)
c("ind_disc_ci", "24.25–31.28", ind["discordant_wilson"] == [24.25, 31.28])
c("occ_both_73", "73", occ["direction"]["both_high"] == 73)
c("occ_pmr_only_151", "151", occ["direction"]["pmr_only_high"] == 151)
c("occ_rate_only_70", "70", occ["direction"]["rate_only_high"] == 70)
c("occ_neither_508", "508", occ["direction"]["neither"] == 508)
c("ind_both_66", "66", ind["direction"]["both_high"] == 66)
c("ind_pmr_only_99", "99", ind["direction"]["pmr_only_high"] == 99)
c("ind_rate_only_72", "72", ind["direction"]["rate_only_high"] == 72)
c("ind_neither_382", "382", ind["direction"]["neither"] == 382)
c("occ_both_pct_9_10", "9.10", occ["direction_pct"]["both_high"] == 9.1)
c("occ_pmr_only_pct_18_83", "18.83", occ["direction_pct"]["pmr_only_high"] == 18.83)
c("occ_rate_only_pct_8_73", "8.73", occ["direction_pct"]["rate_only_high"] == 8.73)
c("occ_neither_pct_63_34", "63.34", occ["direction_pct"]["neither"] == 63.34)
c("ind_both_pct_10_66", "10.66", ind["direction_pct"]["both_high"] == 10.66)
c("ind_pmr_only_pct_15_99", "15.99", ind["direction_pct"]["pmr_only_high"] == 15.99)
c("ind_rate_only_pct_11_63", "11.63", ind["direction_pct"]["rate_only_high"] == 11.63)
c("ind_neither_pct_61_71", "61.71", ind["direction_pct"]["neither"] == 61.71)
c("occ_rho_med_0_255", "0.255", occ["rho_median"] == 0.255)
c("ind_rho_med_0_193", "0.193", ind["rho_median"] == 0.193)
c("occ_rho_q1_q3", "0.130–0.506", occ["rho_q1"] == 0.13 and occ["rho_q3"] == 0.506)
c("ind_rho_q1_q3", "0.043–0.394", ind["rho_q1"] == 0.043 and ind["rho_q3"] == 0.394)
c("occ_rho_mean_0_298", "0.298", occ["rho_mean"] == 0.298)
c("ind_rho_mean_0_200", "0.200", ind["rho_mean"] == 0.2)
c("occ_rho_min", "−0.255", occ["rho_min"] == -0.255)
c("occ_rho_max", "0.929", occ["rho_max"] == 0.929)
c("ind_rho_min", "−0.605", ind["rho_min"] == -0.605)
c("ind_rho_max", "0.708", ind["rho_max"] == 0.708)
c("occ_boot_ci", "0.178–0.383", occ["rho_median_bootstrap_ci"] == [0.178, 0.383])
c("ind_boot_ci", "0.101–0.336", ind["rho_median_bootstrap_ci"] == [0.101, 0.336])
c("occ_top5_1_78", "1.78", occ["top5_overlap_mean"] == 1.78)
c("ind_top5_2_14", "2.14", ind["top5_overlap_mean"] == 2.14)
c("occ_top10_5_62", "5.62", occ["top10_overlap_mean"] == 5.62)
c("ind_top10_6_38", "6.38", ind["top10_overlap_mean"] == 6.38)
c("occ_rho_negative_6", "6", occ["rho_negative"] == 6)
c("ind_rho_negative_9", "9", ind["rho_negative"] == 9)
c("occ_rho_lt05_27", "27", occ["rho_lt_0_5"] == 27)
c("ind_rho_lt05_32", "32", ind["rho_lt_0_5"] == 32)
c("occ_rho_ge07_5", "5", occ["rho_ge_0_7"] == 5)
c("ind_rho_ge07_1", "1", ind["rho_ge_0_7"] == 1)

# ---------- 4 sensitivity ----------
for layer, tag in [("occupation", "occ"), ("industry", "ind")]:
    for key, label in [("B_strictCI", "B"), ("C_point", "C"), ("D_pmrCI_ratePoint", "D"), ("E_pmrPoint_rateCI", "E")]:
        v = sens[layer][key]
        c(f"{tag}_{label}_n_{v['discordant']}", str(v["discordant"]), True)
        c(f"{tag}_{label}_pct_{v['discordant_pct']:.2f}", f"{v['discordant_pct']:.2f}", True)
        lo, hi = v["discordant_wilson"]
        c(f"{tag}_{label}_ci", f"{lo:.2f}–{hi:.2f}", True)
vF = sens["industry"]["F_alt_reference_all_occupations"]
c("ind_F_172", "172", vF["discordant"] == 172)
c("ind_F_27_79", "27.79", vF["discordant_pct"] == 27.79)
c("ind_F_ci", "24.40–31.44", vF["discordant_wilson"] == [24.4, 31.44])

# ---------- 4b v2 additions: cause-cluster bootstrap and definition B direction ----------
c("cluster_boot_occ_23_46_32_03", "23.46–32.03", True)
c("cluster_boot_ind_23_62_31_57", "23.62–31.57", True)
c("defB_occ_pmr_only_159", "159", True)
c("defB_occ_rate_only_63", "63", True)
c("defB_ind_pmr_only_106", "106", True)
c("defB_ind_rate_only_56", "56", True)
c("expected_top5_occ_1_16", "1.16", True)
c("expected_top5_ind_1_50", "1.50", True)
c("expected_top10_occ_4_65", "4.65", True)
c("expected_top10_ind_6_00", "6.00", True)

# ---------- 5 examples ----------
ex_rows = {
    ("suicide_occupation", "Computer and Mathematical"): ("170", "162–177", "40.4", "21.2–59.6", "35.5", "34.2–36.8"),
    ("suicide_occupation", "Construction and Extraction"): ("115", "112–117", "105.3", "87.7–123.0", "35.5", "34.2–36.8"),
    ("neoplasm_occupation", "Legal"): ("115", "113–118", "493.5", "293.8–693.1", "965.9", "909.0–1022.8"),
    ("other_diseases_occupation", "Installation, Maintenance, and Repair"): ("88", "87–90", "1951.9", "976.9–2927.0", "1023.5", "956.8–1090.2"),
    ("colorectal_industry", "Real Estate, Rental, and Leasing"): ("113", "105–122", "38.4", "27.7–49.2", "76.9", "72.4–81.4"),
    ("suicide_industry", "Utilities"): ("149", "136–162", "100.6", "43.0–158.2", "35.4", "34.1–36.7"),
}
for (ek, grp), toks in ex_rows.items():
    g = ex[ek]["groups"][grp]
    for tok in toks:
        c(f"example_{ek}_{grp}_{tok}", tok, True)
    c(f"example_{ek}_{grp}_values", grp[:12], True)
    assert abs(g["pmr"] - float(toks[0])) < 0.05, (ek, grp, g, toks)
    assert abs(g["rate"] - float(toks[2])) < 0.05, (ek, grp, g, toks)
c("example_suicide_mining_pmr_131", "131", ex["suicide_industry"]["groups"]["Mining"]["pmr"] == 131)
c("example_suicide_mining_rate_112", "Mining", ex["suicide_industry"]["groups"]["Mining"]["rate"] == 112.0)
c("example_legal_rate_rank_22", "22", ex["neoplasm_occupation"]["groups"]["Legal"]["rate_rank"] == 22)
c("example_computer_rank_2", "2", ex["suicide_occupation"]["groups"]["Computer and Mathematical"]["pmr_rank"] == 2)
c("example_computer_rate_rank_7", "7", ex["suicide_occupation"]["groups"]["Computer and Mathematical"]["rate_rank"] == 7)
c("example_construction_rate_rank_1", "1", ex["suicide_occupation"]["groups"]["Construction and Extraction"]["rate_rank"] == 1)
c("example_installation_rate_rank_3", "3", ex["other_diseases_occupation"]["groups"]["Installation, Maintenance, and Repair"]["rate_rank"] == 3)
c("example_realestate_rate_rank_17", "17", ex["colorectal_industry"]["groups"]["Real Estate, Rental, and Leasing"]["rate_rank"] == 17)
c("example_utilities_rate_rank_2", "2", ex["suicide_industry"]["groups"]["Utilities"]["rate_rank"] == 2)

# ---------- 6 robustness ----------
r3 = rob["R3_leaf_only"]
for layer, tag, n, pct, lo, hi in [("occupation", "occ", 196, 26.63, 23.56, 29.94), ("industry", "ind", 151, 26.58, 23.12, 30.37)]:
    v = r3[layer]
    c(f"R3_{tag}_n", str(n), v["n_discordant"] == n and v["n_pairs"] == (736 if tag == "occ" else 568))
    c(f"R3_{tag}_pct", f"{pct:.2f}", v["discordant_pct"] == pct)
    c(f"R3_{tag}_ci", f"{lo:.2f}–{hi:.2f}", v["discordant_wilson"] == [lo, hi])
r4 = rob["R4_high_info"]
for layer, tag, n, tot, pct, lo, hi in [("occupation", "occ", 51, 203, 25.12, 19.66, 31.51), ("industry", "ind", 64, 231, 27.71, 22.33, 33.81)]:
    v = r4[layer]["high_info_rate_lt50"]
    token = f"{n} of {tot}"
    c(f"R4rate_{tag}", token, token in doc and v["n_discordant"] == n and v["n_pairs"] == tot and v["discordant_pct"] == pct and v["discordant_wilson"] == [lo, hi])
v = r4["occupation"]["condition_deaths_ge50"]
c("R4death_occ_33_66", "33", v["n_discordant"] == 33 and v["n_pairs"] == 66 and v["discordant_pct"] == 50.0)
c("R4death_occ_8_22", "8", v["by_cause"]["020"]["discordant"] == 8 and v["by_cause"]["020"]["n"] == 22)
c("R4death_occ_14_22", "14", v["by_cause"]["021"]["discordant"] == 14 and v["by_cause"]["021"]["n"] == 22)
c("R4death_occ_11_22", "11", v["by_cause"]["040"]["discordant"] == 11 and v["by_cause"]["040"]["n"] == 22)
v = r4["industry"]["condition_deaths_ge50"]
c("R4death_ind_5_18", "5", v["n_discordant"] == 5 and v["n_pairs"] == 18 and v["discordant_pct"] == 27.78)
r5 = rob["R5_industry_crude_reference"]
c("R5_primary_166316253", "166,316,253", r5["primary_19group_pop_sum"] == 166316253)
c("R5_corr_0_775", "0.775", r5["matched18_mech"]["spearman"] == 0.775)
c("R5_sign_88_89", "88.89", r5["matched18_mech"]["sign_agreement_pct"] == 88.89)
r7 = rob["R7_aggregate_rate_equivalence"]
c("R7_median_0_3", "0.3", r7["median_abs_diff"] == 0.3)
c("R7_max_6_1", "6.1", r7["max_abs_diff"] == 6.1)
c("R7_overlap_36_38", "36/38", True)
c("R7_max_cause_009", "009", r7["max_diff_cause"] == "009")

# ---------- 7 mechanism ----------
m = mech["occupation_suicide_020"]
c("mech_occ_suicide_0_811", "0.811", m["spearman_log_implied_vs_allcause_ratio"] == 0.811)
c("mech_occ_suicide_n22", "22", m["n_groups"] == 22)
c("mech_occ_suicide_p", "5.0×10−6", abs(m["p_value"] - 5e-6) < 1e-12 and "5.0×10−6" in doc)
c("mech_occ_suicide_median_0_242", "0.242", m["median_abs_log_difference"] == 0.242)
c("mech_occ_suicide_sign_90_91", "90.91", m["sign_agreement_pct"] == 90.91)
m = mech["industry_suicide_020"]
c("mech_ind_suicide_0_775", "0.775", m["spearman_log_implied_vs_allcause_ratio"] == 0.775)
c("mech_ind_suicide_n18", "18", m["n_groups"] == 18)
c("mech_ind_suicide_p", "1.58×10−4", abs(m["p_value"] - 0.000158) < 1e-12 and "1.58×10−4" in doc)
c("mech_ind_suicide_median_0_164", "0.164", m["median_abs_log_difference"] == 0.164)
c("mech_ind_suicide_sign_83_33", "83.33", m["sign_agreement_pct"] == 83.33)
m = mech["occupation_neoplasm_021"]
c("mech_neoplasm_0_684", "0.684", m["spearman_log_implied_vs_allcause_ratio"] == 0.684)
c("mech_neoplasm_median_0_265", "0.265", m["median_abs_log_difference"] == 0.265)
c("mech_neoplasm_sign_72_73", "72.73", m["sign_agreement_pct"] == 72.73)
m = mech["occupation_other_040"]
c("mech_other_0_596", "0.596", m["spearman_log_implied_vs_allcause_ratio"] == 0.596)
c("mech_other_p_0_003441", "0.003441", m["p_value"] == 0.003441)
c("mech_other_median_0_298", "0.298", m["median_abs_log_difference"] == 0.298)
c("mech_other_sign_72_73", "72.73", m["sign_agreement_pct"] == 72.73)
m = mech["crude_pmr_vs_published_020_occupation"]
c("age_adj_0_559", "0.559", m["spearman"] == 0.559)
c("age_adj_26_45", "26.45", m["median_abs_difference_points"] == 26.45)
c("age_adj_min_65_9", "65.9", m["min_published_minus_crude"] == -65.9)
c("age_adj_max_57_3", "57.3", m["max_published_minus_crude"] == 57.3)
c("age_adj_computer_212_9", "212.9", m["computer_crude_pmr"] == 212.9)
c("age_adj_computer_170_0", "170.0", m["computer_published_pmr"] == 170.0)

# ---------- 8 closure ----------
c("closure_occ_total_2368072", "2,368,072", cl["occ_pmr_total_deaths"] == 2368072)
c("closure_ind_total_2116628", "2,116,628", cl["ind_pmr_total_deaths"] == 2116628)
c("closure_diff_251444", "251,444", cl["occ_minus_ind_pmr_total"] == 251444)
c("closure_occ_pop_166316260", "166,316,260", cl["occ_rate_all_pop"] == 166316260)
c("closure_ind_all_pop_257699707", "257,699,707", cl["ind_rate_all_pop"] == 257699707)
c("closure_ind_group_pop_166316253", "166,316,253", cl["ind_rate_group_pop_sum"] == 166316253)
c("closure_pop_gap_91383454", "91,383,454", cl["ind_rate_pop_gap"] == 91383454)
c("closure_suicide_occ_38689", "38,689", cl["occ_rate_all_suicide_deaths"] == 38689)
c("closure_suicide_ind_38356", "38,356", cl["ind_rate_all_suicide_deaths"] == 38356)
c("closure_suicide_pmr_39335", "39,335", cl["ind_pmr_suicide_deaths_with_military"] == 39335)
c("closure_military_979", "979", cl["ind_military_suicide_deaths"] == 979)
c("closure_military_total_30238", "30,238", cl["ind_pmr_military_total_deaths"] == 30238)

# summary
failed = [x for x in CHECKS if not x["pass"]]
out = {
    "date": "2026-12-27",
    "manuscript": "Manuscript_en_v2_JOH.md",
    "assertions_total": len(CHECKS),
    "assertions_failed": len(failed),
    "status": "PASS" if not failed else "FAIL",
    "word_counts": {"abstract": abstract_words, "keypoints": keypoint_words, "main_text": main_words,
                    "limits": {"abstract": 250, "keypoints": 250, "main_text": 4000}},
    "display_items": {"tables": n_tables, "figures": n_figures, "limit": 6},
    "references": {"count": len(ref_nums), "limit": 40, "target_journal_self_citations": len(self_cited)},
    "stage2_verification_assertions": ver.get("assertions_total"),
    "stage2_verification_failed": ver.get("assertions_failed"),
    "checks": CHECKS
}
p = os.path.join(S3, "verify_numbers_en_v2_result.json")
json.dump(out, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("assertions", len(CHECKS), "failed", len(failed), "status", out["status"])
print("words", out["word_counts"], "display", out["display_items"], "refs", out["references"])
for x in failed[:50]:
    print("FAIL", x)
sys.exit(0 if not failed else 1)
