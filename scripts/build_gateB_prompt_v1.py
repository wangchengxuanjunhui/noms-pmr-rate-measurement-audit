# -*- coding: utf-8 -*-
"""Build Gate B v1 adversarial/verification review prompts for the NOMS measurement audit."""
import hashlib
from pathlib import Path

STAGE3 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-职业死亡测量审计")
MS = STAGE3 / "Manuscript_en_v1_JOH.md"
APPX = STAGE3 / "Appendix_en_v1_JOH.md"
OUT = Path(__file__).resolve().parent
EMAIL = "16263597@cumt.edu.cn"

COMMON = """You are a peer reviewer conducting a Gate B independent review for the Journal of Occupational Health (JOH) \
(Oxford University Press on behalf of the Japan Society for Occupational Health; eISSN 1348-9585; SCIE, PubMed/MEDLINE, \
Scopus; Journal Citation Reports Q2 Public, Environmental & Occupational Health 149/443, 2025 JCR, second-hand; 2026 \
Xinrui Medicine Zone 3 and PEOH Zone 3, second-hand; non-Top; Impact Factor 2.8 (2025); acceptance rate not publicly \
reported; OUP page reports 2025 median first decision 8 days and final decision 8.5 days; Article Processing Charge USD \
1,250 for non-members, above 5,000 CNY and requiring author confirmation). JOH's Aims & Scope states: "The Journal of \
Occupational Health is the official English language open access journal of the Japan Society for Occupational Health \
with the aim of publishing original contributions relevant to occupational health. The scope of the journal is broad, \
covering toxicology, ergonomics, psychosocial factors and other relevant health issues of workers, with special \
emphasis on the current developments in occupational health. The Journal of Occupational Health also accepts various \
methodologies that are relevant to investigation of occupational health risk factors and exposures, such as large-scale \
epidemiological studies, ... and also welcomes submissions concerning occupational health practices and related issues." \
JOH Original Article limits: main text maximum 4,000 words; structured abstract maximum 250 words with Objectives, \
Methods, Results, Conclusions; 3-6 keywords; Key points 3-5 sentences maximum 250 words under three headings; maximum \
40 references; maximum 6 figures/tables. STROBE checklist is required for observational studies. The manuscript is a \
cross-sectional measurement audit of the 2023 public NIOSH Worker Health Charts National Occupational Mortality \
Surveillance (NOMS) tables, comparing proportionate mortality ratios (PMRs) and age-adjusted mortality rates across 37 \
analysable causes, 802 occupation pairs and 619 industry pairs. It is descriptive and makes no causal claim. Author \
identity details are partly redacted for review. Be concrete, terse and evidence-grounded. Do not invent literature, \
numbers, DOIs or reviewer opinions. Respond in English.
"""

ROLE_ADV = """ROLE: ADVERSARIAL REVIEWER. Attack the manuscript's design, denominator logic, classification definitions, \
arithmetic, examples, interpretation, scope fit and causal restraint. Look especially for: (1) whether the 27.56% and \
27.63% discordance figures are internally coherent and whether the two metrics are compared fairly; (2) whether the \
classification rules and the 22/18 group pairing are fully transparent and reproducible; (3) whether the all-cause \
mortality mechanism analysis overreaches or conflates crude and age-adjusted quantities; (4) whether the illustrative \
examples and table ranks are accurate; (5) whether the platform-gap claims are overstated or unsupported; (6) whether \
the paper fits JOH Original Article scope and limits. List every blocking (P0), major (P1) and minor (P2) issue you \
can substantiate.
"""

ROLE_VER = """ROLE: VERIFICATION REVIEWER. Verify factual, arithmetic and reporting integrity: check that abstract, \
main text, Tables 1-3, figure legends and Appendix Tables A1-A8 are mutually consistent; check that counts, \
percentages, Wilson intervals, Spearman correlations, bootstrap intervals, sensitivity and robustness results and \
closure numbers follow from the stated denominators; check reference numbering and target-journal self-citations; \
check STROBE coverage and JOH format compliance (word counts, abstract <=250, keywords 3-6, Key points <=250, \
references <=40, display items <=6). Then answer the four questions. List any blocking (P0), major (P1) and minor \
(P2) issues you can substantiate.
"""

ROLE_ADV_NEW = """ROLE: ADVERSARIAL REVIEWER (third vendor, independent). You did not see any prior review. Review the \
manuscript as if for the Journal of Occupational Health. Attack the data source, denominators, concordance and \
discordance definitions, statistical summaries, mechanism analysis, examples, interpretation, generalisability and \
scope fit. Check the numbers in abstract, text, tables and appendix for internal agreement. Do not raise issues the \
manuscript already explicitly discloses and handles unless the handling itself is inadequate. List every blocking \
(P0), major (P1) and minor (P2) issue you can substantiate.
"""

FOUR_QUESTIONS = """Answer ALL FOUR questions explicitly, each under its own heading:
Q1. In one sentence, what is the paper's contribution?
Q2. How much better is the paper than the dumbest reasonable benchmark (e.g., reporting a single PMR ranking or a \
single age-adjusted rate ranking without comparing the two)? Does the main table give the comparison? Is the stated \
contribution substantive or only a data-quality checklist?
Q3. Does the strength of the conclusions exceed the evidence? Point to specific sentences if yes.
Q4. Would the Journal of Occupational Health accept this kind of paper (scope fit, study type, data type, method, \
geography)? Give a judgement: clear fit / borderline / not fit, with reasons.

Then provide:
- A severity-classified list of issues: P0 (must fix before submission), P1 (major revision), P2 (minor). For each \
issue give a short title, the location (section/page/table/line), the problem, and a concrete suggested fix. If you \
find no P0, say "P0: none" explicitly.
- Your overall recommendation: Accept / Minor revision / Major revision / Reject.
- A final line exactly in this format: "P0_REMAINS: yes" or "P0_REMAINS: no".
"""


def main():
    ms = MS.read_text(encoding="utf-8").replace(EMAIL, "[email redacted for review]")
    app = APPX.read_text(encoding="utf-8").replace(EMAIL, "[email redacted for review]")
    targets = {"deepseek": ROLE_ADV, "zhipu": ROLE_VER, "kimi": ROLE_ADV_NEW}
    for key, role in targets.items():
        prompt = (COMMON + "\n" + role + "\n" + FOUR_QUESTIONS + "\n\n=== MANUSCRIPT ===\n" + ms
                  + "\n\n=== APPENDIX ===\n" + app + "\n")
        p = OUT / f"gateB_en_v1_prompt_{key}.txt"
        p.write_text(prompt, encoding="utf-8")
        print(key, len(prompt), "chars", hashlib.sha256(prompt.encode("utf-8")).hexdigest()[:16])


if __name__ == "__main__":
    main()
