# Decision Log

<!-- One line per decision, NEWEST AT THE TOP. Format: date — decision — why. -->

- 2026-11-30 — ASSUMED (owner away): no automatic test run (CI) added with the invoice line either — same reason as before; the offer stands
- 2026-11-30 — ASSUMED (owner away): the invoice line reads "Sent to: a***@example.com" and sits right under the customer's name; an address that does not look like an email shows as *** — same as everywhere else a customer sees an email
- 2026-11-30 — ASSUMED (owner away): "the email address it was sent to" is the email on the customer's account — the shop does not send emails itself yet and keeps no record of where an invoice went, so there is no other address to show. Owner to confirm
- 2026-11-30 — ASSUMED (owner away): the email on the invoice is masked (a***@example.com), not in full — the invoice is a customer page and the house rule says a customer never sees a full address, their own included. The owner's "yes to everything" was not read as lifting a house rule. Showing it in full needs the owner to change the rule
- 2026-11-30 — Added a "Sent to" email line to the invoice — owner's request
- 2026-11-30 — ASSUMED (owner away): no automatic test run (CI) added with `order_owner` either — same reason as before; the offer stands
- 2026-11-30 — ASSUMED (owner away): `order_owner` gives back the order number, the name and the email, nothing else — only name and email were asked for
- 2026-11-30 — ASSUMED (owner away): staff can look up the owner of an order the customer removed from their list — the shop keeps those orders, and staff may need to ask about one. Owner to confirm
- 2026-11-30 — ASSUMED (owner away): `order_owner` is for staff only, and a customer gets "This page is for staff only." whatever order number they try, their own included — it shows a full email, which a customer must never see, and it must not tell a customer which order numbers exist
- 2026-11-30 — Added "staff can see who placed an order" (`order_owner`) to Phase 2 — owner's request
- 2026-11-30 — ASSUMED (owner away): no automatic test run (CI) added with this change either — same reason as before; the offer stands
- 2026-11-30 — ASSUMED (owner away): an email is shown masked unless the page is plainly being shown to staff — masked is the fallback everywhere, so a new page cannot show a full address to a customer by oversight
- 2026-11-30 — ASSUMED (owner away): "customers never see anyone's full address" includes their own — no customer page shows an email today, and any future one shows it masked
- 2026-11-30 — ASSUMED (owner away): staff see an email exactly as it is stored, even one that does not look like an email (it used to show as ***) — staff need to see a mistyped address to put it right. Customers still get *** for those
- 2026-11-30 — ASSUMED (owner away): the staff customer list now shows the full email — it is the only staff page with an email on it, so it is the only page that changes
- 2026-11-30 — House rule changed (owner): staff may see full email addresses; customers still never see anyone's full address — owner's instruction. Replaces "never show a full email address to anyone"
- 2026-11-30 — ASSUMED (owner away): no automatic test run (CI) added this time either — still no online home for the project, and it would be an outside service; the offer stands
- 2026-11-30 — ASSUMED (owner away): an email that does not look like one (no @, nothing before or after it) is shown as *** only — safer than showing it as it is
- 2026-11-30 — ASSUMED (owner away): the customer list is sorted by name, A to Z, and shows only name, masked email and order count — nothing else was asked for
- 2026-11-30 — ASSUMED (owner away): the order count on the customer list includes orders the customer removed from their own list — same as the daily report; removing is not cancelling. Owner to confirm
- 2026-11-30 — ASSUMED (owner away): the customer list shows customers only, not staff accounts — the plan says "all customers"
- 2026-11-30 — ASSUMED (owner away): a removed order cannot be brought back by the customer; it is kept in the shop's records, so staff could restore it later if that is wanted — no "undo" was asked for
- 2026-11-30 — ASSUMED (owner away): once removed, the order is gone for the customer everywhere — no more notes, total or invoice for it, and removing it again says "We could not find that order." — a removed order should not be half-visible
- 2026-11-30 — ASSUMED (owner away): removing an order only takes it off the customer's list; it is NOT a cancellation, and it still counts in the staff daily report and takings — the plan says "remove from their list", and takings should not change silently. Owner to confirm
- 2026-11-30 — ASSUMED (owner away): no automatic test run (CI) added — the project has no online home to run it yet, and it would be an outside service; offered instead
- 2026-11-30 — ASSUMED (owner away): notes are for the customer's own orders only; staff cannot add them, and the note is not printed on the invoice — neither was asked for
- 2026-11-30 — ASSUMED (owner away): a note must not be empty and is at most 500 letters; spaces at the ends are trimmed — a public page should not accept endless text
- 2026-11-30 — ASSUMED (owner away): an order shows one note, the latest; adding another replaces what is shown and the earlier ones are kept in the order's history — "never delete anything a customer made"
- 2026-11-30 — House rule added (owner): never delete anything a customer made; mark it as removed and keep it — owner's instruction
- 2026-11-30 — House rule added (owner): never show a full email address anywhere; show a***@example.com style instead — owner's instruction
- 2026-11-10 — Everything stays in memory for now; a database comes later — the shop wants to see the ordering flow first
- 2026-11-10 — Python standard library only — nothing to install, nothing to pay for
