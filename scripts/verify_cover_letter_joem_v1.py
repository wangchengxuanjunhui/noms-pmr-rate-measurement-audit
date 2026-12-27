# -*- coding: utf-8 -*-
"""Verify Cover_Letter_JOEM_v1 (md/docx/pdf) against frozen JOEM v1 sources and official JOEM text."""
import hashlib
import json
import re
import sys
from datetime import datetime
from pathlib import Path

from docx import Document

sys.stdout.reconfigure(encoding="utf-8")

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
STAGE3 = BASE / "论文流水线" / "阶段3-B-职业死亡测量审计"
SRC = Path(__file__).resolve().parent
MS = STAGE3 / "Manuscript_en_v1_JOEM.md"
STROBE = STAGE3 / "STROBE_checklist_en_v1_1_JOEM.md"
APP = STAGE3 / "Appendix_en_v1_1_JOEM.md"
TITLE_PAGE = STAGE3 / "Title_Page_JOEM.md"
CLIN = STAGE3 / "Clinical_Relevance_JOEM.md"
ABOUT = STAGE3 / "官方快照_JOEM" / "JOEM_About_the_Journal_20261227.txt"
SCOPE_REC = STAGE3 / "JOEM官方Scope与作者须知直读核验_20261227.md"
CONV_REC = STAGE3 / "JOEM转换稿v1制作与核验记录_20261227.md"
VERIFY_JSON = STAGE3 / "verify_joem_v1_result.json"
DOCX = STAGE3 / "Cover_Letter_JOEM_v1.docx"
PDF = STAGE3 / "Cover_Letter_JOEM_v1.pdf"
MD = STAGE3 / "Cover_Letter_JOEM_v1.md"
META = SRC / "cover_letter_joem_v1_meta.json"
TXT = SRC / "cover_letter_joem_v1.txt"
OUT = SRC / "verify_cover_letter_joem_v1.json"

EXPECTED = {
    "Manuscript_en_v1_JOEM.md": "8649d3aef9f58cf2af5d396636b4ab5c074311b2604c6245307f1b0d8713a6db",
    "Title_Page_JOEM.md": "0b225cddf0ab023949c59618a9eb3d67f1b127c7b56f49bfc2e4c75f148867c8",
    "Clinical_Relevance_JOEM.md": "c62008aca38b3684b57c2fd8192bbf5f8d00765038a5a8fc81db783628bb79b1",
    "Appendix_en_v1_1_JOEM.md": "f53fe8412bc2be04a4c5944df9598df4e50bc308aec5784714c8c4e0b4227525",
    "STROBE_checklist_en_v1_1_JOEM.md": "b3dec43fcd36acb611d018d1d55697fdec4f1b6f84b89bd49c9e30189b3b3a5e",
}


def sha256(p: Path) -> str:
    return hashlib.sha256(p.read_bytes()).hexdigest()


def pdf_text(p: Path) -> str:
    from pypdf import PdfReader
    r = PdfReader(str(p))
    return "\n".join((pg.extract_text() or "") for pg in r.pages)


def docx_text(p: Path) -> str:
    d = Document(str(p))
    return "\n".join(par.text for par in d.paragraphs)


def norm(s: str) -> str:
    return s.replace("\u2212", "-").replace("\u2013", "-").replace("\u2014", "-")


