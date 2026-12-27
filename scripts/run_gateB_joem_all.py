# -*- coding: utf-8 -*-
"""Launch Gate B JOEM v1 review calls in parallel (4 vendors): DeepSeek v4 Pro (adversarial
re-review), Zhipu glm-4-flash (verification), Kimi K2.6 via SiliconFlow (independent adversarial),
ByteDance Seed via SiliconFlow (condensed independent)."""
import subprocess
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
STAGE3 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-职业死亡测量审计")
RUN = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round020_noms\stage3\public_repo_noms\scripts\run_gateB_vendor.py")
SPECS = [
    ("deepseek", "deepseek", "deepseek-v4-pro", "gateB_joem_v1_prompt_deepseek.txt", "gateB_joem_v1_deepseek_raw.json", 32000, 1500),
    ("zhipu", "zhipu", "glm-4-flash", "gateB_joem_v1_prompt_zhipu.txt", "gateB_joem_v1_zhipu_raw.json", 8000, 600),
    ("kimi", "siliconflow", "Pro/moonshotai/Kimi-K2.6", "gateB_joem_v1_prompt_kimi.txt", "gateB_joem_v1_kimi_raw.json", 16000, 1500),
    ("seed", "siliconflow", "ByteDance-Seed/Seed-OSS-36B-Instruct", "gateB_joem_v1_prompt_seed.txt", "gateB_joem_v1_seed_raw.json", 6000, 900),
]
procs = []
for key, prov, model, pf, out, mt, to in SPECS:
    log = open(STAGE3 / (f"gateB_joem_v1_{key}_run.log"), "w", encoding="utf-8")
    err = open(STAGE3 / (f"gateB_joem_v1_{key}_run.log.err"), "w", encoding="utf-8")
    p = subprocess.Popen([sys.executable, str(RUN), prov, model, str(HERE / pf), str(STAGE3 / out), str(mt), str(to), "0.2"],
                         stdout=log, stderr=err, cwd=str(STAGE3))
    procs.append((key, p, log, err))
    print("started", key, prov, model, flush=True)
for key, p, log, err in procs:
    rc = p.wait()
    log.close()
    err.close()
    print("done", key, "rc", rc, flush=True)
