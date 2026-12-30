# -*- coding: utf-8 -*-
"""Render key pages of the Annals v2.2 submission package DOCX-exported PDFs at 110 dpi."""
import os
import sys
from PIL import Image
import pymupdf

sys.stdout.reconfigure(encoding="utf-8")
LOGS = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round020_noms\retreat_r05\logs"
OUT = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round020_noms\retreat_r05\package_pages_annals_v2_2"
SPREAD = os.path.join(OUT, "spreads")
os.makedirs(SPREAD, exist_ok=True)

JOBS = [
    ("Title_Page_Annals_v2.2_2026-12-31.pdf", [1]),
    ("Cover_Letter_Annals_v2.2_2026-12-31.pdf", [1]),
    ("Highlights_Annals_v2.2_2026-12-31.pdf", [1]),
    ("Table1_Annals_v2.2.pdf", [1]),
    ("Table2_Annals_v2.2.pdf", [1]),
    ("Table3_Annals_v2.2.pdf", [1]),
    ("Supplementary_Appendix_Annals_v2.2_2026-12-31.pdf", [1, 2, 8]),
    ("Supplementary_Table_A9_Annals_v2.pdf", [1]),
    ("STROBE_checklist_en_v2.2_Annals.pdf", [1, 2, 3, 4]),
    ("Manuscript_en_v2.2_Annals.pdf", [1, 12, 13, 22]),
]
files = []
for pdf_name, pages in JOBS:
    d = pymupdf.open(os.path.join(LOGS, pdf_name))
    print(pdf_name, "pages", d.page_count)
    for pno in pages:
        pg = d[pno - 1]
        pix = pg.get_pixmap(dpi=110)
        stem = os.path.splitext(pdf_name)[0]
        p = os.path.join(OUT, f"{stem}_p{pno:02d}.png")
        pix.save(p)
        files.append(p)
        print("  ", pno, pix.width, pix.height)
    d.close()

for k in range(0, len(files), 2):
    imgs = [Image.open(f).convert("RGB") for f in files[k:k + 2]]
    h = max(im.height for im in imgs)
    w = sum(im.width for im in imgs) + 20 * (len(imgs) - 1)
    canvas = Image.new("RGB", (w, h), "white")
    x = 0
    for im in imgs:
        canvas.paste(im, (x, 0))
        x += im.width + 20
    sp = os.path.join(SPREAD, f"spread_{k + 1:02d}_{min(k + 2, len(files)):02d}.png")
    canvas.save(sp)
    print("spread", sp, canvas.size)
