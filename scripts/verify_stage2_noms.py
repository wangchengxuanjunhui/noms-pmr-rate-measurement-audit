# -*- coding: utf-8 -*-
"""B-21 stage 2 independent verification.

Re-parses the frozen raw cache (JSON + HTML) with an independent code path
(own JSON reader, own HTML table parser based on HTMLParser, own rank
correlation, own Kendall tau-b, own Wilson interval, own flag logic) and
recomputes every panel, every main metric, sensitivity definitions, examples,
mechanism checks, robustness checks and external validation numbers. Compares
against the delivered panels and results_stage2.json.
Writes 阶段2-B-职业死亡测量审计/verify_stage2_result.json; exits non-zero on failure.
"""
import os
import re
import json
import csv
import math
from collections import defaultdict
from html.parser import HTMLParser

HERE = os.path.dirname(os.path.abspath(__file__))
NOMS = os.path.abspath(os.path.join(HERE, ".."))
CACHE = os.path.join(NOMS, "_cache")
ROOT = os.path.abspath(os.path.join(NOMS, "..", "..", ".."))
STAGE2 = os.path.join(ROOT, "论文流水线", "阶段2-B-职业死亡测量审计")

BLOCK = {"NIOSH NCHS Military", "NIOSH NCHS Other--Housewife", "All Occupations", "All Industries"}
ALLLAB = {"O": "All Occupations", "I": "All Industries"}
GROUPS = {"009", "010", "021"}


class TableParser(HTMLParser):
    """Independent minimal HTML table cell extractor."""

    def __init__(self):
        super().__init__()
        self.in_tbody = False
        self.in_td = False
        self.in_tr = False
        self.rows = []
        self.cur_row = []
        self.buf = []

    def handle_starttag(self, tag, attrs):
        t = tag.lower()
        if t == "tbody":
            self.in_tbody = True
        elif t == "tr" and self.in_tbody:
            self.in_tr = True
            self.cur_row = []
        elif t == "td" and self.in_tr:
            self.in_td = True
            self.buf = []

    def handle_endtag(self, tag):
        t = tag.lower()
        if t == "tbody":
            self.in_tbody = False
        elif t == "td" and self.in_td:
            self.cur_row.append("".join(self.buf).strip())
            self.in_td = False
            self.buf = []
        elif t == "tr" and self.in_tr:
            if len(self.cur_row) >= 6:
                self.rows.append(self.cur_row)
            self.in_tr = False

    def handle_data(self, data):
        if self.in_td:
            self.buf.append(data)


def html_table(path):
    p = TableParser()
    with open(path, encoding="utf-8", errors="ignore") as f:
        p.feed(f.read())
    return p.rows


def jload(path):
    with open(path, encoding="utf-8") as f:
        return json.load(f)


def jseries(path):
    d = {}
    for s in jload(path).get("Series", []):
        if s.get("Value") is None:
            continue
        d[s["Label"]] = (float(s["Value"]),
                         None if s.get("LowerLimit") is None else float(s["LowerLimit"]),
                         None if s.get("UpperLimit") is None else float(s["UpperLimit"]))
    return d


def rk(vals):
    idx = sorted(range(len(vals)), key=lambda i: vals[i])
    out = [0.0] * len(vals)
    i = 0
    while i < len(idx):
        j = i
        while j + 1 < len(idx) and vals[idx[j + 1]] == vals[idx[i]]:
            j += 1
        avg = (i + j) / 2.0 + 1.0
        for k in range(i, j + 1):
            out[idx[k]] = avg
        i = j + 1
    return out


def rho_manual(x, y):
    rx, ry = rk(x), rk(y)
    mx, my = sum(rx) / len(rx), sum(ry) / len(ry)
    a = sum((u - mx) * (v - my) for u, v in zip(rx, ry))
    b = math.sqrt(sum((u - mx) ** 2 for u in rx) * sum((v - my) ** 2 for v in ry))
    return a / b if b else float("nan")


def tau_manual(x, y):
    c = d = tx = ty = 0
    for i in range(len(x)):
        for j in range(i + 1, len(x)):
            if x[i] == x[j] and y[i] == y[j]:
                continue
            if x[i] == x[j]:
                tx += 1
            elif y[i] == y[j]:
                ty += 1
            elif (x[i] > x[j]) == (y[i] > y[j]):
                c += 1
            else:
                d += 1
    den = math.sqrt((c + d + tx) * (c + d + ty))
    return (c - d) / den if den else float("nan")


def wilson_manual(k, n):
    if n == 0:
        return [None, None]
    z = 1.959963984540054
    p = k / n
    den = 1 + z * z / n
    mid = (p + z * z / (2 * n)) / den
    half = z * math.sqrt(p * (1 - p) / n + z * z / (4 * n * n)) / den
    return [round(100 * (mid - half), 2), round(100 * (mid + half), 2)]


def near(a, b, tol=0.002):
    if a is None or b is None:
        return a is b
    return abs(float(a) - float(b)) <= tol


def to_int(s):
    return int(str(s).replace(",", "").strip())


def to_float(s):
    return float(str(s).replace(",", "").strip())


