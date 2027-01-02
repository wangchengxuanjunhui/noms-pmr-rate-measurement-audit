# -*- coding: utf-8 -*-
import json, sys
from pathlib import Path
sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
for rel in [r"论文流水线\退稿处理车道进度.md", r"论文流水线\退稿处理任务池.md"]:
    p = ROOT / rel
    t = p.read_text(encoding="utf-8")
    n = t.count("门 C 改检") + t.count("门 C 改检")
    t = t.replace("门 C 改检", "门 C 复检").replace("门 C 改检", "门 C 复检")
    p.write_text(t, encoding="utf-8")
    print(rel, "fixed", n)
st = json.loads((ROOT / r"_ops\state\paper-lane-status.json").read_text(encoding="utf-8"))
print("B mode", st["B"]["mode"], "updated", st["B"]["updated_at"], "next", st["B"]["next_check_minutes"])
prog = (ROOT / r"论文流水线\退稿处理车道进度.md").read_text(encoding="utf-8").splitlines()
print("progress lines", len(prog), "tail:", prog[-1][:80])
pool = (ROOT / r"论文流水线\退稿处理任务池.md").read_text(encoding="utf-8").splitlines()
for i, l in enumerate(pool):
    if "第十七段" in l:
        print("pool insert at line", i+1, "next line starts:", pool[i+2][:60] if i+2 < len(pool) else "END")
