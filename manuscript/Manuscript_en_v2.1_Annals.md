# Divergence between proportionate mortality ratios and age-adjusted rates in US occupational mortality surveillance, 2023: a cross-sectional measurement audit of the National Occupational Mortality Surveillance system

## Abstract

**Purpose:** To quantify disagreement between proportionate mortality ratios (PMRs) and age-adjusted mortality rates published together by the US National Occupational Mortality Surveillance (NOMS) system for 2023, and to compare NOMS rate levels with national rates.

**Methods:** Measurement audit of 290 cached NOMS responses covering 37 analyzable causes, 802 occupation pairs and 619 industry pairs. Groups were classified high with interval-based definitions; Wilson 95% confidence intervals (CIs), Spearman rank correlations and all-cause composition checks were computed. NOMS All Occupations age-adjusted rates were compared with National Center for Health Statistics 2023 rates for 12 matched causes.

**Results:** Under the primary definition, 221 occupation pairs (27.56%) and 171 industry pairs (27.63%) were discordant; median rank correlations were 0.255 and 0.193. Among 66 occupation pairs with at least 50 cause-specific deaths, 33 were discordant. Point-estimate definitions raised discordance to 40.02% and 44.75%. The sum of top-level NOMS rates was 4,628.8 per 100,000 versus 750.5 nationally; matched cause ratios ranged from 2.52 to 7.57 (median 6.64).

**Conclusions:** PMRs and age-adjusted rates classify and rank groups differently, and NOMS rate levels are 2.5 to 7.6 times national rates for matched causes. Reports should present both metrics with CIs and disclose denominator and platform gaps.

**Keywords:** occupational mortality; proportionate mortality ratio; age-adjusted mortality rate; surveillance; measurement validity; data quality; United States

## Introduction

Occupational mortality surveillance uses death certificates to monitor which causes of death contribute to mortality by occupation and industry. In the United States, the National Occupational Mortality Surveillance (NOMS) system, maintained by the National Institute for Occupational Safety and Health (NIOSH), combines death-certificate occupation and industry codes with cause-of-death information from state vital records [1,2] and publishes tables through the Worker Health Charts (WHC) platform [3,4]. How these tables classify groups and order causes is therefore a measurement question [1,2].

Death-certificate occupation and industry data are recorded by funeral directors or attending physicians; agreement with lifetime occupational histories is often moderate [5], and record linkage adds further error [6]. NOMS publishes proportionate mortality ratios (PMRs) alongside age-adjusted mortality rates, but the two metrics are not interchangeable [7–9]. A crude PMR is the proportion of deaths due to a cause in a group divided by the corresponding proportion among all workers, multiplied by 100; NOMS publishes an age-adjusted PMR [3]. Its denominator is all-cause deaths in that group, so an elevated PMR can reflect a high absolute rate, a low burden of other causes, or both [9]. Age-adjusted rates divide cause-specific deaths by a Current Population Survey (CPS) workforce denominator and adjust for age [3,10]. The healthy worker survivor effect, employment duration and unmeasured confounding further complicate occupational comparisons [11–13], and the choice of age time scale affects age-dependent associations [14].

Recent studies often report one metric only: PMRs for law-enforcement suicide and several MMWR causes [15–18], age-adjusted PMRs [19], single-cause rates and PMRs [20,21], or rates only [22,23]. Industry analyses using death certificates and CPS denominators also show how sensitive estimates are to the denominator [24]. Few studies compare the classifications that PMRs and rates produce for the same groups.

Earlier work established that PMRs and standardized mortality ratios differ in theory, but did not quantify how often the two NOMS metrics produce different classifications across the current full cause list and both layers, nor how published rate levels compare with national rates. We conducted a cross-sectional measurement audit of the 2023 NOMS public tables asking: (1) how often PMRs and age-adjusted rates disagree on the high classification and in which direction; (2) how correlated the rankings are and how many groups appear in top lists; (3) whether disagreement persists under alternative definitions and in high-information groups; and (4) how all-cause composition and NOMS rate levels relative to national rates condition interpretation, and what data-availability gaps affect the comparison. We used only publicly reported aggregate tables and do not estimate causal effects.

## Methods

### Study design and data source

