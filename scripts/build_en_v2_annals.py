# -*- coding: utf-8 -*-
"""Build Manuscript_en_v2_Annals.md for R-05 (Annals of Epidemiology Original Article standard).

- 正文目标 <= 3,000 词；结构摘要 <= 200 词（Purpose/Methods/Results/Conclusions 四标题）。
- Vancouver 方括号编号，按首现顺序；27 条文献含 5 条 Annals of Epidemiology 本刊自引与 1 条 NCHS 2023 外部对照源。
- 删除 JOEM Learning Outcomes 与 5 条 JOEM 自引；新增 Abbreviations 与 Elsevier 声明块（含生成式 AI 声明）。
"""
import re
from pathlib import Path

OUT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-职业死亡测量审计")
BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")

REFS = {
    "robinson2015": "Robinson CF, Walker JT, Sweeney MH, et al. Overview of the National Occupational Mortality Surveillance (NOMS) system: leukemia and acute myocardial infarction risk by industry and occupation in 30 US states 1985-1999, 2003-2004, and 2007. Am J Ind Med. 2015;58(2):123-137. doi:10.1002/ajim.22408",
    "dubrow1987": "Dubrow R, Sestito JP, Lalich NR, Burnett CA, Salg JA. Death certificate-based occupational mortality surveillance in the United States. Am J Ind Med. 1987;11(3):329-342. doi:10.1002/ajim.4700110309",
    "noms_whc": "National Institute for Occupational Safety and Health. Worker Health Charts: National Occupational Mortality Surveillance (NOMS). Atlanta, GA: NIOSH; 2026 [accessed 27 December 2026]. Available from: https://wwwn.cdc.gov/NIOSH-WHC/chart/noms",
    "noms_topic": "National Institute for Occupational Safety and Health. National Occupational Mortality Surveillance (NOMS). Atlanta, GA: NIOSH; 2026 [accessed 27 December 2026]. Available from: https://www.cdc.gov/niosh/topics/NOMS/",
    "schade1988": "Schade WJ, Swanson GM. Comparison of death certificate occupation and industry data with lifetime occupational histories obtained by interview: variations in the accuracy of death certificate entries. Am J Ind Med. 1988;14(2):121-136. doi:10.1002/ajim.4700140203",
    "giesinger2021": "Giesinger I, Li J, Takemoto EE, Brackbill RM, Cone JE, Qiao B, et al. Confirming mortality in a longitudinal exposure cohort: optimizing National Death Index search result processing. Ann Epidemiol. 2021;56:40-46. doi:10.1016/j.annepidem.2020.10.010",
    "decoufle1980": "Decouflé P, Thomas TL, Pickle LW. Comparison of the proportionate mortality ratio and standardized mortality ratio risk measures. Am J Epidemiol. 1980;111(3):263-269. doi:10.1093/oxfordjournals.aje.a112895",
    "miettinen1981": "Miettinen OS, Wang JD. An alternative to the proportionate mortality ratio. Am J Epidemiol. 1981;114(1):144-148. doi:10.1093/oxfordjournals.aje.a113161",
    "stewart1988": "Stewart W, Hunting K. Mortality odds ratio, proportionate mortality ratio, and healthy worker effect. Am J Ind Med. 1988;14(3):345-353. doi:10.1002/ajim.4700140312",
    "inskip1983": "Inskip H, Beral V, Fraser P, Haskey J. Methods for age-adjustment of rates. Stat Med. 1983;2(4):455-466. doi:10.1002/sim.4780020404",
    "arrighi1994": "Arrighi HM, Hertz-Picciotto I. The evolving concept of the healthy worker survivor effect. Epidemiology. 1994;5(2):189-196. doi:10.1097/00001648-199403000-00009",
    "ko2024": "Ko Y, Howard SC, Golden AP, French B. Adjustment for duration of employment in occupational epidemiology. Ann Epidemiol. 2024;94:33-41. doi:10.1016/j.annepidem.2024.04.006",
    "busey2021": "Busey AH, Asfaw A, Applebaum KM, O'Leary P, Tripodis Y, Fox MP, et al. Mortality following workplace injury: Quantitative bias analysis. Ann Epidemiol. 2021;64:155-160. doi:10.1016/j.annepidem.2021.09.015",
    "vyas2021": "Vyas MV, Fang J, Kapral MK, et al. Choice of time-scale in time-to-event analysis: evaluating age-dependent associations. Ann Epidemiol. 2021;62:69-76. doi:10.1016/j.annepidem.2021.06.006",
    "violanti2021": "Violanti JM, Steege A. Law enforcement worker suicide: an updated national assessment. Policing. 2021;44(1):18-31. doi:10.1108/PIJPSM-09-2019-0157",
    "mazurek2025a": "Mazurek JM, Syamlal G, Weissman DN. Idiopathic pulmonary fibrosis mortality by industry and occupation — United States, 2020-2022. MMWR Morb Mortal Wkly Rep. 2025;74(7):109-115. doi:10.15585/mmwr.mm7407a1",
    "mazurek2025b": "Mazurek JM, Dodd KE, Syamlal G, Blackley DJ, Weissman DN. Coal workers' pneumoconiosis-associated deaths — United States, 2020-2023. MMWR Morb Mortal Wkly Rep. 2025;74(41):627-633. doi:10.15585/mmwr.mm7441a1",
    "syamlal2022": "Syamlal G, Kurth LM, Dodd KE, Blackley DJ, Hall NB, Mazurek JM. Chronic obstructive pulmonary disease mortality by industry and occupation — United States, 2020. MMWR Morb Mortal Wkly Rep. 2022;71(49):1550-1554. doi:10.15585/mmwr.mm7149a3",
    "tanksley2025": "Tanksley PT, Barnes J, Blair JP, Martaindale MH. Mortality among law enforcement officers in the United States: a population-wide analysis of the National Occupational Mortality Surveillance data, 2020-2023. Lancet Reg Health Am. 2025;52:101270. doi:10.1016/j.lana.2025.101270",
    "lesinski2026": "Lesinski JD, Yi J, Ghias E, et al. Cancer mortality rates by detailed occupation among US working-age adults between 2020 and 2023: a population-based study. Lancet Oncol. 2026;27(1):79-89. doi:10.1016/S1470-2045(25)00593-5",
    "wingate2025": "Wingate KC, McCanlies E, Steege AL, Sieber WK, Dalsey E. Mortality of American Indian and Alaska Native workers by occupation and industry, 2020-2022. J Safety Res. 2025;95:455-467. doi:10.1016/j.jsr.2025.10.025",
    "billock2022": "Billock R, Steege A, Miniño A. COVID-19 mortality by usual occupation and industry: 46 states and New York City, United States, 2020. Hyattsville, MD: National Center for Health Statistics; 2022. doi:10.15620/cdc:120292",
    "billock2023": "Billock R, Steege A, Miniño A. Drug overdose mortality by usual occupation and industry: 46 states and New York City, United States, 2020. Hyattsville, MD: National Center for Health Statistics; 2023. doi:10.15620/cdc:128631",
    "gebreegziabher2023": "Gebreegziabher EA, Bui DP, Cummings KJ, Beckman J, Frederick M, Nguyen AD, et al. Temporal assessment of disparities in California COVID-19 mortality by industry: a population-based retrospective cohort study. Ann Epidemiol. 2023;87:51-59.e2. doi:10.1016/j.annepidem.2023.09.003",
    "strobe2007": "von Elm E, Altman DG, Egger M, Pocock SJ, Gøtzsche PC, Vandenbroucke JP. The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement: guidelines for reporting observational studies. PLoS Med. 2007;4(10):e296. doi:10.1371/journal.pmed.0040296",
    "wilson1927": "Wilson EB. Probable inference, the law of succession, and statistical inference. J Am Stat Assoc. 1927;22(158):209-212. doi:10.1080/01621459.1927.10502953",
    "nchs2026": "Kochanek KD, Murphy SL, Xu J, Arias E, Miniño AM. Deaths: final data for 2023. Natl Vital Stat Rep. 2026;75(8). doi:10.15620/cdc/252471",
}

