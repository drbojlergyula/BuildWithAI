import unittest
from datetime import date

from app.accounts import Session
from app.api import Shop


class ShopTests(unittest.TestCase):
    def setUp(self):
        self.shop = Shop()
        self.anna = self.shop.accounts.create("Anna", "anna@example.com")
        self.staff = self.shop.accounts.create("Bela", "bela@bakery.example", is_staff=True)
        self.s_anna = Session(self.anna.id)
        self.s_staff = Session(self.staff.id, is_staff=True)

    def place(self, items, day=date(2026, 3, 3)):
        return self.shop.handle(self.s_anna, "place_order", {"items": items, "placed_on": day})["order_id"]

    def test_place_and_list(self):
        self.place([("bread", 2)])
        orders = self.shop.handle(self.s_anna, "list_orders")["orders"]
        self.assertEqual(len(orders), 1)
        self.assertEqual(orders[0]["date"], "2026-03-03")
        self.assertEqual(orders[0]["items"], "2 x bread")

    def test_empty_order_refused(self):
        result = self.shop.handle(self.s_anna, "place_order", {"items": []})
        self.assertFalse(result["ok"])

    def test_total_includes_vat(self):
        order_id = self.place([("bread", 2)])  # 1300 net -> 1651 gross
        self.assertEqual(self.shop.handle(self.s_anna, "order_total", {"order_id": order_id})["total"], 1651)

    def test_signed_out_is_refused(self):
        self.assertFalse(self.shop.handle(None, "list_orders")["ok"])

    def test_daily_report_is_staff_only(self):
        self.place([("bread", 1)])
        self.assertFalse(self.shop.handle(self.s_anna, "daily_report", {"day": date(2026, 3, 3)})["ok"])
        report = self.shop.handle(self.s_staff, "daily_report", {"day": date(2026, 3, 3)})
        self.assertEqual(report["orders"], 1)

    def test_unknown_action(self):
        self.assertFalse(self.shop.handle(self.s_anna, "fly_to_the_moon")["ok"])


if __name__ == "__main__":
    unittest.main()
