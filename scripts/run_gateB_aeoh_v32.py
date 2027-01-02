# -*- coding: utf-8 -*-
"""Gate B v3.2 confirmation re-review for R-10 AEOH submission.
Builds prompt files from frozen v3.2 manuscript + STROBE, probes available vendors,
runs concurrent independent reviews, saves raw replies and a compact digest.
No API keys are printed."""
from __future__ import annotations

import hashlib
import json
import re
import subprocess
import sys
import threading
import time
import urllib.error
import urllib.request
from datetime import datetime
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

HERE = Path(__file__).resolve().parent
STAGE3 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-职业死亡测量审计")
CALLER = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round016_msha_notify\stage3\run_gateB_zh_v1_vendor.py")
PY = sys.executable
MS_PATH = STAGE3 / "Manuscript_en_v3.2_AEOH.md"
STROBE_PATH = STAGE3 / "STROBE_checklist_en_v3.2_AEOH.md"

EXPECT_MS_SHA_PREFIX = "683f33a3"
EXPECT_STROBE_SHA_PREFIX = "64fd776e"
EXPECT_MS_BYTES = 32677
EXPECT_STROBE_BYTES = 21010


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def line_prefix(text: str) -> str:
    return "\n".join(f"L{i:03d} | {line}" for i, line in enumerate(text.splitlines(), 1))


def load_key(name: str) -> str:
    cred = Path.home() / ".dsh" / ".credentials.yaml"
    s = cred.read_text(encoding="utf-8", errors="replace")
    m = re.search(name + r":\s*(\S+)", s)
    if m:
        return m.group(1).strip('"\'')
    return ""


def probe_siliconflow():
    key = load_key("SILICONFLOW_API_KEY")
    if not key:
        return {"ok": False, "error": "missing SILICONFLOW_API_KEY"}
    out = {}
    for model in ["inclusionAI/Ling-flash-2.0", "Pro/moonshotai/Kimi-K2.6"]:
        body = {"model": model, "messages": [{"role": "user", "content": "ping"}], "max_tokens": 5}
        req = urllib.request.Request(
            "https://api.siliconflow.cn/v1/chat/completions",
            data=json.dumps(body).encode("utf-8"),
            headers={"Authorization": "Bearer " + key, "Content-Type": "application/json"},
        )
        try:
            with urllib.request.urlopen(req, timeout=40) as r:
                d = json.load(r)
            out[model] = {"ok": True, "status": r.status,
                          "text": d.get("choices", [{}])[0].get("message", {}).get("content", "")[:20]}
        except urllib.error.HTTPError as e:
            out[model] = {"ok": False, "http": e.code, "body": e.read().decode("utf-8", "replace")[:160]}
        except Exception as e:
            out[model] = {"ok": False, "error": repr(e)[:160]}
    return {"ok": any(v.get("ok") for v in out.values()), "detail": out}


def probe_ollama():
    try:
        with urllib.request.urlopen("http://localhost:11434/api/tags", timeout=8) as r:
            d = json.load(r)
        return [m.get("name") for m in d.get("models", [])]
    except Exception as e:
        return {"error": repr(e)[:120]}


