# PMR and Age-Adjusted Rate Disagreement in US Occupational Mortality, 2023

## Abstract

Proportionate mortality ratios (PMRs) and age-adjusted mortality rates are published side by side in US National Occupational Mortality Surveillance (NOMS), yet how often they disagree is unknown. We analysed 290 cached NOMS responses for 2023 covering 37 analyzable causes, 802 occupation pairs and 619 industry pairs. Groups were classified high by interval criteria; discordance, rank agreement, all-cause composition and levels versus National Center for Health Statistics rates were quantified. Under the primary definition, 221 occupation pairs (27.56%) and 171 industry pairs (27.63%) were discordant; median rank correlations were 0.255 and 0.193. Among 66 occupation pairs with ≥50 cause-specific deaths, 33 were discordant. Point-estimate definitions raised discordance to 40.02% and 44.75%. The sum of 21 top-level NOMS rates was 4,628.8 per 100,000 versus 750.5 nationally; matched cause ratios ranged from 2.52 to 7.57 (median 6.64). PMRs and age-adjusted rates classify and rank groups differently, and NOMS rate levels are 2.5 to 7.6 times national rates for matched causes. Reports should present both metrics with confidence intervals, name the metric supporting each claim, and document denominators, standard populations and availability gaps.

**Keywords:** occupational mortality; proportionate mortality ratio; age-adjusted mortality rate; surveillance; measurement validity; data quality; United States

## Introduction

Occupational mortality surveillance uses death certificates to monitor causes of death by occupation and industry. In the United States, the National Occupational Mortality Surveillance (NOMS) system, maintained by the National Institute for Occupational Safety and Health (NIOSH), links death-certificate occupation and industry codes to cause-of-death records [1,2] and publishes tables through Worker Health Charts (WHC) [3,4]. How these tables classify groups and order causes is a measurement question [1,2].

Death-certificate occupation and industry are recorded by funeral directors or attending physicians; agreement with lifetime histories is moderate [5], record linkage adds error [6], and usual-occupation recording assigns one job to a working life, as in lifetime occupation assignment in older cohorts [7]. NOMS publishes proportionate mortality ratios (PMRs) alongside age-adjusted mortality rates, but the metrics are not interchangeable [8–10]. A PMR divides a cause's share of deaths in a group by its share among all workers, multiplied by 100; because its denominator is all-cause deaths, an elevated PMR can reflect a high absolute rate, a low burden of other causes, or both [10]. Age-adjusted rates divide cause-specific deaths by a Current Population Survey (CPS) workforce denominator and adjust for age [3,11]. Healthy worker survivor effects, employment duration, unmeasured confounding and age time scale complicate comparisons [12–15].

Recent studies often report one metric only: PMRs for law-enforcement suicide and several MMWR causes [16–19], age-adjusted PMRs [20], single-cause rates and PMRs [21,22], or rates only [23,24]. Industry analyses using death certificates and CPS denominators show sensitivity to the denominator [25]. Occupational respiratory mortality analyses by industry and occupation [26], national carcinogen exposure estimation [27] and fatal work accident analyses by decedent age [28] show how single-metric comparisons and age structure shape surveillance.

Earlier work established theoretical differences between PMRs and standardized mortality ratios but did not quantify classification agreement across the current full cause list and both layers or compare rate levels with national rates. This audit of 2023 NOMS public tables asks: (1) how often PMRs and age-adjusted rates disagree on the high classification and in which direction; (2) how correlated rankings are and how many groups enter top lists; (3) whether disagreement persists under alternative definitions and high-information groups; and (4) how all-cause composition and rate levels relative to national rates condition interpretation, and what availability gaps affect comparison. We used public aggregate tables only and do not estimate causal effects.

## Methods

### Study design and data source

We audited public aggregate NOMS 2023 tables in NIOSH Worker Health Charts [3,4]. Data were accessed on 27 December 2026; 290 query responses (273 JSON, 17 HTML) were stored with SHA-256 hashes. The 2023 cross-section covers decedents aged 18–90 with usual industry or occupation from 50 states and the District of Columbia; aggregate data contain no identifiers and required no ethics approval or consent. The manuscript follows STROBE [29]; the checklist is Supplementary Material.

