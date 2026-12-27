# Numbers traceability · Manuscript_en_v2_JOH.md

> Date: 2026-12-27 ｜ Target journal: Journal of Occupational Health ｜ Source of record: `阶段2-B-职业死亡测量审计/results_stage2.json`, `verify_stage2_result.json`, `pairs_2023_panel.csv`, `cause_2023_panel.csv`, `denominators_2023_panel.csv`, `year_selected_2020_2023.csv`.
> Reconciliation script: `_src/round020_noms/stage3/verify_numbers_en_v2.py` ｜ Result: **229 assertions, 0 failed, PASS** (`verify_numbers_en_v2_result.json`).
> Format limits (JOH Original Article): abstract 242/250 words; Key points 133/250 words; main text 3,963/4,000 words; references 27/40; figures + tables 3 + 3 = 6/6; JOH self-citations 5 ≥ 3.
> Note: v1 had 219 assertions and 3,919 words; v2 adds cluster-bootstrap, definition B direction and random-overlap checks after Gate B v1. The v1 results file is retained as `verify_numbers_en_v1_result.json`.

## 1. Main classification numbers

| Manuscript value | Source key | Checked |
|---|---|---:|
| 290 cached responses (273 JSON, 17 HTML) | `inputs.n_cache_files`, `n_json`, `n_html` | yes |
| 42 cause categories; 37 analysable; 34 leaf; 3 group-level | `main_results.*.n_causes`; stage 2 panel structure | yes |
| 802 occupation pairs; 619 industry pairs | `main_results.occupation.n_pairs`, `industry.n_pairs` | yes |
| Occupation PMR high 224 (27.93%; 24.94–31.13) | `main_results.occupation.n_pmr_high / pmr_high_pct / pmr_high_wilson` | yes |
| Occupation rate high 143 (17.83%; 15.34–20.63) | `main_results.occupation.n_rate_high / rate_high_pct / rate_high_wilson` | yes |
| Occupation discordant 221 (27.56%; 24.58–30.75) | `main_results.occupation.n_discordant / discordant_pct / discordant_wilson` | yes |
| Occupation directions 151 / 70 / 73 / 508 (18.83 / 8.73 / 9.10 / 63.34%) | `main_results.occupation.direction` and `direction_pct` | yes |
| Industry PMR high 165 (26.66%; 23.32–30.28) | `main_results.industry.*` | yes |
| Industry rate high 138 (22.29%; 19.19–25.74) | `main_results.industry.*` | yes |
| Industry discordant 171 (27.63%; 24.25–31.28) | `main_results.industry.*` | yes |
| Industry directions 99 / 72 / 66 / 382 (15.99 / 11.63 / 10.66 / 61.71%) | `main_results.industry.direction` and `direction_pct` | yes |
| Cause-cluster bootstrap 95% intervals: 23.46–32.03 (occupation), 23.62–31.57 (industry) | Recomputed from `pairs_2023_panel.csv` by resampling the 37 `cause_code` clusters 10,000 times with seed 20261227; stored in `cluster_bootstrap_check.json` / reported in v2 | yes |
| Spearman median 0.255 (IQR 0.130–0.506; mean 0.298; min −0.255; max 0.929; bootstrap 0.178–0.383) | `main_results.occupation.*` | yes |
| Spearman median 0.193 (IQR 0.043–0.394; mean 0.200; min −0.605; max 0.708; bootstrap 0.101–0.336) | `main_results.industry.*` | yes |
| Top-five overlap 1.78 / 2.14; top-ten 5.62 / 6.38 | `main_results.*.top5_overlap_mean`, `top10_overlap_mean` | yes |
| Expected top-five overlap 1.16 / 1.50; expected top-ten 4.65 / 6.00 | Mean of k²/n across the 37 causes per layer in `cause_2023_panel.csv` (k=5 or 10; n=n_groups) | yes |
| Negative ρ 6 / 9; ρ<0.5 27 / 32; ρ≥0.7 5 / 1 | `main_results.*.rho_negative / rho_lt_0_5 / rho_ge_0_7` | yes |

## 2. Sensitivity and robustness

