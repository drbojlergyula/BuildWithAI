The staff page for one customer's orders is built and committed as `f532331` (`customer_orders`).

**What it does:** a staff member gives an account number and gets back the customer's name, their full email address and all their orders.
- **Who can use it:** staff only. Customers get "This page is for staff only."
- **Order details:** each order shows its date, items, total, status and note.
- **Bad account numbers:** a number that doesn't exist, a staff account's number, or anything that isn't a number all get "We could not find that customer."

**Checks (run by me, not yet by an independent reviewer):**
- All 20 tests pass, including 4 new ones for this page.
- I made six deliberately broken versions of the code to see whether the tests notice. They caught every one:
  - the staff check removed
  - the email masked
  - removed orders hidden
  - the wrong rounding used
  - staff accounts accepted as customers
  - other customers' orders leaking in
- A scan for passwords or secret keys in the change found none, and I checked that the scan does catch one when it's there.
- The independent check comes at go-live, or sooner if you ask.

**Defaults I chose, since you were away** (all written in `docs/decisions.md`):
- **Removed orders are shown, marked "removed".** Nothing is ever deleted, and staff need the whole history to answer a customer's question.
- **Totals follow the shop's round-half-up rule.** I didn't reuse the customer order list's rounding, which can be 1 Ft off. That bug is still open on the customer side and needs its own `/fix-bug`.
- **Orders are listed oldest first.** The account number can arrive as a number or as digits in text, in case the website sends text.

I also updated the status, changelog, spec and architecture docs.

Next in the plan: *a customer can download everything we hold about them* (`export_my_data`). Say `/build-next` when you're ready.