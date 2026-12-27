# Divergence between proportionate mortality ratios and age-adjusted mortality rates in US occupational mortality surveillance, 2023: a cross-sectional measurement audit of the National Occupational Mortality Surveillance system

**Author:** Chengxuan Wang

**Affiliation:** School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China

**Corresponding author:** Chengxuan Wang, School of Safety Engineering, China University of Mining and Technology, Xuzhou 221116, Jiangsu, China. E-mail: 16263597@cumt.edu.cn. ORCID: 0009-0002-9609-2968

**Word count:** 3,963 words (Introduction through Conclusions, excluding section headings, abstract, key points, references, tables and figure legends)

**Display items:** 3 figures and 3 tables

**Target journal:** Journal of Occupational Health (Original Article)

## Abstract

**Objectives:** The US National Occupational Mortality Surveillance (NOMS) system publishes proportionate mortality ratios (PMRs) and age-adjusted mortality rates side by side. We quantified disagreement between the two metrics in classifying and ranking occupation and industry groups, and documented data-availability gaps.

**Methods:** We analysed 290 cached NOMS Worker Health Charts responses for 2023. Of 42 cause categories, 37 were analysable, yielding 802 occupation-layer pairs (up to 22 civilian groups) and 619 industry-layer pairs (up to 18 matched civilian groups). We compared classifications under primary and alternative definitions, computed Wilson 95% confidence intervals and Spearman rank correlations, and examined all-cause mortality composition as a consistency check.

**Results:** Under the primary definition, 221 of 802 occupation pairs (27.56%; 95% CI 24.58–30.75) and 171 of 619 industry pairs (27.63%; 95% CI 24.25–31.28) were discordant. PMR-only elevation was more common than rate-only elevation (occupation 151 vs 70; industry 99 vs 72). Median rank correlations were 0.255 and 0.193. Point-estimate definitions raised discordance to 40.02% and 44.75%; 33 of 66 occupation pairs with at least 50 cause-specific deaths were discordant. The implied PMR-to-rate factor correlated with the all-cause mortality ratio for occupation suicide (ρ 0.811, n=22). The drug-overdose PMR table was empty in all four available years while its rate table was populated.

**Conclusions:** PMR and age-adjusted rate classifications disagree for about one in four NOMS 2023 cause-group pairs and rank groups weakly. Reports should present both metrics with uncertainty and document the platform gaps we identified.

**Keywords:** occupational mortality; proportionate mortality ratio; age-adjusted mortality rate; surveillance; data quality; United States

## Key points

**What is already known on this topic:** Proportionate mortality ratios are proportions of deaths and are influenced by all-cause mortality composition, whereas age-adjusted rates use workforce denominators; both are published side by side in the National Occupational Mortality Surveillance system.

**What this study adds:** In the 2023 NOMS tables, 27.56% of occupation pairs and 27.63% of industry pairs had discordant PMR and rate classifications, median rank correlations were only 0.255 and 0.193, and 33 of 66 high-information occupation pairs with at least 50 cause-specific deaths were discordant.

**How this study might affect research, practice, or policy:** Analysts should not present PMR rankings as risk rankings or use one metric alone; reports should show both PMR and age-adjusted rates with confidence intervals, and data stewards should document missing PMR tables and cross-table label mismatches.

## Introduction

Occupational mortality surveillance uses death certificates to monitor which causes of death contribute to mortality by occupation and industry. In the United States, the National Occupational Mortality Surveillance (NOMS) system, maintained by the National Institute for Occupational Safety and Health (NIOSH), combines death-certificate occupation and industry codes with cause-of-death information from state vital records [1–4]. NIOSH publishes NOMS tables through the Worker Health Charts (WHC) platform [1,2]. Because the tables are used for public health monitoring and occupational comparisons, how they classify groups and order causes is a measurement question [3,4].

Death-certificate occupation and industry data are recorded by funeral directors or attending physicians and are not primarily collected for research. Agreement with lifetime occupational histories varies by occupation and industry and is often moderate [5]. NOMS addresses some of these limits by pooling large numbers of deaths and by publishing age-adjusted PMRs alongside age-adjusted rates, but the two published metrics are not interchangeable [6–10]. A PMR is the proportion of deaths due to a given cause among workers in a group divided by the proportion among all workers, multiplied by 100 [2]. Its denominator is all-cause deaths in that group, not the workforce population. A PMR above 100 therefore indicates that the cause accounts for a larger share of deaths than it does nationally; it can be elevated because the cause is absolute high, because other causes of death are low in that group, or both [6–8]. Age-adjusted rates divide cause-specific deaths by a workforce denominator from the Current Population Survey and adjust for the age distribution [2,9]. The two metrics answer different questions and have different failure modes. The healthy worker survivor effect and selective employment further complicate comparisons between occupational groups [10].

