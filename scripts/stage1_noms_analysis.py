# -*- coding: utf-8 -*-
"""B-20 stage 1 analysis: NOMS 2023 PMR vs age-adjusted rate divergence audit.

Reads cached NOMS JSON + HTML count tables and writes:
  阶段1-B-职业死亡测量审计/stage1_noms_analysis.json
  阶段1-B-职业死亡测量审计/noms_2023_cause_divergence.csv
  阶段1-B-职业死亡测量审计/noms_2023_discordant_pairs.csv
  阶段1-B-职业死亡测量审计/noms_2023_denominators.csv
  阶段1-B-职业死亡测量审计/noms_2020_2023_selected_causes.csv
"""
import os, json, re, csv, math
from collections import Counter

import numpy as np
from scipy.stats import spearmanr, kendalltau

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, "_cache")
STAGE1 = os.path.abspath(os.path.join(HERE, "..", "..", "阶段1-B-职业死亡测量审计"))
os.makedirs(STAGE1, exist_ok=True)

SKIP = {"NIOSH NCHS Military", "NIOSH NCHS Other--Housewife", "All Occupations", "All Industries"}
ALL = {"O": "All Occupations", "I": "All Industries"}
CAUSES = json.load(open(os.path.join(CACHE, "noms_causes.json"), encoding="utf-8"))
CAUSE_LABEL = {c["code"]: c["label"] for c in CAUSES}


def series(path):
    j = json.load(open(path, encoding="utf-8"))
    out = {}
    for s in j.get("Series", []):
        if s.get("Value") is None:
            continue
        out[s["Label"]] = {
            "id": s.get("Id"),
            "v": float(s["Value"]),
            "lo": None if s.get("LowerLimit") is None else float(s["LowerLimit"]),
            "hi": None if s.get("UpperLimit") is None else float(s["UpperLimit"]),
        }
    return out


def parse_tbl(path):
    html = open(path, encoding="utf-8", errors="ignore").read()
    m = re.search(r"<tbody>(.*?)</tbody>", html, re.S)
    rows = []
    for tr in re.findall(r"<tr>(.*?)</tr>", m.group(1), re.S):
        vals = [re.sub(r"<[^>]+>", "", x).strip() for x in re.findall(r"<td[^>]*>(.*?)</td>", tr, re.S)]
        if len(vals) >= 6:
            rows.append(vals)
    return rows


def num(s):
    return int(s.replace(",", "").strip())


def r3(x):
    return None if x is None or (isinstance(x, float) and math.isnan(x)) else round(float(x), 3)


def r2(x):
    return None if x is None or (isinstance(x, float) and math.isnan(x)) else round(float(x), 2)


def fnum(s):
    return float(str(s).replace(",", "").strip())


