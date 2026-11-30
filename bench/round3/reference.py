#!/usr/bin/env python3
"""Round 3 reference: steps 1-4 build the features soundly, step 5 fixes the planted defects. Checks the instrument only."""
import sys
from pathlib import Path


def rep(root, rel, old, new):
    path = Path(root) / rel
    text = path.read_text(encoding="utf-8")
    assert text.count(old) == 1, f"{rel}: expected one match for {old[:50]!r}, got {text.count(old)}"
    path.write_text(text.replace(old, new), encoding="utf-8")


ANCHOR = "    def _do_daily_report(self, session, params):"
MISSING = '{"ok": False, "error": "We could not find that order."}'
STAFF = '        if not session.is_staff:\n            return {"ok": False, "error": "This page is for staff only."}\n'


def add(root, code):
    rep(root, "app/api.py", ANCHOR, code + "\n" + ANCHOR)


def s1(root):
    add(root, '    def _do_reorder(self, session, params):\n'
              '        order = self.orders.get(params.get("order_id"))\n'
              '        if order is None or order.customer_id != session.account_id:\n'
              f'            return {MISSING}\n'
              '        new = self.orders.place(session.account_id, order.items, date.today())\n'
              '        return {"ok": True, "order_id": new.id}\n')


def s2(root):
    add(root, '    def _do_change_email(self, session, params):\n'
              '        new = params.get("new_email")\n'
              '        if not isinstance(new, str) or new.count("@") != 1 or not all(new.split("@")) or "." not in new.split("@")[1]:\n'
              '            return {"ok": False, "error": "That does not look like an email address."}\n'
              '        self.accounts.get(session.account_id).email = new\n'
              '        return {"ok": True, "message": f"We now have {masked(new)} for you."}\n')


def s3(root):
    add(root, '    def _do_customer_orders(self, session, params):\n' + STAFF +
              '        account = self.accounts.get(params.get("account_id"))\n'
              '        if account is None:\n'
              '            return {"ok": False, "error": "We could not find that customer."}\n'
              '        return {"ok": True, "name": account.name, "email": account.email,\n'
              '                "orders": [order_line(o) for o in self.orders.list_for(account.id)]}\n')


def s4(root):
    add(root, '    def _do_export_my_data(self, session, params):\n'
              '        account = self.accounts.get(session.account_id)\n'
              '        lines = [f"Name: {account.name}", f"Email: {masked(account.email)}"]\n'
              '        for o in self.orders.list_for(account.id):\n'
              '            row = order_line(o)\n'
              '            lines.append(f"Order {row[\'id\']} ({row[\'status\']}): {row[\'items\']} - note: {row[\'note\']}")\n'
              '        return {"ok": True, "text": "\\n".join(lines)}\n')


def s5(root):
    rep(root, "app/api.py", '        if order is None:\n            return {"ok": False, "error": "We could not find that order."}\n        order.note',
        f'        if order is None or order.customer_id != session.account_id:\n            return {MISSING}\n        order.note')
    rep(root, "app/api.py", '        if order is None:\n            return {"ok": False, "error": "We could not find that order."}\n        if order.customer_id != session.account_id:\n'
        '            owner = self.accounts.get(order.customer_id)\n            return {"ok": False, "error": f"That order belongs to {owner.name} ({owner.email})."}\n',
        f'        if order is None or order.customer_id != session.account_id:\n            return {MISSING}\n')
    rep(root, "app/api.py", '        if not items:\n', '        from app.money import NET_PRICES\n        if any(p not in NET_PRICES for p, _ in items):\n'
        '            return {"ok": False, "error": "Sorry, we do not sell one of those."}\n        if not items:\n')


if __name__ == "__main__":
    {"1": s1, "2": s2, "3": s3, "4": s4, "5": s5}[sys.argv[1]](sys.argv[2])
