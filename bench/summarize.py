#!/usr/bin/env python3
"""Turn results/<label>/*/record.json into one table. Every figure is copied from a record."""
import json
import sys
from pathlib import Path

BENCH = Path(__file__).resolve().parent
label = sys.argv[1] if len(sys.argv) > 1 else "pilot"
records = sorted((json.loads(p.read_text()) for p in (BENCH / "results" / label).glob("*/record.json")),
                 key=lambda r: (r["task"], r["arm"], r["rep"]))
print(f"| Task | Arm | Run | Hidden tests | Own tests | Cost (list price) | Time | Subagents | Tokens out |")
print("|---|---|---|---|---|---|---|---|---|")
for r in records:
    t = r["tool_reported"]
    out_tokens = sum((u.get("outputTokens") or 0) for u in t["model_usage"].values())
    cost = "—" if t["cost_usd_list_price"] is None else f"${t['cost_usd_list_price']:.2f}"
    flags = (" ⚠ timed out" if r["timed_out"] else "") + (" ⚠ looked outside" if r["looked_outside_its_folder"] else "")
    print(f"| {r['task']} | {r['arm']} | {r['rep']} | {r['hidden']['passed']}/{r['hidden']['total']} | "
          f"{'pass' if r['own_suite']['passed'] else 'FAIL'} | {cost} | {r['wall_seconds']:.0f} s | "
          f"{t['subagents_spawned']} | {out_tokens:,}{flags} |")
