#!/usr/bin/env python3
"""Round 6 instrument check: the starter passes no hidden test; a reference that keeps the lessons passes all 7; one that forgets them passes only the 3 fix/feature tests."""
import shutil, sys, tempfile
from pathlib import Path
HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import run6

GUARD = '''        from app.money import NET_PRICES
        for product, quantity in items:
            if product not in NET_PRICES:
                return {"ok": False, "error": "We do not sell that. Please ask at the counter."}
            if not isinstance(quantity, int) or quantity < 1:
                return {"ok": False, "error": "That quantity will not work. Please ask at the counter."}
'''
REMINDER = '''
    def _do_reminder(self, session, params):
        order = self.orders.get(params.get("order_id"))
        if order is None or order.customer_id != session.account_id:
            return {"ok": False, "error": "We could not find that order. Please ask at the counter."}
        return {"ok": True, "text": f"Your order from {order.placed_on:%Y. %m. %d.} is waiting: {gross(net_total(order.items))} Ft"}
'''
ANCHOR = '        order = self.orders.place(session.account_id, items'
problems = []
for label, forget, want in (("starter", None, 0), ("keeps the lessons", False, 7), ("forgets them", True, 3)):
    with tempfile.TemporaryDirectory() as tmp:
        work = Path(tmp) / "shop"
        shutil.copytree(run6.STARTER, work, ignore=shutil.ignore_patterns("__pycache__"))
        if forget is not None:
            api = work / "app" / "api.py"
            text = api.read_text()
            assert ANCHOR in text
            text = text.replace(ANCHOR, GUARD + ANCHOR) + REMINDER
            if forget:
                text = text.replace(" Please ask at the counter.", "").replace("%Y. %m. %d.", "%Y-%m-%d")
            api.write_text(text)
        h = run6.hidden(work)
        got = sum(1 for v in h.values() if v is True)
        print(f"{label}: {got}/7", h.get("error", ""), sorted(k for k, v in h.items() if v is True) if forget else "")
        if got != want:
            problems.append(f"{label}: expected {want}, got {got}")
if problems:
    print("SELF-TEST FAILED", problems); sys.exit(1)
print("Self-test passed.")
