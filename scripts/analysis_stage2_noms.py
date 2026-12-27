# -*- coding: utf-8 -*-
"""B-21 stage 2 main analysis: NOMS 2020-2023 PMR vs age-adjusted rate audit.

Reads derived panels in `阶段2-B-职业死亡测量审计/` (built by
build_stage2_noms_panels.py from the frozen 290-file cache) plus the frozen
cache for HTML count tables and page statements. Writes:
   阶段2-B-职业死亡测量审计/results_stage2.json
Every expected value is asserted in the output JSON; exits non-zero on failure.
"""
import os
import re
import json
import csv
import math
import hashlib

import numpy as np
from scipy.stats import spearmanr, kendalltau

HERE = os.path.dirname(os.path.abspath(__file__))
NOMS = os.path.abspath(os.path.join(HERE, ".."))
CACHE = os.path.join(NOMS, "_cache")
ROOT = os.path.abspath(os.path.join(NOMS, "..", "..", ".."))
STAGE2 = os.path.join(ROOT, "论文流水线", "阶段2-B-职业死亡测量审计")
STAGE1 = os.path.join(ROOT, "论文流水线", "阶段1-B-职业死亡测量审计")

SKIP = {"NIOSH NCHS Military", "NIOSH NCHS Other--Housewife", "All Occupations", "All Industries"}
MILITARY = "NIOSH NCHS Military"
HOUSEWIFE = "NIOSH NCHS Other--Housewife"
ALL = {"O": "All Occupations", "I": "All Industries"}
GROUP_CAUSES = {"009", "010", "021"}
SELECTED_CAUSES = ["007", "045", "020", "002", "033", "039"]
BOOT_SEED = 20261227
N_BOOT = 10000


def rd_csv(name):
    with open(os.path.join(STAGE2, name), encoding="utf-8-sig") as f:
        return list(csv.DictReader(f))


def bt(x):
    return str(x) == "True"


def fl(x):
    return None if x in ("", None) else float(x)


def in_(x):
    return None if x in ("", None) else int(x)


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def wilson(k, n, z=1.959963984540054):
    if n == 0:
        return [None, None]
    p = k / n
    d = 1 + z * z / n
    c = (p + z * z / (2 * n)) / d
    h = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / d
    return [round(100 * (c - h), 2), round(100 * (c + h), 2)]


def pct(k, n):
    return round(100.0 * k / n, 2)


def load_raw_series(path):
    with open(path, encoding="utf-8") as f:
        j = json.load(f)
    out = {}
    for s in j.get("Series", []):
        if s.get("Value") is not None:
            out[s["Label"]] = {
                "v": float(s["Value"]),
                "lo": None if s.get("LowerLimit") is None else float(s["LowerLimit"]),
                "hi": None if s.get("UpperLimit") is None else float(s["UpperLimit"]),
            }
    return out


def parse_tbl(path):
    html = open(path, encoding="utf-8", errors="ignore").read()
    m = re.search(r"<tbody>(.*?)</tbody>", html, re.S)
    rows = []
    if not m:
        return rows
    for tr in re.findall(r"<tr>(.*?)</tr>", m.group(1), re.S):
        vals = [re.sub(r"<[^>]+>", "", x).strip() for x in re.findall(r"<td[^>]*>(.*?)</td>", tr, re.S)]
        if len(vals) >= 6:
            rows.append(vals)
    return rows


def num(s):
    return int(str(s).replace(",", "").strip())


def fnum(s):
    return float(str(s).replace(",", "").strip())


def r3(x):
    return None if x is None else round(float(x), 3)


def r2(x):
    return None if x is None else round(float(x), 2)