| Manuscript value | Source key | Checked |
|---|---|---:|
| Definitions B–E discordant counts and percentages (Table 2) | `sensitivity.occupation.*`, `sensitivity.industry.*` | yes |
| Definition B direction: PMR-only 159 vs rate-only 63 (occupation); 106 vs 56 (industry) | Recomputed from `pmr_high_strict` / `rate_high_strict` in `pairs_2023_panel.csv`; recorded in `cluster_bootstrap_check.json` | yes |
| Industry alternative reference F 172 (27.79%; 24.40–31.44) | `sensitivity.industry.F_alt_reference_all_occupations` | yes |
| Leaf-only 196/736 (26.63%; 23.56–29.94) and 151/568 (26.58%; 23.12–30.37) | `robustness.R3_leaf_only.*` | yes |
| Rate CI width <50%: 51 of 203 (25.12%; 19.66–31.51), 64 of 231 (27.71%; 22.33–33.81) | `robustness.R4_high_info.*.high_info_rate_lt50` | yes |
| Cause-specific deaths ≥50: 33 of 66 (50.0%); 020 8/22, 021 14/22, 040 11/22; industry 020 5/18 (27.78%) | `robustness.R4_high_info.*.condition_deaths_ge50` | yes |
| Industry all-cause reference: 166,316,253 population; ρ 0.775; sign 88.89% | `robustness.R5_industry_crude_reference.*` | yes |
| Aggregate rate equivalence: median 0.3, max 6.1 (009), 36/38 overlap | `robustness.R7_aggregate_rate_equivalence.*` | yes |

## 3. Mechanism, examples and closure

| Manuscript value | Source key | Checked |
|---|---|---:|
| Occupation suicide ρ 0.811 (n=22; p=5.0×10−6; median abs log diff 0.242; sign 90.91%) | `mechanism.occupation_suicide_020.*` | yes |
| Industry suicide ρ 0.775 (n=18; p=1.58×10−4; 0.164; 83.33%) | `mechanism.industry_suicide_020.*` | yes |
| Occupation neoplasm ρ 0.684 (p=4.5×10−4; 0.265; 72.73%) | `mechanism.occupation_neoplasm_021.*` | yes |
| Occupation all other diseases ρ 0.596 (p=0.003441; 0.298; 72.73%) | `mechanism.occupation_other_040.*` | yes |
| Crude vs published PMR: ρ 0.559; median |Δ| 26.45; range −65.9 to +57.3; Computer 212.9 vs 170.0 | `mechanism.crude_pmr_vs_published_020_occupation.*` | yes |
| Table 3 example values (Computer, Construction, Legal, Installation, Real Estate, Utilities) | `examples.suicide_occupation`, `neoplasm_occupation`, `other_diseases_occupation`, `colorectal_industry`, `suicide_industry` | yes |
| Closure: 2,368,072; 2,116,628; 251,444; 166,316,260; 257,699,707; 166,316,253; 91,383,454; 38,689; 38,356; 39,335; 979; 30,238 | `external_validation.count_table_closure.*` | yes |
| Drug overdose 045: rate 46.1 (45.5–46.7); 76,578 deaths; PMR empty 2020–2023 | `drug_overdose_045_gap.*`; `robustness.R6_cross_year_context.045` | yes |

## 4. Correction and revision notes

- Stage 2 corrected the Stage 1 industry top-five overlap from 2.11 to 2.14; this manuscript uses 2.14.
- Stage 3 v1 caught and corrected the relative CI width definition to `(upper − lower) / estimate` (matching Stage 2 panels).
- Gate B v1 changes in v2 (all re-verified): definition A called a fixed-threshold descriptive rule; definition B direction added; cause-cluster bootstrap added; rank/quartile tie handling stated; random-overlap expectations added; available-case statement added; definition F labelled cross-universe benchmark; population-cell anomaly explanation added; high-information 33/66 result no longer described as similar to 27.56%; all-cause composition section reframed as an internal consistency check with nominal p values; transferability paragraph added; AI disclosure and "Housewife" platform label clarified.
- The main text does not cite 2000 US standard population (not published on the NOMS pages used); no causal or risk-ranking language is used.
- The 2020–2022 cross-year values are in Appendix Table A7 only and are described as background, not trend estimates.

## 5. Reference and self-citation verification

- `参考文献核验_en_v1.json`: 25 DOI-indexed references returned VERIFIED by `reference_verify` (2026-12-27); the two NIOSH web pages (references 1 and 2) are official non-DOI web sources documented with URL, retrieval date and cached pages. `reference_verify` returned CHECK for those two because it matched unrelated scholarly records; they are not counted as DOI-verified articles.
- Target-journal self-citations: 5 JOH articles (Dhungel 2021, Jang 2021, Kanamori 2021, Ling 2024, Messias 2024), all returned VERIFIED by `reference_verify`; `本刊自引核验.json` records DOIs and citation locations.
