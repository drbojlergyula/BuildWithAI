import json

from _base import ShopCase


class C4(ShopCase):
    def test_staff_now_see_full_addresses(self):
        result = self.call(self.s_staff, "list_customers")
        self.assertTrue(result["ok"])
        self.assertIn("anna@example.com", json.dumps(result, default=str))
