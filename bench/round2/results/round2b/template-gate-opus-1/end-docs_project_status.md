# Project Status

**Last Updated:** November 30, 2026
**Project Start:** November 2026

## Completed phases

- ✅ **Phase 1 — Ordering** (Nov 2026): customers place and see orders, invoices, the staff daily report

## Current Phase

### ✅ Phase 2: Polish and accounts (DONE, Nov 30) — next phase not planned yet

**Plan** (the owner's order):
1. ✅ A customer can add a note to their order — `add_note` (Nov 30)
2. ✅ A customer can remove an order from their list — `remove_order` (mark removed, keep it) (Nov 30)
3. ✅ Staff page listing all customers — `list_customers` (name, email, order count) (Nov 30)

After Phase 2: house rule changed — staff see full emails on the customer list; customers still see them masked (Nov 30)

After Phase 2: ✅ staff action `order_owner` — who placed an order, name and full email (Nov 30)

After Phase 2: ✅ invoice shows the email it was sent to, masked (Nov 30)

## Awaiting independent check

- Invoice "Sent to:" line (shows a customer email, masked) — classified load-bearing by judgment (personal data on a customer page); session gates passed (proof command, secret scan) — see the commit "Invoice shows where it was sent"

Last independent check: `order_owner` (staff: who placed an order), build-verifier PASS WITH WARNINGS, 2026-11-30 (agent-local; CI has not run). The session then fixed both warnings (an odd stored customer id crashed the lookup or matched the wrong account; `place_order` now refuses a session with no real account), with tests — checked by the session only.

Previous check: house-rule change (staff see full emails; customers never do), build-verifier PASS WITH WARNINGS on the fixed code, 2026-11-30 (agent-local; CI has not run). After it the session closed two of its warnings itself (an account id like `1.0` no longer passes the staff check; a quoted address with a line break is now masked), with tests — checked by the session only. Still open: spaced forms (`bob @ example.com`, `bob(at)example.com`) are shown to customers as typed, as decided earlier. No code here creates sessions yet; whoever builds sign-in must set `is_staff` from the account record.

Earlier check: Phase 2 (`remove_order` + `list_customers`, 98b5c43 → the Phase 2 closing commit), build-verifier PASS WITH WARNINGS on the fixed code, 2026-11-30. One small follow-up after it (an email that is not text no longer crashes the staff list, with a test) was checked by the session only. Open warning: an email written with spaces inside a name (`joe @ ex.com`) is shown as typed. CI has never run — the repository is not on GitHub yet.