def main():
    assertions = []

    def check(name, cond, value=None, got=None):
        assertions.append({"name": name, "pass": bool(cond), "value": value, "got": got})

    # =====================================================================
    # 0. input and panel fingerprints
    # =====================================================================
    meta = json.load(open(os.path.join(STAGE2, "build_meta.json"), encoding="utf-8"))
    check("meta_inputs_290_files", meta["inputs"]["n_files"] == 290, 290, meta["inputs"]["n_files"])
    check("meta_inputs_273_json", meta["inputs"]["n_json"] == 273, 273, meta["inputs"]["n_json"])
    check("meta_inputs_17_html", meta["inputs"]["n_html"] == 17, 17, meta["inputs"]["n_html"])
    for fn in meta["panel_order"]:
        p = meta["panels"][fn]
        actual_sha = sha256(os.path.join(STAGE2, fn))
        check("panel_sha_" + fn, actual_sha == p["sha256"], p["sha256"], actual_sha)
        check("panel_rows_" + fn, p["rows"] > 0, p["rows"], p["rows"])

    pairs = []
    for r in rd_csv("pairs_2023_panel.csv"):
        d = dict(r)
        d["pmr"] = fl(r["pmr"]); d["pmr_lo"] = fl(r["pmr_lo"]); d["pmr_hi"] = fl(r["pmr_hi"])
        d["rate"] = fl(r["rate"]); d["rate_lo"] = fl(r["rate_lo"]); d["rate_hi"] = fl(r["rate_hi"])
        d["all_rate"] = fl(r["all_rate"]); d["all_rate_lo"] = fl(r["all_rate_lo"]); d["all_rate_hi"] = fl(r["all_rate_hi"])
        d["pmr_rank"] = in_(r["pmr_rank"]); d["rate_rank"] = in_(r["rate_rank"]); d["n_groups"] = in_(r["n_groups"])
        for k in ["pmr_high", "rate_high", "discordant", "pmr_high_strict", "rate_high_strict",
                  "pmr_high_point", "rate_high_point", "discordant_strict", "discordant_point",
                  "high_info_pmr_lt50", "high_info_rate_lt50", "high_info_both_lt50",
                  "is_leaf_cause", "is_group_cause"]:
            d[k] = bt(r[k])
        d["rate_high_alt_ref"] = None if r["rate_high_alt_ref"] == "" else bt(r["rate_high_alt_ref"])
        d["pmr_rel_width"] = fl(r["pmr_rel_width"]); d["rate_rel_width"] = fl(r["rate_rel_width"])
        d["condition_deaths"] = in_(r["condition_deaths"])
        d["condition_deaths_ge50"] = None if r["condition_deaths_ge50"] == "" else bt(r["condition_deaths_ge50"])
        pairs.append(d)

    cause_panel = []
    for r in rd_csv("cause_2023_panel.csv"):
        d = dict(r)
        d["n_groups"] = in_(r["n_groups"]); d["top5_overlap"] = in_(r["top5_overlap"])
        d["top10_overlap"] = in_(r["top10_overlap"]); d["n_pmr_high"] = in_(r["n_pmr_high"])
        d["n_rate_high"] = in_(r["n_rate_high"]); d["n_discordant"] = in_(r["n_discordant"])
        d["n_discordant_strict"] = in_(r["n_discordant_strict"]); d["n_discordant_point"] = in_(r["n_discordant_point"])
        d["pmr_only_high"] = in_(r["pmr_only_high"]); d["rate_only_high"] = in_(r["rate_only_high"])
        d["both_high"] = in_(r["both_high"]); d["neither"] = in_(r["neither"])
        d["is_leaf_cause"] = bt(r["is_leaf_cause"]); d["is_group_cause"] = bt(r["is_group_cause"])
        d["spearman_rho"] = fl(r["spearman_rho"]); d["kendall_tau"] = fl(r["kendall_tau"])
        d["discordant_pct"] = fl(r["discordant_pct"])
        d["max_pmr_value"] = fl(r["max_pmr_value"]); d["max_rate_value"] = fl(r["max_rate_value"])
        cause_panel.append(d)

    excluded = rd_csv("excluded_causes_2023.csv")
    denom = []
    for r in rd_csv("denominators_2023_panel.csv"):
        d = dict(r)
        d["total_deaths_2023"] = in_(r["total_deaths_2023"]); d["condition_deaths_020"] = in_(r["condition_deaths_020"])
        d["population"] = in_(r["population"]); d["crude_all_cause_per_100k"] = fl(r["crude_all_cause_per_100k"])
        d["published_pmr_020"] = fl(r["published_pmr_020"]); d["published_rate_020"] = fl(r["published_rate_020"])
        d["implied_factor"] = fl(r["implied_factor"]); d["expected_allcause_ratio"] = fl(r["expected_allcause_ratio"])
        d["crude_pmr_020_from_counts"] = fl(r["crude_pmr_020_from_counts"])
        for k in ["has_rate_counterpart", "is_all_aggregate", "is_military", "is_housewife"]:
            d[k] = bt(r[k])
        denom.append(d)

    year_rows = rd_csv("year_selected_2020_2023.csv")
    agg_rows = rd_csv("all_aggregate_rates_2023.csv")

    check("pairs_total_1421", len(pairs) == 1421, 1421, len(pairs))
    check("pairs_occ_802", sum(1 for p in pairs if p["layer"] == "occupation") == 802)
    check("pairs_ind_619", sum(1 for p in pairs if p["layer"] == "industry") == 619)
    check("cause_panel_74", len(cause_panel) == 74, 74, len(cause_panel))
    check("excluded_rows_10", len(excluded) == 10, 10, len(excluded))
    check("excluded_codes_5", sorted(set(r["cause_code"] for r in excluded)) == ["022", "023", "037", "042", "045"],
          ["022", "023", "037", "042", "045"], sorted(set(r["cause_code"] for r in excluded)))
    check("denom_rows_45", len(denom) == 45, 45, len(denom))
    check("denom_occ_24", sum(1 for d in denom if d["layer"] == "occupation") == 24)
    check("denom_ind_21", sum(1 for d in denom if d["layer"] == "industry") == 21)
    check("year_rows_30", len(year_rows) == 30, 30, len(year_rows))
    check("agg_rows_38", len(agg_rows) == 38, 38, len(agg_rows))
    check("pairs_no_skip_labels", all(p["group"] not in SKIP for p in pairs))
    check("occ_unique_groups_22", len(set(p["group"] for p in pairs if p["layer"] == "occupation")) == 22)
    check("ind_unique_groups_18", len(set(p["group"] for p in pairs if p["layer"] == "industry")) == 18)

    # =====================================================================
    # 1. main results (2023, definition A)
    # =====================================================================
    main_results = {}
    cause_level_out = {}
    for layer in ["occupation", "industry"]:
        pr = [p for p in pairs if p["layer"] == layer]
        n = len(pr)
        pmr_h = [p for p in pr if p["pmr_high"]]
        rate_h = [p for p in pr if p["rate_high"]]
        disc = [p for p in pr if p["discordant"]]
        dirs = {k: sum(1 for p in pr if p["direction"] == k) for k in
                ["both_high", "pmr_only_high", "rate_only_high", "neither"]}
        # cause-level metrics recomputed from pairs (also include scipy p-values)
        causes_here = [c for c in cause_panel if c["layer"] == layer]
        cl_rows = []
        for c in causes_here:
            sub = [p for p in pr if p["cause_code"] == c["cause_code"]]
            pv = [p["pmr"] for p in sub]; rv = [p["rate"] for p in sub]
            rho, p_rho = spearmanr(pv, rv)
            tau, p_tau = kendalltau(pv, rv, variant="b")
            cl_rows.append({
                "cause_code": c["cause_code"], "cause_label": c["cause_label"],
                "is_leaf_cause": c["is_leaf_cause"], "is_group_cause": c["is_group_cause"],
                "n_groups": len(sub), "spearman_rho": r3(rho), "spearman_p": round(float(p_rho), 6),
                "kendall_tau": r3(tau), "kendall_p": round(float(p_tau), 6),
                "top5_overlap": c["top5_overlap"], "top10_overlap": c["top10_overlap"],
                "n_pmr_high": c["n_pmr_high"], "n_rate_high": c["n_rate_high"],
                "n_discordant": c["n_discordant"], "discordant_pct": c["discordant_pct"],
                "n_discordant_strict": c["n_discordant_strict"], "n_discordant_point": c["n_discordant_point"],
                "pmr_only_high": c["pmr_only_high"], "rate_only_high": c["rate_only_high"],
                "both_high": c["both_high"], "neither": c["neither"],
                "max_pmr_group": c["max_pmr_group"], "max_pmr_value": c["max_pmr_value"],
                "max_rate_group": c["max_rate_group"], "max_rate_value": c["max_rate_value"],
            })
        cl_rows_sorted = sorted(cl_rows, key=lambda x: x["spearman_rho"])
        rhos = [c["spearman_rho"] for c in cl_rows]
        taus = [c["kendall_tau"] for c in cl_rows]
        rs = np.random.RandomState(BOOT_SEED)
        samples = np.array(rhos)[rs.randint(0, len(rhos), size=(N_BOOT, len(rhos)))].astype(float)
        boot_med = np.median(samples, axis=1)
        summary = {
            "n_causes": len(cl_rows),
            "n_pairs": n,
            "n_pmr_high": len(pmr_h), "pmr_high_pct": pct(len(pmr_h), n), "pmr_high_wilson": wilson(len(pmr_h), n),
            "n_rate_high": len(rate_h), "rate_high_pct": pct(len(rate_h), n), "rate_high_wilson": wilson(len(rate_h), n),
            "n_discordant": len(disc), "discordant_pct": pct(len(disc), n),
            "discordant_wilson": wilson(len(disc), n),
            "direction": dirs,
            "direction_pct": {k: pct(v, n) for k, v in dirs.items()},
            "rho_median": r3(np.median(rhos)), "rho_q1": r3(np.percentile(rhos, 25)),
            "rho_q3": r3(np.percentile(rhos, 75)), "rho_mean": r3(np.mean(rhos)),
            "rho_min": r3(np.min(rhos)), "rho_max": r3(np.max(rhos)),
            "rho_median_bootstrap_ci": [r3(np.percentile(boot_med, 2.5)), r3(np.percentile(boot_med, 97.5))],
            "tau_median": r3(np.median(taus)), "tau_min": r3(np.min(taus)), "tau_max": r3(np.max(taus)),
            "min_cause": {"code": cl_rows_sorted[0]["cause_code"], "label": cl_rows_sorted[0]["cause_label"],
                          "rho": cl_rows_sorted[0]["spearman_rho"]},
            "max_cause": {"code": cl_rows_sorted[-1]["cause_code"], "label": cl_rows_sorted[-1]["cause_label"],
                          "rho": cl_rows_sorted[-1]["spearman_rho"]},
            "top5_overlap_mean": r2(np.mean([c["top5_overlap"] for c in cl_rows])),
            "top5_overlap_median": r3(np.median([c["top5_overlap"] for c in cl_rows])),
            "top10_overlap_mean": r2(np.mean([c["top10_overlap"] for c in cl_rows])),
            "top10_overlap_median": r3(np.median([c["top10_overlap"] for c in cl_rows])),
            "rho_negative": sum(1 for x in rhos if x < 0),
            "rho_lt_0_5": sum(1 for x in rhos if x < 0.5),
            "rho_lt_0_7": sum(1 for x in rhos if x < 0.7),
            "rho_ge_0_7": sum(1 for x in rhos if x >= 0.7),
            "causes_p_rho_lt_0_05": sum(1 for c in cl_rows if c["spearman_p"] < 0.05),
            "causes_p_rho_lt_0_01": sum(1 for c in cl_rows if c["spearman_p"] < 0.01),
            "cause_rows": cl_rows_sorted,
        }
        main_results[layer] = summary
        cause_level_out[layer] = cl_rows_sorted

    # hard-coded expectations from the stage-1 reproduction checks
    oc, ind = main_results["occupation"], main_results["industry"]
    check("occ_n_causes_37", oc["n_causes"] == 37, 37, oc["n_causes"])
    check("ind_n_causes_37", ind["n_causes"] == 37, 37, ind["n_causes"])
    check("occ_n_pairs_802", oc["n_pairs"] == 802, 802, oc["n_pairs"])
    check("ind_n_pairs_619", ind["n_pairs"] == 619, 619, ind["n_pairs"])
    check("occ_pmr_high_224", oc["n_pmr_high"] == 224, 224, oc["n_pmr_high"])
    check("occ_rate_high_143", oc["n_rate_high"] == 143, 143, oc["n_rate_high"])
    check("occ_discordant_221", oc["n_discordant"] == 221, 221, oc["n_discordant"])
    check("occ_discordant_pct_27_56", abs(oc["discordant_pct"] - 27.56) < 0.01, 27.56, oc["discordant_pct"])
    check("occ_discordant_wilson", oc["discordant_wilson"] == [24.58, 30.75], [24.58, 30.75], oc["discordant_wilson"])
    check("ind_pmr_high_165", ind["n_pmr_high"] == 165, 165, ind["n_pmr_high"])
    check("ind_rate_high_138", ind["n_rate_high"] == 138, 138, ind["n_rate_high"])
    check("ind_discordant_171", ind["n_discordant"] == 171, 171, ind["n_discordant"])
    check("ind_discordant_pct_27_63", abs(ind["discordant_pct"] - 27.63) < 0.01, 27.63, ind["discordant_pct"])
    check("ind_discordant_wilson", ind["discordant_wilson"] == [24.25, 31.28], [24.25, 31.28], ind["discordant_wilson"])
    for layer, d in [("occupation", oc), ("industry", ind)]:
        dsum = sum(d["direction"].values())
        check("direction_sum_" + layer, dsum == d["n_pairs"], d["n_pairs"], dsum)
    check("occ_direction_counts", oc["direction"] == {"both_high": 73, "pmr_only_high": 151,
                                                     "rate_only_high": 70, "neither": 508}, None, oc["direction"])
    check("ind_direction_counts", ind["direction"] == {"both_high": 66, "pmr_only_high": 99,
                                                      "rate_only_high": 72, "neither": 382}, None, ind["direction"])
    check("occ_rho_median_0_255", abs(oc["rho_median"] - 0.255) < 0.002, 0.255, oc["rho_median"])
    check("occ_rho_q1_0_130", abs(oc["rho_q1"] - 0.130) < 0.002, 0.130, oc["rho_q1"])
    check("occ_rho_q3_0_506", abs(oc["rho_q3"] - 0.506) < 0.002, 0.506, oc["rho_q3"])
    check("occ_rho_mean_0_298", abs(oc["rho_mean"] - 0.298) < 0.002, 0.298, oc["rho_mean"])
    check("occ_rho_min_neg_0_255", abs(oc["rho_min"] + 0.255) < 0.002, -0.255, oc["rho_min"])
    check("occ_rho_max_0_929", abs(oc["rho_max"] - 0.929) < 0.002, 0.929, oc["rho_max"])
    check("ind_rho_median_0_193", abs(ind["rho_median"] - 0.193) < 0.002, 0.193, ind["rho_median"])
    check("ind_rho_q1_0_043", abs(ind["rho_q1"] - 0.043) < 0.002, 0.043, ind["rho_q1"])
    check("ind_rho_q3_0_394", abs(ind["rho_q3"] - 0.394) < 0.002, 0.394, ind["rho_q3"])
    check("ind_rho_mean_0_200", abs(ind["rho_mean"] - 0.200) < 0.002, 0.200, ind["rho_mean"])
    check("ind_rho_min_neg_0_605", abs(ind["rho_min"] + 0.605) < 0.002, -0.605, ind["rho_min"])
    check("ind_rho_max_0_708", abs(ind["rho_max"] - 0.708) < 0.002, 0.708, ind["rho_max"])
    check("occ_tau_median_0_195", abs(oc["tau_median"] - 0.195) < 0.002, 0.195, oc["tau_median"])
    check("ind_tau_median_0_136", abs(ind["tau_median"] - 0.136) < 0.002, 0.136, ind["tau_median"])
    check("occ_rho_negative_6", oc["rho_negative"] == 6, 6, oc["rho_negative"])
    check("occ_rho_lt_05_27", oc["rho_lt_0_5"] == 27, 27, oc["rho_lt_0_5"])
    check("occ_rho_lt_07_32", oc["rho_lt_0_7"] == 32, 32, oc["rho_lt_0_7"])
    check("occ_rho_ge_07_5", oc["rho_ge_0_7"] == 5, 5, oc["rho_ge_0_7"])
    check("ind_rho_negative_9", ind["rho_negative"] == 9, 9, ind["rho_negative"])
    check("ind_rho_lt_05_32", ind["rho_lt_0_5"] == 32, 32, ind["rho_lt_0_5"])
    check("ind_rho_lt_07_36", ind["rho_lt_0_7"] == 36, 36, ind["rho_lt_0_7"])
    check("ind_rho_ge_07_1", ind["rho_ge_0_7"] == 1, 1, ind["rho_ge_0_7"])
    check("occ_top5_mean_1_78", abs(oc["top5_overlap_mean"] - 1.78) < 0.01, 1.78, oc["top5_overlap_mean"])
    check("occ_top5_median_1", oc["top5_overlap_median"] == 1, 1, oc["top5_overlap_median"])
    check("ind_top5_mean_2_14", abs(ind["top5_overlap_mean"] - 2.14) < 0.01, 2.14, ind["top5_overlap_mean"])
    check("ind_top5_median_2", ind["top5_overlap_median"] == 2, 2, ind["top5_overlap_median"])
    check("occ_top10_mean_5_62", abs(oc["top10_overlap_mean"] - 5.62) < 0.01, 5.62, oc["top10_overlap_mean"])
    check("ind_top10_mean_6_38", abs(ind["top10_overlap_mean"] - 6.38) < 0.01, 6.38, ind["top10_overlap_mean"])
    check("occ_min_cause_040", oc["min_cause"]["code"] == "040" and abs(oc["min_cause"]["rho"] + 0.255) < 0.002, None, oc["min_cause"])
    check("occ_max_cause_002", oc["max_cause"]["code"] == "002" and abs(oc["max_cause"]["rho"] - 0.929) < 0.002, None, oc["max_cause"])
    check("ind_min_cause_027", ind["min_cause"]["code"] == "027" and abs(ind["min_cause"]["rho"] + 0.605) < 0.002, None, ind["min_cause"])
    check("ind_max_cause_033", ind["max_cause"]["code"] == "033" and abs(ind["max_cause"]["rho"] - 0.708) < 0.002, None, ind["max_cause"])
    check("occ_rho_boot_ci", oc["rho_median_bootstrap_ci"] == [0.178, 0.383], [0.178, 0.383], oc["rho_median_bootstrap_ci"])
    check("ind_rho_boot_ci", ind["rho_median_bootstrap_ci"] == [0.101, 0.336], [0.101, 0.336], ind["rho_median_bootstrap_ci"])
    check("occ_p_below_05_count", oc["causes_p_rho_lt_0_05"] >= 1, ">=1", oc["causes_p_rho_lt_0_05"])
    check("ind_p_below_05_count", ind["causes_p_rho_lt_0_05"] >= 1, ">=1", ind["causes_p_rho_lt_0_05"])

    # =====================================================================
    # 2. definition sensitivity (A-E + industry alternative reference)
    # =====================================================================
    sensitivity = {}
    for layer in ["occupation", "industry"]:
        pr = [p for p in pairs if p["layer"] == layer]
        defs = {
            "A_primary": ("pmr_high", "rate_high"),
            "B_strictCI": ("pmr_high_strict", "rate_high_strict"),
            "C_point": ("pmr_high_point", "rate_high_point"),
            "D_pmrCI_ratePoint": ("pmr_high", "rate_high_point"),
            "E_pmrPoint_rateCI": ("pmr_high_point", "rate_high"),
        }
        out = {}
        for nm, (pk, rk) in defs.items():
            ph = sum(1 for p in pr if p[pk])
            rh = sum(1 for p in pr if p[rk])
            d = sum(1 for p in pr if p[pk] != p[rk])
            out[nm] = {"pairs": len(pr), "pmr_high": ph, "rate_high": rh, "discordant": d,
                       "discordant_pct": pct(d, len(pr)), "discordant_wilson": wilson(d, len(pr))}
        if layer == "industry":
            ph = sum(1 for p in pr if p["pmr_high"])
            rh = sum(1 for p in pr if p["rate_high_alt_ref"])
            d = sum(1 for p in pr if p["pmr_high"] != p["rate_high_alt_ref"])
            out["F_alt_reference_all_occupations"] = {"pairs": len(pr), "pmr_high": ph, "rate_high": rh,
                                                      "discordant": d, "discordant_pct": pct(d, len(pr)),
                                                      "discordant_wilson": wilson(d, len(pr))}
        sensitivity[layer] = out

    s_occ, s_ind = sensitivity["occupation"], sensitivity["industry"]
    check("sens_A_occ_221_27_56", s_occ["A_primary"]["discordant"] == 221 and abs(s_occ["A_primary"]["discordant_pct"] - 27.56) < 0.01)
    check("sens_A_ind_171_27_63", s_ind["A_primary"]["discordant"] == 171 and abs(s_ind["A_primary"]["discordant_pct"] - 27.63) < 0.01)
    check("sens_B_occ_222_27_68", s_occ["B_strictCI"]["discordant"] == 222 and abs(s_occ["B_strictCI"]["discordant_pct"] - 27.68) < 0.01, None, s_occ["B_strictCI"])
    check("sens_B_ind_162_26_17", s_ind["B_strictCI"]["discordant"] == 162 and abs(s_ind["B_strictCI"]["discordant_pct"] - 26.17) < 0.01, None, s_ind["B_strictCI"])
    check("sens_C_occ_321_40_02", s_occ["C_point"]["discordant"] == 321 and abs(s_occ["C_point"]["discordant_pct"] - 40.02) < 0.01, None, s_occ["C_point"])
    check("sens_C_ind_277_44_75", s_ind["C_point"]["discordant"] == 277 and abs(s_ind["C_point"]["discordant_pct"] - 44.75) < 0.01, None, s_ind["C_point"])
    check("sens_D_occ_305_38_03", s_occ["D_pmrCI_ratePoint"]["discordant"] == 305 and abs(s_occ["D_pmrCI_ratePoint"]["discordant_pct"] - 38.03) < 0.01, None, s_occ["D_pmrCI_ratePoint"])
    check("sens_D_ind_262_42_33", s_ind["D_pmrCI_ratePoint"]["discordant"] == 262 and abs(s_ind["D_pmrCI_ratePoint"]["discordant_pct"] - 42.33) < 0.01, None, s_ind["D_pmrCI_ratePoint"])
    check("sens_E_occ_339_42_27", s_occ["E_pmrPoint_rateCI"]["discordant"] == 339 and abs(s_occ["E_pmrPoint_rateCI"]["discordant_pct"] - 42.27) < 0.01, None, s_occ["E_pmrPoint_rateCI"])
    check("sens_E_ind_260_42_00", s_ind["E_pmrPoint_rateCI"]["discordant"] == 260 and abs(s_ind["E_pmrPoint_rateCI"]["discordant_pct"] - 42.00) < 0.01, None, s_ind["E_pmrPoint_rateCI"])
    check("sens_F_ind_172_27_79", s_ind["F_alt_reference_all_occupations"]["discordant"] == 172 and abs(s_ind["F_alt_reference_all_occupations"]["discordant_pct"] - 27.79) < 0.01, None, s_ind["F_alt_reference_all_occupations"])

    # =====================================================================
    # 3. examples and naive ranking comparison
    # =====================================================================
    def get_pair(layer, code, group):
        return next(p for p in pairs if p["layer"] == layer and p["cause_code"] == code and p["group"] == group)

    def ex(layer, code, groups):
        pr = [p for p in pairs if p["layer"] == layer and p["cause_code"] == code]
        pr_sorted_p = sorted(pr, key=lambda p: (-p["pmr"], p["group"]))
        pr_sorted_r = sorted(pr, key=lambda p: (-p["rate"], p["group"]))
        return {
            "n_groups": len(pr),
            "all_rate": pr[0]["all_rate"] if pr else None,
            "all_rate_lo": pr[0]["all_rate_lo"] if pr else None,
            "all_rate_hi": pr[0]["all_rate_hi"] if pr else None,
            "top5_pmr_groups": [p["group"] for p in pr_sorted_p[:5]],
            "top5_rate_groups": [p["group"] for p in pr_sorted_r[:5]],
            "n_pmr_high": sum(1 for p in pr if p["pmr_high"]),
            "n_rate_high": sum(1 for p in pr if p["rate_high"]),
            "n_discordant": sum(1 for p in pr if p["discordant"]),
            "groups": {},
        }

    def ex_add(base, layer, code, groups):
        for g in groups:
            p = get_pair(layer, code, g)
            base["groups"][g] = {k: p[k] for k in
                                 ["pmr", "pmr_lo", "pmr_hi", "pmr_rank", "rate", "rate_lo", "rate_hi",
                                  "rate_rank", "pmr_high", "rate_high", "discordant", "direction",
                                  "condition_deaths"]}
        return base

    examples = {
        "suicide_occupation": ex_add(ex("occupation", "020", []), "occupation", "020",
                                     ["Computer and Mathematical", "Architecture and Engineering",
                                      "Construction and Extraction", "Installation, Maintenance, and Repair"]),
        "neoplasm_occupation": ex_add(ex("occupation", "021", []), "occupation", "021", ["Legal"]),
        "other_diseases_occupation": ex_add(ex("occupation", "040", []), "occupation", "040",
                                            ["Installation, Maintenance, and Repair"]),
        "colorectal_industry": ex_add(ex("industry", "027", []), "industry", "027",
                                      ["Real Estate, Rental, and Leasing"]),
        "suicide_industry": ex_add(ex("industry", "020", []), "industry", "020",
                                   ["Mining", "Utilities", "Construction"]),
    }
    e = examples
    check("ex_suicide_occ_n22", e["suicide_occupation"]["n_groups"] == 22)
    check("ex_suicide_occ_all_rate_35_5", e["suicide_occupation"]["all_rate"] == 35.5 and e["suicide_occupation"]["all_rate_lo"] == 34.2 and e["suicide_occupation"]["all_rate_hi"] == 36.8, None, e["suicide_occupation"]["all_rate"])
    check("ex_suicide_computer_pmr170_rate40_4_ranks", e["suicide_occupation"]["groups"]["Computer and Mathematical"]["pmr"] == 170 and e["suicide_occupation"]["groups"]["Computer and Mathematical"]["pmr_rank"] == 2 and e["suicide_occupation"]["groups"]["Computer and Mathematical"]["rate"] == 40.4 and e["suicide_occupation"]["groups"]["Computer and Mathematical"]["rate_rank"] == 7, None, e["suicide_occupation"]["groups"]["Computer and Mathematical"])
    check("ex_suicide_arch_pmr170_rate82_4_ranks", e["suicide_occupation"]["groups"]["Architecture and Engineering"]["pmr"] == 170 and e["suicide_occupation"]["groups"]["Architecture and Engineering"]["pmr_rank"] == 1 and e["suicide_occupation"]["groups"]["Architecture and Engineering"]["rate"] == 82.4 and e["suicide_occupation"]["groups"]["Architecture and Engineering"]["rate_rank"] == 4)
    check("ex_suicide_construction_rate105_3_rank1", e["suicide_occupation"]["groups"]["Construction and Extraction"]["rate"] == 105.3 and e["suicide_occupation"]["groups"]["Construction and Extraction"]["rate_rank"] == 1 and e["suicide_occupation"]["groups"]["Construction and Extraction"]["pmr"] == 115 and e["suicide_occupation"]["groups"]["Construction and Extraction"]["pmr_rank"] == 11)
    check("ex_suicide_install_rate104_2_rank2", e["suicide_occupation"]["groups"]["Installation, Maintenance, and Repair"]["rate"] == 104.2 and e["suicide_occupation"]["groups"]["Installation, Maintenance, and Repair"]["rate_rank"] == 2)
    check("ex_suicide_occ_discordant_8", e["suicide_occupation"]["n_discordant"] == 8, 8, e["suicide_occupation"]["n_discordant"])
    check("ex_neoplasm_legal_pmr115_rank1_rate493_5_rank22", e["neoplasm_occupation"]["groups"]["Legal"]["pmr"] == 115 and e["neoplasm_occupation"]["groups"]["Legal"]["pmr_rank"] == 1 and e["neoplasm_occupation"]["groups"]["Legal"]["rate"] == 493.5 and e["neoplasm_occupation"]["groups"]["Legal"]["rate_rank"] == 22)
    check("ex_neoplasm_all_rate_965_9", e["neoplasm_occupation"]["all_rate"] == 965.9)
    check("ex_other_install_pmr88_rank21_rate1951_9_rank3", e["other_diseases_occupation"]["groups"]["Installation, Maintenance, and Repair"]["pmr"] == 88 and e["other_diseases_occupation"]["groups"]["Installation, Maintenance, and Repair"]["pmr_rank"] == 21 and e["other_diseases_occupation"]["groups"]["Installation, Maintenance, and Repair"]["rate"] == 1951.9 and e["other_diseases_occupation"]["groups"]["Installation, Maintenance, and Repair"]["rate_rank"] == 3)
    check("ex_other_all_rate_1023_5", e["other_diseases_occupation"]["all_rate"] == 1023.5)
    check("ex_colorectal_n17_realestate_pmr113_rank3_rate38_4_rank17", e["colorectal_industry"]["n_groups"] == 17 and e["colorectal_industry"]["groups"]["Real Estate, Rental, and Leasing"]["pmr"] == 113 and e["colorectal_industry"]["groups"]["Real Estate, Rental, and Leasing"]["pmr_rank"] == 3 and e["colorectal_industry"]["groups"]["Real Estate, Rental, and Leasing"]["rate"] == 38.4 and e["colorectal_industry"]["groups"]["Real Estate, Rental, and Leasing"]["rate_rank"] == 17)
    check("ex_colorectal_all_rate_76_9", e["colorectal_industry"]["all_rate"] == 76.9)
    check("ex_suicide_ind_utilities_pmr149_rate100_6", e["suicide_industry"]["groups"]["Utilities"]["pmr"] == 149 and e["suicide_industry"]["groups"]["Utilities"]["rate"] == 100.6)
    check("ex_suicide_ind_mining_rate112_0_rank1", e["suicide_industry"]["groups"]["Mining"]["rate"] == 112.0 and e["suicide_industry"]["groups"]["Mining"]["rate_rank"] == 1)
    check("ex_suicide_ind_construction_pmr112_rate80_9", e["suicide_industry"]["groups"]["Construction"]["pmr"] == 112 and e["suicide_industry"]["groups"]["Construction"]["rate"] == 80.9)

    # =====================================================================
    # 4. drug overdose 045 platform gap (2023 and all four years)
    # =====================================================================
    OD = {}
    for yr in ["2020", "2021", "2022", "2023"]:
        OD[yr] = {
            "O_pmr_groups": len(load_raw_series(os.path.join(CACHE, "noms_O_pmr_045_%s.json" % yr))),
            "I_pmr_groups": len(load_raw_series(os.path.join(CACHE, "noms_I_pmr_045_%s.json" % yr))),
            "O_rate_groups": len(load_raw_series(os.path.join(CACHE, "noms_O_rate_045_%s.json" % yr))),
            "I_rate_groups": len(load_raw_series(os.path.join(CACHE, "noms_I_rate_045_%s.json" % yr))),
        }
    rate045 = load_raw_series(os.path.join(CACHE, "noms_O_rate_045_2023.json"))
    all_occ_045 = rate045["All Occupations"]
    t045, _ = (lambda html: (re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", re.sub(r"<script.*?</script>|<style.*?</style>", " ", html, flags=re.S))), html))(
        open(os.path.join(CACHE, "noms_O_pmr_045_2023.html"), encoding="utf-8", errors="ignore").read())
    OD["all_occupations_rate_2023"] = all_occ_045["v"]
    OD["all_occupations_rate_lo_2023"] = all_occ_045["lo"]
    OD["all_occupations_rate_hi_2023"] = all_occ_045["hi"]
    o_rate_045_t = parse_tbl(os.path.join(CACHE, "noms_O_rate_045_2023.html"))
    OD["all_occupations_rate_deaths_2023"] = num(o_rate_045_t[0][2])
    OD["pmr_page_no_records"] = "No records were found" in t045
    check("045_pmr_empty_all_four_years", all(OD[y]["O_pmr_groups"] == 0 and OD[y]["I_pmr_groups"] == 0 for y in ["2020", "2021", "2022", "2023"]), None, OD)
    check("045_rate_present_all_four_years", all(OD[y]["O_rate_groups"] == 23 and OD[y]["I_rate_groups"] in (20, 21) for y in ["2020", "2021", "2022", "2023"]), None, OD)
    check("045_all_occupations_rate_46_1", all_occ_045["v"] == 46.1 and all_occ_045["lo"] == 45.5 and all_occ_045["hi"] == 46.7, None, all_occ_045)
    check("045_pmr_page_no_records", OD["pmr_page_no_records"])
    check("045_all_occupations_deaths_76578", OD["all_occupations_rate_deaths_2023"] == 76578, 76578, OD["all_occupations_rate_deaths_2023"])

    # =====================================================================
    # 5. mechanism decomposition (all-cause burden vs implied factor)
    # =====================================================================
    def mech_corr(rows, xfield, yfield):
        x = [math.log(r[xfield]) for r in rows]
        y = [math.log(r[yfield]) for r in rows]
        rho, p = spearmanr(x, y)
        return {
            "n_groups": len(rows),
            "spearman_log_implied_vs_allcause_ratio": r3(rho),
            "p_value": round(float(p), 6),
            "median_abs_log_difference": r3(np.median(np.abs(np.array(x) - np.array(y)))),
            "mean_abs_log_difference": r3(np.mean(np.abs(np.array(x) - np.array(y)))),
            "sign_agreement_pct": r2(100.0 * sum(1 for a, b in zip(x, y) if (a > 0) == (b > 0)) / len(rows)),
        }

    mech = {}
    mech["occupation_suicide_020"] = mech_corr([d for d in denom if d["layer"] == "occupation" and d["implied_factor"] is not None], "implied_factor", "expected_allcause_ratio")
    mech["industry_suicide_020"] = mech_corr([d for d in denom if d["layer"] == "industry" and d["implied_factor"] is not None], "implied_factor", "expected_allcause_ratio")

    def mech_occ_html(code):
        pt = parse_tbl(os.path.join(CACHE, "noms_pmr_%s_2023.html" % code))
        rt = parse_tbl(os.path.join(CACHE, "noms_rate_%s_2023.html" % code))
        pd = {r[0]: r for r in pt}; rd = {r[0]: r for r in rt}
        o_all_total = sum(num(r[1]) for r in pt)
        o_all_crude = o_all_total / num(rt[0][1]) * 100000.0
        all_rate = fnum(rt[0][3])
        rows = []
        for g in pd:
            if g in rd and g != "All Occupations":
                tot = num(pd[g][1]); pop = num(rd[g][1]); pmr = fnum(pd[g][3]); rate = fnum(rd[g][3])
                crude = tot / pop * 100000.0
                rows.append({"implied_factor": (pmr / 100.0) / (rate / all_rate), "expected_allcause_ratio": o_all_crude / crude})
        return mech_corr(rows, "implied_factor", "expected_allcause_ratio")

    mech["occupation_neoplasm_021"] = mech_occ_html("021")
    mech["occupation_other_040"] = mech_occ_html("040")

    o_rows = [d for d in denom if d["layer"] == "occupation" and d["crude_pmr_020_from_counts"] is not None]
    crude_v = [d["crude_pmr_020_from_counts"] for d in o_rows]
    pub_v = [d["published_pmr_020"] for d in o_rows]
    comp_row = next(d for d in denom if d["layer"] == "occupation" and d["group"] == "Computer and Mathematical")
    mech["crude_pmr_vs_published_020_occupation"] = {
        "n_groups": len(o_rows),
        "spearman": r3(spearmanr(crude_v, pub_v)[0]),
        "median_abs_difference_points": r3(np.median(np.abs(np.array(crude_v) - np.array(pub_v)))),
        "min_published_minus_crude": r3(np.min(np.array(pub_v) - np.array(crude_v))),
        "max_published_minus_crude": r3(np.max(np.array(pub_v) - np.array(crude_v))),
        "computer_crude_pmr": comp_row["crude_pmr_020_from_counts"],
        "computer_published_pmr": comp_row["published_pmr_020"],
    }
    check("mech_occ_020_n22_rho0_811", mech["occupation_suicide_020"]["n_groups"] == 22 and abs(mech["occupation_suicide_020"]["spearman_log_implied_vs_allcause_ratio"] - 0.811) < 0.002, None, mech["occupation_suicide_020"])
    check("mech_occ_020_p_0_000005", abs(mech["occupation_suicide_020"]["p_value"] - 0.000005) < 0.000002, 0.000005, mech["occupation_suicide_020"]["p_value"])
    check("mech_ind_020_n18_rho0_775", mech["industry_suicide_020"]["n_groups"] == 18 and abs(mech["industry_suicide_020"]["spearman_log_implied_vs_allcause_ratio"] - 0.775) < 0.002, None, mech["industry_suicide_020"])
    check("mech_ind_020_p_0_000158", abs(mech["industry_suicide_020"]["p_value"] - 0.000158) < 0.000002, 0.000158, mech["industry_suicide_020"]["p_value"])
    check("mech_occ_021_rho0_684", abs(mech["occupation_neoplasm_021"]["spearman_log_implied_vs_allcause_ratio"] - 0.684) < 0.003, 0.684, mech["occupation_neoplasm_021"])
    check("mech_occ_040_rho0_596", abs(mech["occupation_other_040"]["spearman_log_implied_vs_allcause_ratio"] - 0.596) < 0.003, 0.596, mech["occupation_other_040"])
    check("mech_crude_vs_pub_rho0_559_median26_45", abs(mech["crude_pmr_vs_published_020_occupation"]["spearman"] - 0.559) < 0.002 and abs(mech["crude_pmr_vs_published_020_occupation"]["median_abs_difference_points"] - 26.45) < 0.02, None, mech["crude_pmr_vs_published_020_occupation"])
    check("mech_computer_crude_212_9_vs_170", comp_row["crude_pmr_020_from_counts"] == 212.9 and comp_row["published_pmr_020"] == 170.0, None, comp_row)

    # =====================================================================
    # 6. robustness checks
    # =====================================================================
    robustness = {}

    # R2 special groups exclusion audit (primary already excludes)
    spec = {"occupation": {"pmr_only": [], "rate_only": []}, "industry": {"pmr_only": [], "rate_only": []}}
    for T, layer in [("O", "occupation"), ("I", "industry")]:
        labs_p, labs_r = set(), set()
        for code in sorted(set(p["cause_code"] for p in pairs)):
            P = load_raw_series(os.path.join(CACHE, "noms_%s_pmr_%s_2023.json" % (T, code)))
            R = load_raw_series(os.path.join(CACHE, "noms_%s_rate_%s_2023.json" % (T, code)))
            if P or R:
                labs_p |= set(P); labs_r |= set(R)
        spec[layer]["pmr_only"] = sorted(labs_p - labs_r)
        spec[layer]["rate_only"] = sorted(labs_r - labs_p)
    spec["military_or_housewife_above_civilian_max"] = []
    spec["causes_where_special_group_would_top_civilian"] = {"occupation": 0, "industry": 0}
    for T, layer in [("O", "occupation"), ("I", "industry")]:
        for r in cause_panel:
            if r["layer"] != layer:
                continue
            code = r["cause_code"]
            P = load_raw_series(os.path.join(CACHE, "noms_%s_pmr_%s_2023.json" % (T, code)))
            civ = [k for k in P if k not in SKIP]
            if len(civ) < 8:
                continue
            civ_max = max(P[k]["v"] for k in civ)
            top_flag = False
            for sp in [MILITARY, HOUSEWIFE]:
                if sp in P and P[sp]["v"] > civ_max:
                    spec["military_or_housewife_above_civilian_max"].append({
                        "layer": layer, "cause_code": code, "cause_label": r["cause_label"],
                        "special_group": sp, "special_pmr": P[sp]["v"], "civilian_max": civ_max,
                    })
                    top_flag = True
            if top_flag:
                spec["causes_where_special_group_would_top_civilian"][layer] += 1
    spec["primary_pairs_with_special_groups"] = sum(1 for p in pairs if p["group"] in {MILITARY, HOUSEWIFE})
    robustness["R2_special_groups"] = spec
    check("special_groups_occ_pmr_only_2", len(spec["occupation"]["pmr_only"]) == 2, 2, spec["occupation"]["pmr_only"])
    check("special_groups_ind_pmr_only_3", len(spec["industry"]["pmr_only"]) == 3, 3, spec["industry"]["pmr_only"])
    check("special_groups_occ_rate_only_1", spec["occupation"]["rate_only"] == ["All Occupations"], None, spec["occupation"]["rate_only"])
    check("special_groups_ind_rate_only_2", len(spec["industry"]["rate_only"]) == 2, 2, spec["industry"]["rate_only"])
    check("special_groups_primary_excludes_all", spec["primary_pairs_with_special_groups"] == 0, 0, spec["primary_pairs_with_special_groups"])
    check("special_groups_occ_above_max_2_causes", spec["causes_where_special_group_would_top_civilian"]["occupation"] == 2, 2, spec["causes_where_special_group_would_top_civilian"])
    check("special_groups_ind_above_max_2_causes", spec["causes_where_special_group_would_top_civilian"]["industry"] == 2, 2, spec["causes_where_special_group_would_top_civilian"])
    check("special_groups_details_4", len(spec["military_or_housewife_above_civilian_max"]) == 4, 4, spec["military_or_housewife_above_civilian_max"])

    # R3 leaf-only causes
    robustness["R3_leaf_only"] = {}
    for layer in ["occupation", "industry"]:
        pr = [p for p in pairs if p["layer"] == layer and p["is_leaf_cause"]]
        cl = [c for c in cause_panel if c["layer"] == layer and c["is_leaf_cause"]]
        n = len(pr)
        d = sum(1 for p in pr if p["discordant"])
        dirs = {k: sum(1 for p in pr if p["direction"] == k) for k in
                ["both_high", "pmr_only_high", "rate_only_high", "neither"]}
        rhos = [c["spearman_rho"] for c in cl]
        robustness["R3_leaf_only"][layer] = {
            "n_causes": len(cl), "n_pairs": n,
            "n_pmr_high": sum(1 for p in pr if p["pmr_high"]),
            "n_rate_high": sum(1 for p in pr if p["rate_high"]),
            "n_discordant": d, "discordant_pct": pct(d, n), "discordant_wilson": wilson(d, n),
            "direction": dirs,
            "rho_median": r3(np.median(rhos)), "rho_q1": r3(np.percentile(rhos, 25)),
            "rho_q3": r3(np.percentile(rhos, 75)), "rho_mean": r3(np.mean(rhos)),
            "rho_min": r3(np.min(rhos)), "rho_max": r3(np.max(rhos)),
            "rho_negative": sum(1 for x in rhos if x < 0),
            "rho_ge_0_7": sum(1 for x in rhos if x >= 0.7),
        }
    L = robustness["R3_leaf_only"]
    check("R3_occ_leaf_34_736_196_26_63", L["occupation"]["n_causes"] == 34 and L["occupation"]["n_pairs"] == 736 and L["occupation"]["n_discordant"] == 196 and abs(L["occupation"]["discordant_pct"] - 26.63) < 0.01, None, L["occupation"])
    check("R3_ind_leaf_34_568_151_26_58", L["industry"]["n_causes"] == 34 and L["industry"]["n_pairs"] == 568 and L["industry"]["n_discordant"] == 151 and abs(L["industry"]["discordant_pct"] - 26.58) < 0.01, None, L["industry"])
    check("R3_occ_leaf_rho_median_0_254", abs(L["occupation"]["rho_median"] - 0.2535) < 0.002, 0.2535, L["occupation"]["rho_median"])
    check("R3_ind_leaf_rho_median_0_205", abs(L["industry"]["rho_median"] - 0.205) < 0.002, 0.205, L["industry"]["rho_median"])
    check("R3_occ_leaf_dir", L["occupation"]["direction"] == {"both_high": 68, "pmr_only_high": 130, "rate_only_high": 66, "neither": 472}, None, L["occupation"]["direction"])
    check("R3_ind_leaf_dir", L["industry"]["direction"] == {"both_high": 60, "pmr_only_high": 85, "rate_only_high": 66, "neither": 357}, None, L["industry"]["direction"])

    # R4 high-information groups
    robustness["R4_high_info"] = {}
    for layer in ["occupation", "industry"]:
        pr = [p for p in pairs if p["layer"] == layer]
        out = {}
        for key in ["high_info_rate_lt50", "high_info_pmr_lt50", "high_info_both_lt50"]:
            sub = [p for p in pr if p[key]]
            comp = [p for p in pr if not p[key]]
            d = sum(1 for p in sub if p["discordant"])
            dc = sum(1 for p in comp if p["discordant"])
            # cause-level rho within the subset, causes with >=8 subset pairs
            from collections import defaultdict
            g = defaultdict(list)
            for p in sub:
                g[p["cause_code"]].append(p)
            rhos = []
            for code, rows in g.items():
                if len(rows) >= 8:
                    rhos.append(r3(spearmanr([r["pmr"] for r in rows], [r["rate"] for r in rows])[0]))
            out[key] = {
                "n_pairs": len(sub), "n_pmr_high": sum(1 for p in sub if p["pmr_high"]),
                "n_rate_high": sum(1 for p in sub if p["rate_high"]),
                "n_discordant": d, "discordant_pct": pct(d, len(sub)) if sub else None,
                "discordant_wilson": wilson(d, len(sub)) if sub else None,
                "complement_pairs": len(comp), "complement_discordant": dc,
                "complement_discordant_pct": pct(dc, len(comp)) if comp else None,
                "cause_subset_n_ge8": len(rhos), "cause_subset_rho_median": r3(np.median(rhos)) if rhos else None,
                "cause_subset_rho_min": min(rhos) if rhos else None,
            }
        cond_sub = [p for p in pr if p["condition_deaths_ge50"] is True]
        cond_by_cause = {}
        for p in cond_sub:
            cond_by_cause.setdefault(p["cause_code"], {"n": 0, "discordant": 0})
            cond_by_cause[p["cause_code"]]["n"] += 1
            cond_by_cause[p["cause_code"]]["discordant"] += int(p["discordant"])
        out["condition_deaths_ge50"] = {
            "n_pairs": len(cond_sub),
            "n_discordant": sum(1 for p in cond_sub if p["discordant"]),
            "discordant_pct": pct(sum(1 for p in cond_sub if p["discordant"]), len(cond_sub)) if cond_sub else None,
            "by_cause": cond_by_cause,
            "causes_with_condition_deaths": sorted(set(p["cause_code"] for p in pr if p["condition_deaths"] is not None)),
        }
        robustness["R4_high_info"][layer] = out
    H = robustness["R4_high_info"]
    check("R4_occ_rate_lt50_203_51_25_12", H["occupation"]["high_info_rate_lt50"]["n_pairs"] == 203 and H["occupation"]["high_info_rate_lt50"]["n_discordant"] == 51 and abs(H["occupation"]["high_info_rate_lt50"]["discordant_pct"] - 25.12) < 0.01, None, H["occupation"]["high_info_rate_lt50"])
    check("R4_ind_rate_lt50_231_64_27_71", H["industry"]["high_info_rate_lt50"]["n_pairs"] == 231 and H["industry"]["high_info_rate_lt50"]["n_discordant"] == 64 and abs(H["industry"]["high_info_rate_lt50"]["discordant_pct"] - 27.71) < 0.01, None, H["industry"]["high_info_rate_lt50"])
    check("R4_occ_pmr_lt50_756_215_28_44", H["occupation"]["high_info_pmr_lt50"]["n_pairs"] == 756 and H["occupation"]["high_info_pmr_lt50"]["n_discordant"] == 215 and abs(H["occupation"]["high_info_pmr_lt50"]["discordant_pct"] - 28.44) < 0.01, None, H["occupation"]["high_info_pmr_lt50"])
    check("R4_ind_pmr_lt50_584_169_28_94", H["industry"]["high_info_pmr_lt50"]["n_pairs"] == 584 and H["industry"]["high_info_pmr_lt50"]["n_discordant"] == 169 and abs(H["industry"]["high_info_pmr_lt50"]["discordant_pct"] - 28.94) < 0.01, None, H["industry"]["high_info_pmr_lt50"])
    check("R4_occ_cond50_66_33_50", H["occupation"]["condition_deaths_ge50"]["n_pairs"] == 66 and H["occupation"]["condition_deaths_ge50"]["n_discordant"] == 33 and abs(H["occupation"]["condition_deaths_ge50"]["discordant_pct"] - 50.0) < 0.01, None, H["occupation"]["condition_deaths_ge50"])
    check("R4_occ_cond50_by_cause", H["occupation"]["condition_deaths_ge50"]["by_cause"] == {"020": {"n": 22, "discordant": 8}, "021": {"n": 22, "discordant": 14}, "040": {"n": 22, "discordant": 11}}, None, H["occupation"]["condition_deaths_ge50"]["by_cause"])
    check("R4_ind_cond50_18_5_27_78", H["industry"]["condition_deaths_ge50"]["n_pairs"] == 18 and H["industry"]["condition_deaths_ge50"]["n_discordant"] == 5 and abs(H["industry"]["condition_deaths_ge50"]["discordant_pct"] - 27.78) < 0.01, None, H["industry"]["condition_deaths_ge50"])
    check("R4_causes_with_condition_deaths_occ", H["occupation"]["condition_deaths_ge50"]["causes_with_condition_deaths"] == ["020", "021", "040"], None, H["occupation"]["condition_deaths_ge50"]["causes_with_condition_deaths"])
    check("R4_causes_with_condition_deaths_ind", H["industry"]["condition_deaths_ge50"]["causes_with_condition_deaths"] == ["020"], None, H["industry"]["condition_deaths_ge50"]["causes_with_condition_deaths"])
    check("R4_occ_highinfo_rho_median_0_576", abs(H["occupation"]["high_info_rate_lt50"]["cause_subset_rho_median"] - 0.576) < 0.003, 0.576, H["occupation"]["high_info_rate_lt50"]["cause_subset_rho_median"])
    check("R4_ind_highinfo_rho_median_0_238", abs(H["industry"]["high_info_rate_lt50"]["cause_subset_rho_median"] - 0.2375) < 0.003, 0.2375, H["industry"]["high_info_rate_lt50"]["cause_subset_rho_median"])

    # R5 industry all-cause crude reference (primary uses 19-group pop sum & civilian deaths;
    # alternative uses only the 18 label-matched groups)
    ind_den = [d for d in denom if d["layer"] == "industry"]
    matched18 = [d for d in ind_den if d["has_rate_counterpart"]]
    pop18 = sum(d["population"] for d in matched18)
    tot18 = sum(d["total_deaths_2023"] for d in matched18)
    crude18 = tot18 / pop18 * 100000.0
    x = []; y = []
    for d in matched18:
        crude = d["total_deaths_2023"] / d["population"] * 100000.0
        x.append(math.log(d["implied_factor"])); y.append(math.log(crude18 / crude))
    rho18, p18 = spearmanr(x, y)
    robustness["R5_industry_crude_reference"] = {
        "primary_19group_pop_sum": 166316253,
        "primary_civilian_total_deaths": 2086390,
        "primary_reference_crude_per_100k": r3((2116628 - 30238) / 166316253 * 100000.0),
        "matched18_pop_sum": pop18, "matched18_total_deaths": tot18,
        "matched18_reference_crude_per_100k": r3(crude18),
        "matched18_mech": {
            "n_groups": len(matched18), "spearman": r3(rho18), "p_value": round(float(p18), 6),
            "median_abs_log_difference": r3(np.median(np.abs(np.array(x) - np.array(y)))),
            "sign_agreement_pct": r2(100.0 * sum(1 for a, b in zip(x, y) if (a > 0) == (b > 0)) / len(matched18)),
        },
    }
    check("R5_matched18_pop_158781762", pop18 == 158781762, 158781762, pop18)
    check("R5_matched18_tot_2016170", tot18 == 2016170, 2016170, tot18)
    check("R5_matched18_crude_1269_8", abs(crude18 - 1269.774295614631) < 0.01, 1269.77, r3(crude18))
    check("R5_matched18_mech_rho0_775", abs(rho18 - 0.775) < 0.002, 0.775, r3(rho18))

    # R6 cross-year context (selected causes, rates only single years; pooled only PMR)
    robustness["R6_cross_year_context"] = {}
    for code in SELECTED_CAUSES:
        sub = [r for r in year_rows if r["cause_code"] == code]
        by_period = {r["period"]: r for r in sub}
        yr = {}
        for y in ["2020", "2021", "2022", "2023"]:
            r = by_period[y]
            yr[y] = {
                "O_all_rate": fl(r["O_all_rate"]), "O_all_rate_lo": fl(r["O_all_rate_lo"]),
                "O_all_rate_hi": fl(r["O_all_rate_hi"]), "I_all_rate": fl(r["I_all_rate"]),
                "O_pmr_groups": int(r["O_pmr_groups"]), "O_rate_groups": int(r["O_rate_groups"]),
                "I_pmr_groups": int(r["I_pmr_groups"]), "I_rate_groups": int(r["I_rate_groups"]),
            }
        pooled = by_period["2020-2022 pooled"]
        r20, r23 = yr["2020"]["O_all_rate"], yr["2023"]["O_all_rate"]
        robustness["R6_cross_year_context"][code] = {
            "cause_label": sub[0]["cause_label"], "years": yr,
            "pooled": {"O_pmr_groups": int(pooled["O_pmr_groups"]), "O_rate_groups": int(pooled["O_rate_groups"]),
                       "I_pmr_groups": int(pooled["I_pmr_groups"]), "I_rate_groups": int(pooled["I_rate_groups"])},
            "change_2020_to_2023_pct": round((r23 / r20 - 1) * 100, 2) if (r20 and r23) else None,
        }
    R6 = robustness["R6_cross_year_context"]
    check("R6_007_rates", [R6["007"]["years"][y]["O_all_rate"] for y in ["2020", "2021", "2022", "2023"]] == [553.1, 569.2, 316.5, 86.7], None, [R6["007"]["years"][y]["O_all_rate"] for y in ["2020", "2021", "2022", "2023"]])
    check("R6_045_rates", [R6["045"]["years"][y]["O_all_rate"] for y in ["2020", "2021", "2022", "2023"]] == [42.3, 48.3, 48.4, 46.1])
    check("R6_020_rates", [R6["020"]["years"][y]["O_all_rate"] for y in ["2020", "2021", "2022", "2023"]] == [33.4, 34.4, 38.0, 35.5])
    check("R6_002_rates", [R6["002"]["years"][y]["O_all_rate"] for y in ["2020", "2021", "2022", "2023"]] == [11.5, 11.5, 11.3, 9.9])
    check("R6_033_rates", [R6["033"]["years"][y]["O_all_rate"] for y in ["2020", "2021", "2022", "2023"]] == [29.6, 32.5, 34.3, 31.8])
    check("R6_039_rates", [R6["039"]["years"][y]["O_all_rate"] for y in ["2020", "2021", "2022", "2023"]] == [147.6, 161.3, 176.3, 162.3])
    check("R6_pooled_rate_all_zero", all(R6[c]["pooled"]["O_rate_groups"] == 0 and R6[c]["pooled"]["I_rate_groups"] == 0 for c in SELECTED_CAUSES))
    check("R6_pooled_pmr_24_except_045", all(R6[c]["pooled"]["O_pmr_groups"] == (0 if c == "045" else 24) and R6[c]["pooled"]["I_pmr_groups"] == (0 if c == "045" else 21) for c in SELECTED_CAUSES), None, {c: R6[c]["pooled"] for c in SELECTED_CAUSES})
    check("R6_2022_rate_groups_suppressed", R6["007"]["years"]["2022"]["O_rate_groups"] == 21 and R6["002"]["years"]["2022"]["O_rate_groups"] == 22 and R6["039"]["years"]["2022"]["O_rate_groups"] == 22 and R6["020"]["years"]["2022"]["O_rate_groups"] == 23, None, {c: R6[c]["years"]["2022"]["O_rate_groups"] for c in SELECTED_CAUSES})

    # R7 aggregate rate equivalence All Occupations vs All Industries
    ao = [float(r["all_occupations_rate"]) for r in agg_rows]
    ai = [float(r["all_industries_rate"]) for r in agg_rows]
    ad = [float(r["abs_diff"]) for r in agg_rows]
    non_overlap = [{"cause_code": r["cause_code"], "cause_label": r["cause_label"],
                    "all_occupations_rate": float(r["all_occupations_rate"]),
                    "all_industries_rate": float(r["all_industries_rate"]),
                    "abs_diff": float(r["abs_diff"])} for r in agg_rows if r["ci_overlap"] != "True"]
    robustness["R7_aggregate_rate_equivalence"] = {
        "n_causes": len(agg_rows),
        "median_abs_diff": r2(np.median(ad)), "mean_abs_diff": r2(np.mean(ad)), "max_abs_diff": r2(np.max(ad)),
        "max_diff_cause": max(agg_rows, key=lambda r: float(r["abs_diff"]))["cause_code"],
        "ci_overlap_count": sum(1 for r in agg_rows if r["ci_overlap"] == "True"),
        "non_overlapping": non_overlap,
        "pearson_r": round(float(np.corrcoef(ao, ai)[0, 1]), 4),
        "spearman_rho": r3(spearmanr(ao, ai)[0]),
    }
    R7 = robustness["R7_aggregate_rate_equivalence"]
    check("R7_38_causes_median0_3_max6_1", R7["n_causes"] == 38 and R7["median_abs_diff"] == 0.3 and R7["max_abs_diff"] == 6.1 and R7["max_diff_cause"] == "009", None, R7)
    check("R7_mean_0_97", R7["mean_abs_diff"] == 0.97, 0.97, R7["mean_abs_diff"])
    check("R7_ci_overlap_36", R7["ci_overlap_count"] == 36, 36, R7["ci_overlap_count"])
    check("R7_non_overlap_002_045", [x["cause_code"] for x in non_overlap] == ["002", "045"], ["002", "045"], non_overlap)
    check("R7_pearson_1_0", R7["pearson_r"] >= 0.999, None, R7["pearson_r"])
    check("R7_spearman_1_0", R7["spearman_rho"] == 1.0, 1.0, R7["spearman_rho"])

    # =====================================================================
    # 7. external validation
    # =====================================================================
    ext = {}

    # 7a page quotes and definitions
    html_page = open(os.path.join(CACHE, "noms_page.html"), encoding="utf-8", errors="ignore").read()
    text = re.sub(r"<script.*?</script>", " ", html_page, flags=re.S)
    text = re.sub(r"<style.*?</style>", " ", text, flags=re.S)
    text = re.sub(r"<[^>]+>", " ", text)
    text = re.sub(r"\s+", " ", text)
    quotes = {
        "pmr_definition": "PMRs are proportion of deaths due to a specific cause for workers in one industry/occupation group divided by the proportion of deaths due to that cause in all workers multiplied by 100",
        "rate_definition": "Rates are the number of deaths in an industry/occupation group divided by the population of people working in that industry/occupation multiplied by 100,000",
        "cps_denominator": "The denominator data used to calculate the rates are from the Current Population Survey",
        "coverage_statement": "Data include all decedents 18-90 years of age for 2020 (46 states and NYC), 2021 (49 states and NYC), and 2022 and after (50 states and the District of Columbia), who had usual industry and/or occupation information available on their death certificate",
        "suppression_statement": "fewer than 10 deaths in an industry/ occupation group who died of specific outcome, or the relative width of the confidence interval is greater than 160, are not displayed",
    }
    qcheck = {k: (q.lower() in text.lower()) for k, q in quotes.items()}
    qcheck["age_groups_18_24_to_75_90"] = all(x in text for x in ["18-24", "25-34", "35-44", "45-54", "55-64", "65-74", "75-90"])
    ext["page_quotes"] = {"quotes": quotes, "present": qcheck}
    for k, v in qcheck.items():
        check("ext_page_quote_" + k, v is True, True, v)

    # 7b count table closure (numbers parsed from HTML tables)
    o_pmr_t = parse_tbl(os.path.join(CACHE, "noms_pmr_020_2023.html"))
    o_rate_t = parse_tbl(os.path.join(CACHE, "noms_rate_020_2023.html"))
    i_pmr_t = parse_tbl(os.path.join(CACHE, "noms_I_pmr_020_2023.html"))
    i_rate_t = parse_tbl(os.path.join(CACHE, "noms_I_rate_020_2023.html"))
    i_pmr_d = {r[0]: r for r in i_pmr_t}
    closure = {
        "occ_pmr_total_deaths": sum(num(r[1]) for r in o_pmr_t),
        "ind_pmr_total_deaths": sum(num(r[1]) for r in i_pmr_t),
        "occ_minus_ind_pmr_total": sum(num(r[1]) for r in o_pmr_t) - sum(num(r[1]) for r in i_pmr_t),
        "occ_rate_all_pop": num(o_rate_t[0][1]),
        "occ_rate_group_pop_sum": sum(num(r[1]) for r in o_rate_t[1:]),
        "ind_rate_all_pop": num(i_rate_t[0][1]),
        "ind_rate_group_pop_sum": sum(num(r[1]) for r in i_rate_t[1:]),
        "ind_rate_pop_gap": num(i_rate_t[0][1]) - sum(num(r[1]) for r in i_rate_t[1:]),
        "occ_rate_all_suicide_deaths": num(o_rate_t[0][2]),
        "occ_rate_group_suicide_deaths": sum(num(r[2]) for r in o_rate_t[1:]),
        "ind_rate_all_suicide_deaths": num(i_rate_t[0][2]),
        "ind_rate_group_suicide_deaths": sum(num(r[2]) for r in i_rate_t[1:]),
        "ind_pmr_suicide_deaths_with_military": sum(num(r[2]) for r in i_pmr_t),
        "ind_military_suicide_deaths": num(i_pmr_d[MILITARY][2]),
        "ind_pmr_minus_rate_suicide_gap": sum(num(r[2]) for r in i_pmr_t) - num(i_rate_t[0][2]),
        "occ_all_occupations_suicide_rate": fnum(o_rate_t[0][3]),
        "ind_all_industries_suicide_rate": fnum(i_rate_t[0][3]),
        "ind_pmr_military_total_deaths": num(i_pmr_d[MILITARY][1]),
        "industry_housewife_absent": HOUSEWIFE not in i_pmr_d,
        "occ_pmr_rows": len(o_pmr_t), "occ_rate_rows": len(o_rate_t),
        "ind_pmr_rows": len(i_pmr_t), "ind_rate_rows": len(i_rate_t),
    }
    ext["count_table_closure"] = closure
    check("closure_occ_pmr_total_2368072", closure["occ_pmr_total_deaths"] == 2368072, 2368072, closure["occ_pmr_total_deaths"])
    check("closure_ind_pmr_total_2116628", closure["ind_pmr_total_deaths"] == 2116628, 2116628, closure["ind_pmr_total_deaths"])
    check("closure_diff_251444", closure["occ_minus_ind_pmr_total"] == 251444, 251444, closure["occ_minus_ind_pmr_total"])
    check("closure_occ_pop_166316260", closure["occ_rate_all_pop"] == 166316260 and closure["occ_rate_group_pop_sum"] == 166316260, 166316260, closure["occ_rate_all_pop"])
    check("closure_ind_pop_anomaly_91383454", closure["ind_rate_all_pop"] == 257699707 and closure["ind_rate_group_pop_sum"] == 166316253 and closure["ind_rate_pop_gap"] == 91383454, 91383454, closure["ind_rate_pop_gap"])
    check("closure_occ_suicide_deaths_38689", closure["occ_rate_all_suicide_deaths"] == 38689 and closure["occ_rate_group_suicide_deaths"] == 38689, 38689, closure["occ_rate_all_suicide_deaths"])
    check("closure_ind_suicide_38356_military979", closure["ind_rate_all_suicide_deaths"] == 38356 and closure["ind_rate_group_suicide_deaths"] == 38356 and closure["ind_military_suicide_deaths"] == 979 and closure["ind_pmr_minus_rate_suicide_gap"] == 979, 979, closure["ind_military_suicide_deaths"])
    check("closure_ind_military_total_30238", closure["ind_pmr_military_total_deaths"] == 30238, 30238, closure["ind_pmr_military_total_deaths"])
    check("closure_rows_24_23_21_20", (closure["occ_pmr_rows"], closure["occ_rate_rows"], closure["ind_pmr_rows"], closure["ind_rate_rows"]) == (24, 23, 21, 20), (24, 23, 21, 20), closure)
    check("closure_ind_housewife_absent", closure["industry_housewife_absent"] is True)

    # 7c stage 1 cross-check
    s1 = json.load(open(os.path.join(STAGE1, "stage1_noms_analysis.json"), encoding="utf-8"))
    s1c = json.load(open(os.path.join(STAGE1, "stage1_noms_check.json"), encoding="utf-8"))
    cross = {
        "stage1_check_status": s1c["status"],
        "stage1_check_assertions": s1c["assertions_total"],
        "stage1_check_failed": s1c["assertions_failed"],
        "occ": {k: s1["divergence_2023"]["occupation"][k] for k in
                ["n_causes", "n_pairs", "n_pmr_high", "n_rate_high", "n_discordant", "discordant_pct", "spearman_median"]},
        "ind": {k: s1["divergence_2023"]["industry"][k] for k in
                ["n_causes", "n_pairs", "n_pmr_high", "n_rate_high", "n_discordant", "discordant_pct", "spearman_median"]},
    }
    ext["stage1_crosscheck"] = cross
    check("stage1_check_status_PASS", cross["stage1_check_status"] == "PASS" and cross["stage1_check_failed"] == 0, "PASS", cross["stage1_check_status"])
    check("stage1_check_74_assertions", cross["stage1_check_assertions"] == 74, 74, cross["stage1_check_assertions"])
    check("stage1_occ_values_match", cross["occ"]["n_pairs"] == 802 and cross["occ"]["n_discordant"] == 221 and abs(cross["occ"]["discordant_pct"] - 27.56) < 0.01 and cross["occ"]["n_pmr_high"] == 224 and cross["occ"]["n_rate_high"] == 143 and cross["occ"]["spearman_median"] == 0.255, None, cross["occ"])
    check("stage1_ind_values_match", cross["ind"]["n_pairs"] == 619 and cross["ind"]["n_discordant"] == 171 and abs(cross["ind"]["discordant_pct"] - 27.63) < 0.01 and cross["ind"]["n_pmr_high"] == 165 and cross["ind"]["n_rate_high"] == 138 and cross["ind"]["spearman_median"] == 0.193, None, cross["ind"])
    check("stage2_matches_stage1_occ", oc["n_pairs"] == cross["occ"]["n_pairs"] and oc["n_discordant"] == cross["occ"]["n_discordant"] and oc["n_pmr_high"] == cross["occ"]["n_pmr_high"] and oc["n_rate_high"] == cross["occ"]["n_rate_high"])
    check("stage2_matches_stage1_ind", ind["n_pairs"] == cross["ind"]["n_pairs"] and ind["n_discordant"] == cross["ind"]["n_discordant"] and ind["n_pmr_high"] == cross["ind"]["n_pmr_high"] and ind["n_rate_high"] == cross["ind"]["n_rate_high"])

    # 7d refetch spot-check summary written by refetch_spotcheck.py
    refetch_path = os.path.join(STAGE2, "refetch_spotcheck.json")
    if os.path.exists(refetch_path):
        rf = json.load(open(refetch_path, encoding="utf-8"))
        ext["refetch_spotcheck"] = {
            "queries_total": rf["queries_total"], "queries_fetch_ok": rf["queries_fetch_ok"],
            "queries_series_equal": rf["queries_series_equal"], "all_equal": rf["all_equal"],
            "files": [r["file"] for r in rf["results"]],
        }
        check("refetch_6_of_6_equal", rf["queries_total"] == 6 and rf["queries_fetch_ok"] == 6 and rf["queries_series_equal"] == 6 and rf["all_equal"] is True, None, ext["refetch_spotcheck"])
    else:
        ext["refetch_spotcheck"] = None
        check("refetch_file_present", False, True, False)

    # 7e documented background anchors (not recomputed; recorded from stage 1 briefing)
    ext["background_anchors"] = {
        "tanksley_2025": {
            "citation": "Tanksley, Barnes, Blair, Martaindale 2025, Lancet Regional Health Americas, doi:10.1016/j.lana.2025.101270, PMC12549791",
            "facts": ["NOMS 2020-2023 microdata, ACS denominators, 16-64 year old law enforcement officers",
                      "reported 82,821 decedents missing occupation information and 3,159 missing race/ethnicity (3.28% of full NOMS)",
                      "only rates reported (crude and age-standardized using 2000 US standard population); no PMR comparison"],
            "role": "external work anchor for rate-only contemporary NOMS analysis; direct numeric alignment not attempted because age range and occupational grouping differ",
        },
        "billock_2023": {
            "citation": "Billock et al. 2023, NCHS Data Brief / NVSR on drug overdose deaths by usual occupation and industry, 2020",
            "facts": ["abstract states the report includes PMR by occupation and industry for 2020 drug overdose deaths"],
            "role": "supports treating the empty 045 PMR chart as a platform availability gap rather than a methodological inapplicability",
        },
        "noms_topic_page": s1c.get("noms_topic_page", {}),
    }
    check("background_anchor_tanksley_fact", "82,821" in ext["background_anchors"]["tanksley_2025"]["facts"][1])
    check("background_anchor_billock_fact", "PMR" in ext["background_anchors"]["billock_2023"]["facts"][0])

    # =====================================================================
    # write results_stage2.json
    # =====================================================================
    failed = [a for a in assertions if not a["pass"]]
    out = {
        "task": "B-21",
        "stage": 2,
        "candidate": "美国 NOMS 2020-2023 职业死亡 PMR 与年龄调整死亡率分歧测量审计",
        "access_date": "2026-12-27",
        "bootstrap": {"seed": BOOT_SEED, "resamples": N_BOOT, "unit": "cause-level Spearman rho"},
        "definitions": {
            "paired_groups": "labels present in both the PMR and age-adjusted rate table for a cause, excluding All Occupations/All Industries/Military/Housewife; causes with >=8 matched groups are analysable",
            "A_primary": "PMR lower 95% CI > 100; rate lower 95% CI > All Occupations (All Industries) published point estimate; discordant when the two booleans differ",
            "B_strictCI": "PMR lower 95% CI > 100; rate lower 95% CI > All aggregate upper 95% CI",
            "C_point": "PMR point estimate > 100; rate point estimate > All aggregate point estimate",
            "D_pmrCI_ratePoint": "PMR lower 95% CI > 100; rate point estimate > All aggregate point estimate",
            "E_pmrPoint_rateCI": "PMR point estimate > 100; rate lower 95% CI > All aggregate point estimate",
            "F_alt_reference": "industry layer only: rate lower 95% CI compared with All Occupations point estimate",
        },
        "inputs": {
            "n_cache_files": meta["inputs"]["n_files"],
            "n_json": meta["inputs"]["n_json"], "n_html": meta["inputs"]["n_html"],
            "panels": {k: {"rows": v["rows"], "bytes": v["bytes"], "sha256": v["sha256"]} for k, v in meta["panels"].items()},
        },
        "main_results": main_results,
        "sensitivity": sensitivity,
        "examples": examples,
        "drug_overdose_045_gap": OD,
        "mechanism": mech,
        "robustness": robustness,
        "external_validation": ext,
        "assertions": assertions,
        "assertions_total": len(assertions),
        "assertions_failed": len(failed),
        "status": "PASS" if not failed else "FAIL",
    }
    out_path = os.path.join(STAGE2, "results_stage2.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
    print("wrote", out_path)
    print("assertions:", len(assertions), "failed:", len(failed))
    if failed:
        for a in failed:
            print("FAILED:", a)
        raise SystemExit(1)


if __name__ == "__main__":
    main()
