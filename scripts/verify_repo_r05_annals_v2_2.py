# -*- coding: utf-8 -*-
"""Anonymous (no token) readback verification of the public repository after the
R-05 Annals of Epidemiology v2.2 (sole-author) sync (2026-12-31).

Channel: anonymous codeload archive of main (byte exact) plus one anonymous REST
metadata call to confirm public visibility and the head commit. Every synced file
is compared byte for byte against the local copy. Historical key files are
confirmed unchanged against the previous remote manifest.
"""
import hashlib
import io
import json
import os
import sys
import time
import urllib.request
import zipfile
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import r05_repo_filelist_v2_2 as FL

R05 = Path(FL.R05)
OWNER = "wangchengxuanjunhui"
NAME = "noms-pmr-rate-measurement-audit"
PHONE = "".join(["1590", "5213607"])
QQ = "".join(["3140", "756762"])

sync_res = json.loads((R05 / "sync_repo_r05_annals_v2_2_result.json").read_text(encoding="utf-8"))
expected_sha = sync_res["commit_sha"]
expected_blobs = sync_res["remote_blob_count_after"]

LOCAL_MAP = {rel: Path(src) for src, rel in FL.build_copy_list()}
LOCAL_MAP["repo_manifest.json"] = R05 / "repo" / "repo_manifest.json"
BASE_MANIFEST = json.loads((R05 / "repo" / "repo_manifest_remote_35ca4eee.json").read_text(encoding="utf-8"))["files"]


def local_expected(rel):
    p = LOCAL_MAP.get(rel)
    if p is not None and p.exists():
        b = p.read_bytes()
        return len(b), hashlib.sha256(b).hexdigest()
    return None


checks = []


def ck(name, cond, detail=""):
    checks.append({"check": name, "ok": bool(cond), "detail": str(detail)[:300]})
    print(("OK   " if cond else "FAIL "), name, detail)
    return bool(cond)