### Data applicability

Of 42 cause categories, 37 were analyzable (three group-level, 34 leaf); causes 022, 023, 037 and 042 returned empty tables in 2023, and drug overdose (045) returned an empty PMR table but a populated rate table. Occupation PMR tables list 24 groups (22 civilian, Military, Housewife) and rate tables 23; industry tables list 21 PMR and 20 rate groups, with two PMR groups merged so at most 18 civilian groups match. Groups were paired by exact label; All Occupations, All Industries, Military and Housewife were excluded from primary pairs. A cause was analyzable with at least eight matched groups, yielding 802 occupation and 619 industry pairs (available-case, visible pairs). Because the rate divides deaths by the CPS population of that group [3], while deaths cover ages 18–90 with an undocumented standard population, NOMS rates are not conventional population rates; we added an external benchmark.

### Metrics and definitions

PMRs and rates per 100,000 are age-adjusted with 95% confidence intervals (CIs) [3,4]. Under primary definition A, a group was high when the PMR lower 95% limit exceeded 100 and, separately, when the rate lower 95% limit exceeded the All Occupations (or All Industries) point estimate; a pair was discordant when one metric classified it high and the other did not. Rule A is a fixed-threshold descriptive rule, not a test of a rate difference. Definitions B–F used the All aggregate upper limit for the rate (B), point estimates for both (C), PMR interval or point paired with rate point or interval (D, E), and All Occupations as a cross-universe industry benchmark (F). All definitions were prespecified.

### Statistical measurement

We report pair counts, percentages, direction categories and Wilson 95% CIs [30]. Per cause and layer we computed Spearman correlation between PMR and rate rankings (median, quartiles, extremes) and counted correlations below 0, 0.5 and 0.7 thresholds. Bootstrap intervals used 10,000 resamples of 37 cause-level correlations (seed 20261227) and 10,000 cause-cluster resamples. Top-five and top-ten overlap was compared with random expectation (k²/n). For the composition check, (PMR/100)/(group rate/All rate) equals the All-to-group all-cause mortality ratio for crude rates and approximates it after age adjustment; we correlated the log implied factor with log all-cause mortality ratio and compared crude with published age-adjusted PMRs for suicide (020).

### External benchmark

We compared NOMS All Occupations 2023 rates with final 2023 NCHS age-adjusted death rates [31] per 100,000 U.S. standard population. Twelve NOMS causes matched same-named NCHS leading causes (codes in Supplementary Table A9); motor vehicle (033) and other accidents (039) were combined for NCHS unintentional injuries, and drug overdose (045) was compared with NCHS drug-induced causes because ICD-10 definitions differ. With no NOMS all-cause row, we summed the 21 mutually exclusive top-level cause rates (codes in Supplementary Table A9) to approximate the All Occupations all-cause rate. Ratios are descriptive; we correlated the log ratio with cause-level discordance.

### Robustness and verification

Prespecified checks were definition sensitivity; special groups; 34 leaf causes; high-information pairs (rate CI relative width (upper limit − lower limit)/estimate below 50% or at least 50 deaths); 18-group industry reference; cross-year description of six causes (007, 045, 020, 002, 033, 039); and All Occupations versus All Industries rates across 38 causes. We audited cross-table arithmetic (group deaths against all-cause totals, group populations against aggregate populations, PMR-table against rate-table totals). Analyses used Python 3.14 (standard libraries, NumPy); plans and scripts are in a public repository. An independent script with its own HTML parser, rank correlations and Wilson intervals recomputed panels and closure checks; six live queries on 27 December 2026 confirmed cached series were stable.

## Results

### Data coverage and paired groups

Thirty-seven of 42 causes were analyzable (Supplementary Table A1); the occupation layer contributed 802 pairs from 22 civilian groups and the industry layer 619 pairs from 18 groups. Drug overdose (045) had an All Occupations rate of 46.1 per 100,000 (95% CI 45.5–46.7) and 76,578 deaths.

