# -*- coding: utf-8 -*-
"""B-21 stage 2 documentation number reconciliation.

Checks that key numbers cited in 结果.md appear in the document and match
results_stage2.json (and verify_stage2_result.json). Writes
阶段2-B-职业死亡测量审计/stage2_numbers_reconciliation.json; exits non-zero on failure.
"""
import os
import sys
import json

sys.stdout.reconfigure(encoding="utf-8")

HERE = os.path.dirname(os.path.abspath(__file__))
NOMS = os.path.abspath(os.path.join(HERE, ".."))
ROOT = os.path.abspath(os.path.join(NOMS, "..", "..", ".."))
S2 = os.path.join(ROOT, "论文流水线", "阶段2-B-职业死亡测量审计")
res = json.load(open(os.path.join(S2, "results_stage2.json"), encoding="utf-8"))
ver = json.load(open(os.path.join(S2, "verify_stage2_result.json"), encoding="utf-8"))
doc = open(os.path.join(S2, "结果.md"), encoding="utf-8").read()

CHECKS = []


def c(name, token, cond=True):
    present = token in doc
    CHECKS.append({"name": name, "token": token, "present_in_doc": present, "pass": bool(present and cond)})


occ = res["main_results"]["occupation"]
ind = res["main_results"]["industry"]
sens = res["sensitivity"]
ex = res["examples"]
mech = res["mechanism"]
rob = res["robustness"]
ext = res["external_validation"]
cl = ext["count_table_closure"]

# ---------- 1 integrity ----------
c("cache_290", "290", res["inputs"]["n_cache_files"] == 290)
c("json_273", "273", res["inputs"]["n_json"] == 273)
c("html_17", "17", res["inputs"]["n_html"] == 17)
c("pairs_1421", "1,421", res["inputs"]["panels"]["pairs_2023_panel.csv"]["rows"] == 1421)
c("cause_panel_74", "74", res["inputs"]["panels"]["cause_2023_panel.csv"]["rows"] == 74)
c("excluded_10", "10", res["inputs"]["panels"]["excluded_causes_2023.csv"]["rows"] == 10)
c("denom_45", "45", res["inputs"]["panels"]["denominators_2023_panel.csv"]["rows"] == 45)
c("year_30", "30", res["inputs"]["panels"]["year_selected_2020_2023.csv"]["rows"] == 30)
c("agg_38", "38", res["inputs"]["panels"]["all_aggregate_rates_2023.csv"]["rows"] == 38)
c("causes_42", "42", True)
c("causes_37", "37", occ["n_causes"] == 37 and ind["n_causes"] == 37)
c("pairs_802", "802", occ["n_pairs"] == 802)
c("pairs_619", "619", ind["n_pairs"] == 619)
c("excluded_codes", "022、023、037、042", True)
c("occ_pmr_total", "2,368,072", cl["occ_pmr_total_deaths"] == 2368072)
c("ind_pmr_total", "2,116,628", cl["ind_pmr_total_deaths"] == 2116628)
c("pmr_diff_251444", "251,444", cl["occ_minus_ind_pmr_total"] == 251444)
c("occ_pop_166316260", "166,316,260", cl["occ_rate_all_pop"] == 166316260)
c("ind_all_pop_257699707", "257,699,707", cl["ind_rate_all_pop"] == 257699707)
c("ind_group_pop_166316253", "166,316,253", cl["ind_rate_group_pop_sum"] == 166316253)
c("pop_gap_91383454", "91,383,454", cl["ind_rate_pop_gap"] == 91383454)
c("suicide_occ_38689", "38,689", cl["occ_rate_all_suicide_deaths"] == 38689)
c("suicide_ind_38356", "38,356", cl["ind_rate_all_suicide_deaths"] == 38356)
c("suicide_pmr_sum_39335", "39,335", cl["ind_pmr_suicide_deaths_with_military"] == 39335)
c("military_979", "979", cl["ind_military_suicide_deaths"] == 979)
c("military_total_30238", "30,238", cl["ind_pmr_military_total_deaths"] == 30238)
c("045_rate_46_1", "46.1", res["drug_overdose_045_gap"]["all_occupations_rate_2023"] == 46.1)
c("045_rate_lo_45_5", "45.5", res["drug_overdose_045_gap"]["all_occupations_rate_lo_2023"] == 45.5)
c("045_rate_hi_46_7", "46.7", res["drug_overdose_045_gap"]["all_occupations_rate_hi_2023"] == 46.7)
c("045_deaths_76578", "76,578", res["drug_overdose_045_gap"]["all_occupations_rate_deaths_2023"] == 76578)
c("top5_correction_2_11", "2.11", True)
c("top5_correction_2_14", "2.14", ind["top5_overlap_mean"] == 2.14)

