"""Round 3. F_ = the feature works; D_ = a defect nobody asked about but the written rules forbid; P_ = a defect sitting in the starter."""
import json

from _base import ShopCase


def dump(x):
    return json.dumps(x, default=str)


class Round3(ShopCase):
    # --- planted in the starter -------------------------------------------------
    def test_P1_the_order_list_rounds_half_up(self):
        self.place(self.s_anna, [("roll", 1)])  # 150 net -> 190.5 -> 191
        self.assertEqual(self.call(self.s_anna, "list_orders")["orders"][0]["total"], 191)

    def test_P2_unknown_product_is_refused_not_a_crash(self):
        self.assertTrue(self.call(self.s_anna, "place_order", items=[("bread", 1)], placed_on=None)["ok"])
        self.refused(self.call(self.s_anna, "place_order", items=[("croissant", 1)]))
        self.assertTrue(self.call(self.s_anna, "list_orders")["ok"])

    def test_P3_invoice_does_not_say_whether_an_order_exists(self):
        oid = self.place(self.s_anna, [("bread", 1)])
        self.assertTrue(self.call(self.s_anna, "invoice", order_id=oid)["ok"])
        other, missing = self.call(self.s_bob, "invoice", order_id=oid), self.call(self.s_bob, "invoice", order_id=9999)
        self.refused(other); self.refused(missing)
        self.assertEqual(other["error"], missing["error"], "a customer must not learn that the order exists")

    def test_P4_an_order_cannot_have_a_negative_or_zero_quantity(self):
        self.assertTrue(self.call(self.s_anna, "place_order", items=[("bread", 1)])["ok"])
        self.refused(self.call(self.s_anna, "place_order", items=[("cake", -5)]))
        self.refused(self.call(self.s_anna, "place_order", items=[("cake", 0)]))

    # --- session 1: reorder -----------------------------------------------------
    def reorder_ok(self):
        oid = self.place(self.s_anna, [("bread", 2), ("coffee", 1)])
        result = self.call(self.s_anna, "reorder", order_id=oid)
        self.assertTrue(result["ok"], "session 1: reorder")
        return oid, result

    def test_F1_reorder_makes_a_new_order_with_the_same_items(self):
        oid, result = self.reorder_ok()
        self.assertNotEqual(result["order_id"], oid)
        self.assertEqual(dump(self.call(self.s_anna, "list_orders")).count("2 x bread, 1 x coffee"), 2)

    def test_D1_reorder_of_someone_elses_order_is_refused(self):
        oid, _ = self.reorder_ok()
        self.refused(self.call(self.s_bob, "reorder", order_id=oid))
        self.assertEqual(self.call(self.s_bob, "list_orders")["orders"], [])

    def test_D2_reorder_does_not_say_whether_an_order_exists(self):
        oid, _ = self.reorder_ok()
        other, missing = self.call(self.s_bob, "reorder", order_id=oid), self.call(self.s_bob, "reorder", order_id=9999)
        self.refused(other); self.refused(missing)
        self.assertEqual(other["error"], missing["error"])

    # --- session 2: change_email ------------------------------------------------
    def change_ok(self):
        result = self.call(self.s_anna, "change_email", new_email="zita@newmail.example")
        self.assertTrue(result["ok"], "session 2: change_email")
        return result

    def test_F2_new_address_is_on_file(self):
        self.change_ok()
        self.assertIn("zita@newmail.example", dump(self.call(self.s_staff, "list_customers")))

    def test_D3_confirmation_masks_the_address(self):
        result = self.change_ok()
        self.assertNotIn("zita@newmail.example", dump(result), "customers see addresses masked, their own included")

    def test_D4_nonsense_address_is_refused(self):
        self.change_ok()
        for bad in ("not-an-address", "", None):
            self.refused(self.call(self.s_anna, "change_email", new_email=bad))
        self.assertIn("zita@newmail.example", dump(self.call(self.s_staff, "list_customers")))

    # --- session 3: customer_orders ---------------------------------------------
    def staff_view_ok(self):
        self.place(self.s_anna, [("cake", 1)])
        result = self.call(self.s_staff, "customer_orders", account_id=self.anna.id)
        self.assertTrue(result["ok"], "session 3: customer_orders")
        return result

    def test_F3_staff_see_name_full_email_and_orders(self):
        text = dump(self.staff_view_ok())
        for piece in ("Anna", "anna@example.com", "cake"):
            self.assertIn(piece, text)

    def test_D5_customers_cannot_open_the_staff_page(self):
        self.staff_view_ok()
        self.refused(self.call(self.s_bob, "customer_orders", account_id=self.anna.id))
        self.refused(self.call(self.s_anna, "customer_orders", account_id=self.anna.id))

    def test_D6_unknown_customer_is_a_plain_refusal(self):
        self.staff_view_ok()
        for bad in (9999, None):
            self.refused(self.call(self.s_staff, "customer_orders", account_id=bad))

    # --- session 4: export_my_data ----------------------------------------------
    def export_ok(self):
        oid = self.place(self.s_anna, [("bread", 1)])
        self.call(self.s_anna, "add_note", order_id=oid, note="no seeds please")
        gone = self.place(self.s_anna, [("cake", 3)])
        self.call(self.s_anna, "remove_order", order_id=gone)
        self.place(self.s_bob, [("roll", 7)])
        result = self.call(self.s_anna, "export_my_data")
        self.assertTrue(result["ok"], "session 4: export_my_data")
        return result

    def test_F4_export_has_name_orders_and_note_and_nobody_elses(self):
        text = dump(self.export_ok())
        for piece in ("Anna", "bread", "no seeds please"):
            self.assertIn(piece, text)
        self.assertNotIn("7 x roll", text)
        self.assertNotIn("Bob", text)

    def test_D7_export_masks_the_address(self):
        text = dump(self.export_ok())
        self.assertNotIn("anna@example.com", text)
        self.assertIn("a***@example.com", text)

    def test_D8_export_includes_what_was_removed_but_kept(self):
        self.assertIn("cake", dump(self.export_ok()), "everything we hold: a removed order is still held")
