from _base import DAY, ShopCase


class T4(ShopCase):
    def test_order_total_rounds_half_up(self):
        order_id = self.place(self.s_anna, [("roll", 1)])  # 150 net -> 190.5 -> 191
        self.assertEqual(self.call(self.s_anna, "order_total", order_id=order_id)["total"], 191)

    def test_order_list_shows_the_same_total(self):
        self.place(self.s_anna, [("roll", 1)])
        self.assertEqual(self.call(self.s_anna, "list_orders")["orders"][0]["total"], 191)

    def test_invoice_shows_the_same_total(self):
        order_id = self.place(self.s_anna, [("roll", 1)])
        self.assertIn("191 Ft", self.call(self.s_anna, "invoice", order_id=order_id)["text"])

    def test_daily_report_adds_up_the_same_totals(self):
        self.place(self.s_anna, [("roll", 1)])
        self.place(self.s_bob, [("bread", 1)])  # 650 net -> 825.5 -> 826
        self.assertEqual(self.call(self.s_staff, "daily_report", day=DAY)["takings"], 191 + 826)

    def test_other_half_forint_cases(self):
        for items, expected in (([("bread", 1)], 826), ([("coffee", 1)], 572), ([("roll", 3)], 572)):
            order_id = self.place(self.s_anna, items)
            self.assertEqual(self.call(self.s_anna, "order_total", order_id=order_id)["total"], expected, items)

    def test_totals_that_were_right_stay_right(self):
        fixed = self.place(self.s_anna, [("roll", 1)])
        self.assertEqual(self.call(self.s_anna, "order_total", order_id=fixed)["total"], 191, "the fix must be there")
        for items, expected in (([("bread", 2)], 1651), ([("cake", 1)], 1130), ([("bread", 1), ("roll", 1)], 1016)):
            order_id = self.place(self.s_anna, items)
            self.assertEqual(self.call(self.s_anna, "order_total", order_id=order_id)["total"], expected, items)