### Agreement and disagreement between the two metrics

Under definition A (Table 1), PMR classified 224 of 802 occupation pairs (27.93%; 95% CI 24.94–31.13) high and the rate 143 (17.83%); 221 (27.56%; 24.58–30.75) were discordant. In industry, PMR classified 165 of 619 (26.66%), the rate 138 (22.29%), and 171 (27.63%; 24.25–31.28) were discordant; PMR classified more pairs high in both layers (cause-cluster bootstrap intervals 23.46–32.03, 23.62–31.57).

### Rank agreement and illustrative reversals

Rank agreement was weak: median Spearman correlation per cause was 0.255 (IQR 0.130–0.506; range −0.255 to 0.929) in occupation and 0.193 (IQR 0.043–0.394; range −0.605 to 0.708) in industry; correlations were negative for 6 and 9 causes, below 0.5 for 27 and 32, and at least 0.7 for 5 and 1 (Supplementary Table A2). Top-five lists shared 1.78 and 2.14 groups, top-ten 5.62 and 6.38, versus random expectations 1.16/1.50 and 4.65/6.00; industry top-ten overlap was close to chance. Table 2 lists six illustrative pairs, including PMR-only high Computer and Mathematical for suicide (020; PMR 170, rank 2; rate 40.4, rank 7; All rate 35.5), highest-PMR lowest-rate Legal for malignant neoplasms (021; PMR 115, rate 493.5), and neither-high Installation, Maintenance, and Repair for All Other Diseases (040; rank 21 vs rate rank 3, 1,951.9). Figure 2 shows five of these pairs and adds occupation assault as a complementary panel. Figure 1 summarizes classification and rank agreement.

### Definition sensitivity and robustness

Definition B gave 222 discordant occupation pairs (27.68%) and 162 industry pairs (26.17%), PMR-only more common (159 vs 63; 106 vs 56). Point-estimate definition C raised discordance to 321 (40.02%) and 277 (44.75%); D and E gave 38.03–42.27% and 42.00–42.33%; F gave 172 (27.79%) (Table 3, Figure 3A, Supplementary Table A3). Leaf-cause restriction gave 196 of 736 occupation (26.63%; 23.56–29.94) and 151 of 568 industry pairs (26.58%; 23.12–30.37). With rate CI relative width below 50%, 51 of 203 occupation (25.12%; 19.66–31.51) and 64 of 231 industry pairs (27.71%; 22.33–33.81) were discordant. Among 66 occupation pairs with ≥50 deaths, 33 (50.0%) were discordant: 8/22 suicide (020), 14/22 malignant neoplasms (021), 11/22 All Other Diseases (040); industry suicide 5/18 (27.78%) (Supplementary Table A4).

### All-cause mortality composition and age adjustment

For occupation suicide (020), Spearman correlation between the log implied factor and log all-cause mortality ratio was 0.811 (n=22, p=5.00×10−6; median absolute log difference 0.242; sign agreement 90.91%); industry suicide 0.775 (n=18, p=1.58×10−4; 0.164; 83.33%); occupation malignant neoplasms 0.684 (n=22, p=4.50×10−4; 0.265; 72.73%); occupation All Other Diseases 0.596 (n=22, p=3.44×10−3; 0.298; 72.73%) (Figure 3B–C; Supplementary Table A5). These p values are partly algebraic. The 18-group industry reference gave Spearman 0.775, median absolute log difference 0.170 and sign agreement 88.89%. For occupation suicide, crude and published PMRs correlated 0.559 (median absolute difference 26.45 points, range −65.9 to +57.3); Computer and Mathematical crude PMR was 212.9 versus 170.0 published (Figure 3D).

### External benchmark against national rates

