# -*- coding: utf-8 -*-
import sys, io, os, re, hashlib
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
p = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-职业死亡测量审计\Manuscript_en_v2.2_Annals.md"
b = open(p, "rb").read(); t = b.decode("utf-8")
print("bytes", len(b), "sha", hashlib.sha256(b).hexdigest()[:16], "lines", t.count("\n")+1)
lines = t.splitlines()
for i,l in enumerate(lines[:40]):
    if l.startswith("# ") or l.startswith("## "):
        print(i+1, "|", l[:160], "| titlechars=", len(l.lstrip("# ").strip()))
# abstract
m = re.search(r"##\s*Abstract\s*(.*?)(?=\n##\s)", t, flags=re.S|re.I)
if m:
    ab = re.sub(r"\s+", " ", m.group(1)).strip()
    print("abstract words:", len(ab.split()), "chars:", len(ab))
words = len(re.findall(r"[A-Za-z0-9][A-Za-z0-9'\-]*", t))
print("total words rough:", words)
# J-STAGE page full sha
d2 = r"C:\Users\ThinkBook\Desktop\MyAIWork\_src\round020_noms\retreat_r10\probe_r10_g3"
for f in os.listdir(d2):
    if f.endswith(".bin"):
        bb=open(os.path.join(d2,f),"rb").read()
        print(f, len(bb), hashlib.sha256(bb).hexdigest())
