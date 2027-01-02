# -*- coding: utf-8 -*-
from pathlib import Path

p = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\_src\round020_noms\retreat_r10\build_gate_a_proof_en_v3.0_AEOH.py")
t = p.read_text(encoding="utf-8")

reps = []
reps.append(("""\"\"\"Build Annals of Epidemiology v2.2 Gate A proof DOCX/PDF from Manuscript_en_v2.2_Annals.md.

Source is read-only and SHA-256 checked before/after. Layout follows the Elsevier
manuscript style: A4, 2.54 cm margins, Times New Roman 12 pt, double spacing for body,
references and legends, single spacing inside three-line tables, continuous line numbers
in the left margin, footer Page X of Y, embedded figures after the Figure legends.
No word, number, punctuation or table cell of the source Markdown is changed.
\"\"\"""",
"""\"\"\"Build Archives of Environmental & Occupational Health (AEOH) v3.0 Gate A proof DOCX/PDF
from Manuscript_en_v3.0_AEOH.md.

Source is read-only and SHA-256 checked before/after. Layout follows the Taylor & Francis
format-free manuscript style: A4, 2.54 cm margins, Times New Roman 12 pt, double spacing for
body, references and legends, single spacing inside three-line tables, continuous line
numbers in the left margin, footer Page X of Y, embedded figures after the Figure legends.
No word, number, punctuation or table cell of the source Markdown is changed.
\"\"\""""))
reps.append(('SRC = STAGE3 / "Manuscript_en_v2.2_Annals.md"', 'SRC = STAGE3 / "Manuscript_en_v3.0_AEOH.md"'))
reps.append(('OUT_DOCX = STAGE3 / "GateA_proof_Manuscript_en_v2.2_Annals.docx"', 'OUT_DOCX = STAGE3 / "GateA_proof_Manuscript_en_v3.0_AEOH.docx"'))
reps.append(('OUT_PDF = STAGE3 / "GateA_proof_Manuscript_en_v2.2_Annals.pdf"', 'OUT_PDF = STAGE3 / "GateA_proof_Manuscript_en_v3.0_AEOH.pdf"'))
reps.append(('META_JSON = HERE / "gate_a_proof_en_v2_2_Annals_meta.json"', 'META_JSON = HERE / "gate_a_proof_en_v3.0_AEOH_meta.json"'))
reps.append(('    if heading_seq[:1] != ["Abstract"] or "References" not in heading_seq or "Figure legends" not in heading_seq:',
             '    if (heading_seq[:1] != ["Abstract"] or "References" not in heading_seq\n            or "Figure legends" not in heading_seq or "Conclusions" not in heading_seq):'))
reps.append(('    cp.title = "Manuscript_en_v2.2_Annals (Gate A proof)"', '    cp.title = "Manuscript_en_v3.0_AEOH (Gate A proof)"'))
reps.append(('    cp.subject = "Annals of Epidemiology Original Article v2.2 Gate A proof"',
             '    cp.subject = "Archives of Environmental & Occupational Health Full-Length v3.0 Gate A proof"'))

new_keys = '''    keys = [
        "PMR and Age-Adjusted Rate Disagreement in US Occupational Mortality, 2023",
        "Abstract",
        "Keywords: occupational mortality; proportionate mortality ratio; age-adjusted mortality rate",
        "Introduction",
        "Study design and data source",
        "Data applicability",
        "Metrics and definitions",
        "Statistical measurement",
        "External benchmark",
        "Robustness and verification",
        "Results",
        "Discussion",
        "Conclusions",
        "Declarations",
        "References",
        "Tables",
        "Figure legends",
        "Supplementary material",
        "Table 1. PMR and age-adjusted rate classifications for 37 analyzable causes, NOMS 2023",
        "Table 2. Discordance under alternative classification definitions",
        "Table 3. Illustrative cause-group pairs with discordant or high-agreement classifications",
        "Figure 1. Classification and rank agreement between PMR and age-adjusted mortality rate, NOMS 2023",
        "Figure 2. PMR and age-adjusted rate for six illustrative cause layers, NOMS 2023",
        "Figure 3. Definition sensitivity and all-cause composition check",
        "27.56%",
        "27.63%",
        "0.255",
        "0.193",
        "802",
        "619",
        "221",
        "171",
        "224",
        "143",
        "165",
        "138",
        "40.02%",
        "44.75%",
        "4,628.8",
        "750.5",
        "6.17",
        "6.64",
        "2.52",
        "7.57",
        "1.54",
        "1,423.8",
        "922.9",
        "0.811",
        "0.775",
        "0.684",
        "0.596",
        "0.559",
        "26.45",
        "2,368,072",
        "166,316,260",
        "76,578",
        "46.1",
        "45.5–46.7",
        "1.78",
        "2.14",
        "5.62",
        "6.38",
        "212.9",
        "170.0",
        "33 (50.0%)",
        "Supplementary Table A9",
        "STROBE",
        "NCHS",
        "NOMS",
        "Worker Health Charts",
        "Arch Environ Occup Health. 2021;77(7):525-529",
        "Arch Environ Occup Health. 2025;80(10):291-302",
        "doi:10.1080/19338244.2025.2591429",
        "doi:10.1080/19338244.2021.1957755",
        "doi:10.1080/19338244.2023.2196051",
        "doi:10.1080/19338244.2021.1900044",
        "doi:10.15620/cdc:252471",
        "Declaration of generative AI",
        "https://github.com/wangchengxuanjunhui/noms-pmr-rate-measurement-audit",
        "Ethics approval",
        "Data availability",
        "Funding",
        "Competing interests",
        "CRediT authorship contribution statement",
        "Chengxuan Wang: Conceptualization",
        "5.00×10−6", "1.58×10−4", "4.50×10−4", "3.44×10−3",
        "for matched causes", "cause-cluster bootstrap", "descriptive ecological audit",
        "may not generalize", "Supplementary Table A1",
        "Funding. None.",
        "Competing interests. None declared.",
        "During preparation the author used DeepSeek models",
        "the author takes full responsibility for the final manuscript.",
        "Acknowledgements. The author thanks NIOSH",
    ]
    absent = ["TODO", "TBD", "PLACEHOLDER", "**", "<sup>", "</sup>",
              "$$", "\\\\frac", "NaN", "JOEM", "J Occup Environ Med",
              "Weihua Yang", "The authors declare", "the authors used",
              "the authors take", "The authors thank", "the authors thank",
              "Purpose:", "Abbreviations", "Annals of Epidemiology",
              "AEP-D-26-02455", "JOEM-26-12945"]'''

start = t.index("    keys = [")
end = t.index('"the authors take", "The authors thank", "the authors thank"]') + len('"the authors take", "The authors thank", "the authors thank"]')
t = t[:start] + new_keys + t[end:]

for old, new in reps:
    n = t.count(old)
    if n != 1:
        raise SystemExit(f"replacement count {n} for: {old[:70]}")
    t = t.replace(old, new)

p.write_text(t, encoding="utf-8")
print("patched", p.stat().st_size, "bytes")
