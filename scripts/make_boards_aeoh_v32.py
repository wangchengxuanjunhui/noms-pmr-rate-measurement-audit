from PIL import Image
from pathlib import Path
src = Path(r"_src/round020_noms/retreat_r10/gate_a_pages_aeoh_v3_2")
out = src.parent / "gate_a_boards_aeoh_v3_2"
out.mkdir(exist_ok=True)
pages = sorted(src.glob("page_*.png"))
print(len(pages), pages[0].name, pages[-1].name)
for i in range(0, len(pages), 2):
    ims = [Image.open(p).convert("RGB") for p in pages[i:i+2]]
    w = sum(im.width for im in ims) + 10*(len(ims)-1)
    h = max(im.height for im in ims)
    board = Image.new("RGB", (w, h), "white")
    x = 0
    for im in ims:
        board.paste(im, (x, 0)); x += im.width + 10
    bp = out / f"board_{i//2+1:02d}.png"
    board.save(bp)
    print(bp.name, board.size)
