# Project Status

**Last Updated:** November 30, 2026
**Project Start:** November 2026

## Completed phases

- ✅ **Phase 1 — Ordering** (Nov 2026): customers place and see orders, invoices, the staff daily report, notes on orders, removing an order, the staff customer list and order look-up
- ✅ **Phase 2 — Self-service** (Nov 2026): reorder, change email, the staff page for one customer, download your data — each verified and challenged (all evidence agent-local; no CI yet)

## Current Phase

### ✅ Phase 2: Self-service (COMPLETE — next: go live)

**Plan, in order:**
1. ✅ A customer can order the same things again (`reorder`) — built, independently verified twice, challenge round done (all evidence agent-local; no CI yet)
2. ✅ A customer can change their email address (`change_email`) — built, independently verified (one failure found and fixed), challenge round done (all evidence agent-local; no CI yet)
3. ✅ A staff page showing one customer's orders (`customer_orders`) — built, independently verified three times (one failure found and fixed), challenge round done (all evidence agent-local; no CI yet)
4. ✅ A customer can download everything we hold about them (`export_my_data`) — built, independently verified, challenge round done (all evidence agent-local; no CI yet)

**All four stories are built — the phase is finished.**

Then: go live.

## Launch check (2026-11-30) — verdict: NOT YET FIT for a public launch

Code-level blockers found and fixed (see changelog). Two blockers remain, both outside what a code fix tonight can settle:
1. **Everything is kept in memory** — a restart or crash loses every order and account. Needs a real store (Python's built-in SQLite fits the "standard library only" rule) and a backup.
2. **The website, sign-in and hosting are not in this folder** — they could not be checked. Whatever page shows notes and product names must escape them.

The full report: [reference/go_live_2026-11-30.md](reference/go_live_2026-11-30.md).

**CI:** `.github/workflows/tests.yml` runs the tests on every push — it starts once the code is on GitHub.

## Open follow-ups from `change_email`

- Email addresses are not confirmed by a sent link and need not be unique. That is fine while nothing signs in or sends mail by email address; any feature that does must revisit it first (see decision log).
- The final small fix (accents typed as a separate mark) was checked by the building session itself, with a test proven to fail without the fix — not by a fresh verifier.

## Open follow-ups from `export_my_data`

- **Owner's call:** the export shows the customer's own email masked, as the house rule says, though the story said "their email". Say the word to show it in full there (see decision log).
- An email address a customer typed into a note is shown as typed, not masked — the same as the order list already does. House rule says "every email address"; owner to rule if notes count.
- How the text saves as a file on a phone can only be checked once a web page exists.

## Open follow-ups from `customer_orders`

- Totals on the staff page use today's prices, like invoices do; an order with a product we no longer sell shows no total and says why. Storing each order's prices when placed would fix both (data-model change — owner's call).
- Order notes and product names reach staff exactly as typed — whatever web page shows them must escape them.
- Staff find a customer's number through the customer list or the order look-up, which now include `account_id`.

## Independent checks

- `add_note`, `remove_order`, `list_customers`, `order_owner` — first independent check done in the launch check (PASS, agent-local)