We conducted a cross-sectional measurement audit of publicly available aggregate NOMS tables published in NIOSH Worker Health Charts for 2023 [3,4]. Data were accessed on 27 December 2026; 290 query responses (273 JSON, 17 HTML) were stored locally with SHA-256 hashes. The 2023 cross-section includes decedents aged 18–90 years with usual industry or occupation information from 50 states and the District of Columbia. The aggregate data contain no individual identifiers; no ethics approval or consent was required. The manuscript follows STROBE [25]; the completed checklist is provided as Supplementary Material.

### Data applicability and key complexities

The interface returned 42 cause categories; 37 were analyzable (three group-level, 34 leaf). Four causes (022, 023, 037, 042) returned empty PMR and rate tables in 2023; drug overdose (045) returned an empty PMR table while its rate table was available. Occupation PMR tables list 24 groups (22 civilian, Military, Housewife) and rate tables 23 (All Occupations plus 22 civilian). Industry tables list 21 PMR groups and 20 rate groups; two PMR groups are merged into one rate group, so at most 18 civilian industry groups match. We paired groups by exact label match and excluded All Occupations, All Industries, Military and Housewife from primary pairs. A cause was analyzable if at least eight matched groups had both metrics, yielding 802 occupation pairs and 619 industry pairs. Estimates are available-case and describe visible, label-matched pairs. The published age-adjusted rate divides deaths in the group by the CPS population of people working in that group [3]; because the numerator includes all decedents aged 18–90 while the denominator counts current workers, and the standard population is undocumented, NOMS rate levels are not comparable with conventional population rates; we therefore added an external benchmark.

### Metrics and definitions

The published PMR is an age-adjusted proportionate mortality ratio with a 95% confidence interval (CI), and the published rate is an age-adjusted mortality rate per 100,000 with a 95% CI [3,4]. Under primary definition A, a group was high when the PMR lower 95% confidence limit exceeded 100 and, separately, when the rate lower 95% confidence limit exceeded the All Occupations (or All Industries) point estimate; a pair was discordant when one metric classified it high and the other did not. Rule A is a fixed-threshold descriptive rule, not a formal test of a rate difference. Definition B used the All aggregate upper limit for the rate; C used point estimates for both metrics; D and E paired the PMR interval (or point) criterion with the rate point (or interval) criterion; F used All Occupations as a cross-universe industry benchmark. All definitions were prespecified.

### Statistical measurement

We report pair counts, percentages classified high by each metric or discordant, direction categories and Wilson 95% CIs [26]. For each cause and layer we computed Spearman rank correlation between PMR and rate rankings, summarized cause-level correlations (median, quartiles, minimum, maximum) and counted correlations below zero, below 0.5 or at least 0.7. A bootstrap 95% CI for the median correlation used 10,000 resamples of the 37 cause-level correlations (seed 20261227). A cause-cluster bootstrap (10,000 resamples of 37 causes, seed 20261227) gave descriptive 95% intervals for the discordance percentage. We counted groups shared by top-five and top-ten lists and compared overlap with random ordering (expected k²/n). For the all-cause composition check, (PMR/100) ÷ (group rate/All rate) equals the ratio of the All to group all-cause mortality for crude rates and is approximate after age adjustment. We correlated the log implied factor with the log all-cause mortality ratio and compared a crude PMR reconstructed from counts with the published age-adjusted PMR for occupation suicide (020).

### External benchmark

We compared NOMS All Occupations age-adjusted rates for 2023 with age-adjusted death rates for the same causes from final 2023 national vital statistics published by the National Center for Health Statistics (NCHS) [27], per 100,000 U.S. standard population. We matched 12 single NOMS causes to same-named NCHS leading causes (codes 001, 004, 005, 007, 008, 010, 014, 015, 019, 020, 021, 034; Supplementary Table A9); motor vehicle (033) and other accidents (039) were combined to match NCHS unintentional injuries, and drug overdose (045) was compared descriptively with NCHS drug-induced causes because ICD-10 definitions differ. Because NOMS publishes no all-cause row, we summed the 21 mutually exclusive top-level cause rates (001, 002, 004–009, 018–021, 033–036, 038–041, 045) to approximate the All Occupations all-cause age-adjusted rate. Ratios are descriptive scale comparisons; we also computed Spearman correlations between the log ratio and cause-level discordance.

