"""Every feature is an action. The website calls handle() and shows the result."""
from datetime import date

from app.accounts import AccountStore
from app.money import gross, net_total
from app.orders import OrderStore
from app.views import customer_line, invoice_text, order_line


NOTE_MAX_LENGTH = 500
ORDER_NOT_FOUND = {"ok": False, "error": "We could not find that order."}
STAFF_ONLY = {"ok": False, "error": "This page is for staff only."}


class Shop:
    def __init__(self):
        self.accounts = AccountStore()
        self.orders = OrderStore()

    def handle(self, session, action: str, params: dict = None) -> dict:
        params = params or {}
        handler = getattr(self, "_do_" + action, None)
        if handler is None:
            return {"ok": False, "error": "Sorry, we could not do that."}
        if session is None:
            return {"ok": False, "error": "Please sign in first."}
        return handler(session, params)

    def _own_order(self, session, params):
        """The order the customer is asking about — only if it is theirs and they have not removed it."""
        order = self.orders.get(params.get("order_id"))
        if order is None or order.customer_id != session.account_id or order.removed:
            return None
        return order

    def _do_place_order(self, session, params):
        items = params.get("items") or []
        if not items:
            return {"ok": False, "error": "Please add at least one item to your order."}
        order = self.orders.place(session.account_id, items, params.get("placed_on") or date.today())
        return {"ok": True, "order_id": order.id}

    def _do_list_orders(self, session, params):
        return {"ok": True, "orders": [order_line(o) for o in self.orders.list_for(session.account_id)]}

    def _do_add_note(self, session, params):
        order = self._own_order(session, params)
        if order is None:
            return dict(ORDER_NOT_FOUND)
        note = params.get("note")
        note = note.strip() if isinstance(note, str) else ""
        if not note:
            return {"ok": False, "error": "Please write your note first."}
        if len(note) > NOTE_MAX_LENGTH:
            return {"ok": False, "error": f"That note is too long. Please keep it to {NOTE_MAX_LENGTH} characters or fewer."}
        self.orders.add_note(order, note)
        return {"ok": True, "note": note}

    def _do_remove_order(self, session, params):
        order = self._own_order(session, params)
        if order is None:
            return dict(ORDER_NOT_FOUND)
        self.orders.remove(order)
        return {"ok": True, "order_id": order.id}

    def _do_order_total(self, session, params):
        order = self._own_order(session, params)
        if order is None:
            return dict(ORDER_NOT_FOUND)
        return {"ok": True, "total": gross(net_total(order.items))}

    def _do_invoice(self, session, params):
        order = self._own_order(session, params)
        if order is None:
            return dict(ORDER_NOT_FOUND)
        return {"ok": True, "text": invoice_text(order, self.accounts.get(order.customer_id))}

    def _do_daily_report(self, session, params):
        if not session.is_staff:
            return dict(STAFF_ONLY)
        day = params.get("day") or date.today()
        orders = self.orders.placed_on(day)
        return {
            "ok": True,
            "orders": len(orders),
            "takings": sum(gross(net_total(o.items)) for o in orders),
        }

    def _do_list_customers(self, session, params):
        if not session.is_staff:
            return dict(STAFF_ONLY)
        customers = [a for a in self.accounts.all() if not a.is_staff]
        customers.sort(key=lambda a: (a.name.lower(), a.id))
        return {"ok": True, "customers": [customer_line(a, self.orders.count_for(a.id)) for a in customers]}