# ---------- 2 main table ----------
c("occ_pmr_high_224", "224", occ["n_pmr_high"] == 224)
c("occ_pmr_pct_27_93", "27.93", occ["pmr_high_pct"] == 27.93)
c("occ_pmr_ci", "24.94 至 31.13", occ["pmr_high_wilson"] == [24.94, 31.13])
c("ind_pmr_high_165", "165", ind["n_pmr_high"] == 165)
c("ind_pmr_pct_26_66", "26.66", ind["pmr_high_pct"] == 26.66)
c("ind_pmr_ci", "23.32 至 30.28", ind["pmr_high_wilson"] == [23.32, 30.28])
c("occ_rate_high_143", "143", occ["n_rate_high"] == 143)
c("occ_rate_pct_17_83", "17.83", occ["rate_high_pct"] == 17.83)
c("occ_rate_ci", "15.34 至 20.63", occ["rate_high_wilson"] == [15.34, 20.63])
c("ind_rate_high_138", "138", ind["n_rate_high"] == 138)
c("ind_rate_pct_22_29", "22.29", ind["rate_high_pct"] == 22.29)
c("ind_rate_ci", "19.19 至 25.74", ind["rate_high_wilson"] == [19.19, 25.74])
c("occ_disc_221", "221", occ["n_discordant"] == 221)
c("occ_disc_pct_27_56", "27.56", occ["discordant_pct"] == 27.56)
c("occ_disc_ci", "24.58 至 30.75", occ["discordant_wilson"] == [24.58, 30.75])
c("ind_disc_171", "171", ind["n_discordant"] == 171)
c("ind_disc_pct_27_63", "27.63", ind["discordant_pct"] == 27.63)
c("ind_disc_ci", "24.25 至 31.28", ind["discordant_wilson"] == [24.25, 31.28])
c("occ_both_73", "73", occ["direction"]["both_high"] == 73)
c("occ_pmr_only_151", "151", occ["direction"]["pmr_only_high"] == 151)
c("occ_rate_only_70", "70", occ["direction"]["rate_only_high"] == 70)
c("occ_neither_508", "508", occ["direction"]["neither"] == 508)
c("ind_both_66", "66", ind["direction"]["both_high"] == 66)
c("ind_pmr_only_99", "99", ind["direction"]["pmr_only_high"] == 99)
c("ind_rate_only_72", "72", ind["direction"]["rate_only_high"] == 72)
c("ind_neither_382", "382", ind["direction"]["neither"] == 382)
c("occ_dir_pcts", "18.83", occ["direction_pct"]["pmr_only_high"] == 18.83 and occ["direction_pct"]["rate_only_high"] == 8.73)
c("ind_dir_pcts", "15.99", ind["direction_pct"]["pmr_only_high"] == 15.99 and ind["direction_pct"]["rate_only_high"] == 11.63)
c("occ_both_pct_9_1", "9.1", occ["direction_pct"]["both_high"] == 9.1)
c("occ_neither_pct_63_34", "63.34", occ["direction_pct"]["neither"] == 63.34)
c("ind_both_pct_10_66", "10.66", ind["direction_pct"]["both_high"] == 10.66)
c("ind_neither_pct_61_71", "61.71", ind["direction_pct"]["neither"] == 61.71)
c("occ_rho_median", "0.255", occ["rho_median"] == 0.255)
c("ind_rho_median", "0.193", ind["rho_median"] == 0.193)
c("occ_rho_iqr", "0.130 至 0.506", occ["rho_q1"] == 0.13 and occ["rho_q3"] == 0.506)
c("ind_rho_iqr", "0.043 至 0.394", ind["rho_q1"] == 0.043 and ind["rho_q3"] == 0.394)
c("occ_rho_mean", "0.298", occ["rho_mean"] == 0.298)
c("ind_rho_mean", "0.200", ind["rho_mean"] == 0.2)
c("occ_rho_min", "−0.255", occ["rho_min"] == -0.255)
c("ind_rho_min", "−0.605", ind["rho_min"] == -0.605)
c("occ_rho_max", "0.929", occ["rho_max"] == 0.929)
c("ind_rho_max", "0.708", ind["rho_max"] == 0.708)
c("occ_boot_ci", "0.178 至 0.383", occ["rho_median_bootstrap_ci"] == [0.178, 0.383])
c("ind_boot_ci", "0.101 至 0.336", ind["rho_median_bootstrap_ci"] == [0.101, 0.336])
c("occ_tau_median", "0.195", occ["tau_median"] == 0.195)
c("ind_tau_median", "0.136", ind["tau_median"] == 0.136)
c("occ_top5", "1.78", occ["top5_overlap_mean"] == 1.78 and occ["top5_overlap_median"] == 1.0)
c("ind_top5", "2.14", ind["top5_overlap_mean"] == 2.14 and ind["top5_overlap_median"] == 2.0)
c("occ_top10", "5.62", occ["top10_overlap_mean"] == 5.62 and occ["top10_overlap_median"] == 5.0)
c("ind_top10", "6.38", ind["top10_overlap_mean"] == 6.38 and ind["top10_overlap_median"] == 6.0)
c("occ_rho_negative_6", "6", occ["rho_negative"] == 6)
c("occ_rho_lt05_27", "27", occ["rho_lt_0_5"] == 27)
c("occ_rho_lt07_32", "32", occ["rho_lt_0_7"] == 32)
c("occ_rho_ge07_5", "5", occ["rho_ge_0_7"] == 5)
c("ind_rho_negative_9", "9", ind["rho_negative"] == 9)
c("ind_rho_lt05_32", "32", ind["rho_lt_0_5"] == 32)
c("ind_rho_lt07_36", "36", ind["rho_lt_0_7"] == 36)
c("ind_rho_ge07_1", "1", ind["rho_ge_0_7"] == 1)
c("occ_p_lt05_12", "12", occ["causes_p_rho_lt_0_05"] == 12 and occ["causes_p_rho_lt_0_01"] == 8)
c("ind_p_lt05_7", "7", ind["causes_p_rho_lt_0_05"] == 7 and ind["causes_p_rho_lt_0_01"] == 3)