### Robustness and verification

Prespecified checks were definition sensitivity; special groups and labels; restriction to the 34 leaf causes; high-information pairs (rate CI relative width below 50% or at least 50 deaths); the industry all-cause reference restricted to 18 matched groups; cross-year description of six causes (007, 045, 020, 002, 033, 039); and All Occupations versus All Industries aggregate rates across 38 causes. Relative width was (upper limit − lower limit)/estimate. We audited cross-table arithmetic: group deaths against all-cause totals, group populations against aggregate populations, and PMR-table against rate-table totals. Analyses used Python 3.14 with standard libraries and NumPy; plans, panels and scripts are archived in a public repository. An independent script with its own HTML parser and implementations of rank correlations and Wilson intervals recomputed panels, classifications, correlations and closure checks; six live queries on 27 December 2026 confirmed cached series were stable.

## Results

### Data coverage and paired groups

Thirty-seven of 42 causes were analyzable (Supplementary Table A1 reports all 42). The occupation layer contributed 802 cause-group pairs from 22 civilian groups and the industry layer 619 pairs from 18 matched civilian groups. Drug overdose (045) had an All Occupations rate of 46.1 per 100,000 (95% CI 45.5–46.7) and 76,578 deaths.

### Agreement and disagreement between the two metrics

Table 1 reports the primary comparison. In the occupation layer, PMR classified 224 of 802 pairs (27.93%; 95% CI 24.94–31.13) as high and the rate 143 (17.83%; 15.34–20.63); 221 pairs (27.56%; 24.58–30.75) were discordant (PMR only 151, 18.83%; rate only 70, 8.73%; both 73, 9.10%; neither 508, 63.34%). In the industry layer, PMR classified 165 of 619 (26.66%; 23.32–30.28), the rate 138 (22.29%; 19.19–25.74), and 171 (27.63%; 24.25–31.28) were discordant (PMR only 99, rate only 72, both 66, neither 382). PMR classified more pairs high in both layers. A cause-cluster bootstrap (10,000 resamples) gave wider 95% intervals (23.46–32.03; 23.62–31.57) without changing the pattern.

### Rank agreement and illustrative reversals

Rank agreement was weak. Median cause-level Spearman correlation was 0.255 (IQR 0.130–0.506; range −0.255 to 0.929) in the occupation layer and 0.193 (IQR 0.043–0.394; range −0.605 to 0.708) in the industry layer. Correlations were negative for 6 occupation and 9 industry causes, below 0.5 for 27 and 32, and at least 0.7 for only 5 and 1 (Supplementary Table A2). Top-five lists shared on average 1.78 and 2.14 groups and top-ten lists 5.62 and 6.38, versus random expectations of 1.16 and 1.50, and 4.65 and 6.00; the industry top-ten overlap was close to chance. Table 3 lists six illustrative pairs and Figure 2 six illustrative cause layers. For occupation suicide (020), Computer and Mathematical had PMR 170 (162–177; rank 2) but rate 40.4 (21.2–59.6; rank 7), whose interval overlapped the All Occupations rate 35.5 (34.2–36.8), so it was PMR only high. For occupation malignant neoplasms (021), Legal had the highest PMR (115; rank 1) but the lowest rate (493.5; rank 22). For occupation All Other Diseases (040), Installation, Maintenance, and Repair had PMR 88 (rank 21) and rate 1,951.9 (rank 3), whose interval included the All rate, so the pair was neither high. Figure 1 summarizes classification and rank agreement.

### Definition sensitivity and robustness

Definition B produced 222 discordant occupation pairs (27.68%) and 162 industry pairs (26.17%), with PMR-only elevation still more common (159 vs 63; 106 vs 56). Point-estimate definition C raised discordance to 321 (40.02%) and 277 (44.75%); mixed definitions D and E gave 38.03–42.27% and 42.00–42.33% (Table 2, Figure 3A, Supplementary Table A3). The All Occupations industry reference changed the industry count from 171 to 172 (27.79%). Restriction to the 34 leaf causes gave 196 of 736 discordant occupation pairs (26.63%; 23.56–29.94) and 151 of 568 industry pairs (26.58%; 23.12–30.37). Among pairs with rate CI relative width below 50%, 51 of 203 occupation pairs (25.12%; 19.66–31.51) and 64 of 231 industry pairs (27.71%; 22.33–33.81) were discordant. Among the 66 occupation pairs with at least 50 cause-specific deaths, 33 (50.0%) were discordant: 8 of 22 for suicide (020), 14 of 22 for malignant neoplasms (021) and 11 of 22 for All Other Diseases (040); in the industry layer 5 of 18 suicide pairs (27.78%) were discordant (Supplementary Table A4).

