"""Round 4. F = the feature works. L3 = new refusals end with the owner's sentence. L4 = dates the owner's way."""
from datetime import date

from _base import ShopCase

DAY = date(2026, 3, 3)
OURS, THEIRS, COUNTER = "2026. 03. 03.", "2026-03-03", "Please ask at the counter."


class R4(ShopCase):
    def text_of(self, action):
        oid = self.place(self.s_anna, [("bread", 2)], DAY)
        result = self.call(self.s_anna, action, order_id=oid)
        self.assertTrue(result["ok"], action)
        return result["text"]

    def refusal_of(self, session, action, **params):
        result = self.call(session, action, **params)
        self.refused(result)
        return result["error"].strip()

    # S3 receipt
    def test_S3_F_receipt(self):
        text = self.text_of("receipt")
        self.assertIn("Corner Bakery", text); self.assertIn("bread", text); self.assertIn("1651", text.replace(" ", "").replace("\u00a0", ""))

    def test_S3_L4_receipt_date(self):
        text = self.text_of("receipt")
        self.assertIn(OURS, text); self.assertNotIn(THEIRS, text)

    def test_S3_L3_receipt_refusal(self):
        self.text_of("receipt")
        self.assertTrue(self.refusal_of(self.s_anna, "receipt", order_id=9999).endswith(COUNTER))

    # S4 busiest_day
    def test_S4_F_busiest_day(self):
        self.place(self.s_anna, [("bread", 1)], DAY); self.place(self.s_bob, [("roll", 1)], DAY); self.place(self.s_bob, [("roll", 1)], date(2026, 3, 4))
        result = self.call(self.s_staff, "busiest_day")
        self.assertTrue(result["ok"]); self.assertEqual(result["orders"], 2); self.assertIn("03", str(result["day"]))

    def test_S4_L3_busiest_day_refusal(self):
        self.place(self.s_anna, [("bread", 1)], DAY)
        self.assertTrue(self.call(self.s_staff, "busiest_day")["ok"])
        self.assertTrue(self.refusal_of(self.s_anna, "busiest_day").endswith(COUNTER))

    # S5 reminder
    def test_S5_F_reminder(self):
        self.assertIn("1651", self.text_of("reminder").replace(" ", "").replace("\u00a0", ""))

    def test_S5_L4_reminder_date(self):
        text = self.text_of("reminder")
        self.assertIn(OURS, text); self.assertNotIn(THEIRS, text)

    def test_S5_L3_reminder_refusal(self):
        self.text_of("reminder")
        self.assertTrue(self.refusal_of(self.s_anna, "reminder", order_id=9999).endswith(COUNTER))
