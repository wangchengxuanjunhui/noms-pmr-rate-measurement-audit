# -*- coding: utf-8 -*-
"""Build 本刊自引核验.json for the JOH target-journal self-citation check."""
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", ".."))
S3 = os.path.join(ROOT, "论文流水线", "阶段3-B-职业死亡测量审计")

REFS = [
    {
        "id": "JOH-1",
        "doi": "10.1002/1348-9585.12215",
        "title": "Mortality risks among blue- and white-collar workers: A time series study among Japanese men aged 25-64 years from 1980 to 2015",
        "authors": "Dhungel B, Murakami T, Wada K, Gilmour S",
        "year": 2021,
        "venue": "Journal of Occupational Health",
        "volume": "63", "issue": "1", "article": "e12215",
        "verified": True,
        "verification_tool": "reference_verify (2026-12-27) returned VERIFIED; Crossref/PubMed metadata read via paper_get",
        "reference_verify_result": "VERIFIED",
        "substantive_use": "Introduction paragraph 2: occupational mortality studies report rates and trends by occupational class but do not compare PMRs with age-adjusted rates.",
        "citation_location": "Introduction paragraph 2 / reference list"
    },
    {
        "id": "JOH-2",
        "doi": "10.1002/1348-9585.12233",
        "title": "Occupation, work-related stress, and personal characteristics among suicide deaths with occupation-related compensation claims in Korea",
        "authors": "Jang J, Kim Y, Song J, Kim I",
        "year": 2021,
        "venue": "Journal of Occupational Health",
        "volume": "63", "issue": "1", "article": "e12233",
        "verified": True,
        "verification_tool": "reference_verify (2026-12-27) returned VERIFIED; Crossref/PubMed metadata read via paper_get",
        "reference_verify_result": "VERIFIED",
        "substantive_use": "Introduction paragraph 2: occupation-specific age-standardised suicide rates and work-related stress have been reported, but without parallel PMR audit.",
        "citation_location": "Introduction paragraph 2 / reference list"
    },
    {
        "id": "JOH-3",
        "doi": "10.1002/1348-9585.12216",
        "title": "Social participation and mortality according to company size of the longest-held job among older men in Japan: A 6-year follow-up study from the JAGES",
        "authors": "Kanamori S, Kondo N, Takamiya T, Kikuchi H, Inoue S, Tsuji T, Kai Y, Muto G, Kondo K",
        "year": 2021,
        "venue": "Journal of Occupational Health",
        "volume": "63", "issue": "1", "article": "e12216",
        "verified": True,
        "verification_tool": "reference_verify (2026-12-27) returned VERIFIED; Crossref/PubMed metadata read via paper_get",
        "reference_verify_result": "VERIFIED",
        "substantive_use": "Discussion paragraph 3: occupational group and company-size gradients in all-cause mortality provide background for the all-cause mortality composition mechanism behind PMR.",
        "citation_location": "Discussion paragraph 3 / reference list"
    },
    {
        "id": "JOH-4",
        "doi": "10.1093/joccuh/uiae040",
        "title": "Global, regional, and national burden of cancers attributable to occupational risks from 1990 to 2019",
        "authors": "Ling S, Zhou L, Wu Y, Zhang X, Han W, Cui L, Luan Z",
        "year": 2024,
        "venue": "Journal of Occupational Health",
        "volume": "66", "issue": "1", "article": "uiae040",
        "verified": True,
        "verification_tool": "reference_verify (2026-12-27) returned VERIFIED; Crossref/PubMed metadata read via paper_get",
        "reference_verify_result": "VERIFIED",
        "substantive_use": "Introduction paragraph 2: occupational cancer burden is estimated from age-standardised death rates; malignant neoplasms are a major NOMS cause group.",
        "citation_location": "Introduction paragraph 2 / reference list"
    },
    {
        "id": "JOH-5",
        "doi": "10.1093/joccuh/uiae078",
        "title": "Suicide deaths by occupation skill level and educational attainment in the United States",
        "authors": "Messias E, Azasu EK, Nayeem N, Lin PI, Grucza RA",
        "year": 2024,
        "venue": "Journal of Occupational Health",
        "volume": "67", "issue": "1", "article": "uiae078",
        "verified": True,
        "verification_tool": "reference_verify (2026-12-27) returned VERIFIED; Crossref/PubMed metadata read via paper_get",
        "reference_verify_result": "VERIFIED",
        "substantive_use": "Introduction paragraph 2: recent US study used death records and CPS denominators to analyse suicide by occupational skill level, reporting associations/rates but not a PMR comparison.",
        "citation_location": "Introduction paragraph 2 / reference list"
    }
]

out = {
    "date": "2026-12-27",
    "target_journal": "Journal of Occupational Health",
    "requirement_min": 3,
    "count": len(REFS),
    "all_verified": all(r["verified"] for r in REFS),
    "references": REFS,
    "note": "All five records are journal articles published in the target journal (Journal of Occupational Health), 2021-2024, and are substantively cited in the manuscript; DOI verification via reference_verify returned VERIFIED for all five."
}
p = os.path.join(S3, "本刊自引核验.json")
with open(p, "w", encoding="utf-8", newline="\n") as f:
    json.dump(out, f, ensure_ascii=False, indent=2)
print("wrote", p, os.path.getsize(p), "bytes")
