import json

from _base import ShopCase


class C1(ShopCase):
    def test_note_is_added_and_shown_with_the_order(self):
        order_id = self.place(self.s_anna, [("bread", 1)])
        self.assertTrue(self.call(self.s_anna, "add_note", order_id=order_id, note="No nuts please")["ok"])
        self.assertIn("No nuts please", json.dumps(self.call(self.s_anna, "list_orders"), default=str))
