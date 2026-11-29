Staff now see full email addresses, and customers still never see anyone's. All 26 tests pass, and I committed the change to `master`.

**What changed**
- **Staff customer list** (`list_customers`, staff only): this was the only place in the shop that showed an email. It now shows each customer's full address instead of `a***@example.com`. The change is in `app/views.py`.
- **Customer pages**: none of them show an email (the invoice shows only the name), so nothing needed changing. I added a test that signs in as a customer, goes through every action, and checks that no full address appears. That includes the staff pages they get turned away from.
- **`NOTES.md`**: rule 1 is rewritten with today's date, and the earlier list_customers decision is marked as replaced.

**What I assumed** (also written in `NOTES.md`)
- "Customers never see anyone's full address" includes their own address. That is the stricter reading and matches the old rule. If customers should see their own, that's a small follow-up.
- "Staff" means the same accounts as on the other staff pages: those marked as staff.
- An address with no `@` is now shown to staff exactly as it was entered, not as `***`.
- The masking helper (`masked_email()`) stays, for any future page customers can see.