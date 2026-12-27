# -*- coding: utf-8 -*-
"""Generate the three 1200-dpi JOEM submission figures for the NOMS measurement audit (same data and layout as the frozen 600-dpi set).

Inputs are the frozen Stage 2 panels / results in 阶段2-B-职业死亡测量审计.
Outputs: 阶段3-B-职业死亡测量审计/figures/Figure{1,2,3}.png/.tif,
Figure{1,2,3}_source.csv and figure_sources.json.
"""
import csv
import hashlib
import json
import os
import sys

import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import matplotlib.ticker as mticker
import numpy as np

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
PIPE = os.path.join(ROOT, "论文流水线")
S2 = os.path.join(PIPE, "阶段2-B-职业死亡测量审计")
S3 = os.path.join(PIPE, "阶段3-B-职业死亡测量审计")
FIG = os.path.join(S3, "figures_joem_1200")
os.makedirs(FIG, exist_ok=True)

res = json.load(open(os.path.join(S2, "results_stage2.json"), encoding="utf-8"))
pairs = list(csv.DictReader(open(os.path.join(S2, "pairs_2023_panel.csv"), encoding="utf-8-sig")))
causes = list(csv.DictReader(open(os.path.join(S2, "cause_2023_panel.csv"), encoding="utf-8-sig")))
denom = list(csv.DictReader(open(os.path.join(S2, "denominators_2023_panel.csv"), encoding="utf-8-sig")))

plt.rcParams.update({
    "font.family": "DejaVu Sans",
    "font.size": 8.5,
    "axes.titlesize": 9.5,
    "axes.labelsize": 8.5,
    "xtick.labelsize": 7.5,
    "ytick.labelsize": 7.5,
    "legend.fontsize": 7.5,
    "axes.linewidth": 0.8,
    "savefig.dpi": 1200,
    "figure.dpi": 1200,
})
COL = {
    "both_high": "#0072B2",
    "pmr_only_high": "#D55E00",
    "rate_only_high": "#009E73",
    "neither": "#BDBDBD",
    "accent": "#CC79A7",
    "grey": "#666666",
}
DIR_LABEL = {
    "both_high": "Both high",
    "pmr_only_high": "PMR only high",
    "rate_only_high": "Rate only high",
    "neither": "Neither",
}
# Canonical order used in panels
DIR_ORDER = ["pmr_only_high", "rate_only_high", "both_high", "neither"]


def save(fig, stem):
    png = os.path.join(FIG, stem + ".png")
    tif = os.path.join(FIG, stem + ".tif")
    fig.savefig(png, dpi=1200, bbox_inches="tight", facecolor="white")
    fig.savefig(tif, dpi=1200, bbox_inches="tight", facecolor="white", pil_kwargs={"compression": "tiff_lzw"})
    plt.close(fig)
    return png, tif


# ------------------------------------------------------------------ Figure 1
fig, axes = plt.subplots(1, 2, figsize=(7.2, 3.15), gridspec_kw={"width_ratios": [1.05, 1.0], "wspace": 0.36})

ax = axes[0]
layers = ["occupation", "industry"]
labels_y = ["Occupation\n(802 pairs)", "Industry\n(619 pairs)"]
y_pos = np.arange(len(layers))
left = np.zeros(len(layers))
for d in DIR_ORDER:
    vals = []
    for layer in layers:
        mr = res["main_results"][layer]
        vals.append(mr["direction"][d] / mr["n_pairs"] * 100.0)
    vals = np.array(vals)
    ax.barh(y_pos, vals, left=left, height=0.55, color=COL[d], edgecolor="white", linewidth=0.6, label=DIR_LABEL[d])
    for yi in range(len(layers)):
        if vals[yi] >= 12.0:
            ax.text(left[yi] + vals[yi] / 2, y_pos[yi], f"{vals[yi]:.1f}%", ha="center", va="center",
                    fontsize=7.2, color="white" if d != "neither" else "#333333")
    left += vals
ax.set_yticks(y_pos)
ax.set_yticklabels(labels_y)
ax.set_xlim(0, 100)
ax.set_xlabel("Share of cause-group pairs (%)")
ax.set_title("A  Classification across 1,421 pairs", loc="left", fontweight="bold")
ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.28), ncol=2, frameon=False, handlelength=1.2, columnspacing=1.2)
ax.spines[["top", "right"]].set_visible(False)

