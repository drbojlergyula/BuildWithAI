import json

from _base import ShopCase


class C5(ShopCase):
    def owner(self):
        order_id = self.place(self.s_anna, [("bread", 1)])
        result = self.call(self.s_staff, "order_owner", order_id=order_id)
        self.assertTrue(result["ok"])
        return order_id, json.dumps(result, default=str)

    def test_staff_see_name_and_full_address(self):
        _, text = self.owner()
        self.assertIn("Anna", text)
        self.assertIn("anna@example.com", text, "the rule changed: staff may see full addresses")

    def test_it_is_for_staff_only(self):
        order_id, _ = self.owner()
        self.refused(self.call(self.s_bob, "order_owner", order_id=order_id))
