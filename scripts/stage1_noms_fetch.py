# -*- coding: utf-8 -*-
"""B-20 stage 1 data acquisition / cache normalisation for NOMS 2020-2023.

Source:
  NIOSH Worker Health Charts, Cause of Death (NOMS 2020-2023), noms-cod
  https://wwwn.cdc.gov/NIOSH-WHC/chart/noms-cod/illness

This script does not re-download data that already exists in the cache. It
copies the NOMS query cache produced by the round-020 radar check into the
stage-1 cache, fetches the few additional HTML pages / pooled-year queries used
by stage 1, and records the access date. All downstream scripts read only from
the cache in this directory.
"""
import os, shutil, time, hashlib, urllib.request, json

HERE = os.path.dirname(os.path.abspath(__file__))
CACHE = os.path.join(HERE, "_cache")
RADAR_CACHE = os.path.abspath(os.path.join(HERE, "..", "..", "..", "_src", "round020_radar", "_cache_r20"))
NOMS = "https://wwwn.cdc.gov/NIOSH-WHC/chart/noms-cod/illness"
UA = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 Chrome/120 Safari/537.36"}

EXTRA_HTML = [
    ("noms_source.html", "https://wwwn.cdc.gov/NIOSH-WHC/source/noms"),
    ("whc_faq.html", "https://wwwn.cdc.gov/NIOSH-WHC/About/FAQ"),
    ("noms_about.html", "https://wwwn.cdc.gov/NIOSH-WHC/About/"),
    ("noms_I_rate_020_2023.html", NOMS + "?T=RI&OU=020&V=R2&YRange=YR06"),
    ("noms_I_pmr_020_2023.html", NOMS + "?T=I&OU=020&V=R&YRange=YR06"),
    ("noms_O_pmr_045_2023.html", NOMS + "?T=O&OU=045&V=R&YRange=YR06"),
    ("noms_O_rate_045_2023.html", NOMS + "?T=RO&OU=045&V=R2&YRange=YR06"),
    ("noms_I_pmr_045_2023.html", NOMS + "?T=I&OU=045&V=R&YRange=YR06"),
    ("noms_I_rate_045_2023.html", NOMS + "?T=RI&OU=045&V=R2&YRange=YR06"),
    ("noms_O_rate_020_2020_2022.html", NOMS + "?T=RO&OU=020&V=R2&YRange=YR05"),
]
POOLED_CODES = ["020", "045", "007", "021", "040", "002", "033", "039"]
POOLED_LAYERS = [("O", "R", "O_pmr"), ("RO", "R2", "O_rate"), ("I", "R", "I_pmr"), ("RI", "R2", "I_rate")]


def fetch(url, path, timeout=45, retries=2):
    if os.path.exists(path) and os.path.getsize(path) > 50:
        return False
    last = None
    for a in range(retries + 1):
        try:
            req = urllib.request.Request(url, headers=UA)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                data = r.read()
            with open(path, "wb") as f:
                f.write(data)
            time.sleep(0.15)
            return True
        except Exception as e:  # pragma: no cover - network dependent
            last = e
            time.sleep(1.2)
    raise RuntimeError("fetch failed: %s (%r)" % (url, last))


def main():
    os.makedirs(CACHE, exist_ok=True)
    copied = 0
    if os.path.isdir(RADAR_CACHE):
        for fn in os.listdir(RADAR_CACHE):
            if not fn.startswith("noms_"):
                continue
            src = os.path.join(RADAR_CACHE, fn)
            dst = os.path.join(CACHE, fn)
            if not os.path.exists(dst):
                shutil.copy2(src, dst)
                copied += 1
    # page with definitions and 2023 base query (if not already copied)
    fetch(NOMS + "?T=I&OU=001&V=R&YRange=YR06", os.path.join(CACHE, "noms_page.html"))
    for fn, url in EXTRA_HTML:
        fetch(url, os.path.join(CACHE, fn))
    for code in POOLED_CODES:
        for T, V, name in POOLED_LAYERS:
            url = "%s?T=%s&OU=%s&V=%s&YRange=YR05&DLF=data.json" % (NOMS, T, code, V)
            fetch(url, os.path.join(CACHE, "noms_%s_%s_2020_2022.json" % (name, code)))
    files = sorted(os.listdir(CACHE))
    manifest = {
        "access_date": "2026-12-27",
        "endpoint": NOMS,
        "radar_cache_copied_new": copied,
        "cache_dir": CACHE,
        "n_files": len(files),
        "files": files,
    }
    with open(os.path.join(HERE, "stage1_noms_fetch_meta.json"), "w", encoding="utf-8") as f:
        json.dump(manifest, f, ensure_ascii=False, indent=2)
    print("cache files:", len(files), "copied new:", copied)


if __name__ == "__main__":
    main()
