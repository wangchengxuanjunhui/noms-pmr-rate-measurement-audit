# -*- coding: utf-8 -*-
"""B-20 stage 1: NOMS 2020-2023 data integrity and口径 check.

Reads only local cached responses in ./_cache and writes
  论文流水线/阶段1-B-职业死亡测量审计/stage1_noms_check.json

The script reproduces the 2023 divergence audit from the raw NOMS JSON files,
checks the HTML count tables, denominator structure, availability and
cross-year coverage. Every expected value is asserted; the script exits
non-zero if any assertion fails.
"""
import os, json, re, hashlib, math
from collections import Counter, defaultdict

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, "_cache")
STAGE1 = os.path.abspath(os.path.join(HERE, "..", "..", "阶段1-B-职业死亡测量审计"))
os.makedirs(STAGE1, exist_ok=True)

SKIP = {"NIOSH NCHS Military", "NIOSH NCHS Other--Housewife", "All Occupations", "All Industries"}
ALL = {"O": "All Occupations", "I": "All Industries"}


def load_json(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def series(path):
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
    return int(s.replace(",", "").strip())


def page_text(fn):
    html = open(os.path.join(CACHE, fn), encoding="utf-8", errors="ignore").read()
    t = re.sub(r"<script.*?</script>", " ", html, flags=re.S)
    t = re.sub(r"<style.*?</style>", " ", t, flags=re.S)
    t = re.sub(r"<[^>]+>", " ", t)
    return re.sub(r"\s+", " ", t), html


def spearman(x, y):
    def rank(a):
        order = sorted(range(len(a)), key=lambda i: a[i])
        r = [0.0] * len(a)
        i = 0
        while i < len(order):
            j = i
            while j + 1 < len(order) and a[order[j + 1]] == a[order[i]]:
                j += 1
            avg = (i + j) / 2.0 + 1
            for k in range(i, j + 1):
                r[order[k]] = avg
            i = j + 1
        return r
    rx, ry = rank(x), rank(y)
    mx, my = sum(rx) / len(rx), sum(ry) / len(ry)
    nume = sum((a - mx) * (b - my) for a, b in zip(rx, ry))
    den = math.sqrt(sum((a - mx) ** 2 for a in rx) * sum((b - my) ** 2 for b in ry))
    return nume / den if den else float("nan")


def main():
    assertions = []

    def check(name, cond, value=None):
        assertions.append({"name": name, "pass": bool(cond), "value": value})

    # ---- 1. manifest and source page -------------------------------------
    files = sorted(os.listdir(CACHE))
    manifest = []
    for fn in files:
        p = os.path.join(CACHE, fn)
        h = hashlib.sha256()
        with open(p, "rb") as f:
            for chunk in iter(lambda: f.read(1 << 20), b""):
                h.update(chunk)
        manifest.append({"file": fn, "bytes": os.path.getsize(p), "sha256": h.hexdigest()})
    n_json = sum(1 for f in files if f.endswith(".json"))
    n_html = sum(1 for f in files if f.endswith(".html"))
    check("cache_has_json_files", n_json >= 260, n_json)
    check("cache_has_html_pages", n_html >= 8, n_html)

    text, html = page_text("noms_page.html")
    q_pmr = "PMRs are proportion of deaths due to a specific cause for workers in one industry/occupation group divided by the proportion of deaths due to that cause in all workers multiplied by 100"
    q_rate = "Rates are the number of deaths in an industry/occupation group divided by the population of people working in that industry/occupation multiplied by 100,000"
    q_cps = "The denominator data used to calculate the rates are from the Current Population Survey"
    q_cov = "Data include all decedents 18-90 years of age for 2020 (46 states and NYC), 2021 (49 states and NYC), and 2022 and after (50 states and the District of Columbia), who had usual industry and/or occupation information available on their death certificate"
    q_sup = "fewer than 10 deaths in an industry/ occupation group who died of specific outcome, or the relative width of the confidence interval is greater than 160, are not displayed"
    for nm, q in [("page_pmr_definition", q_pmr), ("page_rate_definition", q_rate), ("page_cps_denominator", q_cps),
                  ("page_coverage_statement", q_cov), ("page_suppression_statement", q_sup)]:
        check(nm, q.lower() in text.lower(), q[:80] if q.lower() in text.lower() else None)
    # age groups named on page
    age_groups_found = "18-24" in text and "25-34" in text and "75-90" in text
    check("page_age_groups_18_24_to_75_90", age_groups_found)

    # cause list from page OU select and stored causes json
    m = re.search(r'<select[^>]*id="OU"[^>]*>(.*?)</select>', html, re.S)
    opts = re.findall(r'<option[^>]*value="([^"]*)"[^>]*>(.*?)</option>', m.group(1))
    causes = []
    for v, t in opts:
        if not v.strip():
            continue
        lab = re.sub(r"\s+", " ", re.sub(r"<[^>]+>", " ", t)).strip()
        causes.append({"code": v, "label": lab})
    stored = load_json(os.path.join(CACHE, "noms_causes.json"))
    check("cause_count_42_page", len(causes) == 42, len(causes))
    check("cause_list_matches_stored", [(c["code"], c["label"]) for c in causes] == [(c["code"], c["label"]) for c in stored], len(stored))

    # ---- 2. 2023 table structure ----------------------------------------
    struct = {}
    for T, tag in [("O", "occupation"), ("I", "industry")]:
        lsets = {}
        for kind, prefix in [("pmr", T + "_pmr"), ("rate", T + "_rate")]:
            labels, ids = set(), {}
            n_by_cause = {}
            for c in causes:
                p = os.path.join(CACHE, "noms_%s_%s_2023.json" % (prefix, c["code"]))
                s = series(p)
                n_by_cause[c["code"]] = len(s)
                for lab, d in s.items():
                    labels.add(lab)
                    ids.setdefault(lab, set()).add(d["id"])
            lsets[kind] = {"labels": sorted(labels), "n_labels": len(labels), "n_by_cause": n_by_cause}
        struct[tag] = lsets
    check("occ_pmr_labels_24", struct["occupation"]["pmr"]["n_labels"] == 24, struct["occupation"]["pmr"]["n_labels"])
    check("occ_rate_labels_23", struct["occupation"]["rate"]["n_labels"] == 23, struct["occupation"]["rate"]["n_labels"])
    check("ind_pmr_labels_21", struct["industry"]["pmr"]["n_labels"] == 21, struct["industry"]["pmr"]["n_labels"])
    check("ind_rate_labels_20", struct["industry"]["rate"]["n_labels"] == 20, struct["industry"]["rate"]["n_labels"])
    op = set(struct["occupation"]["pmr"]["labels"])
    orr = set(struct["occupation"]["rate"]["labels"])
    ip = set(struct["industry"]["pmr"]["labels"])
    ir = set(struct["industry"]["rate"]["labels"])
    check("occ_rate_only_all_occupations", sorted(orr - op) == ["All Occupations"], sorted(orr - op))
    check("occ_pmr_only_military_housewife", sorted(op - orr) == ["NIOSH NCHS Military", "NIOSH NCHS Other--Housewife"], sorted(op - orr))
    ind_pmr_only = sorted(ip - ir)
    ind_rate_only = sorted(ir - ip)
    check("ind_pmr_only_expected",
          ind_pmr_only == ["Administrative, Support, Waste Management, and Remediation Services",
                           "Management Of Companies and Enterprises",
                           "NIOSH NCHS Military"], ind_pmr_only)
    check("ind_rate_only_expected", ind_rate_only == ["All Industries", "Management, Administrative, and Waste Services"], ind_rate_only)
    ind_common = sorted((ip & ir) - SKIP)
    check("ind_common_civilian_labels_18", len(ind_common) == 18, len(ind_common))
    occ_common = sorted((op & orr) - SKIP)
    check("occ_common_civilian_labels_22", len(occ_common) == 22, len(occ_common))

    # ---- 3. HTML count tables & denominator audit ------------------------
    o_pmr_rows = parse_tbl(os.path.join(CACHE, "noms_pmr_020_2023.html"))
    o_rate_rows = parse_tbl(os.path.join(CACHE, "noms_rate_020_2023.html"))
    i_pmr_rows = parse_tbl(os.path.join(CACHE, "noms_I_pmr_020_2023.html"))
    i_rate_rows = parse_tbl(os.path.join(CACHE, "noms_I_rate_020_2023.html"))
    o_pmr_sum = sum(num(r[1]) for r in o_pmr_rows)
    i_pmr_sum = sum(num(r[1]) for r in i_pmr_rows)
    o_pmr_cond_sum = sum(num(r[2]) for r in o_pmr_rows)
    i_pmr_cond_sum = sum(num(r[2]) for r in i_pmr_rows)
    o_rate_all = o_rate_rows[0]
    i_rate_all = i_rate_rows[0]
    o_rate_pop_sum = sum(num(r[1]) for r in o_rate_rows[1:])
    i_rate_pop_sum = sum(num(r[1]) for r in i_rate_rows[1:])
    o_rate_cond_sum = sum(num(r[2]) for r in o_rate_rows[1:])
    i_rate_cond_sum = sum(num(r[2]) for r in i_rate_rows[1:])
    i_military_cond = next(num(r[2]) for r in i_pmr_rows if r[0] == "NIOSH NCHS Military")

    check("occ_pmr_rows_24", len(o_pmr_rows) == 24, len(o_pmr_rows))
    check("occ_rate_rows_23", len(o_rate_rows) == 23, len(o_rate_rows))
    check("ind_pmr_rows_21", len(i_pmr_rows) == 21, len(i_pmr_rows))
    check("ind_rate_rows_20", len(i_rate_rows) == 20, len(i_rate_rows))
    check("occ_pmr_total_deaths_2368072", o_pmr_sum == 2368072, o_pmr_sum)
    check("ind_pmr_total_deaths_2116628", i_pmr_sum == 2116628, i_pmr_sum)
    check("occ_rate_all_pop_166316260", num(o_rate_all[1]) == 166316260, o_rate_all[1])
    check("occ_rate_group_pop_sum_matches_all", o_rate_pop_sum == num(o_rate_all[1]), o_rate_pop_sum)
    check("ind_rate_all_pop_257699707", num(i_rate_all[1]) == 257699707, i_rate_all[1])
    check("ind_rate_group_pop_sum_166316253", i_rate_pop_sum == 166316253, i_rate_pop_sum)
    check("ind_rate_pop_anomaly_91383454", num(i_rate_all[1]) - i_rate_pop_sum == 91383454, num(i_rate_all[1]) - i_rate_pop_sum)
    check("occ_rate_all_suicide_deaths_38689", num(o_rate_all[2]) == 38689, o_rate_all[2])
    check("occ_rate_group_deaths_sum_matches_all", o_rate_cond_sum == 38689, o_rate_cond_sum)
    check("ind_rate_all_suicide_deaths_38356", num(i_rate_all[2]) == 38356, i_rate_all[2])
    check("ind_rate_group_deaths_sum_matches_all", i_rate_cond_sum == 38356, i_rate_cond_sum)
    check("ind_pmr_cond_sum_includes_military_979", i_pmr_cond_sum - 38356 == i_military_cond == 979, {"pmr_cond_sum": i_pmr_cond_sum, "diff": i_pmr_cond_sum - 38356, "military": i_military_cond})
    check("ind_pmr_total_minus_occ_total_251444", o_pmr_sum - i_pmr_sum == 251444, o_pmr_sum - i_pmr_sum)
    check("occ_suicide_ci_matches_json",
          (o_pmr_rows[0][0] == "Management" and o_pmr_rows[0][3:] == ["120", "117", "123"]),
          o_pmr_rows[0])

    # also check 045 table page has no PMR records
    t045, _ = page_text("noms_O_pmr_045_2023.html")
    check("045_pmr_page_no_records", "No records were found" in t045)
    check("045_rate_page_has_table", len(parse_tbl(os.path.join(CACHE, "noms_O_rate_045_2023.html"))) == 23,
          len(parse_tbl(os.path.join(CACHE, "noms_O_rate_045_2023.html"))))

    # ---- 4. 2023 availability --------------------------------------------
    pmr_present, rate_present = [], []
    for c in causes:
        code = c["code"]
        po = len(series(os.path.join(CACHE, "noms_O_pmr_%s_2023.json" % code)))
        ro = len(series(os.path.join(CACHE, "noms_O_rate_%s_2023.json" % code)))
        pi = len(series(os.path.join(CACHE, "noms_I_pmr_%s_2023.json" % code)))
        ri = len(series(os.path.join(CACHE, "noms_I_rate_%s_2023.json" % code)))
        if po or pi:
            pmr_present.append(code)
        if ro or ri:
            rate_present.append(code)
        c["n_2023"] = {"O_pmr": po, "O_rate": ro, "I_pmr": pi, "I_rate": ri}
    check("pmr_present_37_causes", len(pmr_present) == 37, len(pmr_present))
    check("pmr_empty_5_causes", sorted(set(c["code"] for c in causes) - set(pmr_present)) == ["022", "023", "037", "042", "045"], sorted(set(c["code"] for c in causes) - set(pmr_present)))
    check("rate_present_38_causes", len(rate_present) == 38, len(rate_present))
    check("rate_empty_4_causes", sorted(set(c["code"] for c in causes) - set(rate_present)) == ["022", "023", "037", "042"], sorted(set(c["code"] for c in causes) - set(rate_present)))
    check("045_pmr_empty_rate_present", c_lookup(causes, "045")["n_2023"] if False else
          (all(series(os.path.join(CACHE, "noms_%s_pmr_045_2023.json" % T)) == {} for T in ("O", "I")) and
           len(series(os.path.join(CACHE, "noms_O_rate_045_2023.json"))) == 23 and
           len(series(os.path.join(CACHE, "noms_I_rate_045_2023.json"))) == 20))

    # ---- 5. reproduce 2023 divergence audit ------------------------------
    analysis = {}
    all_pairs = {}
    for T, tag in [("O", "occupation"), ("I", "industry")]:
        rows, pairs = [], []
        n_pmr_high = n_rate_high = n_discord = 0
        dir_counts = Counter()
        for c in causes:
            code = c["code"]
            P = series(os.path.join(CACHE, "noms_%s_pmr_%s_2023.json" % (T, code)))
            R = series(os.path.join(CACHE, "noms_%s_rate_%s_2023.json" % (T, code)))
            allr = R.get(ALL[T])
            ks = [k for k in P if k in R and k not in SKIP]
            if len(ks) < 8:
                continue
            rho = spearman([P[k]["v"] for k in ks], [R[k]["v"] for k in ks])
            pr = {k: i + 1 for i, k in enumerate(sorted(ks, key=lambda k: -P[k]["v"]))}
            rr = {k: i + 1 for i, k in enumerate(sorted(ks, key=lambda k: -R[k]["v"]))}
            rows.append({"code": code, "label": c["label"], "n": len(ks), "rho": round(rho, 3),
                         "pmr_rank1": max(ks, key=lambda k: P[k]["v"]),
                         "rate_rank1": max(ks, key=lambda k: R[k]["v"])})
            for k in ks:
                pv, rv = P[k], R[k]
                ph = pv["lo"] is not None and pv["lo"] > 100
                rh = allr is not None and rv["lo"] is not None and rv["lo"] > allr["v"]
                if ph:
                    n_pmr_high += 1
                if rh:
                    n_rate_high += 1
                if ph != rh:
                    n_discord += 1
                if ph and rh:
                    dir_counts["both_high"] += 1
                elif ph:
                    dir_counts["pmr_only_high"] += 1
                elif rh:
                    dir_counts["rate_only_high"] += 1
                else:
                    dir_counts["neither"] += 1
                pairs.append({"code": code, "group": k, "pmr": pv["v"], "pmr_lo": pv["lo"], "pmr_hi": pv["hi"],
                              "rate": rv["v"], "rate_lo": rv["lo"], "rate_hi": rv["hi"],
                              "all_rate": None if allr is None else allr["v"],
                              "pmr_rank": pr[k], "rate_rank": rr[k],
                              "pmr_high": bool(ph), "rate_high": bool(rh)})
        rhos = sorted(r["rho"] for r in rows)
        def pct(a, q):
            if not a:
                return None
            idx = (len(a) - 1) * q
            lo = int(math.floor(idx)); hi = int(math.ceil(idx))
            return a[lo] + (a[hi] - a[lo]) * (idx - lo)
        analysis[tag] = {
            "n_causes": len(rows),
            "n_pairs": len(pairs),
            "n_pmr_high": n_pmr_high,
            "n_rate_high": n_rate_high,
            "n_discordant": n_discord,
            "discordant_pct": round(100.0 * n_discord / len(pairs), 2),
            "direction": dict(dir_counts),
            "rho_mean": round(sum(rhos) / len(rhos), 3),
            "rho_median": round(pct(rhos, 0.5), 3),
            "rho_q1": round(pct(rhos, 0.25), 3),
            "rho_q3": round(pct(rhos, 0.75), 3),
            "rho_min": round(min(rhos), 3),
            "rho_max": round(max(rhos), 3),
            "rho_negative": sum(1 for x in rhos if x < 0),
            "rho_lt_0_5": sum(1 for x in rhos if x < 0.5),
            "rho_lt_0_7": sum(1 for x in rhos if x < 0.7),
            "rho_ge_0_7": sum(1 for x in rhos if x >= 0.7),
            "cause_rows": rows,
            "pairs": pairs,
        }
        all_pairs[tag] = pairs
    check("occ_audit_37_causes", analysis["occupation"]["n_causes"] == 37, analysis["occupation"]["n_causes"])
    check("ind_audit_37_causes", analysis["industry"]["n_causes"] == 37, analysis["industry"]["n_causes"])
    check("occ_pairs_802", analysis["occupation"]["n_pairs"] == 802, analysis["occupation"]["n_pairs"])
    check("ind_pairs_619", analysis["industry"]["n_pairs"] == 619, analysis["industry"]["n_pairs"])
    check("occ_pmr_high_224", analysis["occupation"]["n_pmr_high"] == 224, analysis["occupation"]["n_pmr_high"])
    check("occ_rate_high_143", analysis["occupation"]["n_rate_high"] == 143, analysis["occupation"]["n_rate_high"])
    check("occ_discordant_221", analysis["occupation"]["n_discordant"] == 221, analysis["occupation"]["n_discordant"])
    check("occ_discordant_27_56", abs(analysis["occupation"]["discordant_pct"] - 27.56) < 0.01, analysis["occupation"]["discordant_pct"])
    check("ind_pmr_high_165", analysis["industry"]["n_pmr_high"] == 165, analysis["industry"]["n_pmr_high"])
    check("ind_rate_high_138", analysis["industry"]["n_rate_high"] == 138, analysis["industry"]["n_rate_high"])
    check("ind_discordant_171", analysis["industry"]["n_discordant"] == 171, analysis["industry"]["n_discordant"])
    check("ind_discordant_27_63", abs(analysis["industry"]["discordant_pct"] - 27.63) < 0.01, analysis["industry"]["discordant_pct"])
    check("occ_rho_median_0_255", abs(analysis["occupation"]["rho_median"] - 0.255) < 0.002, analysis["occupation"]["rho_median"])
    check("ind_rho_median_0_193", abs(analysis["industry"]["rho_median"] - 0.193) < 0.002, analysis["industry"]["rho_median"])
    check("occ_rho_min_neg_0_255", abs(analysis["occupation"]["rho_min"] + 0.255) < 0.002, analysis["occupation"]["rho_min"])
    check("occ_rho_max_0_929", abs(analysis["occupation"]["rho_max"] - 0.929) < 0.002, analysis["occupation"]["rho_max"])
    check("ind_rho_min_neg_0_605", abs(analysis["industry"]["rho_min"] + 0.605) < 0.002, analysis["industry"]["rho_min"])
    check("ind_rho_max_0_708", abs(analysis["industry"]["rho_max"] - 0.708) < 0.002, analysis["industry"]["rho_max"])

    # ---- 6. examples ------------------------------------------------------
    def pick(T, code, groups):
        P = series(os.path.join(CACHE, "noms_%s_pmr_%s_2023.json" % (T, code)))
        R = series(os.path.join(CACHE, "noms_%s_rate_%s_2023.json" % (T, code)))
        ks = [k for k in P if k in R and k not in SKIP]
        pr = {k: i + 1 for i, k in enumerate(sorted(ks, key=lambda k: -P[k]["v"]))}
        rr = {k: i + 1 for i, k in enumerate(sorted(ks, key=lambda k: -R[k]["v"]))}
        return {g: {**P[g], "pmr_rank": pr[g], "rate": R[g]["v"], "rate_lo": R[g]["lo"], "rate_hi": R[g]["hi"], "rate_rank": rr[g]}
                for g in groups}, len(ks), R.get(ALL[T])
    ex = {}
    ex["suicide_occ"], n, ar = pick("O", "020", ["Computer and Mathematical", "Architecture and Engineering",
                                                  "Construction and Extraction", "Installation, Maintenance, and Repair"])
    ex["suicide_occ_n"] = n
    ex["suicide_occ_all_rate"] = ar
    check("ex_suicide_computer_pmr170_rate40_4", ex["suicide_occ"]["Computer and Mathematical"]["v"] == 170 and ex["suicide_occ"]["Computer and Mathematical"]["rate"] == 40.4)
    check("ex_suicide_construction_rate_rank1", ex["suicide_occ"]["Construction and Extraction"]["rate_rank"] == 1 and ex["suicide_occ"]["Construction and Extraction"]["rate"] == 105.3)
    ex["neoplasm_occ"], n, ar = pick("O", "021", ["Legal"])
    ex["neoplasm_occ_n"] = n; ex["neoplasm_occ_all_rate"] = ar
    check("ex_neoplasm_legal_pmr_rank1_rate_rank22", ex["neoplasm_occ"]["Legal"]["pmr_rank"] == 1 and ex["neoplasm_occ"]["Legal"]["rate_rank"] == 22 and ex["neoplasm_occ"]["Legal"]["rate"] == 493.5)
    ex["other_occ"], n, ar = pick("O", "040", ["Installation, Maintenance, and Repair"])
    ex["other_occ_n"] = n; ex["other_occ_all_rate"] = ar
    check("ex_other_install_pmr88_rank21_rate_rank3", ex["other_occ"]["Installation, Maintenance, and Repair"]["v"] == 88 and ex["other_occ"]["Installation, Maintenance, and Repair"]["pmr_rank"] == 21 and ex["other_occ"]["Installation, Maintenance, and Repair"]["rate_rank"] == 3)
    ex["colorectal_ind"], n, ar = pick("I", "027", ["Real Estate, Rental, and Leasing"])
    ex["colorectal_ind_n"] = n; ex["colorectal_ind_all_rate"] = ar
    check("ex_colorectal_realestate_pmr113_rank1_rate38_4", ex["colorectal_ind"]["Real Estate, Rental, and Leasing"]["v"] == 113 and ex["colorectal_ind"]["Real Estate, Rental, and Leasing"]["pmr_rank"] == 1 and ex["colorectal_ind"]["Real Estate, Rental, and Leasing"]["rate"] == 38.4 and ex["colorectal_ind"]["Real Estate, Rental, and Leasing"]["rate_rank"] == 17)

    # ---- 7. cross-year / pooled availability -----------------------------
    yr_rows = []
    for code in ["007", "045", "020", "002", "033", "039"]:
        for yr in ["2020", "2021", "2022", "2023"]:
            po = len(series(os.path.join(CACHE, "noms_O_pmr_%s_%s.json" % (code, yr))))
            ro_s = series(os.path.join(CACHE, "noms_O_rate_%s_%s.json" % (code, yr)))
            pi = len(series(os.path.join(CACHE, "noms_I_pmr_%s_%s.json" % (code, yr))))
            ri = len(series(os.path.join(CACHE, "noms_I_rate_%s_%s.json" % (code, yr))))
            yr_rows.append({"code": code, "year": yr, "O_pmr_n": po, "O_rate_n": len(ro_s),
                            "I_pmr_n": pi, "I_rate_n": ri,
                            "O_all_rate": None if "All Occupations" not in ro_s else ro_s["All Occupations"]["v"]})
    check("2020_2023_six_causes_complete", len(yr_rows) == 24, len(yr_rows))
    o45 = [r for r in yr_rows if r["code"] == "045"]
    check("045_pmr_zero_all_years", all(r["O_pmr_n"] == 0 and r["I_pmr_n"] == 0 for r in o45), o45)
    check("2023_covid_all_rate_86_7", [r for r in yr_rows if r["code"] == "007" and r["year"] == "2023"][0]["O_all_rate"] == 86.7)
    check("2023_suicide_all_rate_35_5", [r for r in yr_rows if r["code"] == "020" and r["year"] == "2023"][0]["O_all_rate"] == 35.5)
    pooled = {}
    for code in ["020", "045", "007", "021", "040", "002"]:
        pooled[code] = {
            "O_pmr_n": len(series(os.path.join(CACHE, "noms_O_pmr_%s_2020_2022.json" % code))),
            "O_rate_n": len(series(os.path.join(CACHE, "noms_O_rate_%s_2020_2022.json" % code))),
            "I_pmr_n": len(series(os.path.join(CACHE, "noms_I_pmr_%s_2020_2022.json" % code))),
            "I_rate_n": len(series(os.path.join(CACHE, "noms_I_rate_%s_2020_2022.json" % code))),
        }
    check("pooled_020_pmr_24_rate_empty", pooled["020"]["O_pmr_n"] == 24 and pooled["020"]["O_rate_n"] == 0 and pooled["020"]["I_pmr_n"] == 21, pooled["020"])
    p045_page, _ = page_text("noms_O_rate_020_2020_2022.html")
    check("pooled_rate_page_no_records", "No records were found" in p045_page)

    # ---- 8. topic page statement (captured separately via web_fetch; recorded in briefing)
    topic_note = {
        "url": "https://www.cdc.gov/niosh/topics/NOMS/",
        "fetched_via": "web_fetch 2026-12-27 HTTP 200",
        "jurisdiction_2020": "47 Vital Statistics Jurisdictions; not included Iowa, Arizona, North Carolina, Rhode Island, and Washington, D.C.",
        "jurisdiction_2021": "50 Vital Statistics Jurisdictions; not included Rhode Island, Washington, D.C.",
        "jurisdiction_2022_forward": "52 Vital Statistics Jurisdictions; includes 50 states, New York City, and Washington, D.C.",
        "pmr_faq": "PMRs are computed when the population at risk of death for a specific occupation is not known; a PMR greater than 100 indicates a greater proportion of deaths; PMRs may bias risk estimates toward the null; an elevated PMR does not indicate a direct causal relationship.",
    }

    # ---- write ------------------------------------------------------------
    failed = [a for a in assertions if not a["pass"]]
    out = {
        "task": "B-20",
        "stage": 1,
        "candidate": "美国 NOMS 2020-2023 职业死亡 PMR 与年龄调整死亡率分歧测量审计",
        "source": "NIOSH Worker Health Charts NOMS (Cause of Death, NOMS 2020-2023), noms-cod chart API",
        "endpoint": "https://wwwn.cdc.gov/NIOSH-WHC/chart/noms-cod/illness",
        "access_date": "2026-12-27",
        "cache_dir": os.path.relpath(CACHE, os.path.abspath(os.path.join(HERE, "..", "..", ".."))),
        "inputs": {"n_json": n_json, "n_html": n_html, "n_files": len(files)},
        "query_manifest": manifest,
        "page_quotes": {
            "pmr_definition": q_pmr, "rate_definition": q_rate, "cps_denominator": q_cps,
            "coverage_statement": q_cov, "suppression_statement": q_sup,
        },
        "noms_topic_page": topic_note,
        "cause_list": causes,
        "table_structure_2023": struct,
        "denominator_audit": {
            "occupation_pmr_total_deaths": o_pmr_sum,
            "industry_pmr_total_deaths": i_pmr_sum,
            "occupation_minus_industry_pmr_total": o_pmr_sum - i_pmr_sum,
            "occupation_rate_all_population": num(o_rate_all[1]),
            "occupation_rate_group_population_sum": o_rate_pop_sum,
            "industry_rate_all_population": num(i_rate_all[1]),
            "industry_rate_group_population_sum": i_rate_pop_sum,
            "industry_rate_population_gap": num(i_rate_all[1]) - i_rate_pop_sum,
            "occupation_rate_suicide_all_deaths": num(o_rate_all[2]),
            "industry_rate_suicide_all_deaths": num(i_rate_all[2]),
            "industry_pmr_suicide_condition_sum": i_pmr_cond_sum,
            "industry_pmr_military_suicide_deaths": i_military_cond,
            "industry_pmr_rate_condition_gap": i_pmr_cond_sum - i_rate_cond_sum,
            "industry_label_mismatch": {
                "pmr_only": ind_pmr_only,
                "rate_only": ind_rate_only,
                "common_civilian_labels": len(ind_common),
            },
        },
        "availability_2023": {
            "pmr_present_causes": pmr_present,
            "rate_present_causes": rate_present,
            "pmr_empty_causes": [c["code"] for c in causes if not (c["n_2023"]["O_pmr"] or c["n_2023"]["I_pmr"])],
            "rate_empty_causes": [c["code"] for c in causes if not (c["n_2023"]["O_rate"] or c["n_2023"]["I_rate"])],
            "group_count_distribution_O_pmr": dict(Counter(c["n_2023"]["O_pmr"] for c in causes)),
            "group_count_distribution_O_rate": dict(Counter(c["n_2023"]["O_rate"] for c in causes)),
            "group_count_distribution_I_pmr": dict(Counter(c["n_2023"]["I_pmr"] for c in causes)),
            "group_count_distribution_I_rate": dict(Counter(c["n_2023"]["I_rate"] for c in causes)),
        },
        "divergence_audit_2023": {k: {kk: vv for kk, vv in v.items() if kk != "pairs"} for k, v in analysis.items()},
        "divergence_pairs_counts": {k: len(v) for k, v in all_pairs.items()},
        "examples_2023": ex,
        "year_comparison_selected": yr_rows,
        "pooled_2020_2022": pooled,
        "assertions": assertions,
        "assertions_total": len(assertions),
        "assertions_failed": len(failed),
        "status": "PASS" if not failed else "FAIL",
    }
    out_path = os.path.join(STAGE1, "stage1_noms_check.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
    print("wrote", out_path, "assertions", len(assertions), "failed", len(failed))
    if failed:
        for a in failed:
            print("FAILED:", a)
        raise SystemExit(1)


def c_lookup(causes, code):  # pragma: no cover - small helper kept for readability
    return next(c for c in causes if c["code"] == code)


if __name__ == "__main__":
    main()
