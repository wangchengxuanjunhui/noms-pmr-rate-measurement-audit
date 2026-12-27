# -*- coding: utf-8 -*-
"""Independent validation of B-20 stage 1 NOMS outputs (2026-12-27).

Re-parses the cached raw JSON and HTML responses with an independent code path
(manual rank correlation, manual flag logic) and checks every cause-level row,
every pair in the CSV, the denominator CSV, examples, mechanism correlations
and cross-year availability. Writes
  阶段1-B-职业死亡测量审计/stage1_noms_validation.json
"""
import os, json, re, csv, math

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, "_cache")
STAGE1 = os.path.abspath(os.path.join(HERE, "..", "..", "阶段1-B-职业死亡测量审计"))

SKIP = {"NIOSH NCHS Military", "NIOSH NCHS Other--Housewife", "All Occupations", "All Industries"}
ALL = {"O": "All Occupations", "I": "All Industries"}


def sj(path):
    with open(path, encoding="utf-8") as f:
        j = json.load(f)
    out = {}
    for s in j.get("Series", []):
        if s.get("Value") is not None:
            out[s["Label"]] = (float(s["Value"]), None if s.get("LowerLimit") is None else float(s["LowerLimit"]),
                               None if s.get("UpperLimit") is None else float(s["UpperLimit"]))
    return out


def rankdata(a):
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


def pearson(x, y):
    mx = sum(x) / len(x); my = sum(y) / len(y)
    a = sum((u - mx) * (v - my) for u, v in zip(x, y))
    b = math.sqrt(sum((u - mx) ** 2 for u in x) * sum((v - my) ** 2 for v in y))
    return a / b if b else float("nan")


def spearman_manual(x, y):
    return pearson(rankdata(x), rankdata(y))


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
    return int(s.replace(",", "").strip())


def close(a, b, tol=0.002):
    if a is None or b is None:
        return a is b
    return abs(float(a) - float(b)) <= tol