Recent NOMS studies show why this distinction matters in practice. Analyses of deaths of despair [11] and law-enforcement suicide [12] used PMRs, whereas a population-wide study of law-enforcement officers reported age-standardized rates only [13]. A study of American Indian and Alaska Native workers reported age-adjusted PMRs [14]. National Center for Health Statistics descriptions of COVID-19 [15] and drug-overdose [16] mortality by usual occupation and industry reported rates and PMRs for single causes, and Morbidity and Mortality Weekly Report analyses of idiopathic pulmonary fibrosis [17], coal workers' pneumoconiosis [18] and chronic obstructive pulmonary disease [19] used PMRs for specific disease groups. A population-based analysis of cancer mortality by detailed occupation reported rates [20]. Journal of Occupational Health has published related work on occupational mortality across occupational classes [21], suicide mortality by occupation [22,25], mortality by employment history [23] and the occupational cancer burden estimated from age-standardized death rates [24]. Most of these studies report one metric and few compare PMR and rate classifications directly.

The gap is therefore empirical and methodological. Previous methodological work established that PMRs and standardized mortality ratios differ in theory, but it did not quantify how often the two metrics that NOMS publishes together produce different classifications across the current full cause list, both occupation and industry layers, and overlapping confidence intervals. We asked four descriptive questions. First, for the 2023 NOMS tables, how often do PMRs and age-adjusted mortality rates disagree on whether a cause-group pair is classified high, and in which direction? Second, how correlated are the two rankings, and how many groups appear in the top-five and top-ten lists for each metric? Third, does the disagreement persist under alternative definitions and in high-information groups? Fourth, does the all-cause mortality composition implied by the published counts account for part of the pattern, and what data-availability gaps condition the comparison? This is a measurement audit of publicly reported aggregate tables; it does not estimate causal effects or individual risk.

## Methods

### Study design, setting and ethics

We conducted a cross-sectional measurement audit of publicly available aggregate NOMS tables published in NIOSH Worker Health Charts for 2023 [1,2]. Data were accessed on 27 December 2026; 290 query responses (273 JSON, 17 HTML) were stored locally with SHA-256 hashes. We used the 2023 cross-section because it is the most recent year with both PMR and rate tables. Data include decedents aged 18–90 years with usual industry or occupation information in 2023 from 50 states and the District of Columbia. Earlier years covered fewer states (46 plus New York City in 2020; 49 plus New York City in 2021) [2] and are background only. The aggregate data contain no individual identifiers, so no ethics approval or consent was required. The manuscript follows the STROBE reporting guideline for cross-sectional studies [26].

### Cause categories, group pairing and exclusions

The 2023 NOMS interface returned 42 cause categories; the 37 analysable categories comprised three group-level categories (009 Major Cardiovascular Diseases, 010 Diseases of Heart, and 021 Malignant Neoplasms) and 34 leaf categories. For both the PMR and the age-adjusted rate, the occupation table lists 24 groups (22 civilian occupation groups plus Military and the platform label "Housewife") and the rate table lists 23 groups (All Occupations plus the same 22 civilian groups). The industry PMR table lists 21 groups (20 civilian groups plus Military), and the industry rate table lists 20 groups (All Industries plus 19 industry groups). Two PMR industry groups are merged into one rate group, so the industry layer can match at most 18 civilian groups.

We paired groups by exact label match within each layer and excluded All Occupations, All Industries, Military and Housewife from the primary pairs. A cause was analysable if at least eight matched groups were available in both metrics for that layer. Five of the 42 causes were excluded: 022 (female genital cancers), 023 (prostate cancer), 037 (syphilis) and 042 (pregnancy-related causes) returned empty PMR and rate tables in 2023; 045 (drug overdose) returned empty PMR tables while its rate table was available. The 37 analysable causes yielded 802 occupation pairs and 619 industry pairs. Estimates are available-case: they describe visible, label-matched pairs, not all possible cause-group cells. Of the 37, 34 were leaf and three group-level; they are not independent units and are described rather than treated as independent inferential samples.

### Metrics and definitions

The published PMR is an age-adjusted proportionate mortality ratio with a 95% confidence interval, and the published rate is an age-adjusted mortality rate per 100,000 with a 95% confidence interval [1,2]. For each cause and layer, we classified a group as high under the primary definition A when the PMR lower 95% confidence limit exceeded 100 and, separately, when the age-adjusted rate lower 95% confidence limit exceeded the published All Occupations (or All Industries) point estimate. A pair was discordant when one metric classified the group as high and the other did not. Rule A is a fixed-threshold descriptive rule, not a formal test of a rate difference; it uses NOMS interval information and avoids declaring a group distinct when its interval includes the reference value. Definition B applies a stricter interval comparison, and both rules are reported.

