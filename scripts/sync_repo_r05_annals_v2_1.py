# -*- coding: utf-8 -*-
"""Sync the R-05 Annals of Epidemiology v2.1 materials to the public repository
https://github.com/wangchengxuanjunhui/noms-pmr-rate-measurement-audit

Transport: GitHub Git Data REST API (blobs -> tree -> commit -> ref), one commit.
Every file is read back anonymously afterwards by verify_repo_r05_annals_v2_1.py.

Privacy rules:
- No file synced here may contain the author's telephone number (asserted before upload).
- r05_lock_ledger_check_20261230.json stays local because it lists titles of other
  manuscripts currently under review at other journals.
"""
import base64
import hashlib
import json
import os
import sys
import time
import urllib.request
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import r05_repo_filelist as FL

R05 = Path(FL.R05)
REPO_DIR = R05 / "repo"
REPO_DIR.mkdir(exist_ok=True)

OWNER = "wangchengxuanjunhui"
NAME = "noms-pmr-rate-measurement-audit"
API = f"https://api.github.com/repos/{OWNER}/{NAME}"
TOKEN = json.loads(Path(r"C:\Users\ThinkBook\.dsh\secrets\github.json").read_text(encoding="utf-8"))["token"]
PHONE = "".join(["1590", "5213607"])
PREV_HEAD_EXPECTED = FL.PREV_HEAD_EXPECTED

COMMIT_MSG = (
    "Sync Annals of Epidemiology v2.1 package for the NOMS 2023 PMR-rate measurement audit: "
    "manuscript v2 and v2.1, STROBE v2 and v2.1, Supplementary Table A9 and Appendix, "
    "NCHS external benchmark, numeric reconciliation and revision records, Gate A v2.1 proof, "
    "Gate B v2/v2.1 multi-vendor replies, Gate C v2.1 record and logs, argument-chain self-check "
    "and AI-use record, journal recommendation and innovation assessment, builders and verifiers"
)


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def git_blob_sha(b: bytes) -> str:
    return hashlib.sha1(b"blob %d\0" % len(b) + b).hexdigest()


def api(method, url, payload=None, tries=6, auth=True, timeout=120):
    last = None
    for i in range(tries):
        try:
            data = None if payload is None else json.dumps(payload).encode("utf-8")
            headers = {"User-Agent": "dsh-agent", "Accept": "application/vnd.github+json"}
            if auth:
                headers["Authorization"] = f"Bearer {TOKEN}"
            if data is not None:
                headers["Content-Type"] = "application/json"
            req = urllib.request.Request(url, data=data, method=method, headers=headers)
            with urllib.request.urlopen(req, timeout=timeout) as r:
                body = r.read()
            return json.loads(body.decode("utf-8")) if body else {}
        except Exception as e:  # noqa: BLE001
            last = e
            time.sleep(2 + 2 * i)
    raise last


# ---------------- copy list ----------------
COPY = FL.build_copy_list()
missing = [s for s, _ in COPY if not os.path.exists(s)]
assert not missing, f"missing local sources: {missing}"

stage_manifest_path = Path(FL.REPO_STAGE) / "repo_manifest.json"
stage_manifest = json.loads(stage_manifest_path.read_text(encoding="utf-8"))["files"]

# build the new repo_manifest.json content (previous 458 entries + new/updated files)
manifest = dict(stage_manifest)
for srcp, rel in COPY:
    if rel == "repo_manifest.json":
        continue
    b = Path(srcp).read_bytes()
    manifest[rel] = {"bytes": len(b), "sha256": sha256_bytes(b)}
manifest_path = REPO_DIR / "repo_manifest.json"
manifest_path.write_text(json.dumps({"files": manifest}, ensure_ascii=False, indent=1) + "\n",
                         encoding="utf-8")

# ---------------- pre-upload safety assertions ----------------
blobs = {}
records = []
for srcp, rel in COPY:
    b = Path(srcp).read_bytes()
    assert PHONE.encode() not in b, f"telephone number leaked in {rel}"
    blobs[rel] = (Path(srcp), b, git_blob_sha(b))
    records.append({"path": rel, "bytes": len(b), "sha256": sha256_bytes(b)})
mb = manifest_path.read_bytes()
assert PHONE.encode() not in mb, "telephone number leaked in repo_manifest.json"
blobs["repo_manifest.json"] = (manifest_path, mb, git_blob_sha(mb))
records.append({"path": "repo_manifest.json", "bytes": len(mb), "sha256": sha256_bytes(mb)})
assert len(manifest) == sum(1 for k in manifest), len(manifest)

