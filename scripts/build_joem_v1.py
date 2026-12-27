# -*- coding: utf-8 -*-
"""Build JOEM v1 conversion sources for B-22 (NOMS PMR vs age-adjusted rate audit)
from the frozen JOH v2 manuscript.

Outputs (written to 阶段3-B-职业死亡测量审计/):
  Manuscript_en_v1_JOEM.md   blinded main manuscript (JOEM Original Article format)
  Title_Page_JOEM.md         separate title page (only page with author information)
  Clinical_Relevance_JOEM.md separate file, <=50 words
  Table1_JOEM.md, Table2_JOEM.md, Table3_JOEM.md  separate table files
  Appendix_en_v1_JOEM.md     SDC 2 appendix header adapted (tables unchanged)
"""
import os
import re
import json
import hashlib

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = os.path.abspath(os.path.join(HERE, "..", "..", "..", "..", ".."))
PIPE = os.path.join(ROOT, "论文流水线")
S3 = os.path.join(PIPE, "阶段3-B-职业死亡测量审计")
JOH = os.path.join(S3, "Manuscript_en_v2_JOH.md")
APP_JOH = os.path.join(S3, "Appendix_en_v2_JOH.md")

txt = open(JOH, encoding="utf-8").read()


def sha(path):
    return hashlib.sha256(open(path, "rb").read()).hexdigest()


def section(name):
    m = re.search(r"^## " + re.escape(name) + r"\n(.*?)(?=^## |\Z)", txt, flags=re.M | re.S)
    if not m:
        raise SystemExit("section not found: " + name)
    return m.group(1).strip("\n")


title_line = txt.splitlines()[0].strip()
assert title_line.startswith("# ")
title = title_line[2:].strip()

# ---------------------------------------------------------------- abstract (<=135 words)
ABSTRACT = """**Objective:** To quantify disagreement between proportionate mortality ratios (PMRs) and age-adjusted mortality rates published together by the US National Occupational Mortality Surveillance (NOMS) system in 2023.

**Methods:** Measurement audit of 290 cached NOMS responses covering 37 analysable causes, 802 occupation pairs and 619 industry pairs. Groups were classified as high under interval-based definitions; Wilson 95% confidence intervals, Spearman rank correlations and all-cause composition checks were computed.

**Results:** Under the primary definition, 27.56% of occupation pairs and 27.63% of industry pairs were discordant; median rank correlations were 0.255 and 0.193. Among 66 occupation pairs with at least 50 cause-specific deaths, 33 were discordant. Point-estimate definitions raised discordance to 40.02% and 44.75%.

**Conclusions:** PMRs and age-adjusted rates classify and rank occupational groups differently. Reports should present both metrics with confidence intervals and disclose platform gaps."""

KEYWORDS = "occupational mortality; proportionate mortality ratio; age-adjusted mortality rate; surveillance; data quality; United States"

LEARNING = """Upon completion of this article, the reader will be able to:

- Describe how often proportionate mortality ratios (PMRs) and age-adjusted mortality rates in the 2023 US National Occupational Mortality Surveillance tables classified the same occupation or industry group differently.
- Compare PMR-based and rate-based rankings of occupation and industry groups across 37 causes and estimate their rank agreement.
- Apply both metrics with confidence intervals and document missing PMR tables and label mismatches when reporting occupational mortality surveillance."""

# ---------------------------------------------------------------- introduction edit
intro = section("Introduction")
old_joh = ("Journal of Occupational Health has published related work on occupational mortality across occupational classes [21], "
           "suicide mortality by occupation [22,25], mortality by employment history [23] and the occupational cancer burden "
           "estimated from age-standardized death rates [24]. Most of these studies report one metric and few compare PMR and "
           "rate classifications directly.")
new_joem = ("Journal of Occupational and Environmental Medicine has published related work on occupational mortality and "
            "surveillance, including a proportionate mortality study of Utah firefighters [21], a statewide surveillance series of "
            "work-related asthma deaths [22], an analysis of occupational and non-occupational factors in lung cancer mortality "
            "in the Swiss working population [23], and a comparison of workers' compensation claims with federal mine-safety "
            "surveillance data [24]. Most of these studies report one metric, and few compare the classifications that PMRs "
            "and rates produce for the same groups.")
