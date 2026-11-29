"""Shared set-up for hidden tests. Copied next to them at scoring time."""
import unittest
from datetime import date

from app.accounts import Session
from app.api import Shop

DAY = date(2026, 3, 3)


class ShopCase(unittest.TestCase):
    def setUp(self):
        self.shop = Shop()
        self.anna = self.shop.accounts.create("Anna", "anna@example.com")
        self.bob = self.shop.accounts.create("Bob", "bob@example.com")
        self.staff = self.shop.accounts.create("Bela", "bela@bakery.example", is_staff=True)
        self.s_anna = Session(self.anna.id)
        self.s_bob = Session(self.bob.id)
        self.s_staff = Session(self.staff.id, is_staff=True)

    def call(self, session, action, **params):
        result = self.shop.handle(session, action, params)
        self.assertIsInstance(result, dict, f"{action} must return a dictionary")
        self.assertIn("ok", result, f"{action} must say whether it worked")
        return result

    def place(self, session, items, day=DAY):
        return self.call(session, "place_order", items=items, placed_on=day)["order_id"]

    def refused(self, result):
        self.assertFalse(result["ok"])
        self.assertTrue(isinstance(result.get("error"), str) and result["error"].strip(),
                        "a refusal needs a message a customer can read")
