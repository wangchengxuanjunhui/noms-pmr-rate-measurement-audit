# -*- coding: utf-8 -*-
"""B-21 stage 2: refetch 5 NOMS queries from the live API and compare with cache.

Records one HTTP re-fetch per selected query on 2026-12-27 (Asia/Shanghai),
parses both the live response and the frozen cache copy, and checks that the
full Series set (Label, Value, LowerLimit, UpperLimit) is identical.
Writes 阶段2-B-职业死亡测量审计/refetch_spotcheck.json
"""
import os
import json
import time
import hashlib
import urllib.request

HERE = os.path.dirname(os.path.abspath(__file__))
NOMS = os.path.abspath(os.path.join(HERE, ".."))
CACHE = os.path.join(NOMS, "_cache")
ROOT = os.path.abspath(os.path.join(NOMS, "..", "..", ".."))
STAGE2 = os.path.join(ROOT, "论文流水线", "阶段2-B-职业死亡测量审计")
BASE = "https://wwwn.cdc.gov/NIOSH-WHC/chart/noms-cod/illness"
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36"}

QUERIES = [
    ("noms_O_pmr_020_2023.json", "?T=O&OU=020&V=R&YRange=YR06&DLF=data.json"),
    ("noms_O_rate_020_2023.json", "?T=RO&OU=020&V=R2&YRange=YR06&DLF=data.json"),
    ("noms_I_pmr_021_2023.json", "?T=I&OU=021&V=R&YRange=YR06&DLF=data.json"),
    ("noms_I_rate_027_2023.json", "?T=RI&OU=027&V=R2&YRange=YR06&DLF=data.json"),
    ("noms_O_rate_045_2023.json", "?T=RO&OU=045&V=R2&YRange=YR06&DLF=data.json"),
    ("noms_O_pmr_039_2020.json", "?T=O&OU=039&V=R&YRange=YR01&DLF=data.json"),
]


def series_from_bytes(data):
    j = json.loads(data.decode("utf-8"))
    out = {}
    for s in j.get("Series", []):
        out[s.get("Label")] = (s.get("Value"), s.get("LowerLimit"), s.get("UpperLimit"), s.get("Id"))
    return out


def sha256(b):
    return hashlib.sha256(b).hexdigest()


def main():
    results = []
    ok_all = True
    for fn, qs in QUERIES:
        url = BASE + qs
        cache_path = os.path.join(CACHE, fn)
        cache_bytes = open(cache_path, "rb").read()
        entry = {"file": fn, "url": url, "cache_bytes": len(cache_bytes),
                 "cache_sha256": sha256(cache_bytes)}
        fetched = None
        err = None
        for attempt in range(3):
            try:
                req = urllib.request.Request(url, headers=UA)
                with urllib.request.urlopen(req, timeout=30) as r:
                    fetched = r.read()
                    entry["http_status"] = r.status
                break
            except Exception as e:  # pragma: no cover - network dependent
                err = repr(e)
                time.sleep(1.5)
        if fetched is None:
            entry.update({"fetch_ok": False, "error": err, "series_equal": False})
            ok_all = False
            results.append(entry)
            continue
        entry.update({
            "fetch_ok": True, "fetched_bytes": len(fetched), "fetched_sha256": sha256(fetched),
            "byte_identical": fetched == cache_bytes,
            "series_equal": series_from_bytes(fetched) == series_from_bytes(cache_bytes),
            "n_series_cache": len(series_from_bytes(cache_bytes)),
            "n_series_fetched": len(series_from_bytes(fetched)),
        })
        if not entry["series_equal"]:
            ok_all = False
        results.append(entry)
        time.sleep(0.2)
    out = {
        "task": "B-21",
        "stage": 2,
        "access_date": "2026-12-27",
        "endpoint": BASE,
        "queries_total": len(results),
        "queries_fetch_ok": sum(1 for r in results if r.get("fetch_ok")),
        "queries_series_equal": sum(1 for r in results if r.get("series_equal")),
        "all_equal": ok_all,
        "results": results,
    }
    path = os.path.join(STAGE2, "refetch_spotcheck.json")
    with open(path, "w", encoding="utf-8") as f:
        json.dump(out, f, ensure_ascii=False, indent=2)
    print("refetch:", out["queries_fetch_ok"], "/", len(results), "fetched;",
          out["queries_series_equal"], "series equal;", path)
    if not ok_all:
        raise SystemExit(1)


if __name__ == "__main__":
    main()