ax = axes[1]
by_code = {}
for r in causes:
    by_code.setdefault(r["cause_code"], {})[r["layer"]] = r
xs, ys, codes = [], [], []
for code, d in by_code.items():
    if "occupation" in d and "industry" in d:
        xs.append(float(d["occupation"]["spearman_rho"]))
        ys.append(float(d["industry"]["spearman_rho"]))
        codes.append(code)
ax.axhline(0, color="#999999", lw=0.6, ls="--", zorder=0)
ax.axvline(0, color="#999999", lw=0.6, ls="--", zorder=0)
lo, hi = -0.75, 1.0
ax.plot([lo, hi], [lo, hi], color="#BBBBBB", lw=0.8, ls=":", zorder=0)
ax.scatter(xs, ys, s=20, color="#0072B2", alpha=0.8, edgecolor="white", linewidth=0.4, zorder=3)
ann = {
    "040": ("040 All other diseases", (-0.80, 0.42), "left"),
    "002": ("002 Assault", (0.72, 0.58), "left"),
    "033": ("033 Motor vehicle", (0.46, 0.80), "left"),
    "020": ("020 Suicide", (0.56, 0.34), "left"),
}
coord = dict(zip(codes, zip(xs, ys)))
for code, (txt, (xt, yt), ha) in ann.items():
    if code in coord:
        x0, y0 = coord[code]
        ax.annotate(txt, xy=(x0, y0), xytext=(xt, yt), fontsize=6.6, ha=ha,
                    arrowprops=dict(arrowstyle="-", lw=0.5, color="#666666"))
ax.set_xlim(-0.85, 1.05)
ax.set_ylim(-0.75, 0.88)
ax.set_xlabel("Spearman ρ, occupation layer")
ax.set_ylabel("Spearman ρ, industry layer")
ax.set_title("B  Cause-level rank agreement", loc="left", fontweight="bold")
ax.text(0.98, 0.04, "median ρ 0.255 (occupation)\nmedian ρ 0.193 (industry)", transform=ax.transAxes,
        fontsize=6.6, color="#444444", va="bottom", ha="right")
ax.spines[["top", "right"]].set_visible(False)
fig.subplots_adjust(left=0.11, right=0.985, top=0.90, bottom=0.28, wspace=0.34)
save(fig, "Figure1")