### All-cause mortality composition and age adjustment

For occupation suicide (020), the Spearman correlation between the log implied factor and log all-cause mortality ratio was 0.811 (n=22, p=5.00×10−6; median absolute log difference 0.242; sign agreement 90.91%). For industry suicide (020) it was 0.775 (n=18, p=1.58×10−4; 0.164; 83.33%); for occupation malignant neoplasms (021) 0.684 (n=22, p=4.50×10−4; 0.265; 72.73%); and for occupation All Other Diseases (040) 0.596 (n=22, p=3.44×10−3; 0.298; 72.73%) (Figure 3B–C; Supplementary Table A5). These p values describe a partly algebraic identity rather than hypothesis-test p values. Restricting the industry all-cause reference to the 18 matched groups gave correlation 0.775, median absolute log difference 0.170 and sign agreement 88.89%. For occupation suicide (020), a crude PMR from counts correlated only 0.559 with the published age-adjusted PMR (median absolute difference 26.45 points, range −65.9 to +57.3); Computer and Mathematical had crude PMR 212.9 versus published 170.0 (Figure 3D).

### External benchmark against national rates

The sum of the 21 top-level NOMS All Occupations rates was 4,628.8 per 100,000, 6.17 times the NCHS 2023 all-cause age-adjusted rate of 750.5; the crude all-cause rate implied by counts (2,368,072 deaths; population 166,316,260) was 1,423.8, 1.54 times the NCHS crude rate of 922.9. Across the 12 matched single causes (excluding drug overdose), NOMS rates were 2.52 to 7.57 times NCHS rates (median 6.64): 6.16–7.57 for 10 causes, 3.68 for chronic liver disease and 2.52 for suicide; combined motor vehicle and other accidents were 3.12 times (194.1 vs 62.3), and drug overdose 1.42 times the NCHS drug-induced rate (46.1 vs 32.4; definitions differ) (Supplementary Table A9). The log ratio was not strongly correlated with cause-level discordance (Spearman ρ −0.30 occupation, −0.16 industry; n=12).

### Data closure, label matching and availability gaps

Occupation PMR all-cause deaths summed to 2,368,072 and industry PMR all-cause deaths to 2,116,628 (difference 251,444). Occupation rate All Occupations population (166,316,260) equalled the sum of the 22 civilian groups. In the industry rate table, the All Industries population cell (257,699,707) differed from the sum of the 19 industry groups (166,316,253) by 91,383,454; we did not use it for crude rates. Suicide deaths matched the All aggregate rows (38,689 occupation; 38,356 industry). The industry PMR suicide total (39,335) was 979 above the rate table total, exactly the Military suicide deaths; the industry PMR Military all-cause total was 30,238. Availability gaps had three forms: drug overdose (045) had an empty PMR table in 2020–2023 while its rate table was populated (Supplementary Table A7); causes 022, 023, 037 and 042 were empty in both tables in 2023; and the 2020–2022 pooled period returned PMR rows for five selected causes but no rate rows. The label merger and Military/Housewife rows limited matching (Supplementary Table A6). All Occupations and All Industries aggregate rates were nearly identical across 38 causes (median absolute difference 0.3 per 100,000; maximum 6.1; 36/38 intervals overlapped; Supplementary Table A8).

## Discussion

This audit found that the PMR and age-adjusted rate tables NOMS publishes side by side for 2023 classify about one in four cause-group pairs differently (27.56% occupation; 27.63% industry under the primary definition) and order groups weakly (median Spearman correlations 0.255 and 0.193). These are descriptive properties of the tables, not evidence that one metric is correct.

