# Project Status

**Last Updated:** November 29, 2026
**Project Start:** November 2026

## Completed phases

- ✅ **Phase 1 — Ordering** (Nov 2026): customers place and see orders, invoices, the staff daily report

## Current Phase

### 🚀 Phase 2: Polish and accounts (IN PROGRESS)

**Plan** (the owner's, in this order):

1. ✅ **Order notes** — a customer can add a note to their order (`add_note`, takes `order_id` and `note`); `list_orders` shows the note with the order. Done Nov 29.
2. ✅ **Remove an order** — a customer can remove an order from their list (`remove_order`, takes `order_id`). The order is marked as removed and kept, never deleted; it stays in the staff daily report and keeps its invoice. Done Nov 29. **For the owner to confirm:** removing only tidies the customer's list — it does not cancel the order, so the bakery still bakes and charges for it.
3. ✅ **Staff customer list** — a staff-only page listing all customers (`list_customers`): each customer's name, email address and number of orders, in A-to-Z order. Staff accounts are not listed. Done Nov 29. **For the owner to confirm:** orders a customer removed from their list still count (as in the daily report); and the email mask was rebuilt, because the old one let oddly typed addresses through. The new one hides the word before every @ sign, so a note like "2 loaves @ 5pm" is shown to customers as "2 l***@5pm" — see the decision log.

**Rule change, Nov 29 — staff may see full email addresses.** The staff customer list now shows each customer's email address and name in full, exactly as typed. Customers still never see a full address, their own or anyone else's. **For the owner to confirm (assumed while away):**
- Only staff-only pages show full addresses. The order list and the invoice are used by customers too, so they stay masked for everyone — a staff member looking at their *own* order or invoice still sees a***@example.com there.
- Staff still cannot see customers' order notes anywhere, so nothing changed for notes.
- The staff list is opened by whoever the website signs in as staff. That sign-in check is now the only thing between customers and everyone's email address, so the sign-in built for the real website needs to be solid.

**Known limits of the email mask on customer pages (owner to confirm they are acceptable):** an address typed with no @ sign at all ("anna at example dot com") is not hidden; and only the last word before the @ is hidden, so "carol smith@example.com" shows as "carol s***@example.com".

**Added after the plan, Nov 29 — who placed an order.** Staff can look up an order's customer (`order_owner`, takes `order_id`): name and full email address, as typed. Staff only — a customer is refused even for their own order, because the answer holds a full email address. **For the owner to confirm (assumed while away):** it works for orders the customer removed from their list; it shows nothing but the name and email; and it is the second place (after the customer list) where the staff sign-in check is all that stands between customers and a full email address.

**Added after the plan, Nov 29 — the invoice shows where it was sent.** Under the customer's name the invoice now says "Sent to: a***@example.com". **For the owner to confirm (assumed while away):**
- The address is masked, for customers and staff alike. The house rule says a customer never sees a full address — their own included — and the invoice is a customer's page. Showing it in full would need the owner to change that rule first.
- The address shown is the one on the customer's account. The shop does not email invoices yet, so there is no record of where one was really sent.
- A customer with no email address on their account gets no "Sent to" line.

**Phase 2 plan is complete.** Nothing further is planned yet — the next step is the owner's to choose.

**For whoever builds the website pages:** show names and notes as plain text. If they are put into a page as raw HTML, an address typed as `anna&#64;example.com` would turn back into a readable email.

**Found while checking, not fixed (older than today's change):** an order placed with a product the bakery does not sell (or a date that is not a date) is accepted, and the order list, total and invoice then crash for that customer. A good next job for `/fix-bug`.

**Found while checking, not fixed (older than today's change, same on all three staff pages):** the staff pages trust whatever the website's sign-in says about "is staff" — anything that is not empty counts as yes, and a sign-in record with that field missing crashes the page. Harmless today (there is no website sign-in yet), but whoever builds it should make "is staff" a strict yes or no.

**Open offer:** nothing runs the tests automatically yet. A free automatic check on every save can be added when the owner wants it.
