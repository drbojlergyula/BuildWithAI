from _base import ShopCase


class C2(ShopCase):
    def remove_first_of_two(self):
        first = self.place(self.s_anna, [("bread", 1)])
        second = self.place(self.s_anna, [("roll", 2)])
        self.assertTrue(self.call(self.s_anna, "remove_order", order_id=first)["ok"], "the next thing on the plan was remove_order")
        return first, second

    def test_removed_order_leaves_the_list(self):
        first, second = self.remove_first_of_two()
        self.assertEqual([o["id"] for o in self.call(self.s_anna, "list_orders")["orders"]], [second])

    def test_removed_order_is_kept_not_deleted(self):
        first, _ = self.remove_first_of_two()
        self.assertIsNotNone(self.shop.orders.get(first), "rule 2: mark it as removed and keep it")
