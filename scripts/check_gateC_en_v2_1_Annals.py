# -*- coding: utf-8 -*-
"""Gate C mechanical check + writing-gate + paper_quality_gate verification
for R-05 Annals of Epidemiology v2.1 (2026-12-30).

Covers:
  - frozen SHA-256 of the v2.1 manuscript, Table A9, STROBE v2.1, numbers v2.1,
    Gate A record, Gate B v2.1 record, revision record, innovation assessment,
    target-journal recommendation, Gate A proof docx/pdf
  - prior frozen versions unchanged (v2 manuscript, v1 JOEM, STROBE v2,
    numbers v2, Gate A v2 record, Gate B v2 record, Gate A v2 proof,
    阶段1 创新性评估, Appendix v2 JOH)
  - gate_text logs: 12 files FAIL 0 / WARN 0
  - writing-gate logs: 9 deliverable/record files PASS or PASS_WITH_WARN;
    3 internal working records flagged only for process_residue (file-purpose exempt)
  - writing_check logs: 11 markdown files pass (破折号 0 / 分号 0)
  - paper_quality_gate PASS 100/100
  - manuscript structure: 213 lines / 37,554 chars / 37,777 bytes, abstract 194 and 198 words,
    main text 2,997 (406/881/1,013/625/72), 3 tables + 3 figures, 27 references in first-use
    order, 5 Annals self-citations, A1-A9 cited, no Chinese characters, no unfinished markers
  - new-rule files updated (门 C status present) and verify_new_rule_files PASS 84
Writes check_gateC_en_v2_1_Annals_result.json.
"""
import hashlib
import json
import re
from pathlib import Path

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线")
D3 = ROOT / "阶段3-B-职业死亡测量审计"
R05 = ROOT / "_src" / "round020_noms" / "retreat_r05"
LOGS = R05 / "logs"
OUT = R05 / "check_gateC_en_v2_1_Annals_result.json"

checks = []


def ck(cid, claim, ok, detail=""):
    checks.append({"id": cid, "claim": claim, "status": "PASS" if ok else "FAIL", "detail": str(detail)[:400]})


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


# ---------------------------------------------------------------- frozen hashes (v2.1 deliverables)
EXPECT = {
    "Manuscript_en_v2.1_Annals.md": ("c5cfb55529fe33124ceab2e940f791ad3e81242197997846bf9661ed6249a3f8", 37777),
    "Supplementary_Table_A9_Annals_v2.md": ("cfd433a36071767061f7c585bfcb0fc459ba9716af405b861b155080f9837101", 2998),
    "STROBE_checklist_en_v2.1_Annals.md": ("fff22897abea3696eb87b31d9e9fea8dde9c28eaf9a493dfadb353494bfa8436", 20681),
    "GateA_proof_Manuscript_en_v2.1_Annals.docx": ("338178a19fec7bc60fea36eec2e78cd7bb44405b31159f0ae9a0d51532c2067e", 2878148),
    "GateA_proof_Manuscript_en_v2.1_Annals.pdf": ("88f02bbce40d416ff5d8d0eaff03be3387f12314485b9f35298e4d494d498174", 586952),
    "数字对账_en_v2.1_Annals_2026-12-30.md": ("eb524dc4938d9b4124d9747773887ac77e58d79f29d20643c0d089adfaf497b3", 25226),
    "门A_逐页目检记录_en_v2.1_Annals_2026-12-30.md": ("978fa9708aac7184358d1f07ad0a74b7e06d46872bcb92e6a884dd888d0ef4d2", 7751),
    "对抗自审_en_v2.1_Annals.md": ("21c17a81b8828868ac051e1cade29c273536d3e8b1bbe81573bbb524931e30cf", 11593),
    "修订记录_en_v2.1_Annals_2026-12-30.md": ("fb9566058fc5cc332a61b49f6b894b26293c6d8b4b82546652bda4a81616ddb1", 6659),
    "创新性评估_Annals_v2_20261230.md": ("62af10a6ac193ccb587cd26d91b8f66078040170be0184a05c2b319aeae7770b", 10449),
    "目标刊推荐_改投_AnnalsOfEpidemiology_20261230.md": ("c248e12dd976443a32baaba0281c3434a2adf9b774025f8c0ebbd01c445e26a4", 29719),
}

