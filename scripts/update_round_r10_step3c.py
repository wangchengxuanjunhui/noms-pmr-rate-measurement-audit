# -*- coding: utf-8 -*-
import hashlib
import json
import shutil
from datetime import datetime
from pathlib import Path

BASE = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
D3 = BASE / "论文流水线" / "阶段3-B-职业死亡测量审计"
SRC = BASE / "_src" / "round020_noms" / "retreat_r10"
PROG = BASE / "论文流水线" / "退稿处理车道进度.md"
STATUS = BASE / "_ops" / "state" / "paper-lane-status.json"
NOW = datetime.now()
TS = NOW.strftime("%Y-%m-%d %H:%M")
ISO = NOW.strftime("%Y-%m-%dT%H:%M:%S")


def sha(p):
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


record = "AEOH_v3.0_模板重排记录_20270102.md"
# sync record and build evidence into _src retreat_r10
for name in [record, "build_gate_a_proof_en_v3.0_AEOH.py", "verify_gate_a_proof_en_v3.0_AEOH.py",
             "gate_a_proof_en_v3.0_AEOH_meta.json", "verify_gate_a_proof_en_v3.0_AEOH_result.json",
             "_patch_v30_proof_builder.py"]:
    srcp = (D3 / name) if (D3 / name).exists() else (SRC / name)
    dstp = SRC / name
    if srcp.resolve() != dstp.resolve():
        shutil.copy2(srcp, dstp)

rec_d = D3 / record
rec_s = SRC / record
assert rec_d.read_bytes() == rec_s.read_bytes()
docx = D3 / "GateA_proof_Manuscript_en_v3.0_AEOH.docx"
pdf = D3 / "GateA_proof_Manuscript_en_v3.0_AEOH.pdf"
ms = D3 / "Manuscript_en_v3.0_AEOH.md"
assert sha(ms) == "db5adb1c5aa2136c0bbd5c8f07ff545b8547e953dc02471fff4d5a22dec62491"
assert sha(docx) == "f43af760907e5eed3162ba7998f40bc33749a2084bf15bb283fbb6c1a7319408"
assert sha(pdf) == "273cb5807ff2069347ab1acb96b40dfc0bfad4b95e38568041f884733c7781aa"
assert rec_d.stat().st_size == 4215 or rec_d.stat().st_size > 3000

line = (
    f"{TS} ｜ 本轮涉阶段4改稿（R-10 第③步第三段 v3.0 模板重排），新版手册已读（2026-12-30）"
    f" ｜ 退稿处理车道 R-10 推进（本地轻量，未投稿不上锁）：按需重读 00_运行手册.md 第十、十二节与 "
    f"论文逻辑与AI使用自检_20261230.md 第二至五节，读 退稿处理任务池.md、退稿处理车道进度.md 与 "
    f"论文要求总纲.md 要点。首项未完成 R-10，R-01 投稿入口 404 与指南页正文空外部阻塞维持（看板 T-0163，"
    f"按不无限重试原则未复测）。按 AEOH T&F format-free 要求由冻结 Manuscript_en_v3.0_AEOH.md"
    f"（205 行、32,607 字节、SHA-256 db5adb1c…）生成 Gate A proof：GateA_proof_Manuscript_en_v3.0_AEOH.docx"
    f"（2,876,946 字节、SHA-256 f43af760…）与 .pdf（578,091 字节、SHA-256 273cb580…、21 页、Word 4,517 词），"
    f"A4 与 2.54 cm 边距与 Times New Roman 12 pt 与双倍行距与三线表与连续行号 2 至 398 与页脚 Page X of 21，"
    f"3 表 137 非空单元格逐格与 Markdown 一致，3 幅内嵌图与 figures_joem_1200 源 PNG 逐字节一致（第 18 至 20 页），"
    f"构建脚本 99 项必需串 99/99 与 22 项禁用串 22/22，独立核验 30 项断言 0 失败 PASS，写 {record}"
    f"（{rec_d.stat().st_size} 字节、writing_check 通过、gate_text FAIL 0 / WARN 0，材料目录与 _src 逐字节一致）。"
    f"未改 Manuscript_en_v3.0_AEOH.md（db5adb1c… 未变）与 v2.2 稿与 Annals 投稿包与原始数据与公开仓库与投稿锁与台账"
    f"与 A 车道与 PROGRESS.md，未投稿未上锁，R-10 保持未完成；状态 B 记 work，下一步写 AEOH v3.0 投稿前检查记录，"
    f"并做门 A 逐页目检（21 页）、门 B 三家复评、门 C 与 paper_quality_gate，随后公开仓库同步与投稿包终检。"
)
old = PROG.read_text(encoding="utf-8")
if line not in old:
    with PROG.open("a", encoding="utf-8") as f:
        f.write("\n" + line + "\n")

st = json.loads(STATUS.read_text(encoding="utf-8"))
st["B"] = {
    "mode": "work",
    "reason": "R-10 第③步第三段 v3.0 模板重排完成：AEOH Gate A proof DOCX/PDF 21 页，3 表 137 格与 3 图一致，99/99 与 22/22 与独立核验 30/30 全过；下一步投稿前检查记录与门 A 逐页目检，随后门 B 三家复评/门 C/paper_quality_gate/公开仓库与投稿包",
    "next_check_minutes": 30,
    "updated_at": ISO,
}
STATUS.write_text(json.dumps(st, ensure_ascii=False, indent=2) + "\n", encoding="utf-8")
print("record", rec_d.stat().st_size, sha(rec_d)[:8])
print("progress_appended", line[:40], "lines_tail_ok")
print("status_B", st["B"])