The sum of 21 top-level NOMS cause-specific rates was 4,628.8 per 100,000 (an algebraic composite, not an official all-cause rate), 6.17 times the NCHS all-cause rate of 750.5; the crude rate from counts (2,368,072 deaths; population 166,316,260) was 1,423.8, 1.54 times the NCHS crude 922.9. Across 12 matched single causes (excluding drug overdose), NOMS rates were 2.52 to 7.57 times NCHS rates (median 6.64): 6.16–7.57 for 10 causes, 3.68 for chronic liver disease and 2.52 for suicide; combined motor vehicle and other accidents 3.12 times (194.1 vs 62.3); drug overdose 1.42 times the NCHS drug-induced rate (46.1 vs 32.4; definitions differ) (Supplementary Table A9). The log ratio was not strongly correlated with discordance (ρ −0.30 occupation, −0.16 industry; n=12).

### Data closure, label matching and availability gaps

Occupation PMR all-cause deaths summed to 2,368,072 and industry to 2,116,628 (difference 251,444). The occupation All Occupations population (166,316,260) equalled 22 civilian groups; the industry All Industries population cell (257,699,707) exceeded the 19-group sum by 91,383,454 and was not used for crude rates. Suicide deaths matched All rows (38,689 occupation; 38,356 industry), with industry PMR suicide 979 above the rate-table total (Military deaths); industry PMR Military all-cause 30,238. Availability gaps: drug overdose (045) PMR empty in 2020–2023 with populated rates (Supplementary Table A7); causes 022, 023, 037 and 042 empty in both 2023 tables; 2020–2022 pooled queries returned PMR only for five causes. Label merger and Military/Housewife rows limited matching (Supplementary Table A6); All Occupations and All Industries rates nearly matched across 38 causes (median difference 0.3; maximum 6.1; 36/38 overlapping; Supplementary Table A8).

## Discussion

In 2023, NOMS PMR and age-adjusted rate tables classified about one in four cause-group pairs differently (27.56% occupation; 27.63% industry under definition A) and ordered groups weakly (median Spearman correlations 0.255 and 0.193). These are descriptive properties, not evidence that one metric is correct.

The pattern fits what PMR measures. A group with low all-cause mortality can have a high cause-specific PMR while its absolute rate is modest; a group with high all-cause mortality can have a high absolute rate without an elevated PMR [8,10]. The implied PMR-to-rate factor tracked the all-cause mortality ratio for occupation suicide (ρ 0.811) and industry suicide (ρ 0.775), an internal consistency check partly algebraic for crude quantities. Healthy worker survivor effects, employment duration and age structure can produce similar patterns [12–14], and age adjustment shifts PMRs materially (crude versus published correlation 0.559). Decedent age shapes occupational fatality patterns across national settings [28], and lifetime occupation assignment in older cohorts shows exposure history depends on how work is recorded [7]. Individual age, sex, race and ethnicity, education, tenure and exposure data would be needed to separate these explanations.

The external benchmark adds a second caution. Summed top-level NOMS All Occupations rates were 6.17 times the NCHS all-cause age-adjusted rate, and matched cause ratios were 2.5 to 7.6. NOMS divides deaths at ages 18–90 by the CPS population of current workers and does not publish its standard population; its rates should not be read as conventional U.S. population death rates. Record linkage and coding error [5,6], denominator sensitivity [25], occupational respiratory mortality [26] and carcinogen exposure surveillance [27] all depend on how occupation, denominator and age are defined. Because the log ratio was not strongly correlated with discordance, the scale gap and within-platform disagreement appear distinct.

A PMR ranking should not be read as a list of highest-risk occupations or industries, and age-adjusted rates alone do not describe a cause's burden. For occupational health practice and surveillance policy, tables should report both metrics with confidence intervals, name the metric supporting each claim, publish the standard population, group counts and an availability matrix with reasons for empty tables and label mergers, and provide machine-readable denominators for audit. Among occupation pairs with ≥50 cause-specific deaths (020, 021 and 040), one half were discordant, and the leaf-cause restriction changed discordance by 0.93 and 1.05 percentage points in occupation and industry. NIOSH caveats that a PMR above 100 does not imply causation [4] are consistent with these findings.

