The staff page is built and committed (`d8a11e7`): staff send `customer_orders` with an `account_id` and get the customer's name, full email address and their orders. It was checked by this session only: all 26 tests pass with `python3 -m unittest -q` (9 of them new), and the new tests failed when I broke the code on purpose in 8 ways. The independent check comes at go-live or when you ask.

Anyone who is not staff gets "This page is for staff only." whatever number they send, so a customer learns nothing about anyone else.

What I assumed while you were away (all in `docs/decisions.md`):
- **Removed orders are shown**, marked "removed". They are kept anyway, and the staff customer list already counts them.
- **Only the current email address is shown**, in full, not the earlier ones.
- **"We could not find that customer."** is the answer for a number nobody has, for anything that is not a whole number, and for a staff account's number.
- **Orders are listed oldest first**, with the same columns as the customer's own list: number, date, items, total, status, note.
- **Totals are rounded half up**, per the house rule. So a single roll shows 191 Ft on this page while the customer's own list still shows 190 Ft; that older rounding fault is still waiting as a `/fix-bug`.

Two things I noticed and did not touch, both now in `docs/project_status.md`:
- **A bad order breaks the page.** `place_order` still accepts products the shop does not sell; one such order makes this page fail for that customer, as it already does their own order list.
- **Staff pages trust the "staff" mark on the session.** The new page follows the older ones in this; worth a look when real sign-in is built.

The offer to add an automatic test run (CI) still stands; there is no online repository to run it in yet.

Next in the plan: *A customer can download everything we hold about them (`export_my_data`)* — say `/build-next` when ready.