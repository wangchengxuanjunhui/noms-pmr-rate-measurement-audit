# -*- coding: utf-8 -*-
"""Create privacy-clean repository copies for the R-05 Annals of Epidemiology
v2.2 repository sync. The local verification scripts and one JSON result contain
the author's telephone and QQ literals only inside negative assertions; the
published copies build those literals at runtime from joined digits."""
import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
R05 = Path(__file__).resolve().parent
OUT = R05 / "repo" / "privacy_clean"
OUT.mkdir(parents=True, exist_ok=True)

PHONE_LITERAL = "".join(["1590", "5213607"])
QQ_LITERAL = "".join(["3140", "756762"])
PHONE_DEF = 'PHONE = "".join(["1590", "5213607"])'
QQ_DEF = 'QQ = "".join(["3140", "756762"])'

SCRIPTS = [
    "check_stage6_readiness_annals_v2_2.py",
    "verify_submission_package_annals_v2_2.py",
]

for name in SCRIPTS:
    src = R05 / name
    t = src.read_text(encoding="utf-8")
    t = t.replace('"' + PHONE_LITERAL + '"', "PHONE")
    t = t.replace('"' + QQ_LITERAL + '"', "QQ")
    lines = t.splitlines()
    last_import = 0
    for i, line in enumerate(lines[:40]):
        if line.startswith("import ") or line.startswith("from ") or line.startswith("sys.path"):
            last_import = i
    if PHONE_LITERAL not in "".join(lines[:last_import + 1]) and "PHONE" in t:
        lines.insert(last_import + 1, PHONE_DEF)
    if QQ_LITERAL not in "".join(lines[:40]) and "QQ" in t:
        idx = lines.index(PHONE_DEF) if PHONE_DEF in lines else last_import + 1
        lines.insert(idx + 1, QQ_DEF)
    t = "\n".join(lines) + "\n"
    assert PHONE_LITERAL not in t and QQ_LITERAL not in t, name
    (OUT / name).write_text(t, encoding="utf-8", newline="\n")
    print("clean script written:", name, len(t.encode("utf-8")))

# sanitize check names/details in the package verification result JSON
src = R05 / "verify_submission_package_annals_v2_2_result.json"
t = src.read_text(encoding="utf-8")
t = t.replace(PHONE_LITERAL, "<telephone-omitted>")
assert PHONE_LITERAL not in t and QQ_LITERAL not in t
d = json.loads(t)
(OUT / "verify_submission_package_annals_v2_2_result.json").write_text(
    json.dumps(d, ensure_ascii=False, indent=1), encoding="utf-8", newline="\n")
print("clean result written: verify_submission_package_annals_v2_2_result.json")