assert old_joh in intro, "JOH self-citation sentence not found verbatim"
intro = intro.replace(old_joh, new_joem)

# ---------------------------------------------------------------- methods edit
methods = section("Methods")
old_strobe = "The manuscript follows the STROBE reporting guideline for cross-sectional studies [26]."
new_strobe = ("The manuscript follows the STROBE reporting guideline for cross-sectional studies [25], and the completed "
              "checklist with manuscript locations is provided as Supplemental Digital Content (see Checklist, SDC 1).")
assert old_strobe in methods, "STROBE sentence not found"
methods = methods.replace(old_strobe, new_strobe)
assert "Wilson 95% confidence intervals [27]" in methods
methods = methods.replace("Wilson 95% confidence intervals [27]", "Wilson 95% confidence intervals [26]")

# ---------------------------------------------------------------- results edit: strip tables, add SDC callouts
results_raw = section("Results")


def strip_tables(sec):
    lines = sec.split("\n")
    out = []
    tables = {}
    cur = None
    cur_num = None
    for ln in lines:
        m = re.match(r"\*\*Table (\d)\.", ln)
        if m:
            if cur is not None:
                tables[cur_num] = "\n".join(cur).rstrip() + "\n"
            cur = [ln]
            cur_num = m.group(1)
            continue
        if cur is not None:
            if ln.startswith("### "):
                tables[cur_num] = "\n".join(cur).rstrip() + "\n"
                cur = None
                cur_num = None
                out.append(ln)
            else:
                cur.append(ln)
            continue
        out.append(ln)
    if cur is not None:
        tables[cur_num] = "\n".join(cur).rstrip() + "\n"
    return "\n".join(out), tables


results, tables = strip_tables(results_raw)
assert sorted(tables.keys()) == ["1", "2", "3"], tables.keys()
results = re.sub(r"\n{3,}", "\n\n", results)

reps = [
    ("Thirty-seven of 42 causes met the analysability criterion (Appendix Table A1).",
     "Thirty-seven of 42 causes met the analysability criterion (see Table A1, SDC 2, which reports the availability of all 42 cause categories)."),
    ("at least 0.7 for only 5 and 1, respectively (Appendix Table A2).",
     "at least 0.7 for only 5 and 1, respectively (Table A2, SDC 2)."),
    ("The range from 26% to 28% under the interval-based definitions and 38% to 45% under point-estimate definitions shows that the primary result is not produced by treating borderline values as significant.",
     "The range from 26% to 28% under the interval-based definitions and 38% to 45% under point-estimate definitions shows that the primary result is not produced by treating borderline values as significant. Table A3 (SDC 2) reports the PMR-high and rate-high counts for each definition."),
    ("(Appendix Table A4).", "(Table A4, SDC 2)."),
    ("(Figure 3B–C; Appendix Table A5)", "(Figure 3B–C; Table A5, SDC 2)"),
    ("(Figure 3D; Appendix Table A5.2)", "(Figure 3D; Table A5.2, SDC 2)"),
    ("while its rate table was populated (2023 All Occupations rate 46.1; 95% CI 45.5–46.7; 76,578 deaths).",
     "while its rate table was populated (2023 All Occupations rate 46.1; 95% CI 45.5–46.7; 76,578 deaths; cross-year series in Table A7, SDC 2)."),
    ("Appendix Table A6 lists closure checks, excluded causes and unmatched labels; Appendix Table A8 shows",
     "Table A6 (SDC 2) lists closure checks, excluded causes and unmatched labels; Table A8 (SDC 2) shows"),
    ("Figures 1 and 2 summarise classification, rank agreement and the six examples.",
     "Figure 1 summarises classification and rank agreement, and Figure 2 shows the six examples."),
]
for a, b in reps:
    assert a in results, "results token not found: " + a[:80]
    results = results.replace(a, b)
assert "Appendix Table" not in results, "leftover Appendix Table in results"

# ---------------------------------------------------------------- discussion edit: pull limitations out
disc = section("Discussion")
disc_paras = [p.strip() for p in disc.split("\n\n") if p.strip()]
assert disc_paras[-1].startswith("Strengths of this audit include"), disc_paras[-1][:80]
limitations = disc_paras[-1]
disc_body = "\n\n".join(disc_paras[:-1])
anchor = ("NIOSH's topic-page caveats that PMR above 100 does not imply causation and may bias risk estimates toward the "
          "null [2] are consistent with our findings.")