TITLE = "Divergence between proportionate mortality ratios and age-adjusted rates in US occupational mortality surveillance, 2023: a cross-sectional measurement audit of the National Occupational Mortality Surveillance system"

ABSTRACT = {
    "Purpose": "To quantify disagreement between proportionate mortality ratios (PMRs) and age-adjusted mortality rates published together by the US National Occupational Mortality Surveillance (NOMS) system for 2023, and to compare NOMS rate levels with national rates.",
    "Methods": "Measurement audit of 290 cached NOMS responses covering 37 analysable causes, 802 occupation pairs and 619 industry pairs. Groups were classified high with interval-based definitions; Wilson 95% confidence intervals (CIs), Spearman rank correlations and all-cause composition checks were computed. NOMS All Occupations age-adjusted rates were compared with National Center for Health Statistics 2023 rates for 12 matched causes.",
    "Results": "Under the primary definition, 221 occupation pairs (27.56%) and 171 industry pairs (27.63%) were discordant; median rank correlations were 0.255 and 0.193. Among 66 occupation pairs with at least 50 cause-specific deaths, 33 were discordant. Point-estimate definitions raised discordance to 40.02% and 44.75%. The sum of top-level NOMS rates was 4,628.8 per 100,000 versus 750.5 nationally; matched cause ratios ranged from 2.52 to 7.57 (median 6.64).",
    "Conclusions": "PMRs and age-adjusted rates classify and rank groups differently, and NOMS rate levels are 2.5 to 7.6 times national rates. Reports should present both metrics with CIs and disclose denominator and platform gaps.",
}

