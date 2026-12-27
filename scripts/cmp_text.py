import pymupdf, sys
sys.stdout.reconfigure(encoding="utf-8")
from pathlib import Path
R = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork\论文流水线\阶段3-B-职业死亡测量审计")
for old, new in [("JOEM_Appendix_SDC2_v1.pdf","JOEM_Appendix_SDC2_v1_1.pdf"),("JOEM_STROBE_SDC1_v1.pdf","JOEM_STROBE_SDC1_v1_1.pdf")]:
    a = pymupdf.open(str(R/old)); b = pymupdf.open(str(R/new))
    for i in range(len(a)):
        ta = a[i].get_text(); tb = b[i].get_text()
        print(new, "page", i+1, "text_equal", ta==tb, "len", len(ta), len(tb))
        if ta != tb:
            la = ta.splitlines(); lb = tb.splitlines()
            for x,y in zip(la,lb):
                if x!=y:
                    print("  OLD:", x[:160]); print("  NEW:", y[:160]); break
