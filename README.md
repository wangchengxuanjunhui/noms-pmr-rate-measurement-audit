# Divergence between proportionate mortality ratios and age-adjusted rates in US occupational mortality surveillance, 2023: a cross-sectional measurement audit of the National Occupational Mortality Surveillance system

This repository contains the analysis code, cached public data, derived panels, figures, manuscript files and pre-submission audit records for a cross-sectional measurement audit of the 2023 public tables of the US National Occupational Mortality Surveillance (NOMS) system, published by the National Institute for Occupational Safety and Health (NIOSH) through the Worker Health Charts (WHC).

## Current status (2027-01-02)

- Target journal: Archives of Environmental & Occupational Health (Taylor & Francis; SCIE, JCR partition and CAS partition pending verification; metric source: Taylor & Francis journal page read 2027-01-02, IF 1.2, CiteScore 4.4 Q2, no APC), Full-Length Manuscript, sole author and corresponding author Chengxuan Wang (ORCID 0009-0002-9609-2968). This journal is outside the two journals that desk-rejected the earlier editions (Journal of Occupational and Environmental Medicine and Annals of Epidemiology).
- Current manuscript: `manuscript/Manuscript_en_v3.1_AEOH.md` (205 lines, 32,607 bytes; title 73 characters; unstructured abstract 179 words; 7 keywords; 3 tables and 3 figures; 31 numbered references including four Archives of Environmental & Occupational Health self-citations; Supplementary Tables A1 to A9). It differs from `manuscript/Manuscript_en_v3.0_AEOH.md` only by swapping Table 2 and Table 3 numbering and block order so that first table citations follow [1, 2, 3], with no change to any number.
- The v3.0 edition restructured the Annals v2.2 edition for the AEOH scope: it adds policy and surveillance-report practice implications, and keeps all numeric evidence, the six definition variants A to F, the NCHS 2023 external benchmark and the public data availability statement.
- Earlier submissions: JOEM v1 (`manuscript/Manuscript_en_v1_JOEM.md`, JOEM-26-12945, submitted 2026-12-27) was desk-rejected on 2026-12-29; Annals of Epidemiology v2.1 (AEP-D-26-02449, submitted 2026-12-30) was withdrawn on 2026-12-31 to correct the author list; Annals of Epidemiology v2.2 (AEP-D-26-02455, submitted 2026-12-31 07:11 Beijing time) was desk-rejected on 2027-01-02 by two editorial board members on priority rating, without reviewer comments. The submission lock was released on 2027-01-02 08:34 Beijing time and no manuscript is under review.
- Pre-submission gates for AEOH v3.1: numeric reconciliation 108 assertions, 0 failed; STROBE checklist reports 31 of 31 applicable subitems (100.0%, 3 not applicable); Gate A proof v3.1 inspected page by page (21 pages); `gate_text.py` returns FAIL 0 and WARN 0 on the manuscript, STROBE checklist and supplementary appendix; `writing_check` passed; `writing-gate` passed on the manuscript, STROBE checklist and numeric reconciliation; `paper_quality_gate` PASS 100/100 (2027-01-02 09:51). Pending before submission: three-vendor Gate B adversarial review and P0 re-review, submission package assembly and final machine checks. The v3.1 manuscript has not been submitted and no lock is active.
- The new-manual files `manuscript/论证链自检.md` and `manuscript/AI使用记录.md` include the v3.0 and v3.1 AEOH sections; the R-10 desk-rejection record is `manuscript/退稿处理记录_R-10_AnnalsOfEpidemiology_AEP-D-26-02455_20270102.md`.

## What the study does