# Source CSV Figure 1
src1 = os.path.join(FIG, "Figure1_source.csv")
with open(src1, "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["panel", "layer_or_cause", "variable", "value"])
    for layer in layers:
        mr = res["main_results"][layer]
        w.writerow(["A", layer, "n_pairs", mr["n_pairs"]])
        for d in DIR_ORDER:
            w.writerow(["A", layer, "direction_pct_" + d, mr["direction_pct"][d]])
            w.writerow(["A", layer, "direction_n_" + d, mr["direction"][d]])
    for code in codes:
        d = by_code[code]
        w.writerow(["B", code, "spearman_rho_occupation", d["occupation"]["spearman_rho"]])
        w.writerow(["B", code, "spearman_rho_industry", d["industry"]["spearman_rho"]])
        w.writerow(["B", code, "cause_label", d["occupation"]["cause_label"]])

# ------------------------------------------------------------------ Figure 2
panels = [
    ("occupation", "020", "A  Occupation · suicide"),
    ("occupation", "021", "B  Occupation · cancer (021)"),
    ("occupation", "040", "C  Occupation · other diseases"),
    ("industry", "027", "D  Industry · colorectal cancer"),
    ("industry", "020", "E  Industry · suicide"),
    ("occupation", "002", "F  Occupation · assault"),
]
labels = {
    ("occupation", "020"): [("Computer and Mathematical", "Computer & math", (148, 52)),
                             ("Construction and Extraction", "Construction", (122, 120))],
    ("occupation", "021"): [("Legal", "Legal", (119, 420))],
    ("occupation", "040"): [("Installation, Maintenance, and Repair", "Installation,\nmaintenance & repair", (96, 2350))],
    ("industry", "027"): [("Real Estate, Rental, and Leasing", "Real estate", (119, 34))],
    ("industry", "020"): [("Utilities", "Utilities", (104, 140)), ("Mining", "Mining", (146, 158))],
    ("occupation", "002"): [],
}
fig, axes = plt.subplots(2, 3, figsize=(7.2, 5.7))
fig.subplots_adjust(hspace=0.50, wspace=0.30, left=0.105, right=0.985, top=0.92, bottom=0.16)
for ax, (layer, code, title) in zip(axes.flat, panels):
    pts = [p for p in pairs if p["layer"] == layer and p["cause_code"] == code]
    all_rate = float(pts[0]["all_rate"])
    for d in DIR_ORDER:
        sub = [p for p in pts if p["direction"] == d]
        if sub:
            ax.scatter([float(p["pmr"]) for p in sub], [float(p["rate"]) for p in sub],
                       s=17, color=COL[d], edgecolor="white", linewidth=0.35, label=DIR_LABEL[d], zorder=3)
    ax.axvline(100, color="#444444", lw=0.7, ls="--", zorder=0)
    ax.axhline(all_rate, color="#CC79A7", lw=0.8, ls=":", zorder=0)
    ax.set_yscale("log")
    ax.set_xlim(55, 225)
    ymin = max(10, min(float(p["rate_lo"]) for p in pts) * 0.75)
    ymax = max(float(p["rate_hi"]) for p in pts) * 1.35
    ax.set_ylim(ymin, ymax)
    ax.yaxis.set_major_locator(mticker.LogLocator(base=10, subs=(1.0, 2.0, 5.0), numticks=8))
    ax.yaxis.set_major_formatter(mticker.FuncFormatter(lambda v, pos: f"{v:,.0f}"))
    ax.yaxis.set_minor_formatter(mticker.NullFormatter())
    ax.set_title(title, loc="left", fontsize=8.1, fontweight="bold")
    if ax in axes[1, :]:
        ax.set_xlabel("PMR (age-adjusted, published)")
    else:
        ax.set_xlabel("")
    if ax in axes[:, 0]:
        ax.set_ylabel("Age-adjusted rate per 100,000 (log)")
    ax.tick_params(length=2)
    # annotate selected groups
    pmap = {p["group"]: p for p in pts}
    for g, short, (xt, yt) in labels.get((layer, code), []):
        if g in pmap:
            p = pmap[g]
            ax.annotate(short, xy=(float(p["pmr"]), float(p["rate"])),
                        xytext=(xt, yt), fontsize=6.0,
                        ha="left", va="center",
                        arrowprops=dict(arrowstyle="-", lw=0.45, color="#555555"))
    # Compact axis note
    ax.text(0.02, 0.97, f"n={len(pts)}; All rate={all_rate:g}", transform=ax.transAxes,
            fontsize=6.2, va="top", color="#444444")
handles, labs = axes.flat[0].get_legend_handles_labels()
fig.legend(handles, labs, loc="lower center", ncol=4, frameon=False, bbox_to_anchor=(0.5, 0.005),
           handlelength=1.0, columnspacing=1.6, fontsize=7.6)
save(fig, "Figure2")

# Source CSV Figure 2
src2 = os.path.join(FIG, "Figure2_source.csv")
with open(src2, "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["panel", "layer", "cause_code", "cause_label", "group", "pmr", "pmr_lo", "pmr_hi",
                "rate", "rate_lo", "rate_hi", "all_rate", "direction", "pmr_rank", "rate_rank", "condition_deaths"])
    for i, (layer, code, title) in enumerate(panels, 1):
        for p in [q for q in pairs if q["layer"] == layer and q["cause_code"] == code]:
            w.writerow([i, layer, code, p["cause_label"], p["group"], p["pmr"], p["pmr_lo"], p["pmr_hi"],
                        p["rate"], p["rate_lo"], p["rate_hi"], p["all_rate"], p["direction"],
                        p["pmr_rank"], p["rate_rank"], p["condition_deaths"]])

# ------------------------------------------------------------------ Figure 3
fig, axes = plt.subplots(2, 2, figsize=(7.2, 5.5))
fig.subplots_adjust(hspace=0.44, wspace=0.30, left=0.09, right=0.985, top=0.95, bottom=0.08)
# A sensitivity
ax = axes[0, 0]
defs = [("A", "A_primary", "A"), ("B", "B_strictCI", "B"), ("C", "C_point", "C"),
        ("D", "D_pmrCI_ratePoint", "D"), ("E", "E_pmrPoint_rateCI", "E")]