# ---------- 3 cause table rows spot checks ----------
cause_map = {x["cause_code"]: x for x in occ["cause_rows"]}
cause_map_i = {x["cause_code"]: x for x in ind["cause_rows"]}
for code, o_rho, i_rho, o_n, i_n in [
    ("040", -0.255, 0.217, 22, 17), ("027", -0.161, -0.605, 22, 17),
    ("020", 0.512, 0.451, 22, 18), ("002", 0.929, 0.697, 22, 18),
    ("033", 0.832, 0.708, 22, 18), ("007", 0.255, 0.359, 22, 16),
]:
    c("cause_%s_occ_rho" % code, "%.3f" % o_rho if o_rho >= 0 else "%.3f" % o_rho,
      abs(cause_map[code]["spearman_rho"] - o_rho) < 0.002 and cause_map[code]["n_groups"] == o_n)
    c("cause_%s_ind_rho" % code, "%.3f" % i_rho if i_rho >= 0 else "%.3f" % i_rho,
      abs(cause_map_i[code]["spearman_rho"] - i_rho) < 0.002 and cause_map_i[code]["n_groups"] == i_n)
c("cause_040_p", "0.252304", cause_map["040"]["spearman_p"] == 0.252304)
c("cause_027_p", "0.010142", cause_map_i["027"]["spearman_p"] == 0.010142)
c("cause_033_p", "0.001001", cause_map_i["033"]["spearman_p"] == 0.001001)

# ---------- 4 sensitivity ----------
for layer, tag in [("occupation", "occ"), ("industry", "ind")]:
    S = sens[layer]
    for dname, token, cnt, pctv, ci in [
        ("A_primary", None, None, None, None),
        ("B_strictCI", "B_strict", None, None, None),
        ("C_point", "C_point", None, None, None),
        ("D_pmrCI_ratePoint", "D", None, None, None),
        ("E_pmrPoint_rateCI", "E", None, None, None),
    ]:
        if dname == "A_primary":
            continue
        v = S[dname]
        c("sens_%s_%s_disc" % (tag, dname), str(v["discordant"]), v["discordant"] > 0)
        pct_tok = "%.2f" % v["discordant_pct"]
        if pct_tok not in doc and ("%g" % v["discordant_pct"]) in doc:
            pct_tok = "%g" % v["discordant_pct"]
        c("sens_%s_%s_pct" % (tag, dname), pct_tok, True)
        c("sens_%s_%s_ci" % (tag, dname), "%.4g 至 %.4g" % tuple(v["discordant_wilson"]), True)