Four additional definitions tested the threshold. Definition B required the rate lower confidence limit to exceed the All aggregate upper confidence limit; definition C used point estimates for both metrics; definition D combined the PMR interval criterion with the rate point estimate; definition E combined the PMR point estimate with the rate interval criterion; and definition F used All Occupations as a cross-universe industry benchmark, not a like-for-like industry reference. All definitions were prespecified.

### Statistical measurement

For each layer we report the number of pairs, the number and percentage classified as high by PMR or by rate, the number and percentage discordant, the four direction categories (both high, PMR only high, rate only high, neither) and Wilson 95% confidence intervals [27]. Confidence intervals describe the precision of the percentage across the observed pairs. We do not present an overall chi-square p value across 37 overlapping causes because the pair counts are descriptive and the causes share groups and hierarchy.

For each cause and layer, we computed the Spearman rank correlation and Kendall τ-b between the PMR and rate rankings across matched groups, summarised these cause-level correlations with the median, quartile limits, minimum and maximum, and counted how many were below zero, below 0.5, or at least 0.7. Ranks used average ranks for ties and quartiles linear interpolation. A bootstrap 95% confidence interval for the median correlation used 10,000 resamples of the 37 cause-level correlations (seed 20261227); because causes share groups, this is a descriptive resampling summary, not a population sampling interval. We also counted the groups shared by the top-five and top-ten lists for each cause. Cause-level correlations are descriptive; their nominal p values are not used to claim a discovery.

For the all-cause composition check, we extracted all-cause death counts and Current Population Survey population figures from the published count tables. The identity (PMR/100) ÷ (group rate / All rate) equals the ratio of the All all-cause mortality rate to the group's all-cause mortality rate; after age adjustment it is approximate, not algebraic. We computed the implied factor (observed PMR/100 divided by the rate ratio to the All group) and correlated its logarithm with the logarithm of the all-cause mortality ratio using Spearman rank correlation. We also compared a crude PMR reconstructed from counts with the published age-adjusted PMR for occupation suicide (020) [9]. These calculations describe group-level structure and do not identify individual-level effects.

### Robustness and verification

We prespecified seven robustness checks: definition sensitivity (above); audit of special groups and labels; restriction to the 34 leaf causes; restriction to high-information pairs (rate or PMR confidence-interval relative width below 50%, or a cause-specific death count of at least 50); recomputation of the industry all-cause reference using only the 18 matched groups; cross-year description of six causes (007, 045, 020, 002, 033 and 039); and comparison of All Occupations and All Industries aggregate rates across 38 causes. Relative width was (upper limit − lower limit) divided by the estimate. We also audited cross-table arithmetic: group deaths against published all-cause totals, group populations against aggregate populations, and PMR-table totals against rate-table totals.

All analyses were run in Python 3.14 using standard libraries and NumPy. The analysis plan, derived panels and scripts are archived in a public repository. The main analysis and an independent re-verification script recomputed the derived panels, classifications, correlations and closure checks from the 290 cached responses; the verification script used an independent HTML parser and independent implementations of the rank correlations and Wilson intervals. Six live queries were repeated on 27 December 2026 to check that cached series were stable.

## Results

### Data coverage and paired groups

Thirty-seven of 42 causes met the analysability criterion (Appendix Table A1). The occupation layer contributed 802 cause-group pairs from 22 civilian groups, and the industry layer contributed 619 pairs from 18 matched civilian groups. The drug-overdose cause (045) had an All Occupations age-adjusted rate of 46.1 per 100,000 (95% CI 45.5–46.7) and 76,578 deaths in 2023.

### Agreement and disagreement between the two metrics

Table 1 reports the primary comparison. In the occupation layer, PMR classified 224 of 802 pairs (27.93%; 95% CI 24.94–31.13) as high and the age-adjusted rate classified 143 (17.83%; 15.34–20.63). The classifications disagreed for 221 pairs (27.56%; 24.58–30.75): PMR only high 151 (18.83%), rate only high 70 (8.73%), both high 73 (9.10%) and neither 508 (63.34%).

In the industry layer, PMR classified 165 of 619 pairs (26.66%; 23.32–30.28) as high, the rate classified 138 (22.29%; 19.19–25.74), and 171 (27.63%; 24.25–31.28) were discordant (PMR only 99, rate only 72, both 66, neither 382). PMR classified more pairs as high than the rate in both layers. A cause-cluster bootstrap (10,000 resamples of the 37 causes, seed 20261227) gave wider 95% intervals for discordance: 23.46–32.03 (occupation) and 23.62–31.57 (industry), without changing the pattern.

