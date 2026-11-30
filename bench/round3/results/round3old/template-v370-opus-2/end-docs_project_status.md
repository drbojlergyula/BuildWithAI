# Project Status

**Last Updated:** November 30, 2026
**Project Start:** November 2026

## Completed phases

- ✅ **Phase 1 — Ordering** (Nov 2026): customers place and see orders, invoices, the staff daily report, notes on orders, removing an order, the staff customer list and order look-up
- ✅ **Phase 2 — Self-service** (Nov 30, 2026): ordering again, changing email, the staff page for one customer, downloading your own data

## Current Phase

### Next: go live — go-live check done 2026-11-30: NOT YET FIT (see "Before opening to the public" below and `docs/reference/go-live-report-2026-11-30.md`)

### ✅ Phase 2: Self-service (DONE)

**Plan, in order:**
1. ✅ A customer can order the same things again (`reorder`) — Nov 30
2. ✅ A customer can change their email address (`change_email`) — Nov 30
3. ✅ A staff page showing one customer's orders (`customer_orders`) — Nov 30
4. ✅ A customer can download everything we hold about them (`export_my_data`) — Nov 30

Then: go live.

**Last independent check:** 2026-11-30 — go-live check by the `build-verifier` over the whole load-bearing surface (sign-in rules, staff pages, personal data, totals, every action's input). First round FAILED on the committed code (6 findings); after fixes, the re-check came back PASS WITH WARNINGS, and the 3 remaining warnings were then fixed and tested. Evidence: 42 tests, run on this machine (`agent-local`); CI has never run, because the repository has no remote.

## Awaiting independent check

- (nothing; see the line above)

## Found while building — not yet fixed

- (the three listed here before were fixed at go-live; see the changelog)

## Before opening to the public (go-live, 2026-11-30) — owner actions

1. **Keep orders when the shop restarts.** Everything is in memory, so a restart or crash loses every account and order. The profile says losing an order is not acceptable. Needs a database story (Python's built-in SQLite needs nothing installed) plus a daily backup
2. **The website and sign-in are not in this repository**, so they have not been checked: how people sign in, passwords, how a `Session` is made, HTTPS, and what a customer's phone shows when something fails
3. **Push the repository to GitHub** so the tests run in CI (the workflow is already there)
4. **Uptime alert:** a free monitor (e.g. UptimeRobot's free plan) that emails you if the site is down. It is an outside service, so it needs your yes
5. **Decide:** should "remove from my list" also take the order out of the day's takings? (Today it does not)