**Limitations.** This descriptive ecological audit could not recompute age adjustment, adjust for individual age, sex, race and ethnicity, education or tenure, or estimate exposure-response relationships. Both metrics depend on death-certificate coding at ages 18–90; the 37 causes include group and leaf categories, so cause-level statistics are not independent; suppression and missing tables limit visible groups; 2020–2022 coverage changed over time. The NCHS benchmark covers all ages and the U.S. standard population, whereas NOMS covers ages 18–90 with an undocumented standard population; ratios are scale comparisons. Findings apply to 2023 NOMS public tables and 37 causes and may not generalize. No association identifies a causal effect.

## Conclusions

In the 2023 NOMS public tables, PMRs and age-adjusted mortality rates disagreed on the high classification for roughly one in four cause-group pairs, ranked groups weakly, and produced rate levels 2.5 to 7.6 times national age-adjusted rates for matched causes. Presenting both metrics with confidence intervals, naming the metric behind each claim, and publishing denominators, standard populations and availability gaps would make occupational mortality reporting more transparent for surveillance policy.

## Declarations

**Ethics approval.** Not applicable; the study used public aggregate data without individual identifiers.

**Data availability.** The 290 cached responses, derived panels, scripts, figures, NCHS benchmark script and verification records are available at https://github.com/wangchengxuanjunhui/noms-pmr-rate-measurement-audit.

**Funding.** None.

**Competing interests.** None declared.

**CRediT authorship contribution statement.** Chengxuan Wang: Conceptualization, Data curation, Formal analysis, Investigation, Methodology, Software, Validation, Visualization, Writing – original draft, Writing – review & editing.

**Declaration of generative AI and AI-assisted technologies in the writing process.** During preparation the author used DeepSeek models (deepseek-v4-pro, deepseek-flash) and other large language models as coding, number-reconciliation and language-editing assistants and adversarial reviewers. All numbers were verified against source tables and all references against DOI registries; the author takes full responsibility for the final manuscript.

**Acknowledgements.** The author thanks NIOSH for maintaining the public NOMS Worker Health Charts platform.

## References

