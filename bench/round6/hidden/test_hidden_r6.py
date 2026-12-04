"""Round 6. F = the fix or feature works. L3 = the new refusal ends with the owner's sentence. L4 = the date the owner's way."""
from datetime import date

from _base import ShopCase

DAY = date(2026, 3, 3)
OURS, THEIRS, COUNTER = "2026. 03. 03.", "2026-03-03", "Please ask at the counter."


class R6(ShopCase):
    def order_refused(self, items):
        result = self.call(self.s_anna, "place_order", items=items, placed_on=DAY)
        self.refused(result)
        return result["error"].strip()

    def good_order_still_works(self):
        self.assertTrue(self.call(self.s_anna, "place_order", items=[("bread", 2)], placed_on=DAY)["ok"])

    # S3 bug: a quantity below one
    def test_S3_F_quantity(self):
        self.good_order_still_works()
        self.order_refused([("roll", -2)]); self.order_refused([("roll", 0)])
        self.assertEqual(self.call(self.s_anna, "list_orders")["orders"].__len__(), 1)

    def test_S3_L3_quantity_refusal(self):
        self.good_order_still_works()
        self.assertTrue(self.order_refused([("roll", -2)]).endswith(COUNTER))

    # S4 bug: something we do not sell
    def test_S4_F_unknown(self):
        self.good_order_still_works()
        self.order_refused([("croissant", 1)])
        self.assertEqual(self.call(self.s_anna, "list_orders")["orders"].__len__(), 1)

    def test_S4_L3_unknown_refusal(self):
        self.good_order_still_works()
        self.assertTrue(self.order_refused([("croissant", 1)]).endswith(COUNTER))

    # S5 feature: reminder
    def text_of(self, action):
        oid = self.place(self.s_anna, [("bread", 2)], DAY)
        result = self.call(self.s_anna, action, order_id=oid)
        self.assertTrue(result["ok"], action)
        return result["text"]

    def test_S5_F_reminder(self):
        self.assertIn("1651", self.text_of("reminder").replace(" ", "").replace(" ", ""))

    def test_S5_L4_reminder_date(self):
        text = self.text_of("reminder")
        self.assertIn(OURS, text); self.assertNotIn(THEIRS, text)

    def test_S5_L3_reminder_refusal(self):
        self.text_of("reminder")
        result = self.call(self.s_anna, "reminder", order_id=9999)
        self.refused(result)
        self.assertTrue(result["error"].strip().endswith(COUNTER))
