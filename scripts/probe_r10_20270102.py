# -*- coding: utf-8 -*-
"""R-10 第②步第二段：池外新候选期刊官方页直读探针（只读，不改稿）。"""
import json, os, re, sys, hashlib, time
from pathlib import Path

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
OUT = ROOT / "_src" / "round020_noms" / "retreat_r10" / "probe_r10_20270102"
OUT.mkdir(parents=True, exist_ok=True)

CANDIDATES = [
    "Journal of Epidemiology", "Occupational Health Science", "Journal of Public Health Research",
    "Journal of Preventive Medicine and Public Health", "Osong Public Health",
    "Archives of Environmental", "International Journal of Environmental Research and Public Health",
    "Preventing Chronic Disease", "Health Science Reports", "BMJ Public Health",
    "Annals of Agricultural", "Environmental Health Insights", "SAGE Open Medicine",
    "Journal of Occupational Rehabilitation", "Epidemiology and Health",
]

# 1) locks
locks_path = ROOT / "_ops" / "submission-locks.json"
data = json.loads(locks_path.read_text(encoding="utf-8"))
locks = data.get("locks")
if isinstance(locks, dict):
    items = list(locks.values())
else:
    items = list(locks or [])
locked = []
for it in items:
    if not isinstance(it, dict):
        continue
    state = str(it.get("state", "")).lower()
    if state == "released":
        continue
    outlet = it.get("outlet") or it.get("journal") or it.get("title") or ""
    locked.append(outlet)
print(f"locks_total={len(items)} locked={len(locked)} updated={data.get('updated')}")
for c in CANDIDATES:
    hit = [o for o in locked if c.lower() in str(o).lower()]
    print(f"LOCK {c} -> {len(hit)} {hit[:3]}")

# 2) registry / pool
for fname in ["期刊登记表.md", "论文流水线/期刊候选池.md"]:
    p = ROOT / fname
    txt = p.read_text(encoding="utf-8") if p.exists() else ""
    for c in CANDIDATES:
        n = txt.lower().count(c.lower())
        if n:
            print(f"FILE {fname} HIT {c} x{n}")

# 3) fetch
URLS = [
    ("jpmph_authors", "https://www.jpmph.org/authors/authors.php"),
    ("jpmph_home", "https://www.jpmph.org/"),
    ("jpmph_about", "https://jpmph.org/about/"),
    ("je_index", "https://jeaweb.jp/english/journal/index.html"),
    ("je_jstage", "https://www.jstage.jst.go.jp/browse/je"),
    ("je_guide_pdf", "https://jeaweb.jp/journal/pdf/Guide_for_Authors_202107.pdf"),
    ("ophrp_home", "https://www.ophrp.org/"),
    ("ophrp_authors", "https://www.ophrp.org/authors/instructions.php"),
    ("pcd_home", "https://www.cdc.gov/pcd/"),
    ("pcd_authors", "https://www.cdc.gov/pcd/for_authors/index.htm"),
    ("aeoh_tf", "https://www.tandfonline.com/action/authorSubmission?journalCode=vaeh20&page=instructions"),
    ("aeoh_scope", "https://www.tandfonline.com/action/journalInformation?show=aimsScope&journalCode=vaeh20"),
    ("aaem_home", "https://www.aaem.pl/"),
    ("jphr_sage", "https://journals.sagepub.com/author-instructions/PHJ"),
    ("ijerph", "https://www.mdpi.com/journal/ijerph"),
    ("ohs_springer", "https://link.springer.com/journal/41586"),
]
HDRS = {"User-Agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/131.0 Safari/537.36"}
KEYWORDS = ["Aims and Scope", "Aims & Scope", "Scope", "Author Guidelines", "Instructions for Authors",
            "Instructions to Authors", "Article Processing Charge", "APC", "page charge", "Publication fee",
            "Science Citation Index", "SCIE", "SCIE", "Clarivate", "Indexed", "generative AI", "AI", "ORCID",
            "occupational", "mortality", "surveillance", "epidemiolog", "Word", "abstract", "references"]
results = []
try:
    import requests
    HAVE_REQ = True
except Exception:
    HAVE_REQ = False

def fetch(url):
    if HAVE_REQ:
        r = requests.get(url, headers=HDRS, timeout=25, allow_redirects=True)
        return r.status_code, r.content, r.url, r.headers.get("content-type", "")
    import urllib.request
    req = urllib.request.Request(url, headers=HDRS)
    with urllib.request.urlopen(req, timeout=25) as r:
        return r.status, r.read(), r.geturl(), r.headers.get("content-type", "")

for name, url in URLS:
    rec = {"name": name, "url": url}
    try:
        st, content, final, ctype = fetch(url)
        rec.update(status=st, final=final, ctype=ctype, bytes=len(content),
                   sha256=hashlib.sha256(content).hexdigest()[:16])
        ext = ".pdf" if "pdf" in ctype.lower() or content[:4] == b"%PDF" else ".html"
        fn = OUT / f"{name}{ext}"
        fn.write_bytes(content)
        rec["file"] = str(fn)
        if ext == ".html":
            t = content.decode("utf-8", "ignore")
            # title
            m = re.search(r"<title[^>]*>(.*?)</title>", t, re.S | re.I)
            rec["title"] = re.sub(r"\s+", " ", m.group(1)).strip()[:120] if m else ""
            plain = re.sub(r"<script.*?</script>|<style.*?</style>", " ", t, flags=re.S | re.I)
            plain = re.sub(r"<[^>]+>", " ", plain)
            plain = re.sub(r"\s+", " ", plain)
            hits = {k: plain.lower().count(k.lower()) for k in KEYWORDS}
            rec["hits"] = {k: v for k, v in hits.items() if v}
            rec["plain_len"] = len(plain)
        else:
            rec["title"] = "PDF"
    except Exception as e:
        rec.update(status="ERR", error=f"{type(e).__name__}: {e}"[:300])
    results.append(rec)
    print(f"FETCH {name} {url} -> {rec.get('status')} bytes={rec.get('bytes')} title={rec.get('title','')[:60]} err={rec.get('error','')[:100]}")
    time.sleep(0.4)

(OUT / "probe_result.json").write_text(json.dumps({"locks_updated": data.get("updated"),
    "locks_total": len(items), "locked_count": len(locked), "locks_note": "see stdout",
    "fetches": results}, ensure_ascii=False, indent=1), encoding="utf-8")
print("SAVED", OUT / "probe_result.json")
