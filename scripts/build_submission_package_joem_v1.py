# -*- coding: utf-8 -*-
"""Build 投稿包_JOEM_v1 for 阶段3-B-职业死亡测量审计 (B-22, JOEM v1 submission).

Copies the frozen, already-verified JOEM submission Word/PDF set, the 1200-dpi JOEM figure
TIFFs and the v1 cover letter into the package directory, checks every source hash, verifies
copy identity and PDF page counts, and writes the machine manifest.
"""
import hashlib
import json
import shutil
import sys
from datetime import datetime
from pathlib import Path

from PIL import Image
from pypdf import PdfReader

sys.stdout.reconfigure(encoding="utf-8")

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
STAGE3 = BASE / "论文流水线" / "阶段3-B-职业死亡测量审计"
PKG = STAGE3 / "投稿包_JOEM_v1"
HERE = Path(__file__).resolve().parent
FIGDIR = STAGE3 / "figures_joem_1200"
CL_META = HERE / "cover_letter_joem_v1_meta.json"
MANIFEST = PKG / "投稿包清单_JOEM_v1.json"

EXPECTED = {
    "Manuscript_en_v1_JOEM.md": "8649d3aef9f58cf2af5d396636b4ab5c074311b2604c6245307f1b0d8713a6db",
    "Title_Page_JOEM.md": "0b225cddf0ab023949c59618a9eb3d67f1b127c7b56f49bfc2e4c75f148867c8",
    "Clinical_Relevance_JOEM.md": "c62008aca38b3684b57c2fd8192bbf5f8d00765038a5a8fc81db783628bb79b1",
    "Table1_JOEM.md": "84003f8a5687b195b563ad1524e1c07319626b410e51da259f396d0035662df4",
    "Table2_JOEM.md": "f8192f634b30dafa8f8891d3d16349b15ef01dcfb018892c71b217befdf4e550",
    "Table3_JOEM.md": "22d6945493e7b197c68735dccf1e9acc333cc71dfcb2b1f1171ec070c9e6be73",
    "Appendix_en_v1_1_JOEM.md": "f53fe8412bc2be04a4c5944df9598df4e50bc308aec5784714c8c4e0b4227525",
    "STROBE_checklist_en_v1_1_JOEM.md": "b3dec43fcd36acb611d018d1d55697fdec4f1b6f84b89bd49c9e30189b3b3a5e",
    "JOEM_Submission_Manuscript_v1.docx": "e3b2d41e21026cb62b952fab8f0d2a7170e9fbe91bb3b5ebc7a4275893d2f0cd",
    "JOEM_Submission_Manuscript_v1.pdf": "8b4727ad812d8b5016a7fab31a9d179814e6a2db602e9ac2063dd28c1a10ae31",
    "JOEM_Title_Page_v1.docx": "13d47240a34e9c1fe5f9156dd007d9a3362d25bf0f184a08ab2012361c12b7ea",
    "JOEM_Title_Page_v1.pdf": "f21e6fe6937675a20e9dc51c55bb21b0cd5c65b57af5ab7296cee22342d6f494",
    "JOEM_Clinical_Relevance_v1.docx": "caa4b24d12834962e1627d7af520ec1f21763ed6f922c4d76f7662d09ff22e18",
    "JOEM_Clinical_Relevance_v1.pdf": "daf2566029365907704d982de9eefe25cb08243413bde904ba0847addcd0a425",
    "JOEM_Table1_v1.docx": "95aaa218e4baf598eefc54afd671e61f29718dd3b97b0433162739c97636eaa4",
    "JOEM_Table1_v1.pdf": "da543a9c22d2c593be92e3dca4182e822777f03ea7d56e60a6542a61d63bb10a",
    "JOEM_Table2_v1.docx": "6763c5c1c20e348fab5c74c1f1bdb53d3e61ba9aae695de9bf145cd0513940c2",
    "JOEM_Table2_v1.pdf": "2141c65b522e311c5fff5af6a161e9d1246ab0e841d9e2c8ce65e80881fbc053",
    "JOEM_Table3_v1.docx": "5d195418af401ce9978d5cae4d7a8e3e2715d6ead97b1540817e486a26e8e570",
    "JOEM_Table3_v1.pdf": "cff4d0d373e5e658cd9a571b9a166a0301a7605098fed6777db6e7ed8afbfc3e",
    "JOEM_Appendix_SDC2_v1_1.docx": "a70310e40b88840bb8462470db8c734500889eb456fa31695afba68768fc5626",
    "JOEM_Appendix_SDC2_v1_1.pdf": "a646e1850824f53b635dc644a7d4beffe852c755029018f30704e6910a75d357",
    "JOEM_STROBE_SDC1_v1_1.docx": "d96b09561bcdc7c5f46efd8a1f8e368b057a90cc7b67a95a4d5e3d53b2f4a2ac",
    "JOEM_STROBE_SDC1_v1_1.pdf": "01947f417fd422520891542694527168d92f2f37296888d291c549bfec4a15ab",
    "Cover_Letter_JOEM_v1.docx": "2a09a90cfd83246c40edddefb5d5dccc0f4a3102cb8b22a1197a11c703b16fb6",
    "Cover_Letter_JOEM_v1.pdf": "2c54d4091c749f1409253c7af407e01920aac81642a022e976aed24f05bcc531",
    "Cover_Letter_JOEM_v1.md": "5f5cb464c20db6aecb0cedc2305acb3e7004e8b585d74ac45c3f75ac320d3571",
}

