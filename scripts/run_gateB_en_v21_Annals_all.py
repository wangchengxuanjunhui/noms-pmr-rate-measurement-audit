# -*- coding: utf-8 -*-
"""Launch the Gate B v2.1 re-review calls for the rejection-handling lane R-05
(NOMS 2023 measurement audit, Annals of Epidemiology Manuscript_en_v2.1_Annals.md)
in parallel across three different vendors, including TWO vendors that did NOT
participate in the v2 first round:
- deepseek (DeepSeek deepseek-v4-pro; v2 first-round participant; verification + adversarial re-review)
- kimi     (Moonshot Pro/moonshotai/Kimi-K2.6 via SiliconFlow; NEW vendor; independent adversarial)
- ling     (inclusionAI Ling-flash-2.0 via SiliconFlow; NEW vendor; quick independent verification)
"""
import subprocess
import sys
from pathlib import Path

STAGE3 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-职业死亡测量审计")
SRC = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round020_noms\retreat_r05")
RUN = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\_src\round010_wrkenv\run_gateB_en_v1_JOSE_vendor.py")
SPECS = [
    ("deepseek", "deepseek", "deepseek-v4-pro", "gateB_en_v2.1_Annals_prompt_deepseek.txt",
     "gateB_en_v2.1_Annals_deepseek_raw.json", 32000, 2400),
    ("kimi", "siliconflow", "Pro/moonshotai/Kimi-K2.6", "gateB_en_v2.1_Annals_prompt_kimi.txt",
     "gateB_en_v2.1_Annals_kimi_raw.json", 16000, 2400),
    ("ling", "siliconflow", "inclusionAI/Ling-flash-2.0", "gateB_en_v2.1_Annals_prompt_ling.txt",
     "gateB_en_v2.1_Annals_ling_raw.json", 16000, 1200),
]
procs = []
for key, prov, model, pf, out, mt, to in SPECS:
    log = open(SRC / ("gateB_en_v2.1_Annals_%s_run.log" % key), "w", encoding="utf-8")
    p = subprocess.Popen(
        [sys.executable, str(RUN), prov, model,
         str(STAGE3 / pf), str(STAGE3 / out), str(mt), str(to), "0.2"],
        stdout=log, stderr=subprocess.STDOUT, cwd=str(STAGE3))
    procs.append((key, p, log))
    print("started", key, prov, model, flush=True)
for key, p, log in procs:
    rc = p.wait()
    log.close()
    print("done", key, "rc", rc, flush=True)
print("ALL DONE", flush=True)
