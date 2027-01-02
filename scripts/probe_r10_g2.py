# -*- coding: utf-8 -*-
import json, os, io, sys, re
root = r"C:\Users\ThinkBook\Desktop\MyAIWork"
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
locks = json.load(open(os.path.join(root, "_ops", "submission-locks.json"), encoding="utf-8"))
raw = locks.get("locks") if isinstance(locks, dict) else locks
if isinstance(raw, dict):
    lst = []
    for k, v in raw.items():
        if isinstance(v, dict):
            v = dict(v); v.setdefault("_key", k); lst.append(v)
else:
    lst = raw
print("lock top keys:", list(locks.keys())[:8], "n=", len(lst), "updated=", locks.get("updated"))
print("sample:", json.dumps(lst[0], ensure_ascii=False)[:260])
cands = ["Health Science Reports", "BMJ Public Health", "Environmental Health Insights", "SAGE Open Medicine",
         "Preventive Medicine Reports", "Clinical Epidemiology and Global Health", "Public Health in Practice",
         "Dialogues in Health", "Journal of Public Health Research", "Osong Public Health",
         "Journal of Occupational Rehabilitation", "Archives of Environmental & Occupational Health",
         "Annals of Agricultural and Environmental Medicine", "Journal of Epidemiology"]
for c in cands:
    hits = [x for x in lst if c.lower() in json.dumps(x, ensure_ascii=False).lower()]
    print("%-45s hits=%d %s" % (c, len(hits), [(h.get("state"), h.get("outlet"), h.get("ref")) for h in hits][:3]))
print("=== registry/pool grep ===")
for fn in [os.path.join(root, "期刊登记表.md"), os.path.join(root, "论文流水线", "期刊候选池.md")]:
    txt = open(fn, encoding="utf-8", errors="replace").read().splitlines()
    print("##", os.path.basename(fn), len(txt), "lines")
    for c in cands:
        hit = [l for l in txt if c.lower() in l.lower()]
        if hit:
            for l in hit[:2]:
                print("  ", c, "->", l[:220])
print("=== mail underst latest ===")
mp = os.path.join(root, "_ops", "state", "mail-understanding.jsonl")
ml = open(mp, encoding="utf-8", errors="replace").read().strip().splitlines()
print("n=", len(ml))
for l in ml[-3:]:
    try:
        d = json.loads(l)
        print("  ", d.get("ts") or d.get("time"), d.get("category"), (d.get("subject") or "")[:90])
    except Exception as e:
        print("  raw:", l[:160])