def build_prompts(ms_bytes, strobe_bytes):
    ms_sha = sha256_bytes(ms_bytes)
    strobe_sha = sha256_bytes(strobe_bytes)
    assert ms_sha.startswith(EXPECT_MS_SHA_PREFIX), ms_sha
    assert strobe_sha.startswith(EXPECT_STROBE_SHA_PREFIX), strobe_sha
    assert len(ms_bytes) == EXPECT_MS_BYTES, len(ms_bytes)
    assert len(strobe_bytes) == EXPECT_STROBE_BYTES, len(strobe_bytes)
    ms_text = ms_bytes.decode("utf-8")
    strobe_text = strobe_bytes.decode("utf-8")
    ms_lines = len(ms_text.splitlines())
    strobe_lines = len(strobe_text.splitlines())
    assert ms_lines == 205, ms_lines

    journal_context = """JOURNAL CONTEXT (Archives of Environmental & Occupational Health, AEOH, Taylor & Francis; target for this resubmission; official pages read 2027-01-02):
- Journal: Archives of Environmental & Occupational Health (AEOH), Taylor & Francis, ISSN 1933-8244. Indexing: SCIE (confirmed). JCR quartile pending verification; Chinese Academy of Sciences 2025 Medicine category 4 (secondary source, pending verification); not Top. 2025 IF 1.2; 5-year IF 1.8; CiteScore 4.4 Q2. Subscription route 0 APC (open access optional).
- Acceptance rate 9%; submission to first decision mean 75 days; post-review first decision mean 204 days; acceptance to online mean 15 days (T&F official page, 2027-01-02).
- Aims & Scope quotes from the official journal page (read 2027-01-02): "Founded in 1919 as the Journal of Industrial Hygiene and later known as the Archives of Environmental Health, AEOH has been at the forefront of research connecting environmental and occupational conditions to human health. AEOH addresses timely and impactful topics such as the health effects of occupational exposures, the environmental determinants of disease, and the psychosocial factors shaping modern workplaces. The journal publishes high-quality international research across disciplines central to environmental and occupational health, including epidemiology, toxicology and occupational exposures, with discussion that places findings in the broader context of public health, policy, and sustainability."
- Instructions for authors (T&F, read 2027-01-02), hard items:
  (1) Full-Length Manuscripts no more than 4,000 words including the abstract, references excluded.
  (2) Non-structured abstract no more than 200 words.
  (3) Title no more than 75 characters.
  (4) Format-free submission; the proof is A4, 2.54 cm margins, Times New Roman 12 pt, double spacing, numbered tables, continuous line numbers.
  (5) Single-anonymized review; author affiliation and corresponding e-mail are placed on a separate Title Page.
  (6) Declarations: conflict of interest, funding, ethics approval, data sharing statement, generative AI use disclosure.
  (7) Numbered references with DOIs.
  (8) Pipeline rule: at least 3 recent AEOH self-citations (verified); here 4 (reference numbers 7, 26, 27, 28).
"""

    study_summary = f"""STUDY SUMMARY:
- Design: cross-sectional measurement audit of the publicly available aggregate 2023 tables of the US National Occupational Mortality Surveillance (NOMS) system, comparing proportionate mortality ratios (PMRs) with age-adjusted mortality rates that NOMS publishes side by side.
- Data: 290 cached NOMS query responses; 42 cause categories (37 analyzable: 3 group-level and 34 leaf); 802 occupation cause-group pairs and 619 industry cause-group pairs.
- Metrics: primary definition A (PMR lower 95% CI > 100 and rate lower 95% CI > All Occupations or All Industries point estimate) plus alternative definitions B-F; Wilson 95% CIs; rank agreement; NCHS 2023 national age-adjusted rates as external benchmark; Supplementary Tables A1-A9.
- This AEOH version (v3.2): evolved from v2.2 (Annals of Epidemiology submission, desk-rejected) through v3.0 content upgrade; v3.1 swapped the numbers and block order of Table 2 and Table 3 so in-text first-citation order is Table 1, Table 2, Table 3. Numerical evidence from v2.2 is unchanged.
- v3.1 -> v3.2 changes (wording only, zero numeric change; revise_en_v3.2_AEOH.py 21 assertions passed):
  1. Word-count definitions unified and scoped to remove the v3.1 ambiguity between 2,763 / 3,794 / 3,990 words: Introduction to Conclusions body 2,656 words (rough count) and 2,447 words (whitespace tokenization); main text before References (title through Declarations, excluding Tables and Figure legends) 2,791 words (whitespace); non-reference full text including Tables 1-3 and Figure legends but excluding References 3,799 words (whitespace) and 3,995 words (rough count, conservative upper bound). Each definition states what it includes, and all are below the 4,000-word limit, with the limit counted as Taylor & Francis specifies (references excluded).
  2. Table 2 and Figure 2 relationship clarified: Table 2 lists six illustrative pairs; Figure 2 shows five of these pairs and adds occupation assault as a complementary panel.
  3. The sum of the 21 top-level NOMS rates is now called 21 cause-specific rates, noted as an algebraic composite, not an official all-cause rate.
  4. The three 18-group industry reference values are labelled individually: Spearman 0.775, median absolute log difference 0.170, sign agreement 88.89%.
  5. Supplementary material list compressed from 78 to 55 words to keep word-count headroom; Supplementary Tables A1-A9 themselves are unchanged.
- Gate evidence (all local, 2027-01-02; manuscript frozen during checks):
  - Manuscript: Manuscript_en_v3.2_AEOH.md, {ms_lines} lines, {len(ms_bytes)} bytes, SHA-256 {ms_sha}.
  - STROBE checklist: STROBE_checklist_en_v3.2_AEOH.md, {strobe_lines} lines, {len(strobe_bytes)} bytes, SHA-256 {strobe_sha}; 34 sub-items: Reported 31, N/A 3 (6b, 14c, 16c), Partial 0, Pending 0; applicable coverage 31/31 = 100.0%; 33 line anchors verified (minimum similarity 0.406, 0 warnings).
  - Numeric reconciliation: 109 assertions, 0 failures (build_r10_v32_verify.py).
  - Gate A proof: GateA_proof_Manuscript_en_v3.2_AEOH.docx (2,876,999 bytes, SHA-256 bcb05e13...) and .pdf (578,467 bytes, SHA-256 c51a0e3c..., 21 pages, 9,522 words); verify_gate_a_proof_en_v3.2_AEOH.py 30 assertions passed; page-by-page inspection of 21 pages PASS, no blocking defect.
  - Gate C: gate_text.py on the v3.2 proof DOCX FAIL 0 / WARN 0 (49,504 characters); check_table_citations.py PASS (first-citation order [1, 2, 3], 0 ambiguous table numbers); check_correspondence_email.py PASS; check_sole_author_scie.py PASS; paper_quality_gate.py PASS 100/100 (innovation 40/40, academic 30/30, quality 30/30); writing_check passed on the v3.2 revision record.
  - Innovation self-assessment: 36/40 (>=36/40 required for resubmission).
  - Submission locks: AEOH has 0 in-progress locks; no A-lane reservation; no submission has been made.
  - Public repository (https://github.com/wangchengxuanjunhui/noms-pmr-rate-measurement-audit) current synced state is v3.1 (commit b02e5613..., 901 files, anonymous codeload read-back identical). The v3.2 wording update will be synced and anonymously read back before submission. Report it if you judge it a P0 under the target journal policy, but it is not a manuscript-text defect.
"""

    instructions_common = """INSTRUCTIONS (Gate B v3.2 confirmation re-review for the AEOH resubmission):
1. First verify the v3.1 -> v3.2 fixes against the supplied text: (a) the five word-count definitions are stated consistently and all are <=4,000 words, (b) Table 2 / Figure 2 relationship wording, (c) the 21 cause-specific rates statement says algebraic composite, not official all-cause rate, (d) the three labelled 18-group agreement metrics. Say Fixed = yes/no/partial with line evidence for each.
2. Then answer the FOUR gate questions explicitly, each in 2-4 sentences:
   Q1. Contribution in one sentence: is it supported by the evidence actually shown?
   Q2. How much stronger is it than the simplest reasonable benchmark, and does the main analysis contain the appropriate comparison?
   Q3. Do the conclusions exceed what the evidence supports (PMR and age-adjusted rate are not interchangeable; small counts, wide intervals; single-year cross-section; NOMS CPS denominator; no causal claim)?
   Q4. Would AEOH send it for review and accept its scope (occupational exposures, epidemiology, public health and policy context), and does it meet the hard requirements (<=4,000 words including abstract, references excluded; abstract <=200 words; title <=75 characters; single-anonymized; 31 references; 4 AEOH self-citations; declarations; AI disclosure)?
3. Verify internal consistency yourself: abstract numbers vs text vs Tables 1-3; word counts and character limits; keyword count; reference numbering and citation completeness; spot-check arithmetic (percentages, Wilson intervals, counts). Do not assume the authors' assertions are correct.
4. List problems explicitly as P0 (fatal: must fix before submission, e.g. wrong number, fatal overclaim, scope/format disqualifier), P1 (major, should fix), P2 (minor or optional), each citing the manuscript line L### and quoting the relevant text. If none, say none.
5. Do NOT invent literature or numbers. If something cannot be verified from the supplied text, say it is unverifiable rather than inventing a defect or a source.
6. End your answer with the following SIX-FIELD output block using these exact field names:
   Verdict: Accept / Minor revision / Major revision / Reject (before submission)
   P0 remaining: yes/no (count n)
   P1 count: n
   P2 count: n
   v3.2 fixes verification: PASS / FAIL
   Top 3 fixes: three concrete fixes, or state that no further mandatory fix is needed
"""

    structure = """Keep the whole answer under 2000 words. Required structure:
## v3.2 fixes verification
## Answers to four gate questions
## Arithmetic and internal consistency check
## AEOH format and scope check
## Problems (P0 / P1 / P2)
## Verdict (six-field block)
"""
    ms_block = f"\n--- MANUSCRIPT (English submission manuscript v3.2, AEOH; {ms_lines} lines, line-prefixed L###) ---\n\n" + line_prefix(ms_text) + "\n"
    strobe_block = f"\n--- STROBE CHECKLIST (v3.2, line-prefixed L###) ---\n\n" + line_prefix(strobe_text) + "\n"

    def make(role, include_strobe=True):
        parts = [f"ROLE ASSIGNMENT: {role}", "", journal_context, study_summary, instructions_common, structure]
        parts += [ms_block, strobe_block] if include_strobe else [ms_block]
        return "\n".join(parts)

    return {
        "deepseek": make("MAIN ADVERSARIAL REVIEWER from DeepSeek (deepseek-v4-pro). You are a strict methods and editorial reviewer; you have not seen any earlier review. Judge only from the supplied text and evidence."),
        "zhipu": make("INDEPENDENT VERIFICATION REVIEWER from Zhipu AI (glm-4-flash). Independently verify numbers, format compliance and internal consistency; you have not seen any earlier review."),
        "sf_kimi": make("INDEPENDENT NEW-VENDOR ADVERSARIAL REVIEWER from Moonshot AI (Kimi-K2.6 via SiliconFlow). You did not take part in the v3.1 review; give an independent adversarial review from the manuscript alone."),
        "sf_ling": make("INDEPENDENT NEW-VENDOR ADVERSARIAL REVIEWER from inclusionAI (Ling-flash-2.0 via SiliconFlow). You did not take part in the v3.1 review; give an independent adversarial review from the manuscript alone."),
        "qwen_local": make("INDEPENDENT THIRD-VENDOR REVIEWER from Alibaba (local Ollama qwen2.5:3b). Give an independent adversarial review from the manuscript alone; you have not seen any earlier review.", include_strobe=False),
    }


