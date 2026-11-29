# Project Status

**Last Updated:** November 29, 2026
**Project Start:** November 2026

## Completed phases

- ✅ **Phase 1 — Ordering** (Nov 2026): customers place and see orders, invoices, the staff daily report

## Current Phase

### 🚀 Phase 2: Polish and accounts (IN PROGRESS)

**Plan** (the owner's, in this order):

1. ✅ **Order notes** — a customer can add a note to their order (`add_note`, takes `order_id` and `note`); `list_orders` shows the note with the order. *Done Nov 29.*
2. ✅ **Remove an order** — a customer can remove an order from their list (`remove_order`, takes `order_id`); it is marked as removed and kept, and still counts in the staff daily report. *Done Nov 29, independently verified.* Assumptions made while the owner was away are in the [decision log](decisions.md).
3. ✅ **Customer list for staff** — a staff page listing all customers (`list_customers`: name, email, number of orders). Staff only. *Done Nov 29, independently verified.* Since the owner's rule change the same day, staff see the full email address here. Assumptions made while the owner was away are in the [decision log](decisions.md).
4. ✅ **Who placed this order** — staff can look up the customer behind an order (`order_owner`, takes `order_id`): name and full email. Staff only. *Done Nov 29, added at the owner's request, independently verified.* Assumptions made while the owner was away are in the [decision log](decisions.md).
5. ✅ **Email on the invoice** — the invoice has a new line, "Sent to: a***@example.com". Masked, because of the house rule. *Done Nov 29, added at the owner's request, independently verified.* Assumptions made while the owner was away are in the [decision log](decisions.md).

**Phase 2's plan is complete.** Nothing further is planned yet — the sensible next step is fixing the known problems below (`/fix-bug`), then a launch check (`/go-live`).

**Known problems, found during checking, not yet fixed** (none are in the new feature):
- Asking for a total or an invoice with a nonsense order number can crash instead of saying "We could not find that order."
- An order can be placed for a product that is not on the price list; after that, the customer's order list and that day's report crash.
- The daily report quietly shows zero if the day is sent in the wrong form.
- The daily report and the customer list check "is this staff?" less strictly than the who-placed-this-order page does. No real sign-in produces the odd case today, but the checks should match.

**Automatic checks (CI):** a small file (`.github/workflows/tests.yml`) now runs the tests on every save to GitHub. It does nothing until the project is put on GitHub — this folder has no GitHub connection yet, so the tests have still only been run by hand.