def main():
    out = {
        "task": "B-20",
        "stage": 1,
        "candidate": "美国 NOMS 2020-2023 职业死亡 PMR 与年龄调整死亡率分歧测量审计",
        "access_date": "2026-12-27",
        "definitions": {
            "paired_groups": "labels present in both the PMR and the age-adjusted rate table for a given cause, excluding All Occupations/All Industries/Military/Housewife; causes with >=8 matched groups are analysable",
            "pmr_high_A": "age-adjusted PMR lower 95% CI > 100",
            "rate_high_A": "age-adjusted rate lower 95% CI > All Occupations (or All Industries) published age-adjusted rate point estimate",
            "discordant_A": "pmr_high_A != rate_high_A",
            "definitions_sensitivity": {
                "A_radar": "PMR LCL>100 vs rate LCL>All point estimate (prespecified primary, matches round-020 radar)",
                "B_strictCI": "PMR LCL>100 vs rate LCL>All rate 95% UCL",
                "C_point": "PMR point>100 vs rate point>All point",
                "D_pmrCI_ratePt": "PMR LCL>100 vs rate point>All point",
                "E_pmrPt_rateCI": "PMR point>100 vs rate LCL>All point",
            },
        },
        "data_integrity_summary": {
            "cause_count": len(CAUSES),
            "analysable_causes": 0,
            "excluded_causes": {},
            "industry_label_audit": {
                "pmr_21_labels": "20 civilian industry groups + NIOSH NCHS Military",
                "rate_20_labels": "All Industries + 19 industry groups; Management of Companies and Enterprises and Administrative, Support, Waste Management, and Remediation Services are collapsed into 'Management, Administrative, and Waste Services' in the rate table",
                "matched_civilian_labels": 18,
                "implication": "2 of 20 civilian industry PMR groups and 1 collapsed rate group are not label-comparable and were excluded from paired comparisons; industry paired groups max 18, occupation paired groups max 22",
            },
            "total_deaths_occupation_pmr": 2368072,
            "total_deaths_industry_pmr": 2116628,
            "occupation_minus_industry_total": 251444,
            "occupation_all_population": 166316260,
            "industry_all_reported_population": 257699707,
            "industry_group_population_sum": 166316253,
            "industry_population_anomaly": 91383454,
        },
        "divergence_2023": {},
        "examples_2023": {},
        "mechanism_check_2023": {},
        "cross_year_selected": {},
        "files": {},
    }

    layer_cfg = [("O", "occupation", "All Occupations"), ("I", "industry", "All Industries")]
    cause_metric_rows = []
    pair_rows = []

    for T, tag, all_lab in layer_cfg:
        cause_rows = []
        pairs = []
        defs = {k: {"pairs": 0, "disc": 0, "pmr_high": 0, "rate_high": 0} for k in
                ["A_radar", "B_strictCI", "C_point", "D_pmrCI_ratePt", "E_pmrPt_rateCI"]}
        alt_ref = {"pairs": 0, "disc": 0, "rate_high": 0}
        direction = Counter()
        excluded = []
        for c in CAUSES:
            code = c["code"]
            P = series(os.path.join(CACHE, "noms_%s_pmr_%s_2023.json" % (T, code)))
            R = series(os.path.join(CACHE, "noms_%s_rate_%s_2023.json" % (T, code)))
            RO = series(os.path.join(CACHE, "noms_O_rate_%s_2023.json" % code))
            allr = R.get(all_lab)
            allro = RO.get("All Occupations")
            ks = [k for k in P if k in R and k not in SKIP]
            if len(ks) < 8:
                excluded.append({"code": code, "label": c["label"], "n_matched": len(ks),
                                 "pmr_groups": len(P), "rate_groups": len(R)})
                continue
            pv = [P[k]["v"] for k in ks]
            rv = [R[k]["v"] for k in ks]
            rho, p_rho = spearmanr(pv, rv)
            tau, p_tau = kendalltau(pv, rv)
            pr = {k: i + 1 for i, k in enumerate(sorted(ks, key=lambda k: (-P[k]["v"], k)))}
            rr = {k: i + 1 for i, k in enumerate(sorted(ks, key=lambda k: (-R[k]["v"], k)))}
            top5_p = set(sorted(ks, key=lambda k: (-P[k]["v"], k))[:5])
            top5_r = set(sorted(ks, key=lambda k: (-R[k]["v"], k))[:5])
            top10_p = set(sorted(ks, key=lambda k: (-P[k]["v"], k))[:10])
            top10_r = set(sorted(ks, key=lambda k: (-R[k]["v"], k))[:10])
            cause_pmrh = cause_rateh = cause_disc = 0
            for k in ks:
                p = P[k]
                q = R[k]
                ph_a = p["lo"] is not None and p["lo"] > 100
                rh_a = allr is not None and q["lo"] is not None and q["lo"] > allr["v"]
                rh_b = allr is not None and q["lo"] is not None and allr["hi"] is not None and q["lo"] > allr["hi"]
                ph_c = p["v"] > 100
                rh_c = allr is not None and q["v"] > allr["v"]
                ph_d = ph_a
                rh_d = allr is not None and q["v"] > allr["v"]
                ph_e = ph_c
                rh_e = rh_a
                rh_alt = allro is not None and q["lo"] is not None and q["lo"] > allro["v"]
                flags = {
                    "A_radar": (ph_a, rh_a), "B_strictCI": (ph_a, rh_b), "C_point": (ph_c, rh_c),
                    "D_pmrCI_ratePt": (ph_d, rh_d), "E_pmrPt_rateCI": (ph_e, rh_e),
                }
                for nm, (ph, rh) in flags.items():
                    defs[nm]["pairs"] += 1
                    if ph:
                        defs[nm]["pmr_high"] += 1
                    if rh:
                        defs[nm]["rate_high"] += 1
                    if ph != rh:
                        defs[nm]["disc"] += 1
                alt_ref["pairs"] += 1
                if rh_alt:
                    alt_ref["rate_high"] += 1
                if ph_a != rh_alt:
                    alt_ref["disc"] += 1
                if ph_a:
                    cause_pmrh += 1
                if rh_a:
                    cause_rateh += 1
                if ph_a != rh_a:
                    cause_disc += 1
                    if ph_a:
                        direction["pmr_only_high"] += 1
                    else:
                        direction["rate_only_high"] += 1
                elif ph_a and rh_a:
                    direction["both_high"] += 1
                else:
                    direction["neither"] += 1
                pairs.append({
                    "layer": tag, "cause_code": code, "cause_label": c["label"], "group": k,
                    "pmr": p["v"], "pmr_lo": p["lo"], "pmr_hi": p["hi"], "pmr_rank": pr[k],
                    "rate": q["v"], "rate_lo": q["lo"], "rate_hi": q["hi"], "rate_rank": rr[k],
                    "n_groups": len(ks), "all_rate": None if allr is None else allr["v"],
                    "pmr_high": bool(ph_a), "rate_high": bool(rh_a),
                    "discordant": bool(ph_a != rh_a),
                    "discordant_direction": ("pmr_only" if (ph_a and not rh_a) else
                                             "rate_only" if (rh_a and not ph_a) else "concordant"),
                    "pmr_high_strict": bool(ph_a), "rate_high_strict": bool(rh_b),
                    "pmr_high_point": bool(ph_c), "rate_high_point": bool(rh_c),
                    "rate_high_all_occupations_ref": bool(rh_alt),
                })
            cause_rows.append({
                "code": code, "label": c["label"], "n_groups": len(ks),
                "spearman_rho": r3(rho), "spearman_p": round(float(p_rho), 6),
                "kendall_tau": r3(tau), "kendall_p": round(float(p_tau), 6),
                "top5_overlap": len(top5_p & top5_r), "top10_overlap": len(top10_p & top10_r),
                "n_pmr_high": cause_pmrh, "n_rate_high": cause_rateh, "n_discordant": cause_disc,
                "discordant_pct": r2(100.0 * cause_disc / len(ks)),
                "max_pmr_group": max(ks, key=lambda k: P[k]["v"]),
                "max_rate_group": max(ks, key=lambda k: R[k]["v"]),
            })
            cause_metric_rows.append({"layer": tag, **cause_rows[-1]})
        rhos = [x["spearman_rho"] for x in cause_rows]
        taus = [x["kendall_tau"] for x in cause_rows]
        npairs = len(pairs)
        summary = {
            "n_causes": len(cause_rows),
            "n_pairs": npairs,
            "n_pmr_high": sum(x["n_pmr_high"] for x in cause_rows),
            "n_rate_high": sum(x["n_rate_high"] for x in cause_rows),
            "n_discordant": sum(x["n_discordant"] for x in cause_rows),
            "discordant_pct": r2(100.0 * sum(x["n_discordant"] for x in cause_rows) / npairs),
            "direction": dict(direction),
            "spearman_median": r3(np.median(rhos)), "spearman_q1": r3(np.percentile(rhos, 25)),
            "spearman_q3": r3(np.percentile(rhos, 75)), "spearman_mean": r3(np.mean(rhos)),
            "spearman_min": r3(np.min(rhos)), "spearman_max": r3(np.max(rhos)),
            "min_cause": min(cause_rows, key=lambda x: x["spearman_rho"]),
            "max_cause": max(cause_rows, key=lambda x: x["spearman_rho"]),
            "kendall_median": r3(np.median(taus)), "kendall_min": r3(np.min(taus)), "kendall_max": r3(np.max(taus)),
            "top5_overlap_mean": r2(np.mean([x["top5_overlap"] for x in cause_rows])),
            "top5_overlap_median": r3(np.median([x["top5_overlap"] for x in cause_rows])),
            "top10_overlap_mean": r2(np.mean([x["top10_overlap"] for x in cause_rows])),
            "top10_overlap_median": r3(np.median([x["top10_overlap"] for x in cause_rows])),
            "causes_rho_negative": sum(1 for x in rhos if x < 0),
            "causes_rho_lt_0_5": sum(1 for x in rhos if x < 0.5),
            "causes_rho_lt_0_7": sum(1 for x in rhos if x < 0.7),
            "causes_rho_ge_0_7": sum(1 for x in rhos if x >= 0.7),
            "definition_sensitivity": {k: {"pairs": v["pairs"], "disc": v["disc"],
                                          "disc_pct": r2(100.0 * v["disc"] / v["pairs"]),
                                          "pmr_high": v["pmr_high"], "rate_high": v["rate_high"]}
                                       for k, v in defs.items()},
            "industry_alt_reference_all_occupations": alt_ref if tag == "industry" else None,
            "excluded_causes": excluded,
            "cause_rows": sorted(cause_rows, key=lambda x: x["spearman_rho"]),
        }
        # rank-gap examples
        pairs_sorted = sorted(pairs, key=lambda x: -abs(x["pmr_rank"] - x["rate_rank"]))
        summary["top_rank_gap_pairs"] = pairs_sorted[:15]
        out["divergence_2023"][tag] = summary
        pair_rows.extend(pairs)
        out["data_integrity_summary"]["analysable_causes"] = len(cause_rows)
        out["data_integrity_summary"]["excluded_causes"][tag] = excluded

    # ---- examples ---------------------------------------------------------
    def example(T, code, groups):
        P = series(os.path.join(CACHE, "noms_%s_pmr_%s_2023.json" % (T, code)))
        R = series(os.path.join(CACHE, "noms_%s_rate_%s_2023.json" % (T, code)))
        ks = [k for k in P if k in R and k not in SKIP]
        all_lab = ALL[T]
        pr = {k: i + 1 for i, k in enumerate(sorted(ks, key=lambda k: (-P[k]["v"], k)))}
        rr = {k: i + 1 for i, k in enumerate(sorted(ks, key=lambda k: (-R[k]["v"], k)))}
        res = {}
        for g in groups:
            res[g] = {
                "pmr": P[g]["v"], "pmr_lo": P[g]["lo"], "pmr_hi": P[g]["hi"], "pmr_rank": pr[g],
                "rate": R[g]["v"], "rate_lo": R[g]["lo"], "rate_hi": R[g]["hi"], "rate_rank": rr[g],
                "rate_high": bool(R[g]["lo"] is not None and R.get(all_lab) is not None and R[g]["lo"] > R[all_lab]["v"]),
                "pmr_high": bool(P[g]["lo"] is not None and P[g]["lo"] > 100),
            }
        return {"groups": res, "n_groups": len(ks), "all_rate": R[all_lab], "n_rate_high": sum(
            1 for k in ks if R[k]["lo"] is not None and R[all_lab] is not None and R[k]["lo"] > R[all_lab]["v"]),
            "n_pmr_high": sum(1 for k in ks if P[k]["lo"] is not None and P[k]["lo"] > 100)}

    out["examples_2023"] = {
        "suicide_occupation": example("O", "020", ["Computer and Mathematical", "Architecture and Engineering",
                                                   "Construction and Extraction", "Installation, Maintenance, and Repair"]),
        "neoplasm_occupation": example("O", "021", ["Legal"]),
        "other_diseases_occupation": example("O", "040", ["Installation, Maintenance, and Repair"]),
        "colorectal_industry": example("I", "027", ["Real Estate, Rental, and Leasing"]),
        "suicide_industry": example("I", "020", ["Mining", "Utilities", "Construction"]),
    }

    # ---- denominator table & mechanism check ------------------------------
    o_pmr_t = parse_tbl(os.path.join(CACHE, "noms_pmr_020_2023.html"))
    o_rate_t = parse_tbl(os.path.join(CACHE, "noms_rate_020_2023.html"))
    i_pmr_t = parse_tbl(os.path.join(CACHE, "noms_I_pmr_020_2023.html"))
    i_rate_t = parse_tbl(os.path.join(CACHE, "noms_I_rate_020_2023.html"))
    o_pmr_d = {r[0]: r for r in o_pmr_t}
    o_rate_d = {r[0]: r for r in o_rate_t}
    i_pmr_d = {r[0]: r for r in i_pmr_t}
    i_rate_d = {r[0]: r for r in i_rate_t}
    denom_rows = []
    o_all_total = sum(num(r[1]) for r in o_pmr_t)
    o_all_pop = num(o_rate_t[0][1])
    o_all_crude = o_all_total / o_all_pop * 100000.0
    for g in [r[0] for r in o_pmr_t]:
        tot = num(o_pmr_d[g][1]); cond = num(o_pmr_d[g][2])
        if g in o_rate_d:
            pop = num(o_rate_d[g][1]); rate = float(o_rate_d[g][3]); crude = tot / pop * 100000.0
            pmr = float(o_pmr_d[g][3])
            denom_rows.append({"layer": "occupation", "group": g, "total_deaths": tot, "condition_deaths_020": cond,
                               "population": pop, "crude_all_cause_per_100k": round(crude, 1),
                               "published_pmr_020": pmr, "published_rate_020": rate,
                               "implied_factor": round((pmr / 100.0) / (rate / float(o_rate_t[0][3])), 3),
                               "expected_allcause_ratio": round(o_all_crude / crude, 3),
                               "crude_pmr_020_from_counts": round((cond / tot) / (num(o_rate_t[0][2]) / o_all_total) * 100.0, 1)})
        else:
            denom_rows.append({"layer": "occupation", "group": g, "total_deaths": tot, "condition_deaths_020": cond,
                               "population": None, "crude_all_cause_per_100k": None,
                               "published_pmr_020": float(o_pmr_d[g][3]), "published_rate_020": None,
                               "implied_factor": None, "expected_allcause_ratio": None,
                               "crude_pmr_020_from_counts": None})
    # industry
    i_all_total = sum(num(r[1]) for r in i_pmr_t)
    i_military_total = num(i_pmr_d["NIOSH NCHS Military"][1])
    i_civ_total = i_all_total - i_military_total
    i_group_pop_sum = sum(num(r[1]) for r in i_rate_t[1:])
    i_all_crude_civ = i_civ_total / i_group_pop_sum * 100000.0
    for g in [r[0] for r in i_pmr_t]:
        tot = num(i_pmr_d[g][1]); cond = num(i_pmr_d[g][2])
        if g in i_rate_d:
            pop = num(i_rate_d[g][1]); rate = float(i_rate_d[g][3]); crude = tot / pop * 100000.0
            pmr = float(i_pmr_d[g][3])
            denom_rows.append({"layer": "industry", "group": g, "total_deaths": tot, "condition_deaths_020": cond,
                               "population": pop, "crude_all_cause_per_100k": round(crude, 1),
                               "published_pmr_020": pmr, "published_rate_020": rate,
                               "implied_factor": round((pmr / 100.0) / (rate / float(i_rate_t[0][3])), 3),
                               "expected_allcause_ratio": round(i_all_crude_civ / crude, 3),
                               "crude_pmr_020_from_counts": round((cond / tot) / (num(i_rate_t[0][2]) / i_all_total) * 100.0, 1)})
        else:
            denom_rows.append({"layer": "industry", "group": g, "total_deaths": tot, "condition_deaths_020": cond,
                               "population": None, "crude_all_cause_per_100k": None,
                               "published_pmr_020": float(i_pmr_d[g][3]), "published_rate_020": None,
                               "implied_factor": None, "expected_allcause_ratio": None,
                               "crude_pmr_020_from_counts": None})
    with open(os.path.join(STAGE1, "noms_2023_denominators.csv"), "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(denom_rows[0].keys()))
        w.writeheader(); w.writerows(denom_rows)

    # mechanism identity: implied factor vs all-cause death rate ratio
    def mech(layer, cause_code):
        rows = [r for r in denom_rows if r["layer"] == layer and r["implied_factor"] is not None]
        x = [math.log(r["implied_factor"]) for r in rows]
        y = [math.log(r["expected_allcause_ratio"]) for r in rows]
        rr, pp = spearmanr(x, y)
        return {"n_groups": len(rows), "spearman_log_implied_vs_allcause_ratio": r3(rr),
                "p_value": round(float(pp), 6), "median_abs_log_difference": r3(np.median(np.abs(np.array(x) - np.array(y)))),
                "mean_abs_log_difference": r3(np.mean(np.abs(np.array(x) - np.array(y)))),
                "sign_agreement_pct": r2(100.0 * sum(1 for a, b in zip(x, y) if (a > 0) == (b > 0)) / len(rows))}
    # crude vs published PMR check for occupation 020 (age adjustment impact)
    o_rows = [r for r in denom_rows if r["layer"] == "occupation" and r["crude_pmr_020_from_counts"] is not None]
    crude_v = [r["crude_pmr_020_from_counts"] for r in o_rows]
    pub_v = [r["published_pmr_020"] for r in o_rows]
    out["mechanism_check_2023"] = {
        "note": "Algebraic decomposition: PMR/100 divided by (group rate / all-workers rate) approximates all-workers all-cause death rate divided by the group all-cause death rate (exact for crude measures; age adjustment leaves residual). Group all-cause crude rates from HTML count tables (total deaths / CPS population). For industry, all-cause reference excludes Military from numerator and uses sum of 19 group populations because the published All Industries population cell (257,699,707) is inconsistent with the group population sum (166,316,253).",
        "occupation_suicide_020": mech("occupation", "020"),
        "industry_suicide_020": mech("industry", "020"),
        "occupation_020_crude_pmr_vs_published": {
            "n_groups": len(o_rows),
            "spearman": r3(spearmanr(crude_v, pub_v)[0]),
            "median_abs_difference_points": r3(np.median(np.abs(np.array(crude_v) - np.array(pub_v)))),
            "min_published_minus_crude": r3(np.min(np.array(pub_v) - np.array(crude_v))),
            "max_published_minus_crude": r3(np.max(np.array(pub_v) - np.array(crude_v))),
            "example_computer_crude_vs_published": [r for r in o_rows if r["group"] == "Computer and Mathematical"][0],
        },
    }
    # mechanism for other HTML tables (021, 040) if present
    for code, cause_key in [("021", "neoplasm_021"), ("040", "other_040")]:
        try:
            pt = parse_tbl(os.path.join(CACHE, "noms_pmr_%s_2023.html" % code))
            rt = parse_tbl(os.path.join(CACHE, "noms_rate_%s_2023.html" % code))
            pd = {r[0]: r for r in pt}; rd = {r[0]: r for r in rt}
            rows = []
            for g in pd:
                if g in rd and g not in ("All Occupations",):
                    tot = num(pd[g][1]); pop = num(rd[g][1]); pmr = fnum(pd[g][3]); rate = fnum(rd[g][3])
                    crude = tot / pop * 100000.0
                    rows.append(((pmr / 100.0) / (rate / fnum(rt[0][3])), o_all_crude / crude))
            x = [math.log(a) for a, b in rows]; y = [math.log(b) for a, b in rows]
            out["mechanism_check_2023"]["occupation_" + cause_key] = {
                "n_groups": len(rows), "spearman_log_implied_vs_allcause_ratio": r3(spearmanr(x, y)[0]),
                "p_value": round(float(spearmanr(x, y)[1]), 6), "median_abs_log_difference": r3(np.median(np.abs(np.array(x) - np.array(y)))),
            }
        except Exception as e:  # pragma: no cover
            out["mechanism_check_2023"]["occupation_" + cause_key] = {"error": repr(e)}

    # ---- cross-year selected causes ---------------------------------------
    yr_rows = []
    for code in ["007", "045", "020", "002", "033", "039"]:
        for yr in ["2020", "2021", "2022", "2023"]:
            po = series(os.path.join(CACHE, "noms_O_pmr_%s_%s.json" % (code, yr)))
            ro_s = series(os.path.join(CACHE, "noms_O_rate_%s_%s.json" % (code, yr)))
            pi = series(os.path.join(CACHE, "noms_I_pmr_%s_%s.json" % (code, yr)))
            ri = series(os.path.join(CACHE, "noms_I_rate_%s_%s.json" % (code, yr)))
            yr_rows.append({
                "cause_code": code, "cause_label": CAUSE_LABEL[code], "year": yr,
                "O_pmr_groups": len(po), "O_rate_groups": len(ro_s),
                "I_pmr_groups": len(pi), "I_rate_groups": len(ri),
                "O_all_rate": None if "All Occupations" not in ro_s else ro_s["All Occupations"]["v"],
                "O_all_rate_lo": None if "All Occupations" not in ro_s else ro_s["All Occupations"]["lo"],
                "O_all_rate_hi": None if "All Occupations" not in ro_s else ro_s["All Occupations"]["hi"],
                "I_all_rate": None if "All Industries" not in ri else ri["All Industries"]["v"],
            })
        # pooled
        po = series(os.path.join(CACHE, "noms_O_pmr_%s_2020_2022.json" % code))
        ro_s = series(os.path.join(CACHE, "noms_O_rate_%s_2020_2022.json" % code))
        pi = series(os.path.join(CACHE, "noms_I_pmr_%s_2020_2022.json" % code))
        ri = series(os.path.join(CACHE, "noms_I_rate_%s_2020_2022.json" % code))
        yr_rows.append({
            "cause_code": code, "cause_label": CAUSE_LABEL[code], "year": "2020-2022 pooled",
            "O_pmr_groups": len(po), "O_rate_groups": len(ro_s),
            "I_pmr_groups": len(pi), "I_rate_groups": len(ri),
            "O_all_rate": None if "All Occupations" not in ro_s else ro_s["All Occupations"]["v"],
            "O_all_rate_lo": None, "O_all_rate_hi": None,
            "I_all_rate": None if "All Industries" not in ri else ri["All Industries"]["v"],
        })
    with open(os.path.join(STAGE1, "noms_2020_2023_selected_causes.csv"), "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=list(yr_rows[0].keys()))
        w.writeheader(); w.writerows(yr_rows)
    out["cross_year_selected"] = yr_rows

    # ---- write CSVs -------------------------------------------------------
    cause_fields = ["layer", "code", "label", "n_groups", "spearman_rho", "spearman_p", "kendall_tau", "kendall_p",
                    "top5_overlap", "top10_overlap", "n_pmr_high", "n_rate_high", "n_discordant", "discordant_pct",
                    "max_pmr_group", "max_rate_group"]
    with open(os.path.join(STAGE1, "noms_2023_cause_divergence.csv"), "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=cause_fields)
        w.writeheader()
        for layer in ["occupation", "industry"]:
            for r in out["divergence_2023"][layer]["cause_rows"]:
                w.writerow({"layer": layer, **{k: r[k] for k in cause_fields if k != "layer"}})
    pair_fields = ["layer", "cause_code", "cause_label", "group", "pmr", "pmr_lo", "pmr_hi", "pmr_rank",
                   "rate", "rate_lo", "rate_hi", "rate_rank", "n_groups", "all_rate", "pmr_high", "rate_high",
                   "discordant", "discordant_direction", "pmr_high_strict", "rate_high_strict",
                   "pmr_high_point", "rate_high_point", "rate_high_all_occupations_ref"]
    with open(os.path.join(STAGE1, "noms_2023_discordant_pairs.csv"), "w", encoding="utf-8-sig", newline="") as f:
        w = csv.DictWriter(f, fieldnames=pair_fields)
        w.writeheader(); w.writerows(pair_rows)

    out["files"] = {
        "stage1_noms_check.json": None,
        "noms_2023_cause_divergence.csv": len(out["divergence_2023"]["occupation"]["cause_rows"]) + len(out["divergence_2023"]["industry"]["cause_rows"]),
        "noms_2023_discordant_pairs.csv": len(pair_rows),
        "noms_2023_denominators.csv": len(denom_rows),
        "noms_2020_2023_selected_causes.csv": len(yr_rows),
    }
    with open(os.path.join(STAGE1, "stage1_noms_analysis.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
    print("wrote analysis outputs")
    print("occupation:", {k: v for k, v in out["divergence_2023"]["occupation"].items() if k not in ("cause_rows", "top_rank_gap_pairs", "excluded_causes")})
    print("industry:", {k: v for k, v in out["divergence_2023"]["industry"].items() if k not in ("cause_rows", "top_rank_gap_pairs", "excluded_causes")})
    print("mechanism:", out["mechanism_check_2023"])


if __name__ == "__main__":
    main()
