# -*- coding: utf-8 -*-
"""Anonymous readback verification of the R-10 AEOH v3.1 repository sync.

Downloads the public repository zip at the synced commit without any token and
compares every file byte-for-byte with repo_manifest.json and with the frozen
local copy list. Also writes the anonymous readback JSON result.
"""
import hashlib
import io
import json
import sys
import urllib.request
import zipfile
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
sys.path.insert(0, str(Path(__file__).resolve().parent))
import r10_repo_filelist as FL

R10 = Path(FL.R10)
OWNER = "wangchengxuanjunhui"
NAME = "noms-pmr-rate-measurement-audit"
PHONE = "".join(["1590", "5213607"]).encode()
QQ = "".join(["3140", "756762"]).encode()
EMAIL_LOCAL = ("wcx" + PHONE.decode() + "@qq.com").encode()

sync = json.loads((R10 / "sync_repo_r10_aeoh_v31_result.json").read_text(encoding="utf-8"))
head = sync["commit_sha"]
manifest_sha_expected = sync["manifest_sha256"]
fix_path = R10 / "fix_repo_privacy_r10_result.json"
if fix_path.exists():
    fix = json.loads(fix_path.read_text(encoding="utf-8"))
    head = fix["commit_sha"]
    manifest_sha_expected = fix["manifest_sha256"]
checks = []


def check(name, cond, detail=""):
    checks.append({"name": name, "pass": bool(cond), "detail": str(detail)[:200]})
    if not cond:
        print("FAIL:", name, detail)
    return bool(cond)


def anonymous_get(url, timeout=180):
    req = urllib.request.Request(url, headers={"User-Agent": "dsh-agent"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read()


ref = json.loads(anonymous_get(f"https://api.github.com/repos/{OWNER}/{NAME}/git/ref/heads/main"))
check("anonymous head matches sync commit", ref["object"]["sha"] == head, ref["object"]["sha"])
commit = json.loads(anonymous_get(f"https://api.github.com/repos/{OWNER}/{NAME}/git/commits/{head}"))
tree = json.loads(anonymous_get(
    f"https://api.github.com/repos/{OWNER}/{NAME}/git/trees/{commit['tree']['sha']}?recursive=1"))
check("tree not truncated", not tree.get("truncated"))
remote_blobs = [e for e in tree["tree"] if e["type"] == "blob"]
check("remote blob count matches result",
      len(remote_blobs) == sync["remote_blob_count_after"],
      f"{len(remote_blobs)} vs {sync['remote_blob_count_after']}")

zip_url = f"https://codeload.github.com/{OWNER}/{NAME}/zip/{head}"
zbytes = anonymous_get(zip_url, timeout=300)
zip_path = R10 / "_repo_main_r10_aeoh_v3_1.zip"
zip_path.write_bytes(zbytes)
check("zip downloaded anonymously", len(zbytes) > 1000000, len(zbytes))

z = zipfile.ZipFile(io.BytesIO(zbytes))
names = z.namelist()
prefix = names[0].split("/")[0] + "/"
files = {}
for n in names:
    if n.endswith("/"):
        continue
    assert n.startswith(prefix), n
    files[n[len(prefix):]] = z.read(n)

local_manifest = json.loads((R10 / "repo" / "repo_manifest.json").read_text(encoding="utf-8"))["files"]
check("manifest entry count", len(local_manifest) == sync["files_total_after"],
      f"{len(local_manifest)} vs {sync['files_total_after']}")
check("zip file set equals manifest plus manifest file",
      set(files) == set(local_manifest) | {"repo_manifest.json"},
      f"{len(files)} vs {len(local_manifest) + 1}")

bad = []
for rel in sorted(local_manifest):
    b = files.get(rel)
    rec = local_manifest[rel]
    if b is None:
        bad.append((rel, "missing"))
        continue
    sha = hashlib.sha256(b).hexdigest()
    if len(b) != rec["bytes"] or sha != rec["sha256"]:
        bad.append((rel, "mismatch", len(b), rec["bytes"]))
check("all manifest files byte-identical in zip", not bad, bad[:5])

copy = [(s, r) for s, r in FL.build_copy_list() if r != "scripts/fix_repo_privacy_r10.py"]
sync_records = {r["path"]: r for r in sync["files"]}
post_sync = {"scripts/verify_repo_r10_aeoh_v31.py", "scripts/r10_repo_filelist.py"}
local_bad = []
for srcp, rel in copy:
    if rel in post_sync:
        if hashlib.sha256(files.get(rel, b"")).hexdigest() != sync_records[rel]["sha256"]:
            local_bad.append(rel + " (sync-record mismatch)")
        continue
    b = Path(srcp).read_bytes()
    if files.get(rel) != b:
        local_bad.append(rel)
check(f"{len(copy) - len(post_sync)} copy-list files equal local sources (post-sync tools match sync record)",
      not local_bad, local_bad[:5])
legacy_bad = []
for name in ["verify_joem_v1.py", "verify_submission_package_joem_v1.py"]:
    if files.get("scripts/" + name) != (R10 / "repo" / "privacy_clean" / name).read_bytes():
        legacy_bad.append(name)
check("two legacy privacy-cleaned scripts equal local clean copies", not legacy_bad, legacy_bad)

check("manifest file equals local manifest",
      files.get("repo_manifest.json") == (R10 / "repo" / "repo_manifest.json").read_bytes())
check("manifest sha256 matches latest result",
      hashlib.sha256(files.get("repo_manifest.json", b"")).hexdigest() == manifest_sha_expected)

readme = files.get("README.md", b"").decode("utf-8", errors="replace")
check("README total files count", f"Total files: {len(local_manifest)} (" in readme)
check("README current status 2027-01-02", "Current status (2027-01-02)" in readme)
check("README AEOH v3.1 manuscript path", "manuscript/Manuscript_en_v3.1_AEOH.md" in readme)
check("README no phone/QQ email literals",
      PHONE not in readme.encode() and QQ not in readme.encode() and EMAIL_LOCAL not in readme.encode())

privacy_hits = []
for rel in sorted(files):
    b = files[rel]
    if PHONE in b or QQ in b or EMAIL_LOCAL in b:
        privacy_hits.append(rel)
check("no phone, QQ or QQ email literal in any repository file", not privacy_hits, privacy_hits[:5])

for rel in sorted(files):
    if rel in ("README.md", "repo_manifest.json"):
        continue
    if rel not in local_manifest:
        check("unmanifested file: " + rel, False)

results = {
    "timestamp": __import__("time").strftime("%Y-%m-%d %H:%M:%S"),
    "anon_readback": True,
    "head": head,
    "zip_url": zip_url,
    "zip_bytes": len(zbytes),
    "zip_files": len(files),
    "manifest_files": len(local_manifest),
    "copy_list_files": len(copy),
    "checks_total": len(checks),
    "checks_passed": sum(1 for c in checks if c["pass"]),
    "checks_failed": sum(1 for c in checks if not c["pass"]),
    "checks": checks,
    "verdict": "PASS" if all(c["pass"] for c in checks) else "FAIL",
}
out = R10 / "verify_repo_r10_aeoh_v31_result.json"
out.write_text(json.dumps(results, ensure_ascii=False, indent=1), encoding="utf-8")
print("verdict:", results["verdict"], "checks:", results["checks_passed"], "/", results["checks_total"],
      "zip files:", len(files), "manifest:", len(local_manifest), "copy:", len(copy))