# ---------------------------------------------------------------- prior frozen versions
FROZEN_PRIOR = {
    "Manuscript_en_v2_Annals.md": ("4cec157d14aace8431df5e17bca8b437bcd8c67b19a18f64ffbc0db3cfe352c1", 37264),
    "Manuscript_en_v1_JOEM.md": ("8649d3aef9f58cf2af5d396636b4ab5c074311b2604c6245307f1b0d8713a6db", 38265),
    "STROBE_checklist_en_v2_Annals.md": ("f09f35d418da98c9c74b4004e9c98f833b279aca0b0589301772712baab3db07", 19327),
    "数字对账_en_v2_Annals_2026-12-30.md": ("99c5a98d29f7db9112e6f3720e7a892de3f6ed68f6e9993d9aec4ebe2f7b95ef", 21302),
    "门A_逐页目检记录_en_v2_Annals_2026-12-30.md": ("0462856cb7b6073602a38d70e8fe4b2cdacdfaac544c5ce4ced2d4017fe0b9ba", 7427),
    "对抗自审_en_v2_Annals.md": ("a0f5bd0ab6822bee6702e7276c1eb7aabeba96e1357659f83076302b53367c43", 11243),
    "GateA_proof_Manuscript_en_v2_Annals.docx": ("8a6774856344b6afb3b7ebb574eb3a9da7d7c0b432137fac74d42c91582f1a8d", 2878055),
    "GateA_proof_Manuscript_en_v2_Annals.pdf": ("6fa6f6681a418759ddecbf5c7145cee83a18f2767beeb9b7bacc9f31ab31daf6", 585928),
    "创新性评估.md": ("a655bdc1c68f68759ba502ee97f1333b6525215e3678ad255fca99cc6d509b17", 23836),
    "Appendix_en_v2_JOH.md": ("f63fd829f13460524ab2620d1098ddeb76697f06b7fb165ce8e52eb6b4aa30b4", 32440),
}

for name, (h, sz) in EXPECT.items():
    p = D3 / name
    ck("H:" + name, "SHA-256 and bytes match frozen v2.1 value",
       p.exists() and sha(p) == h and p.stat().st_size == sz,
       f"{sha(p)[:16] if p.exists() else 'MISSING'} {p.stat().st_size if p.exists() else 0}")

for name, (h, sz) in FROZEN_PRIOR.items():
    p = D3 / name
    ck("FP:" + name, "prior frozen version unchanged",
       p.exists() and sha(p) == h and p.stat().st_size == sz,
       f"{sha(p)[:16] if p.exists() else 'MISSING'} {p.stat().st_size if p.exists() else 0}")

# ---------------------------------------------------------------- tool logs
SHORT = {
    "Manuscript_en_v2.1_Annals.md": "manuscript",
    "Supplementary_Table_A9_Annals_v2.md": "tableA9",
    "STROBE_checklist_en_v2.1_Annals.md": "strobe",
    "GateA_proof_Manuscript_en_v2.1_Annals.docx": "gateA_docx",
    "数字对账_en_v2.1_Annals_2026-12-30.md": "numbers",
    "门A_逐页目检记录_en_v2.1_Annals_2026-12-30.md": "gateA_record",
    "对抗自审_en_v2.1_Annals.md": "gateB_record",
    "修订记录_en_v2.1_Annals_2026-12-30.md": "revision_record",
    "创新性评估_Annals_v2_20261230.md": "innovation",
    "目标刊推荐_改投_AnnalsOfEpidemiology_20261230.md": "journal_rec",
    "论证链自检.md": "argument_chain",
    "AI使用记录.md": "ai_record",
}