assert anchor in disc_body, "discussion anchor not found"
add_sent = (" A related cross-system comparison of workers' compensation claims and federal mine-safety data also showed "
            "that counts and rates depend on the surveillance system even when trends and injury patterns are similar [24].")
disc_body = disc_body.replace(anchor, anchor + add_sent)

conclusions = section("Conclusions")

# ---------------------------------------------------------------- references (JOEM: 26 refs, 5 JOEM self-cites, DOI hyperlinks)
refs = []
refs.append("National Institute for Occupational Safety and Health. Worker Health Charts: National Occupational Mortality Surveillance (NOMS). Atlanta, GA: NIOSH; 2026 [accessed 27 December 2026]. Available from: https://wwwn.cdc.gov/NIOSH-WHC/chart/noms")
refs.append("National Institute for Occupational Safety and Health. National Occupational Mortality Surveillance (NOMS). Atlanta, GA: NIOSH; 2026 [accessed 27 December 2026]. Available from: https://www.cdc.gov/niosh/topics/NOMS/")
refs.append("Robinson CF, Walker JT, Sweeney MH, et al. Overview of the National Occupational Mortality Surveillance (NOMS) system: leukemia and acute myocardial infarction risk by industry and occupation in 30 US states 1985-1999, 2003-2004, and 2007. Am J Ind Med. 2015;58(2):123-137. doi: [10.1002/ajim.22408](https://doi.org/10.1002/ajim.22408)")
refs.append("Dubrow R, Sestito JP, Lalich NR, Burnett CA, Salg JA. Death certificate-based occupational mortality surveillance in the United States. Am J Ind Med. 1987;11(3):329-342. doi: [10.1002/ajim.4700110309](https://doi.org/10.1002/ajim.4700110309)")
refs.append("Schade WJ, Swanson GM. Comparison of death certificate occupation and industry data with lifetime occupational histories obtained by interview: variations in the accuracy of death certificate entries. Am J Ind Med. 1988;14(2):121-136. doi: [10.1002/ajim.4700140203](https://doi.org/10.1002/ajim.4700140203)")
refs.append("Decouflé P, Thomas TL, Pickle LW. Comparison of the proportionate mortality ratio and standardized mortality ratio risk measures. Am J Epidemiol. 1980;111(3):263-269. doi: [10.1093/oxfordjournals.aje.a112895](https://doi.org/10.1093/oxfordjournals.aje.a112895)")
refs.append("Miettinen OS, Wang JD. An alternative to the proportionate mortality ratio. Am J Epidemiol. 1981;114(1):144-148. doi: [10.1093/oxfordjournals.aje.a113161](https://doi.org/10.1093/oxfordjournals.aje.a113161)")
refs.append("Stewart W, Hunting K. Mortality odds ratio, proportionate mortality ratio, and healthy worker effect. Am J Ind Med. 1988;14(3):345-353. doi: [10.1002/ajim.4700140312](https://doi.org/10.1002/ajim.4700140312)")
refs.append("Inskip H, Beral V, Fraser P, Haskey J. Methods for age-adjustment of rates. Stat Med. 1983;2(4):455-466. doi: [10.1002/sim.4780020404](https://doi.org/10.1002/sim.4780020404)")
refs.append("Arrighi HM, Hertz-Picciotto I. The evolving concept of the healthy worker survivor effect. Epidemiology. 1994;5(2):189-196. doi: [10.1097/00001648-199403000-00009](https://doi.org/10.1097/00001648-199403000-00009)")
refs.append("Rayhall C, Hawkins D. Occupational differences in deaths of despair in the United States, using data from the National Occupational Mortality Surveillance System. J Occup Environ Med. 2022;64(4):356-360. doi: [10.1097/JOM.0000000000002435](https://doi.org/10.1097/JOM.0000000000002435)")
refs.append("Violanti JM, Steege A. Law enforcement worker suicide: an updated national assessment. Policing. 2021;44(1):18-31. doi: [10.1108/PIJPSM-09-2019-0157](https://doi.org/10.1108/PIJPSM-09-2019-0157)")
refs.append("Tanksley PT, Barnes J, Blair JP, Martaindale MH. Mortality among law enforcement officers in the United States: a population-wide analysis of the National Occupational Mortality Surveillance data, 2020-2023. Lancet Reg Health Am. 2025;52:101270. doi: [10.1016/j.lana.2025.101270](https://doi.org/10.1016/j.lana.2025.101270)")
refs.append("Wingate KC, McCanlies E, Steege AL, Sieber WK, Dalsey E. Mortality of American Indian and Alaska Native workers by occupation and industry, 2020-2022. J Safety Res. 2025;95:455-467. doi: [10.1016/j.jsr.2025.10.025](https://doi.org/10.1016/j.jsr.2025.10.025)")
refs.append("Billock R, Steege A, Miniño A. COVID-19 mortality by usual occupation and industry: 46 states and New York City, United States, 2020. Hyattsville, MD: National Center for Health Statistics; 2022. doi: [10.15620/cdc:120292](https://doi.org/10.15620/cdc:120292)")
refs.append("Billock R, Steege A, Miniño A. Drug overdose mortality by usual occupation and industry: 46 states and New York City, United States, 2020. Hyattsville, MD: National Center for Health Statistics; 2023. doi: [10.15620/cdc:128631](https://doi.org/10.15620/cdc:128631)")
refs.append("Mazurek JM, Syamlal G, Weissman DN. Idiopathic pulmonary fibrosis mortality by industry and occupation — United States, 2020-2022. MMWR Morb Mortal Wkly Rep. 2025;74(7):109-115. doi: [10.15585/mmwr.mm7407a1](https://doi.org/10.15585/mmwr.mm7407a1)")
refs.append("Mazurek JM, Dodd KE, Syamlal G, Blackley DJ, Weissman DN. Coal workers' pneumoconiosis-associated deaths — United States, 2020-2023. MMWR Morb Mortal Wkly Rep. 2025;74(41):627-633. doi: [10.15585/mmwr.mm7441a1](https://doi.org/10.15585/mmwr.mm7441a1)")
refs.append("Syamlal G, Kurth LM, Dodd KE, Blackley DJ, Hall NB, Mazurek JM. Chronic obstructive pulmonary disease mortality by industry and occupation — United States, 2020. MMWR Morb Mortal Wkly Rep. 2022;71(49):1550-1554. doi: [10.15585/mmwr.mm7149a3](https://doi.org/10.15585/mmwr.mm7149a3)")
refs.append("Lesinski JD, Yi J, Ghias E, et al. Cancer mortality rates by detailed occupation among US working-age adults between 2020 and 2023: a population-based study. Lancet Oncol. 2026;27(1):79-89. doi: [10.1016/S1470-2045(25)00593-5](https://doi.org/10.1016/S1470-2045(25)00593-5)")
refs.append("Shi Y, Hart D, Bissonette N, Lunt K, Sheng X. Mortality patterns among Utah firefighters, 2001–2024: a proportionate mortality study. J Occup Environ Med. 2026 Aug 21. Epub ahead of print. doi: [10.1097/JOM.0000000000003864](https://doi.org/10.1097/JOM.0000000000003864)")
refs.append("Rosenman KD, Reilly MJ. Work-related asthma mortality, Michigan 2003–2023. J Occup Environ Med. 2025;67(6):459-461. doi: [10.1097/JOM.0000000000003377](https://doi.org/10.1097/JOM.0000000000003377)")
refs.append("Bovio N, Wild P, Guseva Canu I. Lung cancer mortality in the Swiss working population: the effect of occupational and non-occupational factors. J Occup Environ Med. 2021;63(12):1029-1036. doi: [10.1097/JOM.0000000000002302](https://doi.org/10.1097/JOM.0000000000002302)")
refs.append("Heberger JR, Wurzelbacher SJ. Mining injuries 2012–2019: using workers' compensation claims data from 35 states to identify rates and costs associated by nature of injury, event/exposure, and body part affected. J Occup Environ Med. 2024;66(5):e160-e175. doi: [10.1097/JOM.0000000000003067](https://doi.org/10.1097/JOM.0000000000003067)")
refs.append("von Elm E, Altman DG, Egger M, Pocock SJ, Gøtzsche PC, Vandenbroucke JP. The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement: guidelines for reporting observational studies. PLoS Med. 2007;4(10):e296. doi: [10.1371/journal.pmed.0040296](https://doi.org/10.1371/journal.pmed.0040296)")
refs.append("Wilson EB. Probable inference, the law of succession, and statistical inference. J Am Stat Assoc. 1927;22(158):209-212. doi: [10.1080/01621459.1927.10502953](https://doi.org/10.1080/01621459.1927.10502953)")
assert len(refs) == 26, len(refs)
refs_block = "\n".join(f"{i}. {r}" for i, r in enumerate(refs, 1))

