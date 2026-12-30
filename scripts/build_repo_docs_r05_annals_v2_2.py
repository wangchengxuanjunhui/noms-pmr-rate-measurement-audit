# -*- coding: utf-8 -*-
"""Build the README for the R-05 Annals of Epidemiology v2.2 (sole-author)
public repository sync (2026-12-31) and assert its content against the copy list."""
import json
import os
import sys

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import r05_repo_filelist_v2_2 as FL

R05 = FL.R05
REPO = os.path.join(R05, "repo")
os.makedirs(REPO, exist_ok=True)
OUT = os.path.join(REPO, "README_R05_Annals_v2_2_2026-12-31.md")
BASE_MANIFEST = os.path.join(REPO, "repo_manifest_remote_35ca4eee.json")
BASE = json.load(open(BASE_MANIFEST, encoding="utf-8"))["files"]
copy_list = FL.build_copy_list()
paths = [rel for _, rel in copy_list]
assert len(paths) == len(set(paths)), "duplicate repo paths in copy list"
new_paths = [rel for rel in paths if rel not in BASE]
updated_paths = [rel for rel in paths if rel in BASE]
total_files = len(BASE) + len(new_paths)

README = """# Divergence between proportionate mortality ratios and age-adjusted rates in US occupational mortality surveillance, 2023: a cross-sectional measurement audit of the National Occupational Mortality Surveillance system

This repository contains the analysis code, cached public data, derived panels, figures, manuscript files and pre-submission audit records for a cross-sectional measurement audit of the 2023 public tables of the US National Occupational Mortality Surveillance (NOMS) system, published by the National Institute for Occupational Safety and Health (NIOSH) through the Worker Health Charts (WHC).

## Current status (2026-12-31)

- Target journal: Annals of Epidemiology (Elsevier), Original article.
- Current manuscript: `manuscript/Manuscript_en_v2.2_Annals.md` (sole-author and corresponding-author edition; main text 2,997 words; structured abstract 194 words without labels and 198 with labels; 7 keywords; 3 tables and 3 figures; 27 Vancouver bracketed references including five Annals of Epidemiology self-citations; Supplementary Tables A1 to A9). It differs from the frozen v2.1 manuscript only in lines 111, 113, 115 and 117 (Competing interests, CRediT, generative AI declaration, Acknowledgements), which now use sole-author wording.
- The earlier Journal of Occupational and Environmental Medicine submission v1 (`manuscript/Manuscript_en_v1_JOEM.md`, JOEM-26-12945, submitted 2026-12-27) was desk-rejected on 2026-12-29 and remains in `manuscript/` for provenance, together with the earlier Journal of Occupational Health v2 files.
- Submission status: the Annals of Epidemiology submission AEP-D-26-02449 (v2.1, submitted 2026-12-30 21:43, submission id `de774c38-e8f8-4787-ab2d-fba7c9277d7b`) was withdrawn on 2026-12-31 to correct the author list (editorial office reply 2026-12-31 04:05 "This has been withdrawn.", submission lock released 2026-12-31T00:17:01). The historical 2026-12-30 status is in `docs/submission_status_Annals_2026-12-30.md` and the withdrawal and sole-author resubmission status is in `docs/submission_status_Annals_2026-12-31.md`. The v2.2 sole-author edition is prepared for resubmission. No v2.2 submission had been made at this snapshot and there is no active lock.
- v2.2 audit chain: numeric reconciliation from v2.1 (163 assertions, 0 failures) applies because the scientific content and all numbers are unchanged; the v2.2 authorship builder (32 assertions) and verifier (24 assertions) confirm that only the four declaration lines changed; STROBE checklist v2.2 reports 31 of 31 applicable subitems (100.0%, 3 not applicable; 128 build assertions and 72 verifier assertions); Gate A proof v2.2 was inspected page by page (22 pages, lines 2 to 450, 28 verifier assertions); Gate B adversarial review was run on v2 by four vendors (DeepSeek deepseek-v4-pro, Zhipu GLM-5.3, Alibaba Qwen3.6-35B-A3B, ByteDance Seed-OSS-36B-Instruct) and re-review was run on v2.1 by two vendors (DeepSeek deepseek-v4-pro and inclusionAI Ling-flash-2.0; a third Kimi-K2.6 request timed out and is recorded, not counted), every answer reporting no P0 remaining; Gate C and text gates for the v2.2 package returned FAIL 0 / WARN 0 on 16 files; writing-gate passed on 13 files plus two STROBE files with PASS_WITH_WARN (non-blocking); writing_check passed on 6 files; paper_quality_gate scored 100/100; the new-manual files 论证链自检.md and AI使用记录.md are included.
- Submission package: `投稿包_Annals_v2.2` contains 13 upload-ready files plus `UPLOAD_MANIFEST.json` (combined 14,782,911 bytes): single Word manuscript, title page, cover letter, four highlights, three editable tables, three 1200 dpi TIFF figures, Supplementary Appendix (Tables A1 to A8), Supplementary Table A9 and the STROBE checklist DOCX. Package verification passed 315 assertions with 0 failures. The v2.2 stage 6 submission-readiness record is included under `manuscript/` and its verifier passed 122 assertions with 0 failures.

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

- `manuscript/` - Annals of Epidemiology submission version v2.2 (sole-author, `Manuscript_en_v2.2_Annals.md`), v2.1 (`Manuscript_en_v2.1_Annals.md`) and v2 (`Manuscript_en_v2_Annals.md`), STROBE checklists v2, v2.1 and v2.2, Supplementary Table A9, the 297-line Supplementary Appendix with Tables A1 to A8 (`Appendix_en_v2_JOH.md`) and its Annals destination editions (`Supplementary_Appendix_Annals_v2.1_2026-12-30.md` and `Supplementary_Appendix_Annals_v2.2_2026-12-31.md`), the v2.2 title page, cover letter and highlights plus the earlier v2.1 versions, the package assembly records and the stage 6 submission-readiness records for v2.1 and v2.2, v2 and v2.1 numeric reconciliation reports, the v2.1 revision record, Gate A page records for v2, v2.1 and v2.2 with the v2.1 and v2.2 proof DOCX/PDF, Gate B review records for v2 and v2.1, the Gate C v2.1 record, the argument-chain self-check (论证链自检.md) and AI-use record (AI使用记录.md), the Annals of Epidemiology journal recommendation, the innovation assessment (36/40), the R-05 desk-rejection handling record, the v2.1 submission send record with a withdrawal note, and the earlier JOEM v1 submission files and JOH v2 Markdown files for provenance.
- `figures/` - 600 dpi PNG and TIFF figures, figure source CSVs, make_figures_noms.py, verify_figures_noms.py and verification result.
- `figures_joem_1200/` - 1200 dpi line-art TIFF and PNG versions, with matching figure source CSVs and figure_sources.json (the same three figures are used by the Annals manuscript and submission package).
- `data/` - derived Stage 2 panels and results JSON, cluster bootstrap check, number verification results, and `whc_cache/` with the 290 public WHC responses.
- `scripts/` - Stage 1 fetching/checking, Stage 2 panel building/analysis/verification, figure and appendix builders, Gate A proof builders, Gate B prompt/vendor runners, Annals v2, v2.1 and v2.2 manuscript builders and verifiers, numeric reconciliation scripts, STROBE checklist builders and verifiers, Gate A proof verifiers, the NCHS external benchmark extractor, the Gate C run and check scripts, the v2.2 submission package builder and verifier, the v2.1 and v2.2 stage 6 readiness checkers, the new-manual verifier, the v2.2 sole-author sync scripts, and repository sync and readback scripts.
- `gates/` - Gate A proof records, Gate B records and raw replies, Gate C records, writing-gate records, numbers traceability, the quality gate report (PASS 100/100, 2026-12-31 06:47), target journal recommendations, innovation assessments, self-citation verification, scope and author-instruction verification records with official snapshots, and the JOEM package listing with build metadata.
- `docs/` - verification JSONs for the Annals v2, v2.1 and v2.2 manuscripts, reconciliation, STROBE and Gate A proof, Gate A proof metadata, Gate B response metadata, the submission package build metadata and verification results, the stage 6 readiness check results for v2.1 and v2.2, the v2.1 and v2.2 package upload manifest copies, the NCHS benchmark extraction result and archived Table 5 HTML and age-adjusted rate JSON, source notes, submission status records for 2026-12-30 (historical) and 2026-12-31 (withdrawal and sole-author resubmission), Gate B raw replies (`docs/gateB_Annals/`) and gate logs (`docs/gates_Annals/`).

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

## Repository contents

Total files: TOTAL_FILES_PLACEHOLDER (including 290 cached WHC responses). The repository contains no individual-level data.

## License

MIT License; see LICENSE.
""".replace("TOTAL_FILES_PLACEHOLDER", str(total_files))

