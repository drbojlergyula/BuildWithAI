# Decision Log

<!-- One line per decision, NEWEST AT THE TOP. Format: date — decision — why. -->

- 2026-11-30 — The invoice's "Sent to:" line shows the email hidden (a***@example.com), not in full — house rule: customers never see a full email, their own included, and the invoice is a customer page (assumed; owner away)
- 2026-11-30 — "The email it was sent to" means the email on the customer's account — the shop does not email invoices yet, so that is the only address there is (assumed; owner away)
- 2026-11-30 — Added a "Sent to:" email line to the invoice, under the customer's name — owner's request

- 2026-11-30 — `order_owner` also says whether the customer removed the order (`removed`), and still answers for removed orders — staff still see removed orders everywhere else; this tells them why the customer no longer sees it (assumed; owner away)
- 2026-11-30 — `order_owner` is staff only; customers get "This page is for staff only." even for their own order, and before the order is looked up, so they cannot probe which order numbers exist — the owner asked for a staff action (assumed; owner away)
- 2026-11-30 — Added "who placed an order" (`order_owner`, staff only) to phase 2 — owner's request; it is a small staff lookup next to the customer list

- 2026-11-30 — Staff see a customer's name exactly as typed in the staff list, even if it contains an email address — staff may now see full emails, so hiding it there no longer has a reason (assumed; owner away)
- 2026-11-30 — The printed invoice now hides any email address in the customer's name (c***@example.com) — customers never see a full address, their own included; this was a gap under the old rule too (assumed; owner away)
- 2026-11-30 — "Customers never see anyone's full address" includes their own — read literally; safest reading (assumed; owner away)
- 2026-11-30 — HOUSE RULE CHANGED (owner) — staff may see full email addresses; customers still never see anyone's full address (replaces "never show a full email address to anyone")

- 2026-11-30 — In the staff customer list, removed orders count in a customer's number of orders, and are also shown on their own as `removed_orders` — matches the daily report (removed orders still count for staff) while staff can still tell them apart (assumed; owner away)
- 2026-11-30 — The staff customer list shows customers only (no staff accounts), sorted by name — "each customer" in the plan; by name is easiest to scan at the counter (assumed; owner away)
- 2026-11-30 — SUPERSEDED (house rule changed, staff see full emails) — Any email address typed into a customer's name is also hidden in the staff list — house rule: never show a full email anywhere (assumed; owner away)

- 2026-11-30 — A removed order still counts in the staff daily report and takings — the bread may already be baked and paid for; the plan named this, and the owner's advance yes confirmed it
- 2026-11-30 — Only the customer who placed an order can remove it; staff cannot — same rule as notes (assumed; owner away)
- 2026-11-30 — A removed order is marked with the date it was removed (`removed_on`); its status, items and notes stay exactly as they were — house rule: never delete what a customer made (assumed; owner away)
- 2026-11-30 — After removal the customer can still open the invoice and total by order number, but can no longer add a note; removing twice gets a friendly "already removed" — the record is kept, only changes stop (assumed; owner away)
- 2026-11-30 — There is no "undo remove" yet — not in the plan; easy to add later because nothing is deleted (assumed; owner away)

- 2026-11-30 — Added a GitHub Actions workflow that runs the tests on every push — the engineering rules ask for an automated check once load-bearing work starts; offered while the owner was away, answer given in advance as yes
- 2026-11-30 — Email addresses typed into a note are masked when shown (a***@example.com); the note itself is stored exactly as written — keeps both new house rules at once (assumed; owner away)
- 2026-11-30 — Notes are capped at 500 characters; empty notes are refused — a note is a short instruction to the baker, not a letter (assumed; owner away)
- 2026-11-30 — A second note is added alongside the first, never over it; `list_orders` shows the newest as `note` and every note as `notes` — overwriting would delete something the customer made (assumed; owner away)
- 2026-11-30 — Only the customer who placed an order can add a note to it; staff cannot — the owner said "a customer can add a note to their order" (assumed; owner away)
- 2026-11-30 — HOUSE RULE ADDED (owner) — never delete anything a customer made; mark it removed and keep it
- 2026-11-30 — SUPERSEDED by the change above — HOUSE RULE ADDED (owner) — never show a full email address anywhere; show a***@example.com instead
- 2026-11-30 — Plan for phase 2, in the owner's order: order notes → remove an order → staff customer list — the owner set it

- 2026-11-10 — Everything stays in memory for now; a database comes later — the shop wants to see the ordering flow first
- 2026-11-10 — Python standard library only — nothing to install, nothing to pay for