KEYWORDS = "occupational mortality; proportionate mortality ratio; age-adjusted mortality rate; surveillance; measurement validity; data quality; United States"

BODY = (Path(__file__).parent / "v2_body_source.md").read_text(encoding="utf-8")

TABLES = r"""**Table 1. PMR and age-adjusted rate classifications for 37 analysable causes, NOMS 2023**

| Measure | Occupation layer | Industry layer |
|---|---:|---:|
| Analysable causes | 37 | 37 |
| Paired cause-group observations | 802 | 619 |
| Civilian groups per cause | 22 (maximum) | 18 (maximum) |
| PMR high, n (%) | 224 (27.93) | 165 (26.66) |
| PMR high, 95% CI | 24.94–31.13 | 23.32–30.28 |
| Rate high, n (%) | 143 (17.83) | 138 (22.29) |
| Rate high, 95% CI | 15.34–20.63 | 19.19–25.74 |
| Discordant, n (%) | 221 (27.56) | 171 (27.63) |
| Discordant, 95% CI | 24.58–30.75 | 24.25–31.28 |
| Both high, n (%) | 73 (9.10) | 66 (10.66) |
| PMR only high, n (%) | 151 (18.83) | 99 (15.99) |
| Rate only high, n (%) | 70 (8.73) | 72 (11.63) |
| Neither high, n (%) | 508 (63.34) | 382 (61.71) |
| Spearman ρ, median (IQR) | 0.255 (0.130–0.506) | 0.193 (0.043–0.394) |
| Spearman ρ, mean | 0.298 | 0.200 |
| Spearman ρ, minimum; maximum | −0.255; 0.929 | −0.605; 0.708 |
| Median ρ bootstrap 95% interval (descriptive) | 0.178–0.383 | 0.101–0.336 |
| Top-five overlap, mean | 1.78 | 2.14 |
| Top-ten overlap, mean | 5.62 | 6.38 |

Note. Definition A: PMR lower 95% CI >100 and rate lower 95% CI > All Occupations (occupation layer) or All Industries (industry layer) point estimate. Percentages are of paired observations; Wilson 95% CIs describe the spread across available pairs and are not cluster-adjusted; the cause-cluster bootstrap intervals are given in the text. Rank correlations are cause-level Spearman correlations; the bootstrap interval resamples the 37 cause-level correlations (10,000 resamples, seed 20261227) and is descriptive. n = 802 occupation pairs and 619 industry pairs.

**Table 2. Discordance under alternative classification definitions**

| Definition | Occupation discordant, n (%) (95% CI) | Industry discordant, n (%) (95% CI) |
|---|---|---|
| A. PMR lower CI >100; rate lower CI > All point estimate | 221 (27.56) (24.58–30.75) | 171 (27.63) (24.25–31.28) |
| B. PMR lower CI >100; rate lower CI > All upper CI | 222 (27.68) (24.70–30.88) | 162 (26.17) (22.86–29.77) |
| C. PMR point >100; rate point > All point | 321 (40.02) (36.69–43.46) | 277 (44.75) (40.88–48.69) |
| D. PMR lower CI >100; rate point > All point | 305 (38.03) (34.73–41.44) | 262 (42.33) (38.49–46.25) |
| E. PMR point >100; rate lower CI > All point | 339 (42.27) (38.90–45.72) | 260 (42.00) (41.98? placeholder) |
| F. Industry only: rate lower CI > All Occupations point | — | 172 (27.79) (24.40–31.44) |

Note. Values are Wilson 95% CIs for the percentage of pairs discordant under each definition. Denominators are 802 occupation pairs and 619 industry pairs. Definition F compares industry groups with the All Occupations aggregate; it is a cross-universe benchmark, not a like-for-like industry reference, and applies to the industry layer only.

**Table 3. Illustrative cause-group pairs with discordant or high-agreement classifications**

| Layer and cause | Group | PMR (95% CI) | PMR rank | Rate (95% CI) | Rate rank | All rate (95% CI) | Classification |
|---|---|---|---:|---:|---:|---|---|
| Occupation, suicide (020) | Computer and Mathematical | 170 (162–177) | 2 | 40.4 (21.2–59.6) | 7 | 35.5 (34.2–36.8) | PMR only high |
| Occupation, suicide (020) | Construction and Extraction | 115 (112–117) | 11 | 105.3 (87.7–123.0) | 1 | 35.5 (34.2–36.8) | Both high |
| Occupation, malignant neoplasms (021) | Legal | 115 (113–118) | 1 | 493.5 (293.8–693.1) | 22 | 965.9 (909.0–1022.8) | PMR only high |
| Occupation, all other diseases (040) | Installation, Maintenance, and Repair | 88 (87–90) | 21 | 1951.9 (976.9–2927.0) | 3 | 1023.5 (956.8–1090.2) | Neither high |
| Industry, colorectal cancer (027) | Real Estate, Rental, and Leasing | 113 (105–122) | 3 (tied highest) | 38.4 (27.7–49.2) | 17 | 76.9 (72.4–81.4) | PMR only high |
| Industry, suicide (020) | Utilities | 149 (136–162) | 1 | 100.6 (43.0–158.2) | 2 | 35.4 (34.1–36.7) | Both high |

Note. Ranks refer to the ordering within that layer and cause; higher PMR or rate receives rank 1. The industry colorectal PMR of 113 was tied among three industries; the rank shown is the deterministic label-order rank. Classification uses definition A. Rate units are deaths per 100,000. For 040, the rate lower limit 976.9 is below the All Occupations point estimate 1023.5, so the pair is not high by rate under definition A despite a point estimate near twice the All rate."""


