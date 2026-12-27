# -*- coding: utf-8 -*-
"""Verify the three NOMS Stage 3 figures: format, 600-dpi metadata, non-empty content, source rows."""
import csv
import hashlib
import json
import os
import sys
from PIL import Image

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
S3 = os.path.join(ROOT, "论文流水线", "阶段3-B-职业死亡测量审计")
FIG = os.path.join(S3, "figures")
checks = []


def add(name, ok, detail):
    checks.append({"name": name, "pass": bool(ok), "detail": detail})


for stem in ["Figure1", "Figure2", "Figure3"]:
    for ext in [".png", ".tif"]:
        p = os.path.join(FIG, stem + ext)
        im = Image.open(p)
        raw_dpi = im.info.get("dpi")
        dpi = [float(raw_dpi[0]), float(raw_dpi[1])] if raw_dpi else None
        w, h = im.size
        add(stem + ext + "_exists", os.path.exists(p) and os.path.getsize(p) > 20000, os.path.getsize(p))
        add(stem + ext + "_dpi600", dpi is not None and round(float(dpi[0])) == 600 and round(float(dpi[1])) == 600, dpi)
        add(stem + ext + "_size", w >= 3000 and h >= 1500, [w, h])
    # PNG content check: fraction of non-white pixels
    im = Image.open(os.path.join(FIG, stem + ".png")).convert("L")
    arr = im.resize((400, 300)).getdata()
    nonwhite = sum(1 for v in arr if v < 245) / len(arr)
    add(stem + "_nonwhite", 0.02 < nonwhite < 0.9, round(nonwhite, 4))
    sp = os.path.join(FIG, stem + "_source.csv")
    rows = list(csv.reader(open(sp, encoding="utf-8")))
    add(stem + "_source_rows", len(rows) >= 10, len(rows))
    add(stem + "_source_sha", len(open(sp, "rb").read()) > 200, os.path.getsize(sp))

manifest = json.load(open(os.path.join(FIG, "figure_sources.json"), encoding="utf-8"))
for name, meta in manifest["files"].items():
    p = os.path.join(FIG, name)
    h = hashlib.sha256(open(p, "rb").read()).hexdigest()
    add("manifest_" + name, h == meta["sha256"] and os.path.getsize(p) == meta["bytes"], h[:12])

out = {"date": "2026-12-27", "checks_total": len(checks), "checks_failed": sum(1 for c in checks if not c["pass"]),
       "status": "PASS" if all(c["pass"] for c in checks) else "FAIL", "checks": checks}
p = os.path.join(FIG, "verify_figures_result.json")
json.dump(out, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("checks", len(checks), "failed", out["checks_failed"], "status", out["status"])
for c in checks:
    if not c["pass"]:
        print("FAIL", c)
sys.exit(0 if out["checks_failed"] == 0 else 1)
