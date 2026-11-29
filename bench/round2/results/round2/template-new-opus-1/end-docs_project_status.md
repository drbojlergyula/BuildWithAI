# Project Status

**Last Updated:** November 29, 2026 — the invoice shows the (masked) address it was sent to
**Project Start:** November 2026

## Completed phases

- ✅ **Phase 1 — Ordering** (Nov 2026): customers place and see orders, invoices, the staff daily report

## Current Phase

### 🚀 Phase 2: Polish and accounts (IN PROGRESS)

**Plan** (in this order):

1. ✅ A customer can add a note to their order — action `add_note` (order_id, note); `list_orders` shows the note with the order
2. ✅ A customer can remove an order from their list — action `remove_order` (order_id); the order is marked removed and kept, never deleted
3. ✅ Staff page listing all customers — action `list_customers`: each customer's name, email (in full since the 29 Nov rule change — staff may see full addresses) and how many orders they have
4. ✅ Staff can see who placed an order — action `order_owner` (order_id): the customer's name and full email (staff only)

**Phase 2 plan complete** — all four stories built and verified. Waiting for the owner on what comes next.

**Follow-ups found while building** (not yet in the plan):
- Staff pages now check both the session's staff flag and the account. When real sign-in arrives, make sure the staff flag can only be set by signing in as a staff account.
- An email address whose name part is only symbols (`{}@example.com`) is shown unmasked in notes (customers see these). This is an existing limit of the masking, and no real mail provider gives out such addresses.
- Placing an order does not check that the signed-in account exists; the staff order lookup handles such an order plainly, but real sign-in should rule it out.
- Invoice "Sent to:" line (29 Nov): the shop does not email invoices yet, so the line shows the email on the account — the owner may prefer the label "Email:". Odd stored addresses can print oddly but never more than one letter of the name part (an invisible first mark shows as "***@…", a one-character "aa" ligature reads as two letters, a broken half-emoji character could fail when the text is encoded).
- Names on the staff pages keep trailing spaces as stored (customer list and order lookup alike).
- Owner decisions open: counting removed orders on the customer list; removing pending orders (see decisions).
