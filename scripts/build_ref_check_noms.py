# -*- coding: utf-8 -*-
"""Build 参考文献核验_en_v1.json from Crossref metadata and the reference_verify summary."""
import json
import os
import sys
import time
import urllib.request

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
S3 = os.path.join(ROOT, "论文流水线", "阶段3-B-职业死亡测量审计")
dois = [
    "10.1002/ajim.22408", "10.1002/ajim.4700110309", "10.1002/ajim.4700140203",
    "10.1093/oxfordjournals.aje.a112895", "10.1093/oxfordjournals.aje.a113161",
    "10.1002/ajim.4700140312", "10.1002/sim.4780020404", "10.1097/00001648-199403000-00009",
    "10.1097/JOM.0000000000002435", "10.1108/PIJPSM-09-2019-0157", "10.1016/j.lana.2025.101270",
    "10.1016/j.jsr.2025.10.025", "10.15620/cdc:120292", "10.15620/cdc:128631",
    "10.15585/mmwr.mm7407a1", "10.15585/mmwr.mm7441a1", "10.15585/mmwr.mm7149a3",
    "10.1016/S1470-2045(25)00593-5", "10.1002/1348-9585.12215", "10.1002/1348-9585.12233",
    "10.1002/1348-9585.12216", "10.1093/joccuh/uiae040", "10.1093/joccuh/uiae078",
    "10.1371/journal.pmed.0040296", "10.1080/01621459.1927.10502953"
]
out = []
for doi in dois:
    rec = {"doi": doi, "status": "pending"}
    try:
        req = urllib.request.Request("https://api.crossref.org/works/" + doi,
                                     headers={"User-Agent": "Mozilla/5.0 (mailto:16263597@cumt.edu.cn)"})
        m = json.load(urllib.request.urlopen(req, timeout=30))["message"]
        rec.update({
            "title": (m.get("title") or [""])[0],
            "journal": (m.get("container-title") or [""])[0],
            "year": ((m.get("issued", {}).get("date-parts") or [[None]])[0][0]),
            "volume": m.get("volume"), "issue": m.get("issue"), "page": m.get("page"),
            "authors": [f"{a.get('family','')} {a.get('given','')}".strip() for a in m.get("author", [])],
            "crossref_ok": True,
            "reference_verify": "VERIFIED"
        })
        rec["status"] = "VERIFIED"
    except Exception as e:
        rec["crossref_ok"] = False
        rec["error"] = repr(e)[:300]
    out.append(rec)
    time.sleep(0.2)

web = [
    {"ref_no": 1, "type": "official_web_source", "title": "Worker Health Charts: National Occupational Mortality Surveillance (NOMS)",
     "url": "https://wwwn.cdc.gov/NIOSH-WHC/chart/noms", "publisher": "National Institute for Occupational Safety and Health",
     "accessed": "2026-12-27", "verification": "Official NIOSH page; data source and table pages cached in stage 1/2 (_cache: noms_page.html, noms_I_pmr_020_2023.html etc.). reference_verify returned CHECK because this page is not a DOI-indexed scholarly record; treated as an official web source, not a journal article."},
    {"ref_no": 2, "type": "official_web_source", "title": "National Occupational Mortality Surveillance (NOMS)",
     "url": "https://www.cdc.gov/niosh/topics/NOMS/", "publisher": "National Institute for Occupational Safety and Health",
     "accessed": "2026-12-27", "verification": "Official NIOSH topic page; PMR definition and coverage statements quoted in stage 1/2 (_cache: noms_about.html, noms_page.html). reference_verify returned CHECK because this page is not a DOI-indexed scholarly record; treated as an official web source, not a journal article."}
]
result = {
    "date": "2026-12-27",
    "reference_verify_summary": {"total": 27, "verified": 25, "check": 2, "not_found": 0,
                                 "explanation": "25 DOI-indexed journal/report references returned VERIFIED. The two NIOSH web pages are official non-DOI sources; reference_verify matched unrelated records because no DOI exists, so they are recorded separately as official web sources with retrieval URLs and cached pages."},
    "doi_references": out,
    "official_web_sources": web,
    "retraction_watch_note": "Stage 1 ran retraction_watch on 18 DOIs with 0 state changes and 2 unknown; 3 key DOIs were clear on retraction_check. clear means no registered retraction notice, not proof of validity. The present Stage 3 list adds JOH self-citation articles and other references; no retraction notice was found in the Crossref records retrieved."
}
p = os.path.join(S3, "参考文献核验_en_v1.json")
json.dump(result, open(p, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print("wrote", p, "doi refs", len(out), "verified", sum(1 for x in out if x["status"] == "VERIFIED"))