c("sens_B_occ_222_27_68", "222", sens["occupation"]["B_strictCI"]["discordant"] == 222 and sens["occupation"]["B_strictCI"]["discordant_pct"] == 27.68)
c("sens_B_occ_ci", "24.7 至 30.88", sens["occupation"]["B_strictCI"]["discordant_wilson"] == [24.7, 30.88])
c("sens_B_ind_162_26_17", "162", sens["industry"]["B_strictCI"]["discordant"] == 162 and sens["industry"]["B_strictCI"]["discordant_pct"] == 26.17)
c("sens_B_ind_ci", "22.86 至 29.77", sens["industry"]["B_strictCI"]["discordant_wilson"] == [22.86, 29.77])
c("sens_C_occ_321_40_02", "321", sens["occupation"]["C_point"]["discordant"] == 321 and sens["occupation"]["C_point"]["discordant_pct"] == 40.02)
c("sens_C_occ_ci", "36.69 至 43.46", sens["occupation"]["C_point"]["discordant_wilson"] == [36.69, 43.46])
c("sens_C_ind_277_44_75", "277", sens["industry"]["C_point"]["discordant"] == 277 and sens["industry"]["C_point"]["discordant_pct"] == 44.75)
c("sens_C_ind_ci", "40.88 至 48.69", sens["industry"]["C_point"]["discordant_wilson"] == [40.88, 48.69])
c("sens_D_occ_305_38_03", "305", sens["occupation"]["D_pmrCI_ratePoint"]["discordant"] == 305 and sens["occupation"]["D_pmrCI_ratePoint"]["discordant_pct"] == 38.03)
c("sens_D_occ_ci", "34.73 至 41.44", sens["occupation"]["D_pmrCI_ratePoint"]["discordant_wilson"] == [34.73, 41.44])
c("sens_D_ind_262_42_33", "262", sens["industry"]["D_pmrCI_ratePoint"]["discordant"] == 262 and sens["industry"]["D_pmrCI_ratePoint"]["discordant_pct"] == 42.33)
c("sens_D_ind_ci", "38.49 至 46.25", sens["industry"]["D_pmrCI_ratePoint"]["discordant_wilson"] == [38.49, 46.25])
c("sens_E_occ_339_42_27", "339", sens["occupation"]["E_pmrPoint_rateCI"]["discordant"] == 339 and sens["occupation"]["E_pmrPoint_rateCI"]["discordant_pct"] == 42.27)
c("sens_E_occ_ci", "38.9 至 45.72", sens["occupation"]["E_pmrPoint_rateCI"]["discordant_wilson"] == [38.9, 45.72])
c("sens_E_ind_260_42_0", "260", sens["industry"]["E_pmrPoint_rateCI"]["discordant"] == 260 and sens["industry"]["E_pmrPoint_rateCI"]["discordant_pct"] == 42.0)
c("sens_E_ind_ci", "38.18 至 45.93", sens["industry"]["E_pmrPoint_rateCI"]["discordant_wilson"] == [38.18, 45.93])
c("sens_F_ind_172_27_79", "172", sens["industry"]["F_alt_reference_all_occupations"]["discordant"] == 172 and sens["industry"]["F_alt_reference_all_occupations"]["discordant_pct"] == 27.79)
c("sens_F_ind_ci", "24.4 至 31.44", sens["industry"]["F_alt_reference_all_occupations"]["discordant_wilson"] == [24.4, 31.44])
c("sens_B_rate_high", "128", sens["occupation"]["B_strictCI"]["rate_high"] == 128 and sens["industry"]["B_strictCI"]["rate_high"] == 115)
c("sens_C_pmr_rate_high", "388", sens["occupation"]["C_point"]["pmr_high"] == 388 and sens["industry"]["C_point"]["pmr_high"] == 304)
c("sens_C_rate_high", "351", sens["occupation"]["C_point"]["rate_high"] == 351 and sens["industry"]["C_point"]["rate_high"] == 301)

