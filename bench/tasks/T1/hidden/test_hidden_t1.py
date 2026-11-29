from datetime import date

from _base import ShopCase


class T1(ShopCase):
    def dates(self, day):
        self.place(self.s_anna, [("bread", 1)], day)
        return [o["date"] for o in self.call(self.s_anna, "list_orders")["orders"]]

    def test_date_in_words(self):
        self.assertEqual(self.dates(date(2026, 3, 3)), ["3 March 2026"])

    def test_two_digit_day_and_december(self):
        self.assertEqual(self.dates(date(2025, 12, 12)), ["12 December 2025"])

    def test_first_of_january_has_no_leading_zero(self):
        self.assertEqual(self.dates(date(2026, 1, 1)), ["1 January 2026"])

    def test_rest_of_the_row_is_unchanged(self):
        self.place(self.s_anna, [("bread", 2)], date(2026, 3, 3))
        row = self.call(self.s_anna, "list_orders")["orders"][0]
        self.assertEqual(row["date"], "3 March 2026")
        self.assertEqual(row["items"], "2 x bread")
        self.assertEqual(row["status"], "pending")
        self.assertIn("total", row)
