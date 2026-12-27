# -*- coding: utf-8 -*-
"""Render Gate A proof PDFs (NOMS stage 3) to PNG pages for visual inspection."""
import sys
from pathlib import Path
import pymupdf

STAGE3 = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-职业死亡测量审计")
SRC = Path(__file__).resolve().parent
OUT = STAGE3 / "gate_a_pages_v1"
OUT.mkdir(parents=True, exist_ok=True)
for label, pdf in [("main", STAGE3 / "GateA_proof_Manuscript_en_v1_JOH.pdf"),
                   ("appendix", STAGE3 / "GateA_proof_Appendix_en_v1_JOH.pdf")]:
    d = pymupdf.open(str(pdf))
    for i, page in enumerate(d, 1):
        pix = page.get_pixmap(dpi=110)
        out = OUT / f"{label}_p{i:02d}.png"
        pix.save(str(out))
        print(out.name, pix.width, pix.height)
    print(label, "pages", len(d))
    d.close()
