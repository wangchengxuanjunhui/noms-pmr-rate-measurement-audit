# -*- coding: utf-8 -*-
import hashlib, json, sys
from pathlib import Path
import pymupdf
sys.stdout.reconfigure(encoding="utf-8")
ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-职业死亡测量审计")
OLD = ROOT / "joem_submission_pages_v1"
NEW = ROOT / "joem_v1_1_pages"
NEW.mkdir(parents=True, exist_ok=True)
def sha(p): return hashlib.sha256(Path(p).read_bytes()).hexdigest()
idx = {}
for name, pdf in [("appendix", ROOT/"JOEM_Appendix_SDC2_v1_1.pdf"), ("strobe", ROOT/"JOEM_STROBE_SDC1_v1_1.pdf")]:
    d = pymupdf.open(str(pdf))
    out = NEW / name; out.mkdir(exist_ok=True)
    pages = []
    for i, pg in enumerate(d, 1):
        pix = pg.get_pixmap(dpi=110)
        f = out / f"p{i:03d}.png"
        pix.save(str(f))
        oldf = OLD / name / f"p{i:03d}.png"
        same = oldf.exists() and sha(oldf) == sha(f)
        pages.append({"page": i, "png": str(f), "bytes": f.stat().st_size, "sha256": sha(f), "same_as_v1": same})
    idx[name] = {"pdf": str(pdf), "pages": len(d), "details": pages}
    d.close()
(NEW/"render_index.json").write_text(json.dumps(idx, ensure_ascii=False, indent=1), encoding="utf-8")
for k, v in idx.items():
    print(k, v["pages"], "changed:", [p["page"] for p in v["details"] if not p["same_as_v1"]], "same:", [p["page"] for p in v["details"] if p["same_as_v1"]])
