# -*- coding: utf-8 -*-
"""R-05 外部独立对照：NOMS 2023 All Occupations age-adjusted rate 对 NCHS 2023 national age-adjusted rate.

数据源：
- NOMS 2023 派生面板（阶段 2 冻结）：阶段2-B-职业死亡测量审计/all_aggregate_rates_2023.csv、cause_2023_panel.csv
- NCHS "Deaths: Final Data for 2023" (NVSR 75(8), 2026-11-12) Table 5 网页 HTML，
  2026-12-30 自 NCBI Bookshelf NBK626273 抓取，SHA-256 17e7c38f...
本脚本从原始 HTML 重新解析 2023 年年龄调整死亡率，逐值断言后计算比值与相关，输出 JSON 与 Supplementary Table A9。
"""
import csv, json, math, re, hashlib
from pathlib import Path
from bs4 import BeautifulSoup

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
S2 = ROOT / "阶段2-B-职业死亡测量审计"
R05 = ROOT / "_src" / "round020_noms" / "retreat_r05"
EXT = R05 / "external"
OUTDIR = ROOT / "阶段3-B-职业死亡测量审计"

H_HTML = EXT / "nchs_2023_table5_age_adjusted.html"
sha = hashlib.sha256(H_HTML.read_bytes()).hexdigest()
assert sha.upper() == "17E7C38F5EF46BCC01E3A1E388E8E7648B7200D7143B7FF1FDD5024CEDB5353D", sha

# 1. parse NCHS Table 5 (2023 age-adjusted rates; last column)
html = H_HTML.read_bytes().decode("utf-8", errors="replace")
soup = BeautifulSoup(html, "html.parser")
tb = soup.find("table")
rows = []
cause = None
for tr in tb.find_all("tr"):
    cells = [re.sub(r"\s+", " ", td.get_text(" ", strip=True)) for td in tr.find_all(["th", "td"])]
    if not cells:
        continue
    if len(cells) >= 14 and cells[0] == "2023":
        rows.append((cause, cells[1], cells[13], len(cells)))
    else:
        joined = " ".join(c for c in cells if c).strip()
        if joined and not re.fullmatch(r"(19|20)\d\d", cells[0]):
            cause = joined

nchs = {}
for c, crude, ageadj, n in rows:
    key = re.sub(r"[^A-Za-z0-9\-]+$", "", c.split(" (")[0].strip()).strip()
    nchs[key] = {"crude_all_ages": float(crude.replace(",", "")), "age_adjusted": float(ageadj.replace(",", ""))}
# assertions against the NCHS table as read from the source page
EXPECT = {
    "All causes": (922.9, 750.5),
    "Diseases of heart": (203.3, 162.1),
    "Malignant neoplasms": (183.1, 141.8),
    "Accidents": (66.5, 62.3),
    "Cerebrovascular diseases": (48.6, 39.0),
    "Chronic lower respiratory diseases": (43.4, 33.4),
    "Alzheimer disease": (34.0, 27.7),
    "Diabetes mellitus": (28.4, 22.4),
    "Nephritis, nephrotic syndrome and nephrosis": (16.5, 13.1),
    "Chronic liver disease and cirrhosis": (15.6, 13.0),
    "COVID-19": (14.9, 11.9),
    "Intentional self-harm": (14.7, 14.1),
    "Influenza and pneumonia": (13.5, 10.9),
    "Essential hypertension and hypertensive renal disease": (12.7, 10.1),
    "Drug-induced causes": (32.6, 32.4),
}
for k, (cr, ar) in EXPECT.items():
    assert k in nchs, f"missing NCHS row {k}"
    assert abs(nchs[k]["crude_all_ages"] - cr) < 1e-9, (k, nchs[k])
    assert abs(nchs[k]["age_adjusted"] - ar) < 1e-9, (k, nchs[k])

# 2. NOMS aggregate rates 2023
agg = {}
with open(S2 / "all_aggregate_rates_2023.csv", encoding="utf-8-sig") as f:
    for row in csv.DictReader(f):
        agg[row["cause_code"]] = row

panel = {}
with open(S2 / "cause_2023_panel.csv", encoding="utf-8-sig") as f:
    for row in csv.DictReader(f):
        panel[(row["layer"], row["cause_code"])] = row

TOP = ["001", "002", "004", "005", "006", "007", "008", "009", "018", "019", "020",
       "021", "033", "034", "035", "036", "038", "039", "040", "041", "045"]
assert all(c in agg for c in TOP)
top_sum = round(sum(float(agg[c]["all_occupations_rate"]) for c in TOP), 1)
assert top_sum == 4628.8, top_sum

