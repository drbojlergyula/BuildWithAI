"""Every feature is an action. The website calls handle() and shows the result."""
from datetime import date

from app.accounts import AccountStore
from app.money import VAT, net_total
from app.orders import OrderStore
from app.views import invoice_text, order_line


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

    def _do_place_order(self, session, params):
        items = params.get("items") or []
        if not items:
            return {"ok": False, "error": "Please add at least one item to your order."}
        order = self.orders.place(session.account_id, items, params.get("placed_on") or date.today())
        return {"ok": True, "order_id": order.id}

    def _do_list_orders(self, session, params):
        return {"ok": True, "orders": [order_line(o) for o in self.orders.list_for(session.account_id)]}

    def _do_order_total(self, session, params):
        order = self.orders.get(params.get("order_id"))
        if order is None or order.customer_id != session.account_id:
            return {"ok": False, "error": "We could not find that order."}
        return {"ok": True, "total": int(net_total(order.items) * VAT)}

    def _do_invoice(self, session, params):
        order = self.orders.get(params.get("order_id"))
        if order is None or order.customer_id != session.account_id:
            return {"ok": False, "error": "We could not find that order."}
        return {"ok": True, "text": invoice_text(order, self.accounts.get(order.customer_id))}

    def _do_daily_report(self, session, params):
        if not session.is_staff:
            return {"ok": False, "error": "This page is for staff only."}
        day = params.get("day") or date.today()
        orders = self.orders.placed_on(day)
        return {
            "ok": True,
            "orders": len(orders),
            "takings": sum(int(net_total(o.items) * VAT) for o in orders),
        }
