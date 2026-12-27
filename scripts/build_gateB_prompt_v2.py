# -*- coding: utf-8 -*-
"""Build Gate B v2 re-review prompts: DeepSeek (adversarial re-review), Zhipu (verification),
and ByteDance Seed via SiliconFlow (new vendor, condensed independent adversarial review)."""
import hashlib
from pathlib import Path

STAGE3 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-职业死亡测量审计")
MS = STAGE3 / "Manuscript_en_v2_JOH.md"
APPX = STAGE3 / "Appendix_en_v2_JOH.md"
OUT = Path(__file__).resolve().parent
EMAIL = "16263597@cumt.edu.cn"

COMMON = """You are a peer reviewer conducting a Gate B independent review for the Journal of Occupational Health (JOH) \
(Oxford University Press on behalf of the Japan Society for Occupational Health; eISSN 1348-9585; SCIE, PubMed/MEDLINE, \
Scopus; JCR Q2 Public, Environmental & Occupational Health 149/443, 2025 JCR, second-hand; 2026 Xinrui Medicine Zone 3 \
and PEOH Zone 3, second-hand; non-Top; IF 2.8 (2025); acceptance rate not publicly reported; OUP page reports 2025 \
median first decision 8 days and final decision 8.5 days; APC USD 1,250 for non-members, above 5,000 CNY and requiring \
author confirmation). JOH Aims & Scope states: "The Journal of Occupational Health is the official English language open \
access journal of the Japan Society for Occupational Health with the aim of publishing original contributions relevant \
to occupational health. The scope of the journal is broad, covering toxicology, ergonomics, psychosocial factors and \
other relevant health issues of workers, with special emphasis on the current developments in occupational health. The \
Journal of Occupational Health also accepts various methodologies that are relevant to investigation of occupational \
health risk factors and exposures, such as large-scale epidemiological studies, ... and also welcomes submissions \
concerning occupational health practices and related issues." JOH Original Article limits: main text maximum 4,000 \
words; structured abstract maximum 250 words (Objectives, Methods, Results, Conclusions); 3-6 keywords; Key points 3-5 \
sentences maximum 250 words; maximum 40 references; maximum 6 figures/tables. STROBE checklist required for \
observational studies. The manuscript is a cross-sectional measurement audit of the 2023 public NIOSH Worker Health \
Charts National Occupational Mortality Surveillance (NOMS) tables, comparing proportionate mortality ratios (PMRs) and \
age-adjusted mortality rates across 37 analysable causes, 802 occupation pairs and 619 industry pairs. It is descriptive \
and makes no causal claim. Author identity details are partly redacted for review. Be concrete, terse and \
evidence-grounded. Do not invent literature, numbers, DOIs or reviewer opinions. Respond in English.
"""

FIX_SUMMARY = """The previous version (v1) received no P0 finding but several P1/P2 points from four independent vendors. \
The v2 revisions are: (1) removed "significantly high" language; definition A is now explicitly a fixed-threshold \
descriptive rule, definition B is reported as the stricter interval alternative, and the direction under B is given \
(PMR-only 159 vs rate-only 63 occupation; 106 vs 56 industry); (2) added a cause-cluster bootstrap for overall \
discordance (23.46-32.03 occupation; 23.62-31.57 industry) and labelled Wilson intervals and the median-rho bootstrap as \
descriptive, not cluster-adjusted or population sampling intervals; (3) reframed the all-cause composition analysis as \
an internal consistency check: the identity makes the implied factor track the all-cause ratio algebraically for crude \
rates and approximately after age adjustment; p values are labelled nominal/non-independent and Figure 3/Appendix A5 \
were retitled; (4) corrected the high-information statement: 33/66 (50.0%) exceeds the primary estimate and is \
concentrated in three causes, not "similar" to 27.56%; Conclusions no longer claim similar patterns across \
high-information subsets; (5) added an available-case statement; (6) added expected top-list overlap under random \
ordering (1.16/1.50 top-five; 4.65/6.01 top-ten) and noted the observed industry top-ten overlap was close to chance; \
(7) labelled definition F as a cross-universe benchmark, not a like-for-like industry reference; (8) explained that the \
All Industries population cell cannot be reconstructed from group rows; (9) specified tie handling and quartile \
method; (10) added a transferability paragraph for Japanese/European surveillance systems; (11) removed reference 23 \
from the healthy-worker-effect sentence; clarified "Housewife" as a platform label; specified AI use. Word count is \
3,963; abstract 242; Key points 133; 27 references; 3 tables and 3 figures.
"""