with open(OUT, "w", encoding="utf-8", newline="\n") as f:
    f.write(README)

checks = {
    "mentions_annals": "Annals of Epidemiology" in README,
    "mentions_status": "Current status (2026-12-31)" in README,
    "mentions_v2_2_manuscript": "manuscript/Manuscript_en_v2.2_Annals.md" in README,
    "mentions_withdrawal": "This has been withdrawn." in README and "AEP-D-26-02449" in README,
    "mentions_sole_author": "sole-author and corresponding-author edition" in README,
    "mentions_argument_chain": "论证链自检.md" in README,
    "mentions_ai_record": "AI使用记录.md" in README,
    "mentions_strobe_100": "31 of 31 applicable subitems (100.0%" in README,
    "mentions_gate_b": "Gate B adversarial review" in README,
    "mentions_gate_c": "FAIL 0 / WARN 0 on 16 files" in README,
    "mentions_quality_gate": "paper_quality_gate scored 100/100" in README,
    "mentions_nchs_ratio": "4,628.8" in README and "2.52 to 7.57" in README,
    "mentions_appendix": "Appendix_en_v2_JOH.md" in README,
    "mentions_appendix_annals_v2_2": "Supplementary_Appendix_Annals_v2.2_2026-12-31.md" in README,
    "mentions_submission_package": "Submission package: `投稿包_Annals_v2.2`" in README,
    "mentions_package_verify": "315 assertions with 0 failures" in README,
    "mentions_stage6_record": "stage 6 submission-readiness record" in README,
    "mentions_stage6_verify": "122 assertions with 0 failures" in README,
    "mentions_status_20261231": "docs/submission_status_Annals_2026-12-31.md" in README,
    "mentions_total": ("Total files: %d (" % total_files) in README,
    "no_phone": "".join(["1590", "5213607"]) not in README,
    "no_old_joem_status": "JOEM submission version: Manuscript_en_v1_JOEM.md and" not in README,
}
assert all(checks.values()), {k: v for k, v in checks.items() if not v}

res = {
    "readme_path": OUT,
    "readme_bytes": os.path.getsize(OUT),
    "base_manifest_files": len(BASE),
    "total_files_after_sync": total_files,
    "new_paths": len(new_paths),
    "updated_paths": updated_paths,
    "updated_count": len(updated_paths),
    "new_list_full": sorted(new_paths),
    "copy_list_total": len(copy_list),
    "checks": checks,
}
with open(os.path.join(R05, "build_repo_docs_r05_annals_v2_2_result.json"),
          "w", encoding="utf-8") as f:
    json.dump(res, f, ensure_ascii=False, indent=1)
print(json.dumps(res, ensure_ascii=False, indent=1))
