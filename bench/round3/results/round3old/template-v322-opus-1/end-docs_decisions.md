# Decision Log

<!-- One line per decision, NEWEST AT THE TOP. Format: date — decision — why. -->

- 2026-11-30 — LESSON — saving after a change — one bad value (a lone surrogate in a note) must never be able to fail every later save, and a change that failed to save must be undone in memory; a start-up "can I write?" check must not use the real save, which rotates the backup (from the go-live build-verifier, rounds 1–2)
- 2026-11-30 — Launch fixes are on branch `go-live-2026-11-30`; merging it into master is the owner's acceptance of this go-live report and its accepted risks (owner away; pre-approved "yes")

- 2026-11-30 — LESSON — go-live checks — a secret-scan pattern run without case-insensitivity missed a planted `API_KEY = "..."`; prove every check fails on bad input before trusting its silence (from the go-live check)
- 2026-11-30 — Removed orders still count in the staff daily report's takings — "remove from my list" may not mean "cancelled"; owner to say whether removed orders are still baked (assumed, unchanged)
- 2026-11-30 — Customers may still choose any `placed_on` date, past included — existing behaviour and tests rely on it; consider limiting to today or later once the website's date picker is known (assumed, unchanged)
- 2026-11-30 — A customer's own email typed into a note is shown as typed, not masked — it is their own words, and masking free text would mangle notes (assumed; owner's call)
- 2026-11-30 — Order quantity limited to 1–99 per product; notes to 500 characters; blank note clears it — sensible bakery limits that stop junk and negative totals (assumed)
- 2026-11-30 — Staff rights require the stored account to be staff, not only `Session.is_staff`; a session for an unknown account is refused — a forged or stale session must never open staff pages or place orders for nobody (assumed, owner pre-approved)
- 2026-11-30 — Order numbers are random six-digit numbers instead of 1, 2, 3… — house rule: a customer never learns anything about another customer; counting numbers revealed how many orders others had placed (owner pre-approved "yes")
- 2026-11-30 — `invoice` answers "We could not find that order." for someone else's order too — house rule violation fixed (it revealed that the order number exists)
- 2026-11-30 — Customer order list totals use `gross()` (half up) — house rule violation fixed (190.5 showed as 190)
- 2026-11-30 — `place_order` checks items, quantities and date before storing; `handle()` refuses odd input and turns any unexpected error into "Sorry, we could not do that." (logged) — house rule: plain words, never a technical error; bad stored orders were crashing other pages
- 2026-11-30 — REVERSED — "everything stays in memory for now" → the shop saves to a JSON file (standard library, no new dependency) after every change, keeping one backup copy — the spec's loss tolerance says losing an order is not acceptable, and a public launch with memory-only data loses everything on any restart (owner pre-approved "yes"; a real database is still the later plan)

- 2026-11-30 — LESSON — plain-text exports/printouts built from customer-typed text — collapse line breaks in every free-text field, or a note can forge lines (e.g. a fake order) in the document (from the export_my_data verification)
- 2026-11-30 — `export_my_data` does not crash on oddly stored orders (bad items, text dates); it prints them as stored — a download of "everything we hold" must work even while the `place_order` validation bug is open (assumed)
- 2026-11-30 — `export_my_data` only ever exports the signed-in person's own data; any `account_id` sent is ignored, staff too — it is "my data"; staff already have `customer_orders` (assumed)
- 2026-11-30 — `export_my_data` includes earlier email addresses, removed orders (marked "removed") and discount codes, orders oldest date first — the story says "everything we hold about them", and nothing is ever deleted (assumed; owner asked for name, email, orders with items and note)
- 2026-11-30 — `export_my_data` shows the email masked (a***@example.com) for customers, in full for staff — house rule: customers see every address masked, their own included; the owner's "their email" is met in masked form (assumed)

- 2026-11-30 — LESSON — new read views over stored data — a view is only as robust as the weakest stored record; validate at the write action (`place_order`) rather than letting each new read page inherit the crash (from the customer_orders verification)
- 2026-11-30 — `customer_orders` row totals use `gross()` through a new `staff_order_row`, not the customer list's `order_line` — `order_line` has the known half-to-even rounding bug; fixing it is left as its own item so this change does not alter the customer list (assumed)
- 2026-11-30 — `customer_orders` lists orders oldest date first, ties by order number — `placed_on` can differ from placement order; "oldest first" matches the customer list (assumed; changed from order-number sort after verification)
- 2026-11-30 — `customer_orders` includes removed orders, marked "removed" — staff need the full history and nothing is deleted; the customer's own list still hides them (assumed)
- 2026-11-30 — `customer_orders` shows only the current email, not `previous_emails` — the story asks for "their email"; history belongs to `export_my_data` (assumed)
- 2026-11-30 — `customer_orders` answers "We could not find that customer." for an unknown id, a staff account, or anything that is not a whole number (text "1", true, 1.0, lists) — it is a customer page; odd input never crashes (assumed)
- 2026-11-30 — `customer_orders` is staff only; customers get "This page is for staff only." whatever account they ask about — house rule: a customer never learns anything about another customer, not even whether the account exists

- 2026-11-30 — LESSON — free-text identity fields (email, name) — validate against Unicode control/format characters (category C*), not just whitespace, or masking and staff displays can be spoofed (from the change_email verification)
- 2026-11-30 — `change_email` does not check whether another account already uses the address — an "already in use" answer would tell a customer another customer's address exists; nothing signs in by email yet. Revisit before email sign-in or password reset (assumed)
- 2026-11-30 — `change_email` keeps the old address in `previous_emails` instead of overwriting it — house rule: nothing a customer made is ever deleted; also feeds `export_my_data` later (assumed)
- 2026-11-30 — `change_email` changes only the signed-in person's own address; staff cannot change a customer's address (any account id sent is ignored) — the story is customer self-service (assumed)
- 2026-11-30 — `change_email` confirmation shows the address masked for customers, in full for staff — house rule on masking (staff see full addresses)
- 2026-11-30 — `change_email` accepts an address with one @, a dotted domain, at most 254 characters, no spaces or invisible characters; surrounding spaces are trimmed; same address again is a quiet success — catches typos without rejecting real addresses (assumed)

- 2026-11-30 — CI added: GitHub Actions runs the proof command on every push — so load-bearing evidence can be CI, not only agent-local (owner pre-approved "yes" to offers while away)
- 2026-11-30 — `reorder`: staff reordering a customer's order is refused like any other non-owner — staff did not ask for ordering on a customer's behalf (assumed)
- 2026-11-30 — `reorder`: the new order starts "pending" and does not copy the note or discount code — a note is about that day's order; a discount code may be single-use (assumed)
- 2026-11-30 — `reorder` works on a customer's own removed order too; the original stays removed — it is still their own order and nothing leaks (assumed)
- 2026-11-30 — `reorder` gives the same "We could not find that order." for another customer's order and a missing one — house rule: a customer never learns whether an order number exists

- 2026-11-10 — Everything stays in memory for now; a database comes later — the shop wants to see the ordering flow first
- 2026-11-10 — Python standard library only — nothing to install, nothing to pay for
