# -*- coding: utf-8 -*-
"""Compute cause-cluster bootstrap intervals, definition B direction counts,
and random-order expected top-list overlaps from the frozen Stage 2 pair panel."""
import csv
import json
import os
import random
import statistics
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
PIPE = os.path.join(ROOT, "论文流水线")
S2 = os.path.join(PIPE, "阶段2-B-职业死亡测量审计")
S3 = os.path.join(PIPE, "阶段3-B-职业死亡测量审计")
pairs = list(csv.DictReader(open(os.path.join(S2, "pairs_2023_panel.csv"), encoding="utf-8-sig")))
causes = list(csv.DictReader(open(os.path.join(S2, "cause_2023_panel.csv"), encoding="utf-8-sig")))
out = {"date": "2026-12-27", "seed": 20261227, "resamples": 10000, "layers": {}}
for layer in ["occupation", "industry"]:
    sub = [r for r in pairs if r["layer"] == layer]
    by = {}
    for r in sub:
        by.setdefault(r["cause_code"], []).append(r)
    codes = sorted(by.keys())
    rng = random.Random(20261227)
    vals = []
    for _ in range(10000):
        samp = [rng.choice(codes) for _ in codes]
        tot = sum(len(by[c]) for c in samp)
        dis = sum(sum(1 for x in by[c] if x["discordant"] == "True") for c in samp)
        vals.append(dis / tot * 100.0)
    vals.sort()
    point = sum(1 for r in sub if r["discordant"] == "True") / len(sub) * 100.0
    dirB = {"both_high": 0, "pmr_only_high": 0, "rate_only_high": 0, "neither": 0}
    for r in sub:
        p = r["pmr_high_strict"] == "True"
        q = r["rate_high_strict"] == "True"
        if p and q:
            dirB["both_high"] += 1
        elif p:
            dirB["pmr_only_high"] += 1
        elif q:
            dirB["rate_only_high"] += 1
        else:
            dirB["neither"] += 1
    crows = [c for c in causes if c["layer"] == layer]
    exp5 = [25.0 / int(c["n_groups"]) for c in crows]
    exp10 = [100.0 / int(c["n_groups"]) for c in crows]
    obs5 = [int(c["top5_overlap"]) for c in crows]
    obs10 = [int(c["top10_overlap"]) for c in crows]
    out["layers"][layer] = {
        "n_causes": len(codes), "n_pairs": len(sub), "discordant_n": sum(1 for r in sub if r["discordant"] == "True"),
        "discordant_pct": round(point, 2), "cluster_bootstrap_ci": [round(vals[250], 2), round(vals[9750], 2)],
        "cluster_bootstrap_median": round(statistics.median(vals), 2),
        "definition_B_direction": dirB,
        "top5_expected_mean": round(statistics.mean(exp5), 2), "top5_observed_mean": round(statistics.mean(obs5), 2),
        "top10_expected_mean": round(statistics.mean(exp10), 2), "top10_observed_mean": round(statistics.mean(obs10), 2)
    }
p = os.path.join(S3, "cluster_bootstrap_check.json")
json.dump(out, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print(json.dumps(out, ensure_ascii=False, indent=1))
