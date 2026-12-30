# -*- coding: utf-8 -*-
"""R-05 Annals of Epidemiology authorship correction (2026-12-30 user order 四; 2026-12-31).

Creates the sole-author manuscript v2.2 from the frozen v2.1 manuscript. Scientific
content, numbers, tables, figures, references and claims are unchanged; only
competing-interests subject, CRediT contributions, AI-use responsibility wording and
acknowledgements change from plural (two authors) to singular (sole author
Chengxuan Wang). The withdrawn submission AEP-D-26-02449 had listed Weihua Yang as
corresponding author; per the 2026-12-30 user order the resubmission is single-author
with Chengxuan Wang as sole author and corresponding author (16263597@cumt.edu.cn).

Input : 阶段3-B-职业死亡测量审计/Manuscript_en_v2.1_Annals.md (frozen, SHA-256 c5cfb555...)
Output: 阶段3-B-职业死亡测量审计/Manuscript_en_v2.2_Annals.md
"""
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
SRC = os.path.join(S3, "Manuscript_en_v2.1_Annals.md")
DST = os.path.join(S3, "Manuscript_en_v2.2_Annals.md")
H_V21 = "c5cfb55529fe33124ceab2e940f791ad3e81242197997846bf9661ed6249a3f8"

checks = []
fails = []


def check(cond, msg):
    checks.append({"check": msg, "pass": bool(cond)})
    if not cond:
        fails.append(msg)


def rd(p):
    return io.open(p, encoding="utf-8").read()


def sha(p):
    return hashlib.sha256(open(p, "rb").read()).hexdigest()


def count_words(s):
    s = re.sub(r"\[[0-9,–\-]+\]", " ", s)
    s = re.sub(r"[\*#`]", " ", s)
    return len([w for w in s.split() if re.search(r"[A-Za-z0-9]", w)])


def stats(text):
    abs_block = text.split("## Abstract", 1)[1].split("**Keywords:**", 1)[0]
    abs_wl = len(abs_block.split())
    abs_wo = len(re.sub(r"\*\*(Purpose|Methods|Results|Conclusions):\*\*", "", abs_block).split())
    body = "## Introduction\n" + text.split("## Introduction", 1)[1].split("## Abbreviations", 1)[0]
    secs = {}
    for name in ["Introduction", "Methods", "Results", "Discussion", "Conclusions"]:
        m = re.search(rf"## {name}\n(.*?)(?=\n## |\Z)", body, re.S)
        secs[name] = count_words(m.group(1))
    return abs_wo, abs_wl, secs


raw = open(SRC, "rb").read()
check(hashlib.sha256(raw).hexdigest() == H_V21, "v2.1 manuscript raw sha256 unchanged")
text = raw.decode("utf-8").replace("\r\n", "\n")
lines0 = text.splitlines()
check(len(lines0) == 213, f"v2.1 lines {len(lines0)} == 213")
lines = list(lines0)


def edit(idx, old, new, label):
    cnt = lines[idx - 1].count(old)
    check(cnt == 1, f"{label} at v2.2 line {idx}: expected 1 occurrence, got {cnt}")
    if cnt == 1:
        lines[idx - 1] = lines[idx - 1].replace(old, new)


edit(111,
     "**Competing interests.** The authors declare no competing interests.",
     "**Competing interests.** The author declares no competing interests.",
     "L111 competing interests singular")
edit(113,
     "**CRediT authorship contribution statement.** Chengxuan Wang: Conceptualization, Data curation, Formal analysis, Investigation, Methodology, Software, Validation, Visualization, Writing – original draft, Writing – review & editing. Weihua Yang: Supervision, Writing – review & editing.",
     "**CRediT authorship contribution statement.** Chengxuan Wang: Conceptualization, Data curation, Formal analysis, Investigation, Methodology, Software, Validation, Visualization, Writing – original draft, Writing – review & editing.",
     "L113 CRediT single author")
edit(115,
     "During the preparation of this work the authors used DeepSeek models",
     "During the preparation of this work the author used DeepSeek models",
     "L115 AI-use singular subject")
edit(115,
     "the authors take full responsibility for the final manuscript.",
     "the author takes full responsibility for the final manuscript.",
     "L115 AI-use singular responsibility")
edit(117,
     "**Acknowledgements.** The authors thank the National Institute",
     "**Acknowledgements.** The author thanks the National Institute",
     "L117 acknowledgements singular")