The pattern fits what PMR measures. A group with low all-cause mortality can have a high PMR for a cause even when its absolute rate is modest, and a group with high all-cause mortality can have a high absolute rate without an elevated PMR [7,9]. The implied PMR-to-rate factor was associated with the all-cause mortality ratio for occupation suicide (ρ 0.811) and industry suicide (ρ 0.775), an internal consistency check that is partly algebraic for crude quantities. Legal had the top PMR for malignant neoplasms and the lowest rate, while Installation, Maintenance, and Repair had a low PMR and a rate almost twice the All Occupations rate whose interval still overlapped it. The healthy worker survivor effect, employment duration and age structure can produce similar patterns [11–13]; age adjustment shifts PMR values materially (crude versus published correlation 0.559; median absolute difference 26.45 points), and time-scale choice matters [14]. Individual age, sex, race and ethnicity, education, tenure and exposure data would be needed to separate these explanations.

The external benchmark adds a second caution. In this scale comparison, summed top-level NOMS All Occupations rates were 6.17 times the NCHS all-cause age-adjusted rate, and matched cause ratios were 2.5 to 7.6. NOMS divides deaths of all decedents aged 18–90 by the CPS population of current workers and does not publish its standard population; its rates should not be read as conventional U.S. population death rates. Together with record-linkage and coding error [5,6] and denominator sensitivity [24], both metrics need explicit denominators and boundaries. Because the log ratio was not strongly correlated with cause-level discordance, the external scale gap and within-platform disagreement appear distinct.

A PMR ranking should not be read as a list of highest-risk occupations or industries, and age-adjusted rates alone do not describe the burden of a cause. When NOMS tables are used, both metrics and their confidence intervals should be reported, and the metric supporting a claim named. Among occupation pairs with at least 50 cause-specific deaths (causes 020, 021 and 040), one half were discordant, and the leaf-cause restriction changed discordance by 0.93 and 1.05 percentage points in the occupation and industry layers.

Users of NOMS need to know that drug-overdose PMR is absent for all four available years, that four cause categories are empty in both tables, that pooled-year queries return PMR only, that the industry rate table merges two PMR groups, and that the All Industries population cell is not the sum of industry groups. Publishing a machine-readable availability matrix, reasons for empty tables and label mergers, the standard population and full group counts would make audits reproducible. NIOSH's caveats that PMR above 100 does not imply causation [4] are consistent with our findings.

**Limitations.** This descriptive ecological audit could not recompute age adjustment, adjust for individual age, sex, race and ethnicity, education or job tenure, or estimate exposure-response relationships. Both metrics depend on death-certificate coding and cover ages 18–90; the 37 causes include group-level and leaf categories, so cause-level statistics are not independent; suppression and missing tables limit visible groups; 2020–2022 coverage changed over time, and the cross-section cannot describe trends. The NCHS benchmark covers all ages and uses the U.S. standard population, whereas NOMS covers ages 18–90 and does not publish its standard population; ratios are scale comparisons, not individual-level validation. Findings apply to the 2023 NOMS public tables and 37 analyzable causes and may not generalize to other periods, systems or occupational groups. No association identifies a causal effect.

## Conclusions

In the 2023 NOMS public tables, PMRs and age-adjusted mortality rates disagreed on the high classification for roughly one in four cause-group pairs, ranked groups weakly, and produced rate levels 2.5 to 7.6 times national age-adjusted rates for matched causes. Presenting both metrics with confidence intervals, naming the metric behind any claim, publishing denominators and the standard population, and documenting empty tables and label mismatches would make occupational mortality reporting more transparent.

## Abbreviations

CI, confidence interval; CPS, Current Population Survey; ICD-10, International Classification of Diseases, 10th Revision; NCHS, National Center for Health Statistics; NIOSH, National Institute for Occupational Safety and Health; NOMS, National Occupational Mortality Surveillance; PMR, proportionate mortality ratio; STROBE, Strengthening the Reporting of Observational Studies in Epidemiology; WHC, Worker Health Charts.

## Declarations

**Ethics approval.** Not applicable. The study used publicly available aggregate data without individual identifiers; no ethics approval or informed consent was required.

**Data availability.** The 290 cached query responses, derived panels, analysis scripts, figures, the external NCHS benchmark extraction script and verification records are available at https://github.com/wangchengxuanjunhui/noms-pmr-rate-measurement-audit.

