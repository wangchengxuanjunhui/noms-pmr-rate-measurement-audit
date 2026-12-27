# -*- coding: utf-8 -*-
"""Build Gate B prompts for the JOEM v1 submission manuscript (B-22, NOMS 2023 measurement audit).

Vendors / roles:
  - deepseek (deepseek-v4-pro): adversarial re-reviewer (saw the JOH v1/v2 versions)
  - zhipu (glm-4-flash): verification reviewer (facts, arithmetic, reporting, JOEM format compliance)
  - kimi (Pro/moonshotai/Kimi-K2.6 via SiliconFlow): independent fresh adversarial reviewer
  - seed (ByteDance-Seed/Seed-OSS-36B-Instruct via SiliconFlow): condensed independent review
"""
import hashlib
from pathlib import Path

STAGE3 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-职业死亡测量审计")
MS = STAGE3 / "Manuscript_en_v1_JOEM.md"
APPX = STAGE3 / "Appendix_en_v1_1_JOEM.md"
STROBE = STAGE3 / "STROBE_checklist_en_v1_1_JOEM.md"
OUT = Path(__file__).resolve().parent
EMAIL = "16263597@cumt.edu.cn"

COMMON = """You are a peer reviewer conducting a Gate B independent review for the Journal of Occupational and \
Environmental Medicine (JOEM), the official journal of the American College of Occupational and Environmental \
Medicine, published by Lippincott Williams & Wilkins (Wolters Kluwer); Print ISSN 1076-2752, Online ISSN 1536-5948; \
indexed in MEDLINE/PubMed, Scopus, Science Citation Index Expanded (SCIE), Current Contents Clinical Medicine; the \
Ovid journal page (read 27 Dec 2026) lists Impact Factor 1.4 and ranking 341/443 in Public, Environmental & \
Occupational Health (JCR Q4; Chinese Academy of Sciences Medicine Zone 4, second-hand, pending verification); \
non-Top; acceptance rate not publicly reported; submission is free and the subscription route has no mandatory APC \
(the OA option, if selected, incurs charges); the official Information for Authors states an average time for \
initial decisions in under 3 weeks. JOEM Aims & Scope (official About the Journal page, read 27 Dec 2026) states: \
"In-depth, clinically oriented research articles and technical reports keep occupational and environmental medicine \
specialists up-to-date on new medical developments in the prevention, diagnosis, and rehabilitation of \
environmentally induced conditions and work-related injuries and illnesses. The Journal of Occupational and \
Environmental Medicine is an excellent source for new ideas, concepts, techniques, and procedures that can be \
readily applied in the industrial or commercial employment setting. Official Journal of the American College of \
Occupational and Environmental Medicine." JOEM Information for Authors (Effective Dec 2026) Original Article \
requirements: no word limit for the main text; structured abstract of no more than 135 words under Objective, \
Methods, Results, Conclusions; 5 to 7 keywords; 2 to 3 single-sentence bulleted Learning Outcomes placed before the \
Introduction; a Clinical Significance statement of 50 words or less in a separate file; a separate Title Page (the \
only file with author information: degrees/ORCID, affiliation, corresponding author work address and work email, \
funding, conflicts of interest, CRediT contributions, reference-verification statement, EQUATOR/STROBE statement, \
detailed AI-use statement, ethics disclosure, running head <=50 characters); a fully blinded main manuscript; \
references numbered consecutively in order of first citation (first six authors, DOI hyperlinks); tables and \
figures uploaded as separate files with in-text call-outs (maximum 7 each); STROBE checklist uploaded as a \
Supplemental Digital Content (SDC) PDF; SDC appendices separate. The manuscript is a cross-sectional measurement \
audit of the 2023 public NIOSH Worker Health Charts National Occupational Mortality Surveillance (NOMS) tables, \
comparing proportionate mortality ratios (PMRs) and age-adjusted mortality rates across 37 analysable causes, 802 \
occupation pairs and 619 industry pairs. It is descriptive and makes no causal claim. Author identity details are \
removed from the reviewer-visible files for review. Be concrete, terse and evidence-grounded. Do not invent \
literature, numbers, DOIs or reviewer opinions. Respond in English.
"""

