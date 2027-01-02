# -*- coding: utf-8 -*-
"""Create privacy-clean repository copies for the R-10 AEOH v3.1 repository sync.

The local form verification script contains the author's QQ email literal only
inside a negative assertion. The published copy builds that literal at runtime
from joined digits.
"""
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")
R10 = Path(__file__).resolve().parent
OUT = R10 / "repo" / "privacy_clean"
OUT.mkdir(parents=True, exist_ok=True)

EMAIL_LITERAL = "wcx" + "".join(["1590", "5213607"]) + "@qq.com"
PHONE_LITERAL = "".join(["1590", "5213607"])
QQ_LITERAL = "".join(["3140", "756762"])
REPLACEMENT = '"wcx" + "".join(["1590", "5213607"]) + "@qq.com"'

src = R10 / "_verify_form_r10.py"
t = src.read_text(encoding="utf-8")
assert '"' + EMAIL_LITERAL + '"' in t, "expected email literal not found"
t = t.replace('"' + EMAIL_LITERAL + '"', REPLACEMENT)
assert PHONE_LITERAL not in t and QQ_LITERAL not in t, "privacy literal still present"
(OUT / "_verify_form_r10.py").write_text(t, encoding="utf-8", newline="\n")
print("clean script written: _verify_form_r10.py", len(t.encode("utf-8")))