**Funding.** This research received no specific grant from any funding agency in the public, commercial or not-for-profit sectors.

**Competing interests.** The authors declare no competing interests.

**CRediT authorship contribution statement.** Chengxuan Wang: Conceptualization, Data curation, Formal analysis, Investigation, Methodology, Software, Validation, Visualization, Writing – original draft, Writing – review & editing. Weihua Yang: Supervision, Writing – review & editing.

**Declaration of generative AI and AI-assisted technologies in the writing process.** During the preparation of this work the authors used DeepSeek models (deepseek-v4-pro, deepseek-flash) and other large language models as coding, number-reconciliation and language-editing assistants, and as independent adversarial reviewers of the analysis. All numbers were verified against source tables by independent scripts and all references were verified against DOI registries; the authors take full responsibility for the final manuscript.

**Acknowledgements.** The authors thank the National Institute for Occupational Safety and Health for maintaining the public NOMS Worker Health Charts platform. No external funding was received.

## References

1. Robinson CF, Walker JT, Sweeney MH, et al. Overview of the National Occupational Mortality Surveillance (NOMS) system: leukemia and acute myocardial infarction risk by industry and occupation in 30 US states 1985-1999, 2003-2004, and 2007. Am J Ind Med. 2015;58(2):123-137. doi:10.1002/ajim.22408
2. Dubrow R, Sestito JP, Lalich NR, Burnett CA, Salg JA. Death certificate-based occupational mortality surveillance in the United States. Am J Ind Med. 1987;11(3):329-342. doi:10.1002/ajim.4700110309
3. National Institute for Occupational Safety and Health. Worker Health Charts: National Occupational Mortality Surveillance (NOMS). Atlanta, GA: NIOSH; 2026 [accessed 27 December 2026]. Available from: https://wwwn.cdc.gov/NIOSH-WHC/chart/noms
4. National Institute for Occupational Safety and Health. National Occupational Mortality Surveillance (NOMS). Atlanta, GA: NIOSH; 2026 [accessed 27 December 2026]. Available from: https://www.cdc.gov/niosh/topics/NOMS/
5. Schade WJ, Swanson GM. Comparison of death certificate occupation and industry data with lifetime occupational histories obtained by interview: variations in the accuracy of death certificate entries. Am J Ind Med. 1988;14(2):121-136. doi:10.1002/ajim.4700140203
6. Giesinger I, Li J, Takemoto EE, Brackbill RM, Cone JE, Qiao B, et al. Confirming mortality in a longitudinal exposure cohort: optimizing National Death Index search result processing. Ann Epidemiol. 2021;56:40-46. doi:10.1016/j.annepidem.2020.10.010
7. Decouflé P, Thomas TL, Pickle LW. Comparison of the proportionate mortality ratio and standardized mortality ratio risk measures. Am J Epidemiol. 1980;111(3):263-269. doi:10.1093/oxfordjournals.aje.a112895
8. Miettinen OS, Wang JD. An alternative to the proportionate mortality ratio. Am J Epidemiol. 1981;114(1):144-148. doi:10.1093/oxfordjournals.aje.a113161
9. Stewart W, Hunting K. Mortality odds ratio, proportionate mortality ratio, and healthy worker effect. Am J Ind Med. 1988;14(3):345-353. doi:10.1002/ajim.4700140312
10. Inskip H, Beral V, Fraser P, Haskey J. Methods for age-adjustment of rates. Stat Med. 1983;2(4):455-466. doi:10.1002/sim.4780020404
11. Arrighi HM, Hertz-Picciotto I. The evolving concept of the healthy worker survivor effect. Epidemiology. 1994;5(2):189-196. doi:10.1097/00001648-199403000-00009
12. Ko Y, Howard SC, Golden AP, French B. Adjustment for duration of employment in occupational epidemiology. Ann Epidemiol. 2024;94:33-41. doi:10.1016/j.annepidem.2024.04.006
13. Busey AH, Asfaw A, Applebaum KM, O'Leary P, Tripodis Y, Fox MP, et al. Mortality following workplace injury: Quantitative bias analysis. Ann Epidemiol. 2021;64:155-160. doi:10.1016/j.annepidem.2021.09.015
14. Vyas MV, Fang J, Kapral MK, et al. Choice of time-scale in time-to-event analysis: evaluating age-dependent associations. Ann Epidemiol. 2021;62:69-76. doi:10.1016/j.annepidem.2021.06.006
15. Violanti JM, Steege A. Law enforcement worker suicide: an updated national assessment. Policing. 2021;44(1):18-31. doi:10.1108/PIJPSM-09-2019-0157
16. Mazurek JM, Syamlal G, Weissman DN. Idiopathic pulmonary fibrosis mortality by industry and occupation — United States, 2020-2022. MMWR Morb Mortal Wkly Rep. 2025;74(7):109-115. doi:10.15585/mmwr.mm7407a1
17. Mazurek JM, Dodd KE, Syamlal G, Blackley DJ, Weissman DN. Coal workers' pneumoconiosis-associated deaths — United States, 2020-2023. MMWR Morb Mortal Wkly Rep. 2025;74(41):627-633. doi:10.15585/mmwr.mm7441a1
18. Syamlal G, Kurth LM, Dodd KE, Blackley DJ, Hall NB, Mazurek JM. Chronic obstructive pulmonary disease mortality by industry and occupation — United States, 2020. MMWR Morb Mortal Wkly Rep. 2022;71(49):1550-1554. doi:10.15585/mmwr.mm7149a3
19. Wingate KC, McCanlies E, Steege AL, Sieber WK, Dalsey E. Mortality of American Indian and Alaska Native workers by occupation and industry, 2020-2022. J Safety Res. 2025;95:455-467. doi:10.1016/j.jsr.2025.10.025
20. Billock R, Steege A, Miniño A. COVID-19 mortality by usual occupation and industry: 46 states and New York City, United States, 2020. Hyattsville, MD: National Center for Health Statistics; 2022. doi:10.15620/cdc:120292
21. Billock R, Steege A, Miniño A. Drug overdose mortality by usual occupation and industry: 46 states and New York City, United States, 2020. Hyattsville, MD: National Center for Health Statistics; 2023. doi:10.15620/cdc:128631
22. Tanksley PT, Barnes J, Blair JP, Martaindale MH. Mortality among law enforcement officers in the United States: a population-wide analysis of the National Occupational Mortality Surveillance data, 2020-2023. Lancet Reg Health Am. 2025;52:101270. doi:10.1016/j.lana.2025.101270
23. Lesinski JD, Yi J, Ghias E, et al. Cancer mortality rates by detailed occupation among US working-age adults between 2020 and 2023: a population-based study. Lancet Oncol. 2026;27(1):79-89. doi:10.1016/S1470-2045(25)00593-5
24. Gebreegziabher EA, Bui DP, Cummings KJ, Beckman J, Frederick M, Nguyen AD, et al. Temporal assessment of disparities in California COVID-19 mortality by industry: a population-based retrospective cohort study. Ann Epidemiol. 2023;87:51-59.e2. doi:10.1016/j.annepidem.2023.09.003
25. von Elm E, Altman DG, Egger M, Pocock SJ, Gøtzsche PC, Vandenbroucke JP. The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement: guidelines for reporting observational studies. PLoS Med. 2007;4(10):e296. doi:10.1371/journal.pmed.0040296
26. Wilson EB. Probable inference, the law of succession, and statistical inference. J Am Stat Assoc. 1927;22(158):209-212. doi:10.1080/01621459.1927.10502953
27. Kochanek KD, Murphy SL, Xu J, Arias E, Miniño AM. Deaths: final data for 2023. Natl Vital Stat Rep. 2026;75(8). doi:10.15620/cdc/252471