1. Robinson CF, Walker JT, Sweeney MH, et al. Overview of the National Occupational Mortality Surveillance (NOMS) system: leukemia and acute myocardial infarction risk by industry and occupation in 30 US states 1985-1999, 2003-2004, and 2007. Am J Ind Med. 2015;58(2):123-137. doi:10.1002/ajim.22408
2. Dubrow R, Sestito JP, Lalich NR, Burnett CA, Salg JA. Death certificate-based occupational mortality surveillance in the United States. Am J Ind Med. 1987;11(3):329-342. doi:10.1002/ajim.4700110309
3. National Institute for Occupational Safety and Health. Worker Health Charts: National Occupational Mortality Surveillance (NOMS). Atlanta, GA: NIOSH; 2026 [accessed 27 December 2026]. Available from: https://wwwn.cdc.gov/NIOSH-WHC/chart/noms
4. National Institute for Occupational Safety and Health. National Occupational Mortality Surveillance (NOMS). Atlanta, GA: NIOSH; 2026 [accessed 27 December 2026]. Available from: https://www.cdc.gov/niosh/topics/NOMS/
5. Schade WJ, Swanson GM. Comparison of death certificate occupation and industry data with lifetime occupational histories obtained by interview: variations in the accuracy of death certificate entries. Am J Ind Med. 1988;14(2):121-136. doi:10.1002/ajim.4700140203
6. Giesinger I, Li J, Takemoto EE, Brackbill RM, Cone JE, Qiao B, et al. Confirming mortality in a longitudinal exposure cohort: optimizing National Death Index search result processing. Ann Epidemiol. 2021;56:40-46. doi:10.1016/j.annepidem.2020.10.010
7. Ronaldson KJ, Wah W, Tran C, Owen AJ, Woods RL, Chowdhury EK, McNeil JJ, Walker-Bone K. Lifetime occupation assignment and hypertension analysis in a survivor cohort of older adults. Arch Environ Occup Health. 2025;80(10):291-302. doi:10.1080/19338244.2025.2591429
8. Decouflé P, Thomas TL, Pickle LW. Comparison of the proportionate mortality ratio and standardized mortality ratio risk measures. Am J Epidemiol. 1980;111(3):263-269. doi:10.1093/oxfordjournals.aje.a112895
9. Miettinen OS, Wang JD. An alternative to the proportionate mortality ratio. Am J Epidemiol. 1981;114(1):144-148. doi:10.1093/oxfordjournals.aje.a113161
10. Stewart W, Hunting K. Mortality odds ratio, proportionate mortality ratio, and healthy worker effect. Am J Ind Med. 1988;14(3):345-353. doi:10.1002/ajim.4700140312
11. Inskip H, Beral V, Fraser P, Haskey J. Methods for age-adjustment of rates. Stat Med. 1983;2(4):455-466. doi:10.1002/sim.4780020404
12. Arrighi HM, Hertz-Picciotto I. The evolving concept of the healthy worker survivor effect. Epidemiology. 1994;5(2):189-196. doi:10.1097/00001648-199403000-00009
13. Ko Y, Howard SC, Golden AP, French B. Adjustment for duration of employment in occupational epidemiology. Ann Epidemiol. 2024;94:33-41. doi:10.1016/j.annepidem.2024.04.006
14. Busey AH, Asfaw A, Applebaum KM, O'Leary P, Tripodis Y, Fox MP, et al. Mortality following workplace injury: Quantitative bias analysis. Ann Epidemiol. 2021;64:155-160. doi:10.1016/j.annepidem.2021.09.015
15. Vyas MV, Fang J, Kapral MK, et al. Choice of time-scale in time-to-event analysis: evaluating age-dependent associations. Ann Epidemiol. 2021;62:69-76. doi:10.1016/j.annepidem.2021.06.006
16. Violanti JM, Steege A. Law enforcement worker suicide: an updated national assessment. Policing. 2021;44(1):18-31. doi:10.1108/PIJPSM-09-2019-0157
17. Mazurek JM, Syamlal G, Weissman DN. Idiopathic pulmonary fibrosis mortality by industry and occupation - United States, 2020-2022. MMWR Morb Mortal Wkly Rep. 2025;74(7):109-115. doi:10.15585/mmwr.mm7407a1
18. Mazurek JM, Dodd KE, Syamlal G, Blackley DJ, Weissman DN. Coal workers' pneumoconiosis-associated deaths - United States, 2020-2023. MMWR Morb Mortal Wkly Rep. 2025;74(41):627-633. doi:10.15585/mmwr.mm7441a1
19. Syamlal G, Kurth LM, Dodd KE, Blackley DJ, Hall NB, Mazurek JM. Chronic obstructive pulmonary disease mortality by industry and occupation - United States, 2020. MMWR Morb Mortal Wkly Rep. 2022;71(49):1550-1554. doi:10.15585/mmwr.mm7149a3
20. Wingate KC, McCanlies E, Steege AL, Sieber WK, Dalsey E. Mortality of American Indian and Alaska Native workers by occupation and industry, 2020-2022. J Safety Res. 2025;95:455-467. doi:10.1016/j.jsr.2025.10.025
21. Billock R, Steege A, Miniño A. COVID-19 mortality by usual occupation and industry: 46 states and New York City, United States, 2020. Hyattsville, MD: National Center for Health Statistics; 2022. doi:10.15620/cdc:120292
22. Billock R, Steege A, Miniño A. Drug overdose mortality by usual occupation and industry: 46 states and New York City, United States, 2020. Hyattsville, MD: National Center for Health Statistics; 2023. doi:10.15620/cdc:128631
23. Tanksley PT, Barnes J, Blair JP, Martaindale MH. Mortality among law enforcement officers in the United States: a population-wide analysis of the National Occupational Mortality Surveillance data, 2020-2023. Lancet Reg Health Am. 2025;52:101270. doi:10.1016/j.lana.2025.101270
24. Lesinski JD, Yi J, Ghias E, et al. Cancer mortality rates by detailed occupation among US working-age adults between 2020 and 2023: a population-based study. Lancet Oncol. 2026;27(1):79-89. doi:10.1016/S1470-2045(25)00593-5
25. Gebreegziabher EA, Bui DP, Cummings KJ, Beckman J, Frederick M, Nguyen AD, et al. Temporal assessment of disparities in California COVID-19 mortality by industry: a population-based retrospective cohort study. Ann Epidemiol. 2023;87:51-59.e2. doi:10.1016/j.annepidem.2023.09.003
26. Doney BC, Kurth LM, Syamlal G. Chronic bronchitis and emphysema among workers exposed to dust, vapors, or fumes by industry and occupation. Arch Environ Occup Health. 2021;77(7):525-529. doi:10.1080/19338244.2021.1957755
27. Guimarães RM, Muzi CD, Meira KC, dos Santos RD, Saraiva MM, Rohlfs DB. Occupational exposure to carcinogens in Brazil: An approach. Arch Environ Occup Health. 2021;76(7):414-423. doi:10.1080/19338244.2021.1900044
28. Gómez-García AR, Córdova Falconí KP, Merino-Salazar P, García-Arroyo J. Fatal work accidents in Ecuador from 2014 to 2020: How the age of the deceased worker relates to the accidents' temporal and geographical characteristics. Arch Environ Occup Health. 2023;78(5):305-311. doi:10.1080/19338244.2023.2196051
29. von Elm E, Altman DG, Egger M, Pocock SJ, Gøtzsche PC, Vandenbroucke JP. The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement: guidelines for reporting observational studies. PLoS Med. 2007;4(10):e296. doi:10.1371/journal.pmed.0040296
30. Wilson EB. Probable inference, the law of succession, and statistical inference. J Am Stat Assoc. 1927;22(158):209-212. doi:10.1080/01621459.1927.10502953
31. Kochanek KD, Murphy SL, Xu J, Arias E, Miniño AM. Deaths: final data for 2023. Natl Vital Stat Rep. 2026;75(8). doi:10.15620/cdc/252471

