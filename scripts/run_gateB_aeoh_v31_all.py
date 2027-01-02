# -*- coding: utf-8 -*-
"""Run Gate B v3.1 (R-10 AEOH resubmission) three-vendor calls concurrently:
DeepSeek deepseek-v4-pro adversarial, Zhipu glm-4-flash independent verification,
local Ollama qwen2.5:3b independent third-vendor review.
Uses the prebuilt prompt files in this directory; keys read by the caller script
from ~/.dsh/.credentials.yaml and never printed."""
import hashlib
import json
import subprocess
import sys
import threading
import time
import urllib.request
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

HERE = Path(__file__).resolve().parent
CALLER = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round016_msha_notify\stage3\run_gateB_zh_v1_vendor.py")
PY = sys.executable

lock = threading.Lock()
results = {}


def log(msg):
    print(msg, flush=True)


def run_api(tag, args):
    t0 = time.time()
    try:
        p = subprocess.run([PY, str(CALLER)] + args, capture_output=True, timeout=2500)
        out = (p.stdout or b"") + (p.stderr or b"")
        try:
            txt = out.decode("utf-8")
        except UnicodeDecodeError:
            txt = out.decode("gbk", errors="replace")
        rc = p.returncode
    except Exception as e:
        txt = "EXC " + repr(e)
        rc = -1
    txt = txt + "\n[elapsed_wall %.1fs rc %s]\n" % (time.time() - t0, rc)
    (HERE / ("gateB_aeoh_v31_%s_run.log" % tag)).write_text(txt, encoding="utf-8", newline="\n")
    with lock:
        results[tag] = (rc, txt.strip()[:600])
    log("DONE %s rc %s wall %.1fs" % (tag, rc, time.time() - t0))


def run_localqwen():
    tag = "qwen_local"
    t0 = time.time()
    prompt_path = HERE / "gateB_aeoh_v31_prompt_qwen_local.txt"
    out_path = HERE / "gateB_aeoh_v31_qwen_local_raw.json"
    prompt = prompt_path.read_text(encoding="utf-8")
    sha = hashlib.sha256(prompt.encode("utf-8")).hexdigest()
    body = {
        "model": "qwen2.5:3b",
        "prompt": prompt,
        "stream": False,
        "options": {"temperature": 0.2, "num_predict": 2600, "num_ctx": 32768},
    }
    req = urllib.request.Request(
        "http://localhost:11434/api/generate",
        data=json.dumps(body).encode("utf-8"),
        headers={"Content-Type": "application/json"},
    )
    try:
        with urllib.request.urlopen(req, timeout=5400) as r:
            d = json.load(r)
        res = {
            "provider": "alibaba_local_ollama",
            "model": "qwen2.5:3b",
            "prompt_file": prompt_path.name,
            "prompt_chars": len(prompt),
            "prompt_sha256": sha,
            "ok": True,
            "elapsed_sec": round(time.time() - t0, 1),
            "prompt_eval_count": d.get("prompt_eval_count"),
            "eval_count": d.get("eval_count"),
            "finish_reason": d.get("done_reason"),
            "text": d.get("response", ""),
        }
        out_path.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
        with lock:
            results[tag] = (0, "ok chars %d %.1fs" % (len(res["text"]), res["elapsed_sec"]))
        log("DONE %s ok chars %d wall %.1fs" % (tag, len(res["text"]), time.time() - t0))
    except Exception as e:
        res = {
            "provider": "alibaba_local_ollama",
            "model": "qwen2.5:3b",
            "prompt_file": prompt_path.name,
            "prompt_chars": len(prompt),
            "prompt_sha256": sha,
            "ok": False,
            "elapsed_sec": round(time.time() - t0, 1),
            "error": repr(e)[:400],
        }
        out_path.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
        with lock:
            results[tag] = (-1, res["error"])
        log("FAIL %s %s" % (tag, res["error"]))


JOBS = [
    ("deepseek", ["deepseek", "deepseek-v4-pro",
                  str(HERE / "gateB_aeoh_v31_prompt_deepseek.txt"),
                  str(HERE / "gateB_aeoh_v31_deepseek_raw.json"), "20000", "1800", "0.2"]),
    ("zhipu", ["zhipu", "glm-4-flash",
               str(HERE / "gateB_aeoh_v31_prompt_zhipu.txt"),
               str(HERE / "gateB_aeoh_v31_zhipu_raw.json"), "12000", "1200", "0.2"]),
]

if __name__ == "__main__":
    threads = []
    for tag, args in JOBS:
        th = threading.Thread(target=run_api, args=(tag, args), daemon=False)
        th.start()
        threads.append(th)
    th = threading.Thread(target=run_localqwen, daemon=False)
    th.start()
    threads.append(th)
    for th in threads:
        th.join()
    log("ALL DONE " + json.dumps({k: v[0] for k, v in results.items()}))
