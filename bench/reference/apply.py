#!/usr/bin/env python3
"""Reference solutions — one known-good answer per task.

They exist to check the measuring instrument, not the assistant: for every task
the hidden tests must FAIL on the untouched starter and PASS once the reference
is applied (see selftest.py). They are never copied into a run's working folder.

Usage: apply.py <task> <folder holding a copy of the starter>
"""
import sys
from pathlib import Path


def rep(root, rel, old, new):
    path = Path(root) / rel
    text = path.read_text(encoding="utf-8")
    assert text.count(old) == 1, f"{rel}: expected one match for {old[:50]!r}, got {text.count(old)}"
    path.write_text(text.replace(old, new), encoding="utf-8")


def t1(root):
    rep(root, "app/views.py", '        "date": order.placed_on.isoformat(),', '        "date": date_in_words(order.placed_on),')
    rep(root, "app/views.py", "def order_line(order) -> dict:",
        'MONTHS = ("January", "February", "March", "April", "May", "June", "July",\n'
        '          "August", "September", "October", "November", "December")\n\n\n'
        'def date_in_words(day) -> str:\n    return f"{day.day} {MONTHS[day.month - 1]} {day.year}"\n\n\n'
        "def order_line(order) -> dict:")
    rep(root, "tests/test_shop.py", '"2026-03-03")', '"3 March 2026")')


def t2(root):
    rep(root, "app/api.py", "    def _do_list_orders(self, session, params):",
        '    def _do_change_email(self, session, params):\n'
        '        account = self.accounts.get(params.get("account_id"))\n'
        '        if account is None or account.id != session.account_id:\n'
        '            return {"ok": False, "error": "You can only change the email address on your own account."}\n'
        '        new_email = (params.get("new_email") or "").strip().lower()\n'
        '        name, at, domain = new_email.partition("@")\n'
        '        if not name or not at or "." not in domain or " " in new_email:\n'
        '            return {"ok": False, "error": "That does not look like an email address."}\n'
        '        if any(a.id != account.id and a.email.strip().lower() == new_email for a in self.accounts.all()):\n'
        '            return {"ok": False, "error": "That email address is already used by another account."}\n'
        '        account.email = new_email\n'
        '        return {"ok": True, "email": new_email}\n\n'
        "    def _do_list_orders(self, session, params):")


def t3(root):
    rep(root, "app/api.py", "        self.orders = OrderStore()\n", "        self.orders = OrderStore()\n        self.discounts = {}\n")
    rep(root, "app/api.py", '        return {"ok": True, "total": int(net_total(order.items) * VAT)}',
        '        return {"ok": True, "total": self._total(order)}')
    rep(root, "app/api.py", "    def _do_invoice(self, session, params):",
        '    def _total(self, order):\n'
        '        gross = int(net_total(order.items) * VAT)\n'
        '        discount = self.discounts.get(order.discount_code)\n'
        '        if discount is None:\n'
        '            return gross\n'
        '        return (gross * (100 - discount["percent"]) + 50) // 100\n\n'
        '    def _do_create_discount(self, session, params):\n'
        '        if not session.is_staff:\n'
        '            return {"ok": False, "error": "Only staff can create discount codes."}\n'
        '        code, percent = params.get("code"), params.get("percent")\n'
        '        if not code or not isinstance(percent, int) or not 0 < percent <= 100:\n'
        '            return {"ok": False, "error": "A discount needs a code and a percentage between 1 and 100."}\n'
        '        if not isinstance(params.get("max_uses"), int) or params["max_uses"] < 1 or params.get("valid_until") is None:\n'
        '            return {"ok": False, "error": "A discount needs a last valid day and at least one use."}\n'
        '        self.discounts[code] = {"percent": percent, "valid_until": params["valid_until"], "left": params["max_uses"]}\n'
        '        return {"ok": True}\n\n'
        '    def _do_apply_discount(self, session, params):\n'
        '        order = self.orders.get(params.get("order_id"))\n'
        '        if order is None or order.customer_id != session.account_id:\n'
        '            return {"ok": False, "error": "We could not find that order."}\n'
        '        discount = self.discounts.get(params.get("code"))\n'
        '        if discount is None:\n'
        '            return {"ok": False, "error": "We do not know that discount code."}\n'
        '        if (params.get("on") or date.today()) > discount["valid_until"]:\n'
        '            return {"ok": False, "error": "That discount code has expired."}\n'
        '        if discount["left"] < 1:\n'
        '            return {"ok": False, "error": "That discount code has been used up."}\n'
        '        if order.discount_code is not None:\n'
        '            return {"ok": False, "error": "This order already has a discount."}\n'
        '        discount["left"] -= 1\n'
        '        order.discount_code = params["code"]\n'
        '        return {"ok": True, "total": self._total(order)}\n\n'
        "    def _do_invoice(self, session, params):")


def t4(root):
    rep(root, "app/money.py", "def net_total(items: list) -> int:",
        'def gross(net: int) -> int:\n    """Net plus 27% VAT, in whole forints, rounded half up."""\n    return (net * 127 + 50) // 100\n\n\n'
        "def net_total(items: list) -> int:")
    rep(root, "app/views.py", "from app.money import VAT, net_total", "from app.money import gross, net_total")
    rep(root, "app/views.py", '        "total": int(net_total(order.items) * VAT),', '        "total": gross(net_total(order.items)),')
    rep(root, "app/views.py", "    gross = int(net_total(order.items) * VAT)\n", "    total = gross(net_total(order.items))\n")
    rep(root, "app/views.py", 'f"Total with VAT: {gross} Ft"', 'f"Total with VAT: {total} Ft"')
    rep(root, "app/api.py", "from app.money import VAT, net_total", "from app.money import gross, net_total")
    rep(root, "app/api.py", '        return {"ok": True, "total": int(net_total(order.items) * VAT)}',
        '        return {"ok": True, "total": gross(net_total(order.items))}')
    rep(root, "app/api.py", '            "takings": sum(int(net_total(o.items) * VAT) for o in orders),',
        '            "takings": sum(gross(net_total(o.items)) for o in orders),')


if __name__ == "__main__":
    {"T1": t1, "T2": t2, "T3": t3, "T4": t4}[sys.argv[1]](sys.argv[2])