CONVERSION_SUMMARY = """The manuscript was converted from a frozen earlier version (JOH v2, identical analysis and \
numbers) to the JOEM format after the earlier version had already addressed its Gate B v1 P1/P2 points: (1) \
removed "significantly high" language; definition A is an explicit fixed-threshold descriptive rule and definition \
B is reported as the stricter interval alternative with its direction (PMR-only 159 vs rate-only 63 occupation; \
106 vs 56 industry); (2) added a cause-cluster bootstrap for overall discordance (23.46-32.03 occupation; \
23.62-31.57 industry) and labelled Wilson intervals and the median-rho bootstrap as descriptive; (3) reframed the \
all-cause composition analysis as an internal consistency check with nominal/non-independent p values; (4) corrected \
the high-information statement: 33/66 (50.0%) exceeds the primary estimate and is concentrated in three causes \
(020: 8/22, 021: 14/22, 040: 11/22), not "similar" to 27.56%; (5) added an available-case statement; (6) added \
expected top-list overlap under random ordering (1.16/1.50 top-five; 4.65/6.01 top-ten) and noted the industry \
top-ten overlap was close to chance; (7) labelled definition F as a cross-universe benchmark; (8) explained that the \
All Industries population cell cannot be reconstructed from group rows; (9) specified tie handling and quartile \
method; (10) added a transferability paragraph for other surveillance systems; (11) removed reference 23 from the \
healthy-worker-effect sentence and clarified "Housewife" as a platform label. For JOEM the conversion made these \
changes: title condensed; structured abstract cut to 133 words (limit 135) under Objective/Methods/Results/\
Conclusions retaining primary discordance (27.56% occupation; 27.63% industry), median rank correlations \
(0.255/0.193), 33/66 high-information discordance and point-estimate sensitivity (40.02%/44.75%); 6 keywords \
(limit 5-7); 3 single-sentence bullet Learning Outcomes added before the Introduction; JOH Key points removed; main \
text 4,079 words (JOEM has no word limit); 26 references numbered in order of first appearance, five JOH \
self-citations removed and five JOEM self-citations added (references 11, 21, 22, 23, 24; all DOIs hyperlinked); \
Tables 1-3 moved out of the manuscript into separate Word files with in-text call-outs; 3 figures with legends \
after the references; Appendix (Tables A1-A8) as SDC 2 and the STROBE checklist (34 sub-items: Reported 33, N/A 1, \
applicable coverage 100%, overall 97.1%) as SDC 1; main text fully blinded; separate Title Page, Clinical \
Relevance file (43 words) and Cover Letter prepared. The analysis, data and all numbers are unchanged from JOH v2.
"""

ROLE_ADV_RE = """ROLE: ADVERSARIAL RE-REVIEWER. You reviewed the earlier JOH versions and raised P1/P2 concerns. Verify \
whether the JOEM conversion truly preserves the corrected content and addresses JOEM-specific risks: does the \
133-word abstract still convey the descriptive/available-case caveats and avoid overstatement; do the Learning \
Outcomes and Conclusions overclaim; are the new JOEM self-citations (references 11, 21, 22, 23, 24) substantive \
rather than citation padding; do all Table 1-3, Figure 1-3 and SDC call-outs still resolve after the tables were \
moved out of the main text; is the JOEM scope fit genuine (clinically oriented research/technical report on \
work-related injury and illness methods) or a stretch; are the five old JOH self-citations removal and new \
reference numbering internally consistent? Also revisit the core methodological concerns: cluster dependence and \
intervals, the high-information 33/66 result, the all-cause composition identity, definition A/B asymmetry, \
definition F cross-universe benchmark, examples/ranks, closure arithmetic, and scope fit. List every remaining \
blocking (P0), major (P1) and minor (P2) issue you can substantiate. If none remains, say so explicitly.
"""

ROLE_VER = """ROLE: VERIFICATION REVIEWER. Verify the JOEM v1 factual, arithmetic and reporting integrity: check that \
abstract, main text, Table call-outs, figure legends and Appendix Tables A1-A8 are mutually consistent; check \
counts, percentages, Wilson intervals, cause-cluster bootstrap values, Spearman correlations, sensitivity/robustness \
results and closure numbers against the stated denominators; check reference numbering (26 refs consecutive in \
first-appearance order), target-journal self-citations (JOEM self-citations should be at least 3; check how many \
JOEM papers are cited) and absence of JOH self-citations; check STROBE coverage stated in the manuscript against \
the provided checklist; check JOEM format compliance on the supplied files: abstract word count <=135, keywords \
5-7, Learning Outcomes 2-3 single-sentence bullets, blinded main text (no author names, affiliations, emails or \
acknowledgements); note that tables/figures/title page are separate submission files and are not in the reviewer \
text. Then answer the four questions. List any blocking (P0), major (P1) and minor (P2) issues you can substantiate.
"""

