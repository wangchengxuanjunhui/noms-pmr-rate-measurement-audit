# -*- coding: utf-8 -*-
"""B-21 stage 2: build derived panels for the NOMS 2020-2023 PMR vs age-adjusted rate audit.

Reads only the frozen stage-1 cache `_src/round020_noms/_cache/` (290 files)
and writes four derived panels plus build_meta.json into
`论文流水线/阶段2-B-职业死亡测量审计/`.

Panels
------
1. pairs_2023_panel.csv          1,421 paired rows (802 occupation + 619 industry)
2. cause_2023_panel.csv          74 rows (37 analysable causes x 2 layers)
3. excluded_causes_2023.csv      10 rows (5 non-analysable causes x 2 layers)
4. denominators_2023_panel.csv   45 rows (24 occupation + 21 industry PMR groups)
5. year_selected_2020_2023.csv   30 rows (6 selected causes x 4 single years + pooled)
6. all_aggregate_rates_2023.csv  38 rows (All Occupations vs All Industries rates)

No manual numeric input is used: every value is parsed from the cache.
"""
import os
import json
import re
import csv
import hashlib
import math

HERE = os.path.dirname(os.path.abspath(__file__))
NOMS = os.path.abspath(os.path.join(HERE, ".."))
CACHE = os.path.join(NOMS, "_cache")
ROOT = os.path.abspath(os.path.join(NOMS, "..", "..", ".."))
STAGE2 = os.path.join(ROOT, "论文流水线", "阶段2-B-职业死亡测量审计")
os.makedirs(STAGE2, exist_ok=True)

SKIP = {"NIOSH NCHS Military", "NIOSH NCHS Other--Housewife", "All Occupations", "All Industries"}
ALL = {"O": "All Occupations", "I": "All Industries"}
MILITARY = "NIOSH NCHS Military"
HOUSEWIFE = "NIOSH NCHS Other--Housewife"
GROUP_CAUSES = {"009", "010", "021"}  # parent causes labelled "(Group)"
SELECTED_CAUSES = ["007", "045", "020", "002", "033", "039"]
HTML_COUNT_TABLES = {  # cause -> (O pmr html, O rate html, I pmr html, I rate html)
    "020": ("noms_pmr_020_2023.html", "noms_rate_020_2023.html", "noms_I_pmr_020_2023.html", "noms_I_rate_020_2023.html"),
    "021": ("noms_pmr_021_2023.html", "noms_rate_021_2023.html", None, None),
    "040": ("noms_pmr_040_2023.html", "noms_rate_040_2023.html", None, None),
}


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def load_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def series(path):
    """Return label -> {id, v, lo, hi} for non-null Series points."""
    j = load_json(path)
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
    if x is None or (isinstance(x, float) and math.isnan(x)):
        return None
    return round(float(x), 3)


def r2(x):
    if x is None or (isinstance(x, float) and math.isnan(x)):
        return None
    return round(float(x), 2)


def spearman(x, y):
    """Spearman rank correlation with average ranks for ties."""
    def rank(a):
        order = sorted(range(len(a)), key=lambda i: a[i])
        r = [0.0] * len(a)
        i = 0
        while i < len(order):
            j = i
            while j + 1 < len(order) and a[order[j + 1]] == a[order[i]]:
                j += 1
            avg = (i + j) / 2.0 + 1.0
            for k in range(i, j + 1):
                r[order[k]] = avg
            i = j + 1
        return r
    rx, ry = rank(x), rank(y)
    mx, my = sum(rx) / len(rx), sum(ry) / len(ry)
    nume = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    den = math.sqrt(sum((a - mx) ** 2 for a in rx) * sum((b - my) ** 2 for b in ry))
    return nume / den if den else float("nan")


def kendall_tau_b(x, y):
    """Kendall tau-b with tie correction (manual, deterministic)."""
    n = len(x)
    concordant = discordant = tx = ty = 0
    for i in range(n):
        for j in range(i + 1, n):
            dx = x[i] - x[j]
            dy = y[i] - y[j]
            if dx == 0 and dy == 0:
                continue
            if dx == 0:
                tx += 1
            elif dy == 0:
                ty += 1
            elif (dx > 0) == (dy > 0):
                concordant += 1
            else:
                discordant += 1
    den = math.sqrt((concordant + discordant + tx) * (concordant + discordant + ty))
    return (concordant - discordant) / den if den else float("nan")


