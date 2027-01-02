# -*- coding: utf-8 -*-
"""Fetch anonymous remote snapshots of the public repository at the v3.1 head
b02e56136c62b3afa795df9aec6565485e492900 before the AEOH v3.2 sync."""
import json
import sys
import urllib.request
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
R10 = Path(__file__).resolve().parent
REPO_DIR = R10 / "repo"
REPO_DIR.mkdir(exist_ok=True)
OWNER = "wangchengxuanjunhui"
NAME = "noms-pmr-rate-measurement-audit"
BASE_HEAD = "b02e56136c62b3afa795df9aec6565485e492900"


def anon_get(url, timeout=180, tries=6):
    import time
    last = None
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "dsh-agent"})
            with urllib.request.urlopen(req, timeout=timeout) as r:
                return r.read()
        except Exception as e:  # noqa: BLE001
            last = e
            time.sleep(2 + 2 * i)
    raise last


ref = json.loads(anon_get(f"https://api.github.com/repos/{OWNER}/{NAME}/git/ref/heads/main"))
head = ref["object"]["sha"]
assert head == BASE_HEAD, f"remote head changed: {head}"
commit = json.loads(anon_get(f"https://api.github.com/repos/{OWNER}/{NAME}/git/commits/{head}"))
tree = json.loads(anon_get(
    f"https://api.github.com/repos/{OWNER}/{NAME}/git/trees/{commit['tree']['sha']}?recursive=1"))
assert not tree.get("truncated")
blobs = [e for e in tree["tree"] if e["type"] == "blob"]
(REPO_DIR / "remote_tree_b02e5613.json").write_text(
    json.dumps(tree, ensure_ascii=False), encoding="utf-8")
import base64
blob_sha = {e["path"]: e["sha"] for e in blobs}


def get_blob(path):
    r = json.loads(anon_get(f"https://api.github.com/repos/{OWNER}/{NAME}/git/blobs/{blob_sha[path]}"))
    return base64.b64decode(r["content"])


manifest_b = get_blob("repo_manifest.json")
man = json.loads(manifest_b)
assert len(man["files"]) == 900, len(man["files"])
(REPO_DIR / "repo_manifest_remote_b02e5613.json").write_text(
    json.dumps(man, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
readme_b = get_blob("README.md")
(REPO_DIR / "README_remote_b02e5613.md").write_bytes(readme_b)
out = {
    "ok": True,
    "head": head,
    "blobs": len(blobs),
    "manifest_files": len(man["files"]),
    "readme_bytes": len(readme_b),
    "readme_sha256": __import__("hashlib").sha256(readme_b).hexdigest(),
}
(R10 / "prep_repo_r10_aeoh_v32_result.json").write_text(
    json.dumps(out, ensure_ascii=False, indent=1), encoding="utf-8")
print(json.dumps(out, ensure_ascii=False))