def compress(nums):
    nums = sorted(set(nums))
    parts = []
    i = 0
    while i < len(nums):
        j = i
        while j + 1 < len(nums) and nums[j + 1] == nums[j] + 1:
            j += 1
        if j - i >= 2:
            parts.append(f"{nums[i]}–{nums[j]}")
        else:
            parts.extend(str(n) for n in nums[i:j + 1])
        i = j + 1
    return "[" + ",".join(parts) + "]"


def resolve(text):
    order = []

    def repl(m):
        keys = [k.strip() for k in m.group(1).split(",")]
        nums = []
        for k in keys:
            if k not in REFS:
                raise KeyError(k)
            if k not in order:
                order.append(k)
            nums.append(order.index(k) + 1)
        return compress(nums)

    out = re.sub(r"\{\{([^}]+)\}\}", repl, text)
    refs = "\n".join(f"{i+1}. {REFS[k]}" for i, k in enumerate(order))
    return out, refs, order


def count_words(s):
    s = re.sub(r"\[[0-9,–\-]+\]", " ", s)
    s = re.sub(r"[\*#`]", " ", s)
    return len([w for w in s.split() if re.search(r"[A-Za-z0-9]", w)])


def main():
    # fix placeholder erroneously drafted in Table 2 E industry CI -> keep exact from stage2
    global TABLES
    TABLES = TABLES.replace("260 (42.00) (41.98? placeholder)", "260 (42.00) (38.18–45.93)")
    if "placeholder" in TABLES:
        raise SystemExit("placeholder not replaced")

    body, refs, order = resolve(BODY)
    abstract = {k: v for k, v in ABSTRACT.items()}
    abs_words = sum(len(v.split()) for v in abstract.values())
    abs_words_with_headings = abs_words + sum(len(k.split()) for k in abstract)

    # body word counts by section
    sections = re.split(r"\n(?=## )", body)
    total_body = 0
    sec_counts = {}
    for sec in sections:
        title_m = re.match(r"## (.+)", sec)
        if not title_m:
            continue
        name = title_m.group(1).strip()
        if name in ("Introduction", "Methods", "Results", "Discussion", "Conclusions"):
            txt = sec[len(title_m.group(0)):]
            n = count_words(txt)
            sec_counts[name] = n
            total_body += n

    md = []
    md.append(f"# {TITLE}")
    md.append("")
    md.append("## Abstract")
    md.append("")
    for k in ("Purpose", "Methods", "Results", "Conclusions"):
        md.append(f"**{k}:** {abstract[k]}")
        md.append("")
    md.append(f"**Keywords:** {KEYWORDS}")
    md.append("")
    md.extend([body.strip(), ""])
    md.append("## References")
    md.append("")
    md.append(refs)
    md.append("")
    md.append("## Tables")
    md.append("")
    md.append(TABLES.strip())
    md.append("")
    # strip the duplicate references/tables/legends blocks from BODY: BODY included placeholders after Conclusions
    # find the part before '## References' in the resolved body and rebuild
    head = body.split("## Abbreviations")[0].rstrip()
    tail = body.split("## Abbreviations", 1)[1] if "## Abbreviations" in body else ""
    tail = "## Abbreviations" + tail
    # remove placeholder blocks in tail (References/Tables/Figure legends/Supplementary already separately handled)
    # Rebuild clean: title, abstract, intro–conclusions, abbreviations, declarations, refs, tables, figure legends, supplementary
    full = []
    full.append(f"# {TITLE}\n")
    full.append("## Abstract\n")
    for k in ("Purpose", "Methods", "Results", "Conclusions"):
        full.append(f"**{k}:** {abstract[k]}\n")
    full.append(f"**Keywords:** {KEYWORDS}\n")
    full.append(head.strip() + "\n")
    # declarations part from tail
    decl = tail
    # cut tail at '## References'
    decl = decl.split("## References")[0].strip()
    full.append(decl + "\n")
    full.append("## References\n")
    full.append(refs + "\n")
    full.append("## Tables\n")
    full.append(TABLES.strip() + "\n")
    # figure legends and supplementary from body
    fig_leg = "## Figure legends" + body.split("## Figure legends", 1)[1]
    full.append(fig_leg.strip() + "\n")
    out = "\n".join(full)
    # tidy multiple blank lines
    out = re.sub(r"\n{3,}", "\n\n", out).strip() + "\n"
    OUTJOIN = OUT / "Manuscript_en_v2_Annals.md"
    OUTJOIN.write_text(out, encoding="utf-8", newline="\n")

    print("sections", sec_counts, "TOTAL_BODY_WORDS", total_body)
    print("abstract words (body only)", abs_words, "with headings", abs_words_with_headings)
    print("refs order", len(order))
    print("self-cites Annals:", sum(1 for k in order if k in ("busey2021", "ko2024", "gebreegziabher2023", "giesinger2021", "vyas2021")))
    print("bytes", len(out.encode("utf-8")), "sha256", __import__("hashlib").sha256(out.encode("utf-8")).hexdigest())


if __name__ == "__main__":
    main()