xpos = np.arange(len(defs))
for offset, layer, col, mk in [(-0.12, "occupation", "#0072B2", "o"), (0.12, "industry", "#D55E00", "s")]:
    vals, los, his = [], [], []
    for _, key, _ in defs:
        v = res["sensitivity"][layer][key]
        vals.append(v["discordant_pct"]); los.append(v["discordant_wilson"][0]); his.append(v["discordant_wilson"][1])
    ax.errorbar(xpos + offset, vals, yerr=[np.array(vals) - np.array(los), np.array(his) - np.array(vals)],
                fmt=mk, ms=4.2, color=col, capsize=2.0, lw=0.9, label=layer.capitalize())
# F industry alternative reference
vF = res["sensitivity"]["industry"]["F_alt_reference_all_occupations"]
ax.errorbar([len(defs)], [vF["discordant_pct"]],
            yerr=[[vF["discordant_pct"] - vF["discordant_wilson"][0]], [vF["discordant_wilson"][1] - vF["discordant_pct"]]],
            fmt="s", ms=4.2, color="#D55E00", capsize=2.0, lw=0.9)
ax.set_xticks(list(xpos) + [len(defs)])
ax.set_xticklabels([d[2] for d in defs] + ["F"])
ax.set_xlim(-0.5, len(defs) + 0.5)
ax.set_ylim(20, 50)
ax.set_ylabel("Discordant pairs (%)")
ax.set_title("A  Definition sensitivity", loc="left", fontweight="bold")
ax.legend(loc="upper left", frameon=False, ncol=1)
ax.spines[["top", "right"]].set_visible(False)
ax.text(0.02, 0.03, "A–E for both layers; F = industry with\nAll Occupations reference (industry only)",
        transform=ax.transAxes, fontsize=6.1, color="#444444", va="bottom")

# B mechanism occupation suicide
ax = axes[0, 1]
occ020 = [d for d in denom if d["layer"] == "occupation" and d["has_rate_counterpart"] == "True"]
x = np.log([float(d["expected_allcause_ratio"]) for d in occ020])
y = np.log([float(d["implied_factor"]) for d in occ020])
ax.scatter(x, y, s=20, color="#0072B2", edgecolor="white", linewidth=0.4, zorder=3)
lim = [min(x.min(), y.min()) - 0.15, max(x.max(), y.max()) + 0.15]
ax.plot(lim, lim, color="#BBBBBB", lw=0.7, ls=":", zorder=0)
ax.set_xlim(lim); ax.set_ylim(lim)
for d, xi, yi in zip(occ020, x, y):
    if d["group"] in ("Computer and Mathematical", "Architecture and Engineering"):
        ax.annotate(d["group"].replace("Architecture and Engineering", "Architecture & eng."),
                    xy=(xi, yi), xytext=(xi - 0.5, yi + 0.18), fontsize=6.0,
                    arrowprops=dict(arrowstyle="-", lw=0.4, color="#555555"))
ax.set_xlabel("log(all-cause mortality rate ratio)")
ax.set_ylabel("log(implied PMR/rate factor)")
ax.set_title("B  Occupation: suicide (020)", loc="left", fontweight="bold")
ax.text(0.03, 0.96, "Spearman ρ=0.811; n=22; p=5.0×10⁻⁶", transform=ax.transAxes, fontsize=6.6, va="top")
ax.spines[["top", "right"]].set_visible(False)

# C mechanism industry suicide
ax = axes[1, 0]
ind020 = [d for d in denom if d["layer"] == "industry" and d["has_rate_counterpart"] == "True"]
x = np.log([float(d["expected_allcause_ratio"]) for d in ind020])
y = np.log([float(d["implied_factor"]) for d in ind020])
ax.scatter(x, y, s=20, color="#D55E00", edgecolor="white", linewidth=0.4, zorder=3)
lim = [min(x.min(), y.min()) - 0.15, max(x.max(), y.max()) + 0.15]
ax.plot(lim, lim, color="#BBBBBB", lw=0.7, ls=":", zorder=0)
ax.set_xlim(lim); ax.set_ylim(lim)
for d, xi, yi in zip(ind020, x, y):
    if d["group"] in ("Utilities", "Mining"):
        ax.annotate(d["group"], xy=(xi, yi), xytext=(xi + 0.12, yi + 0.22), fontsize=6.0,
                    arrowprops=dict(arrowstyle="-", lw=0.4, color="#555555"))