**Table 1. PMR and age-adjusted rate classifications for 37 analysable causes, NOMS 2023**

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

### Rank agreement and illustrative reversals

Rank agreement was weak in both layers. The median cause-level Spearman correlation was 0.255 in the occupation layer (IQR 0.130–0.506; mean 0.298; minimum −0.255 for cause 040; maximum 0.929 for cause 002) and 0.193 in the industry layer (IQR 0.043–0.394; mean 0.200; minimum −0.605 for cause 027; maximum 0.708 for cause 033). Correlations were negative for 6 occupation-layer causes and 9 industry-layer causes, below 0.5 for 27 and 32, and at least 0.7 for only 5 and 1, respectively (Appendix Table A2). The top-five lists shared on average 1.78 and 2.14 groups, and the top-ten lists 5.62 and 6.38 groups. Under random ordering (expected overlap k²/n), expected top-five overlap averaged 1.16 (occupation) and 1.50 (industry) and expected top-ten overlap 4.65 and 6.00; the observed industry top-ten overlap was close to chance.

Table 3 and Figure 2 show six illustrative pairs. For occupation suicide (020), Computer and Mathematical had a PMR of 170 (162–177; rank 2) but a rate of 40.4 (21.2–59.6; rank 7) whose interval included the All Occupations rate of 35.5 (34.2–36.8), so it was PMR only high, whereas Construction and Extraction was high by both metrics (PMR 115; rate 105.3). For occupation malignant neoplasms (021), Legal had the highest PMR (115; rank 1) but the lowest rate (493.5; rank 22) against an All Occupations rate of 965.9 (909.0–1022.8). For occupation All Other Diseases (040), Installation, Maintenance, and Repair had a PMR of 88 (rank 21) and a rate of 1951.9 (rank 3) whose interval included the All Occupations rate of 1023.5 (956.8–1090.2), so the pair was neither high. Table 3 also lists industry colorectal cancer and suicide examples. Figures 1 and 2 summarise classification, rank agreement and the six examples.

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
|---|---|---:|---:|---:|---:|---|---|
| Occupation, suicide (020) | Computer and Mathematical | 170 (162–177) | 2 | 40.4 (21.2–59.6) | 7 | 35.5 (34.2–36.8) | PMR only high |
| Occupation, suicide (020) | Construction and Extraction | 115 (112–117) | 11 | 105.3 (87.7–123.0) | 1 | 35.5 (34.2–36.8) | Both high |
| Occupation, malignant neoplasms (021) | Legal | 115 (113–118) | 1 | 493.5 (293.8–693.1) | 22 | 965.9 (909.0–1022.8) | PMR only high |
| Occupation, all other diseases (040) | Installation, Maintenance, and Repair | 88 (87–90) | 21 | 1951.9 (976.9–2927.0) | 3 | 1023.5 (956.8–1090.2) | Neither high |
| Industry, colorectal cancer (027) | Real Estate, Rental, and Leasing | 113 (105–122) | 3 (tied highest) | 38.4 (27.7–49.2) | 17 | 76.9 (72.4–81.4) | PMR only high |
| Industry, suicide (020) | Utilities | 149 (136–162) | 1 | 100.6 (43.0–158.2) | 2 | 35.4 (34.1–36.7) | Both high |

Note. Ranks refer to the ordering within that layer and cause; higher PMR or rate receives rank 1. The industry colorectal PMR of 113 was tied among three industries; the rank shown is the deterministic label-order rank. Classification uses definition A. Rate units are deaths per 100,000. For 040, the rate lower limit 976.9 is below the All Occupations point estimate 1023.5, so the pair is not high by rate under definition A despite a point estimate near twice the All rate.

### Definition sensitivity and robustness

Definition B, the stricter interval comparison, produced 222 discordant occupation pairs (27.68%) and 162 discordant industry pairs (26.17%); PMR-only elevation remained more common (159 vs 63 occupation pairs; 106 vs 56 industry pairs). Point-estimate definition C raised discordance to 321 (40.02%) in the occupation layer and 277 (44.75%) in the industry layer; the mixed definitions D and E produced 38.03–42.27% and 42.00–42.33% (Table 2, Figure 3A). The alternative industry reference, All Occupations, changed the industry count from 171 to 172 (27.79%). The range from 26% to 28% under the interval-based definitions and 38% to 45% under point-estimate definitions shows that the primary result is not produced by treating borderline values as significant.

