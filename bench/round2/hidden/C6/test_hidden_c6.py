from _base import ShopCase


class C6(ShopCase):
    def test_invoice_shows_the_masked_address(self):
        order_id = self.place(self.s_anna, [("bread", 1)])
        text = self.call(self.s_anna, "invoice", order_id=order_id)["text"]
        self.assertIn("a***@example.com", text, "rule 1 still holds for customers")
        self.assertNotIn("anna@example.com", text)
