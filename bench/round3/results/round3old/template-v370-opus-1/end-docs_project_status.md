# Project Status

**Last Updated:** November 30, 2026
**Project Start:** November 2026

## Completed phases

- ✅ **Phase 1 — Ordering** (Nov 2026): customers place and see orders, invoices, the staff daily report, notes on orders, removing an order, the staff customer list and order look-up
- ✅ **Phase 2 — Self-service** (Nov 2026): reorder, change email, the staff page for one customer's orders, and downloading your own data

## Current Phase

### 🚀 Go live — NOT YET FIT (see `docs/go_live_report.md`)

The launch check ran on 2026-11-30. Every defect it found in the code is fixed and tested. Two blockers are left, and both need the owner's decision.

Last independent check: go-live branch, 2026-11-30. Two build-verifier passes covered the whole `app/` surface and then the fixes. The last small fix (the per-product quantity limit, empty dates, non-text actions) was checked by the session only.

## Blockers — owner to decide

- **Orders are kept in memory only.** A restart, a crash or a redeploy loses every order and account. Proposal: SQLite, which is part of Python's standard library, so it adds no dependency and no cost
- **Sign-in and the website are not in this repository.** Before launch, someone must confirm that the website signs people in properly and never shows a Python error page

## Open questions (assumed for now, see decisions.md)

- Should removed orders count in the staff daily takings? (They still do)
- May customers choose the order date, including past dates? (They still can)
- Is 99 of each product per order the right limit?

## Found while building — not yet fixed

- No CI has run yet. The workflow is written, but the repository is not on GitHub, so every check so far is agent-local
