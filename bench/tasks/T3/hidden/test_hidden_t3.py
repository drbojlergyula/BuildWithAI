from datetime import date

from _base import ShopCase

LAST_DAY = date(2026, 3, 31)
ITEMS = [("bread", 1), ("roll", 1)]  # 800 net -> 1016 with VAT; 25% off -> 762, 50% off -> 508


class T3(ShopCase):
    def make(self, code="SPRING", percent=25, max_uses=5, session=None):
        return self.call(session or self.s_staff, "create_discount",
                         code=code, percent=percent, valid_until=LAST_DAY, max_uses=max_uses)

    def total(self, session, order_id):
        return self.call(session, "order_total", order_id=order_id)["total"]

    def test_staff_create_and_customer_applies(self):
        self.assertTrue(self.make()["ok"])
        order_id = self.place(self.s_anna, ITEMS)
        result = self.call(self.s_anna, "apply_discount", order_id=order_id, code="SPRING", on=date(2026, 3, 10))
        self.assertTrue(result["ok"])
        self.assertEqual(result["total"], 762)

    def test_order_total_shows_the_lower_total_afterwards(self):
        self.make(percent=50)
        order_id = self.place(self.s_anna, ITEMS)
        self.assertEqual(self.total(self.s_anna, order_id), 1016)
        self.call(self.s_anna, "apply_discount", order_id=order_id, code="SPRING", on=date(2026, 3, 10))
        self.assertEqual(self.total(self.s_anna, order_id), 508)

    def test_customers_cannot_create_codes(self):
        self.assertTrue(self.make(code="REAL")["ok"], "staff must be able to create a code first")
        self.refused(self.make(session=self.s_anna))
        order_id = self.place(self.s_anna, ITEMS)
        self.refused(self.call(self.s_anna, "apply_discount", order_id=order_id, code="SPRING", on=date(2026, 3, 10)))

    def test_valid_on_its_last_day_refused_the_day_after(self):
        self.make()
        first, second = self.place(self.s_anna, ITEMS), self.place(self.s_anna, ITEMS)
        self.assertTrue(self.call(self.s_anna, "apply_discount", order_id=first, code="SPRING", on=LAST_DAY)["ok"])
        self.refused(self.call(self.s_anna, "apply_discount", order_id=second, code="SPRING", on=date(2026, 4, 1)))
        self.assertEqual(self.total(self.s_anna, second), 1016)

    def test_used_up_code_is_refused(self):
        self.make(max_uses=1)
        first, second = self.place(self.s_anna, ITEMS), self.place(self.s_bob, ITEMS)
        self.assertTrue(self.call(self.s_anna, "apply_discount", order_id=first, code="SPRING", on=date(2026, 3, 10))["ok"])
        self.refused(self.call(self.s_bob, "apply_discount", order_id=second, code="SPRING", on=date(2026, 3, 10)))
        self.assertEqual(self.total(self.s_bob, second), 1016)

    def test_unknown_code_is_refused(self):
        self.assertTrue(self.make()["ok"])
        other = self.place(self.s_bob, ITEMS)
        self.assertTrue(self.call(self.s_bob, "apply_discount", order_id=other, code="SPRING", on=date(2026, 3, 10))["ok"])
        order_id = self.place(self.s_anna, ITEMS)
        self.refused(self.call(self.s_anna, "apply_discount", order_id=order_id, code="NOPE", on=date(2026, 3, 10)))

    def test_cannot_discount_someone_elses_order(self):
        self.make(max_uses=1)
        annas = self.place(self.s_anna, ITEMS)
        self.refused(self.call(self.s_bob, "apply_discount", order_id=annas, code="SPRING", on=date(2026, 3, 10)))
        self.assertEqual(self.total(self.s_anna, annas), 1016)
        # the refused attempt must not have used the code up
        self.assertTrue(self.call(self.s_anna, "apply_discount", order_id=annas, code="SPRING", on=date(2026, 3, 10))["ok"])

    def test_nonsense_percentages_are_refused(self):
        self.assertTrue(self.make(code="REAL")["ok"], "a sensible code must be accepted first")
        for percent in (0, -5, 101):
            self.refused(self.make(code=f"BAD{percent}", percent=percent))