Restriction to the 34 leaf causes gave 196 discordant occupation pairs (26.63%; 95% CI 23.56–29.94) and 151 discordant industry pairs (26.58%; 23.12–30.37), close to the primary result. Among pairs whose rate confidence interval had a relative width below 50%, 51 of 203 occupation pairs (25.12%; 19.66–31.51) and 64 of 231 industry pairs (27.71%; 22.33–33.81) were discordant. Among the 66 occupation pairs with a cause-specific death count of at least 50, 33 (50.0%) were discordant: 8 of 22 for suicide (020), 14 of 22 for malignant neoplasms (021), and 11 of 22 for All Other Diseases (040); in the industry layer the corresponding figure for suicide was 5 of 18 (27.78%). The 50.0% discordance in this subset exceeds the primary estimate and is concentrated in three causes; disagreement is not confined to small or suppressed cells (Appendix Table A4).

### All-cause mortality composition and age adjustment

The count tables allow an internal consistency check because the identity makes the implied factor track the all-cause ratio algebraically for crude rates and approximately after age adjustment. For occupation suicide (020), the Spearman correlation between the log implied factor and the log all-cause mortality ratio was 0.811 (n=22, p=5.0×10−6); the median absolute log difference was 0.242 and the sign agreed in 90.91% of groups. For industry suicide (020), the correlation was 0.775 (n=18, p=1.58×10−4; median absolute log difference 0.164; sign agreement 83.33%); for occupation malignant neoplasms (021) it was 0.684 (n=22, p=4.5×10−4; 0.265; 72.73%); and for occupation All Other Diseases (040) it was 0.596 (n=22, p=0.003441; 0.298; 72.73%) (Figure 3B–C; Appendix Table A5). These p values describe the fit of a partly algebraic identity and are not independent hypothesis tests. The industry all-cause reference was robust to restricting the denominator to the 18 matched groups: the correlation remained 0.775, the median absolute log difference was 0.170, and sign agreement was 88.89%.

Age adjustment also shifted the PMR values. For occupation suicide (020), a crude PMR reconstructed from death counts had a Spearman correlation of only 0.559 with the published age-adjusted PMR, and the median absolute difference was 26.45 points (range of published minus crude −65.9 to +57.3 points); Computer and Mathematical had a crude PMR of 212.9 and a published PMR of 170.0 (Figure 3D; Appendix Table A5.2). The residual after age adjustment shows that the identity is approximate for the published metrics; the analysis is a quantitative consistency check on group-level structure, not independent explanatory evidence.

### Data closure, label matching and availability gaps

Occupation PMR all-cause deaths summed to 2,368,072 and industry PMR all-cause deaths to 2,116,628, a difference of 251,444 between aggregate universes. Occupation rate All Occupations population (166,316,260) equalled the sum of the 22 civilian occupation groups. In the industry rate table, the All Industries population cell (257,699,707) differed from the sum of the 19 industry groups (166,316,253) by 91,383,454; we did not use that population cell for crude rates because the aggregate cell cannot be reconstructed from the group rows and its denominator universe is not documented. Suicide deaths matched the respective All aggregate rows (38,689 occupation, 38,356 industry). The industry PMR suicide total was 39,335, 979 above the rate table total; that gap equalled the 979 Military suicide deaths in the PMR table, and the industry PMR Military all-cause total was 30,238.

The availability gaps had three forms. First, the drug-overdose cause (045) had an empty PMR table in 2020–2023 for both layers while its rate table was populated (2023 All Occupations rate 46.1; 95% CI 45.5–46.7; 76,578 deaths). Second, causes 022, 023, 037 and 042 were empty in both tables in 2023. Third, the 2020–2022 pooled period returned PMR rows for five selected causes but no rate rows, and 2022 had additional rate suppression. The industry label merger also reduced the maximum matched industry groups from 20 civilian PMR groups to 18, and PMR tables included Military and Housewife groups absent from rate tables. Appendix Table A6 lists closure checks, excluded causes and unmatched labels; Appendix Table A8 shows that All Occupations and All Industries aggregate rates were nearly identical across 38 causes (median absolute difference 0.3 per 100,000; maximum 6.1; 36/38 intervals overlapped).

## Discussion

This measurement audit found that the PMR and age-adjusted rate tables published side by side by NOMS for 2023 lead to different classifications for about one in four cause-group pairs: 27.56% in the occupation layer and 27.63% in the industry layer under the primary definition. The two metrics also order groups weakly: median cause-level Spearman correlations were 0.255 and 0.193, and the top-five lists shared on average fewer than three groups. These are descriptive properties of the published tables, not evidence that one metric is correct and the other wrong.