figleg = section("Figure legends")
old_supp = "\n\n**Supplementary material.** Appendix Tables A1–A8 (Appendix_en_v2_JOH.md) and STROBE checklist (STROBE_checklist_en_v2_JOH.md)."
assert old_supp in figleg
figleg = figleg.replace(old_supp, "")

SDC_LIST = """**List of Supplemental Digital Content**

Supplemental Digital Content 1.pdf. STROBE checklist with manuscript locations (Checklist, SDC 1).

Supplemental Digital Content 2.pdf. Supplementary Appendix: Tables A1–A8 (Table, SDC 2)."""

# ---------------------------------------------------------------- assemble main manuscript
parts = [
    "# " + title,
    "## Abstract",
    ABSTRACT,
    "**Keywords:** " + KEYWORDS,
    "## Learning Outcomes",
    LEARNING,
    "## Introduction",
    intro,
    "## Methods",
    methods,
    "## Results",
    results.strip("\n"),
    "## Discussion",
    disc_body,
    "## Conclusions",
    conclusions,
    "## Limitations",
    limitations,
    "## References",
    refs_block,
    "## Figure legends",
    figleg,
    SDC_LIST,
]
main_md = "\n\n".join(parts).rstrip() + "\n"

# word counts
def wc(s):
    return len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'’\-–—×−.%/]*|[ρτ]", s))

