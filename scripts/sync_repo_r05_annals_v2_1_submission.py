# -*- coding: utf-8 -*-
"""Sync the R-05 Annals of Epidemiology v2.1 submission package, Supplementary
Appendix, stage 6 submission-readiness record and related verification files to
https://github.com/wangchengxuanjunhui/noms-pmr-rate-measurement-audit.

Transport: GitHub Git Data REST API (blobs -> tree -> commit -> ref), one commit.
Every file is read back anonymously afterwards by
verify_repo_r05_annals_v2_1_submission.py.

Privacy rules:
- No synced file may contain the author's telephone number (asserted before upload).
- r05_lock_ledger_check_20261230.json and _tmp_fresh_locks.py stay local because
  the lock ledger snapshot lists titles of other manuscripts under review.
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
import r05_repo_filelist_submission as FL

R05 = Path(FL.R05)
REPO_DIR = R05 / "repo"
REPO_DIR.mkdir(exist_ok=True)

OWNER = "wangchengxuanjunhui"
NAME = "noms-pmr-rate-measurement-audit"
API = f"https://api.github.com/repos/{OWNER}/{NAME}"
TOKEN = json.loads(Path(r"C:\Users\ThinkBook\.dsh\secrets\github.json").read_text(encoding="utf-8"))["token"]
PHONE = "".join(["1590", "5213607"])
BASE_HEAD_EXPECTED = "3112e3d50d124762df7d77c2e7a6f11b34302bd6"

COMMIT_MSG = (
    "Sync Annals of Epidemiology v2.1 submission package and stage 6 readiness "
    "record for the NOMS 2023 PMR-rate measurement audit: submission title page, "
    "cover letter, highlights, Supplementary Appendix source, package assembly and "
    "readiness records, package verification results, new gate logs and builders"
)


def sha256_bytes(b: bytes) -> str:
    return hashlib.sha256(b).hexdigest()


def git_blob_sha(b: bytes) -> str:
    return hashlib.sha1(b"blob %d\0" % len(b) + b).hexdigest()


def api(method, url, payload=None, tries=6, timeout=120):
    last = None
    for i in range(tries):
        try:
            data = None if payload is None else json.dumps(payload).encode("utf-8")
            headers = {"User-Agent": "dsh-agent", "Accept": "application/vnd.github+json",
                       "Authorization": f"Bearer {TOKEN}"}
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


# ---------------- copy list and manifest ----------------
COPY = FL.build_copy_list()
copy_paths = [rel for _, rel in COPY]
assert len(copy_paths) == len(set(copy_paths)), "duplicate paths in copy list"
missing = [s for s, _ in COPY if not os.path.exists(s)]
assert not missing, f"missing local sources: {missing}"

base_manifest_path = REPO_DIR / "repo_manifest_before_submission.json"
base_manifest = json.loads(base_manifest_path.read_text(encoding="utf-8"))["files"]
assert len(base_manifest) == 626, f"unexpected base manifest size: {len(base_manifest)}"

manifest = dict(base_manifest)
records = []
for srcp, rel in COPY:
    b = Path(srcp).read_bytes()
    assert PHONE.encode() not in b, f"telephone number leaked in {rel}"
    manifest[rel] = {"bytes": len(b), "sha256": sha256_bytes(b)}
    records.append({"path": rel, "bytes": len(b), "sha256": sha256_bytes(b)})

manifest_path = REPO_DIR / "repo_manifest.json"
manifest_path.write_text(json.dumps({"files": manifest}, ensure_ascii=False, indent=1) + "\n",
                         encoding="utf-8")
mb = manifest_path.read_bytes()
assert PHONE.encode() not in mb, "telephone number leaked in repo_manifest.json"
manifest_record = {"path": "repo_manifest.json", "bytes": len(mb), "sha256": sha256_bytes(mb)}

# README total-file count consistency (files excluding repo_manifest.json)
readme_txt = (REPO_DIR / "README_R05_Annals_v2_1_submission.md").read_text(encoding="utf-8")
expected_total = len(manifest)
assert f"Total files: {expected_total} (" in readme_txt, (
    f"README total does not match manifest: expected {expected_total}")

# ---------------- remote state ----------------
ref = api("GET", f"{API}/git/ref/heads/main")
head_sha = ref["object"]["sha"]
print("remote head:", head_sha, "| base expected:", BASE_HEAD_EXPECTED)
commit = api("GET", f"{API}/git/commits/{head_sha}")
if head_sha != BASE_HEAD_EXPECTED:
    ok_resume = commit.get("message", "").startswith("Sync Annals of Epidemiology v2.1 submission package")
    assert ok_resume, f"remote head differs from recorded base head: {head_sha}"
    print("resume mode on existing submission-package sync commit")
tree_sha = commit["tree"]["sha"]
tree = api("GET", f"{API}/git/trees/{tree_sha}?recursive=1")
assert not tree.get("truncated"), "remote tree truncated"
remote = {e["path"]: e for e in tree["tree"] if e["type"] == "blob"}
blob_count_before = len(remote)
print("remote blobs before:", blob_count_before)

# ---------------- upload blobs + create one commit ----------------
blobs = {}
for srcp, rel in COPY:
    b = Path(srcp).read_bytes()
    blobs[rel] = (srcp, b, git_blob_sha(b))
blobs["repo_manifest.json"] = (manifest_path, mb, git_blob_sha(mb))

tree_entries = []
uploaded = []
added = []
updated = []
unchanged = []
for rel in sorted(blobs):
    srcp, b, bsha = blobs[rel]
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
    "unchanged_count_sample": sorted(unchanged)[:10],
    "copy_list_total": len(COPY),
    "files_total_after": len(manifest),
    "base_manifest_files": len(base_manifest),
    "files": sorted(records + [manifest_record], key=lambda r: r["path"]),
    "total_bytes_in_copy_list": sum(r["bytes"] for r in records),
    "manifest_bytes": len(mb),
    "manifest_sha256": sha256_bytes(mb),
    "repo_manifest_written": str(manifest_path),
    "privacy_excluded_from_repo": [
        "docs/r05_lock_ledger_check_20261230.json (lists titles of other manuscripts under review)",
        "scripts/_tmp_fresh_locks.py (temporary lock-scan helper, superseded by recorded snapshot)",
        "docs/gateB_Annals/gateB_en_v2.1_Annals_kimi_raw.json / _text.txt (timed-out request, recorded in the meta JSON instead)",
    ],
}
out = R05 / "sync_repo_r05_annals_v2_1_submission_result.json"
out.write_text(json.dumps(res, ensure_ascii=False, indent=1), encoding="utf-8")
print("uploaded:", len(uploaded), "added:", len(added), "updated:", len(updated),
      "unchanged:", len(unchanged), "total files:", len(manifest),
      "blobs:", blob_count_before, "->", res["remote_blob_count_after"])
print("commit:", new_sha)
