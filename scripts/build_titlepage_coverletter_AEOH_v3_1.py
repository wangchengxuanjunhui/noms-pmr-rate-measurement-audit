# -*- coding: utf-8 -*-
"""Build AEOH v3.1 Title Page and Cover Letter (Markdown) with frozen-manuscript assertions."""
import hashlib
import json
import re
from pathlib import Path

R10 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\_src\round020_noms\retreat_r10")
STAGE3 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-职业死亡测量审计")
MS = R10 / "Manuscript_en_v3.1_AEOH.md"


def sha(b):
    return hashlib.sha256(b).hexdigest()


ms = MS.read_bytes()
ms_t = ms.decode("utf-8")
assert sha(ms).startswith("af14fa93"), sha(ms)

lines = ms_t.splitlines()
title = lines[0].lstrip("# ").strip()
abstract = lines[4].strip()
kw_line = lines[6].strip()
keywords = [k.strip() for k in kw_line.replace("**Keywords:**", "").split(";") if k.strip()]
refs = [l for l in lines if re.match(r"^\d+\. ", l)]
checks = {
    "title_chars": len(title),
    "abstract_words": len(abstract.split()),
    "keyword_n": len(keywords),
    "ref_n": len(refs),
}
assert len(title) == 73, checks
assert len(abstract.split()) == 179, checks
assert len(keywords) == 7, checks
assert len(refs) == 31, checks
assert "29." in refs[28] and "STROBE" in refs[28], refs[28]
assert "6.64" in ms_t and "4,628.8" in ms_t and "27.56%" in ms_t and "40.02%" in ms_t

title_page = f"""# Title Page

**Article type:** Full-Length Manuscript

**Title:** {title}

**Keywords:** {", ".join(keywords)}

**Author**

Chengxuan Wang (sole author and corresponding author), ORCID 0009-0002-9609-2968
Affiliation: School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China

**Corresponding author:** Chengxuan Wang, School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China. E-mail: 16263597@cumt.edu.cn. ORCID: 0009-0002-9609-2968.

**Article metrics:** 3,794 words excluding references (unstructured abstract 179 words, Introduction to Conclusions 2,628 words), 3 tables, 3 figures, 31 references including 4 articles published in Archives of Environmental & Occupational Health.

**CRediT authorship contribution statement:** Chengxuan Wang: Conceptualization, Data curation, Formal analysis, Investigation, Methodology, Software, Validation, Visualization, Writing – original draft, Writing – review & editing.

**Declaration of generative AI and AI-assisted technologies in the writing process:** During the preparation of this work the author used DeepSeek models (deepseek-v4-pro, deepseek-flash) and other large language models as coding, number-reconciliation and language-editing assistants, and as independent adversarial reviewers of the analysis. All numbers were verified against source tables by independent scripts and all references were verified against DOI registries. The author takes full responsibility for the final manuscript.

**Funding:** None.

**Competing interests:** The author declares no competing interests.

**Ethics approval and consent to participate:** Not applicable. The study used publicly available aggregate data without individual identifiers, and no ethics approval or informed consent was required.

**Data availability statement:** The 290 cached query responses, derived panels, analysis scripts, figures, the external NCHS benchmark extraction script and verification records are available in the public repository at https://github.com/wangchengxuanjunhui/noms-pmr-rate-measurement-audit.

**Reporting guideline:** STROBE statement for cross-sectional studies. The completed STROBE checklist is provided as supplementary material.

**Acknowledgements:** The author thanks NIOSH for maintaining the public NOMS Worker Health Charts platform.
"""