def main():
    assertions = []

    def check(name, cond, value=None, got=None):
        assertions.append({"name": name, "pass": bool(cond), "value": value, "got": got})

    res = jload(os.path.join(STAGE2, "results_stage2.json"))
    meta = jload(os.path.join(STAGE2, "build_meta.json"))
    causes = jload(os.path.join(CACHE, "noms_causes.json"))
    cause_label = {c["code"]: c["label"] for c in causes}

    # ---------- 0. panel and meta structure ------------------------------
    check("results_status_PASS", res["status"] == "PASS" and res["assertions_failed"] == 0, "PASS", res["status"])
    check("results_assertions_192", res["assertions_total"] == 192, 192, res["assertions_total"])
    check("meta_290_files", meta["inputs"]["n_files"] == 290, 290, meta["inputs"]["n_files"])
    check("meta_273_json_17_html", meta["inputs"]["n_json"] == 273 and meta["inputs"]["n_html"] == 17)
    # cache file count from disk
    disk_files = sorted(os.listdir(CACHE))
    check("disk_cache_290", len(disk_files) == 290, 290, len(disk_files))
    check("disk_cache_273_json_17_html",
          sum(1 for f in disk_files if f.endswith(".json")) == 273 and sum(1 for f in disk_files if f.endswith(".html")) == 17)
    # verify every fingerprint
    import hashlib
    fp_bad = 0
    for item in meta["inputs"]["fingerprints"]:
        p = os.path.join(CACHE, item["file"])
        h = hashlib.sha256(open(p, "rb").read()).hexdigest()
        if h != item["sha256"] or os.path.getsize(p) != item["bytes"]:
            fp_bad += 1
    check("cache_fingerprints_290_match", fp_bad == 0, 0, fp_bad)
    for fn in meta["panel_order"]:
        p = os.path.join(STAGE2, fn)
        h = hashlib.sha256(open(p, "rb").read()).hexdigest()
        check("panel_file_sha_" + fn, h == meta["panels"][fn]["sha256"] and len(open(p, encoding="utf-8-sig").read().splitlines()) - 1 == meta["panels"][fn]["rows"])

    with open(os.path.join(STAGE2, "pairs_2023_panel.csv"), encoding="utf-8-sig") as f:
        csv_pairs = list(csv.DictReader(f))
    with open(os.path.join(STAGE2, "cause_2023_panel.csv"), encoding="utf-8-sig") as f:
        csv_causes = list(csv.DictReader(f))
    with open(os.path.join(STAGE2, "denominators_2023_panel.csv"), encoding="utf-8-sig") as f:
        csv_den = list(csv.DictReader(f))
    with open(os.path.join(STAGE2, "year_selected_2020_2023.csv"), encoding="utf-8-sig") as f:
        csv_year = list(csv.DictReader(f))
    with open(os.path.join(STAGE2, "all_aggregate_rates_2023.csv"), encoding="utf-8-sig") as f:
        csv_agg = list(csv.DictReader(f))
    check("pairs_csv_1421", len(csv_pairs) == 1421, 1421, len(csv_pairs))
    check("cause_csv_74", len(csv_causes) == 74, 74, len(csv_causes))
    check("den_csv_45", len(csv_den) == 45, 45, len(csv_den))
    check("year_csv_30", len(csv_year) == 30, 30, len(csv_year))
    check("agg_csv_38", len(csv_agg) == 38, 38, len(csv_agg))
    csv_index = {(r["layer"], r["cause_code"], r["group"]): r for r in csv_pairs}

    # ---------- 1. pair-level and cause-level recomputation --------------
    recomputed_causes = {"occupation": [], "industry": []}
    n_pair_checks = 0
    for T, layer in [("O", "occupation"), ("I", "industry")]:
        all_lab = ALLLAB[T]
        for c in causes:
            code = c["code"]
            P = jseries(os.path.join(CACHE, "noms_%s_pmr_%s_2023.json" % (T, code)))
            R = jseries(os.path.join(CACHE, "noms_%s_rate_%s_2023.json" % (T, code)))
            ks = sorted([k for k in P if k in R and k not in BLOCK])
            if len(ks) < 8:
                continue
            allr = R.get(all_lab)
            pv = [P[k][0] for k in ks]; rv = [R[k][0] for k in ks]
            rho = rho_manual(pv, rv); tau = tau_manual(pv, rv)
            op = sorted(ks, key=lambda k: (-P[k][0], k))
            orr = sorted(ks, key=lambda k: (-R[k][0], k))
            pr = {k: i + 1 for i, k in enumerate(op)}
            rr = {k: i + 1 for i, k in enumerate(orr)}
            top5 = len(set(op[:5]) & set(orr[:5])); top10 = len(set(op[:10]) & set(orr[:10]))
            nph = nrh = ndisc = 0
            dirc = defaultdict(int)
            for k in ks:
                pvv, plo, phi = P[k]; rvv, rlo, rhi = R[k]
                ph = plo is not None and plo > 100
                rh = allr is not None and rlo is not None and rlo > allr[0]
                pmr_rw = None if pvv == 0 or plo is None or phi is None else (phi - plo) / pvv
                rate_rw = None if rvv == 0 or rlo is None or rhi is None else (rhi - rlo) / rvv
                nph += int(ph); nrh += int(rh); ndisc += int(ph != rh)
                dr = "both_high" if (ph and rh) else "pmr_only_high" if ph else "rate_only_high" if rh else "neither"
                dirc[dr] += 1
                row = csv_index.get((layer, code, k))
                ok = row is not None and near(row["pmr"], pvv) and near(row["rate"], rvv) \
                    and int(row["pmr_rank"]) == pr[k] and int(row["rate_rank"]) == rr[k] \
                    and (row["pmr_high"] == "True") == ph and (row["rate_high"] == "True") == rh \
                    and (row["discordant"] == "True") == (ph != rh) and row["direction"] == dr \
                    and near(row["pmr_rel_width"], pmr_rw, 0.002) and near(row["rate_rel_width"], rate_rw, 0.002) \
                    and (row["is_leaf_cause"] == "True") == (code not in GROUPS)
                # condition death >= 50 flag consistency where present
                if row["condition_deaths"] != "":
                    ok = ok and row["condition_deaths_ge50"] == ("True" if int(row["condition_deaths"]) >= 50 else "False")
                check("pair_%s_%s_%s" % (layer, code, k), ok)
                n_pair_checks += 1
                # alternative ref for industry
                if T == "I":
                    RO = jseries(os.path.join(CACHE, "noms_O_rate_%s_2023.json" % code))
                    if "All Occupations" in RO and rlo is not None:
                        alt = rlo > RO["All Occupations"][0]
                        check("pair_altref_%s_%s_%s" % (layer, code, k), (row["rate_high_alt_ref"] == "True") == alt)
                        n_pair_checks += 1
            rec = {
                "layer": layer, "cause_code": code, "n": len(ks), "rho": round(rho, 3), "tau": round(tau, 3),
                "top5": top5, "top10": top10, "pmr_high": nph, "rate_high": nrh, "discordant": ndisc,
                "discordant_pct": round(100.0 * ndisc / len(ks), 2),
                "max_pmr_group": op[0], "max_pmr_value": P[op[0]][0],
                "max_rate_group": orr[0], "max_rate_value": R[orr[0]][0],
                "dir": dict(dirc),
            }
            recomputed_causes[layer].append(rec)
            crows = [x for x in csv_causes if x["layer"] == layer and x["cause_code"] == code]
            crow = crows[0] if crows else None
            okc = crow is not None and int(crow["n_groups"]) == len(ks) and near(crow["spearman_rho"], rho) \
                and near(crow["kendall_tau"], tau) and int(crow["top5_overlap"]) == top5 \
                and int(crow["top10_overlap"]) == top10 and int(crow["n_pmr_high"]) == nph \
                and int(crow["n_rate_high"]) == nrh and int(crow["n_discordant"]) == ndisc \
                and crow["max_pmr_group"] == op[0] and crow["max_rate_group"] == orr[0]
            check("cause_%s_%s" % (layer, code), okc)
            res_cause = next(x for x in res["main_results"][layer]["cause_rows"] if x["cause_code"] == code)
            check("cause_result_%s_%s" % (layer, code),
                  near(res_cause["spearman_rho"], rho) and near(res_cause["kendall_tau"], tau)
                  and res_cause["n_groups"] == len(ks) and res_cause["n_discordant"] == ndisc
                  and res_cause["n_pmr_high"] == nph and res_cause["n_rate_high"] == nrh)
            check("cause_dir_%s_%s" % (layer, code),
                  res_cause["both_high"] == dirc["both_high"] and res_cause["pmr_only_high"] == dirc["pmr_only_high"]
                  and res_cause["rate_only_high"] == dirc["rate_only_high"] and res_cause["neither"] == dirc["neither"])

    check("recomputed_causes_37_both", len(recomputed_causes["occupation"]) == 37 and len(recomputed_causes["industry"]) == 37)
    check("pair_assertions_gt_1400", n_pair_checks >= 1421, ">=1421", n_pair_checks)

    # ---------- 2. main summary recomputation -----------------------------
    for layer in ["occupation", "industry"]:
        recs = recomputed_causes[layer]
        pr = [r for r in csv_pairs if r["layer"] == layer]
        n = sum(r["n"] for r in recs)
        disc = sum(r["discordant"] for r in recs)
        pmrh = sum(r["pmr_high"] for r in recs)
        rateh = sum(r["rate_high"] for r in recs)
        mr = res["main_results"][layer]
        check("main_%s_n_pairs" % layer, mr["n_pairs"] == n == len(pr), len(pr), mr["n_pairs"])
        check("main_%s_disc" % layer, mr["n_discordant"] == disc, disc, mr["n_discordant"])
        check("main_%s_pct" % layer, near(mr["discordant_pct"], 100.0 * disc / n, 0.01), round(100.0 * disc / n, 2), mr["discordant_pct"])
        check("main_%s_wilson" % layer, mr["discordant_wilson"] == wilson_manual(disc, n), wilson_manual(disc, n), mr["discordant_wilson"])
        check("main_%s_pmr_high" % layer, mr["n_pmr_high"] == pmrh, pmrh, mr["n_pmr_high"])
        check("main_%s_rate_high" % layer, mr["n_rate_high"] == rateh, rateh, mr["n_rate_high"])
        dirsum = {k: sum(r["dir"].get(k, 0) for r in recs) for k in ["both_high", "pmr_only_high", "rate_only_high", "neither"]}
        check("main_%s_direction" % layer, mr["direction"] == dirsum, dirsum, mr["direction"])
        rhos = sorted(r["rho"] for r in recs)
        med = rhos[len(rhos) // 2] if len(rhos) % 2 else (rhos[len(rhos) // 2 - 1] + rhos[len(rhos) // 2]) / 2.0
        check("main_%s_rho_median" % layer, near(mr["rho_median"], med, 0.002), med, mr["rho_median"])
        check("main_%s_rho_minmax" % layer, near(mr["rho_min"], min(r["rho"] for r in recs)) and near(mr["rho_max"], max(r["rho"] for r in recs)))
        check("main_%s_rho_negative" % layer, mr["rho_negative"] == sum(1 for x in rhos if x < 0))
        check("main_%s_rho_lt05" % layer, mr["rho_lt_0_5"] == sum(1 for x in rhos if x < 0.5))
        check("main_%s_rho_ge07" % layer, mr["rho_ge_0_7"] == sum(1 for x in rhos if x >= 0.7))
        check("main_%s_top5_mean" % layer, near(mr["top5_overlap_mean"], sum(r["top5"] for r in recs) / len(recs), 0.01), round(sum(r["top5"] for r in recs) / len(recs), 2), mr["top5_overlap_mean"])
        check("main_%s_top10_mean" % layer, near(mr["top10_overlap_mean"], sum(r["top10"] for r in recs) / len(recs), 0.01), round(sum(r["top10"] for r in recs) / len(recs), 2), mr["top10_overlap_mean"])
        # bootstrap median CI assertion bounds exist and bracket median
        ci = mr["rho_median_bootstrap_ci"]
        check("main_%s_boot_ci_brackets" % layer, ci[0] <= mr["rho_median"] <= ci[1], mr["rho_median"], ci)

    # ---------- 3. sensitivity recomputation ------------------------------
    for T, layer in [("O", "occupation"), ("I", "industry")]:
        for nm, pfun, rfun in [
            ("A_primary", lambda p: p[1] is not None and p[1] > 100, lambda r, a: a is not None and r[1] is not None and r[1] > a[0]),
            ("B_strictCI", lambda p: p[1] is not None and p[1] > 100, lambda r, a: a is not None and r[1] is not None and a[2] is not None and r[1] > a[2]),
            ("C_point", lambda p: p[0] > 100, lambda r, a: a is not None and r[0] > a[0]),
            ("D_pmrCI_ratePoint", lambda p: p[1] is not None and p[1] > 100, lambda r, a: a is not None and r[0] > a[0]),
            ("E_pmrPoint_rateCI", lambda p: p[0] > 100, lambda r, a: a is not None and r[1] is not None and r[1] > a[0]),
        ]:
            n = ph = rh = d = 0
            for c in causes:
                code = c["code"]
                P = jseries(os.path.join(CACHE, "noms_%s_pmr_%s_2023.json" % (T, code)))
                R = jseries(os.path.join(CACHE, "noms_%s_rate_%s_2023.json" % (T, code)))
                a = R.get(ALLLAB[T])
                ks = [k for k in P if k in R and k not in BLOCK]
                if len(ks) < 8:
                    continue
                for k in ks:
                    n += 1
                    ph += int(pfun(P[k])); rh += int(rfun(R[k], a)); d += int(pfun(P[k]) != rfun(R[k], a))
            got = res["sensitivity"][layer][nm]
            check("sens_%s_%s" % (layer, nm), got["pairs"] == n and got["pmr_high"] == ph and got["rate_high"] == rh and got["discordant"] == d, {"n": n, "d": d}, got)
        if T == "I":
            n = ph = rh = d = 0
            for c in causes:
                code = c["code"]
                P = jseries(os.path.join(CACHE, "noms_I_pmr_%s_2023.json" % code))
                R = jseries(os.path.join(CACHE, "noms_I_rate_%s_2023.json" % code))
                RO = jseries(os.path.join(CACHE, "noms_O_rate_%s_2023.json" % code))
                a = RO.get("All Occupations")
                ks = [k for k in P if k in R and k not in BLOCK]
                if len(ks) < 8:
                    continue
                for k in ks:
                    n += 1
                    phv = P[k][1] is not None and P[k][1] > 100
                    rhv = a is not None and R[k][1] is not None and R[k][1] > a[0]
                    ph += int(phv); rh += int(rhv); d += int(phv != rhv)
            got = res["sensitivity"]["industry"]["F_alt_reference_all_occupations"]
            check("sens_ind_altref", got["pairs"] == n and got["pmr_high"] == ph and got["rate_high"] == rh and got["discordant"] == d, {"n": n, "d": d}, got)

    # ---------- 4. examples recomputation -----------------------------------
    for layer, code, grp, exp in [
        ("occupation", "020", "Computer and Mathematical", {"pmr": 170, "pmr_rank": 2, "rate": 40.4, "rate_rank": 7}),
        ("occupation", "020", "Architecture and Engineering", {"pmr": 170, "pmr_rank": 1, "rate": 82.4, "rate_rank": 4}),
        ("occupation", "020", "Construction and Extraction", {"pmr": 115, "pmr_rank": 11, "rate": 105.3, "rate_rank": 1}),
        ("occupation", "020", "Installation, Maintenance, and Repair", {"pmr": 133, "pmr_rank": 6, "rate": 104.2, "rate_rank": 2}),
        ("occupation", "021", "Legal", {"pmr": 115, "pmr_rank": 1, "rate": 493.5, "rate_rank": 22}),
        ("occupation", "040", "Installation, Maintenance, and Repair", {"pmr": 88, "pmr_rank": 21, "rate": 1951.9, "rate_rank": 3}),
        ("industry", "027", "Real Estate, Rental, and Leasing", {"pmr": 113, "pmr_rank": 3, "rate": 38.4, "rate_rank": 17}),
        ("industry", "020", "Mining", {"pmr": 131, "pmr_rank": 3, "rate": 112.0, "rate_rank": 1}),
        ("industry", "020", "Utilities", {"pmr": 149, "pmr_rank": 1, "rate": 100.6, "rate_rank": 2}),
        ("industry", "020", "Construction", {"pmr": 112, "pmr_rank": 8, "rate": 80.9, "rate_rank": 3}),
    ]:
        r = csv_index[(layer, code, grp)]
        ok = all(near(r[k], v, 0.01) for k, v in exp.items())
        # find in results examples
        name = {("occupation", "020"): "suicide_occupation", ("occupation", "021"): "neoplasm_occupation",
                ("occupation", "040"): "other_diseases_occupation", ("industry", "027"): "colorectal_industry",
                ("industry", "020"): "suicide_industry"}[(layer, code)]
        got = res["examples"][name]["groups"][grp]
        ok2 = all(near(got[k], v, 0.01) for k, v in exp.items())
        check("example_%s_%s_%s" % (layer, code, grp), ok and ok2)

    # ---------- 5. denominators and mechanism ------------------------------
    o_pmr = html_table(os.path.join(CACHE, "noms_pmr_020_2023.html"))
    o_rate = html_table(os.path.join(CACHE, "noms_rate_020_2023.html"))
    i_pmr = html_table(os.path.join(CACHE, "noms_I_pmr_020_2023.html"))
    i_rate = html_table(os.path.join(CACHE, "noms_I_rate_020_2023.html"))
    check("html_rows_24_23_21_20", (len(o_pmr), len(o_rate), len(i_pmr), len(i_rate)) == (24, 23, 21, 20))
    check("html_suicide_occ_all_38689_35_5", to_int(o_rate[0][2]) == 38689 and to_float(o_rate[0][3]) == 35.5 and to_int(o_rate[0][1]) == 166316260)
    check("html_suicide_ind_all_38356_35_4", to_int(i_rate[0][2]) == 38356 and to_float(i_rate[0][3]) == 35.4 and to_int(i_rate[0][1]) == 257699707)
    check("html_occ_pmr_total_2368072", sum(to_int(r[1]) for r in o_pmr) == 2368072)
    check("html_ind_pmr_total_2116628", sum(to_int(r[1]) for r in i_pmr) == 2116628)
    check("html_ind_pop_gap_91383454", to_int(i_rate[0][1]) - sum(to_int(r[1]) for r in i_rate[1:]) == 91383454)
    check("html_ind_group_pop_166316253", sum(to_int(r[1]) for r in i_rate[1:]) == 166316253)
    check("html_ind_military_979", next(to_int(r[2]) for r in i_pmr if r[0] == "NIOSH NCHS Military") == 979)
    # recompute denominator rows and compare
    o_pmr_d = {r[0]: r for r in o_pmr}; o_rate_d = {r[0]: r for r in o_rate}
    i_pmr_d = {r[0]: r for r in i_pmr}; i_rate_d = {r[0]: r for r in i_rate}
    o_all_total = sum(to_int(r[1]) for r in o_pmr)
    o_all_pop = to_int(o_rate[0][1]); o_all_crude = o_all_total / o_all_pop * 100000.0
    for row in csv_den:
        g = row["group"]
        if row["layer"] == "occupation":
            tot = to_int(o_pmr_d[g][1]); cond = to_int(o_pmr_d[g][2])
            ok = to_int(row["total_deaths_2023"]) == tot and to_int(row["condition_deaths_020"]) == cond \
                and near(row["published_pmr_020"], to_float(o_pmr_d[g][3]), 0.01)
            if g in o_rate_d:
                pop = to_int(o_rate_d[g][1]); rate = to_float(o_rate_d[g][3]); crude = tot / pop * 100000.0
                ok = ok and to_int(row["population"]) == pop and near(row["crude_all_cause_per_100k"], crude, 0.06) \
                    and near(row["published_rate_020"], rate, 0.01) \
                    and near(row["implied_factor"], (to_float(o_pmr_d[g][3]) / 100.0) / (rate / to_float(o_rate[0][3])), 0.002) \
                    and near(row["expected_allcause_ratio"], o_all_crude / crude, 0.002) \
                    and near(row["crude_pmr_020_from_counts"], (cond / tot) / (to_int(o_rate[0][2]) / o_all_total) * 100.0, 0.06)
            check("den_%s_%s" % (row["layer"], g), ok)
        else:
            tot = to_int(i_pmr_d[g][1]); cond = to_int(i_pmr_d[g][2])
            ok = to_int(row["total_deaths_2023"]) == tot and to_int(row["condition_deaths_020"]) == cond \
                and near(row["published_pmr_020"], to_float(i_pmr_d[g][3]), 0.01)
            if g in i_rate_d:
                pop = to_int(i_rate_d[g][1]); rate = to_float(i_rate_d[g][3]); crude = tot / pop * 100000.0
                i_civ = sum(to_int(r[1]) for r in i_pmr) - to_int(next(r for r in i_pmr if r[0] == "NIOSH NCHS Military")[1])
                i_ref = i_civ / sum(to_int(r[1]) for r in i_rate[1:]) * 100000.0
                ok = ok and to_int(row["population"]) == pop and near(row["crude_all_cause_per_100k"], crude, 0.06) \
                    and near(row["published_rate_020"], rate, 0.01) \
                    and near(row["implied_factor"], (to_float(i_pmr_d[g][3]) / 100.0) / (rate / to_float(i_rate[0][3])), 0.002) \
                    and near(row["expected_allcause_ratio"], i_ref / crude, 0.002) \
                    and near(row["crude_pmr_020_from_counts"], (cond / tot) / (to_int(i_rate[0][2]) / sum(to_int(r[1]) for r in i_pmr)) * 100.0, 0.06)
            check("den_%s_%s" % (row["layer"], g), ok)
    # mechanism values
    for layer, table_p, table_r, key in [
        ("occupation", "noms_pmr_020_2023.html", "noms_rate_020_2023.html", "occupation_suicide_020"),
        ("occupation", "noms_pmr_021_2023.html", "noms_rate_021_2023.html", "occupation_neoplasm_021"),
        ("occupation", "noms_pmr_040_2023.html", "noms_rate_040_2023.html", "occupation_other_040"),
    ]:
        pt = html_table(os.path.join(CACHE, table_p)); rt = html_table(os.path.join(CACHE, table_r))
        pd = {r[0]: r for r in pt}; rd = {r[0]: r for r in rt}
        all_tot = sum(to_int(r[1]) for r in pt); all_crude = all_tot / to_int(rt[0][1]) * 1e5
        xs = []; ys = []
        for g in pd:
            if g in rd and g != "All Occupations":
                crude = to_int(pd[g][1]) / to_int(rd[g][1]) * 1e5
                xs.append(math.log((to_float(pd[g][3]) / 100.0) / (to_float(rd[g][3]) / to_float(rt[0][3]))))
                ys.append(math.log(all_crude / crude))
        got = res["mechanism"][key]
        check("mech_%s_rho" % key, near(got["spearman_log_implied_vs_allcause_ratio"], rho_manual(xs, ys), 0.002),
              round(rho_manual(xs, ys), 3), got["spearman_log_implied_vs_allcause_ratio"])
        check("mech_%s_n" % key, got["n_groups"] == len(xs), len(xs), got["n_groups"])
    # industry mechanism via CSV rows (recomputed from raw above)
    i_pmr_rows_raw = html_table(os.path.join(CACHE, "noms_I_pmr_020_2023.html"))
    i_rate_rows_raw = html_table(os.path.join(CACHE, "noms_I_rate_020_2023.html"))
    i_pd = {r[0]: r for r in i_pmr_rows_raw}; i_rd = {r[0]: r for r in i_rate_rows_raw}
    civ = sum(to_int(r[1]) for r in i_pmr_rows_raw) - to_int(next(r for r in i_pmr_rows_raw if r[0] == "NIOSH NCHS Military")[1])
    ref = civ / sum(to_int(r[1]) for r in i_rate_rows_raw[1:]) * 1e5
    xs = []; ys = []
    for g in i_pd:
        if g in i_rd:
            crude = to_int(i_pd[g][1]) / to_int(i_rd[g][1]) * 1e5
            xs.append(math.log((to_float(i_pd[g][3]) / 100.0) / (to_float(i_rd[g][3]) / to_float(i_rate_rows_raw[0][3]))))
            ys.append(math.log(ref / crude))
    got = res["mechanism"]["industry_suicide_020"]
    check("mech_ind_020_rho", near(got["spearman_log_implied_vs_allcause_ratio"], rho_manual(xs, ys), 0.002),
          round(rho_manual(xs, ys), 3), got["spearman_log_implied_vs_allcause_ratio"])
    check("mech_ind_020_n18", got["n_groups"] == 18 and len(xs) == 18)
    # crude vs published PMR
    oc_rows = [r for r in csv_den if r["layer"] == "occupation" and r["crude_pmr_020_from_counts"] != ""]
    cv = [float(r["crude_pmr_020_from_counts"]) for r in oc_rows]
    pv = [float(r["published_pmr_020"]) for r in oc_rows]
    got = res["mechanism"]["crude_pmr_vs_published_020_occupation"]
    check("mech_crude_pub_rho_0_559", near(got["spearman"], rho_manual(cv, pv), 0.002), round(rho_manual(cv, pv), 3), got["spearman"])
    check("mech_crude_pub_n22", got["n_groups"] == 22 == len(oc_rows))

    # ---------- 6. year panel and aggregate rates --------------------------
    for r in csv_year:
        code = r["cause_code"]; suf = "2020_2022" if r["period"].endswith("pooled") else r["period"]
        po = jseries(os.path.join(CACHE, "noms_O_pmr_%s_%s.json" % (code, suf)))
        ro = jseries(os.path.join(CACHE, "noms_O_rate_%s_%s.json" % (code, suf)))
        pi = jseries(os.path.join(CACHE, "noms_I_pmr_%s_%s.json" % (code, suf)))
        ri = jseries(os.path.join(CACHE, "noms_I_rate_%s_%s.json" % (code, suf)))
        ok = int(r["O_pmr_groups"]) == len(po) and int(r["O_rate_groups"]) == len(ro) \
            and int(r["I_pmr_groups"]) == len(pi) and int(r["I_rate_groups"]) == len(ri)
        if "All Occupations" in ro:
            ok = ok and near(r["O_all_rate"], ro["All Occupations"][0], 0.01)
        if "All Industries" in ri:
            ok = ok and near(r["I_all_rate"], ri["All Industries"][0], 0.01)
        check("year_%s_%s" % (code, r["period"]), ok)
    # pooled rate empty for all six
    for code in ["007", "045", "020", "002", "033", "039"]:
        check("year_pooled_rate_empty_%s" % code,
              len(jseries(os.path.join(CACHE, "noms_O_rate_%s_2020_2022.json" % code))) == 0
              and len(jseries(os.path.join(CACHE, "noms_I_rate_%s_2020_2022.json" % code))) == 0)
    # aggregate rates
    for r in csv_agg:
        code = r["cause_code"]
        RO = jseries(os.path.join(CACHE, "noms_O_rate_%s_2023.json" % code))
        RI = jseries(os.path.join(CACHE, "noms_I_rate_%s_2023.json" % code))
        ao, ai = RO.get("All Occupations"), RI.get("All Industries")
        ok = ao is not None and ai is not None and near(r["all_occupations_rate"], ao[0], 0.01) and near(r["all_industries_rate"], ai[0], 0.01) \
            and near(r["abs_diff"], abs(ao[0] - ai[0]), 0.01)
        check("agg_%s" % code, ok)
    agg_diffs = sorted(abs(float(r["abs_diff"])) for r in csv_agg)
    check("agg_median_0_3", agg_diffs[len(agg_diffs) // 2 - 1] == 0.3 or agg_diffs[len(agg_diffs) // 2] == 0.3, 0.3, agg_diffs[18:20])
    check("agg_max_6_1", agg_diffs[-1] == 6.1, 6.1, agg_diffs[-1])
    check("agg_ci_overlap_36", sum(1 for r in csv_agg if r["ci_overlap"] == "True") == 36, 36, sum(1 for r in csv_agg if r["ci_overlap"] == "True"))

    # ---------- 7. robustness recomputation --------------------------------
    # leaf-only
    for T, layer in [("O", "occupation"), ("I", "industry")]:
        n = d = pmrh = rateh = 0
        rhos = []
        for c in causes:
            code = c["code"]
            if code in GROUPS:
                continue
            P = jseries(os.path.join(CACHE, "noms_%s_pmr_%s_2023.json" % (T, code)))
            R = jseries(os.path.join(CACHE, "noms_%s_rate_%s_2023.json" % (T, code)))
            a = R.get(ALLLAB[T])
            ks = sorted([k for k in P if k in R and k not in BLOCK])
            if len(ks) < 8:
                continue
            pv = [P[k][0] for k in ks]; rv = [R[k][0] for k in ks]
            rhos.append(round(rho_manual(pv, rv), 3))
            for k in ks:
                ph = P[k][1] is not None and P[k][1] > 100
                rh = a is not None and R[k][1] is not None and R[k][1] > a[0]
                n += 1; pmrh += int(ph); rateh += int(rh); d += int(ph != rh)
        got = res["robustness"]["R3_leaf_only"][layer]
        check("rob_leaf_%s_counts" % layer, got["n_causes"] == len(rhos) == 34 and got["n_pairs"] == n and got["n_discordant"] == d and got["n_pmr_high"] == pmrh and got["n_rate_high"] == rateh,
              {"n": n, "d": d}, got["n_pairs"])
        rhos_sorted = sorted(rhos)
        med = rhos_sorted[len(rhos_sorted) // 2] if len(rhos_sorted) % 2 else (rhos_sorted[len(rhos_sorted) // 2 - 1] + rhos_sorted[len(rhos_sorted) // 2]) / 2.0
        check("rob_leaf_%s_rho_median" % layer, near(got["rho_median"], med, 0.002), med, got["rho_median"])
    # R4 high-info recomputed
    for T, layer in [("O", "occupation"), ("I", "industry")]:
        pr = [r for r in csv_pairs if r["layer"] == layer]
        for key in ["high_info_rate_lt50", "high_info_pmr_lt50", "high_info_both_lt50"]:
            sub = [r for r in pr if r[key] == "True"]
            d = sum(1 for r in sub if r["discordant"] == "True")
            got = res["robustness"]["R4_high_info"][layer][key]
            check("rob_highinfo_%s_%s" % (layer, key), got["n_pairs"] == len(sub) and got["n_discordant"] == d,
                  {"n": len(sub), "d": d}, got)
    # condition deaths >= 50 recomputed from HTML count tables
    cond_map = {}
    for code, fn in [("020", "noms_pmr_020_2023.html"), ("021", "noms_pmr_021_2023.html"), ("040", "noms_pmr_040_2023.html")]:
        for row in html_table(os.path.join(CACHE, fn)):
            cond_map[("occupation", code, row[0])] = to_int(row[2])
    for row in html_table(os.path.join(CACHE, "noms_I_pmr_020_2023.html")):
        cond_map[("industry", "020", row[0])] = to_int(row[2])
    for layer in ["occupation", "industry"]:
        sub = [r for r in csv_pairs if r["layer"] == layer and r["condition_deaths"] != "" and int(r["condition_deaths"]) >= 50]
        ok = all(int(r["condition_deaths"]) == cond_map[(layer, r["cause_code"], r["group"])] for r in csv_pairs if r["layer"] == layer and r["condition_deaths"] != "")
        d = sum(1 for r in sub if r["discordant"] == "True")
        got = res["robustness"]["R4_high_info"][layer]["condition_deaths_ge50"]
        check("rob_cond50_%s_match_html" % layer, ok)
        check("rob_cond50_%s_counts" % layer, got["n_pairs"] == len(sub) and got["n_discordant"] == d, {"n": len(sub), "d": d}, got)
    # R5 matched 18 recompute
    matched18 = [r for r in csv_den if r["layer"] == "industry" and r["has_rate_counterpart"] == "True"]
    pop18 = sum(to_int(r["population"]) for r in matched18)
    tot18 = sum(to_int(r["total_deaths_2023"]) for r in matched18)
    got5 = res["robustness"]["R5_industry_crude_reference"]
    check("rob_R5_18_pop_tot", got5["matched18_pop_sum"] == pop18 == 158781762 and got5["matched18_total_deaths"] == tot18 == 2016170, {"pop": pop18, "tot": tot18}, got5)
    # R7 recompute
    check("rob_R7_stats", res["robustness"]["R7_aggregate_rate_equivalence"]["n_causes"] == len(csv_agg)
          and res["robustness"]["R7_aggregate_rate_equivalence"]["ci_overlap_count"] == 36)
    # special-groups recompute
    sp = res["robustness"]["R2_special_groups"]
    check("rob_R2_pmr_only_counts", len(sp["occupation"]["pmr_only"]) == 2 and len(sp["industry"]["pmr_only"]) == 3)
    check("rob_R2_primary_no_special", sp["primary_pairs_with_special_groups"] == 0)

    # ---------- 8. external validation refetch -----------------------------
    rf_path = os.path.join(STAGE2, "refetch_spotcheck.json")
    check("refetch_file_exists", os.path.exists(rf_path))
    if os.path.exists(rf_path):
        rf = jload(rf_path)
        check("refetch_6_equal", rf["queries_total"] == 6 and rf["queries_fetch_ok"] == 6 and rf["queries_series_equal"] == 6 and rf["all_equal"] is True, None, {k: rf[k] for k in ["queries_total", "queries_fetch_ok", "queries_series_equal"]})
        check("refetch_results_all_equal", all(r["series_equal"] for r in rf["results"]))
    # stage-1 cross-check files present
    s1 = jload(os.path.join(ROOT, "论文流水线", "阶段1-B-职业死亡测量审计", "stage1_noms_analysis.json"))
    check("stage1_analysis_matches_image", s1["divergence_2023"]["occupation"]["n_discordant"] == 221 and s1["divergence_2023"]["industry"]["n_discordant"] == 171)
    check("stage1_briefing_top5_discrepancy_documented",
          res["main_results"]["industry"]["top5_overlap_mean"] == 2.14 and s1["divergence_2023"]["industry"]["top5_overlap_mean"] == 2.14)

    # ---------- write --------------------------------------------------------
    failed = [a for a in assertions if not a["pass"]]
    out = {
        "task": "B-21",
        "stage": 2,
        "candidate": "美国 NOMS 2020-2023 职业死亡 PMR 与年龄调整死亡率分歧测量审计",
        "access_date": "2026-12-27",
        "method": "independent re-parse of frozen cache with HTMLParser table extraction, manual rank correlation, manual Kendall tau-b, manual Wilson interval; no import of build or analysis modules",
        "assertions_total": len(assertions),
        "assertions_failed": len(failed),
        "pair_level_checks": n_pair_checks,
        "status": "PASS" if not failed else "FAIL",
        "assertions": assertions,
    }
    out_path = os.path.join(STAGE2, "verify_stage2_result.json")
    with open(out_path, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
    print("wrote", out_path)
    print("assertions:", len(assertions), "failed:", len(failed), "pair checks:", n_pair_checks)
    if failed:
        for a in failed:
            print("FAILED:", a)
        raise SystemExit(1)


if __name__ == "__main__":
    main()
