# -*- coding: utf-8 -*-
"""Derive the v2.2 Gate A build script from the v2.1 one."""
from pathlib import Path

base = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round020_noms\retreat_r05")
s = (base / "build_gate_a_proof_en_v2_1_Annals.py").read_text(encoding="utf-8")
s = s.replace("Annals of Epidemiology v2.1 Gate A proof", "Annals of Epidemiology v2.2 Gate A proof")
s = s.replace("Manuscript_en_v2.1_Annals.md", "Manuscript_en_v2.2_Annals.md")
s = s.replace("GateA_proof_Manuscript_en_v2.1_Annals", "GateA_proof_Manuscript_en_v2.2_Annals")
s = s.replace("gate_a_proof_en_v2_1_Annals_meta.json", "gate_a_proof_en_v2_2_Annals_meta.json")
s = s.replace('"Manuscript_en_v2.1_Annals (Gate A proof)"', '"Manuscript_en_v2.2_Annals (Gate A proof)"')
s = s.replace("Annals of Epidemiology Original Article v2.1 Gate A proof", "Annals of Epidemiology Original Article v2.2 Gate A proof")
# v2.2 single-author wording keys (present) and old plural wording (absent)
add_keys = '''        "Competing interests. The author declares no competing interests.",
        "CRediT authorship contribution statement. Chengxuan Wang: Conceptualization",
        "During the preparation of this work the author used DeepSeek models",
        "the author takes full responsibility for the final manuscript.",
        "Acknowledgements. The author thanks the National Institute",
'''
assert s.count('        "Supplementary Table A1",\n') == 1
s = s.replace('        "Supplementary Table A1",\n', '        "Supplementary Table A1",\n' + add_keys, 1)
old_absent = '"Health Reports", "Journal of Occupational Health",\n              "analysable", "Kendall", "summarised", "colour", "Analysable"]'
new_absent = ('"Health Reports", "Journal of Occupational Health",\n'
              '              "analysable", "Kendall", "summarised", "colour", "Analysable",\n'
              '              "Weihua Yang", "The authors declare", "the authors used",\n'
              '              "the authors take", "The authors thank", "the authors thank"]')
assert s.count(old_absent) == 1
s = s.replace(old_absent, new_absent)
out = base / "build_gate_a_proof_en_v2_2_Annals.py"
out.write_text(s, encoding="utf-8", newline="\n")
print("written", out, len(s))