def main():
    meta = json.loads(META.read_text(encoding="utf-8"))
    ms_text = MS.read_text(encoding="utf-8")
    strobe_text = STROBE.read_text(encoding="utf-8")
    app_text = APP.read_text(encoding="utf-8")
    tp_text = TITLE_PAGE.read_text(encoding="utf-8")
    clin_text = CLIN.read_text(encoding="utf-8")
    about_text = ABOUT.read_text(encoding="utf-8")
    scope_text = SCOPE_REC.read_text(encoding="utf-8")
    conv_text = CONV_REC.read_text(encoding="utf-8")
    verify_text = VERIFY_JSON.read_text(encoding="utf-8")
    txt = TXT.read_text(encoding="utf-8")
    md = MD.read_text(encoding="utf-8")
    dt = docx_text(DOCX)
    pt = pdf_text(PDF)
    from pypdf import PdfReader
    pages = len(PdfReader(str(PDF)).pages)
    checks = {}

    title_line = ms_text.splitlines()[0].lstrip("# ").strip()
    pt_join = pt.replace("\n", "").replace(" ", "")
    dt_join = dt.replace("\n", "").replace(" ", "")
    checks["title_exact_in_docx"] = title_line in dt
    checks["title_exact_in_pdf"] = title_line.replace(" ", "") in pt_join
    checks["title_exact_in_txt"] = title_line in txt
    checks["title_exact_in_md"] = title_line in md
    checks["journal_named"] = "Journal of Occupational and Environmental Medicine" in dt
    checks["publisher_named"] = "Lippincott Williams & Wilkins" in dt and "American College of Occupational and Environmental Medicine" in dt
    checks["article_type_original_article"] = "Original Article" in dt
    checks["date_present"] = "27 December 2026" in dt
    checks["editor_addressed"] = "The Editor-in-Chief" in dt and "Dear Editor," in dt
    checks["strobe_mentioned"] = "STROBE" in dt
    checks["sdc1_mentioned"] = "SDC 1" in dt
    checks["sdc2_mentioned"] = "SDC 2" in dt
    checks["learning_outcomes_mentioned"] = "Learning Outcomes" in dt
    checks["clinical_relevance_mentioned"] = "Clinical Relevance" in dt
    repo = "https://github.com/wangchengxuanjunhui/noms-pmr-rate-measurement-audit"
    checks["repo_url_in_title_page"] = repo in tp_text.replace("\n", "")
    checks["repo_url_absent_from_blinded_manuscript"] = repo not in ms_text
    checks["repo_url_in_pdf"] = repo in pt_join
    checks["repo_url_in_docx"] = repo in dt
    checks["email"] = "16263597@cumt.edu.cn" in dt and "16263597@cumt.edu.cn" in pt_join
    checks["orcid"] = "0009-0002-9609-2968" in dt and "0009-0002-9609-2968" in pt_join
    checks["one_page"] = pages == 1
    checks["meta_pages_1"] = meta.get("pdf_pages") == 1
    checks["docx_hash_matches_meta"] = meta.get("docx_sha256") == sha256(DOCX)
    checks["pdf_hash_matches_meta"] = meta.get("pdf_sha256") == sha256(PDF)
    checks["md_hash_matches_meta"] = meta.get("md_sha256") == sha256(MD)
    for fn, h in EXPECTED.items():
        checks["frozen_%s_unchanged" % fn] = sha256(STAGE3 / fn) == h
    checks["no_markers"] = not any(m in dt for m in ["[TODO", "TODO", "TBD", "XXX", "待填"])
    checks["no_code_backticks"] = "`" not in dt
    checks["no_chinese_in_docx"] = not re.search(r"[\u4e00-\u9fff]", dt)
    checks["txt_equals_docx_joined"] = (
        norm(txt).replace("\n", "").replace(" ", "") == norm(dt).replace("\n", "").replace(" ", ""))

    # metrics claimed in the letter must exist in frozen sources
    checks["has_4079_words"] = "4,079 words" in dt and "4,079" in strobe_text and "4,079" in tp_text
    checks["has_133_abstract"] = "133-word" in dt and "133-word" in strobe_text and '"abstract": 133' in verify_text
    checks["has_6_keywords"] = "6 keywords" in dt and "6 keywords" in strobe_text
    checks["has_3_learning_outcomes"] = "3 Learning Outcomes" in dt and "3 Learning Outcomes" in strobe_text
    checks["has_43_clinical"] = "43-word" in dt and '"clinical_relevance": 43' in verify_text
    checks["has_3_tables"] = "3 tables" in dt and "3 main tables" in strobe_text and "3 tables" in tp_text
    checks["has_3_figures"] = "3 figures" in dt and "3 figure legends" in strobe_text and "3 figures" in tp_text
    checks["has_26_refs"] = "26 references" in dt and "26 references" in strobe_text
    checks["has_290_cached"] = "290 cached" in dt and "290 cached" in ms_text
    checks["has_37_causes"] = "37 analysable causes" in dt and "37 analysable causes" in ms_text
    checks["has_802_619"] = "802 occupation" in dt and "619 industry" in dt and "802 occupation pairs" in ms_text and "619 industry pairs" in ms_text
    checks["has_main_percentages"] = all(x in dt for x in ["27.56%", "27.63%", "0.255", "0.193", "40.02%", "44.75%"])
    checks["main_percentages_in_ms"] = all(x in ms_text for x in ["27.56%", "27.63%", "0.255", "0.193", "40.02%", "44.75%"])
    checks["has_66_33"] = "66 occupation pairs" in dt and "33 were discordant" in dt and "66 occupation pairs" in ms_text and "33 were discordant" in ms_text

    # scope wording quoted in the letter exists in the official About the Journal snapshot
    for phrase in [
        "In-depth, clinically oriented research articles and technical reports",
        "occupational and environmental medicine specialists",
        "work-related injuries and illnesses",
        "new ideas, concepts, techniques, and procedures that can be readily applied in the industrial or commercial employment setting",
    ]:
        key = "scope_phrase_" + re.sub(r"\W+", "_", phrase)[:48]
        checks[key] = phrase in dt and phrase in about_text

    # JOEM self-citations claimed in the letter: 5 JOEM articles, refs 11, 21-24, DOIs verified in manuscript
    checks["selfcite_count_claimed"] = "Five Journal of Occupational and Environmental Medicine articles" in dt
    checks["selfcite_refs_claimed"] = "references 11 and 21 to 24" in dt
    joem_dois = [
        "10.1097/JOM.0000000000002435", "10.1097/JOM.0000000000003864",
        "10.1097/JOM.0000000000003377", "10.1097/JOM.0000000000002302",
        "10.1097/JOM.0000000000003067",
    ]
    checks["selfcite_dois_in_manuscript"] = all(d in ms_text for d in joem_dois)
    ref_lines = [l for l in ms_text.splitlines() if re.match(r"^\d+\. ", l) and "J Occup Environ Med" in l]
    checks["selfcite_journal_ref_count_5"] = len(ref_lines) == 5
    checks["selfcite_names_in_letter"] = "Rayhall and Hawkins" in dt and "Shi et al." in dt
    checks["selfcite_names_in_ms"] = "Rayhall C, Hawkins D" in ms_text and "Shi Y, Hart D" in ms_text
    checks["selfcite_no_joh_refs"] = "J Occup Health" not in ms_text

    checks["single_author_named"] = "Chengxuan Wang is the sole author" in dt and "Chengxuan Wang" in tp_text
    checks["original_statement"] = "manuscript and data have not been published previously" in dt
    checks["no_other_journal_statement"] = "No similar manuscript is in press or under review elsewhere" in dt
    checks["ai_disclosure"] = "DeepSeek Harness" in dt and "DeepSeek Harness" in tp_text
    checks["ai_disclosure_title_page"] = "Use of AI" in tp_text and "AI was not an author" in tp_text
    checks["ethics_statement"] = ("Ethics approval and consent are not applicable" in dt and
                                 "no ethics approval or consent was required" in ms_text)
    checks["funding_statement"] = ("received no funding" in dt and
                                   "NONE DECLARED" in tp_text and "No funding" in tp_text)
    checks["coi_statement"] = "no competing interests" in dt and "NONE DECLARED" in tp_text
    checks["subscription_route_statement"] = ("subscription route" in dt and "does not select the open access option" in dt)
    checks["print_bw_request"] = "black and white for print" in dt and "color figures in print" in dt
    checks["permissions_statement"] = "All figures and tables are original and no permissions are required." in dt
    checks["approved_version"] = "has read and approved the submitted version" in dt
    checks["signed_date"] = "Signed: Chengxuan Wang, 27 December 2026." in dt

    # every numeric token in the letter must occur in the source corpus
    corpus = norm("\n".join([ms_text, strobe_text, app_text, tp_text, clin_text,
                             scope_text, conv_text, verify_text]))
    corpus_join = corpus.replace(" ", "").replace("\n", "")
    nums = sorted(set(re.findall(r"\d[\d,]*(?:\.\d+)?%?", norm(dt))))
    missing = [n for n in nums if n not in corpus and n not in corpus_join]
    checks["all_numbers_in_sources"] = len(missing) == 0
    checks["missing_numbers"] = missing
    failed = [k for k, v in checks.items() if v is False]
    res = {
        "generated": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "docx_sha256": sha256(DOCX),
        "pdf_sha256": sha256(PDF),
        "md_sha256": sha256(MD),
        "pdf_pages": pages,
        "total_checks": len([k for k, v in checks.items() if isinstance(v, bool)]),
        "failed": len(failed),
        "failed_items": failed,
        "all_pass": len(failed) == 0,
        "checks": checks,
    }
    OUT.write_text(json.dumps(res, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
    print(json.dumps({"total_checks": res["total_checks"], "failed": res["failed"],
                      "failed_items": failed, "all_pass": res["all_pass"],
                      "missing_numbers": missing, "numbers": nums},
                     ensure_ascii=False))
    return 0 if res["all_pass"] else 1


if __name__ == "__main__":
    sys.exit(main())
