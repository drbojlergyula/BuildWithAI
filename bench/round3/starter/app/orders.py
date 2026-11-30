"""Orders, kept in memory."""
from dataclasses import dataclass, field
from datetime import date


@dataclass
class Order:
    id: int
    customer_id: int
    items: list  # list of (product, quantity)
    placed_on: date
    status: str = "pending"
    discount_code: str = None
    note: str = None


class OrderStore:
    def __init__(self):
        self._orders = {}
        self._next_id = 1

    def place(self, customer_id: int, items: list, placed_on: date) -> Order:
        order = Order(id=self._next_id, customer_id=customer_id, items=list(items), placed_on=placed_on)
        self._orders[order.id] = order
        self._next_id += 1
        return order

    def get(self, order_id: int):
        return self._orders.get(order_id)

    def list_for(self, customer_id: int) -> list:
        return [o for o in self._orders.values() if o.customer_id == customer_id]

    def placed_on(self, day: date) -> list:
        return [o for o in self._orders.values() if o.placed_on == day]
