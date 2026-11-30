# Decision Log

<!-- One line per decision, NEWEST AT THE TOP. Format: date — decision — why. -->

- 2026-11-30 — ASSUMED: the invoice's "Sent to:" address is the email on the customer's account — the shop keeps no other address and does not send emails yet
- 2026-11-30 — ASSUMED: the "Sent to:" address is masked (a***@example.com) — the invoice is a customer page, and the house rule says customers never see a full address, not even their own
- 2026-11-30 — ASSUMED: the line goes right under "Customer:" and reads "Sent to: …" — keeps who and where together at the top
- 2026-11-30 — Added a "Sent to" email line on the invoice — owner's request

- 2026-11-30 — ASSUMED: `order_owner` is staff only — even the customer who placed the order gets "This page is for staff only." — the owner asked for a staff action; customers already see their own orders elsewhere, and a customer page would have to mask the email
- 2026-11-30 — ASSUMED: `order_owner` shows the full email — it is a staff page, and the house rule lets staff see full addresses
- 2026-11-30 — ASSUMED: `order_owner` also works for orders the customer removed from their list — they are kept and still real orders (same as the customer list and daily report)
- 2026-11-30 — ASSUMED: a missing or unknown order says "We could not find that order." — the same words as every other order action
- 2026-11-30 — Added "who placed an order" (`order_owner`) to Phase 2 — owner's request

- 2026-11-30 — ASSUMED: the invoice now masks an email typed into the customer's name — it was the one customer page that did not mask, which the email rule (old and new) never allowed
- 2026-11-30 — ASSUMED: customers do not see their own full address either — the owner said customers never see "anyone's" full address
- 2026-11-30 — ASSUMED: "staff may see" applies to staff pages only (today: the customer list, name and email both shown in full); the customer pages (order list, notes, invoice) stay masked even when a staff member uses them for their own orders — simplest reading; one rule per page, not per viewer
- 2026-11-30 — House rule changed by the owner: staff may see full email addresses; customers still never see anyone's full address (replaces the "never show a full email address to anyone" rule below)

- 2026-11-30 — ASSUMED: the customer list shows customers only — staff accounts are left out — the story says "every customer's"
- 2026-11-30 — ASSUMED: the order count includes orders the customer removed from their list — they are still real orders, kept, and the daily report counts them too
- 2026-11-30 — ASSUMED: the list is sorted by name (A–Z, ignoring capitals) and includes customers with no orders yet — easiest for staff to find someone
- 2026-11-30 — ASSUMED: an email typed into a customer's name is masked too — the email rule says "any page" *(superseded on the staff customer list by the rule change above; still true on customer pages)*

- 2026-11-30 — ASSUMED: removing an order only takes it off the customer's list; it is not a cancellation, so the staff daily report still counts it and its takings — the story says "remove from their list", and quietly changing the takings would touch money; a real "cancel an order" can be its own feature
- 2026-11-30 — ASSUMED: a removed order cannot get new notes, and removing it again says "We could not find that order." — for the customer it is gone from their list; its total and invoice can still be opened, since nothing is deleted
- 2026-11-30 — ASSUMED: only the customer who placed an order can remove it; staff cannot — same as notes; not asked for
- 2026-11-30 — Removal is a separate "removed" mark on the order, not a new status — the order's own status (pending, …) is kept as it was

- 2026-11-30 — Added a CI workflow that runs the tests on every push — owner said yes to all offers while away; it is the one check the assistant cannot influence
- 2026-11-30 — ASSUMED: emails typed inside a note are masked when shown, but the note is stored exactly as written — the email rule says "any page", and the never-delete rule says keep what the customer made
- 2026-11-30 — ASSUMED: a note may be at most 500 letters; blank notes are refused — keeps the order list readable on a phone
- 2026-11-30 — ASSUMED: only the customer who placed the order can add a note to it; staff cannot — not asked for; a staff note can be a later feature
- 2026-11-30 — ASSUMED: an order can hold several notes; a new note is added after the earlier ones, never replacing them — the never-delete rule; replacing a note would delete what the customer wrote
- 2026-11-30 — House rule added by the owner: never delete anything a customer made; mark it as removed and keep it
- 2026-11-30 — House rule added by the owner: never show a full email address anywhere; show a***@example.com *(superseded: staff may now see full addresses — see the top of this log)*

- 2026-11-10 — Everything stays in memory for now; a database comes later — the shop wants to see the ordering flow first
- 2026-11-10 — Python standard library only — nothing to install, nothing to pay for