## Tables

**Table 1. PMR and age-adjusted rate classifications for 37 analyzable causes, NOMS 2023**

| Measure | Occupation layer | Industry layer |
|---|---:|---:|
| Analyzable causes | 37 | 37 |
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

Note. Definition A: PMR lower 95% CI >100 and rate lower 95% CI > All Occupations (occupation layer) or All Industries (industry layer) point estimate. Percentages are of paired observations; Wilson 95% CIs are descriptive binomial intervals across available pairs and are not cluster-adjusted; the cause-cluster bootstrap intervals are given in the text. Rank correlations are cause-level Spearman correlations; the bootstrap interval resamples the 37 cause-level correlations (10,000 resamples, seed 20261227) and is descriptive. n = 802 occupation pairs and 619 industry pairs.

**Table 2. Discordance under alternative classification definitions**

| Definition | Occupation discordant, n (%) (95% CI) | Industry discordant, n (%) (95% CI) |
|---|---|---|
| A. PMR lower CI >100; rate lower CI > All point estimate | 221 (27.56) (24.58–30.75) | 171 (27.63) (24.25–31.28) |
| B. PMR lower CI >100; rate lower CI > All upper CI | 222 (27.68) (24.70–30.88) | 162 (26.17) (22.86–29.77) |
| C. PMR point >100; rate point > All point | 321 (40.02) (36.69–43.46) | 277 (44.75) (40.88–48.69) |
| D. PMR lower CI >100; rate point > All point | 305 (38.03) (34.73–41.44) | 262 (42.33) (38.49–46.25) |
| E. PMR point >100; rate lower CI > All point | 339 (42.27) (38.90–45.72) | 260 (42.00) (38.18–45.93) |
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