JOBM_TITLE = ("Divergence between proportionate mortality ratios and age-adjusted mortality rates in US "
              "occupational mortality surveillance, 2023: a cross-sectional measurement audit of the "
              "National Occupational Mortality Surveillance system")

COPIES = [
    ("JOEM_Submission_Manuscript_v1.docx", "Main manuscript DOCX (blinded; JOEM v1 Word submission file)"),
    ("JOEM_Submission_Manuscript_v1.pdf", "Main manuscript PDF (blinded; 12 pages; Gate A proof bytes)"),
    ("JOEM_Title_Page_v1.docx", "Title Page DOCX (separate file; not for reviewers)"),
    ("JOEM_Title_Page_v1.pdf", "Title Page PDF (1 page; separate file; not for reviewers)"),
    ("JOEM_Clinical_Relevance_v1.docx", "Clinical Relevance DOCX (separate file; 43 words)"),
    ("JOEM_Clinical_Relevance_v1.pdf", "Clinical Relevance PDF (1 page; separate file; 43 words)"),
    ("JOEM_Table1_v1.docx", "Table 1 DOCX (separate Word table)"),
    ("JOEM_Table1_v1.pdf", "Table 1 PDF (1 page)"),
    ("JOEM_Table2_v1.docx", "Table 2 DOCX (separate Word table)"),
    ("JOEM_Table2_v1.pdf", "Table 2 PDF (1 page)"),
    ("JOEM_Table3_v1.docx", "Table 3 DOCX (separate Word table; landscape)"),
    ("JOEM_Table3_v1.pdf", "Table 3 PDF (1 page; landscape)"),
    ("JOEM_Appendix_SDC2_v1_1.docx", "SDC 2 Supplementary Appendix DOCX (v1.1; Tables A1-A8)"),
    ("JOEM_Appendix_SDC2_v1_1.pdf", "SDC 2 Supplementary Appendix PDF (v1.1; 8 pages; Tables A1-A8)"),
    ("JOEM_STROBE_SDC1_v1_1.docx", "SDC 1 STROBE checklist DOCX (v1.1)"),
    ("JOEM_STROBE_SDC1_v1_1.pdf", "SDC 1 STROBE checklist PDF (v1.1; 3 pages)"),
    ("Cover_Letter_JOEM_v1.docx", "Cover letter DOCX (separate file)"),
    ("Cover_Letter_JOEM_v1.pdf", "Cover letter PDF (1 page; separate file)"),
]
PAGES_EXPECTED = {
    "JOEM_Submission_Manuscript_v1.pdf": 12,
    "JOEM_Title_Page_v1.pdf": 1,
    "JOEM_Clinical_Relevance_v1.pdf": 1,
    "JOEM_Table1_v1.pdf": 1,
    "JOEM_Table2_v1.pdf": 1,
    "JOEM_Table3_v1.pdf": 1,
    "JOEM_Appendix_SDC2_v1_1.pdf": 8,
    "JOEM_STROBE_SDC1_v1_1.pdf": 3,
    "Cover_Letter_JOEM_v1.pdf": 1,
}