# 3. matched 12 single causes
MATCH = [
    ("001", "Alzheimer disease"),
    ("004", "Chronic liver disease and cirrhosis"),
    ("005", "Chronic lower respiratory diseases"),
    ("007", "COVID-19"),
    ("008", "Diabetes mellitus"),
    ("010", "Diseases of heart"),
    ("014", "Essential hypertension and hypertensive renal disease"),
    ("015", "Cerebrovascular diseases"),
    ("019", "Influenza and pneumonia"),
    ("020", "Intentional self-harm"),
    ("021", "Malignant neoplasms"),
    ("034", "Nephritis, nephrotic syndrome and nephrosis"),
]
matched = []
for code, nchs_name in MATCH:
    noms_rate = float(agg[code]["all_occupations_rate"])
    ar = nchs[nchs_name]["age_adjusted"]
    ratio = round(noms_rate / ar, 2)
    po, pi = panel[("occupation", code)], panel[("industry", code)]
    matched.append({
        "noms_code": code,
        "noms_cause": agg[code]["cause_label"],
        "nchs_cause": nchs_name,
        "noms_all_occupations_rate": noms_rate,
        "nchs_age_adjusted_rate": ar,
        "ratio": ratio,
        "occupation_discordant_pct": float(po["discordant_pct"]),
        "industry_discordant_pct": float(pi["discordant_pct"]),
    })
ratios = sorted(m["ratio"] for m in matched)
assert len(ratios) == 12
median_ratio = round((ratios[5] + ratios[6]) / 2, 2)
assert median_ratio == 6.64, median_ratio
assert min(ratios) == 2.52 and max(ratios) == 7.57
# ten chronic/other causes other than liver and suicide: ratios 6.16 to 7.57
other10 = [r for r in ratios if r > 5]
assert len(other10) == 10 and min(other10) == 6.16 and max(other10) == 7.57

acc_noms = round(float(agg["033"]["all_occupations_rate"]) + float(agg["039"]["all_occupations_rate"]), 1)
assert acc_noms == 194.1
acc_ratio = round(acc_noms / nchs["Accidents"]["age_adjusted"], 2)
assert acc_ratio == 3.12
drug_ratio = round(float(agg["045"]["all_occupations_rate"]) / nchs["Drug-induced causes"]["age_adjusted"], 2)
assert drug_ratio == 1.42

all_cause_ratio = round(top_sum / nchs["All causes"]["age_adjusted"], 2)
assert all_cause_ratio == 6.17
crude_noms = round(2368072 / 166316260 * 100000, 1)
assert crude_noms == 1423.8
crude_ratio = round(crude_noms / nchs["All causes"]["crude_all_ages"], 2)
assert crude_ratio == 1.54

# 4. correlations
def pearson(x, y):
    mx, my = sum(x) / len(x), sum(y) / len(y)
    num = sum((a - mx) * (b - my) for a, b in zip(x, y))
    den = math.sqrt(sum((a - mx) ** 2 for a in x) * sum((b - my) ** 2 for b in y))
    return num / den

def rank(v):
    order = sorted(range(len(v)), key=lambda i: v[i])
    r = [0.0] * len(v)
    i = 0
    while i < len(order):
        j = i
        while j + 1 < len(order) and v[order[j + 1]] == v[order[i]]:
            j += 1
        avg = (i + j) / 2 + 1
        for k in range(i, j + 1):
            r[order[k]] = avg
        i = j + 1
    return r

def spearman(x, y):
    return pearson(rank(x), rank(y))

lx = [math.log(m["ratio"]) for m in matched]
yo = [m["occupation_discordant_pct"] for m in matched]
yi = [m["industry_discordant_pct"] for m in matched]
corr_occ = {"pearson": round(pearson(lx, yo), 3), "spearman": round(spearman(lx, yo), 3)}
corr_ind = {"pearson": round(pearson(lx, yi), 3), "spearman": round(spearman(lx, yi), 3)}
assert corr_occ == {"pearson": -0.106, "spearman": -0.303}, corr_occ
assert corr_ind == {"pearson": -0.097, "spearman": -0.157}, corr_ind