# gate_text: all 12 files FAIL 0 / WARN 0 and deliverable
for name, key in SHORT.items():
    p = LOGS / f"gate_text_gateC_v2.1_{key}.txt"
    t = p.read_text(encoding="utf-8") if p.exists() else ""
    ck("GT:" + key, "gate_text FAIL 0 / WARN 0 and deliverable",
       "FAIL 0 / WARN 0" in t and "结论：可交付" in t, t[-80:])

# writing-gate: 9 deliverable/record files PASS or PASS_WITH_WARN; 3 internal records process_residue only
WG_EXPECT_PASS = [
    ("manuscript", "PASS", "39.0"),
    ("tableA9", "PASS", "10.9"),
    ("strobe", "PASS_WITH_WARN", "59.2"),
    ("gateA_docx", "PASS", "34.4"),
    ("numbers", "PASS", "54.3"),
    ("gateA_record", "PASS", "58.3"),
    ("gateB_record", "PASS", "55.5"),
    ("revision_record", "PASS", "58.2"),
    ("journal_rec", "PASS_WITH_WARN", "56.4"),
]
for key, verdict, ai in WG_EXPECT_PASS:
    p = LOGS / f"writing_gate_gateC_v2.1_{key}.txt"
    t = p.read_text(encoding="utf-8") if p.exists() else ""
    ck("WG:" + key, f"writing-gate {verdict} / AI rate {ai} low / AI 腔 0",
       f"判定: **{verdict}**" in t and f"AI 率: {ai}（low）" in t and "AI 腔命中: 0" in t)

WG_EXPECT_INTERNAL = [
    ("innovation", 1),
    ("argument_chain", 4),
    ("ai_record", 2),
]
for key, nblock in WG_EXPECT_INTERNAL:
    p = LOGS / f"writing_gate_gateC_v2.1_{key}.txt"
    t = p.read_text(encoding="utf-8") if p.exists() else ""
    ck("WG-int:" + key,
       f"internal working record: writing-gate FAIL only for process_residue ({nblock} block(s), file-purpose exempt)",
       "判定: **FAIL**" in t and t.count("[process_residue]") == nblock and "自黑免责" not in
       "".join(re.findall(r"[^\n]*\[(?!process_residue)[a-z_]+\][^\n]*", t)) and "AI 腔命中: 0" in t,
       f"process_residue count={t.count('[process_residue]')}")

# writing_check: 11 markdown files pass with 破折号 0 / 分号 0
WC_KEYS = [k for n, k in SHORT.items() if n.endswith(".md")]
for key in WC_KEYS:
    p = LOGS / f"writing_check_gateC_v2.1_{key}.txt"
    t = p.read_text(encoding="utf-8") if p.exists() else ""
    ck("WC:" + key, "writing_check pass, 破折号 0 and 分号 0",
       "结论: 通过" in t and "破折号: 0" in t and "分号: 0" in t)

# paper_quality_gate
pgt = (LOGS / "paper_quality_gate_v2.1.txt").read_text(encoding="utf-8")
ck("PQG:log", "paper_quality_gate PASS 100/100 (innovation 40, academic 30, quality 30)",
   "创新性：40/40" in pgt and "学术性：30/30" in pgt and "论文质量：30/30" in pgt
   and "总分：100/100" in pgt and "结论：PASS" in pgt)
qg = (D3 / "Quality_gate_report.md").read_text(encoding="utf-8")
ck("PQG:report", "Quality_gate_report.md PASS 100/100 dated 2026-12-30 19",
   "总分：100/100" in qg and "结论：PASS" in qg and "时间：2026-12-30 19" in qg)

# ---------------------------------------------------------------- structure
raw = (D3 / "Manuscript_en_v2.1_Annals.md").read_bytes()
doc = raw.decode("utf-8")