## Tables

**Table 1. PMR and age-adjusted rate classifications for 37 analyzable causes, NOMS 2023**

| Measure | Occupation layer | Industry layer |
|---|---:|---:|
| Analyzable causes | 37 | 37 |
| Paired observations | 802 | 619 |
| Groups per cause | 22 (maximum) | 18 (maximum) |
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
| Median ρ bootstrap 95% interval | 0.178–0.383 | 0.101–0.336 |
| Top-five overlap, mean | 1.78 | 2.14 |
| Top-ten overlap, mean | 5.62 | 6.38 |

Note. Definition A: PMR lower 95% CI >100 and rate lower 95% CI > All Occupations (occupation) or All Industries (industry) point estimate. Percentages use paired observations; Wilson 95% CIs are descriptive, not cluster-adjusted (bootstrap in text). Spearman correlations are cause-level; bootstrap interval resamples 37 correlations (10,000 resamples, seed 20261227). n = 802 occupation and 619 industry pairs.

**Table 2. Illustrative cause-group pairs with discordant or high-agreement classifications**

| Layer and cause | Group | PMR (95% CI) | PMR rank | Rate (95% CI) | Rate rank | All rate (95% CI) | Classification |
|---|---|---|---|---:|---:|---:|---|---|
| Occupation, suicide (020) | Computer and Mathematical | 170 (162–177) | 2 | 40.4 (21.2–59.6) | 7 | 35.5 (34.2–36.8) | PMR only high |
| Occupation, suicide (020) | Construction and Extraction | 115 (112–117) | 11 | 105.3 (87.7–123.0) | 1 | 35.5 (34.2–36.8) | Both high |
| Occupation, malignant neoplasms (021) | Legal | 115 (113–118) | 1 | 493.5 (293.8–693.1) | 22 | 965.9 (909.0–1022.8) | PMR only high |
| Occupation, all other diseases (040) | Installation, Maintenance, and Repair | 88 (87–90) | 21 | 1951.9 (976.9–2927.0) | 3 | 1023.5 (956.8–1090.2) | Neither high |
| Industry, colorectal cancer (027) | Real Estate, Rental, and Leasing | 113 (105–122) | 3 (tied highest) | 38.4 (27.7–49.2) | 17 | 76.9 (72.4–81.4) | PMR only high |
| Industry, suicide (020) | Utilities | 149 (136–162) | 1 | 100.6 (43.0–158.2) | 2 | 35.4 (34.1–36.7) | Both high |

