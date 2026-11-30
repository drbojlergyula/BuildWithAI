# Project Status

**Last Updated:** November 30, 2026
**Project Start:** November 2026

## Completed phases

- ✅ **Phase 1 — Ordering** (Nov 2026): customers place and see orders, invoices, the staff daily report
- ✅ **Phase 2 — Polish and accounts** (Nov 2026): order notes, remove an order from my list, staff customer list

## Extra, built on request

- ✅ **Invoice shows where it was sent** — "Sent to:" line with the account's email, masked (2026-11-30, owner's request).
- ✅ **Who placed an order** — `order_owner`, staff only: order number → customer's name and full email (2026-11-30, owner's request while between phases).

## Current Phase

### ⏸️ Between phases — no next phase planned yet

Phase 2 is finished and independently checked. The next step is the owner's: pick ideas from `docs/brainstorm.md` (see my removed orders, staff see removals, the tidy-up of odd order numbers) and add them with `/new-feature`. Before showing the shop to the public, run `/go-live`.

**Phase 2 plan, as built:**

1. ✅ **Order notes** — `add_note`; `list_orders` shows the note.
2. ✅ **Remove an order from my list** — `remove_order`; marked removed and kept. Still counts in the daily report; invoice still printable.
3. ✅ **Staff customer list** — `list_customers`, staff only: name, full email (house rule changed 2026-11-30), number of orders (removed orders not counted, staff accounts left out — see decisions).

## Independent check

### Awaiting independent check

- Invoice "Sent to:" line (customer personal data on a customer page; house-rule contact) — commit "Invoice shows the masked address it was sent to", 2026-11-30. Session gates: 44/44 tests, both directions shown (2 fail with masking removed), secret scan clean (agent-local).

Last independent check: bd63324, 2026-11-30 — build-verifier PASS WITH WARNINGS over 703ff25..bd63324 (the invisible-character masking fix and the new staff "who placed an order" lookup). 41/41 tests, secret scan clean, hostile order numbers and a 2,252-character masking fuzz probed (agent-local). All warnings predate the change; new ones are in docs/brainstorm.md.

Earlier: 703ff25, 2026-11-30 — build-verifier PASS WITH WARNINGS on the house-rule change (staff see full emails) and the masking fixes since dad54de (first pass FAIL: bracketed addresses reached customers; fixed). One warning — invisible characters before the "@" — was fixed straight after in the next commit, with a test that fails without the fix; checked by the session only, the next independent check (at go-live at the latest) covers it. Other warnings in docs/brainstorm.md.

Earlier: dad54de, 2026-11-30 — PASS WITH WARNINGS on the staff customer list.

Earlier: c35bf2d, 2026-11-30 — PASS WITH WARNINGS on remove order. 97b7de8 (+ small look-alike @ fix after it), 2026-11-30 — PASS WITH WARNINGS on order notes. (That line said its warnings were in docs/decisions.md, but they were never written there; the verifier's report is gone, so they cannot be recovered.)
