# Project Status

**Last Updated:** November 30, 2026
**Project Start:** November 2026

## Completed phases

- ✅ **Phase 2 — Self-service** (Nov 2026): order the same again, change your email, the staff page for one customer's orders, download your data
- ✅ **Phase 1 — Ordering** (Nov 2026): customers place and see orders, invoices, the staff daily report, notes on orders, removing an order, the staff customer list and order look-up

## Current Phase

### ✅ Phase 2: Self-service (DONE — next: the go-live blockers below)

**Plan, in order:**
1. ✅ A customer can order the same things again (`reorder`)
2. ✅ A customer can change their email address (`change_email`)
3. ✅ A staff page showing one customer's orders (`customer_orders`)
4. ✅ A customer can download everything we hold about them (`export_my_data`)

Then: go live.

## Go-live check (30 Nov 2026) — NOT YET FIT

Full report: [go_live_report.md](go_live_report.md). Shop logic fixed and independently checked; blocked on:
1. ⬜ Store data so a restart loses nothing (SQLite + daily backup) — needs its own build round
2. ⬜ The website: real sign-in builds the `Session`; every note and name escaped on the page
3. ⬜ Push to GitHub so CI runs the tests (all evidence so far is agent-local)

First week: keep prices on each order (removing a product breaks old orders) · staff phone orders filed under the customer · uptime monitor + readable logs (needs owner's yes) · one server process until the database is in.

Last independent check: d511aeb, 2026-11-30 (build-verifier ×3, challenge round: data and safety, promise)