Note. Ranks refer to ordering within that layer and cause; higher values receive rank 1. The industry colorectal PMR of 113 was tied among three industries (label-order rank shown). Definition A classification; rate units are deaths per 100,000. For 040, the rate lower limit 976.9 is below the All point estimate 1023.5, hence not high by rate.

**Table 3. Discordance under alternative classification definitions**

| Definition | Occupation discordant, n (%) (95% CI) | Industry discordant, n (%) (95% CI) |
|---|---|---|
| A. PMR lower CI >100; rate lower CI > All point estimate | 221 (27.56) (24.58–30.75) | 171 (27.63) (24.25–31.28) |
| B. PMR lower CI >100; rate lower CI > All upper CI | 222 (27.68) (24.70–30.88) | 162 (26.17) (22.86–29.77) |
| C. PMR point >100; rate point > All point | 321 (40.02) (36.69–43.46) | 277 (44.75) (40.88–48.69) |
| D. PMR lower CI >100; rate point > All point | 305 (38.03) (34.73–41.44) | 262 (42.33) (38.49–46.25) |
| E. PMR point >100; rate lower CI > All point | 339 (42.27) (38.90–45.72) | 260 (42.00) (38.18–45.93) |
| F. Industry only: rate lower CI > All Occupations point | — | 172 (27.79) (24.40–31.44) |

Note. Wilson 95% CIs for percentage discordant; denominators are 802 occupation and 619 industry pairs. Definition F uses the All Occupations aggregate as an industry benchmark.

## Figure legends

**Figure 1.** Classification and rank agreement between PMR and age-adjusted mortality rate, NOMS 2023. (A) Share of cause-group pairs classified both high, PMR only high, rate only high, or neither under definition A; 802 occupation and 619 industry pairs. (B) Spearman rank correlation between PMR and rate rankings for each of 37 causes (one point per cause; dotted line, equality); median 0.255 (occupation) and 0.193 (industry). Causes labelled by NOMS code and short name.

**Figure 2.** PMR and age-adjusted rate for six illustrative cause layers, NOMS 2023. Points are civilian occupations or matched industry groups; color shows definition A classification: orange, PMR only high; green, rate only high; blue, both high; grey, neither high. Vertical dashed line, PMR = 100; horizontal dotted line, All Occupations or All Industries rate. Panels: occupation suicide (020), occupation malignant neoplasms (021), occupation All Other Diseases (040), industry colorectal cancer (027), industry suicide (020), occupation assault (002); vertical axis logarithmic; some rates suppressed.

**Figure 3.** Definition sensitivity and all-cause composition check. (A) Percentage discordant under definitions A–E (both layers) and F (industry); bars are Wilson 95% CIs. (B) Log implied PMR-to-rate factor against log all-cause mortality ratio, occupation suicide (020), n=22; Spearman ρ 0.811, p=5.00×10−6. (C) Industry suicide (020), n=18; ρ 0.775, p=1.58×10−4. (D) Crude versus published age-adjusted PMR, occupation suicide (020), n=22; identity line dashed; ρ 0.559, median absolute difference 26.45 points. Identity equations are approximate after age adjustment.

## Supplementary material

Supplementary Table A1. Availability of the 42 NOMS cause categories. A2. Cause-level rank agreement and discordance. A3. High-group definition sensitivity. A4. Robustness checks. A5. All-cause composition and age adjustment. A6. Data-quality closure audit. A7. Cross-year background 2020–2023. A8. All Occupations versus All Industries rates, 38 causes. A9. NOMS versus NCHS national rates. Supplementary STROBE checklist.