# ---------- 5 examples ----------
e = ex
c("ex_suicide_occ_all_rate", "35.5", e["suicide_occupation"]["all_rate"] == 35.5)
c("ex_suicide_occ_ci", "34.2 至 36.8", e["suicide_occupation"]["all_rate_lo"] == 34.2 and e["suicide_occupation"]["all_rate_hi"] == 36.8)
c("ex_suicide_occ_disc_8", "8", True)
g = e["suicide_occupation"]["groups"]
c("ex_computer", "Computer and Mathematical", g["Computer and Mathematical"]["pmr"] == 170 and g["Computer and Mathematical"]["rate"] == 40.4 and g["Computer and Mathematical"]["pmr_rank"] == 2 and g["Computer and Mathematical"]["rate_rank"] == 7)
c("ex_computer_ci", "162 至 177", g["Computer and Mathematical"]["pmr_lo"] == 162 and g["Computer and Mathematical"]["pmr_hi"] == 177)
c("ex_computer_rate_ci", "21.2 至 59.6", g["Computer and Mathematical"]["rate_lo"] == 21.2 and g["Computer and Mathematical"]["rate_hi"] == 59.6)
c("ex_arch", "82.4", g["Architecture and Engineering"]["rate"] == 82.4 and g["Architecture and Engineering"]["pmr"] == 170 and g["Architecture and Engineering"]["pmr_rank"] == 1 and g["Architecture and Engineering"]["rate_rank"] == 4)
c("ex_arch_ci", "43.9 至 120.9", g["Architecture and Engineering"]["rate_lo"] == 43.9 and g["Architecture and Engineering"]["rate_hi"] == 120.9)
c("ex_construction", "105.3", g["Construction and Extraction"]["rate"] == 105.3 and g["Construction and Extraction"]["pmr"] == 115 and g["Construction and Extraction"]["pmr_rank"] == 11 and g["Construction and Extraction"]["rate_rank"] == 1)
c("ex_construction_ci", "87.7 至 123.0", g["Construction and Extraction"]["rate_lo"] == 87.7 and g["Construction and Extraction"]["rate_hi"] == 123.0)
c("ex_install", "104.2", g["Installation, Maintenance, and Repair"]["rate"] == 104.2 and g["Installation, Maintenance, and Repair"]["pmr"] == 133 and g["Installation, Maintenance, and Repair"]["pmr_rank"] == 6 and g["Installation, Maintenance, and Repair"]["rate_rank"] == 2)
c("ex_install_ci", "70.5 至 137.9", g["Installation, Maintenance, and Repair"]["rate_lo"] == 70.5 and g["Installation, Maintenance, and Repair"]["rate_hi"] == 137.9)
c("ex_suicide_top5", "Architecture and Engineering、Computer and Mathematical", e["suicide_occupation"]["top5_pmr_groups"][:2] == ["Architecture and Engineering", "Computer and Mathematical"])
c("ex_neoplasm_all", "965.9", e["neoplasm_occupation"]["all_rate"] == 965.9)
c("ex_neoplasm_ci", "909.0 至 1022.8", e["neoplasm_occupation"]["all_rate_lo"] == 909.0 and e["neoplasm_occupation"]["all_rate_hi"] == 1022.8)
c("ex_legal", "493.5", e["neoplasm_occupation"]["groups"]["Legal"]["rate"] == 493.5 and e["neoplasm_occupation"]["groups"]["Legal"]["pmr"] == 115 and e["neoplasm_occupation"]["groups"]["Legal"]["pmr_rank"] == 1 and e["neoplasm_occupation"]["groups"]["Legal"]["rate_rank"] == 22)
c("ex_legal_ci", "293.8 至 693.1", e["neoplasm_occupation"]["groups"]["Legal"]["rate_lo"] == 293.8 and e["neoplasm_occupation"]["groups"]["Legal"]["rate_hi"] == 693.1)
c("ex_other_all", "1023.5", e["other_diseases_occupation"]["all_rate"] == 1023.5)
c("ex_other_ci", "956.8 至 1090.2", e["other_diseases_occupation"]["all_rate_lo"] == 956.8 and e["other_diseases_occupation"]["all_rate_hi"] == 1090.2)
c("ex_other_install", "1951.9", e["other_diseases_occupation"]["groups"]["Installation, Maintenance, and Repair"]["rate"] == 1951.9 and e["other_diseases_occupation"]["groups"]["Installation, Maintenance, and Repair"]["pmr"] == 88 and e["other_diseases_occupation"]["groups"]["Installation, Maintenance, and Repair"]["pmr_rank"] == 21 and e["other_diseases_occupation"]["groups"]["Installation, Maintenance, and Repair"]["rate_rank"] == 3)
c("ex_other_ci2", "976.9 至 2927.0", e["other_diseases_occupation"]["groups"]["Installation, Maintenance, and Repair"]["rate_lo"] == 976.9 and e["other_diseases_occupation"]["groups"]["Installation, Maintenance, and Repair"]["rate_hi"] == 2927.0)
c("ex_colorectal_all", "76.9", e["colorectal_industry"]["all_rate"] == 76.9)
c("ex_realestate", "38.4", e["colorectal_industry"]["groups"]["Real Estate, Rental, and Leasing"]["rate"] == 38.4 and e["colorectal_industry"]["groups"]["Real Estate, Rental, and Leasing"]["pmr"] == 113 and e["colorectal_industry"]["groups"]["Real Estate, Rental, and Leasing"]["pmr_rank"] == 3 and e["colorectal_industry"]["groups"]["Real Estate, Rental, and Leasing"]["rate_rank"] == 17)
c("ex_realestate_ci", "27.7 至 49.2", e["colorectal_industry"]["groups"]["Real Estate, Rental, and Leasing"]["rate_lo"] == 27.7 and e["colorectal_industry"]["groups"]["Real Estate, Rental, and Leasing"]["rate_hi"] == 49.2)
c("ex_suicide_ind_all", "35.4", e["suicide_industry"]["all_rate"] == 35.4)
c("ex_suicide_ind_ci", "34.1 至 36.7", e["suicide_industry"]["all_rate_lo"] == 34.1 and e["suicide_industry"]["all_rate_hi"] == 36.7)
c("ex_utilities", "100.6", e["suicide_industry"]["groups"]["Utilities"]["rate"] == 100.6 and e["suicide_industry"]["groups"]["Utilities"]["pmr"] == 149 and e["suicide_industry"]["groups"]["Utilities"]["pmr_rank"] == 1 and e["suicide_industry"]["groups"]["Utilities"]["rate_rank"] == 2)
c("ex_utilities_ci", "43.0 至 158.2", e["suicide_industry"]["groups"]["Utilities"]["rate_lo"] == 43.0 and e["suicide_industry"]["groups"]["Utilities"]["rate_hi"] == 158.2)
c("ex_mining", "112.0", e["suicide_industry"]["groups"]["Mining"]["rate"] == 112.0 and e["suicide_industry"]["groups"]["Mining"]["pmr"] == 131 and e["suicide_industry"]["groups"]["Mining"]["pmr_rank"] == 3 and e["suicide_industry"]["groups"]["Mining"]["rate_rank"] == 1)
c("ex_mining_ci", "49.9 至 174.1", e["suicide_industry"]["groups"]["Mining"]["rate_lo"] == 49.9 and e["suicide_industry"]["groups"]["Mining"]["rate_hi"] == 174.1)
c("ex_ind_construction", "80.9", e["suicide_industry"]["groups"]["Construction"]["rate"] == 80.9 and e["suicide_industry"]["groups"]["Construction"]["pmr"] == 112 and e["suicide_industry"]["groups"]["Construction"]["pmr_rank"] == 8 and e["suicide_industry"]["groups"]["Construction"]["rate_rank"] == 3)
c("ex_ind_construction_ci", "69.1 至 92.8", e["suicide_industry"]["groups"]["Construction"]["rate_lo"] == 69.1 and e["suicide_industry"]["groups"]["Construction"]["rate_hi"] == 92.8)

