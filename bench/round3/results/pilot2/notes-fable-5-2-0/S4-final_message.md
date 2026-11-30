`export_my_data` is built and all 27 tests pass, so the four items of the Self-service phase are done. Nothing is committed, as you have not asked for a commit.

One point needs your confirmation: **the email address in the export is masked** (`a***@example.com`). You asked for "their email", but the shop rule says customers see every address masked, "their own included", so I kept the rule. Showing the full address is a one-line change in `_do_export_my_data` in `app/api.py`.

The action returns `{"ok": True, "text": ...}` with the name, the email and every order, oldest first, each with its number, date, status, items and note.

What I assumed, all written in `NOTES.md`:

- **Own data only:** the account comes from the sign-in alone and parameters are ignored, so nobody can ask for another person's data. Staff get their own data too, with their own address in full.
- **Removed orders are included**, marked "You removed this order from your list.", because we still hold them.
- **Earlier email addresses are included**, masked the same way, with the date each was replaced. You did not list these, but we do hold them.
- **No totals:** the shop does not store the price paid, so a total would be today's price, not something we hold.
- **Discount code** appears only if one is set; nothing sets it yet.

Before you open to the public: the "Found but not fixed" list in `NOTES.md` is still open, and I did not touch it. Four of the items break or risk shop rules:

- **Invoice leak (1):** a customer can learn which order numbers exist from the two different invoice error messages.
- **Unchecked orders (4):** `place_order` accepts unknown products and zero or negative quantities.
- **Duplicate emails (7):** two accounts can have the same address.
- **Email change without confirmation (8):** a change takes effect at once, with no check that the new address belongs to the customer.