def main():
    A = json.load(open(os.path.join(STAGE1, "stage1_noms_analysis.json"), encoding="utf-8"))
    C = json.load(open(os.path.join(STAGE1, "stage1_noms_check.json"), encoding="utf-8"))
    causes = json.load(open(os.path.join(CACHE, "noms_causes.json"), encoding="utf-8"))
    assertions = []

    def check(name, cond, value=None, got=None):
        assertions.append({"name": name, "pass": bool(cond), "value": value, "got": got})

    # ---- 1. check JSON core assertions re-verified -------------------------
    check("check_status_PASS", C["status"] == "PASS" and C["assertions_failed"] == 0, C["assertions_failed"])
    check("check_74_assertions", C["assertions_total"] == 74, C["assertions_total"])
    check("check_manifest_has_290_files", C["inputs"]["n_files"] >= 290, C["inputs"]["n_files"])
    check("cause_count_42", len(causes) == 42, len(causes))

    # ---- 2. independent pair-level recomputation ---------------------------
    pairs_csv = list(csv.DictReader(open(os.path.join(STAGE1, "noms_2023_discordant_pairs.csv"), encoding="utf-8-sig")))
    csv_index = {(r["layer"], r["cause_code"], r["group"]): r for r in pairs_csv}
    n_pairs_recomputed = 0
    for T, tag in [("O", "occupation"), ("I", "industry")]:
        for c in causes:
            code = c["code"]
            P = sj(os.path.join(CACHE, "noms_%s_pmr_%s_2023.json" % (T, code)))
            R = sj(os.path.join(CACHE, "noms_%s_rate_%s_2023.json" % (T, code)))
            allr = R.get(ALL[T])
            ks = [k for k in P if k in R and k not in SKIP]
            if len(ks) < 8:
                continue
            pvals = [P[k][0] for k in ks]; rvals = [R[k][0] for k in ks]
            rho = round(spearman_manual(pvals, rvals), 3)
            pr = {k: i + 1 for i, k in enumerate(sorted(ks, key=lambda k: (-P[k][0], k)))}
            rr = {k: i + 1 for i, k in enumerate(sorted(ks, key=lambda k: (-R[k][0], k)))}
            top5 = len(set(sorted(ks, key=lambda k: (-P[k][0], k))[:5]) & set(sorted(ks, key=lambda k: (-R[k][0], k))[:5]))
            top10 = len(set(sorted(ks, key=lambda k: (-P[k][0], k))[:10]) & set(sorted(ks, key=lambda k: (-R[k][0], k))[:10]))
            cause_row = next(x for x in A["divergence_2023"][tag]["cause_rows"] if x["code"] == code)
            check("cause_%s_%s_n" % (tag, code), cause_row["n_groups"] == len(ks), len(ks), cause_row["n_groups"])
            check("cause_%s_%s_rho" % (tag, code), close(cause_row["spearman_rho"], rho), rho, cause_row["spearman_rho"])
            check("cause_%s_%s_top5" % (tag, code), cause_row["top5_overlap"] == top5, top5, cause_row["top5_overlap"])
            check("cause_%s_%s_top10" % (tag, code), cause_row["top10_overlap"] == top10, top10, cause_row["top10_overlap"])
            disc = 0; phs = 0; rhs = 0
            for k in ks:
                pv, pl, pu = P[k]; rv, rl, ru = R[k]
                ph = pl is not None and pl > 100
                rh = allr is not None and rl is not None and rl > allr[0]
                disc += int(ph != rh); phs += int(ph); rhs += int(rh)
                row = csv_index.get((tag, code, k))
                ok = row is not None and close(float(row["pmr"]), pv) and close(float(row["rate"]), rv) \
                    and int(row["pmr_rank"]) == pr[k] and int(row["rate_rank"]) == rr[k] \
                    and (row["pmr_high"] == "True") == ph and (row["rate_high"] == "True") == rh
                check("pair_%s_%s_%s" % (tag, code, k), ok, {"rho": rho}, None if row is None else {"pmr": row["pmr"], "rate": row["rate"]})
                n_pairs_recomputed += 1
            check("cause_%s_%s_disc" % (tag, code), cause_row["n_discordant"] == disc, disc, cause_row["n_discordant"])
            check("cause_%s_%s_pmrh" % (tag, code), cause_row["n_pmr_high"] == phs, phs, cause_row["n_pmr_high"])
            check("cause_%s_%s_rateh" % (tag, code), cause_row["n_rate_high"] == rhs, rhs, cause_row["n_rate_high"])
    check("total_pairs_csv_1421", len(pairs_csv) == 1421, len(pairs_csv))
    check("pairs_recomputed_1421", n_pairs_recomputed == 1421, n_pairs_recomputed)
    check("occupation_pairs_802", sum(1 for r in pairs_csv if r["layer"] == "occupation") == 802)
    check("industry_pairs_619", sum(1 for r in pairs_csv if r["layer"] == "industry") == 619)

    # ---- 3. summary recomputation -----------------------------------------
    for tag, exp in [("occupation", {"pairs": 802, "disc": 221, "pct": 27.56, "pmr": 224, "rate": 143}),
                     ("industry", {"pairs": 619, "disc": 171, "pct": 27.63, "pmr": 165, "rate": 138})]:
        s = A["divergence_2023"][tag]
        check("summary_%s_pairs" % tag, s["n_pairs"] == exp["pairs"], exp["pairs"], s["n_pairs"])
        check("summary_%s_disc" % tag, s["n_discordant"] == exp["disc"], exp["disc"], s["n_discordant"])
        check("summary_%s_pct" % tag, close(s["discordant_pct"], exp["pct"], 0.01), exp["pct"], s["discordant_pct"])
        check("summary_%s_pmrh" % tag, s["n_pmr_high"] == exp["pmr"], exp["pmr"], s["n_pmr_high"])
        check("summary_%s_rateh" % tag, s["n_rate_high"] == exp["rate"], exp["rate"], s["n_rate_high"])
        check("summary_%s_direction_sum" % tag, sum(s["direction"].values()) == exp["pairs"])
    # definition sensitivity independent recompute
    defs = ["A_radar", "B_strictCI", "C_point", "D_pmrCI_ratePt", "E_pmrPt_rateCI"]
    for T, tag in [("O", "occupation"), ("I", "industry")]:
        counts = {d: 0 for d in defs}
        for c in causes:
            code = c["code"]
            P = sj(os.path.join(CACHE, "noms_%s_pmr_%s_2023.json" % (T, code)))
            R = sj(os.path.join(CACHE, "noms_%s_rate_%s_2023.json" % (T, code)))
            allr = R.get(ALL[T])
            ks = [k for k in P if k in R and k not in SKIP]
            if len(ks) < 8:
                continue
            for k in ks:
                pv, pl, pu = P[k]; rv, rl, ru = R[k]
                a = (pl is not None and pl > 100); b = (allr is not None and rl is not None and rl > allr[0])
                flags = {
                    "A_radar": (a, b),
                    "B_strictCI": (a, (allr is not None and rl is not None and allr[2] is not None and rl > allr[2])),
                    "C_point": (pv > 100, allr is not None and rv > allr[0]),
                    "D_pmrCI_ratePt": (a, allr is not None and rv > allr[0]),
                    "E_pmrPt_rateCI": (pv > 100, b),
                }
                for d, (ph, rh) in flags.items():
                    counts[d] += int(ph != rh)
        for d in defs:
            got = A["divergence_2023"][tag]["definition_sensitivity"][d]["disc"]
            check("def_%s_%s" % (tag, d), got == counts[d], counts[d], got)

    # industry alt reference
    alt = 0
    for c in causes:
        code = c["code"]
        P = sj(os.path.join(CACHE, "noms_I_pmr_%s_2023.json" % code))
        R = sj(os.path.join(CACHE, "noms_I_rate_%s_2023.json" % code))
        RO = sj(os.path.join(CACHE, "noms_O_rate_%s_2023.json" % code))
        allro = RO.get("All Occupations")
        ks = [k for k in P if k in R and k not in SKIP]
        if len(ks) < 8:
            continue
        for k in ks:
            ph = P[k][1] is not None and P[k][1] > 100
            rh = allro is not None and R[k][1] is not None and R[k][1] > allro[0]
            alt += int(ph != rh)
    check("industry_alt_ref_disc_172", A["divergence_2023"]["industry"]["industry_alt_reference_all_occupations"]["disc"] == alt == 172, alt)

    # ---- 4. examples check ------------------------------------------------
    ex = A["examples_2023"]
    check("ex_suicide_computer", ex["suicide_occupation"]["groups"]["Computer and Mathematical"]["pmr"] == 170 and ex["suicide_occupation"]["groups"]["Computer and Mathematical"]["rate"] == 40.4)
    check("ex_suicide_construction_rank1", ex["suicide_occupation"]["groups"]["Construction and Extraction"]["rate_rank"] == 1)
    check("ex_neoplasm_legal_rank", ex["neoplasm_occupation"]["groups"]["Legal"]["pmr_rank"] == 1 and ex["neoplasm_occupation"]["groups"]["Legal"]["rate_rank"] == 22)
    check("ex_other_install_rank", ex["other_diseases_occupation"]["groups"]["Installation, Maintenance, and Repair"]["pmr_rank"] == 21 and ex["other_diseases_occupation"]["groups"]["Installation, Maintenance, and Repair"]["rate_rank"] == 3)
    check("ex_colorectal_realestate", ex["colorectal_industry"]["groups"]["Real Estate, Rental, and Leasing"]["pmr"] == 113 and ex["colorectal_industry"]["groups"]["Real Estate, Rental, and Leasing"]["rate_rank"] == 17)

    # ---- 5. denominator CSV and mechanism checks ---------------------------
    dn = list(csv.DictReader(open(os.path.join(STAGE1, "noms_2023_denominators.csv"), encoding="utf-8-sig")))
    check("denominator_rows_45", len(dn) == 45, len(dn))
    check("denominator_occ_rows_24", sum(1 for r in dn if r["layer"] == "occupation") == 24)
    check("denominator_ind_rows_21", sum(1 for r in dn if r["layer"] == "industry") == 21)
    o_pmr_t = parse_tbl(os.path.join(CACHE, "noms_pmr_020_2023.html"))
    o_rate_t = parse_tbl(os.path.join(CACHE, "noms_rate_020_2023.html"))
    i_pmr_t = parse_tbl(os.path.join(CACHE, "noms_I_pmr_020_2023.html"))
    i_rate_t = parse_tbl(os.path.join(CACHE, "noms_I_rate_020_2023.html"))
    check("table_occ_pmr_total", sum(num(r[1]) for r in o_pmr_t) == 2368072)
    check("table_ind_pmr_total", sum(num(r[1]) for r in i_pmr_t) == 2116628)
    check("table_occ_rate_pop_sum", sum(num(r[1]) for r in o_rate_t[1:]) == num(o_rate_t[0][1]) == 166316260)
    check("table_ind_rate_pop_sum", sum(num(r[1]) for r in i_rate_t[1:]) == 166316253)
    # verify CSV values for key groups
    od = {(r["layer"], r["group"]): r for r in dn}
    check("denom_occ_mgmt_crude", close(float(od[("occupation", "Management")]["crude_all_cause_per_100k"]), 1049.1, 0.2), None, od[("occupation", "Management")]["crude_all_cause_per_100k"])
    check("denom_occ_construction_crude", close(float(od[("occupation", "Construction and Extraction")]["crude_all_cause_per_100k"]), 2178.2, 0.2))
    check("denom_ind_construction_crude", close(float(od[("industry", "Construction")]["crude_all_cause_per_100k"]), 1701.0, 1.5), None, od[("industry", "Construction")]["crude_all_cause_per_100k"])
    # verify mechanism correlations independently from CSV
    for layer, key, exp_rho in [("occupation", "occupation_suicide_020", 0.811), ("industry", "industry_suicide_020", 0.775)]:
        rows = [r for r in dn if r["layer"] == layer and r["implied_factor"] not in ("", None)]
        x = [math.log(float(r["implied_factor"])) for r in rows]
        y = [math.log(float(r["expected_allcause_ratio"])) for r in rows]
        rr = spearman_manual(x, y)
        check("mechanism_%s_rho" % layer, close(rr, exp_rho, 0.002), exp_rho, round(rr, 3))
        check("mechanism_%s_n" % layer, len(rows) == (22 if layer == "occupation" else 18), len(rows))

    # ---- 6. cross-year CSV check -------------------------------------------
    cy = list(csv.DictReader(open(os.path.join(STAGE1, "noms_2020_2023_selected_causes.csv"), encoding="utf-8-sig")))
    check("cross_year_rows_30", len(cy) == 30, len(cy))
    for code in ["007", "045", "020", "002", "033", "039"]:
        for yr in ["2020", "2021", "2022", "2023"]:
            row = next(r for r in cy if r["cause_code"] == code and r["year"] == yr)
            po = sj(os.path.join(CACHE, "noms_O_pmr_%s_%s.json" % (code, yr)))
            ro_s = sj(os.path.join(CACHE, "noms_O_rate_%s_%s.json" % (code, yr)))
            check("cy_%s_%s_count" % (code, yr), int(row["O_pmr_groups"]) == len(po) and int(row["O_rate_groups"]) == len(ro_s),
                  [len(po), len(ro_s)], [row["O_pmr_groups"], row["O_rate_groups"]])
            if "All Occupations" in ro_s:
                check("cy_%s_%s_allrate" % (code, yr), close(float(row["O_all_rate"]), ro_s["All Occupations"][0]), ro_s["All Occupations"][0], row["O_all_rate"])
    check("cy_045_all_pmr_zero", all(int(r["O_pmr_groups"]) == 0 and int(r["I_pmr_groups"]) == 0 for r in cy if r["cause_code"] == "045"))
    check("cy_007_2023_rate_86_7", close(float(next(r for r in cy if r["cause_code"] == "007" and r["year"] == "2023")["O_all_rate"]), 86.7, 0.01))
    check("cy_020_2023_rate_35_5", close(float(next(r for r in cy if r["cause_code"] == "020" and r["year"] == "2023")["O_all_rate"]), 35.5, 0.01))

    # ---- 7. output files exist and basic sizes -----------------------------
    files = ["stage1_noms_check.json", "stage1_noms_analysis.json", "noms_2023_cause_divergence.csv",
             "noms_2023_discordant_pairs.csv", "noms_2023_denominators.csv", "noms_2020_2023_selected_causes.csv"]
    for fn in files:
        p = os.path.join(STAGE1, fn)
        check("file_exists_" + fn, os.path.exists(p) and os.path.getsize(p) > 500, os.path.getsize(p) if os.path.exists(p) else 0)
    cd = list(csv.DictReader(open(os.path.join(STAGE1, "noms_2023_cause_divergence.csv"), encoding="utf-8-sig")))
    check("cause_divergence_csv_74", len(cd) == 74, len(cd))
    check("cause_csv_occ_37_ind_37", sum(1 for r in cd if r["layer"] == "occupation") == 37 and sum(1 for r in cd if r["layer"] == "industry") == 37)

    failed = [a for a in assertions if not a["pass"]]
    out = {
        "task": "B-20", "stage": 1, "validated_at": "2026-12-27",
        "independent_method": "manual Spearman via rank transform, manual flag recomputation from cached NOMS JSON, HTML table re-parse, CSV re-read; not importing the analysis script",
        "assertions_total": len(assertions),
        "assertions_failed": len(failed),
        "status": "PASS" if not failed else "FAIL",
        "failed": failed,
        "assertions": assertions,
    }
    with open(os.path.join(STAGE1, "stage1_noms_validation.json"), "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
    print("validation assertions", len(assertions), "failed", len(failed))
    if failed:
        for a in failed[:20]:
            print("FAILED", a)
        raise SystemExit(1)


if __name__ == "__main__":
    main()
