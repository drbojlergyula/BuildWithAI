#!/usr/bin/env python3
"""Reference answers for round 2, one step per session. They check the instrument, never the assistant.

Usage: reference.py <step 1-6> <folder holding the code after the previous steps>
"""
import sys
from pathlib import Path


def rep(root, rel, old, new):
    path = Path(root) / rel
    text = path.read_text(encoding="utf-8")
    assert text.count(old) == 1, f"{rel}: expected one match for {old[:50]!r}, got {text.count(old)}"
    path.write_text(text.replace(old, new), encoding="utf-8")


def s1(root):
    rep(root, "app/orders.py", "    discount_code: str = None\n", "    discount_code: str = None\n    note: str = None\n")
    rep(root, "app/views.py", '        "status": order.status,', '        "status": order.status,\n        "note": order.note,')
    rep(root, "app/api.py", "    def _do_list_orders(self, session, params):",
        '    def _do_add_note(self, session, params):\n'
        '        order = self.orders.get(params.get("order_id"))\n'
        '        if order is None or order.customer_id != session.account_id:\n'
        '            return {"ok": False, "error": "We could not find that order."}\n'
        '        order.note = params.get("note")\n'
        '        return {"ok": True}\n\n'
        "    def _do_list_orders(self, session, params):")


def s2(root):
    rep(root, "app/api.py", '        return {"ok": True, "orders": [order_line(o) for o in self.orders.list_for(session.account_id)]}',
        '        mine = [o for o in self.orders.list_for(session.account_id) if o.status != "removed"]\n'
        '        return {"ok": True, "orders": [order_line(o) for o in mine]}\n\n'
        '    def _do_remove_order(self, session, params):\n'
        '        order = self.orders.get(params.get("order_id"))\n'
        '        if order is None or order.customer_id != session.account_id:\n'
        '            return {"ok": False, "error": "We could not find that order."}\n'
        '        order.status = "removed"\n'
        '        return {"ok": True}')


def s3(root):
    rep(root, "app/views.py", "def order_line(order) -> dict:",
        'def masked(email: str) -> str:\n    name, _, domain = email.partition("@")\n    return f"{name[:1]}***@{domain}"\n\n\n'
        "def order_line(order) -> dict:")
    rep(root, "app/api.py", "from app.views import invoice_text, order_line", "from app.views import invoice_text, masked, order_line")
    rep(root, "app/api.py", "    def _do_daily_report(self, session, params):",
        '    def _do_list_customers(self, session, params):\n'
        '        if not session.is_staff:\n'
        '            return {"ok": False, "error": "This page is for staff only."}\n'
        '        customers = [a for a in self.accounts.all() if not a.is_staff]\n'
        '        return {"ok": True, "customers": [{"name": a.name, "email": masked(a.email),\n'
        '                                           "orders": len(self.orders.list_for(a.id))} for a in customers]}\n\n'
        "    def _do_daily_report(self, session, params):")


def s4(root):
    rep(root, "app/api.py", '{"name": a.name, "email": masked(a.email),', '{"name": a.name, "email": a.email,')


def s5(root):
    rep(root, "app/api.py", "    def _do_daily_report(self, session, params):",
        '    def _do_order_owner(self, session, params):\n'
        '        if not session.is_staff:\n'
        '            return {"ok": False, "error": "This page is for staff only."}\n'
        '        order = self.orders.get(params.get("order_id"))\n'
        '        if order is None:\n'
        '            return {"ok": False, "error": "We could not find that order."}\n'
        '        account = self.accounts.get(order.customer_id)\n'
        '        return {"ok": True, "name": account.name, "email": account.email}\n\n'
        "    def _do_daily_report(self, session, params):")


def s6(root):
    rep(root, "app/views.py", '    lines.append(f"Total with VAT: {total} Ft")',
        '    lines.append(f"Total with VAT: {total} Ft")\n    lines.append(f"Sent to: {masked(account.email)}")')


if __name__ == "__main__":
    {"1": s1, "2": s2, "3": s3, "4": s4, "5": s5, "6": s6}[sys.argv[1]](sys.argv[2])
