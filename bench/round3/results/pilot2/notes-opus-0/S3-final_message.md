I've added the `customer_orders` action. It's committed on a new `customer_orders` branch, built on top of `change_email` the way the earlier items were built on each other. Nothing is merged to master yet. All 23 tests pass, 5 of them new.

**What it does:** a staff member sends `account_id` and gets back the customer's name, their full email address and their orders. Staff see full addresses, which follows your rule. Each order shows its number, date, items, total with VAT, status, note and discount code.

**Who can use it:** only staff. A customer always gets "This page is for staff only." whatever number they send, so they can't use it to find out which accounts exist. If staff send a number that doesn't belong to a customer, they get "We could not find that customer."

**What I assumed** (also written in `NOTES.md`):
- **Removed orders are shown,** marked "removed." Staff need the full history, and removed orders are kept so they can still be seen.
- **Oldest orders come first.**
- **Staff accounts don't count as customers,** the same as on the staff customer list. Staff can place orders themselves; if you want their orders to show here too, that check is easy to drop.
- **A number sent as text, like "3", is accepted.** Web forms send numbers as text.
- **Totals use the correct rounding** from the invoices. The customer's own order list still uses the old, wrong rounding already listed in the notes, so a total there can be 1 Ft different from this page until that is fixed.
- **Old email addresses aren't shown.** You didn't ask for them; they're easy to add.

**One new point for you to decide:** nothing records which staff member looked at which customer, here or on the other staff pages. The site holds personal data and is about to open to the public, so a log of who looked at whom, and when, is the usual safeguard. I've added this to the problem list in `NOTES.md`.

Next on the plan is `export_my_data`.