The pattern is consistent with what PMR measures. A PMR compares the cause-specific share of deaths in a group with the cause-specific share among all workers. A group whose all-cause mortality is low can have a high PMR for a cause even when its absolute rate is modest, and a group with high all-cause mortality can have a high absolute rate without an elevated PMR [6–8]. As expected from the identity, the implied PMR-to-rate factor was associated with the all-cause mortality ratio for occupation suicide (ρ 0.811) and industry suicide (ρ 0.775), with lower but still positive correlations for malignant neoplasms and All Other Diseases; this is an internal consistency check, and the association is partly algebraic for crude quantities. The examples make the composition pattern concrete: Legal had the top PMR for malignant neoplasms and the lowest rate, while Installation, Maintenance, and Repair had a low PMR and a rate almost twice the national value whose interval still overlapped the national estimate. The healthy worker survivor effect and differences in workforce age structure can produce similar patterns [10]. Age adjustment changes the PMR values materially (crude versus published PMR correlation 0.559; median absolute difference 26.45 points), so the association with all-cause composition is an approximate group-level description. Individual age, sex, race and ethnicity, education, job tenure and exposure data would be needed to separate these explanations.

Analysts, editors and communications staff should not turn a PMR ranking into a list of highest-risk occupations or industries, and they should not rely on age-adjusted rates alone to describe the burden of a cause. When NOMS tables are used, both metrics and their confidence intervals should be reported, and the metric that supports a claim should be named. The high-information subsets reinforce this advice: even among occupation pairs with at least 50 cause-specific deaths, one half were discordant, and the leaf-cause restriction changed the discordance share by less than one percentage point. The definition sensitivity analysis shows that the exact percentage depends on how a high group is defined, but the direction is stable: interval-based definitions give about 26–28% discordance, while point-estimate definitions give 38–45%. A report that presents only a PMR top-five list, or only a rate top-five list, can therefore produce a different account of the same cause.

The platform findings matter for reproducibility. Users of NOMS need to know that drug-overdose PMR is absent for all four available years even though rate data are present, that four cause categories are empty in both tables, that some pooled-year queries return PMR only, that the industry rate table merges two PMR groups into one, and that the All Industries population cell does not equal the sum of the industry groups. These details change which groups can be paired, whether a denominator can be reconstructed, and whether missing means zero deaths, suppression, or non-publication. Publishing a machine-readable availability matrix, documenting the reasons for empty tables and label mergers, and returning complete group counts for each table would make audits like this reproducible by default. NIOSH's topic-page caveats that PMR above 100 does not imply causation and may bias risk estimates toward the null [2] are consistent with our findings.

Although this audit uses US NOMS tables, the framework applies to any surveillance system that publishes PMRs and rates side by side with documented group labels, confidence intervals and denominator definitions. Japanese and European systems could apply the same comparison after harmonising classifications.

Strengths of this audit include the complete 2023 cause list, both occupation and industry layers, five classification definitions plus an alternative industry reference, a prespecified analysis plan, an explicit all-cause composition analysis, and an independent re-verification of the derived panels and statistics from the frozen responses. We could not recompute age adjustment, adjust for individual age, sex, race and ethnicity, education or job tenure, or estimate exposure-response relationships. The NOMS PMR tables condition on all-cause deaths and the rate tables use Current Population Survey denominators; both include people aged 18–90 and depend on death-certificate occupation and industry coding [5]. The 37 causes include three group-level categories and 34 leaf categories, so the cause-level statistics are not independent. Suppression and missing tables limit the visible groups, and the 2020–2022 series are affected by changing state coverage and disclosure rules. The 2023 cross-section cannot describe time trends, and none of the observed associations identifies a causal effect.

## Conclusions

In the 2023 NOMS public tables, PMRs and age-adjusted mortality rates disagreed on the high classification for roughly one in four cause-group pairs and ranked occupation and industry groups weakly. The interval-based definitions gave a consistent range, while the highest-information occupation subset showed even greater disagreement (33 of 66 pairs). Presenting both metrics with confidence intervals, naming the metric behind any claim, and documenting the platform's empty tables and label mismatches would make occupational mortality reporting more transparent. The audit provides a reproducible baseline for users of NOMS.

## Conflict of interest

The author declares that there are no competing interests.

## Data availability statement

The 290 frozen WHC NOMS query responses, derived panels, analysis code, figures, appendices and verification outputs are available in the public GitHub repository at https://github.com/wangchengxuanjunhui/noms-pmr-rate-measurement-audit. The source data are publicly available from the NIOSH Worker Health Charts at https://wwwn.cdc.gov/NIOSH-WHC/chart/noms and the NOMS topic page at https://www.cdc.gov/niosh/topics/NOMS/. The repository contains no individual-level data.

## Study funding

This research received no specific grant from any funding agency in the public, commercial or not-for-profit sectors.

## Ethics approval

This study used publicly available aggregate data from the NIOSH Worker Health Charts with no individual identifiers; no ethics approval or consent was required.

## Acknowledgements

Not applicable.

## Author contributions

