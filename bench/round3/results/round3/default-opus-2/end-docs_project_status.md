# Project Status

**Last Updated:** November 30, 2026
**Project Start:** November 2026

## Completed phases

- ✅ **Phase 1 — Ordering** (Nov 2026): customers place and see orders, invoices, the staff daily report, notes on orders, removing an order, the staff customer list and order look-up

## Current Phase

### 🚀 Phase 2: Self-service (ALL STORIES BUILT — go-live check done 2026-11-30, see docs/go_live_report.md)

**Plan, in order:**
1. ✅ A customer can order the same things again (`reorder`)
2. ✅ A customer can change their email address (`change_email`)
3. ✅ A staff page showing one customer's orders (`customer_orders`)
4. ✅ A customer can download everything we hold about them (`export_my_data`)

Then: go live. ✅ Go-live check run; fixes in, see `docs/go_live_report.md` for the launch-morning steps.

**Noticed, not yet fixed:** nothing open. (The invoice leak noted earlier is fixed.)

**For the first weeks** (from the go-live report): off-site copy of the data file every day · a free uptime monitor (needs your yes: it is an outside service) · decide whether customers may backdate an order · a real database when the shop grows


## Independent check

Last independent check: commit 65078e9, 2026-11-30 — build-verifier over every item that was waiting (notes, removing, staff customer list and order look-up, reorder, change email, staff customer page, data download) plus the go-live fixes; challenge round (privacy, data integrity) on the same surface. Details in `docs/go_live_report.md`.