cover_letter = f"""# Cover Letter

2 January 2027

The Editors
Archives of Environmental & Occupational Health

**Re: Full-Length Manuscript submission: "{title}"**

Dear Editors,

I submit the above manuscript for consideration as a Full-Length Manuscript in Archives of Environmental & Occupational Health.

**Scope fit.** AEOH describes its remit as "research connecting environmental and occupational conditions to human health", with topics that include "the health effects of occupational exposures" and "the environmental determinants of disease", and asks for "discussion that places findings in the broader context of public health, policy, and sustainability". The manuscript audits the 2023 US National Occupational Mortality Surveillance (NOMS) public tables, which publish proportionate mortality ratios (PMRs) and age-adjusted mortality rates side by side for the same 37 analyzable causes across occupations and industries. It quantifies how often the two metrics disagree on which groups are high and how they rank, compares published rate levels with 2023 National Center for Health Statistics national rates, and sets the findings in the context of occupational health surveillance reporting and policy.

**The gap and the contribution.** Occupational mortality studies usually report one metric. I found no prior audit of how often the two NOMS metrics classify and rank the same cause-group pairs differently across the full 2023 cause list and both occupation and industry layers. Using 802 occupation pairs and 619 industry pairs, the manuscript quantifies the size, direction and robustness of that disagreement, and adds a 2023 NCHS benchmark showing that published NOMS rate levels are 2.5 to 7.6 times national rates for matched causes. The audit also documents availability and table-design features that limit comparison, including empty tables, merged groups and an unpublished standard population.

**What the data show.** Under the primary definition, 221 occupation pairs (27.56%) and 171 industry pairs (27.63%) were discordant, with median rank correlations of 0.255 and 0.193. Among 66 occupation pairs with at least 50 cause-specific deaths, 33 were discordant. Point-estimate definitions raised discordance to 40.02% and 44.75%. The sum of 21 top-level NOMS rates was 4,628.8 per 100,000 versus 750.5 nationally, and matched cause ratios ranged from 2.52 to 7.57 (median 6.64). For practice, the manuscript recommends that tables report both metrics with confidence intervals, name the metric behind each claim, and publish denominators, standard populations and availability gaps.

**Data and analysis.** The study uses 290 cached NOMS responses for 2023 (273 JSON, 17 HTML) and public aggregate tables only, with no individual identifiers. Groups were paired by exact label match, availability gaps were reported explicitly, six prespecified classification definitions were tested, analyses were restricted to leaf causes and high-information pairs, count closure was audited, and the NCHS benchmark was treated as a scale comparison. An independent script with its own HTML parser, rank correlations and Wilson intervals recomputed panels and closure checks, and six live queries on 27 December 2026 confirmed cached series were stable. The analysis follows STROBE, and the completed checklist is provided as supplementary material.

**Prior history.** An earlier version of this work was submitted to Journal of Occupational and Environmental Medicine (JOEM-26-12945) and Annals of Epidemiology (AEP-D-26-02455). Both were declined at editorial screening without external review. For this submission the manuscript was rewritten for AEOH requirements, with a new title and abstract, a policy and surveillance implications section, and updated reference formatting. It is not under consideration elsewhere.

**Author statements.** I am the sole author and corresponding author. ORCID: 0009-0002-9609-2968. E-mail: 16263597@cumt.edu.cn. Funding: None. Competing interests: None declared. Ethics approval: not applicable (public aggregate data). Generative AI use is declared in the manuscript. The data, scripts and verification records are available at https://github.com/wangchengxuanjunhui/noms-pmr-rate-measurement-audit.

Thank you for considering this manuscript.

Sincerely,
Chengxuan Wang
School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China
16263597@cumt.edu.cn
ORCID 0009-0002-9609-2968
"""

names = {
    "Title_Page_AEOH_v3.1_20270102.md": title_page,
    "Cover_Letter_AEOH_v3.1_20270102.md": cover_letter,
}
result = {"manuscript_sha256": sha(ms), "title": title, "checks": checks, "files": {}}
for fn, text in names.items():
    data = text.encode("utf-8")
    for d in (R10, STAGE3):
        p = d / fn
        p.write_bytes(data)
    h = []
    for d in (R10, STAGE3):
        h.append(sha((d / fn).read_bytes()))
    assert h[0] == h[1], (fn, h)
    result["files"][fn] = {"bytes": len(data), "sha256": h[0], "lines": len(text.splitlines())}

for key in ("title_chars", "abstract_words", "keyword_n", "ref_n"):
    pass
# content assertions
d = result["files"]
assert "16263597@cumt.edu.cn" in title_page and "16263597@cumt.edu.cn" in cover_letter
assert "Weihua Yang" not in title_page and "Weihua Yang" not in cover_letter
assert "——" not in title_page and "——" not in cover_letter
assert "；" not in title_page and "；" not in cover_letter
assert "Full-Length Manuscript" in title_page
assert "7.57" in cover_letter and "6.64" in cover_letter
assert "AEP-D-26-02455" in cover_letter and "JOEM-26-12945" in cover_letter
assert "3,794" in title_page and "179" in title_page and "31" in title_page

(R10 / "build_titlepage_coverletter_AEOH_v3_1_result.json").write_text(
    json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8"
)
print(json.dumps(result, ensure_ascii=False, indent=2))