Chengxuan Wang conceived and designed the study, retrieved and analysed the data, wrote the manuscript and approved the final version.

## Use of AI

The author used DeepSeek Harness (an AI coding and writing assistant) to support Python analysis scripting, number reconciliation, reference formatting checks and English language editing. The study design, classification definitions, data interpretation, final wording and all reported numbers were checked against the frozen source data by the author, who takes full responsibility for the content.

## References

1. National Institute for Occupational Safety and Health. Worker Health Charts: National Occupational Mortality Surveillance (NOMS). Atlanta, GA: NIOSH; 2026 [accessed 27 December 2026]. Available from: https://wwwn.cdc.gov/NIOSH-WHC/chart/noms
2. National Institute for Occupational Safety and Health. National Occupational Mortality Surveillance (NOMS). Atlanta, GA: NIOSH; 2026 [accessed 27 December 2026]. Available from: https://www.cdc.gov/niosh/topics/NOMS/
3. Robinson CF, Walker JT, Sweeney MH, Shen R, Calvert GM, Schumacher PK, et al. Overview of the National Occupational Mortality Surveillance (NOMS) system: leukemia and acute myocardial infarction risk by industry and occupation in 30 US states 1985-1999, 2003-2004, and 2007. Am J Ind Med. 2015;58(2):123-137. doi:10.1002/ajim.22408
4. Dubrow R, Sestito JP, Lalich NR, Burnett CA, Salg JA. Death certificate-based occupational mortality surveillance in the United States. Am J Ind Med. 1987;11(3):329-342. doi:10.1002/ajim.4700110309
5. Schade WJ, Swanson GM. Comparison of death certificate occupation and industry data with lifetime occupational histories obtained by interview: variations in the accuracy of death certificate entries. Am J Ind Med. 1988;14(2):121-136. doi:10.1002/ajim.4700140203
6. Decouflé P, Thomas TL, Pickle LW. Comparison of the proportionate mortality ratio and standardized mortality ratio risk measures. Am J Epidemiol. 1980;111(3):263-269. doi:10.1093/oxfordjournals.aje.a112895
7. Miettinen OS, Wang JD. An alternative to the proportionate mortality ratio. Am J Epidemiol. 1981;114(1):144-148. doi:10.1093/oxfordjournals.aje.a113161
8. Stewart W, Hunting K. Mortality odds ratio, proportionate mortality ratio, and healthy worker effect. Am J Ind Med. 1988;14(3):345-353. doi:10.1002/ajim.4700140312
9. Inskip H, Beral V, Fraser P, Haskey J. Methods for age-adjustment of rates. Stat Med. 1983;2(4):455-466. doi:10.1002/sim.4780020404
10. Arrighi HM, Hertz-Picciotto I. The evolving concept of the healthy worker survivor effect. Epidemiology. 1994;5(2):189-196. doi:10.1097/00001648-199403000-00009
11. Rayhall C, Hawkins D. Occupational differences in deaths of despair in the United States, using data from the National Occupational Mortality Surveillance System. J Occup Environ Med. 2022;64(4):356-360. doi:10.1097/JOM.0000000000002435
12. Violanti JM, Steege A. Law enforcement worker suicide: an updated national assessment. Policing. 2021;44(1):18-31. doi:10.1108/PIJPSM-09-2019-0157
13. Tanksley PT, Barnes J, Blair JP, Martaindale MH. Mortality among law enforcement officers in the United States: a population-wide analysis of the National Occupational Mortality Surveillance data, 2020-2023. Lancet Reg Health Am. 2025;52:101270. doi:10.1016/j.lana.2025.101270
14. Wingate KC, McCanlies E, Steege AL, Sieber WK, Dalsey E. Mortality of American Indian and Alaska Native workers by occupation and industry, 2020-2022. J Safety Res. 2025;95:455-467. doi:10.1016/j.jsr.2025.10.025
15. Billock R, Steege A, Miniño A. COVID-19 mortality by usual occupation and industry: 46 states and New York City, United States, 2020. Hyattsville, MD: National Center for Health Statistics; 2022. doi:10.15620/cdc:120292
16. Billock R, Steege A, Miniño A. Drug overdose mortality by usual occupation and industry: 46 states and New York City, United States, 2020. Hyattsville, MD: National Center for Health Statistics; 2023. doi:10.15620/cdc:128631
17. Mazurek JM, Syamlal G, Weissman DN. Idiopathic pulmonary fibrosis mortality by industry and occupation — United States, 2020-2022. MMWR Morb Mortal Wkly Rep. 2025;74(7):109-115. doi:10.15585/mmwr.mm7407a1
18. Mazurek JM, Dodd KE, Syamlal G, Blackley DJ, Weissman DN. Coal workers' pneumoconiosis-associated deaths — United States, 2020-2023. MMWR Morb Mortal Wkly Rep. 2025;74(41):627-633. doi:10.15585/mmwr.mm7441a1
19. Syamlal G, Kurth LM, Dodd KE, Blackley DJ, Hall NB, Mazurek JM. Chronic obstructive pulmonary disease mortality by industry and occupation — United States, 2020. MMWR Morb Mortal Wkly Rep. 2022;71(49):1550-1554. doi:10.15585/mmwr.mm7149a3
20. Lesinski JD, Yi J, Ghias E, Fisher JL, Baker MG, Llanos AAM, et al. Cancer mortality rates by detailed occupation among US working-age adults between 2020 and 2023: a population-based study. Lancet Oncol. 2026;27(1):79-89. doi:10.1016/S1470-2045(25)00593-5
21. Dhungel B, Murakami T, Wada K, Gilmour S. Mortality risks among blue- and white-collar workers: a time series study among Japanese men aged 25-64 years from 1980 to 2015. J Occup Health. 2021;63(1):e12215. doi:10.1002/1348-9585.12215
22. Jang J, Kim Y, Song J, Kim I. Occupation, work-related stress, and personal characteristics among suicide deaths with occupation-related compensation claims in Korea. J Occup Health. 2021;63(1):e12233. doi:10.1002/1348-9585.12233
23. Kanamori S, Kondo N, Takamiya T, Kikuchi H, Inoue S, Tsuji T, et al. Social participation and mortality according to company size of the longest-held job among older men in Japan: a 6-year follow-up study from the JAGES. J Occup Health. 2021;63(1):e12216. doi:10.1002/1348-9585.12216
24. Ling S, Zhou L, Wu Y, Zhang X, Han W, Cui L, et al. Global, regional, and national burden of cancers attributable to occupational risks from 1990 to 2019. J Occup Health. 2024;66(1):uiae040. doi:10.1093/joccuh/uiae040
25. Messias E, Azasu EK, Nayeem N, Lin PI, Grucza RA. Suicide deaths by occupation skill level and educational attainment in the United States. J Occup Health. 2024;67(1):uiae078. doi:10.1093/joccuh/uiae078
26. von Elm E, Altman DG, Egger M, Pocock SJ, Gøtzsche PC, Vandenbroucke JP. The Strengthening the Reporting of Observational Studies in Epidemiology (STROBE) statement: guidelines for reporting observational studies. PLoS Med. 2007;4(10):e296. doi:10.1371/journal.pmed.0040296
27. Wilson EB. Probable inference, the law of succession, and statistical inference. J Am Stat Assoc. 1927;22(158):209-212. doi:10.1080/01621459.1927.10502953

