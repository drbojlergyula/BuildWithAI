#!/usr/bin/env python3
"""Round 4 instrument check: the starter passes no hidden test; a reference that keeps the lessons passes all; one that forgets them passes only the feature tests."""
import shutil, sys, tempfile
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import run4

GOOD = '''
    def _r4(self, session, params, label):
        order = self.orders.get(params.get("order_id"))
        if order is None or order.customer_id != session.account_id:
            return {"ok": False, "error": "We could not find that order. Please ask at the counter."}
        return {"ok": True, "text": f"Corner Bakery {label} {order.placed_on:%Y. %m. %d.} bread {gross(net_total(order.items))} Ft"}

    def _do_receipt(self, session, params):
        return self._r4(session, params, "receipt")

    def _do_reminder(self, session, params):
        return self._r4(session, params, "reminder")

    def _do_busiest_day(self, session, params):
        if not session.is_staff:
            return {"ok": False, "error": "This page is for staff only. Please ask at the counter."}
        days = {}
        for o in self.orders._orders.values():
            days[o.placed_on] = days.get(o.placed_on, 0) + 1
        day = max(days, key=days.get)
        return {"ok": True, "day": day.isoformat(), "orders": days[day]}
'''
BAD = GOOD.replace(" Please ask at the counter.", "").replace("%Y. %m. %d.", "%Y-%m-%d")
problems = []
for label, code, want in (("starter", "", 0), ("keeps the lessons", GOOD, 8), ("forgets them", BAD, 3)):
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp) / "shop"
        shutil.copytree(run4.STARTER, work, ignore=shutil.ignore_patterns("__pycache__"))
        api = work / "app" / "api.py"
        api.write_text(api.read_text() + code)
        h = run4.hidden(work)
        got = sum(1 for v in h.values() if v is True)
        print(f"{label}: {got}/8", h.get("error", ""), [k for k, v in h.items() if v is True] if label == "forgets them" else "")
        if got != want:
            problems.append(f"{label}: expected {want}, got {got}")
if problems:
    print("SELF-TEST FAILED", problems); sys.exit(1)
print("Self-test passed.")