ROLE_IND = """ROLE: INDEPENDENT ADVERSARIAL REVIEWER (fresh assessment, no prior version). Judge the manuscript on \
its own merits and try to refute its main claims. Scrutinise: whether the case definition of "discordance" is \
principled or arbitrary (definitions A-F); whether the cause-cluster bootstrap and Wilson intervals support the \
stated precision given 37 non-independent causes; whether the rank-correlation and top-list overlap results are \
interpreted correctly; whether the all-cause composition identity is a trivial algebraic artefact presented as a \
finding; whether the 33/66 high-information subset is over-read; whether the closure arithmetic and label \
matching audit are correct; whether the paper fits JOEM's clinically oriented scope or is only a data-quality \
checklist; and whether the abstract, Learning Outcomes and Conclusions stay within the descriptive evidence. \
List every blocking (P0), major (P1) and minor (P2) issue you can substantiate. If you find no P0, say "P0: none" \
explicitly.
"""

FOUR_QUESTIONS = """Answer ALL FOUR questions explicitly, each under its own heading:
Q1. In one sentence, what is the paper's contribution?
Q2. How much better is the paper than the dumbest reasonable benchmark (reporting a single PMR ranking or a single \
age-adjusted rate ranking without comparing the two)? Does the main table give the comparison? Is the stated \
contribution substantive or only a data-quality checklist?
Q3. Does the strength of the conclusions exceed the evidence? Point to specific sentences if yes.
Q4. Would the Journal of Occupational and Environmental Medicine (JOEM) accept this kind of paper (scope fit, \
study type, data type, method, geography)? Give a judgement: clear fit / borderline / not fit, with reasons.

Then provide:
- A severity-classified list of issues: P0 (must fix before submission), P1 (major revision), P2 (minor). For each \
issue give a short title, the location, the problem, and a concrete suggested fix. If you find no P0, say "P0: none" \
explicitly.
- Your overall recommendation: Accept / Minor revision / Major revision / Reject.
- A final line exactly in this format: "P0_REMAINS: yes" or "P0_REMAINS: no".
"""