- Uses 290 cached public WHC/NOMS responses (273 JSON and 17 HTML files) collected on 27 December 2026, covering 42 cause categories for 2023.
- Pairs the published age-adjusted proportionate mortality ratio (PMR) and age-adjusted mortality rate for each cause and group: 37 analyzable causes yielded 802 occupation-layer pairs (up to 22 civilian groups) and 619 industry-layer pairs (up to 18 matched civilian groups).
- Under the primary fixed-threshold definition A, 221/802 occupation pairs (27.56%; Wilson 95% CI 24.58-30.75; cause-cluster bootstrap interval 23.46-32.03) and 171/619 industry pairs (27.63%; 24.25-31.28; resampling 23.62-31.57) were discordant. PMR-only elevation was more common than rate-only elevation (151 vs 70 occupation; 99 vs 72 industry).
- Reports median cause-level Spearman rank correlations of 0.255 (occupation) and 0.193 (industry), top-list overlap with random-order expectations, five classification definitions (A-E) plus a cross-universe industry benchmark (F), leaf-cause and high-information robustness checks, and a cause-level resampling sensitivity.
- Examines all-cause mortality composition as an internal consistency check: the implied PMR-to-rate factor tracked the all-cause mortality ratio (occupation suicide rho 0.811; industry suicide 0.775), with the caveat that this relationship is partly algebraic for crude quantities and approximate after age adjustment.
- Compares NOMS 2023 All Occupations age-adjusted rates with NCHS 2023 final national age-adjusted rates (Supplementary Table A9): the summed 21 top-level NOMS rates were 4,628.8 per 100,000 versus 750.5 nationally (6.17 times), matched cause ratios were 2.52 to 7.57 (median 6.64) across 12 causes, and the crude rate implied by counts was 1,423.8 versus 922.9 (1.54 times).
- Audits data availability and closure: drug-overdose PMR tables were empty in 2020-2023 while rate tables were populated; causes 022/023/037/042 were empty in both tables; the 2020-2022 pooled period returned PMR only for five selected causes; industry labels are merged between PMR and rate tables; and the All Industries population cell does not equal the sum of the industry groups.
- This is a descriptive measurement audit. It does not estimate causal effects, individual risk, or which metric is "correct", and it does not validate death-certificate occupation coding against an external gold standard.

## Repository layout

- `manuscript/` - Annals of Epidemiology submission version v2.2 (sole-author, `Manuscript_en_v2.2_Annals.md`), v2.1 (`Manuscript_en_v2.1_Annals.md`) and v2 (`Manuscript_en_v2_Annals.md`), STROBE checklists v2, v2.1 and v2.2, Supplementary Table A9, the 297-line Supplementary Appendix with Tables A1 to A8 (`Appendix_en_v2_JOH.md`) and its Annals destination editions (`Supplementary_Appendix_Annals_v2.1_2026-12-30.md` and `Supplementary_Appendix_Annals_v2.2_2026-12-31.md`), the v2.2 title page, cover letter and highlights plus the earlier v2.1 versions, the package assembly records and the stage 6 submission-readiness records for v2.1 and v2.2, v2 and v2.1 numeric reconciliation reports, the v2.1 revision record, Gate A page records for v2, v2.1 and v2.2 with the v2.1 and v2.2 proof DOCX/PDF, Gate B review records for v2 and v2.1, the Gate C v2.1 record, the argument-chain self-check (论证链自检.md) and AI-use record (AI使用记录.md), the Annals of Epidemiology journal recommendation, the innovation assessment (36/40), the R-05 desk-rejection handling record, the v2.1 submission send record with a withdrawal note, and the earlier JOEM v1 submission files and JOH v2 Markdown files for provenance. The AEOH resubmission editions v3.0 and v3.1 add the manuscript, STROBE checklists, Gate A proofs, Title Page, Cover Letter, Supplementary Appendix, numeric reconciliations, pre-submission check records, journal recommendation records and the R-10 desk-rejection record.
- `figures/` - 600 dpi PNG and TIFF figures, figure source CSVs, make_figures_noms.py, verify_figures_noms.py and verification result.
- `figures_joem_1200/` - 1200 dpi line-art TIFF and PNG versions, with matching figure source CSVs and figure_sources.json (the same three figures are used by the Annals manuscript and submission package).
- `data/` - derived Stage 2 panels and results JSON, cluster bootstrap check, number verification results, and `whc_cache/` with the 290 public WHC responses.
- `scripts/` - Stage 1 fetching/checking, Stage 2 panel building/analysis/verification, figure and appendix builders, Gate A proof builders, Gate B prompt/vendor runners, Annals v2, v2.1 and v2.2 manuscript builders and verifiers, numeric reconciliation scripts, STROBE checklist builders and verifiers, Gate A proof verifiers, the NCHS external benchmark extractor, the Gate C run and check scripts, the v2.2 submission package builder and verifier, the v2.1 and v2.2 stage 6 readiness checkers, the new-manual verifier, the v2.2 sole-author sync scripts, and repository sync and readback scripts. The R-10 AEOH v3.0 and v3.1 builders, numeric and STROBE verifiers, Gate A proof builders and verifiers, journal selection and submission-form scripts, Gate B prompt builder and R-10 repository sync and readback scripts are also included.
- `gates/` - Gate A proof records, Gate B records and raw replies, Gate C records, writing-gate records, numbers traceability, the quality gate report (PASS 100/100, 2027-01-02 09:51 for AEOH v3.1), target journal recommendations, innovation assessments, self-citation verification, scope and author-instruction verification records with official snapshots, and the JOEM package listing with build metadata.
- `docs/` - verification JSONs for the Annals v2, v2.1 and v2.2 manuscripts, reconciliation, STROBE and Gate A proof, Gate A proof metadata, Gate B response metadata, the submission package build metadata and verification results, the stage 6 readiness check results for v2.1 and v2.2, the v2.1 and v2.2 package upload manifest copies, the NCHS benchmark extraction result and archived Table 5 HTML and age-adjusted rate JSON, source notes, submission status records for 2026-12-30 (historical, AEP-D-26-02449), 2026-12-31 (withdrawal and sole-author resubmission prepared) and 2026-12-31 (v2.2 submission, AEP-D-26-02455), Gate B raw replies (`docs/gateB_Annals/`) and gate logs (`docs/gates_Annals/`). AEOH v3.0 and v3.1 result JSONs, Gate A proof metadata, run and verification results and the Gate B prompt pack (`docs/gateB_AEOH_v31/`) are included.