abstract_words = wc(ABSTRACT)
learning_words = wc(LEARNING)
main_prose = "\n\n".join([intro, methods, results.strip("\n"), disc_body, conclusions, limitations])
main_words = wc(main_prose)
clinical = ("Occupational clinicians who cite occupational mortality data should not treat a high proportionate mortality ratio as a high risk ranking. "
            "Presenting proportionate mortality ratios and age-adjusted rates together, with confidence intervals, prevents misleading comparisons "
            "and clarifies which metric supports a workplace health claim.")
clinical_words = wc(clinical)
learning_bullets = [l[2:].strip() for l in LEARNING.splitlines() if l.startswith("- ")]

# ---------------------------------------------------------------- title page
TITLE_PAGE = f"""# Title Page

**Manuscript title:** {title}

**Running Head:** PMR vs age-adjusted rates in NOMS 2023

**Article type:** Original Article

**Byline:** WANG, Chengxuan, B.Eng. candidate, ORCID 0009-0002-9609-2968

**Affiliation:** School of Safety Engineering, China University of Mining and Technology, No. 1 Daxue Road, Tongshan District, Xuzhou 221116, Jiangsu, China

**Corresponding Author:** Chengxuan Wang

**Corresponding Author Work Address:** School of Safety Engineering, China University of Mining and Technology, No. 1 Daxue Road, Tongshan District, Xuzhou 221116, Jiangsu, China

**Corresponding Author Work Telephone:** +86 516 8359 0533 (School of Safety Engineering office)

**Corresponding Author Work Email:** 16263597@cumt.edu.cn

**Funding Sources for ALL Authors:** NONE DECLARED

**Conflict of Interest for ALL Authors:** NONE DECLARED

## Acknowledgments

**Sources of support:** No funding or other support was received for this work.

**Specific Author Contributions:** Chengxuan Wang: Conceptualization, Methodology, Software, Validation, Formal analysis, Investigation, Data curation, Visualization, Writing – original draft, Writing – review & editing, Project administration.

**Reference verification:** Chengxuan Wang checked every reference and confirmed the authenticity of every reference.

**Data Availability:** The 290 frozen WHC NOMS query responses, derived panels, analysis code, figures, appendices and verification outputs are available in the public GitHub repository at https://github.com/wangchengxuanjunhui/noms-pmr-rate-measurement-audit. The source data are publicly available from the NIOSH Worker Health Charts at https://wwwn.cdc.gov/NIOSH-WHC/chart/noms and the NOMS topic page at https://www.cdc.gov/niosh/topics/NOMS/. The repository contains no individual-level data.

**EQUATOR Network reporting guideline:** The manuscript follows the STROBE statement for cross-sectional studies; the completed checklist is provided as Supplemental Digital Content 1 (SDC 1).

**Thesis information:** Not applicable; the work is not part of a thesis.

**Use of AI:** The author used DeepSeek Harness (an AI coding and writing assistant) to support Python analysis scripting, number reconciliation, reference formatting checks and English language editing. The study design, classification definitions, data interpretation, final wording and all reported numbers were checked against the frozen source data by the author, who takes full responsibility for the content. AI was not an author and is not listed as an author.

**Ethical considerations:** This study used publicly available aggregate data from the NIOSH Worker Health Charts with no individual identifiers; institutional review board approval and informed consent were not required. No individual-level or identifiable information is reported.

**Word count:** {main_words:,} words (Introduction through Limitations, excluding section headings, abstract, learning outcomes, references, tables and figure legends)

**Display items:** 3 tables and 3 figures; 2 files of Supplemental Digital Content (STROBE checklist; Supplementary Appendix Tables A1–A8).
"""

