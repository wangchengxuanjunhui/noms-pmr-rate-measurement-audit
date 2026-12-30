# -*- coding: utf-8 -*-
"""Create the v2.2 companion sources for the R-05 Annals of Epidemiology submission package (2026-12-31).

Creates (does not modify v2.1 originals):
  - 阶段3-B-职业死亡测量审计/Supplementary_Appendix_Annals_v2.2_2026-12-31.md
      identical to the v2.1 appendix except the header manuscript pointer and date (2 replacements)
  - 阶段3-B-职业死亡测量审计/Highlights_Annals_v2.2_2026-12-31.md
      identical content to the v2.1 Highlights (scientific content unchanged)
"""
import hashlib
import json
import sys
from pathlib import Path

sys.stdout.reconfigure(encoding="utf-8")

WS = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
ROOT = WS / "论文流水线"
S3 = ROOT / "阶段3-B-职业死亡测量审计"
R05 = ROOT / "_src" / "round020_noms" / "retreat_r05"

APX_V21 = S3 / "Supplementary_Appendix_Annals_v2.1_2026-12-30.md"
APX_V22 = S3 / "Supplementary_Appendix_Annals_v2.2_2026-12-31.md"
HL_V21 = S3 / "Highlights_Annals_v2.1_2026-12-30.md"
HL_V22 = S3 / "Highlights_Annals_v2.2_2026-12-31.md"


def sha(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


assert sha(APX_V21) == "0a22d236c58a55e64a09139cd08c8fb9787a03913b266c6d22dd58ec12208171", sha(APX_V21)
assert sha(HL_V21) == "31ed2e2d83cbb56132c74ff32b4cfff3cab8a474d8254bb3b15fd926d5519bcd", sha(HL_V21)
hl_old_sha = sha(HL_V21)
hl_text = HL_V21.read_text(encoding="utf-8")

# ---- appendix v2.2: only header pointer + date
apx = APX_V21.read_text(encoding="utf-8")
assert apx.count("Manuscript_en_v2.1_Annals.md") == 1
assert apx.count("**Date:** 30 December 2026") == 1
apx_new = apx.replace("Manuscript_en_v2.1_Annals.md", "Manuscript_en_v2.2_Annals.md")
apx_new = apx_new.replace("**Date:** 30 December 2026", "**Date:** 31 December 2026")
lines_old = apx.splitlines()
lines_new = apx_new.splitlines()
assert len(lines_old) == len(lines_new) == 297
diffs = [(i + 1, a, b) for i, (a, b) in enumerate(zip(lines_old, lines_new)) if a != b]
assert len(diffs) == 1 and diffs[0][0] == 5, diffs
APX_V22.write_text(apx_new, encoding="utf-8", newline="\n")

# ---- highlights v2.2: identical content, new date-stamped filename
assert HL_V22.name != HL_V21.name
HL_V22.write_text(hl_text, encoding="utf-8", newline="\n")

res = {
    "generated": "2026-12-31",
    "appendix": {
        "source": APX_V21.name, "source_sha256": sha(APX_V21),
        "output": APX_V22.name, "bytes": APX_V22.stat().st_size,
        "lines": len(APX_V22.read_text(encoding="utf-8").splitlines()),
        "sha256": sha(APX_V22),
        "changed_lines": [{"line": n, "old": a[:120], "new": b[:120]} for n, a, b in diffs],
        "replacements": 2,
    },
    "highlights": {
        "source": HL_V21.name, "source_sha256": hl_old_sha,
        "output": HL_V22.name, "bytes": HL_V22.stat().st_size,
        "lines": len(HL_V22.read_text(encoding="utf-8").splitlines()),
        "sha256": sha(HL_V22),
        "identical_content": True,
    },
}
out = R05 / "make_r05_v2_2_package_sources_result.json"
out.write_text(json.dumps(res, ensure_ascii=False, indent=1) + "\n", encoding="utf-8")
print(json.dumps(res, ensure_ascii=False, indent=1))
