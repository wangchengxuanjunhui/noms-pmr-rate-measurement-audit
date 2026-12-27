# Divergence between proportionate mortality ratios and age-adjusted mortality rates in US occupational mortality surveillance, 2023

This repository contains the analysis code, cached public data, derived panels, figures, manuscript files and pre-submission audit records for a cross-sectional measurement audit of the 2023 public tables of the US National Occupational Mortality Surveillance (NOMS) system, published by the National Institute for Occupational Safety and Health (NIOSH) through the Worker Health Charts (WHC).

## What the study does

- Uses 290 cached public WHC/NOMS responses (273 JSON and 17 HTML files) collected on 27 December 2026, covering 42 cause categories for 2023.
- Pairs the published age-adjusted proportionate mortality ratio (PMR) and age-adjusted mortality rate for each cause and group: 37 analysable causes yielded 802 occupation-layer pairs (up to 22 civilian groups) and 619 industry-layer pairs (up to 18 matched civilian groups).
- Under the primary fixed-threshold definition A, 221/802 occupation pairs (27.56%; Wilson 95% CI 24.58-30.75; cause-level resampling interval 23.46-32.03) and 171/619 industry pairs (27.63%; 24.25-31.28; resampling 23.62-31.57) were discordant. PMR-only elevation was more common than rate-only elevation (151 vs 70 occupation; 99 vs 72 industry).
- Reports median cause-level Spearman rank correlations of 0.255 (occupation) and 0.193 (industry), top-list overlap with random-order expectations, five classification definitions (A-E) plus a cross-universe industry benchmark (F), leaf-cause and high-information robustness checks, and a cause-level resampling sensitivity.
- Examines all-cause mortality composition as an internal consistency check: the implied PMR-to-rate factor tracked the all-cause mortality ratio (occupation suicide rho 0.811; industry suicide 0.775), with the caveat that this relationship is partly algebraic for crude quantities and approximate after age adjustment.
- Audits data availability and closure: drug-overdose PMR tables were empty in 2020-2023 while rate tables were populated; causes 022/023/037/042 were empty in both tables; the 2020-2022 pooled period returned PMR only for five selected causes; industry labels are merged between PMR and rate tables; and the All Industries population cell does not equal the sum of the industry groups.
- This is a descriptive measurement audit. It does not estimate causal effects, individual risk, or which metric is "correct", and it does not validate death-certificate occupation coding against an external gold standard.

## Repository layout

- `manuscript/` - Manuscript_en_v2_JOH.md, Appendix_en_v2_JOH.md (Tables A1-A8), STROBE checklist, cover letter.
- `figures/` - 600 dpi PNG and TIFF figures, figure source CSVs, make_figures_noms.py, verify_figures_noms.py and verification result.
- `data/` - derived Stage 2 panels and results JSON, cluster bootstrap check, number verification results, reference and self-citation checks, and `whc_cache/` with the 290 public WHC responses.
- `scripts/` - Stage 1 fetching/checking, Stage 2 panel building/analysis/verification, Stage 3 figure/appendix/reconciliation scripts, Gate A proof builder, and Gate B prompt/vendor runners. API keys are never stored in the repository; the vendor runner reads them from the local environment/credentials file at runtime.
- `gates/` - Gate A proof PDFs/DOCX and page-inspection record, Gate B v1/v2 review records and raw model responses, Gate C record, writing-gate record, numbers traceability, quality gate report, target journal recommendation, innovation evaluation, self-citation verification, pre-submission checklist and handoff list.

## Data source and caveats

The source data are publicly available from the NIOSH Worker Health Charts (https://wwwn.cdc.gov/NIOSH-WHC/chart/noms) and the NOMS topic page (https://www.cdc.gov/niosh/topics/NOMS/). The 2023 tables cover people aged 18-90 with usual industry or occupation information from 50 states and the District of Columbia; earlier years had narrower state coverage. The data are aggregate and contain no individual identifiers. Small-cell suppression and missing tables mean that estimates are available-case and describe visible, label-matched pairs. The 37 causes include three group-level categories and 34 leaf categories and are not independent units.

## Reproducing the checks

- `python scripts/verify_numbers_en_v2.py` (expects the stage 3 directory structure on the original machine; outputs 229 assertions, 0 failed).
- `python scripts/verify_figures_noms.py` (expects figures/ under the stage 3 directory; outputs 36 checks, 0 failed).
- `python scripts/compute_cluster_bootstrap_noms.py` (recomputes the cause-level resampling intervals and random-overlap expectations from `data/pairs_2023_panel.csv` and `data/cause_2023_panel.csv`).
- The full Stage 2 verification result (`verify_stage2_result.json`) contains 2,496 independent assertions, 0 failed.

## Repository contents

Total files: 376 (including 290 cached WHC responses). The repository contains no individual-level data.

## License

MIT License; see LICENSE.