def sha256(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def pdf_pages(p: Path) -> int:
    return len(PdfReader(str(p)).pages)


def main():
    for name, h in EXPECTED.items():
        p = STAGE3 / name
        if not p.exists():
            raise SystemExit("missing frozen source: %s" % name)
        if sha256(p) != h:
            raise SystemExit("frozen source changed: %s -> %s" % (name, sha256(p)))
    cl = json.loads(CL_META.read_text(encoding="utf-8"))
    assert cl["docx_sha256"] == EXPECTED["Cover_Letter_JOEM_v1.docx"]
    assert cl["pdf_sha256"] == EXPECTED["Cover_Letter_JOEM_v1.pdf"]
    assert cl["md_sha256"] == EXPECTED["Cover_Letter_JOEM_v1.md"]

    if PKG.exists():
        raise SystemExit("package directory already exists: %s" % PKG)
    PKG.mkdir(parents=True)

    items = []
    for fn, role in COPIES:
        src = STAGE3 / fn
        dst = PKG / fn
        shutil.copyfile(src, dst)
        assert sha256(src) == sha256(dst), "copy hash mismatch: %s" % fn
        e = {"file": fn, "role": role, "bytes": dst.stat().st_size, "sha256": sha256(dst)}
        if fn.endswith(".pdf"):
            pages = pdf_pages(dst)
            assert pages == PAGES_EXPECTED[fn], "page count mismatch %s: %d" % (fn, pages)
            e["pages"] = pages
        items.append(e)

    fig_meta = []
    for n in (1, 2, 3):
        for ext in ("tif", "png"):
            fn = "Figure%d.%s" % (n, ext)
            src = FIGDIR / fn
            dst = PKG / fn
            shutil.copyfile(src, dst)
            assert sha256(src) == sha256(dst), "figure copy hash mismatch: %s" % fn
            with Image.open(dst) as im:
                dpi = im.info.get("dpi")
                size = im.size
            assert dpi and abs(float(dpi[0]) - 1200) < 1 and abs(float(dpi[1]) - 1200) < 1, \
                "figure not 1200 dpi: %s %s" % (fn, dpi)
            role = ("Figure %d TIFF (JOEM upload format; 1200 dpi line art; %dx%d px)" % (n, size[0], size[1])
                    if ext == "tif" else
                    "Figure %d PNG (preview only; 1200 dpi; %dx%d px)" % (n, size[0], size[1]))
            e = {"file": fn, "role": role, "bytes": dst.stat().st_size, "sha256": sha256(dst)}
            items.append(e)
            fig_meta.append({"file": fn, "size_px": list(size),
                             "dpi": [round(float(dpi[0]), 2), round(float(dpi[1]), 2)]})

    manifest = {
        "generated": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "journal": "Journal of Occupational and Environmental Medicine (Lippincott Williams & Wilkins for the American College of Occupational and Environmental Medicine; ISSN 1076-2752, eISSN 1536-5948; SCIE/MEDLINE/Scopus)",
        "article_type": "Original Article",
        "title": JOBM_TITLE,
        "corresponding_author": "Chengxuan Wang, 16263597@cumt.edu.cn, ORCID 0009-0002-9609-2968",
        "expected_journal_self_citations": 5,
        "sources": {k: {"sha256": v} for k, v in EXPECTED.items()},
        "figures_dir": "论文流水线/阶段3-B-职业死亡测量审计/figures_joem_1200",
        "figure_dpi": 1200,
        "figure_meta": fig_meta,
        "files": items,
        "file_count": len(items),
    }
    MANIFEST.write_text(json.dumps(manifest, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"pkg": str(PKG), "file_count": len(items),
                      "pdf_pages": PAGES_EXPECTED, "figure_meta": fig_meta[:2]},
                     ensure_ascii=False, indent=2))
    return 0


if __name__ == "__main__":
    sys.exit(main())