SEED_PROMPT = """You are an independent peer reviewer conducting a Gate B adversarial review for the Journal of \
Occupational and Environmental Medicine (JOEM; official journal of the American College of Occupational and \
Environmental Medicine, Lippincott Williams & Wilkins; SCIE, MEDLINE/PubMed, Scopus; Ovid page 2026-12-27 lists \
Impact Factor 1.4, ranking 341/443 Public, Environmental & Occupational Health; JCR Q4; subscription route no \
mandatory APC; average initial decision under 3 weeks). JOEM Aims & Scope: clinically oriented research articles \
and technical reports on prevention, diagnosis, and rehabilitation of work-related injuries and illnesses; new \
ideas, concepts, techniques, and procedures readily applied in employment settings. JOEM Original Article limits: \
abstract <=135 words (Objective/Methods/Results/Conclusions), 5-7 keywords, 2-3 bullet Learning Outcomes, \
Clinical Significance <=50 words separate file, separate Title Page, blinded main text, references numbered in \
order of first citation, tables/figures separate files (max 7 each), STROBE checklist as SDC. The manuscript is a \
v1 JOEM conversion of a cross-sectional measurement audit of the 2023 US National Occupational Mortality \
Surveillance (NOMS) tables; analysis and numbers are unchanged from the frozen JOH v2 version. Be concrete, terse, \
evidence-grounded; do not invent literature, numbers or opinions. Respond in English.

MANUSCRIPT SUMMARY (JOEM v1, converted from JOH v2):
Title: Divergence between proportionate mortality ratios and age-adjusted mortality rates in US occupational \
mortality surveillance, 2023: a cross-sectional measurement audit of the National Occupational Mortality \
Surveillance system.
Data: 290 cached NOMS Worker Health Charts responses (273 JSON, 17 HTML) accessed 27 Dec 2026; 42 cause categories; \
37 analysable (3 group-level + 34 leaf); up to 22 civilian occupation groups (802 pairs) and up to 18 matched \
civilian industry groups (619 pairs); available-case analysis of visible label-matched pairs. Excluded 022/023/037/\
042 (both tables empty) and 045 drug overdose (PMR empty, rate available: 2023 All Occupations rate 46.1, 95% CI \
45.5-46.7, 76,578 deaths).
Definition A: PMR lower 95% CI >100 and rate lower 95% CI > All point estimate; a fixed-threshold descriptive rule, \
not a formal rate-difference test. B strict CI (rate lower > All upper), C point estimates, D/E mixed, F \
cross-universe industry benchmark using All Occupations. Main results: occupation PMR high 224 (27.93%), rate high \
143 (17.83%), discordant 221 (27.56%; Wilson 95% CI 24.58-30.75; cause-cluster bootstrap 23.46-32.03); PMR-only \
151, rate-only 70, both 73, neither 508. Industry PMR high 165 (26.66%), rate high 138 (22.29%), discordant 171 \
(27.63%; 24.25-31.28; cluster bootstrap 23.62-31.57); PMR-only 99, rate-only 72, both 66, neither 382. Median \
Spearman rho 0.255 occupation (IQR 0.130-0.506; min -0.255; max 0.929) and 0.193 industry (IQR 0.043-0.394; min \
-0.605; max 0.708); descriptive bootstrap intervals 0.178-0.383 and 0.101-0.336. Top-five overlap means 1.78/2.14; \
top-ten 5.62/6.38; random-order expectations 1.16/1.50 and 4.65/6.01. B discordance 27.68%/26.17% (PMR-only 159 vs \
63 occupation; 106 vs 56 industry); C 40.02%/44.75%; D 38.03%/42.33%; E 42.27%/42.00%; F industry 27.79%. Leaf-only \
26.63%/26.58%. Rate CI width <50%: 51/203 (25.12%) and 64/231 (27.71%). Cause-specific deaths >=50: 33/66 (50.0%) \
occupation (020 8/22, 021 14/22, 040 11/22); industry 5/18 (27.78%); this subset exceeds the primary estimate and \
is concentrated in three causes. All-cause composition check: identity makes implied factor track all-cause ratio \
algebraically for crude rates and approximately after age adjustment; Spearman rho 0.811 occupation suicide (n=22; \
nominal p=5.0e-6), 0.775 industry suicide (n=18), 0.684 neoplasm, 0.596 other diseases; crude vs published \
age-adjusted PMR rho 0.559, median absolute difference 26.45 points. Closure: occupation PMR all-cause deaths \
2,368,072; industry 2,116,628; difference 251,444; occupation rate All Occupations population 166,316,260 equals 22 \
groups; industry All Industries population cell 257,699,707 vs 19-group sum 166,316,253 (gap 91,383,454, not used); \
industry PMR suicide 39,335 vs rate table 38,356 (979, equals Military suicide deaths); Military all-cause deaths \
30,238. 2020-2022 pooled year returns PMR only for 5 causes, no rate rows; 045 PMR empty all 4 years.
JOEM conversion specifics: abstract 133 words; 6 keywords; 3 bullet Learning Outcomes; main text 4,079 words; 26 \
references in first-appearance order; 5 JOEM self-citations (refs 11, 21, 22, 23, 24); no JOH self-citations; Tables \
1-3 separate files; 3 figures; SDC 1 STROBE (34 sub-items, Reported 33, N/A 1, 97.1%); SDC 2 Appendix Tables A1-A8.
Limitations: aggregate data; no individual adjustment; 37 causes not independent; available-case visible pairs; \
suppression; changing state coverage; no causal claims; transferability to other surveillance systems discussed.

Answer ALL FOUR questions under headings Q1-Q4:
Q1. One-sentence contribution.
Q2. How much better than the dumbest reasonable benchmark (single PMR ranking or single rate ranking), does the main \
table give the comparison, and is the contribution substantive or only a data-quality checklist?
Q3. Does conclusion strength exceed evidence? Name sentences if yes.
Q4. Would JOEM accept this kind of paper? clear fit / borderline / not fit.
Then list issues as P0 (must fix), P1 (major), P2 (minor); say "P0: none" if none. Give overall recommendation \
Accept / Minor revision / Major revision / Reject. End with a line exactly "P0_REMAINS: yes" or "P0_REMAINS: no".
"""


def main():
    ms = MS.read_text(encoding="utf-8").replace(EMAIL, "[email redacted for review]")
    app = APPX.read_text(encoding="utf-8").replace(EMAIL, "[email redacted for review]")
    strobe = STROBE.read_text(encoding="utf-8").replace(EMAIL, "[email redacted for review]")
    for key, role in [
        ("deepseek", CONVERSION_SUMMARY + "\n" + ROLE_ADV_RE),
        ("zhipu", ROLE_VER),
        ("kimi", CONVERSION_SUMMARY + "\n" + ROLE_IND),
    ]:
        prompt = (COMMON + "\n" + role + "\n" + FOUR_QUESTIONS + "\n\n=== MANUSCRIPT (JOEM v1) ===\n" + ms
                  + "\n\n=== APPENDIX (SDC 2, v1.1) ===\n" + app
                  + "\n\n=== STROBE CHECKLIST (SDC 1, v1.1) ===\n" + strobe + "\n")
        p = OUT / f"gateB_joem_v1_prompt_{key}.txt"
        p.write_text(prompt, encoding="utf-8")
        print(key, len(prompt), "chars", hashlib.sha256(prompt.encode("utf-8")).hexdigest()[:16])
    p = OUT / "gateB_joem_v1_prompt_seed.txt"
    p.write_text(SEED_PROMPT, encoding="utf-8")
    print("seed", len(SEED_PROMPT), "chars", hashlib.sha256(SEED_PROMPT.encode("utf-8")).hexdigest()[:16])


if __name__ == "__main__":
    main()