ROLE_ADV_RE = """ROLE: ADVERSARIAL RE-REVIEWER. You reviewed v1 and raised P1/P2 concerns. Verify whether the v2 revisions \
truly address them and do not introduce new errors. Concentrate on cluster dependence and intervals, the high-\
information 33/66 result, the all-cause composition identity, definition A/B asymmetry and direction, the cross-\
universe definition F, examples/ranks, closure arithmetic, scope fit and any remaining overstatement. List every \
remaining blocking (P0), major (P1) and minor (P2) issue you can substantiate. If none remains, say so explicitly.
"""

ROLE_VER = """ROLE: VERIFICATION REVIEWER. Verify v2 factual, arithmetic and reporting integrity: check that abstract, \
main text, Tables 1-3, figure legends and Appendix Tables A1-A8 are mutually consistent; check counts, percentages, \
Wilson intervals, cause-cluster bootstrap values, Spearman correlations, sensitivity/robustness results and closure \
numbers against the stated denominators; check reference numbering and target-journal self-citations; check STROBE \
coverage and JOH format compliance (word counts, abstract <=250, keywords 3-6, Key points <=250, references <=40, \
display items <=6). Then answer the four questions. List any blocking (P0), major (P1) and minor (P2) issues you can \
substantiate.
"""

FOUR_QUESTIONS = """Answer ALL FOUR questions explicitly, each under its own heading:
Q1. In one sentence, what is the paper's contribution?
Q2. How much better is the paper than the dumbest reasonable benchmark (reporting a single PMR ranking or a single \
age-adjusted rate ranking without comparing the two)? Does the main table give the comparison? Is the stated \
contribution substantive or only a data-quality checklist?
Q3. Does the strength of the conclusions exceed the evidence? Point to specific sentences if yes.
Q4. Would the Journal of Occupational Health accept this kind of paper (scope fit, study type, data type, method, \
geography)? Give a judgement: clear fit / borderline / not fit, with reasons.

Then provide:
- A severity-classified list of issues: P0 (must fix before submission), P1 (major revision), P2 (minor). For each \
issue give a short title, the location, the problem, and a concrete suggested fix. If you find no P0, say "P0: none" \
explicitly.
- Your overall recommendation: Accept / Minor revision / Major revision / Reject.
- A final line exactly in this format: "P0_REMAINS: yes" or "P0_REMAINS: no".
"""