## Data source and caveats

The source data are publicly available from the NIOSH Worker Health Charts (https://wwwn.cdc.gov/NIOSH-WHC/chart/noms) and the NOMS topic page (https://www.cdc.gov/niosh/topics/NOMS/). The 2023 tables cover people aged 18-90 with usual industry or occupation information from 50 states and the District of Columbia; earlier years had narrower state coverage. The data are aggregate and contain no individual identifiers. Small-cell suppression and missing tables mean that estimates are available-case and describe visible, label-matched pairs. The 37 causes include three group-level categories and 34 leaf categories and are not independent units.

The external benchmark uses final 2023 national vital statistics: National Center for Health Statistics, Deaths: Final Data for 2023, National Vital Statistics Reports 75(8), Table 5 (DOI 10.15620/cdc/252471, accessed 30 December 2026 via NCBI Bookshelf NBK626273). The archived Table 5 HTML (SHA-256 17e7c38f5ef46bcc01e3a1e388e8e7648b7200d7143b7ff1fdd5024cedb5353d) is in `docs/`. NOMS covers ages 18-90 and does not publish its standard population, whereas NCHS covers all ages and uses the U.S. standard population, so ratios are scale comparisons rather than individual-level validation.

## Reproducing the checks

- `python scripts/verify_numbers_en_v2.py` (expects the stage 3 directory structure on the original machine; outputs 229 assertions, 0 failed).
- `python scripts/verify_figures_noms.py` (expects figures/ under the stage 3 directory; outputs 36 checks, 0 failed).
- `python scripts/compute_cluster_bootstrap_noms.py` (recomputes the cause-level resampling intervals and random-overlap expectations from `data/pairs_2023_panel.csv` and `data/cause_2023_panel.csv`).
- The full Stage 2 verification result (`verify_stage2_result.json`) contains 2,496 independent assertions, 0 failed.
- `python scripts/verify_joem_v1.py` (269 assertions, 0 failed; JOEM v1 numeric, blinding, citation and call-out checks).
- `python scripts/verify_strobe_joem_v1_1.py` (46 assertions, 0 failed).
- `python scripts/verify_cover_letter_joem_v1.py` (73 assertions, 0 failed).
- `python scripts/verify_submission_package_joem_v1.py` (140 assertions, 0 failed).
- `python scripts/verify_en_v2_annals.py` (123 assertions, 0 failed; Annals v2 numeric, structure and citation checks).
- `python scripts/check_numbers_en_v2_Annals.py` (138 assertions, 0 failed; v2 numeric reconciliation including the NCHS external benchmark recomputation).
- `python scripts/build_strobe_v2_annals.py` (95 assertions, 0 failed) and `python scripts/verify_strobe_v2_annals.py` (32 assertions, 0 failed; STROBE checklist v2, 30 of 31 applicable subitems reported).
- `python scripts/verify_en_v2_1_annals.py` (164 assertions, 0 failed; v2.1 revision and structure checks).
- `python scripts/check_numbers_en_v2_1_Annals.py` (163 assertions, 0 failed; v2.1 numeric reconciliation).
- `python scripts/build_strobe_v2_1_annals.py` (119 assertions, 0 failed) and `python scripts/verify_strobe_v2_1_annals.py` (62 assertions, 0 failed; STROBE checklist v2.1, 31 of 31 applicable subitems reported).
- `python scripts/verify_gate_a_proof_en_v2_1_Annals.py` (27 assertions, 0 failed; Gate A proof line numbers, tables, figures and anchors).
- `python scripts/verify_en_v2_2_annals_authorship.py` (24 assertions, 0 failed; v2.2 sole-author declarations and unchanged scientific content checks).
- `python scripts/verify_strobe_v2_2_annals.py` (72 assertions, 0 failed; STROBE checklist v2.2, 31 of 31 applicable subitems reported).
- `python scripts/verify_gate_a_proof_en_v2_2_Annals.py` (28 assertions, 0 failed; Gate A proof v2.2 line numbers, tables, figures and anchors).
- `python scripts/compute_external_benchmark_nchs.py` (recomputes the NCHS 2023 age-adjusted benchmark from the archived Table 5 HTML and the NOMS aggregate rates; writes external_benchmark_nchs_2023.json).
- `python scripts/verify_submission_package_annals_v2_1.py` (256 assertions, 0 failed; v2.1 package contents, DOCX text and table equality, figure dimensions and hashes).
- `python scripts/check_stage6_readiness_annals_v2_1.py` (102 assertions, 0 failed; v2.1 stage 6 readiness record against frozen inputs and the package manifest).
- `python scripts/verify_submission_package_annals_v2_2.py` (315 assertions, 0 failed; v2.2 package contents, DOCX text and table equality, figure dimensions and hashes).
- `python scripts/check_stage6_readiness_annals_v2_2.py` (122 assertions, 0 failed; v2.2 stage 6 readiness record against frozen inputs and the package manifest).

- `python scripts/build_r10_v30_verify.py` (108 assertions, 0 failed; AEOH v3.0 numeric reconciliation, STROBE checklist v3.0 and Gate A proof checks).
- `python scripts/build_r10_v31_verify.py` (108 assertions, 0 failed; AEOH v3.1 Table 2 and Table 3 swap checks, numeric reconciliation and STROBE checklist v3.1 31 of 31 applicable subitems reported).
- `python scripts/verify_gate_a_proof_en_v3.0_AEOH.py` and `python scripts/verify_gate_a_proof_en_v3.1_AEOH.py` (30 assertions each, 0 failed; Gate A proof line numbers, tables, figures and anchors).
- `python scripts/revise_en_v3.1_AEOH.py` (21 assertions, 0 failed; v3.1 swaps only Table 2 and Table 3 numbering and block order).
- `python scripts/build_supp_aeoh_v31.py` (341 assertions, 0 failed; Supplementary Appendix v3.1, Tables A1 to A9, 258 table rows, 0 numeric changes).
- `python scripts/build_titlepage_coverletter_AEOH_v3_1.py` (Title Page and Cover Letter v3.1 for Archives of Environmental & Occupational Health).

## Repository contents

Total files: 900 (including 290 cached WHC responses). The repository contains no individual-level data.

## License

MIT License; see LICENSE.