def cause_metrics(P, R, ks):
    """Per-cause metrics from paired group series."""
    pv = [P[k]["v"] for k in ks]
    rv = [R[k]["v"] for k in ks]
    rho = spearman(pv, rv)
    tau = kendall_tau_b(pv, rv)
    order_p = sorted(ks, key=lambda k: (-P[k]["v"], k))
    order_r = sorted(ks, key=lambda k: (-R[k]["v"], k))
    pr = {k: i + 1 for i, k in enumerate(order_p)}
    rr = {k: i + 1 for i, k in enumerate(order_r)}
    top5_p, top5_r = set(order_p[:5]), set(order_r[:5])
    top10_p, top10_r = set(order_p[:10]), set(order_r[:10])
    return {
        "n_groups": len(ks), "rho": rho, "tau": tau, "pr": pr, "rr": rr,
        "top5": len(top5_p & top5_r), "top10": len(top10_p & top10_r),
        "max_pmr_group": order_p[0], "max_pmr_value": P[order_p[0]]["v"],
        "max_rate_group": order_r[0], "max_rate_value": R[order_r[0]]["v"],
    }


def main():
    causes = load_json(os.path.join(CACHE, "noms_causes.json"))
    cause_label = {c["code"]: c["label"] for c in causes}
    assert len(causes) == 42

    # ---- condition deaths from HTML count tables -------------------------
    cond_deaths = {}  # (layer, code, group) -> int
    for code, (o_pmr_html, o_rate_html, i_pmr_html, i_rate_html) in HTML_COUNT_TABLES.items():
        for layer, fn in [("occupation", o_pmr_html), ("industry", i_pmr_html)]:
            if not fn:
                continue
            for row in parse_tbl(os.path.join(CACHE, fn)):
                cond_deaths[(layer, code, row[0])] = num(row[2])
        # cross-check rate count table gives the same condition counts
        for layer, fn in [("occupation", o_rate_html), ("industry", i_rate_html)]:
            if not fn:
                continue
            for row in parse_tbl(os.path.join(CACHE, fn)):
                key = (layer, code, row[0])
                if key in cond_deaths:
                    assert cond_deaths[key] == num(row[2]), (key, cond_deaths[key], row[2])

    # ---- pair-level and cause-level panels --------------------------------
    pair_rows = []
    cause_rows = []
    excluded_rows = []
    for T, layer in [("O", "occupation"), ("I", "industry")]:
        all_lab = ALL[T]
        for c in causes:
            code = c["code"]
            P = series(os.path.join(CACHE, "noms_%s_pmr_%s_2023.json" % (T, code)))
            R = series(os.path.join(CACHE, "noms_%s_rate_%s_2023.json" % (T, code)))
            ks = sorted([k for k in P if k in R and k not in SKIP])
            if len(ks) < 8:
                excluded_rows.append({
                    "layer": layer, "cause_code": code, "cause_label": c["label"],
                    "n_pmr_groups": len(P), "n_rate_groups": len(R), "n_matched_groups": len(ks),
                    "reason": ("pmr_empty" if not P else ("rate_empty" if not R else "fewer_than_8_matched_groups")),
                })
                continue
            allr = R.get(all_lab)
            m = cause_metrics(P, R, ks)
            pmr_high = rate_high = disc = 0
            dir_counts = {"pmr_only_high": 0, "rate_only_high": 0, "both_high": 0, "neither": 0}
            disc_b = disc_c = 0
            for k in ks:
                p, q = P[k], R[k]
                ph_a = p["lo"] is not None and p["lo"] > 100
                rh_a = allr is not None and q["lo"] is not None and allr["v"] is not None and q["lo"] > allr["v"]
                rh_b = allr is not None and q["lo"] is not None and allr["hi"] is not None and q["lo"] > allr["hi"]
                rh_c = allr is not None and q["v"] > allr["v"]
                ph_c = p["v"] > 100
                rh_alt = None
                if T == "I":
                    RO = series(os.path.join(CACHE, "noms_O_rate_%s_2023.json" % code))
                    if "All Occupations" in RO and q["lo"] is not None:
                        rh_alt = q["lo"] > RO["All Occupations"]["v"]
                pmr_rw = None if p["v"] == 0 or p["lo"] is None or p["hi"] is None else (p["hi"] - p["lo"]) / p["v"]
                rate_rw = None if q["v"] == 0 or q["lo"] is None or q["hi"] is None else (q["hi"] - q["lo"]) / q["v"]
                cond = cond_deaths.get((layer, code, k))
                pmr_high += int(ph_a)
                rate_high += int(rh_a)
                disc += int(ph_a != rh_a)
                disc_b += int(ph_a != rh_b)
                disc_c += int(ph_c != rh_c)
                if ph_a and rh_a:
                    dir_counts["both_high"] += 1
                elif ph_a:
                    dir_counts["pmr_only_high"] += 1
                elif rh_a:
                    dir_counts["rate_only_high"] += 1
                else:
                    dir_counts["neither"] += 1
                pair_rows.append({
                    "layer": layer, "cause_code": code, "cause_label": c["label"], "group": k,
                    "pmr": p["v"], "pmr_lo": p["lo"], "pmr_hi": p["hi"], "pmr_rank": m["pr"][k],
                    "rate": q["v"], "rate_lo": q["lo"], "rate_hi": q["hi"], "rate_rank": m["rr"][k],
                    "n_groups": len(ks), "all_rate": None if allr is None else allr["v"],
                    "all_rate_lo": None if allr is None else allr["lo"],
                    "all_rate_hi": None if allr is None else allr["hi"],
                    "pmr_high": bool(ph_a), "rate_high": bool(rh_a), "discordant": bool(ph_a != rh_a),
                    "direction": ("both_high" if (ph_a and rh_a) else "pmr_only_high" if ph_a else
                                  "rate_only_high" if rh_a else "neither"),
                    "pmr_high_strict": bool(ph_a), "rate_high_strict": bool(rh_b),
                    "pmr_high_point": bool(ph_c), "rate_high_point": bool(rh_c),
                    "discordant_strict": bool(ph_a != rh_b), "discordant_point": bool(ph_c != rh_c),
                    "rate_high_alt_ref": (None if rh_alt is None else bool(rh_alt)),
                    "pmr_rel_width": r3(pmr_rw), "rate_rel_width": r3(rate_rw),
                    "high_info_pmr_lt50": bool(pmr_rw is not None and pmr_rw < 0.5),
                    "high_info_rate_lt50": bool(rate_rw is not None and rate_rw < 0.5),
                    "high_info_both_lt50": bool(pmr_rw is not None and rate_rw is not None and pmr_rw < 0.5 and rate_rw < 0.5),
                    "is_leaf_cause": code not in GROUP_CAUSES,
                    "is_group_cause": code in GROUP_CAUSES,
                    "condition_deaths": cond,
                    "condition_deaths_ge50": (None if cond is None else bool(cond >= 50)),
                })
            cause_rows.append({
                "layer": layer, "cause_code": code, "cause_label": c["label"],
                "is_leaf_cause": code not in GROUP_CAUSES, "is_group_cause": code in GROUP_CAUSES,
                "n_groups": len(ks), "spearman_rho": r3(m["rho"]), "kendall_tau": r3(m["tau"]),
                "top5_overlap": m["top5"], "top10_overlap": m["top10"],
                "n_pmr_high": pmr_high, "n_rate_high": rate_high, "n_discordant": disc,
                "discordant_pct": r2(100.0 * disc / len(ks)),
                "n_discordant_strict": disc_b, "n_discordant_point": disc_c,
                "pmr_only_high": dir_counts["pmr_only_high"], "rate_only_high": dir_counts["rate_only_high"],
                "both_high": dir_counts["both_high"], "neither": dir_counts["neither"],
                "max_pmr_group": m["max_pmr_group"], "max_pmr_value": m["max_pmr_value"],
                "max_rate_group": m["max_rate_group"], "max_rate_value": m["max_rate_value"],
            })

    # ---- denominator panel (from 020 HTML count tables) --------------------
    o_pmr_t = parse_tbl(os.path.join(CACHE, "noms_pmr_020_2023.html"))
    o_rate_t = parse_tbl(os.path.join(CACHE, "noms_rate_020_2023.html"))
    i_pmr_t = parse_tbl(os.path.join(CACHE, "noms_I_pmr_020_2023.html"))
    i_rate_t = parse_tbl(os.path.join(CACHE, "noms_I_rate_020_2023.html"))
    o_pmr_d = {r[0]: r for r in o_pmr_t}
    o_rate_d = {r[0]: r for r in o_rate_t}
    i_pmr_d = {r[0]: r for r in i_pmr_t}
    i_rate_d = {r[0]: r for r in i_rate_t}
    o_all_total = sum(num(r[1]) for r in o_pmr_t)
    o_all_pop = num(o_rate_t[0][1])
    o_all_crude = o_all_total / o_all_pop * 100000.0
    o_all_rate_val = fnum(o_rate_t[0][3])
    o_all_cond_deaths = num(o_rate_t[0][2])
    denom_rows = []
    for g in [r[0] for r in o_pmr_t]:
        tot = num(o_pmr_d[g][1])
        cond = num(o_pmr_d[g][2])
        row = {
            "layer": "occupation", "group": g, "has_rate_counterpart": g in o_rate_d,
            "is_all_aggregate": False, "is_military": g == MILITARY, "is_housewife": g == HOUSEWIFE,
            "total_deaths_2023": tot, "condition_deaths_020": cond, "population": None,
            "crude_all_cause_per_100k": None, "published_pmr_020": fnum(o_pmr_d[g][3]),
            "published_rate_020": None, "implied_factor": None, "expected_allcause_ratio": None,
            "crude_pmr_020_from_counts": None,
        }
        if g in o_rate_d:
            pop = num(o_rate_d[g][1]); rate = fnum(o_rate_d[g][3]); crude = tot / pop * 100000.0
            pmr = fnum(o_pmr_d[g][3])
            row.update({
                "population": pop, "crude_all_cause_per_100k": round(crude, 1), "published_rate_020": rate,
                "implied_factor": r3((pmr / 100.0) / (rate / o_all_rate_val)),
                "expected_allcause_ratio": r3(o_all_crude / crude),
                "crude_pmr_020_from_counts": round((cond / tot) / (o_all_cond_deaths / o_all_total) * 100.0, 1),
            })
        denom_rows.append(row)
    i_all_total = sum(num(r[1]) for r in i_pmr_t)
    i_military_total = num(i_pmr_d[MILITARY][1])
    i_civ_total = i_all_total - i_military_total
    i_rate_group_pop_sum = sum(num(r[1]) for r in i_rate_t[1:])
    i_all_rate_val = fnum(i_rate_t[0][3])
    i_all_crude_civ = i_civ_total / i_rate_group_pop_sum * 100000.0
    for g in [r[0] for r in i_pmr_t]:
        tot = num(i_pmr_d[g][1]); cond = num(i_pmr_d[g][2])
        row = {
            "layer": "industry", "group": g, "has_rate_counterpart": g in i_rate_d,
            "is_all_aggregate": False, "is_military": g == MILITARY, "is_housewife": False,
            "total_deaths_2023": tot, "condition_deaths_020": cond, "population": None,
            "crude_all_cause_per_100k": None, "published_pmr_020": fnum(i_pmr_d[g][3]),
            "published_rate_020": None, "implied_factor": None, "expected_allcause_ratio": None,
            "crude_pmr_020_from_counts": None,
        }
        if g in i_rate_d:
            pop = num(i_rate_d[g][1]); rate = fnum(i_rate_d[g][3]); crude = tot / pop * 100000.0
            pmr = fnum(i_pmr_d[g][3])
            row.update({
                "population": pop, "crude_all_cause_per_100k": round(crude, 1), "published_rate_020": rate,
                "implied_factor": r3((pmr / 100.0) / (rate / i_all_rate_val)),
                "expected_allcause_ratio": r3(i_all_crude_civ / crude),
                "crude_pmr_020_from_counts": round((cond / tot) / (num(i_rate_t[0][2]) / i_all_total) * 100.0, 1),
            })
        denom_rows.append(row)

    # ---- selected causes across years (+ pooled 2020-2022) -----------------
    yr_rows = []
    for code in SELECTED_CAUSES:
        for yr in ["2020", "2021", "2022", "2023", "2020-2022 pooled"]:
            suf = "2020_2022" if yr.endswith("pooled") else yr
            po = series(os.path.join(CACHE, "noms_O_pmr_%s_%s.json" % (code, suf)))
            ro_s = series(os.path.join(CACHE, "noms_O_rate_%s_%s.json" % (code, suf)))
            pi = series(os.path.join(CACHE, "noms_I_pmr_%s_%s.json" % (code, suf)))
            ri_s = series(os.path.join(CACHE, "noms_I_rate_%s_%s.json" % (code, suf)))
            yr_rows.append({
                "cause_code": code, "cause_label": cause_label[code], "period": yr,
                "O_pmr_groups": len(po), "O_rate_groups": len(ro_s),
                "I_pmr_groups": len(pi), "I_rate_groups": len(ri_s),
                "O_all_rate": None if "All Occupations" not in ro_s else ro_s["All Occupations"]["v"],
                "O_all_rate_lo": None if "All Occupations" not in ro_s else ro_s["All Occupations"]["lo"],
                "O_all_rate_hi": None if "All Occupations" not in ro_s else ro_s["All Occupations"]["hi"],
                "I_all_rate": None if "All Industries" not in ri_s else ri_s["All Industries"]["v"],
                "I_all_rate_lo": None if "All Industries" not in ri_s else ri_s["All Industries"]["lo"],
                "I_all_rate_hi": None if "All Industries" not in ri_s else ri_s["All Industries"]["hi"],
            })

    # ---- aggregate rates comparison (38 causes with both All aggregates) ---
    agg_rows = []
    for c in causes:
        code = c["code"]
        RO = series(os.path.join(CACHE, "noms_O_rate_%s_2023.json" % code))
        RI = series(os.path.join(CACHE, "noms_I_rate_%s_2023.json" % code))
        ao, ai = RO.get("All Occupations"), RI.get("All Industries")
        if ao is None or ai is None:
            continue
        agg_rows.append({
            "cause_code": code, "cause_label": c["label"],
            "all_occupations_rate": ao["v"], "all_occupations_lo": ao["lo"], "all_occupations_hi": ao["hi"],
            "all_industries_rate": ai["v"], "all_industries_lo": ai["lo"], "all_industries_hi": ai["hi"],
            "abs_diff": round(abs(ao["v"] - ai["v"]), 1),
            "ci_overlap": bool(ao["lo"] is not None and ai["hi"] is not None and ao["lo"] <= ai["hi"]
                               and ai["lo"] is not None and ao["hi"] is not None and ai["lo"] <= ao["hi"]),
        })

    # ---- write CSVs --------------------------------------------------------
    panels = {}

    def write_csv(name, rows, fields):
        path = os.path.join(STAGE2, name)
        with open(path, "w", encoding="utf-8-sig", newline="") as f:
            w = csv.DictWriter(f, fieldnames=fields, extrasaction="ignore")
            w.writeheader()
            w.writerows(rows)
        panels[name] = {
            "rows": len(rows), "bytes": os.path.getsize(path), "sha256": sha256(path),
            "fields": fields,
        }
        return path

    pair_fields = ["layer", "cause_code", "cause_label", "group", "pmr", "pmr_lo", "pmr_hi", "pmr_rank",
                   "rate", "rate_lo", "rate_hi", "rate_rank", "n_groups", "all_rate", "all_rate_lo", "all_rate_hi",
                   "pmr_high", "rate_high", "discordant", "direction", "pmr_high_strict", "rate_high_strict",
                   "pmr_high_point", "rate_high_point", "discordant_strict", "discordant_point", "rate_high_alt_ref",
                   "pmr_rel_width", "rate_rel_width", "high_info_pmr_lt50", "high_info_rate_lt50",
                   "high_info_both_lt50", "is_leaf_cause", "is_group_cause", "condition_deaths",
                   "condition_deaths_ge50"]
    write_csv("pairs_2023_panel.csv", pair_rows, pair_fields)

    cause_fields = ["layer", "cause_code", "cause_label", "is_leaf_cause", "is_group_cause", "n_groups",
                    "spearman_rho", "kendall_tau", "top5_overlap", "top10_overlap",
                    "n_pmr_high", "n_rate_high", "n_discordant", "discordant_pct",
                    "n_discordant_strict", "n_discordant_point",
                    "pmr_only_high", "rate_only_high", "both_high", "neither",
                    "max_pmr_group", "max_pmr_value", "max_rate_group", "max_rate_value"]
    write_csv("cause_2023_panel.csv", cause_rows, cause_fields)

    excl_fields = ["layer", "cause_code", "cause_label", "n_pmr_groups", "n_rate_groups",
                   "n_matched_groups", "reason"]
    write_csv("excluded_causes_2023.csv", excluded_rows, excl_fields)

    denom_fields = ["layer", "group", "has_rate_counterpart", "is_all_aggregate", "is_military", "is_housewife",
                    "total_deaths_2023", "condition_deaths_020", "population", "crude_all_cause_per_100k",
                    "published_pmr_020", "published_rate_020", "implied_factor", "expected_allcause_ratio",
                    "crude_pmr_020_from_counts"]
    write_csv("denominators_2023_panel.csv", denom_rows, denom_fields)

    yr_fields = ["cause_code", "cause_label", "period", "O_pmr_groups", "O_rate_groups",
                 "I_pmr_groups", "I_rate_groups", "O_all_rate", "O_all_rate_lo", "O_all_rate_hi",
                 "I_all_rate", "I_all_rate_lo", "I_all_rate_hi"]
    write_csv("year_selected_2020_2023.csv", yr_rows, yr_fields)

    agg_fields = ["cause_code", "cause_label", "all_occupations_rate", "all_occupations_lo", "all_occupations_hi",
                  "all_industries_rate", "all_industries_lo", "all_industries_hi", "abs_diff", "ci_overlap"]
    write_csv("all_aggregate_rates_2023.csv", agg_rows, agg_fields)

    # ---- build_meta.json ---------------------------------------------------
    files = sorted(os.listdir(CACHE))
    fingerprints = []
    for fn in files:
        p = os.path.join(CACHE, fn)
        fingerprints.append({"file": fn, "bytes": os.path.getsize(p), "sha256": sha256(p)})
    meta = {
        "task": "B-21",
        "stage": 2,
        "candidate": "美国 NOMS 2020-2023 职业死亡 PMR 与年龄调整死亡率分歧测量审计",
        "access_date": "2026-12-27",
        "source": "NIOSH Worker Health Charts NOMS (Cause of Death, NOMS 2020-2023), noms-cod chart API",
        "endpoint": "https://wwwn.cdc.gov/NIOSH-WHC/chart/noms-cod/illness",
        "cache_dir": os.path.relpath(CACHE, ROOT),
        "inputs": {
            "n_files": len(files),
            "n_json": sum(1 for f in files if f.endswith(".json")),
            "n_html": sum(1 for f in files if f.endswith(".html")),
            "fingerprints": fingerprints,
        },
        "constants": {
            "skip_labels": sorted(SKIP),
            "all_labels": ALL,
            "group_causes": sorted(GROUP_CAUSES),
            "selected_causes": SELECTED_CAUSES,
            "min_groups_per_cause": 8,
        },
        "panels": panels,
        "panel_order": ["pairs_2023_panel.csv", "cause_2023_panel.csv", "excluded_causes_2023.csv",
                        "denominators_2023_panel.csv", "year_selected_2020_2023.csv",
                        "all_aggregate_rates_2023.csv"],
        "build_script": {
            "file": os.path.basename(__file__),
            "bytes": os.path.getsize(os.path.abspath(__file__)),
            "sha256": sha256(os.path.abspath(__file__)),
        },
    }
    with open(os.path.join(STAGE2, "build_meta.json"), "w", encoding="utf-8") as f:
        json.dump(meta, f, ensure_ascii=False, indent=2)

    print("panels written to", STAGE2)
    for name in meta["panel_order"]:
        print("  %-36s rows=%5d bytes=%8d" % (name, panels[name]["rows"], panels[name]["bytes"]))


if __name__ == "__main__":
    main()
