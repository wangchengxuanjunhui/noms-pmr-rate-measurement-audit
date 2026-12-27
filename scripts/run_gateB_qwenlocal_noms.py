# -*- coding: utf-8 -*-
"""Build a condensed Gate B v1 prompt for local Qwen 2.5 7B (backup third vendor) and call Ollama."""
import json
import time
import urllib.request
from pathlib import Path

HERE = Path(__file__).resolve().parent
STAGE3 = HERE.parent.parent.parent / "阶段3-B-职业死亡测量审计"
OUT = STAGE3 / "gateB_en_v1_qwenlocal_raw.json"

PROMPT = """You are a peer reviewer conducting a Gate B adversarial review for the Journal of Occupational Health \
(Oxford University Press / Japan Society for Occupational Health; SCIE, PubMed; JCR Q2; IF 2.8 (2025); \
Original Article limits: main text 4,000 words, structured abstract 250, Keywords 3-6, Key points 250, \
references 40, figures/tables 6; APC USD 1,250). Scope includes occupational health, large-scale \
epidemiological studies, research methodologies, and occupational health practices. The manuscript is a \
cross-sectional measurement audit of the 2023 public US National Occupational Mortality Surveillance (NOMS) \
tables. Be concrete, terse, evidence-grounded; do not invent literature, numbers or opinions. Respond in English.

MANUSCRIPT SUMMARY:
Title: Divergence between proportionate mortality ratios and age-adjusted mortality rates in US occupational \
mortality surveillance, 2023: a cross-sectional measurement audit of the National Occupational Mortality \
Surveillance system.
Data: 290 cached NOMS Worker Health Charts responses (273 JSON, 17 HTML) accessed 27 Dec 2026; 42 cause \
categories; 37 analysable causes (3 group-level + 34 leaf); 22 civilian occupation groups (802 pairs) and \
18 matched civilian industry groups (619 pairs). Excluded 022/023/037/042 (both tables empty) and 045 drug \
overdose (PMR empty, rate available: 2023 All Occupations rate 46.1, 95% CI 45.5-46.7, 76,578 deaths).
Primary definition A: PMR lower 95% CI >100 and rate lower 95% CI > All point estimate; discordant when one \
metric high and the other not. Alternatives: B strict CI (rate lower > All upper), C point estimates, D/E \
mixed, F industry reference All Occupations. Main results: occupation PMR high 224 (27.93%), rate high 143 \
(17.83%), discordant 221 (27.56%; 95% CI 24.58-30.75); PMR-only 151, rate-only 70, both 73, neither 508. \
Industry PMR high 165 (26.66%), rate high 138 (22.29%), discordant 171 (27.63%; 24.25-31.28); PMR-only 99, \
rate-only 72, both 66, neither 382. Median Spearman rho 0.255 occupation (IQR 0.130-0.506; min -0.255; max \
0.929) and 0.193 industry (IQR 0.043-0.394; min -0.605; max 0.708). Bootstrap median rho 95% CI 0.178-0.383 \
and 0.101-0.336. Top-five overlap means 1.78 and 2.14; top-ten 5.62 and 6.38. Definition B discordance 27.68% \
and 26.17%; C 40.02% and 44.75%; D 38.03% and 42.33%; E 42.27% and 42.00%; F industry 27.79%. Leaf-only \
26.63% and 26.58%. Rate CI width <50%: 51/203 (25.12%) and 64/231 (27.71%). Cause-specific deaths >=50: 33/66 \
(50.0%) occupation (020 8/22, 021 14/22, 040 11/22); industry 5/18 (27.78%). Mechanism: implied PMR-to-rate \
factor vs all-cause mortality ratio Spearman rho 0.811 occupation suicide (n=22, p=5.0e-6), 0.775 industry \
suicide (n=18, p=1.58e-4), 0.684 neoplasm, 0.596 other diseases; crude vs published age-adjusted PMR rho 0.559, \
median absolute difference 26.45 points. Closure: occupation PMR all-cause deaths 2,368,072; industry \
2,116,628; difference 251,444; occupation rate All Occupations population 166,316,260 equals sum of 22 groups; \
industry All Industries population cell 257,699,707 vs 19-group sum 166,316,253 (gap 91,383,454, not used); \
industry PMR suicide 39,335 vs rate table 38,356 (979, equals Military suicide deaths); Military all-cause \
deaths 30,238. 2020-2022 pooled year returns PMR only for 5 causes, no rate rows; 045 PMR empty all 4 years.
Limitations: aggregate data; no individual adjustment; 37 causes not independent; visible matched cells only; \
suppression; changing state coverage; no causal claims.

Answer ALL FOUR questions under headings Q1-Q4:
Q1. One-sentence contribution.
Q2. How much better than the dumbest reasonable benchmark (reporting a single PMR ranking or a single rate \
ranking), and does the main table give the comparison? Is the contribution substantive or only a data-quality \
checklist?
Q3. Does conclusion strength exceed evidence? Name sentences if yes.
Q4. Would the Journal of Occupational Health accept this kind of paper? Give clear fit / borderline / not fit.
Then list issues as P0 (must fix), P1 (major), P2 (minor); say "P0: none" if none. Give overall recommendation \
Accept / Minor revision / Major revision / Reject. End with a line exactly "P0_REMAINS: yes" or \
"P0_REMAINS: no".
"""


def main():
    p = HERE / "gateB_en_v1_prompt_qwen_local.txt"
    p.write_text(PROMPT, encoding="utf-8")
    body = {"model": "qwen2.5:7b", "prompt": PROMPT, "stream": False,
            "options": {"temperature": 0.2, "num_predict": 2500, "num_ctx": 8192}}
    req = urllib.request.Request("http://localhost:11434/api/generate",
                                 data=json.dumps(body).encode("utf-8"),
                                 headers={"Content-Type": "application/json"})
    t0 = time.time()
    try:
        with urllib.request.urlopen(req, timeout=600) as r:
            d = json.load(r)
        res = {"provider": "ollama-local", "model": "qwen2.5:7b", "ok": True,
               "elapsed_sec": round(time.time() - t0, 1), "prompt_chars": len(PROMPT),
               "finish_reason": d.get("done_reason"), "text": d.get("response", ""),
               "eval_count": d.get("eval_count")}
        OUT.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
        (STAGE3 / "gateB_en_v1_qwenlocal_text.txt").write_text(res["text"], encoding="utf-8")
        print("OK qwen local chars", len(res["text"]), "elapsed", res["elapsed_sec"])
    except Exception as e:
        res = {"provider": "ollama-local", "model": "qwen2.5:7b", "ok": False,
               "elapsed_sec": round(time.time() - t0, 1), "error": repr(e)[:300]}
        OUT.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
        print("FAIL", res)


if __name__ == "__main__":
    main()