result = {
    "source": {
        "noms": "阶段2-B-职业死亡测量审计/all_aggregate_rates_2023.csv 与 cause_2023_panel.csv（阶段 2 冻结派生面板）",
        "nchs_report": "Kochanek KD, Murphy SL, Xu J, Arias E, Miniño AM. Deaths: final data for 2023. Natl Vital Stat Rep. 2026;75(8). doi:10.15620/cdc/252471",
        "nchs_table": "Table 5, Death rate by age, and age-adjusted death rate, for the 15 leading causes of death in 2023, dementia-related causes, drug-induced causes, alcohol-induced causes, and injury by firearms: United States, 1999-2023",
        "nchs_url": "https://www.ncbi.nlm.nih.gov/books/NBK626273/table/nvsr75-08.t10/",
        "nchs_html_sha256": sha,
        "accessed": "2026-12-30",
        "nchs_rate_standard": "per 100,000 U.S. standard population",
    },
    "all_cause": {
        "noms_top_level_21_sum": top_sum,
        "nchs_all_cause_age_adjusted": nchs["All causes"]["age_adjusted"],
        "ratio_age_adjusted": all_cause_ratio,
        "noms_crude_all_cause": crude_noms,
        "nchs_crude_all_cause": nchs["All causes"]["crude_all_ages"],
        "ratio_crude": crude_ratio,
    },
    "matched_12": matched,
    "median_ratio_12": median_ratio,
    "min_ratio": min(ratios),
    "max_ratio": max(ratios),
    "accidents_combined": {
        "noms_033_plus_039": acc_noms, "noms_033": float(agg["033"]["all_occupations_rate"]),
        "noms_039": float(agg["039"]["all_occupations_rate"]),
        "nchs_accidents": nchs["Accidents"]["age_adjusted"], "ratio": acc_ratio,
    },
    "drug_overdose_approx": {
        "noms_045": float(agg["045"]["all_occupations_rate"]),
        "nchs_drug_induced": nchs["Drug-induced causes"]["age_adjusted"], "ratio": drug_ratio,
        "note": "NOMS Drug Overdose 与 NCHS Drug-induced causes 的 ICD-10 定义不同，仅作近似对照",
    },
    "corr_logratio_occupation_discordance": corr_occ,
    "corr_logratio_industry_discordance": corr_ind,
}
json.dump(result, open(R05 / "external_benchmark_nchs_2023.json", "w", encoding="utf-8"), ensure_ascii=False, indent=1)

# 5. Supplementary Table A9 markdown
lines = []
lines.append("**Supplementary Table A9. Comparison of NOMS 2023 All Occupations age-adjusted rates with NCHS 2023 national age-adjusted rates**")
lines.append("")
lines.append("| NOMS code | Cause | NOMS All Occupations rate per 100,000 (95% CI) | NCHS 2023 age-adjusted rate per 100,000 | NOMS/NCHS ratio |")
lines.append("|---|---|---:|---:|---:|")
for m in matched:
    code = m["noms_code"]
    ci = f'{m["noms_all_occupations_rate"]:.1f} ({float(agg[code]["all_occupations_lo"]):.1f}–{float(agg[code]["all_occupations_hi"]):.1f})'
    lines.append(f'| {code} | {m["noms_cause"]} | {ci} | {m["nchs_age_adjusted_rate"]:.1f} | {m["ratio"]:.2f} |')
lines.append(f'| 033 + 039 | Motor vehicle accidents + all other and unspecified accidents | {acc_noms:.1f} | {nchs["Accidents"]["age_adjusted"]:.1f} (unintentional injuries) | {acc_ratio:.2f} |')
lines.append(f'| 045 | Drug overdose | 46.1 (45.5–46.7) | {nchs["Drug-induced causes"]["age_adjusted"]:.1f} (drug-induced causes) | {drug_ratio:.2f} |')
lines.append(f'| Top-level 21 causes, sum | Implied all-cause rate | {top_sum:,.1f} | {nchs["All causes"]["age_adjusted"]:.1f} (all causes) | {all_cause_ratio:.2f} |')
lines.append("")
lines.append("Note. NOMS values are All Occupations age-adjusted rates published in the 2023 NOMS Worker Health Charts tables (calculation period 2023; ages 18–90; Current Population Survey denominator; access date 27 December 2026). NCHS values are 2023 age-adjusted death rates per 100,000 U.S. standard population from the National Center for Health Statistics, Deaths: Final Data for 2023 (National Vital Statistics Reports, Vol. 75, No. 8), Table 5, accessed 30 December 2026 (https://www.ncbi.nlm.nih.gov/books/NBK626273/table/nvsr75-08.t10/; source HTML SHA-256 17e7c38f…). The NOMS all-cause value is the sum of the 21 mutually exclusive top-level cause rates (001, 002, 004–009, 018–021, 033–036, 038–041, 045) and is an approximation of the published all-cause age-adjusted rate. Ratios are descriptive scale comparisons: NOMS covers decedents aged 18–90 with occupation information and uses a current-worker denominator, while NCHS rates cover all ages and use the U.S. standard population. Drug overdose (NOMS 045) and drug-induced causes (NCHS) use different ICD-10 definitions and are shown for context only. The crude NOMS all-cause rate implied by the count tables (2,368,072 deaths / 166,316,260 population × 100,000 = 1,423.8) was 1.54 times the NCHS crude all-cause rate of 922.9. Spearman correlation between log ratio and cause-level discordance across the 12 matched single causes was −0.30 for the occupation layer and −0.16 for the industry layer.")
open(OUTDIR / "Supplementary_Table_A9_Annals_v2.md", "w", encoding="utf-8", newline="\n").write("\n".join(lines) + "\n")
print("OK")
print(json.dumps({"top_sum": top_sum, "all_cause_ratio": all_cause_ratio, "crude_ratio": crude_ratio,
                  "median_ratio": median_ratio, "min": min(ratios), "max": max(ratios),
                  "acc_ratio": acc_ratio, "drug_ratio": drug_ratio,
                  "corr_occ": corr_occ, "corr_ind": corr_ind}, ensure_ascii=False))