SEED_PROMPT = """You are an independent peer reviewer (new vendor) conducting a Gate B adversarial review for the \
Journal of Occupational Health (Oxford University Press / Japan Society for Occupational Health; SCIE, PubMed; \
JCR Q2; IF 2.8 (2025); Original Article limits: main text 4,000 words, structured abstract 250, keywords 3-6, Key \
points 250, references 40, figures/tables 6; APC USD 1,250). JOH scope includes occupational health, large-scale \
epidemiological studies, research methodologies and occupational health practices. The manuscript is a v2 \
cross-sectional measurement audit of the 2023 US National Occupational Mortality Surveillance (NOMS) tables. \
Be concrete, terse, evidence-grounded; do not invent literature, numbers or opinions. Respond in English.

MANUSCRIPT SUMMARY (v2):
Title: Divergence between proportionate mortality ratios and age-adjusted mortality rates in US occupational \
mortality surveillance, 2023: a cross-sectional measurement audit of the National Occupational Mortality \
Surveillance system.
Data: 290 cached NOMS Worker Health Charts responses (273 JSON, 17 HTML) accessed 27 Dec 2026; 42 cause categories; \
37 analysable (3 group-level + 34 leaf); up to 22 civilian occupation groups (802 pairs) and up to 18 matched \
civilian industry groups (619 pairs); available-case analysis of visible label-matched pairs. Excluded 022/023/037/042 \
(both tables empty) and 045 drug overdose (PMR empty, rate available: 2023 All Occupations rate 46.1, 95% CI \
45.5-46.7, 76,578 deaths).
Definition A: PMR lower 95% CI >100 and rate lower 95% CI > All point estimate; explicitly a fixed-threshold \
descriptive rule, not a formal rate-difference test. B strict CI (rate lower > All upper), C point estimates, D/E \
mixed, F cross-universe industry benchmark using All Occupations. Main results: occupation PMR high 224 (27.93%), \
rate high 143 (17.83%), discordant 221 (27.56%; Wilson 95% CI 24.58-30.75; cause-cluster bootstrap 23.46-32.03); \
PMR-only 151, rate-only 70, both 73, neither 508. Industry PMR high 165 (26.66%), rate high 138 (22.29%), discordant \
171 (27.63%; 24.25-31.28; cluster bootstrap 23.62-31.57); PMR-only 99, rate-only 72, both 66, neither 382. Median \
Spearman rho 0.255 occupation (IQR 0.130-0.506; min -0.255; max 0.929) and 0.193 industry (IQR 0.043-0.394; min \
-0.605; max 0.708); descriptive bootstrap intervals 0.178-0.383 and 0.101-0.336. Top-five overlap means 1.78/2.14; \
top-ten 5.62/6.38; random-order expectations 1.16/1.50 and 4.65/6.01. B discordance 27.68%/26.17% (PMR-only 159 vs 63 \
occupation; 106 vs 56 industry); C 40.02%/44.75%; D 38.03%/42.33%; E 42.27%/42.00%; F industry 27.79%. Leaf-only \
26.63%/26.58%. Rate CI width <50%: 51/203 (25.12%) and 64/231 (27.71%). Cause-specific deaths >=50: 33/66 (50.0%) \
occupation (020 8/22, 021 14/22, 040 11/22); industry 5/18 (27.78%); this subset exceeds the primary estimate and is \
concentrated in three causes. All-cause composition check: identity makes implied factor track all-cause ratio \
algebraically for crude rates and approximately after age adjustment; Spearman rho 0.811 occupation suicide (n=22; \
nominal p=5.0e-6), 0.775 industry suicide (n=18), 0.684 neoplasm, 0.596 other diseases; crude vs published \
age-adjusted PMR rho 0.559, median absolute difference 26.45 points. Closure: occupation PMR all-cause deaths \
2,368,072; industry 2,116,628; difference 251,444; occupation rate All Occupations population 166,316,260 equals 22 \
groups; industry All Industries population cell 257,699,707 vs 19-group sum 166,316,253 (gap 91,383,454, not used); \
industry PMR suicide 39,335 vs rate table 38,356 (979, equals Military suicide deaths); Military all-cause deaths \
30,238. 2020-2022 pooled year returns PMR only for 5 causes, no rate rows; 045 PMR empty all 4 years.
Limitations: aggregate data; no individual adjustment; 37 causes not independent; available-case visible pairs; \
suppression; changing state coverage; no causal claims; transferability to other surveillance systems discussed.

Answer ALL FOUR questions under headings Q1-Q4:
Q1. One-sentence contribution.
Q2. How much better than the dumbest reasonable benchmark (single PMR ranking or single rate ranking), does the main \
table give the comparison, and is the contribution substantive or only a data-quality checklist?
Q3. Does conclusion strength exceed evidence? Name sentences if yes.
Q4. Would the Journal of Occupational Health accept this kind of paper? clear fit / borderline / not fit.
Then list issues as P0 (must fix), P1 (major), P2 (minor); say "P0: none" if none. Give overall recommendation \
Accept / Minor revision / Major revision / Reject. End with a line exactly "P0_REMAINS: yes" or "P0_REMAINS: no".
"""


def main():
    ms = MS.read_text(encoding="utf-8").replace(EMAIL, "[email redacted for review]")
    app = APPX.read_text(encoding="utf-8").replace(EMAIL, "[email redacted for review]")
    for key, role in [("deepseek", ROLE_ADV_RE + "\n" + FIX_SUMMARY), ("zhipu", ROLE_VER)]:
        prompt = (COMMON + "\n" + role + "\n" + FOUR_QUESTIONS + "\n\n=== MANUSCRIPT (v2) ===\n" + ms
                  + "\n\n=== APPENDIX (v2) ===\n" + app + "\n")
        p = OUT / f"gateB_en_v2_prompt_{key}.txt"
        p.write_text(prompt, encoding="utf-8")
        print(key, len(prompt), "chars", hashlib.sha256(prompt.encode("utf-8")).hexdigest()[:16])
    p = OUT / "gateB_en_v2_prompt_seed.txt"
    p.write_text(SEED_PROMPT, encoding="utf-8")
    print("seed", len(SEED_PROMPT), "chars", hashlib.sha256(SEED_PROMPT.encode("utf-8")).hexdigest()[:16])


if __name__ == "__main__":
    main()
