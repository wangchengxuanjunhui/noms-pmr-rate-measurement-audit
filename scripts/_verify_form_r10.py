import hashlib, pathlib
base = pathlib.Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
src = base / "_src/round020_noms/retreat_r10/投稿系统填报信息表_AEOH_v3.1_20270102.md"
mat = base / "论文流水线/阶段3-B-职业死亡测量审计/投稿系统填报信息表_AEOH_v3.1_20270102.md"
b1, b2 = src.read_bytes(), mat.read_bytes()
assert b1 == b2, "two copies differ"
text = b1.decode("utf-8")
h = hashlib.sha256(b1).hexdigest()
print("form_bytes", len(b1), "sha256", h)
checks = {
  "稿": base/"论文流水线/阶段3-B-职业死亡测量审计/Manuscript_en_v3.1_AEOH.md",
  "titlemd": base/"论文流水线/阶段3-B-职业死亡测量审计/Title_Page_AEOH_v3.1_20270102.md",
  "titledocx": base/"论文流水线/阶段3-B-职业死亡测量审计/Title_Page_AEOH_v3.1_20270102.docx",
  "covermd": base/"论文流水线/阶段3-B-职业死亡测量审计/Cover_Letter_AEOH_v3.1_20270102.md",
  "coverdocx": base/"论文流水线/阶段3-B-职业死亡测量审计/Cover_Letter_AEOH_v3.1_20270102.docx",
  "strobe": base/"论文流水线/阶段3-B-职业死亡测量审计/STROBE_checklist_en_v3.1_AEOH.md",
  "proofdocx": base/"论文流水线/阶段3-B-职业死亡测量审计/GateA_proof_Manuscript_en_v3.1_AEOH.docx",
  "proofpdf": base/"论文流水线/阶段3-B-职业死亡测量审计/GateA_proof_Manuscript_en_v3.1_AEOH.pdf",
}
exp = {"稿":("af14fa93",32607),"titlemd":("d65b041e",2580),"titledocx":("04853190",12296),"covermd":("493da6ce",4533),"coverdocx":("47b329cb",13175),"strobe":("01df7336",19739),"proofdocx":("9b7522df",2876992),"proofpdf":("c6e10f12",578260)}
for k,p in checks.items():
    d = p.read_bytes(); hh = hashlib.sha256(d).hexdigest()
    assert hh.startswith(exp[k][0]) and len(d)==exp[k][1], (k, len(d), hh)
print("frozen_hashes_ok", len(checks))
req = ["PMR and Age-Adjusted Rate Disagreement in US Occupational Mortality, 2023","16263597@cumt.edu.cn","0009-0002-9609-2968","JOEM-26-12945","AEP-D-26-02455","Full-Length Manuscript","0 APC","Supplementary Table A1","STROBE_checklist_en_v3.1_AEOH.md","noms-pmr-rate-measurement-audit"]
for s in req: assert s in text, s
for bad in ["Weihua Yang","wcx" + "".join(["1590", "5213607"]) + "@qq.com","——","；"]:
    assert bad not in text, bad
print("assertions_ok", len(req)+4)
