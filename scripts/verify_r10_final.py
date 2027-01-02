# -*- coding: utf-8 -*-
import sys, io, os, json, hashlib
sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding="utf-8", errors="replace")
root = r"C:\Users\ThinkBook\Desktop\MyAIWork"
fn = "目标刊推荐_改投_R-10_三问终选定刊_AEOH_20270102.md"
for p in [os.path.join(root,"_src","round020_noms","retreat_r10",fn), os.path.join(root,"论文流水线","阶段3-B-职业死亡测量审计",fn)]:
    b=open(p,"rb").read(); print("DOC", len(b), hashlib.sha256(b).hexdigest()[:16], p.split("\\")[-2])
tp=open(os.path.join(root,"论文流水线","退稿处理任务池.md"),encoding="utf-8").read().splitlines()
print("taskpool lines", len(tp)); print("R10 last status:", [l[:120] for l in tp if "三问终选定刊完成" in l])
pg=open(os.path.join(root,"论文流水线","退稿处理车道进度.md"),encoding="utf-8").read().strip().splitlines()
print("progress lines", len(pg)); print("progress tail:", pg[-1][:160])
st=json.load(open(os.path.join(root,"_ops","state","paper-lane-status.json"),encoding="utf-8")); print("STATE B:", json.dumps(st["B"],ensure_ascii=False)[:300])
reg=open(os.path.join(root,"期刊登记表.md"),encoding="utf-8").read().splitlines(); print("reg tail:", reg[-1][:160])