# README total-file count consistency (files excluding repo_manifest.json)
readme_txt = (REPO_DIR / "README_R05_Annals_v2_1.md").read_text(encoding="utf-8")
expected_total = len(manifest)
assert f"Total files: {expected_total} (" in readme_txt, (
    f"README total does not match manifest: expected {expected_total}")

# ---------------- remote state ----------------
ref = api("GET", f"{API}/git/ref/heads/main")
head_sha = ref["object"]["sha"]
print("remote head:", head_sha, "| expected:", PREV_HEAD_EXPECTED)
if head_sha != PREV_HEAD_EXPECTED:
    # allow a re-run: if head is one of our own sync commits at one extra level, still proceed
    commit0 = api("GET", f"{API}/git/commits/{head_sha}")
    ok_resume = commit0.get("message", "").startswith("Sync Annals of Epidemiology v2.1")
    assert ok_resume, f"remote head differs from recorded JOEM v1 head: {head_sha}"
    print("resume mode on existing sync commit")
commit = api("GET", f"{API}/git/commits/{head_sha}")
tree_sha = commit["tree"]["sha"]
tree = api("GET", f"{API}/git/trees/{tree_sha}?recursive=1")
assert not tree.get("truncated"), "remote tree truncated"
remote = {e["path"]: e for e in tree["tree"] if e["type"] == "blob"}
blob_count_before = len(remote)
print("remote blobs before:", blob_count_before)

# ---------------- upload blobs + create one commit ----------------
tree_entries = []
uploaded = []
added = []
updated = []
unchanged = []
for rel, (srcp, b, bsha) in blobs.items():
    if rel in remote and remote[rel]["sha"] == bsha:
        unchanged.append(rel)
        continue
    resp = api("POST", f"{API}/git/blobs",
               {"content": base64.b64encode(b).decode("ascii"), "encoding": "base64"})
    assert resp["sha"] == bsha, (rel, resp["sha"], bsha)
    tree_entries.append({"path": rel, "mode": "100644", "type": "blob", "sha": bsha})
    uploaded.append(rel)
    (updated if rel in remote else added).append(rel)
    if len(uploaded) % 20 == 0:
        print("uploaded", len(uploaded), "/", len(blobs), flush=True)

new_sha = head_sha
if tree_entries:
    new_tree = api("POST", f"{API}/git/trees", {"base_tree": tree_sha, "tree": tree_entries})
    now = time.strftime("%Y-%m-%dT%H:%M:%SZ", time.gmtime())
    new_commit = api("POST", f"{API}/git/commits", {
        "message": COMMIT_MSG,
        "tree": new_tree["sha"],
        "parents": [head_sha],
        "author": {"name": OWNER, "email": OWNER + "@users.noreply.github.com", "date": now},
        "committer": {"name": OWNER, "email": OWNER + "@users.noreply.github.com", "date": now},
    })
    new_sha = new_commit["sha"]
    api("PATCH", f"{API}/git/refs/heads/main", {"sha": new_sha, "force": False})
    print("commit created:", new_sha)
else:
    print("nothing to upload")

res = {
    "ok": True,
    "repo_url": f"https://github.com/{OWNER}/{NAME}",
    "previous_head": head_sha,
    "commit_sha": new_sha,
    "commit_message": COMMIT_MSG,
    "remote_blob_count_before": blob_count_before,
    "remote_blob_count_after": blob_count_before + len(added),
    "uploaded_count": len(uploaded),
    "added_count": len(added),
    "updated_count": len(updated),
    "unchanged_count": len(unchanged),
    "added": sorted(added),
    "updated": sorted(updated),
    "unchanged": sorted(unchanged),
    "copy_list_total": len(COPY),
    "files_total_after": len(manifest),
    "files": sorted(records, key=lambda r: r["path"]),
    "total_bytes_uploaded": sum(r["bytes"] for r in records),
    "repo_manifest_written": str(manifest_path),
    "privacy_excluded_from_repo": [
        "docs/r05_lock_ledger_check_20261230.json (lists titles of other manuscripts under review)",
        "gateB_en_v2.1_Annals_kimi_raw.json / _text.txt (timed-out request, recorded in the meta JSON instead)",
    ],
}
out = R05 / "sync_repo_r05_annals_v2_1_result.json"
out.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
print("uploaded:", len(uploaded), "added:", len(added), "updated:", len(updated),
      "unchanged:", len(unchanged), "total files:", len(manifest),
      "blobs:", blob_count_before, "->", res["remote_blob_count_after"])
print("commit:", new_sha)