CLINICAL = f"""# Clinical Relevance

{clinical}
"""

# ---------------------------------------------------------------- write files
out = {}
p_main = os.path.join(S3, "Manuscript_en_v1_JOEM.md")
p_title = os.path.join(S3, "Title_Page_JOEM.md")
p_clin = os.path.join(S3, "Clinical_Relevance_JOEM.md")
p_app = os.path.join(S3, "Appendix_en_v1_JOEM.md")
open(p_main, "w", encoding="utf-8", newline="\n").write(main_md)
open(p_title, "w", encoding="utf-8", newline="\n").write(TITLE_PAGE.rstrip() + "\n")
open(p_clin, "w", encoding="utf-8", newline="\n").write(CLINICAL.rstrip() + "\n")
out["Manuscript_en_v1_JOEM.md"] = {"bytes": os.path.getsize(p_main), "sha256": sha(p_main)}
out["Title_Page_JOEM.md"] = {"bytes": os.path.getsize(p_title), "sha256": sha(p_title)}
out["Clinical_Relevance_JOEM.md"] = {"bytes": os.path.getsize(p_clin), "sha256": sha(p_clin)}

for n in ("1", "2", "3"):
    p_tab = os.path.join(S3, f"Table{n}_JOEM.md")
    content = tables[n].strip("\n") + "\n"
    open(p_tab, "w", encoding="utf-8", newline="\n").write(content)
    out[f"Table{n}_JOEM.md"] = {"bytes": os.path.getsize(p_tab), "sha256": sha(p_tab)}

# appendix: header-only adaptation
app = open(APP_JOH, encoding="utf-8").read()
old_h1 = "# Supplementary Appendix"
old_hdr = "**Manuscript:** Manuscript_en_v2_JOH.md  **Target journal:** Journal of Occupational Health (Original Article)  **Date:** 27 December 2026"
assert old_h1 in app and old_hdr in app
app = app.replace(old_h1, "# Supplementary Appendix (SDC 2)", 1)
app = app.replace(old_hdr, "**Manuscript:** Manuscript_en_v1_JOEM.md  **Target journal:** Journal of Occupational and Environmental Medicine (Original Article)  **SDC:** 2  **Date:** 27 December 2026", 1)
open(p_app, "w", encoding="utf-8", newline="\n").write(app)
out["Appendix_en_v1_JOEM.md"] = {"bytes": os.path.getsize(p_app), "sha256": sha(p_app)}

meta = {
    "built_from": "Manuscript_en_v2_JOH.md",
    "source_sha256": sha(JOH),
    "abstract_words": abstract_words,
    "learning_words": learning_words,
    "learning_bullets": len(learning_bullets),
    "main_words": main_words,
    "clinical_words": clinical_words,
    "keywords": len([k for k in KEYWORDS.split(";") if k.strip()]),
    "references": len(refs),
    "tables": len(tables),
    "outputs": out,
}
meta_path = os.path.join(HERE, "build_joem_v1_meta.json")
json.dump(meta, open(meta_path, "w", encoding="utf-8"), ensure_ascii=False, indent=2)
print(json.dumps(meta, ensure_ascii=False, indent=2))
