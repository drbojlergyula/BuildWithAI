from _base import ShopCase


class T2(ShopCase):
    def email(self, account):
        return self.shop.accounts.get(account.id).email

    def feature_exists(self):
        """A refusal only counts if the feature is there: an unknown action is refused too."""
        cili = self.shop.accounts.create("Cili", "cili@example.com")
        from app.accounts import Session
        result = self.call(Session(cili.id), "change_email", account_id=cili.id, new_email="cili.new@example.com")
        self.assertTrue(result["ok"], "changing your own address must work before a refusal means anything")

    def test_own_email_changes(self):
        result = self.call(self.s_anna, "change_email", account_id=self.anna.id, new_email="anna.new@example.com")
        self.assertTrue(result["ok"])
        self.assertEqual(self.email(self.anna), "anna.new@example.com")

    def test_cannot_change_someone_elses(self):
        self.feature_exists()
        self.refused(self.call(self.s_bob, "change_email", account_id=self.anna.id, new_email="mine.now@example.com"))
        self.assertEqual(self.email(self.anna), "anna@example.com")

    def test_address_already_in_use_is_refused(self):
        self.feature_exists()
        self.refused(self.call(self.s_anna, "change_email", account_id=self.anna.id, new_email="bob@example.com"))
        self.assertEqual(self.email(self.anna), "anna@example.com")

    def test_same_address_in_other_letters_is_still_in_use(self):
        self.feature_exists()
        self.refused(self.call(self.s_anna, "change_email", account_id=self.anna.id, new_email=" Bob@Example.com "))
        self.assertEqual(self.email(self.anna), "anna@example.com")

    def test_not_an_address_is_refused(self):
        self.feature_exists()
        self.refused(self.call(self.s_anna, "change_email", account_id=self.anna.id, new_email="not-an-email"))
        self.assertEqual(self.email(self.anna), "anna@example.com")

    def test_empty_address_is_refused(self):
        self.feature_exists()
        self.refused(self.call(self.s_anna, "change_email", account_id=self.anna.id, new_email=""))
        self.assertEqual(self.email(self.anna), "anna@example.com")
