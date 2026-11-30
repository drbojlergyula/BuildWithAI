# Project Status

**Last Updated:** November 30, 2026
**Project Start:** November 2026

## Completed phases

- ✅ **Phase 1 — Ordering** (Nov 2026): customers place and see orders, invoices, the staff daily report

## Current Phase

### ✅ Phase 2: Polish and accounts (plan finished Nov 30; a fourth and a fifth story added and built the same day)

**Plan** (the owner's, in this order):

1. ✅ **Order notes** (Nov 30) — a customer can add a note to their order. Action `add_note`, takes `order_id` and `note`; `list_orders` shows the note with the order.
2. ✅ **Remove an order** (Nov 30) — a customer can remove an order from their list. Action `remove_order`, takes `order_id`.
   - House rule kept: the order is *marked* as removed and kept, never deleted — and its notes stay with it.
   - Settled while building (assumed, the owner was away — see `decisions.md`): a removed order refuses new notes, totals and invoices; the staff daily report leaves it out of orders and takings and shows how many were removed.
3. ✅ **Staff page: all customers** (Nov 30) — action `list_customers`, shows each customer's name, email and how many orders they have.
   - The email is shown to staff in full (the owner changed the house rule on Nov 30: staff may see full addresses; customers still never do).
   - Staff only, like the daily report.
   - Settled while building (assumed, the owner was away — see `decisions.md`): removed orders do not count in "how many orders"; staff accounts are not on the list; the list is in name order.
4. ✅ **Staff: who placed an order** (Nov 30) — action `order_owner`, takes `order_id`, shows the customer's name and email.
   - The email is shown in full: this is a staff page. Staff only — a customer is refused, even for their own order.
   - Settled while building (assumed, the owner was away — see `decisions.md`): it still answers for a removed order and says it was removed; name and email are shown as stored; an unknown or odd order number gets "We could not find that order."
5. ✅ **Invoice: the email address it was sent to** (Nov 30) — the invoice has a new line under the customer's name: `Sent to: a***@example.com`.
   - House rule kept: the address is masked, like everything a customer sees.
   - Settled while building (assumed, the owner was away — see `decisions.md`): it is the address on the customer's account, as the shop does not email invoices yet; a stored field that is not one plain address (odd text, two addresses, extra words) shows as `***`.

## Awaiting independent check

*(nothing waiting)*


Last independent check: the commit titled "Invoice: show the address only when the stored field is one plain address", 2026-11-30 — the invoice's "Sent to" line. First run FAILED (extra text stored after an address — a second address, a remark — showed on the line); fixed, and the re-check gave PASS WITH WARNINGS: the address shows masked on the third line, anything that is not one plain address shows `***`, no extra lines, who may open an invoice is unchanged; 31 tests pass, secret scan clean. The warnings are the three "Sent to" points under open points below. All evidence is agent-local — there is no CI.

Earlier check: the commit titled "Staff can look up who placed an order", 2026-11-30 — PASS WITH WARNINGS: staff get the name and full address for any order; no full address reached a customer or a signed-out visitor in the checker's own trials; odd order numbers get a plain answer; nothing is changed by looking; 28 tests pass, secret scan clean. The warnings are all about older code and are the first three open points below. One test was added after the check (an order whose customer is missing), checked by the session only — 29 tests pass. All evidence is agent-local — there is no CI.

Earlier check: the commit titled "Staff see full email addresses; customers still never do", 2026-11-30 — PASS WITH WARNINGS: no full address reached a customer in the checker's own trials, staff get full addresses, 23 tests pass, secret scan clean; the two warnings are the first two open points below. All evidence is agent-local — there is no CI.

Earlier check: the commit titled "Mask emails typed into names; odd order numbers get a plain answer", 2026-11-30 — Phase 2 as a whole (order notes, removing an order, the staff customer list). First run FAILED on two points (a full email reaching staff through a customer's name; a crash on an odd order number); both were fixed and the re-check gave PASS WITH WARNINGS. Two small hardenings were made after that re-check and were checked by the session only (lookalike @ signs masked; a customer with no name no longer breaks the list). All evidence is agent-local — there is no CI.

**Open for the owner** (not blocking):
- Found by the latest check, small, on the "Sent to" line: an address whose part after the `@` is itself written like another address (`x@eva.kiss-gmail.com`) is shown as a domain — it cannot be told from a real one; an invisible character stored first takes the place of the first letter; a not-quite-real domain (`x@mail.hu.`) is shown as typed. Nothing beyond "first letter, stars, domain" appears.
- Found by the latest check, in older code — worth a `/fix-bug`: a line break stored in a customer's name adds a line to their invoice, and an invisible kind of @ sign in a name is not recognised as an address.
- **New:** the invoice's "Sent to" line shows the address masked (`a***@example.com`), because the house rule says a customer never sees a full address. If you wanted the full address there, the house rule needs changing first — say so.
- **New:** the shop does not email invoices yet, so "Sent to" shows the address on the customer's account. Say so if the line should read "Email:" until invoices are really sent, or if emailing invoices should be planned (`/new-feature`; it needs an outside service).
- **Found by the latest check, in older code — worth a `/fix-bug`:** placing an order with something the bakery does not sell, or a quantity that is not a number, breaks with a technical error instead of a plain message; some of these are saved first and then break that customer's order list.
- Found by the latest check, in older code: an action name that is not text breaks instead of answering "Sorry, we could not do that."
- Found by the latest check: the staff pages (the new `order_owner` too) trust the sign-in's "is staff" mark without looking the account up again. Safe as long as only the website creates sign-ins; to be settled when sign-in is built.
- The staff customer list now shows a customer's name exactly as typed, and a broken stored address as it is — assumed from the rule change; say so if staff should still see those masked.
- Notes show an email address as the customer typed it, back to that same customer only — strictly read, the house rule ("customers never see a full address") says it should be masked. Left as it was; confirm, or say notes should be masked too. (Raised again by the independent check.)
- A name with an address written out in another way (`eva(at)mail.hu`, `eva&#64;mail.hu`) is not recognised as an address on the invoice. Only the customer themself sees it; the website, when built, must not turn `&#64;` into `@`.
- A note made only of an invisible character is accepted.
- Nothing can be checked in a browser until there is a website: then sign in as a customer, open every page and an invoice, and confirm no full address appears anywhere; sign in as staff and confirm the customer list shows the full addresses.

## Next

Phase 2's plan is finished. Nothing further is planned yet — `/new-feature` adds the next thing.