ms_text = "\n".join(lines) + "\n"
n_lines = len(ms_text.splitlines())
chars = len(ms_text)
bytes_lf = len(ms_text.encode("utf-8"))
sha22 = hashlib.sha256(ms_text.encode("utf-8")).hexdigest()

check(n_lines == 213, f"v2.2 manuscript lines {n_lines} == 213")
check("Weihua" not in ms_text, "Weihua removed from v2.2")
check("Weihua Yang" not in ms_text, "Weihua Yang removed from v2.2")
check("Both authors" not in ms_text, "Both authors removed")
check("the authors" not in ms_text, "plural 'the authors' removed")
check("The authors" not in ms_text, "plural 'The authors' removed")
check("**Competing interests.** The author declares no competing interests." in ms_text,
      "single-author competing interests present")
check("Chengxuan Wang: Conceptualization, Data curation, Formal analysis, Investigation, Methodology, Software, Validation, Visualization, Writing – original draft, Writing – review & editing." in ms_text,
      "single-author CRediT present")
check("Weihua Yang: Supervision" not in ms_text, "second-author CRediT removed")
check("During the preparation of this work the author used DeepSeek models" in ms_text,
      "AI-use singular subject present")
check("the author takes full responsibility for the final manuscript." in ms_text,
      "AI-use singular responsibility present")
check("**Acknowledgements.** The author thanks the National Institute" in ms_text,
      "acknowledgements singular present")
check(ms_text.count("Chengxuan Wang") == 1, f"Chengxuan Wang occurrences {ms_text.count('Chengxuan Wang')} == 1 (anonymous main text)")
check("Chengxuan Wang" in ms_text, "author name in CRediT line")

# unchanged scientific structure
check(re.search(r"## Abstract", ms_text) is not None, "abstract section present")
abs_wo, abs_wl, secs = stats(ms_text)
total = sum(secs.values())
check(abs_wo == 194 and abs_wl == 198, f"abstract unchanged 194/198: got {abs_wo}/{abs_wl}")
check(total == 2997, f"main text unchanged 2997: got {total}")
check(secs == {"Introduction": 406, "Methods": 881, "Results": 1013, "Discussion": 625, "Conclusions": 72},
      f"section words unchanged: {secs}")
check(len(re.findall(r"^\*\*Table \d+\.", ms_text, re.M)) == 3, "3 tables preserved")
check(len(re.findall(r"^\*\*Figure \d+\.", ms_text, re.M)) == 3, "3 figure legends preserved")
check(len(re.findall(r"^\d+\. ", ms_text, re.M)) == 27, "27 numbered references preserved")
check(ms_text.count("doi:") >= 20, "references with DOI preserved")

changed = [i + 1 for i, (a, b) in enumerate(zip(lines0, lines)) if a != b]
check(changed == [111, 113, 115, 117], f"changed lines {changed} == [111, 113, 115, 117]")

io.open(DST, "w", encoding="utf-8", newline="\n").write(ms_text)
check(rd(DST) == ms_text, "v2.2 manuscript roundtrip")
check(hashlib.sha256(open(SRC, "rb").read()).hexdigest() == H_V21, "v2.1 manuscript untouched")

payload = {
    "input": {
        "file": os.path.basename(SRC),
        "sha256": H_V21,
        "lines": len(lines0),
    },
    "output": {
        "file": os.path.basename(DST),
        "lines": n_lines,
        "characters_lf": chars,
        "bytes_lf": bytes_lf,
        "sha256": sha22,
        "changed_lines": changed,
        "abstract_words_excluding_labels": abs_wo,
        "abstract_words_including_labels": abs_wl,
        "section_words": secs,
        "main_text_words": total,
    },
    "checks": len(checks),
    "failed": len(fails),
    "fails": fails,
    "verdict": "PASS" if not fails else "FAIL",
}
out_json = os.path.join(HERE, "build_en_v2_2_annals_authorship_check.json")
json.dump(payload, io.open(out_json, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
print(f"checks: {len(checks)}, failed: {len(fails)}")
for f in fails[:60]:
    print("FAIL:", f)
print(f"manuscript v2.2: {n_lines} lines, {chars} chars, {bytes_lf} bytes (LF), sha256={sha22}")
print(f"abstract: {abs_wo}/{abs_wl} words; sections: {secs}; main text {total}; changed lines: {changed}")
sys.exit(0 if not fails else 1)