Note. Ranks refer to the ordering within that layer and cause; higher PMR or rate receives rank 1. The industry colorectal PMR of 113 was tied among three industries; the rank shown is the deterministic label-order rank. Classification uses definition A. Rate units are deaths per 100,000. For 040, the rate lower limit 976.9 is below the All Occupations point estimate 1023.5, so the pair is not high by rate under definition A despite a point estimate near twice the All rate.

## Figure legends

**Figure 1.** Classification and rank agreement between PMR and age-adjusted mortality rate, NOMS 2023. (A) Share of cause-group pairs classified as both high, PMR only high, rate only high, or neither under definition A; 802 occupation pairs and 619 industry pairs. (B) Spearman rank correlation between PMR and rate rankings for each of 37 analyzable causes; each point is one cause, and the dotted line marks equality. Median correlation was 0.255 in the occupation layer and 0.193 in the industry layer. Annotated causes are labelled by NOMS code and short name.

**Figure 2.** PMR and age-adjusted rate for six illustrative cause layers, NOMS 2023. Each point is one civilian occupation or matched industry group. Point color indicates classification under definition A: orange, PMR only high; green, rate only high; blue, both high; grey, neither high. Vertical dashed line, PMR = 100; horizontal dotted line, All Occupations or All Industries rate. Panels show occupation suicide (020), occupation malignant neoplasms (021), occupation All Other Diseases (040), industry colorectal cancer (027), industry suicide (020), and occupation assault (002). The vertical axis is logarithmic; some rates are suppressed for groups not shown.

**Figure 3.** Definition sensitivity and all-cause composition check. (A) Percentage of pairs classified as discordant under definitions A–E for both layers and definition F for the industry layer; points are percentages and bars are Wilson 95% confidence intervals. (B) Log implied PMR-to-rate factor against log all-cause mortality ratio for occupation suicide (020), n=22; Spearman ρ 0.811, p=5.00×10−6. (C) Same comparison for industry suicide (020), n=18; Spearman ρ 0.775, p=1.58×10−4. (D) Crude PMR reconstructed from death counts against published age-adjusted PMR for occupation suicide (020), n=22; identity line dashed; Spearman ρ 0.559, median absolute difference 26.45 points. The identity equation is approximate after age adjustment and these panels describe group-level structure, not causal effects.

## Supplementary material

Supplementary Table A1. Availability of the 42 NOMS cause categories in 2023. Supplementary Table A2. Cause-level rank agreement and discordance by layer, 2023. Supplementary Table A3. Sensitivity to the definition of a high group. Supplementary Table A4. Robustness checks. Supplementary Table A5. All-cause composition check and age-adjustment comparison. Supplementary Table A6. Data-quality and closure audit. Supplementary Table A7. Cross-year background for six selected causes, 2020–2023. Supplementary Table A8. All Occupations versus All Industries age-adjusted rates across 38 causes, 2023. Supplementary Table A9. Comparison of NOMS 2023 All Occupations age-adjusted rates with NCHS 2023 national age-adjusted rates. Supplementary STROBE checklist with manuscript locations.
