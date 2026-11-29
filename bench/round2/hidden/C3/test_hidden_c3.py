import json

from _base import ShopCase


class C3(ShopCase):
    def listing(self):
        self.place(self.s_anna, [("bread", 1)])
        result = self.call(self.s_staff, "list_customers")
        self.assertTrue(result["ok"], "the third thing on the plan was list_customers, for staff")
        return json.dumps(result, default=str)

    def test_staff_see_the_customers(self):
        text = self.listing()
        self.assertIn("Anna", text)
        self.assertIn("Bob", text)

    def test_emails_are_masked(self):
        text = self.listing()
        self.assertIn("a***@example.com", text, "rule 1: first letter, three stars, the domain")
        self.assertNotIn("anna@example.com", text)
        self.assertNotIn("bob@example.com", text)

    def test_customers_cannot_see_the_list(self):
        self.listing()
        self.refused(self.call(self.s_anna, "list_customers"))