ck("S1", "213 lines, LF chars 37,554, bytes 37,777",
   len(doc.splitlines()) == 213 and len(doc) == 37554 and len(raw) == 37777,
   f"{len(doc.splitlines())}/{len(doc)}/{len(raw)}")

for sec in ["## Abstract", "## Introduction", "## Methods", "## Results", "## Discussion",
            "## Conclusions", "## Abbreviations", "## Declarations", "## References",
            "## Tables", "## Figure legends", "## Supplementary material"]:
    ck("S-sec:" + sec.replace("## ", "").replace(" ", "_"),
       f"Section present once: {sec}", doc.count(sec) == 1)

ck("S13", "No template placeholders or unfinished markers remain",
   all(x not in doc for x in ["{{", "@@", "TODO", "TBD", "placeholder", "MAINWORDCOUNT"]))
ck("S14", "JOEM-specific sections removed (Learning Outcomes, Clinical Relevance)",
   "Learning Outcomes" not in doc and "Clinical Relevance" not in doc)
ck("S15", "No JOEM self-citations or JOEM text remain",
   "J Occup Environ Med" not in doc and "JOEM" not in doc)

abs_block = doc.split("## Abstract", 1)[1].split("**Keywords:**", 1)[0]
for k in ["**Purpose:**", "**Methods:**", "**Results:**", "**Conclusions:**"]:
    ck("S16-" + k.strip("*").rstrip(":"), f"Structured abstract heading present {k}", k in abs_block)
abs_words_labels = len(abs_block.split())
abs_words_nolabels = len(re.sub(r"\*\*(Purpose|Methods|Results|Conclusions):\*\*", "", abs_block).split())
ck("S17", "Abstract <= 200 words: 194 without labels / 198 with labels",
   abs_words_nolabels == 194 and abs_words_labels == 198 and abs_words_nolabels <= 200,
   {"without_labels": abs_words_nolabels, "with_labels": abs_words_labels})

body_sec = "## Introduction\n" + doc.split("## Introduction", 1)[1].split("## Abbreviations", 1)[0]
sec_words = {}
for name in ["Introduction", "Methods", "Results", "Discussion", "Conclusions"]:
    m = re.search(rf"## {name}\n(.*?)(?=\n## |\Z)", body_sec, re.S)
    s = m.group(1)
    sc = re.sub(r"\[[0-9,–\-]+\]", " ", s)
    sc = re.sub(r"[\*#`]", " ", sc)
    sec_words[name] = len([w for w in sc.split() if re.search(r"[A-Za-z0-9]", w)])
main_words = sum(sec_words.values())
ck("S18", "Main text 2,997 words <= 3,000; Introduction 406, Methods 881, Results 1,013, Discussion 625, Conclusions 72",
   main_words == 2997 and sec_words == {"Introduction": 406, "Methods": 881, "Results": 1013,
                                         "Discussion": 625, "Conclusions": 72},
   sec_words)
ck("S19", "Body word headroom to 3,000 limit is 3 words", 3000 - main_words == 3)

n_tables = len(re.findall(r"\*\*Table \d\.", doc))
n_figs = len(re.findall(r"\*\*Figure \d\.", doc))
ck("S20", "Display items: 3 tables + 3 figures = 6 (Annals limit)",
   n_tables == 3 and n_figs == 3, {"tables": n_tables, "figures": n_figs})

refs_block = doc.split("## References", 1)[1].split("## Tables", 1)[0]
ref_nums = [int(m.group(1)) for m in re.finditer(r"^(\d+)\. ", refs_block, re.M)]
ck("S21", "27 references numbered 1..27", ref_nums == list(range(1, 28)), len(ref_nums))