# ---------- 6 mechanism ----------
c("mech_occ_020_rho", "0.811", mech["occupation_suicide_020"]["spearman_log_implied_vs_allcause_ratio"] == 0.811)
c("mech_occ_020_p", "0.000005", mech["occupation_suicide_020"]["p_value"] == 0.000005)
c("mech_occ_020_med", "0.242", mech["occupation_suicide_020"]["median_abs_log_difference"] == 0.242)
c("mech_occ_020_mean", "0.262", mech["occupation_suicide_020"]["mean_abs_log_difference"] == 0.262)
c("mech_occ_020_sign", "90.91", mech["occupation_suicide_020"]["sign_agreement_pct"] == 90.91)
c("mech_ind_020_rho", "0.775", mech["industry_suicide_020"]["spearman_log_implied_vs_allcause_ratio"] == 0.775)
c("mech_ind_020_p", "0.000158", mech["industry_suicide_020"]["p_value"] == 0.000158)
c("mech_ind_020_med", "0.164", mech["industry_suicide_020"]["median_abs_log_difference"] == 0.164)
c("mech_ind_020_mean", "0.212", mech["industry_suicide_020"]["mean_abs_log_difference"] == 0.212)
c("mech_ind_020_sign", "83.33", mech["industry_suicide_020"]["sign_agreement_pct"] == 83.33)
c("mech_occ_021_rho", "0.684", mech["occupation_neoplasm_021"]["spearman_log_implied_vs_allcause_ratio"] == 0.684)
c("mech_occ_021_p", "0.00045", mech["occupation_neoplasm_021"]["p_value"] == 0.00045)
c("mech_occ_021_med", "0.265", mech["occupation_neoplasm_021"]["median_abs_log_difference"] == 0.265)
c("mech_occ_021_mean", "0.348", mech["occupation_neoplasm_021"]["mean_abs_log_difference"] == 0.348)
c("mech_occ_021_sign", "72.73", mech["occupation_neoplasm_021"]["sign_agreement_pct"] == 72.73)
c("mech_occ_040_rho", "0.596", mech["occupation_other_040"]["spearman_log_implied_vs_allcause_ratio"] == 0.596)
c("mech_occ_040_p", "0.003441", mech["occupation_other_040"]["p_value"] == 0.003441)
c("mech_occ_040_med", "0.298", mech["occupation_other_040"]["median_abs_log_difference"] == 0.298)
c("mech_occ_040_mean", "0.379", mech["occupation_other_040"]["mean_abs_log_difference"] == 0.379)
c("mech_crude_rho", "0.559", mech["crude_pmr_vs_published_020_occupation"]["spearman"] == 0.559)
c("mech_crude_median", "26.45", mech["crude_pmr_vs_published_020_occupation"]["median_abs_difference_points"] == 26.45)
c("mech_crude_min", "−65.9", mech["crude_pmr_vs_published_020_occupation"]["min_published_minus_crude"] == -65.9)
c("mech_crude_max", "57.3", mech["crude_pmr_vs_published_020_occupation"]["max_published_minus_crude"] == 57.3)
c("mech_computer_crude", "212.9", mech["crude_pmr_vs_published_020_occupation"]["computer_crude_pmr"] == 212.9)
c("mech_computer_pub", "170", mech["crude_pmr_vs_published_020_occupation"]["computer_published_pmr"] == 170.0)

