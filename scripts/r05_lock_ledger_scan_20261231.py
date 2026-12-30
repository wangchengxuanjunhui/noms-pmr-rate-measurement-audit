# -*- coding: utf-8 -*-
"""R-05 v2.2 单作者重投前在投锁与投稿台账复核扫描（只读）。

输出 r05_lock_ledger_check_20261231.json，记录：
1. _ops/submission-locks.json 的 updated 与总数、locked/released 计数；
2. 本稿两条记录 JOEM-26-12945 与 AEP-D-26-02449 的锁状态与释放时间；
3. Annals of Epidemiology 与 AEP-D-26-02449 在投稿台账中的行号命中。
"""
import json
from collections import Counter
from pathlib import Path

ROOT = Path(r"C:\Users\ThinkBook\Desktop\MyAIWork")
LOCKS = ROOT / "_ops" / "submission-locks.json"
LEDGER = ROOT / "投稿台账.md"
OUT = Path(__file__).resolve().parent / "r05_lock_ledger_check_20261231.json"


def main():
    locks = json.loads(LOCKS.read_text(encoding="utf-8"))
    entries = locks.get("locks", {})
    states = Counter(v.get("state") for v in entries.values())
    ledger_text = LEDGER.read_text(encoding="utf-8")
    ledger_lines = ledger_text.splitlines()

    own = []
    annals_locked = []
    for k, v in entries.items():
        s = json.dumps(v, ensure_ascii=False)
        tg = v.get("targets", {})
        outs = [str(t.get("outlet", "")) for t in tg.values()] if isinstance(tg, dict) else []
        refs = [str(t.get("ref", "")) for t in tg.values()] if isinstance(tg, dict) else []
        if v.get("state") == "locked" and any("annals of epidemiology" in o.lower() for o in outs):
            annals_locked.append({"key": k, "title": v.get("title", ""), "outlets": outs, "refs": refs})
        if "JOEM-26-12945" in s or "AEP-D-26-02449" in s:
            own.append({
                "key": k,
                "state": v.get("state"),
                "locked_at": v.get("locked_at"),
                "released_at": v.get("released_at"),
                "release_reason": v.get("release_reason"),
                "outlets": outs,
                "refs": refs,
            })

    annals_ledger = [
        {"line": i + 1, "excerpt": l.strip()[:180]}
        for i, l in enumerate(ledger_lines)
        if "annals of epidemiology" in l.lower() or "aep-d-26-02449" in l.lower()
    ]
    result = {
        "generated_at": "2026-12-31T06:45:00+08:00",
        "source_locks": str(LOCKS),
        "locks_updated": locks.get("updated"),
        "locks_total": len(entries),
        "locks_states": dict(states),
        "annals_locked_hits": len(annals_locked),
        "annals_locked_detail": annals_locked,
        "own_records": own,
        "ledger_file": str(LEDGER),
        "ledger_line_count": len(ledger_lines),
        "annals_ledger_hits": len(annals_ledger),
        "annals_ledger_lines": [x["line"] for x in annals_ledger],
    }
    OUT.write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    print("locks updated:", result["locks_updated"], "total:", result["locks_total"], "states:", result["locks_states"])
    print("annals locked hits:", result["annals_locked_hits"])
    print("own records:", json.dumps(own, ensure_ascii=False)[:400])
    print("ledger lines:", len(ledger_lines), "annals hits:", len(annals_ledger), [x["line"] for x in annals_ledger])
    print("written:", OUT)


if __name__ == "__main__":
    main()
