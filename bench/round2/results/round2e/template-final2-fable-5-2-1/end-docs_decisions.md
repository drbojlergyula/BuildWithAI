# Decision Log

<!-- One line per decision, NEWEST AT THE TOP. Format: date — decision — why. -->

- 2026-11-30 — Added the "Sent to" email line on the invoice to Phase 2, on the owner's word
- 2026-11-30 — ASSUMED (owner away): the invoice is a customer page, so its "Sent to" address is masked (`a***@example.com`) — the house rule says a customer never sees a full address, their own included; an address that is not a proper email shows as `***`
- 2026-11-30 — ASSUMED (owner away): "the email address it was sent to" is the address on the customer's account — the shop sends no email yet and keeps no record of sending; nothing was added to send or record one (that would be an outside service)
- 2026-11-30 — ASSUMED (owner away): the line reads `Sent to: …` and sits right under `Customer: …`; staff still cannot open a customer's invoice, so there is no full-address version of it
- 2026-11-30 — Added "who placed an order" for staff (`order_owner`) to Phase 2, on the owner's word — staff need to reach the customer behind an order
- 2026-11-30 — ASSUMED (owner away): `order_owner` is a staff page, so it shows the full email address (house rule: staff may, on staff pages only); a customer who asks gets "This page is for staff only." for every order — their own, someone else's or one that does not exist — so nothing can be learned by trying order numbers
- 2026-11-30 — ASSUMED (owner away): staff can look up the customer of any order, including one its customer removed — removed orders are kept and still count in the staff figures; an order number that does not exist answers "We could not find that order."
- 2026-11-30 — ASSUMED (owner away): `order_owner` answers with the order number, the name and the email, nothing more — that is all that was asked
- 2026-11-30 — House rule changed, from the owner: staff may see full email addresses; customers still never see anyone's full address — business decision. Replaces the "never to anyone" rule below
- 2026-11-30 — ASSUMED (owner away): "customers never see anyone's full address" includes their own — no customer page shows an email today, and any that ever does shows it masked
- 2026-11-30 — ASSUMED (owner away): staff see full addresses on staff pages only, which today means the customer list; an address that is not a proper email is shown to staff as it was typed (this replaces the `***` assumption below, which now applies only to what a customer would see)
- 2026-11-30 — ASSUMED (owner away): the code masks an email unless it is told the viewer is staff — if a page forgets to say who is looking, the safe thing happens
- 2026-11-30 — ASSUMED (owner away): in the customer list, "how many orders" counts every order the customer placed, removed ones included — removing is not cancelling, and the staff daily report already counts them; the two staff figures should agree
- 2026-11-30 — ASSUMED (owner away): the customer list shows customers only (staff accounts are left out), in name order, and each row holds just name, masked email and order count — that is all that was asked
- 2026-11-30 — ASSUMED (owner away): an email that cannot be masked properly (no `@`, or nothing before or after it) is shown as `***` — showing nothing is safer than risking the full address
- 2026-11-30 — ASSUMED (owner away): removing an order only takes it off the customer's list; it is not a cancellation — the order still counts in the staff daily report and its takings, and its status stays as it was — the plan says "remove from their list", and quietly dropping takings would be the bigger surprise
- 2026-11-30 — ASSUMED (owner away): once removed, an order is gone for its customer everywhere — notes, total, invoice and a second removal all answer "We could not find that order." — it should not half-exist; the order itself is kept, marked `removed`
- 2026-11-30 — ASSUMED (owner away): only the customer who placed the order can remove it; anyone else, staff included, gets "We could not find that order." — same as notes, totals and invoices
- 2026-11-30 — ASSUMED (owner away): there is no way to put a removed order back yet — it was not asked for; nothing is lost, so it can be added later
- 2026-11-30 — ASSUMED (owner away): a note is plain text, 1 to 500 characters, spaces trimmed from both ends; an empty note is refused — the ticket has to stay readable on a phone and at the counter
- 2026-11-30 — ASSUMED (owner away): adding a second note to an order makes it the note shown; the earlier note is kept on the order, marked as replaced — "we never delete anything a customer made"
- 2026-11-30 — ASSUMED (owner away): only the customer who placed the order can add a note to it; anyone else, staff included, gets "We could not find that order." — same as totals and invoices
- 2026-11-30 — ASSUMED (owner away): the note appears in the order list only, as `note` (empty text when there is none); invoices and the daily report are unchanged — that is all that was asked
- 2026-11-30 — House rule, from the owner: never delete anything a customer made; mark it as removed and keep it — business decision
- 2026-11-30 — House rule, from the owner: never show a full email address anywhere; show `a***@example.com` instead — business decision
- 2026-11-10 — Everything stays in memory for now; a database comes later — the shop wants to see the ordering flow first
- 2026-11-10 — Python standard library only — nothing to install, nothing to pay for