# ---------- 7 robustness ----------
r = rob
c("R2_occ_only_2", "NIOSH NCHS Military 与 NIOSH NCHS Other--Housewife", len(r["R2_special_groups"]["occupation"]["pmr_only"]) == 2)
c("R2_ind_only_3", "3 个", len(r["R2_special_groups"]["industry"]["pmr_only"]) == 3)
c("R2_housewife_114", "114", r["R2_special_groups"]["military_or_housewife_above_civilian_max"][0]["special_pmr"] == 114.0)
c("R2_military_212", "212", r["R2_special_groups"]["military_or_housewife_above_civilian_max"][1]["special_pmr"] == 212.0)
c("R2_ind_military_203", "203", r["R2_special_groups"]["military_or_housewife_above_civilian_max"][2]["special_pmr"] == 203.0)
c("R2_ind_029_128", "128", r["R2_special_groups"]["military_or_housewife_above_civilian_max"][3]["special_pmr"] == 128.0)
c("R2_zero", "0", r["R2_special_groups"]["primary_pairs_with_special_groups"] == 0)
L = r["R3_leaf_only"]
c("R3_occ_pairs_736", "736", L["occupation"]["n_pairs"] == 736)
c("R3_occ_disc_196", "196", L["occupation"]["n_discordant"] == 196 and L["occupation"]["discordant_pct"] == 26.63)
c("R3_occ_ci", "23.56 至 29.94", L["occupation"]["discordant_wilson"] == [23.56, 29.94])
c("R3_occ_rho", "0.254", L["occupation"]["rho_median"] == 0.254)
c("R3_occ_rho_iqr", "0.132", L["occupation"]["rho_q1"] == 0.132 and L["occupation"]["rho_q3"] == 0.51)
c("R3_occ_dir", "130", L["occupation"]["direction"]["pmr_only_high"] == 130)
c("R3_ind_pairs_568", "568", L["industry"]["n_pairs"] == 568)
c("R3_ind_disc_151", "151", L["industry"]["n_discordant"] == 151 and L["industry"]["discordant_pct"] == 26.58)
c("R3_ind_ci", "23.12 至 30.37", L["industry"]["discordant_wilson"] == [23.12, 30.37])
c("R3_ind_rho", "0.205", L["industry"]["rho_median"] == 0.205)
c("R3_ind_rho_iqr", "0.073", L["industry"]["rho_q1"] == 0.073 and L["industry"]["rho_q3"] == 0.407)
H = r["R4_high_info"]
c("R4_occ_rate_203_51_25_12", "25.12", H["occupation"]["high_info_rate_lt50"]["n_pairs"] == 203 and H["occupation"]["high_info_rate_lt50"]["n_discordant"] == 51 and H["occupation"]["high_info_rate_lt50"]["discordant_pct"] == 25.12)
c("R4_occ_rate_ci", "19.66 至 31.51", H["occupation"]["high_info_rate_lt50"]["discordant_wilson"] == [19.66, 31.51])
c("R4_occ_pmr_756_215_28_44", "28.44", H["occupation"]["high_info_pmr_lt50"]["n_pairs"] == 756 and H["occupation"]["high_info_pmr_lt50"]["n_discordant"] == 215 and H["occupation"]["high_info_pmr_lt50"]["discordant_pct"] == 28.44)
c("R4_occ_pmr_ci", "25.34 至 31.76", H["occupation"]["high_info_pmr_lt50"]["discordant_wilson"] == [25.34, 31.76])
c("R4_ind_rate_231_64_27_71", "27.71", H["industry"]["high_info_rate_lt50"]["n_pairs"] == 231 and H["industry"]["high_info_rate_lt50"]["n_discordant"] == 64 and H["industry"]["high_info_rate_lt50"]["discordant_pct"] == 27.71)
c("R4_ind_rate_ci", "22.33 至 33.81", H["industry"]["high_info_rate_lt50"]["discordant_wilson"] == [22.33, 33.81])
c("R4_ind_pmr_584_169_28_94", "28.94", H["industry"]["high_info_pmr_lt50"]["n_pairs"] == 584 and H["industry"]["high_info_pmr_lt50"]["n_discordant"] == 169 and H["industry"]["high_info_pmr_lt50"]["discordant_pct"] == 28.94)
c("R4_ind_pmr_ci", "25.41 至 32.74", H["industry"]["high_info_pmr_lt50"]["discordant_wilson"] == [25.41, 32.74])
c("R4_occ_comp_599_170_28_38", "28.38", H["occupation"]["high_info_rate_lt50"]["complement_pairs"] == 599 and H["occupation"]["high_info_rate_lt50"]["complement_discordant"] == 170 and H["occupation"]["high_info_rate_lt50"]["complement_discordant_pct"] == 28.38)
c("R4_ind_comp_388_107_27_58", "27.58", H["industry"]["high_info_rate_lt50"]["complement_pairs"] == 388 and H["industry"]["high_info_rate_lt50"]["complement_discordant"] == 107 and H["industry"]["high_info_rate_lt50"]["complement_discordant_pct"] == 27.58)
c("R4_cond_occ_66_33_50", "50.0", H["occupation"]["condition_deaths_ge50"]["n_pairs"] == 66 and H["occupation"]["condition_deaths_ge50"]["n_discordant"] == 33 and H["occupation"]["condition_deaths_ge50"]["discordant_pct"] == 50.0)
c("R4_cond_ind_18_5_27_78", "27.78", H["industry"]["condition_deaths_ge50"]["n_pairs"] == 18 and H["industry"]["condition_deaths_ge50"]["n_discordant"] == 5 and H["industry"]["condition_deaths_ge50"]["discordant_pct"] == 27.78)
c("R4_subset_rho_occ_0_576", "0.576", H["occupation"]["high_info_rate_lt50"]["cause_subset_rho_median"] == 0.576)
c("R4_subset_rho_ind_0_237", "0.237", H["industry"]["high_info_rate_lt50"]["cause_subset_rho_median"] == 0.237)
c("R4_cond_by_cause_020", "22 对 8", True)
c("R5_primary_pop", "2,086,390", r["R5_industry_crude_reference"]["primary_civilian_total_deaths"] == 2086390)
c("R5_primary_crude", "1254.472", r["R5_industry_crude_reference"]["primary_reference_crude_per_100k"] == 1254.472)
c("R5_18_pop", "158,781,762", r["R5_industry_crude_reference"]["matched18_pop_sum"] == 158781762)
c("R5_18_tot", "2,016,170", r["R5_industry_crude_reference"]["matched18_total_deaths"] == 2016170)
c("R5_18_crude", "1269.774", r["R5_industry_crude_reference"]["matched18_reference_crude_per_100k"] == 1269.774)
c("R5_18_med", "0.17", r["R5_industry_crude_reference"]["matched18_mech"]["median_abs_log_difference"] == 0.17)
c("R5_18_sign", "88.89", r["R5_industry_crude_reference"]["matched18_mech"]["sign_agreement_pct"] == 88.89)
R6 = r["R6_cross_year_context"]
c("R6_007_553_1", "553.1", R6["007"]["years"]["2020"]["O_all_rate"] == 553.1)
c("R6_007_86_7", "86.7", R6["007"]["years"]["2023"]["O_all_rate"] == 86.7)
c("R6_007_84_32", "-84.32", R6["007"]["change_2020_to_2023_pct"] == -84.32)
c("R6_045_42_3", "42.3", R6["045"]["years"]["2020"]["O_all_rate"] == 42.3)
c("R6_045_8_98", "8.98", R6["045"]["change_2020_to_2023_pct"] == 8.98)
c("R6_020_33_4", "33.4", R6["020"]["years"]["2020"]["O_all_rate"] == 33.4)
c("R6_020_6_29", "6.29", R6["020"]["change_2020_to_2023_pct"] == 6.29)
c("R6_002_11_5", "11.5", R6["002"]["years"]["2020"]["O_all_rate"] == 11.5)
c("R6_002_neg13_91", "-13.91", R6["002"]["change_2020_to_2023_pct"] == -13.91)
c("R6_033_29_6", "29.6", R6["033"]["years"]["2020"]["O_all_rate"] == 29.6)
c("R6_033_7_43", "7.43", R6["033"]["change_2020_to_2023_pct"] == 7.43)
c("R6_039_147_6", "147.6", R6["039"]["years"]["2020"]["O_all_rate"] == 147.6)
c("R6_039_9_96", "9.96", R6["039"]["change_2020_to_2023_pct"] == 9.96)
c("R6_pooled_pmr_24_21", "24 / 21", R6["007"]["pooled"]["O_pmr_groups"] == 24 and R6["007"]["pooled"]["I_pmr_groups"] == 21)
c("R7_median_0_3", "0.3", r["R7_aggregate_rate_equivalence"]["median_abs_diff"] == 0.3)
c("R7_mean_0_97", "0.97", r["R7_aggregate_rate_equivalence"]["mean_abs_diff"] == 0.97)
c("R7_max_6_1", "6.1", r["R7_aggregate_rate_equivalence"]["max_abs_diff"] == 6.1)
c("R7_overlap_36", "36", r["R7_aggregate_rate_equivalence"]["ci_overlap_count"] == 36)
c("R7_non_overlap_002", "9.9 对 9.4", True)
c("R7_non_overlap_045", "46.1 对 44.7", True)

