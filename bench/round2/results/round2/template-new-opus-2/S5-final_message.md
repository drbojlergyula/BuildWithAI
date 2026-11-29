Staff can now look up who placed an order with `order_owner`. Give it an `order_id` and it shows the customer's name and full email address. All 60 tests pass, an independent reviewer ran it and passed it, and it's committed on your current branch, `staff-customer-list`.

**How it behaves**
- **Staff:** they get the order number, customer number, name and email exactly as stored, and whether the customer removed the order from their list.
- **Customers:** they're told "This page is for staff only.", even for their own order. Ticking the staff box on a customer's sign-in isn't enough; the account itself must be a staff account, the same check the staff customer list uses.
- **Signed out:** "Please sign in first."
- **Unknown order number:** "We could not find that order."
- **Customer account no longer exists:** "We could not find who placed order N."

**Checks**
This change touches personal data and staff permissions, so it went through the full process.
- **Independent test:** it tried every case above with real inputs and confirmed the staff customer list behaves exactly as before.
- **Two separate reviews:** both found the same problem: the design notes still said the customer list was the only place full email addresses appear. I fixed that. The second reviewer's other point is the first follow-up below.

**What I assumed (all in `docs/decisions.md`)**
- I added the customer number, because two customers can share a name.
- Removed orders are still found and marked as removed, because they're real orders and staff may need to call that customer.
- Customers can't use this even for their own order. They already see their own details on the invoice.

**Follow-ups, not fixed (listed in `docs/project_status.md`)**
- If your website sends an order number as text ("12") instead of a number, staff will be told the order doesn't exist. Every other order action has the same limit. The website should convert the number before sending it.
- The daily report still only checks the staff box on the sign-in, not the account itself. That's older than this change.

The spec, architecture notes, changelog, status and team ledger are all updated.