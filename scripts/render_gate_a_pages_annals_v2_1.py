# -*- coding: utf-8 -*-
"""Render Annals v2.1 Gate A proof pages at 110 dpi and build 2-page spreads."""
import os
import sys
from PIL import Image
import pymupdf

sys.stdout.reconfigure(encoding="utf-8")
ROOT = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-职业死亡测量审计"
PDF = os.path.join(ROOT, "GateA_proof_Manuscript_en_v2.1_Annals.pdf")
OUT = r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\_src\round020_noms\retreat_r05\gate_a_pages_annals_v2_1"
SPREAD = os.path.join(OUT, "spreads")
os.makedirs(SPREAD, exist_ok=True)

d = pymupdf.open(PDF)
files = []
for i, pg in enumerate(d, 1):
    pix = pg.get_pixmap(dpi=110)
    p = os.path.join(OUT, f"page_{i:02d}.png")
    pix.save(p)
    files.append(p)
    print(i, round(pg.rect.width, 1), round(pg.rect.height, 1), pix.width, pix.height)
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