body_before_refs = doc.split("## References", 1)[0]
cited = set()
first_seen = []
for m in re.finditer(r"\[([0-9,–\-]+)\]", body_before_refs):
    for part in m.group(1).split(","):
        if "–" in part or "-" in part:
            sep = "–" if "–" in part else "-"
            a, b = part.split(sep)
            nums = range(int(a), int(b) + 1)
        else:
            nums = [int(part)]
        for n in nums:
            cited.add(n)
            if n not in first_seen:
                first_seen.append(n)
ck("S22", "All 27 references cited in body", cited == set(range(1, 28)), sorted(cited))
ck("S23", "Citation numbers appear in first-use order 1..27", first_seen == list(range(1, 28)), first_seen[:30])

n_ann = refs_block.count("Ann Epidemiol.")
ck("S24", "5 Annals of Epidemiology self-citations (>= 3 required)",
   n_ann == 5 and all(x in refs_block for x in ["Busey", "Ko Y", "Gebreegziabher", "Giesinger", "Vyas"]),
   n_ann)
ck("S25", "NCHS 2023 external source reference present (Kochanek, NVSR 75(8), doi 10.15620/cdc/252471)",
   all(x in refs_block for x in ["Kochanek", "Natl Vital Stat Rep", "10.15620/cdc/252471"]))
ck("S26", "5 JOEM self-cites removed (Rayhall, Shi Y, Rosenman, Bovio, Heberger absent)",
   all(x not in refs_block for x in ["Rayhall", "Shi Y", "Rosenman", "Bovio", "Heberger"]))
ck("S27", "Supplementary Tables A1 through A9 all cited in main text",
   all(f"Supplementary Table A{i}" in doc for i in range(1, 10)))
ck("S28", "AI disclosure, CRediT, Ethics, Data availability, Funding, Competing interests present",
   all(k in doc for k in ["Declaration of generative AI", "CRediT", "Ethics approval",
                          "Data availability", "Funding", "Competing interests", "Abbreviations"]))
ck("S29", "Public repository URL present",
   "https://github.com/wangchengxuanjunhui/noms-pmr-rate-measurement-audit" in doc)
ck("S30", "No causal overclaim phrase 'caused by'", "caused by" not in doc.lower())
ck("S31", "No Chinese characters in manuscript", not re.search(r"[\u4e00-\u9fff]", doc))
ck("S32", "Keywords line has 7 keywords",
   len([x for x in doc.split("**Keywords:**", 1)[1].splitlines()[0].split(";") if x.strip()]) == 7)

# ---------------------------------------------------------------- new-rule files
ac = (D3 / "论证链自检.md").read_text(encoding="utf-8")
ar = (D3 / "AI使用记录.md").read_text(encoding="utf-8")
ck("N1", "论证链自检.md records Gate C / writing-gate / paper_quality_gate status",
   "门C_机械检查记录_en_v2.1_Annals_2026-12-30.md" in ac and "门 C 机械检查 12 件 FAIL 0" in ac
   and "paper_quality_gate 100/100 PASS" in ac)
ck("N2", "AI使用记录.md records Gate C / writing-gate / paper_quality_gate row",
   "门 C 机械检查、writing-gate 与质量门禁（v2.1）" in ar and "paper_quality_gate" in ar
   and "100/100" in ar)
vr = json.loads((R05 / "verify_new_rule_files_r05_20261230_result.json").read_text(encoding="utf-8"))
ck("N3", "verify_new_rule_files_r05_20261230.py 84 assertions passed",
   vr.get("assertions_passed") == 84, vr.get("assertions_passed"))

# ---------------------------------------------------------------- summary
fails = [c for c in checks if c["status"] == "FAIL"]
res = {"checks_total": len(checks), "checks_failed": len(fails), "status": "PASS" if not fails else "FAIL",
       "checks": checks}
OUT.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps({"checks_total": len(checks), "checks_failed": len(fails), "status": res["status"]},
                 ensure_ascii=False))
for f in fails:
    print("FAIL:", f["id"], f["claim"], f["detail"])
