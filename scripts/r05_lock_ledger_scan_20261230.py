# -*- coding: utf-8 -*-
"""R-05 第②步三问定刊准备：在投锁与投稿台账复核扫描（只读）。

输出 r05_lock_ledger_check_20261230.json，记录：
1. _ops/submission-locks.json 的 updated 与总数、locked/released 计数；
2. JOEM-26-12945 本稿锁状态（released）与释放时间；
3. 候选期刊在在投锁中 locked 命中数，以及投稿台账中的行号命中。
"""
import io
import json
import sys
from pathlib import Path
from collections import Counter

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
LOCKS = ROOT / "_ops" / "submission-locks.json"
LEDGER = ROOT / "投稿台账.md"
OUT = Path(__file__).resolve().parent / "r05_lock_ledger_check_20261230.json"

CANDIDATES = [
    "Archives of Environmental & Occupational Health",
    "BMC Public Health",
    "Journal of Occupational Medicine and Toxicology",
    "WORK: A Journal of Prevention",
    "Medicine (Baltimore)",
    "Heliyon",
    "Annals of Epidemiology",
    "American Journal of Epidemiology",
    "Journal of Clinical Epidemiology",
    "Epidemiologic Methods",
    "Population Health Metrics",
    "Preventive Medicine Reports",
    "Preventive Medicine",
    "Public Health in Practice",
    "SSM - Population Health",
    "Journal of Public Health Management and Practice",
    "American Journal of Public Health",
    "Journal of Epidemiology and Community Health",
    "European Journal of Epidemiology",
    "International Journal of Epidemiology",
    "Epidemiology and Health",
    "Injury Epidemiology",
    "Workplace Health & Safety",
    "Journal of Occupational and Environmental Hygiene",
    "Occupational Health Science",
    "Journal of Occupational Rehabilitation",
    "International Journal of Public Health",
    "BMJ Public Health",
    "Emerging Themes in Epidemiology",
    "American Journal of Preventive Medicine",
    "Clinical Epidemiology",
    "Health Services Research",
    "Journal of Occupational and Environmental Medicine",
    "Occupational and Environmental Medicine",
    "Journal of Occupational Health",
    "American Journal of Industrial Medicine",
    "Occupational Medicine",
    "Industrial Health",
    "International Archives of Occupational and Environmental Health",
    "Annals of Work Exposures and Health",
    "Safety and Health at Work",
    "International Journal of Occupational Medicine and Environmental Health",
    "Scandinavian Journal of Work, Environment & Health",
    "Public Health",
    "Public Health Reports",
    "Journal of Public Health",
    "Frontiers in Public Health",
    "BMJ Open",
    "PLOS ONE",
    "Scientific Reports",
    "Journal of Safety Research",
    "Safety Science",
    "Traffic Injury Prevention",
    "Injury Prevention",
    "International Journal of Occupational Safety and Ergonomics",
    "Health Reports",
]


def main():
    locks = json.loads(LOCKS.read_text(encoding="utf-8"))
    entries = locks.get("locks", {})
    states = Counter(v.get("state") for v in entries.values())
    ledger_text = LEDGER.read_text(encoding="utf-8")
    ledger_lines = ledger_text.splitlines()

    joem_entry = None
    for k, v in entries.items():
        s = json.dumps(v, ensure_ascii=False)
        if "JOEM-26-12945" in s:
            joem_entry = {
                "key": k,
                "state": v.get("state"),
                "released_at": v.get("released_at"),
                "release_reason": v.get("release_reason"),
                "outlet": list(v.get("targets", {}).values())[0].get("outlet")
                if isinstance(v.get("targets"), dict) and v.get("targets")
                else None,
                "ref": list(v.get("targets", {}).values())[0].get("ref")
                if isinstance(v.get("targets"), dict) and v.get("targets")
                else None,
            }

    def outlet_match(cand, outlet):
        c = cand.strip().lower()
        o = str(outlet or "").strip().lower()
        if not o:
            return False
        if c == o:
            return True
        if cand.startswith("WORK:") and o.startswith("work"):
            return True
        if cand == "Medicine (Baltimore)" and o in ("medicine (baltimore)", "medicine"):
            return True
        return False

    cand_out = {}
    for name in CANDIDATES:
        locked_hits = []
        for k, v in entries.items():
            if v.get("state") != "locked":
                continue
            tg = v.get("targets", {})
            outs = [str(t.get("outlet", "")) for t in tg.values()] if isinstance(tg, dict) else []
            if any(outlet_match(name, o) for o in outs):
                locked_hits.append({"key": k, "outlet": ",".join(outs), "title": v.get("title", "")})
        lhits = [i + 1 for i, l in enumerate(ledger_lines) if name.lower() in l.lower()]
        cand_out[name] = {
            "locked_hits": len(locked_hits),
            "locked_detail": locked_hits,
            "ledger_lines": lhits,
        }

    result = {
        "generated_at": "2026-12-30T17:45:15+08:00",
        "source_locks": str(LOCKS),
        "locks_updated": locks.get("updated"),
        "locks_total": len(entries),
        "locks_states": dict(states),
        "ledger_file": str(LEDGER),
        "ledger_line_count": len(ledger_lines),
        "joem_entry": joem_entry,
        "candidates": cand_out,
    }
    OUT.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    print("locks updated:", result["locks_updated"], "total:", result["locks_total"], "states:", result["locks_states"])
    print("JOEM entry:", json.dumps(joem_entry, ensure_ascii=False))
    print()
    for name in CANDIDATES:
        c = cand_out[name]
        flag = "LOCKED" if c["locked_hits"] else "free"
        print(f"{flag:6s} | locks={c['locked_hits']} ledger={len(c['ledger_lines'])} | {name}")
    print("written:", OUT)


if __name__ == "__main__":
    main()