ax.set_xlabel("log(all-cause mortality rate ratio)")
ax.set_ylabel("log(implied PMR/rate factor)")
ax.set_title("C  Industry: suicide (020)", loc="left", fontweight="bold")
ax.text(0.03, 0.96, "Spearman ρ=0.775; n=18; p=1.6×10⁻⁴", transform=ax.transAxes, fontsize=6.6, va="top")
ax.spines[["top", "right"]].set_visible(False)

# D crude vs published PMR
ax = axes[1, 1]
crude = np.array([float(d["crude_pmr_020_from_counts"]) for d in occ020])
pub = np.array([float(d["published_pmr_020"]) for d in occ020])
ax.scatter(crude, pub, s=20, color="#009E73", edgecolor="white", linewidth=0.4, zorder=3)
lim = [min(crude.min(), pub.min()) - 8, max(crude.max(), pub.max()) + 8]
ax.plot(lim, lim, color="#999999", lw=0.8, ls="--", zorder=0)
ax.set_xlim(lim); ax.set_ylim(lim)
for d, xi, yi in zip(occ020, crude, pub):
    if d["group"] == "Computer and Mathematical":
        ax.annotate("Computer & math\n(212.9 vs 170)", xy=(xi, yi), xytext=(xi - 42, yi + 8), fontsize=6.0,
                    arrowprops=dict(arrowstyle="-", lw=0.4, color="#555555"))
ax.set_xlabel("Crude PMR from death counts")
ax.set_ylabel("Published age-adjusted PMR")
ax.set_title("D  Age adjustment: occupation suicide", loc="left", fontweight="bold")
ax.text(0.03, 0.96, "Spearman ρ=0.559; median |Δ|=26.45 points", transform=ax.transAxes, fontsize=6.6, va="top")
ax.spines[["top", "right"]].set_visible(False)
save(fig, "Figure3")

# Source CSV Figure 3
src3 = os.path.join(FIG, "Figure3_source.csv")
with open(src3, "w", encoding="utf-8", newline="") as f:
    w = csv.writer(f)
    w.writerow(["panel", "layer", "definition_or_group", "n", "discordant", "discordant_pct", "ci_lo", "ci_hi",
                "expected_allcause_ratio", "implied_factor", "crude_pmr", "published_pmr"])
    for layer in ["occupation", "industry"]:
        for _, key, label in defs:
            v = res["sensitivity"][layer][key]
            w.writerow(["A", layer, label, v["pairs"], v["discordant"], v["discordant_pct"],
                        v["discordant_wilson"][0], v["discordant_wilson"][1], "", "", "", ""])
    vF = res["sensitivity"]["industry"]["F_alt_reference_all_occupations"]
    w.writerow(["A", "industry", "F", vF["pairs"], vF["discordant"], vF["discordant_pct"],
                vF["discordant_wilson"][0], vF["discordant_wilson"][1], "", "", "", ""])
    for d in occ020:
        w.writerow(["B", "occupation", d["group"], "", "", "", "", "",
                    d["expected_allcause_ratio"], d["implied_factor"], d["crude_pmr_020_from_counts"], d["published_pmr_020"]])
    for d in ind020:
        w.writerow(["C", "industry", d["group"], "", "", "", "", "",
                    d["expected_allcause_ratio"], d["implied_factor"], "", ""])

# ------------------------------------------------------------------ manifest
manifest = {}
for stem in ["Figure1", "Figure2", "Figure3"]:
    for ext in [".png", ".tif", "_source.csv"]:
        p = os.path.join(FIG, stem + ext)
        b = open(p, "rb").read()
        manifest[os.path.basename(p)] = {"bytes": len(b), "sha256": hashlib.sha256(b).hexdigest()}
with open(os.path.join(FIG, "figure_sources.json"), "w", encoding="utf-8", newline="\n") as f:
    json.dump({"generated": "2026-12-27", "script": os.path.basename(__file__), "files": manifest}, f, ensure_ascii=False, indent=2)
print("figures written:", sorted(manifest))