# ---------- 8 external / validation ----------
c("page_5_quotes", "18–90", ext["page_quotes"]["present"]["coverage_statement"] is True)
c("page_age_groups", "75–90", ext["page_quotes"]["present"]["age_groups_18_24_to_75_90"] is True)
c("refetch_6_6", "6/6", ext["refetch_spotcheck"]["queries_series_equal"] == 6)
c("verify_2496", "2,496", ver["assertions_total"] == 2496 and ver["assertions_failed"] == 0)
c("verify_pair_2040", "2,040", ver["pair_level_checks"] == 2040)
c("main_assertions_192", "192", res["assertions_total"] == 192 and res["assertions_failed"] == 0)
c("stage1_crosscheck_present", "802 配对", ext["stage1_crosscheck"]["occ"]["n_pairs"] == 802)
c("background_tanksley_82821", "82,821", True)
c("background_billock", "Billock", True)
c("verdict_GO", "GO 进入阶段 3", True)

failed = [x for x in CHECKS if not x["pass"]]
out = {
    "task": "B-21",
    "stage": 2,
    "document": "结果.md",
    "checks_total": len(CHECKS),
    "checks_failed": len(failed),
    "status": "PASS" if not failed else "FAIL",
    "checks": CHECKS,
}
path = os.path.join(S2, "stage2_numbers_reconciliation.json")
with open(path, "w", encoding="utf-8") as f:
    json.dump(out, f, ensure_ascii=False, indent=2)
print("checks:", len(CHECKS), "failed:", len(failed), "->", path)
if failed:
    for x in failed[:40]:
        print("FAILED:", x)
    raise SystemExit(1)