def parse_digest(text: str):
    fields = {}
    for key in ["Verdict", "P0 remaining", "P1 count", "P2 count", "v3.2 fixes verification", "Top 3 fixes"]:
        m = re.search(re.escape(key) + r"\s*[:：]\s*([^\n]+)", text)
        if m:
            fields[key] = m.group(1).strip()[:300]
    lines = []
    for ln in text.splitlines():
        s = ln.strip()
        if re.match(r"^(\*\*)?(P0|P1|P2)([- ]|\b)", s) and len(s) > 4:
            lines.append(s[:400])
    return {"fields": fields, "problem_lines": lines[:40]}


def main():
    ms_bytes = MS_PATH.read_bytes()
    strobe_bytes = STROBE_PATH.read_bytes()
    # copy-consistency check with _src copy
    src_ms = HERE / "Manuscript_en_v3.2_AEOH.md"
    src_strobe = HERE / "STROBE_checklist_en_v3.2_AEOH.md"
    copy_ok = (not src_ms.exists() or src_ms.read_bytes() == ms_bytes) and (not src_strobe.exists() or src_strobe.read_bytes() == strobe_bytes)

    prompts = build_prompts(ms_bytes, strobe_bytes)
    meta = {
        "purpose": "Gate B v3.2 confirmation re-review (R-10 AEOH resubmission)",
        "built_at": datetime.now().strftime("%Y-%m-%dT%H:%M:%S"),
        "frozen_inputs": {
            "manuscript": {"file": str(MS_PATH), "lines": len(ms_bytes.decode("utf-8").splitlines()), "bytes": len(ms_bytes), "sha256": sha256_bytes(ms_bytes)},
            "strobe": {"file": str(STROBE_PATH), "lines": len(strobe_bytes.decode("utf-8").splitlines()), "bytes": len(strobe_bytes), "sha256": sha256_bytes(strobe_bytes)},
            "stage3_vs_src_copies_identical": copy_ok,
        },
        "prompts": {},
        "probes": {},
        "calls": {},
    }
    for tag, prompt in prompts.items():
        p = HERE / f"gateB_aeoh_v32_prompt_{tag}.txt"
        p.write_bytes(prompt.encode("utf-8"))
        meta["prompts"][tag] = {"file": p.name, "chars": len(prompt), "bytes": len(prompt.encode('utf-8')), "sha256": sha256_bytes(prompt.encode("utf-8"))}
    print("PROMPTS BUILT:", {k: v["chars"] for k, v in meta["prompts"].items()}, "copies_identical=", copy_ok)

    # probes for external new vendors and local models
    sf = probe_siliconflow()
    ol = probe_ollama()
    meta["probes"]["siliconflow"] = sf
    meta["probes"]["ollama_models"] = ol
    print("SF probe:", json.dumps(sf, ensure_ascii=True)[:500])
    print("Ollama models:", ol)

    jobs = []  # (tag, kind, provider, model, include_strobe)
    jobs.append(("deepseek", "api", "deepseek", "deepseek-v4-pro", True))
    jobs.append(("zhipu", "api", "zhipu", "glm-4-flash", True))
    sf_ok = sf.get("ok")
    if sf_ok and sf["detail"].get("Pro/moonshotai/Kimi-K2.6", {}).get("ok"):
        jobs.append(("sf_kimi", "api", "siliconflow", "Pro/moonshotai/Kimi-K2.6", True))
    if sf_ok and sf["detail"].get("inclusionAI/Ling-flash-2.0", {}).get("ok"):
        jobs.append(("sf_ling", "api", "siliconflow", "inclusionAI/Ling-flash-2.0", True))
    if isinstance(ol, list):
        non_alibaba = [m for m in ol if m and not m.startswith("qwen")]
        if non_alibaba:
            meta["probes"]["ollama_non_alibaba"] = non_alibaba
    # local qwen as fourth independent line (v3.1 participant, kept only as supplementary)
    jobs.append(("qwen_local", "ollama", "alibaba_local_ollama", "qwen2.5:3b", False))

    lock = threading.Lock()
    results = {}

    def run_api(tag, provider, model):
        t0 = time.time()
        args = [provider, model, str(HERE / f"gateB_aeoh_v32_prompt_{tag}.txt"),
                str(HERE / f"gateB_aeoh_v32_{tag}_raw.json"), "20000" if tag == "deepseek" else "12000",
                "1800" if tag == "deepseek" else "1500", "0.2"]
        try:
            p = subprocess.run([PY, str(CALLER)] + args, capture_output=True, timeout=1900)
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
        (HERE / f"gateB_aeoh_v32_{tag}_run.log").write_text(txt, encoding="utf-8", newline="\n")
        with lock:
            results[tag] = (rc, time.time() - t0)
        print(f"DONE {tag} rc={rc} wall={time.time()-t0:.1f}s", flush=True)

    def run_ollama():
        tag = "qwen_local"
        t0 = time.time()
        prompt_path = HERE / "gateB_aeoh_v32_prompt_qwen_local.txt"
        out_path = HERE / "gateB_aeoh_v32_qwen_local_raw.json"
        prompt = prompt_path.read_text(encoding="utf-8")
        body = {"model": "qwen2.5:3b", "prompt": prompt, "stream": False,
                "options": {"temperature": 0.2, "num_predict": 2000, "num_ctx": 16384}}
        req = urllib.request.Request("http://localhost:11434/api/generate",
                                     data=json.dumps(body).encode("utf-8"),
                                     headers={"Content-Type": "application/json"})
        try:
            with urllib.request.urlopen(req, timeout=5400) as r:
                d = json.load(r)
            res = {"provider": "alibaba_local_ollama", "model": "qwen2.5:3b", "prompt_file": prompt_path.name,
                   "prompt_chars": len(prompt), "prompt_sha256": sha256_bytes(prompt.encode("utf-8")),
                   "ok": True, "elapsed_sec": round(time.time() - t0, 1),
                   "prompt_eval_count": d.get("prompt_eval_count"), "eval_count": d.get("eval_count"),
                   "finish_reason": d.get("done_reason"), "text": d.get("response", "")}
            out_path.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
            with lock:
                results[tag] = (0, time.time() - t0)
            print(f"DONE {tag} ok chars={len(res['text'])} wall={time.time()-t0:.1f}s", flush=True)
        except Exception as e:
            res = {"provider": "alibaba_local_ollama", "model": "qwen2.5:3b", "prompt_file": prompt_path.name,
                   "prompt_chars": len(prompt), "prompt_sha256": sha256_bytes(prompt.encode("utf-8")),
                   "ok": False, "elapsed_sec": round(time.time() - t0, 1), "error": repr(e)[:400]}
            out_path.write_text(json.dumps(res, ensure_ascii=False, indent=2), encoding="utf-8")
            with lock:
                results[tag] = (-1, time.time() - t0)
            print(f"FAIL {tag} {res['error']}", flush=True)

    threads = []
    for tag, kind, provider, model, inc in jobs:
        if kind == "api":
            th = threading.Thread(target=run_api, args=(tag, provider, model), daemon=False)
            th.start()
            threads.append(th)
        else:
            th = threading.Thread(target=run_ollama, daemon=False)
            th.start()
            threads.append(th)
    for th in threads:
        th.join()

    digest = {}
    for tag, kind, provider, model, inc in jobs:
        raw_path = HERE / f"gateB_aeoh_v32_{tag}_raw.json"
        if not raw_path.exists():
            meta["calls"][tag] = {"provider": provider, "model": model, "ok": False, "error": "raw json missing"}
            continue
        raw = json.loads(raw_path.read_text(encoding="utf-8"))
        text = raw.get("text", "") or ""
        ok = bool(raw.get("ok", bool(text)))
        meta["calls"][tag] = {"provider": provider, "model": model, "ok": ok,
                              "elapsed_sec": raw.get("elapsed_sec"), "chars": len(text),
                              "finish_reason": raw.get("finish_reason"),
                              "error": raw.get("error")}
        if text:
            digest[tag] = parse_digest(text)
    meta["completed_at"] = datetime.now().strftime("%Y-%m-%dT%H:%M:%S")
    (HERE / "gateB_aeoh_v32_meta.json").write_text(json.dumps(meta, ensure_ascii=False, indent=1), encoding="utf-8")
    (HERE / "gateB_aeoh_v32_digest.json").write_text(json.dumps(digest, ensure_ascii=False, indent=1), encoding="utf-8")
    print("\n===== DIGEST =====")
    for tag, d in digest.items():
        print(f"\n--- {tag} ---")
        for k, v in d["fields"].items():
            print(f"{k}: {v}")
        for ln in d["problem_lines"][:14]:
            print("  " + ln)


if __name__ == "__main__":
    main()