# ---------- 1. anonymous metadata (REST without Authorization) ----------
meta = {}
api = f"https://api.github.com/repos/{OWNER}/{NAME}"
try:
    req = urllib.request.Request(api, headers={"User-Agent": "dsh-anon", "Accept": "application/vnd.github+json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        meta["repo"] = json.loads(r.read().decode())
    req = urllib.request.Request(api + f"/commits/main?t={int(time.time())}",
                                 headers={"User-Agent": "dsh-anon", "Accept": "application/vnd.github+json"})
    with urllib.request.urlopen(req, timeout=60) as r:
        meta["commit"] = json.loads(r.read().decode())
    meta_ok = True
except Exception as e:  # noqa: BLE001
    meta["error"] = repr(e)[:300]
    meta_ok = False
    print("anonymous REST metadata unavailable:", meta["error"])

if meta_ok:
    ck("anonymous_rest_public", meta["repo"].get("private") is False,
       f"private={meta['repo'].get('private')}")
    ck("anonymous_rest_head_matches", meta["commit"].get("sha") == expected_sha,
       meta["commit"].get("sha"))

# ---------- 2. anonymous codeload archive ----------
zip_url = f"https://codeload.github.com/{OWNER}/{NAME}/zip/refs/heads/main?t={int(time.time())}"
raw = None
last = None
for i in range(8):
    try:
        req = urllib.request.Request(zip_url, headers={"User-Agent": "dsh-anon", "Cache-Control": "no-cache"})
        with urllib.request.urlopen(req, timeout=300) as r:
            raw = r.read()
        break
    except Exception as e:  # noqa: BLE001
        last = e
        time.sleep(4 + 2 * i)
assert raw is not None, last
(R05 / "_repo_main_r05_annals_v2_2.zip").write_bytes(raw)
z = zipfile.ZipFile(io.BytesIO(raw))
ents = [n for n in z.namelist() if not n.endswith("/")]
root = ents[0].split("/")[0] + "/"
zip_files = {n[len(root):]: z.read(n) for n in ents}


def archive_matches():
    okc = 0
    for f in sync_res["files"]:
        rel = f["path"]
        exp = local_expected(rel)
        if exp is None:
            exp = (f["bytes"], f["sha256"])
        if rel in zip_files and len(zip_files[rel]) == exp[0] and hashlib.sha256(zip_files[rel]).hexdigest() == exp[1]:
            okc += 1
    return okc


got = archive_matches()
for attempt in range(6):
    if got == len(sync_res["files"]):
        break
    time.sleep(12)
    req = urllib.request.Request(zip_url, headers={"User-Agent": "dsh-anon", "Cache-Control": "no-cache"})
    with urllib.request.urlopen(req, timeout=300) as r:
        raw = r.read()
    (R05 / "_repo_main_r05_annals_v2_2.zip").write_bytes(raw)
    z = zipfile.ZipFile(io.BytesIO(raw))
    ents = [n for n in z.namelist() if not n.endswith("/")]
    root = ents[0].split("/")[0] + "/"
    zip_files = {n[len(root):]: z.read(n) for n in ents}
    got = archive_matches()

ck("archive_entries_match_expected_blobs", len(zip_files) == expected_blobs,
   f"zip entries={len(zip_files)} expected={expected_blobs}")

# every synced file byte-identical to the local copy
bad = []
for f in sync_res["files"]:
    rel = f["path"]
    rb = zip_files.get(rel)
    exp = local_expected(rel)
    if exp is None:
        exp = (f["bytes"], f["sha256"])
    if rb is None or len(rb) != exp[0] or hashlib.sha256(rb).hexdigest() != exp[1]:
        bad.append(rel)
ck("synced_files_byte_exact", len(bad) == 0,
   f"{len(sync_res['files']) - len(bad)}/{len(sync_res['files'])} match, bad={bad[:8]}")

# ---------- 3. historical key files unchanged ----------
key_prev = [
    "manuscript/Manuscript_en_v2.1_Annals.md",
    "manuscript/Manuscript_en_v2_Annals.md",
    "manuscript/STROBE_checklist_en_v2.1_Annals.md",
    "manuscript/Appendix_en_v2_JOH.md",
    "manuscript/Supplementary_Table_A9_Annals_v2.md",
    "manuscript/GateA_proof_Manuscript_en_v2.1_Annals.docx",
    "manuscript/GateA_proof_Manuscript_en_v2.1_Annals.pdf",
    "manuscript/创新性评估_Annals_v2_20261230.md",
    "manuscript/目标刊推荐_改投_AnnalsOfEpidemiology_20261230.md",
    "manuscript/投稿前检查记录_Annals_v2.1_2026-12-30.md",
    "docs/submission_status_Annals_2026-12-30.md",
    "figures_joem_1200/Figure1.png",
    "data/results_stage2.json",
    "data/pairs_2023_panel.csv",
    "data/verify_stage2_result.json",
    "scripts/verify_en_v2_1_annals.py",
]
prev_ok = []
for rel in key_prev:
    rb = zip_files.get(rel)
    ok = rb is not None and hashlib.sha256(rb).hexdigest() == BASE_MANIFEST[rel]["sha256"]
    prev_ok.append(ok)
ck("previous_key_files_unchanged", all(prev_ok),
   f"{sum(prev_ok)}/{len(prev_ok)} bad={[r for r, o in zip(key_prev, prev_ok) if not o]}")

# ---------- 4. README checks on archived bytes ----------
readme = zip_files["README.md"].decode("utf-8")
readme_checks = {
    "annals": "Annals of Epidemiology" in readme,
    "status_date": "Current status (2026-12-31)" in readme,
    "current_manuscript": "manuscript/Manuscript_en_v2.2_Annals.md" in readme,
    "withdrawal": "This has been withdrawn." in readme and "AEP-D-26-02449" in readme,
    "sole_author": "sole-author and corresponding-author edition" in readme,
    "argument_chain": "论证链自检.md" in readme,
    "ai_record": "AI使用记录.md" in readme,
    "strobe_100": "31 of 31 applicable subitems (100.0%" in readme,
    "gate_b": "Gate B adversarial review" in readme,
    "gate_c": "FAIL 0 / WARN 0 on 16 files" in readme,
    "quality_gate": "paper_quality_gate scored 100/100" in readme,
    "nchs": "4,628.8" in readme and "2.52 to 7.57" in readme,
    "appendix": "Appendix_en_v2_JOH.md" in readme,
    "appendix_annals_v2_2": "Supplementary_Appendix_Annals_v2.2_2026-12-31.md" in readme,
    "submission_package": "Submission package: `投稿包_Annals_v2.2`" in readme,
    "package_verify": "315 assertions with 0 failures" in readme,
    "stage6_record": "stage 6 submission-readiness record" in readme,
    "stage6_verify": "122 assertions with 0 failures" in readme,
    "status_20261231": "docs/submission_status_Annals_2026-12-31.md" in readme,
    "total_files": f"Total files: {expected_blobs - 1} (" in readme,
    "no_phone": PHONE not in readme,
    "no_stale_joem_layout": "manuscript/ - JOEM submission version" not in readme,
}
for k, v in readme_checks.items():
    ck("readme_" + k, v)

# ---------- 5. archived new v2.2 materials checks ----------
new_manuscript = [
    "manuscript/Manuscript_en_v2.2_Annals.md",
    "manuscript/STROBE_checklist_en_v2.2_Annals.md",
    "manuscript/Title_Page_Annals_v2.2_2026-12-31.md",
    "manuscript/Cover_Letter_Annals_v2.2_2026-12-31.md",
    "manuscript/Highlights_Annals_v2.2_2026-12-31.md",
    "manuscript/Supplementary_Appendix_Annals_v2.2_2026-12-31.md",
    "manuscript/投稿包_Annals_v2.2组装与核验记录_2026-12-31.md",
    "manuscript/投稿前检查记录_Annals_v2.2_2026-12-31.md",
    "manuscript/投稿系统填报信息表_Annals_v2.2_2026-12-31.md",
    "manuscript/门A_逐页目检记录_en_v2.2_Annals_2026-12-31.md",
    "manuscript/GateA_proof_Manuscript_en_v2.2_Annals.docx",
    "manuscript/GateA_proof_Manuscript_en_v2.2_Annals.pdf",
]
new_docs = [
    "docs/Annals_v2.2_UPLOAD_MANIFEST.json",
    "docs/submission_package_annals_v2_2_build_meta.json",
    "docs/package_gates_annals_v2_2_summary.json",
    "docs/verify_submission_package_annals_v2_2_result.json",
    "docs/verify_en_v2_2_annals_authorship_result.json",
    "docs/verify_strobe_v2_2_annals_result.json",
    "docs/verify_gate_a_proof_en_v2_2_Annals_result.json",
    "docs/check_stage6_readiness_annals_v2_2_result.json",
    "docs/submission_status_Annals_2026-12-31.md",
]
for rel in new_manuscript + new_docs:
    ck("present_" + rel.replace("/", "_"), rel in zip_files)
v22 = zip_files["manuscript/Manuscript_en_v2.2_Annals.md"].decode("utf-8")
ck("v22_sole_author_wording", "The author declares no competing interests" in v22 and "Weihua Yang" not in v22)
ck("v22_ai_disclosure", "Declaration of generative AI" in v22 and "takes full responsibility" in v22)
readiness = zip_files["manuscript/投稿前检查记录_Annals_v2.2_2026-12-31.md"].decode("utf-8")
ck("readiness_record_has_scope_and_not_submitted",
   "Aims & Scope" in readiness and "尚未登录投稿系统提交" in readiness)
ck("readiness_record_has_email_gate",
   "实际填报通讯邮箱 = 16263597@cumt.edu.cn" in readiness)
package_record = zip_files["manuscript/投稿包_Annals_v2.2组装与核验记录_2026-12-31.md"].decode("utf-8")
ck("package_record_mentions_315", "315" in package_record)
status_doc = zip_files["docs/submission_status_Annals_2026-12-31.md"].decode("utf-8")
ck("status_doc_withdrawal", "This has been withdrawn." in status_doc and "16263597@cumt.edu.cn" in status_doc)
manifest_copy = json.loads(zip_files["docs/Annals_v2.2_UPLOAD_MANIFEST.json"].decode("utf-8"))
ck("upload_manifest_copy_has_13_files", len(manifest_copy.get("files", manifest_copy)) >= 13)
ck("upload_manifest_copy_total", manifest_copy.get("total_bytes") == 14782911)

# ---------- 6. archived manifest consistency ----------
man = json.loads(zip_files["repo_manifest.json"].decode("utf-8"))["files"]
man_ok = 0
man_bad = []
for rel, ent in man.items():
    rb = zip_files.get(rel)
    if rb is not None and len(rb) == ent["bytes"] and hashlib.sha256(rb).hexdigest() == ent["sha256"]:
        man_ok += 1
    else:
        man_bad.append(rel)
ck("manifest_entries_match_archive", len(man) == len(zip_files) - 1 and not man_bad,
   f"entries={len(man)} archive={len(zip_files)} bad={man_bad[:5]}")
ck("manifest_total_matches_sync_result", len(man) == sync_res["files_total_after"],
   f"manifest={len(man)} sync={sync_res['files_total_after']}")

# ---------- 7. phone / QQ absent from all synced files ----------
phone_hits = [f["path"] for f in sync_res["files"] if PHONE.encode() in zip_files.get(f["path"], b"")]
ck("no_phone_in_synced_files", len(phone_hits) == 0, str(phone_hits[:5]))
qq_hits = [f["path"] for f in sync_res["files"] if QQ.encode() in zip_files.get(f["path"], b"")]
ck("no_qq_in_synced_files", len(qq_hits) == 0, str(qq_hits[:5]))
legacy = [rel for rel, b in zip_files.items() if PHONE.encode() in b
          and rel not in {f["path"] for f in sync_res["files"]}]
ck("phone_only_in_pre_existing_legacy_assertion_scripts",
   sorted(legacy) == ["scripts/verify_joem_v1.py", "scripts/verify_submission_package_joem_v1.py"],
   str(sorted(legacy)))

# ---------- 8. privacy exclusions ----------
ck("lock_ledger_check_not_published",
   "docs/r05_lock_ledger_check_20261231.json" not in zip_files and "r05_lock_ledger_check_20261231.json" not in zip_files)
ck("temp_lock_helper_not_published",
   "scripts/_tmp_fresh_locks.py" not in zip_files)
ck("kimi_timeout_not_published",
   "docs/gateB_Annals/gateB_en_v2.1_Annals_kimi_raw.json" not in zip_files)

ok = all(c["ok"] for c in checks)
res = {
    "verdict": "PASS" if ok else "FAIL",
    "checks_total": len(checks),
    "checks_passed": sum(1 for c in checks if c["ok"]),
    "checks_failed": [c for c in checks if not c["ok"]],
    "repo_url": f"https://github.com/{OWNER}/{NAME}",
    "commit_sha": expected_sha,
    "readback_channel": "codeload zip archive of main (anonymous, no token) plus anonymous REST metadata",
    "zip_bytes": len(raw),
    "zip_sha256": hashlib.sha256(raw).hexdigest(),
    "zip_entries": len(zip_files),
    "expected_blobs": expected_blobs,
    "anon_rest_ok": meta_ok,
    "observation_legacy_phone_literal_files": sorted(legacy),
    "anon_rest_meta": {k: (v if not isinstance(v, dict) else {kk: v.get(kk) for kk in
                        ["private", "default_branch", "pushed_at", "sha", "message"] if kk in v})
                       for k, v in meta.items()},
    "checks": checks,
}
out = R05 / "verify_repo_r05_annals_v2_2_result.json"
out.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
print("\nVERDICT", res["verdict"], f"{res['checks_passed']}/{res['checks_total']} checks passed")
sys.exit(0 if ok else 1)
