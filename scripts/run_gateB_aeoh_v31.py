#!/usr/bin/env python
# -*- coding: utf-8 -*-
"""Build Gate B v3.1 prompt package for R-10 AEOH manuscript (local only, no model calls).

Re-creates the three-vendor Gate B prompt files and meta JSON in this directory.
Frozen inputs:
  - Manuscript_en_v3.1_AEOH.md  (205 lines, 32,607 bytes, SHA-256 af14fa93...)
  - STROBE_checklist_en_v3.1_AEOH.md (19,739 bytes, SHA-256 01df7336...)
"""

from __future__ import annotations

import hashlib
import json
from datetime import datetime
from pathlib import Path

HERE = Path(__file__).resolve().parent
STAGE3 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-职业死亡测量审计")
MS_PATH = STAGE3 / "Manuscript_en_v3.1_AEOH.md"
STROBE_PATH = STAGE3 / "STROBE_checklist_en_v3.1_AEOH.md"

EXPECT_MS_SHA_PREFIX = "af14fa93"
EXPECT_STROBE_SHA_PREFIX = "01df7336"


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def line_prefix(text: str) -> str:
    lines = text.splitlines()
    return "\n".join(f"L{i:03d} | {line}" for i, line in enumerate(lines, 1))


def main() -> None:
    ms_bytes = MS_PATH.read_bytes()
    strobe_bytes = STROBE_PATH.read_bytes()
    ms_sha = sha256_bytes(ms_bytes)
    strobe_sha = sha256_bytes(strobe_bytes)
    assert ms_sha.lower().startswith(EXPECT_MS_SHA_PREFIX), ms_sha
    assert strobe_sha.lower().startswith(EXPECT_STROBE_SHA_PREFIX), strobe_sha
    assert len(ms_bytes) == 32607, len(ms_bytes)
    assert len(strobe_bytes) == 19739, len(strobe_bytes)

    ms_text = ms_bytes.decode("utf-8")
    strobe_text = strobe_bytes.decode("utf-8")
    ms_lines = len(ms_text.splitlines())
    strobe_lines = len(strobe_text.splitlines())
    assert ms_lines == 205, ms_lines

    journal_context = f"""JOURNAL CONTEXT (Archives of Environmental & Occupational Health, AEOH, Taylor & Francis; target for this resubmission; official pages read 2027-01-02):
- Journal: Archives of Environmental & Occupational Health (AEOH), Taylor & Francis, ISSN 1933-8244. Indexing: SCIE (confirmed). JCR quartile pending verification; Chinese Academy of Sciences 2025 Medicine category 4 (secondary source, pending verification); not Top. 2025 IF 1.2; 5-year IF 1.8; CiteScore 4.4 Q2. Subscription route 0 APC (open access optional).
- Acceptance rate 9%; submission to first decision mean 75 days; post-review first decision mean 204 days; acceptance to online mean 15 days (T&F official page, 2027-01-02).
- Aims & Scope quotes from the official journal page (read 2027-01-02): "Founded in 1919 as the Journal of Industrial Hygiene and later known as the Archives of Environmental Health, AEOH has been at the forefront of research connecting environmental and occupational conditions to human health. AEOH addresses timely and impactful topics such as the health effects of occupational exposures, the environmental determinants of disease, and the psychosocial factors shaping modern workplaces. The journal publishes high-quality international research across disciplines central to environmental and occupational health, including epidemiology, toxicology and occupational exposures, with discussion that places findings in the broader context of public health, policy, and sustainability."
- Instructions for authors (T&F, read 2027-01-02), hard items:
  (1) Full-Length Manuscripts no more than 4,000 words including the abstract, references excluded.
  (2) Non-structured abstract no more than 200 words.
  (3) Title no more than 75 characters.
  (4) Format-free submission; the proof is A4, 2.54 cm margins, Times New Roman 12 pt, double spacing, numbered tables, continuous line numbers.
  (5) Single-anonymized review; author affiliation and corresponding e-mail are placed on a separate Title Page.
  (6) Declarations: conflict of interest, funding, ethics approval, data sharing statement, generative AI use disclosure.
  (7) Numbered references with DOIs.
  (8) Pipeline rule: at least 3 recent AEOH self-citations (verified); here 4 (reference numbers 7, 26, 27, 28).
"""

    study_summary = f"""STUDY SUMMARY:
- Design: cross-sectional measurement audit of the publicly available aggregate 2023 tables of the US National Occupational Mortality Surveillance (NOMS) system, comparing proportionate mortality ratios (PMRs) with age-adjusted mortality rates that NOMS publishes side by side.
- Data: 290 cached NOMS query responses; 42 cause categories (37 analyzable: 3 group-level and 34 leaf); 802 occupation cause-group pairs and 619 industry cause-group pairs.
- Metrics: primary definition A (PMR lower 95% CI > 100 and rate lower 95% CI > All Occupations or All Industries point estimate) plus alternative definitions B-F; Wilson 95% CIs; rank agreement; NCHS 2023 national age-adjusted rates as external benchmark; Supplementary Tables A1-A9.
- This AEOH version (v3.1): evolved from v2.2 (Annals of Epidemiology submission, desk-rejected) through v3.0 content upgrade: title 73 characters (<=75), non-structured abstract 179 words (<=200), non-reference main text 3,794 words by whitespace tokenization and 3,990 words by rough count (<=4,000), 7 keywords, 3 tables, 3 figure legends, 31 numbered references in first-citation order including 4 AEOH self-citations (refs 7, 26, 27, 28), Supplementary Tables A1-A9, and an added AEOH policy and surveillance-reporting implications paragraph. Numerical evidence from v2.2 was retained unchanged.
- v3.0 -> v3.1 change (only change): swapped the numbers and block order of Table 2 (Illustrative cause-group pairs with discordant or high-agreement classifications) and Table 3 (Discordance under alternative classification definitions) to make in-text first-citation order Table 1, Table 2, Table 3. Both table blocks are 13 lines; line numbers, byte count and all numbers are unchanged (revise_en_v3.1_AEOH.py 21 assertions passed; check_table_citations.py PASS, first-citation order [1, 2, 3], 0 ambiguous table numbers).
- Gate evidence (all local, 2027-01-02; manuscript frozen during checks):
  - Manuscript: Manuscript_en_v3.1_AEOH.md, {ms_lines} lines, {len(ms_bytes)} bytes, SHA-256 {ms_sha}.
  - STROBE checklist: STROBE_checklist_en_v3.1_AEOH.md, {strobe_lines} lines, {len(strobe_bytes)} bytes, SHA-256 {strobe_sha}; 34 sub-items: Reported 31, N/A 3, Partial 0; Reported coverage 31/31 = 100.0%; 33 line anchors verified (minimum similarity 0.406).
  - Numeric reconciliation: 108 assertions, 0 failures (build_r10_v31_verify.py).
  - Gate A proof: GateA_proof_Manuscript_en_v3.1_AEOH.docx (2,876,992 bytes, SHA-256 9b7522df...) and .pdf (578,260 bytes, SHA-256 c6e10f12..., 21 pages); verify_gate_a_proof_en_v3.1_AEOH.py 30 assertions passed; page-by-page inspection PASS (v3.0 21 pages full, v3.1 pages 16-17 table pages re-inspected PASS).
  - Gate C: gate_text.py on 9 documents FAIL 0 / WARN 0; writing-gate manuscript PASS (AI rate 37.1 low, AI-tone 0, defensive hits 1 non-blocking), STROBE PASS (58.9 low), numeric record PASS (56.5 low); writing_check passed for 8 documents.
  - Author checks: check_correspondence_email.py PASS; check_sole_author_scie.py PASS; sole author and corresponding author Chengxuan Wang, corresponding e-mail 16263597@cumt.edu.cn; title page and cover letter to be built after Gate B.
  - Innovation self-assessment: 36/40 (>=36/40 required for resubmission).
  - Submission locks: AEOH has 0 in-progress locks; no A-lane reservation; no submission has been made.
  - Public repository (https://github.com/wangchengxuanjunhui/noms-pmr-rate-measurement-audit) has NOT yet been synced to v3.0/v3.1 AEOH materials; the sync and anonymous read-back are planned after Gate B. This is known and must be reported if it is a P0 under the target journal policy, but do not treat it as a manuscript-text defect.
"""

    instructions_common = """INSTRUCTIONS (Gate B v3.1 first-round independent adversarial review for the AEOH resubmission):
1. First verify the v3.0 -> v3.1 table-number swap: check every in-text citation of Table 2 and Table 3, the table blocks, captions and notes, and confirm first-citation order Table 1, Table 2, Table 3 with no stale numbering and no numeric content change. Say Fixed = yes/no/partial with line evidence.
2. Then answer the FOUR gate questions explicitly, each in 2-4 sentences:
   Q1. Contribution in one sentence: is it supported by the evidence actually shown?
   Q2. How much stronger is it than the simplest reasonable benchmark, and does the main analysis contain the appropriate comparison?
   Q3. Do the conclusions exceed what the evidence supports (PMR and age-adjusted rate are not interchangeable; small counts, wide intervals; single-year cross-section; NOMS CPS denominator; no causal claim)?
   Q4. Would AEOH send it for review and accept its scope (occupational exposures, epidemiology, public health and policy context), and does it meet the hard requirements (<=4,000 words, abstract <=200 words, title <=75 characters, single-anonymized, 31 references, 4 AEOH self-citations, declarations, AI disclosure)?
3. Verify internal consistency yourself: abstract numbers vs text vs Tables 1-3; word counts and character limits; keyword count; reference numbering and citation completeness; spot-check arithmetic (percentages, Wilson intervals, counts). Do not assume the authors' assertions are correct.
4. List problems explicitly as P0 (fatal: must fix before submission, e.g. wrong number, fatal overclaim, scope/format disqualifier, stale table numbering), P1 (major, should fix), P2 (minor or optional), each citing the manuscript line L### and quoting the relevant text. If none, say none.
5. Do NOT invent literature or numbers. If something cannot be verified from the supplied text, say it is unverifiable rather than inventing a defect or a source.
6. End your answer with the following SIX-FIELD output block using these exact field names:
   Verdict: Accept / Minor revision / Major revision / Reject (before submission)
   P0 remaining: yes/no (count n)
   P1 count: n
   P2 count: n
   Table 2/3 swap verification: PASS / FAIL
   Top 3 fixes: three concrete fixes, or state that no further mandatory fix is needed
"""

    structure = """Keep the whole answer under 2000 words. Required structure:
## Table 2/3 swap verification
## Answers to four gate questions
## Arithmetic and internal consistency check
## AEOH format and scope check
## Problems (P0 / P1 / P2)
## Verdict (six-field block)
"""

    ms_block = f"\n--- MANUSCRIPT (English submission manuscript v3.1, AEOH; {ms_lines} lines, line-prefixed L###) ---\n\n" + line_prefix(ms_text) + "\n"
    strobe_block = f"\n--- STROBE CHECKLIST (v3.1, line-prefixed L###) ---\n\n" + line_prefix(strobe_text) + "\n"

    vendors = {
        "deepseek": {
            "provider": "deepseek",
            "model": "deepseek-v4-pro",
            "role": "MAIN ADVERSARIAL REVIEWER from DeepSeek (deepseek-v4-pro). You are a strict methods and editorial reviewer; you have not seen any earlier review. Judge only from the supplied text and evidence.",
            "include_strobe": True,
        },
        "zhipu": {
            "provider": "zhipu",
            "model": "glm-4-flash",
            "role": "INDEPENDENT VERIFICATION REVIEWER from Zhipu AI (glm-4-flash). Independently verify numbers, format compliance and internal consistency; you have not seen any earlier review.",
            "include_strobe": True,
        },
        "qwen_local": {
            "provider": "alibaba_local_ollama",
            "model": "qwen2.5:3b",
            "role": "INDEPENDENT THIRD-VENDOR REVIEWER from Alibaba (local Ollama qwen2.5:3b). Give an independent adversarial review from the manuscript alone; you have not seen any earlier review.",
            "include_strobe": False,
        },
    }

    meta = {
        "purpose": "Gate B v3.1 first-round independent adversarial review (R-10 AEOH resubmission)",
        "built_at": datetime.now().strftime("%Y-%m-%dT%H:%M:%S"),
        "status": "prompts_built_not_launched",
        "frozen_inputs": {
            "manuscript": {
                "file": str(MS_PATH),
                "lines": ms_lines,
                "bytes": len(ms_bytes),
                "sha256": ms_sha,
            },
            "strobe": {
                "file": str(STROBE_PATH),
                "lines": strobe_lines,
                "bytes": len(strobe_bytes),
                "sha256": strobe_sha,
            },
        },
        "vendors": {},
    }

    for key, spec in vendors.items():
        parts = [f"ROLE ASSIGNMENT: {spec['role']}", "", journal_context, study_summary, instructions_common, structure]
        if spec["include_strobe"]:
            parts += [ms_block, strobe_block]
        else:
            parts += [ms_block]
        prompt = "\n".join(parts)
        prompt_bytes = prompt.encode("utf-8")
        out_path = HERE / f"gateB_aeoh_v31_prompt_{key}.txt"
        out_path.write_bytes(prompt_bytes)
        meta["vendors"][key] = {
            "provider": spec["provider"],
            "model": spec["model"],
            "include_strobe": spec["include_strobe"],
            "prompt_file": out_path.name,
            "prompt_chars": len(prompt),
            "prompt_bytes": len(prompt_bytes),
            "prompt_sha256": sha256_bytes(prompt_bytes),
        }

    meta_path = HERE / "gateB_aeoh_v31_meta.json"
    meta_path.write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")

    print("manuscript_sha256:", ms_sha)
    print("strobe_sha256:", strobe_sha)
    for key, info in meta["vendors"].items():
        print(f"{key}: chars={info['prompt_chars']} bytes={info['prompt_bytes']} sha256={info['prompt_sha256']}")
    print("meta:", meta_path.name, meta_path.stat().st_size, "bytes")
    print("OK build gateB prompts (no model calls)")


if __name__ == "__main__":
    main()
