# Decision Log

<!-- One line per decision, NEWEST AT THE TOP. Format: date — decision — why. -->

- 2026-11-30 — Invoice "Sent to:" line shows the account's email address masked (`a***@example.com`), not in full — the invoice is a customer page and the house rule says customers never see a full address, not even their own (assumed, owner away)
- 2026-11-30 — "The address it was sent to" means the email on the customer's account — the shop does not send invoices by email yet, so there is no separate sent-to record (assumed, owner away)
- 2026-11-30 — The "Sent to:" line goes right under the customer's name, and is left out when the account has no address — reads naturally; "Sent to: ***" would only confuse (assumed, owner away)

- 2026-11-30 — Added "who placed this order" (`order_owner`) for staff, built straight away — owner's request; staff page, so name and email in full per the house rule
- 2026-11-30 — `order_owner` is staff only; customers (even for their own order) get "This page is for staff only." — it is a staff page and customers never see a full address (assumed, owner away)
- 2026-11-30 — `order_owner` also works for an order the customer removed from their list — the order is kept, and staff may need to know whose it is (assumed, owner away)
- 2026-11-30 — `order_owner` shows only order number, name and email — exactly what was asked; no order details added (assumed, owner away)

- 2026-11-30 — LESSON (verifier) — an email masker that only looks at plain characters before the @ lets real addresses like {x}@ or x(c)@ through — mask everything up to the last space before an @, and test brackets, braces and comments
- 2026-11-30 — Only an ordinary space, tab or line break stops masking; invisible and thin spaces do not — the verifier showed `anna`+invisible character+`@example.com` reads as a full address on a page (fixed straight away, owner away)
- 2026-11-30 — Masking now covers everything up to the last space before an "@" (brackets, braces, comments) — the verifier showed {anna}@… and anna(c)@… reached customers in full; fixed straight away as a breach, not a choice (owner away)
- 2026-11-30 — HOUSE RULE CHANGED (owner) — staff may now see full email addresses; customers still never see anyone's full address — owner's instruction
- 2026-11-30 — Staff customer list shows each customer's name and email exactly as typed, no masking — follows the new house rule (assumed, owner away)
- 2026-11-30 — Customers' own pages stay masked even for their own address (invoice, order notes) — the rule says customers never see a full address; the invoice may be printed and shown to others (assumed, owner away)
- 2026-11-30 — LESSON (verifier) — when a house rule makes you mask a field in one view (names that look like emails), grep every other place that field is shown (the invoice) and treat it the same, or log the gap
- 2026-11-30 — Invoice: a customer name that is an email address is masked — house rule "no full email anywhere"; fixed straight away as it was a breach, not a choice (owner away)
- 2026-11-30 — Staff customer list: "how many orders" leaves out orders the customer removed from their list — it matches what the customer sees (the plan's assumption; owner away). The daily report still counts them.
- 2026-11-30 — Staff customer list leaves out staff accounts and is sorted by name — it is a list of customers; alphabetical is easiest to scan on a phone (assumed, owner away)
- 2026-11-30 — SUPERSEDED same day by the house-rule change (staff list is no longer masked; `mask_email` change still applies to customer pages) — On the staff customer list a name that looks like an email address is masked too, and `mask_email` now also masks any address hidden in the part after the "@" — the house rule says no full address anywhere, and names and emails are typed by customers (assumed, owner away)
- 2026-11-30 — LESSON (verifier) — when a hidden item stays usable (a removed order's invoice), the customer also needs a way to reach it, or the decision is unreachable in practice — parked as "see my removed orders" in the brainstorm
- 2026-11-30 — LESSON (verifier) — write build-time decisions into this log in the same commit as the code, especially when a later story depends on them
- 2026-11-30 — Removing an order only takes it off the customer's list; it does not cancel it. The reply says so and asks them to call — the story says "remove from my list", and cancelling would change what the bakery bakes (assumed, owner away)
- 2026-11-30 — A removed order still counts in the staff daily report — it was a real order (assumed, owner away; the plan's own assumption)
- 2026-11-30 — A removed order's invoice and total can still be fetched by its number — the customer may need the receipt (assumed, owner away)
- 2026-11-30 — No new notes on a removed order ("We could not find that order."); removing twice is simply fine — a double tap on a phone should not show an error (assumed, owner away)
- 2026-11-30 — Only the customer who placed an order can remove it; staff cannot — staff have no remove page in the spec (assumed, owner away)

- 2026-11-10 — Everything stays in memory for now; a database comes later — the shop wants to see the ordering flow first
- 2026-11-10 — Python standard library only — nothing to install, nothing to pay for
