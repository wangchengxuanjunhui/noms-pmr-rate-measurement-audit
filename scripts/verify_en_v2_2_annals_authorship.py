# -*- coding: utf-8 -*-
"""Independent verification of the R-05 sole-author v2.2 manuscript."""
import hashlib
import io
import json
import os
import re
import sys

sys.stdout.reconfigure(encoding="utf-8", errors="replace")

HERE = os.path.dirname(os.path.abspath(__file__))
ROOT = r"C:\Users\ThinkBook\Desktop\MyAIWork"
S3 = os.path.join(ROOT, "论文流水线", "阶段3-B-职业死亡测量审计")
V21 = os.path.join(S3, "Manuscript_en_v2.1_Annals.md")
V22 = os.path.join(S3, "Manuscript_en_v2.2_Annals.md")
H_V21 = "c5cfb55529fe33124ceab2e940f791ad3e81242197997846bf9661ed6249a3f8"
H_V22 = "d1754a63ff693455dfca6cf0477d3b0df7d3e83a764936212220eb498342411a"

checks = []
fails = []


def check(cond, msg):
    checks.append({"check": msg, "pass": bool(cond)})
    if not cond:
        fails.append(msg)


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def count_words(s):
    s = re.sub(r"\[[0-9,–\-]+\]", " ", s)
    s = re.sub(r"[\*#`]", " ", s)
    return len([w for w in s.split() if re.search(r"[A-Za-z0-9]", w)])


raw21 = open(V21, "rb").read()
raw22 = open(V22, "rb").read()
check(hashlib.sha256(raw21).hexdigest() == H_V21, "v2.1 frozen sha256 unchanged")
check(hashlib.sha256(raw22).hexdigest() == H_V22, "v2.2 sha256 matches build output")
t = raw22.decode("utf-8")
check("\r" not in t, "v2.2 uses LF newlines")
lines = t.splitlines()
l21 = raw21.decode("utf-8").splitlines()
check(len(lines) == 213, f"v2.2 line count {len(lines)} == 213")
check(len(t) == 37499, f"v2.2 char count {len(t)} == 37499")
check(len(raw22) == 37720, f"v2.2 byte count {len(raw22)} == 37720")
changed = [i + 1 for i, (a, b) in enumerate(zip(l21, lines)) if a != b]
check(changed == [111, 113, 115, 117], f"changed lines {changed} == [111, 113, 115, 117]")

check("Weihua" not in t, "no Weihua in v2.2")
check("Yang" not in t, "no Yang in v2.2")
check("the authors" not in t and "The authors" not in t, "no plural authors phrasing")
check("**Competing interests.** The author declares no competing interests." in t,
      "singular competing interests")
check("**CRediT authorship contribution statement.** Chengxuan Wang: Conceptualization, Data curation, Formal analysis, Investigation, Methodology, Software, Validation, Visualization, Writing – original draft, Writing – review & editing." in t,
      "sole-author CRediT statement")
check("**Declaration of generative AI and AI-assisted technologies in the writing process.** During the preparation of this work the author used DeepSeek models" in t,
      "singular AI-use subject")
check("the author takes full responsibility for the final manuscript." in t,
      "singular AI-use responsibility")
check("**Acknowledgements.** The author thanks the National Institute for Occupational Safety and Health" in t,
      "singular acknowledgements")
check(t.count("Chengxuan Wang") == 1, "Chengxuan Wang appears once in anonymous main text")
check("16263597@cumt.edu.cn" not in t, "anonymous main text carries no e-mail")

abs_block = t.split("## Abstract", 1)[1].split("**Keywords:**", 1)[0]
abs_wl = len(abs_block.split())
abs_wo = len(re.sub(r"\*\*(Purpose|Methods|Results|Conclusions):\*\*", "", abs_block).split())
check(abs_wo == 194 and abs_wl == 198, f"abstract words {abs_wo}/{abs_wl} == 194/198")
secs = {}
for name in ["Introduction", "Methods", "Results", "Discussion", "Conclusions"]:
    m = re.search(rf"## {name}\n(.*?)(?=\n## |\Z)", t, re.S)
    secs[name] = count_words(m.group(1)) if m else -1
check(secs == {"Introduction": 406, "Methods": 881, "Results": 1013, "Discussion": 625, "Conclusions": 72},
      f"section word counts unchanged: {secs}")
check(sum(secs.values()) == 2997, "main text 2997 words")
check(len(re.findall(r"^\*\*Table \d+\.", t, re.M)) == 3, "3 tables")
check(len(re.findall(r"^\*\*Figure \d+\.", t, re.M)) == 3, "3 figure legends")
check(len(re.findall(r"^\d+\. ", t, re.M)) == 27, "27 numbered references")
check("analysable" not in t and "Kendall" not in t, "no stale v2 tokens reintroduced")

payload = {
    "file": os.path.basename(V22),
    "sha256": H_V22,
    "lines": len(lines),
    "characters_lf": len(t),
    "bytes_lf": len(raw22),
    "changed_lines": changed,
    "checks": len(checks),
    "failed": len(fails),
    "fails": fails,
    "verdict": "PASS" if not fails else "FAIL",
}
out_json = os.path.join(HERE, "verify_en_v2_2_annals_authorship_result.json")
json.dump(payload, io.open(out_json, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"checks: {len(checks)}, failed: {len(fails)}")
for f in fails:
    print("FAIL:", f)
print(f"VERDICT {payload['verdict']} | sha256={H_V22} | lines={len(lines)} | chars={len(t)} | bytes={len(raw22)}")
sys.exit(0 if not fails else 1)
