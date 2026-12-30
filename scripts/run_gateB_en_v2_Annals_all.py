# -*- coding: utf-8 -*-
"""Launch the Gate B v2 first-round adversarial review calls for the rejection-handling
lane R-05 (NOMS 2023 measurement audit, Annals of Epidemiology Manuscript_en_v2_Annals.md)
in parallel across four different vendors, including one vendor not in the v1 JOEM round:
- deepseek (DeepSeek deepseek-v4-pro; main adversarial + verification)
- glmsf    (Zhipu GLM-5.3 via SiliconFlow; verification + adversarial)
- qwen     (Alibaba Qwen3.6-35B-A3B via SiliconFlow; independent adversarial, NEW vendor)
- seed     (ByteDance Seed-OSS-36B-Instruct via SiliconFlow; independent adversarial)
"""
import subprocess
import sys
from pathlib import Path

STAGE3 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-职业死亡测量审计")
SRC = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round020_noms\retreat_r05")
RUN = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\_src\round010_wrkenv\run_gateB_en_v1_JOSE_vendor.py")
SPECS = [
    ("deepseek", "deepseek", "deepseek-v4-pro", "gateB_en_v2_Annals_prompt_deepseek.txt",
     "gateB_en_v2_Annals_deepseek_raw.json", 32000, 2400),
    ("glmsf", "siliconflow", "zai-org/GLM-5.3", "gateB_en_v2_Annals_prompt_glmsf.txt",
     "gateB_en_v2_Annals_glmsf_raw.json", 32000, 2400),
    ("qwen", "siliconflow", "Qwen/Qwen3.6-35B-A3B", "gateB_en_v2_Annals_prompt_qwen.txt",
     "gateB_en_v2_Annals_qwen_raw.json", 16000, 1200),
    ("seed", "siliconflow", "ByteDance-Seed/Seed-OSS-36B-Instruct", "gateB_en_v2_Annals_prompt_seed.txt",
     "gateB_en_v2_Annals_seed_raw.json", 16000, 1200),
]
procs = []
for key, prov, model, pf, out, mt, to in SPECS:
    log = open(SRC / ("gateB_en_v2_Annals_%s_run.log" % key), "w", encoding="utf-8")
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