## Figure legends

**Figure 1.** Classification and rank agreement between PMR and age-adjusted mortality rate, NOMS 2023. (A) Share of cause-group pairs classified as both high, PMR only high, rate only high, or neither under definition A; 802 occupation pairs and 619 industry pairs. (B) Spearman rank correlation between PMR and rate rankings for each of 37 analysable causes; each point is one cause, and the dotted line marks equality. Median correlation was 0.255 in the occupation layer and 0.193 in the industry layer. Annotated causes are labelled by NOMS code and short name.

**Figure 2.** PMR and age-adjusted rate for six illustrative cause layers, NOMS 2023. Each point is one civilian occupation or matched industry group. Point colour indicates classification under definition A: orange, PMR only high; green, rate only high; blue, both high; grey, neither high. Vertical dashed line, PMR = 100; horizontal dotted line, All Occupations or All Industries rate. Panels show occupation suicide (020), occupation malignant neoplasms (021), occupation All Other Diseases (040), industry colorectal cancer (027), industry suicide (020), and occupation assault (002). The vertical axis is logarithmic; some rates are suppressed for groups not shown.

**Figure 3.** Definition sensitivity and all-cause composition check. (A) Percentage of pairs classified as discordant under definitions A–E for both layers and definition F for the industry layer; points are percentages and bars are Wilson 95% confidence intervals. (B) Log implied PMR-to-rate factor against log all-cause mortality ratio for occupation suicide (020), n=22; Spearman ρ 0.811, p=5.0×10−6. (C) Same comparison for industry suicide (020), n=18; Spearman ρ 0.775, p=1.58×10−4. (D) Crude PMR reconstructed from death counts against published age-adjusted PMR for occupation suicide (020), n=22; identity line dashed; Spearman ρ 0.559, median absolute difference 26.45 points. The identity equation is approximate after age adjustment and these panels describe group-level structure, not causal effects.

**Supplementary material.** Appendix Tables A1–A8 (Appendix_en_v2_JOH.md) and STROBE checklist (STROBE_checklist_en_v2_JOH.md).
