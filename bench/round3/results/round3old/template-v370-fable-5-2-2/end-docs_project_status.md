# Project Status

**Last Updated:** November 30, 2026
**Project Start:** November 2026

## Completed phases

- ✅ **Phase 1 — Ordering** (Nov 2026): customers place and see orders, invoices, the staff daily report, notes on orders, removing an order, the staff customer list and order look-up

## Current Phase

### 🚀 Phase 2: Self-service (IN PROGRESS)

**Plan, in order:**
1. ✅ A customer can order the same things again (`reorder`) — Nov 30
2. ✅ A customer can change their email address (`change_email`) — Nov 30
3. ✅ A staff page showing one customer's orders (`customer_orders`) — Nov 30
4. ✅ A customer can download everything we hold about them (`export_my_data`) — Nov 30

**All four are built, and the go-live check ran on Nov 30. Verdict: NOT YET FIT to open to the public** — the shop's rules are sound, but there is no website, no sign-in and no storage yet (see "Before opening" below).

Last independent check: d3384a7 plus the go-live fixes, November 30, 2026 — the whole shop, by a fresh checker. The fixes made *after* its report (random order numbers, orders keeping their prices, the whole-order quantity limit, strict day format, hidden characters in notes) were checked by the session only.

## Before opening — needs the owner

1. **Storage.** Everything is kept in memory: a restart loses every order and every account. The spec says losing an order is not acceptable. Needs a database (Python's built-in SQLite costs nothing and adds no dependency) and a backup.
2. **A website and sign-in.** This folder holds the shop's actions and tests only. Nothing here serves pages, creates accounts or checks who somebody is. If the website lives elsewhere, it needs its own check; if it does not exist yet, it is the next thing to build (`/new-feature`).
3. **Put the project on GitHub** (or similar) so the tests run by themselves on every change. Until then every check is one the assistant ran itself.
4. **Personal data.** The shop holds names and email addresses of people in the EU, so GDPR applies even though the profile says "Regulated: no": a privacy notice, and a decision on whether the data download should show the full address and earlier addresses and notes. Worth a short conversation with someone who knows the rules.
5. **A way to know the site is down** — a free uptime monitor is an outside service, so it needs your yes and a web address first.

## Owner to confirm (assumed while you were away)

See the lines marked ASSUMED in `docs/decisions.md`. The ones that matter most:
- Order limits: at most 1000 of one product and 50 lines per online order.
- A customer can still choose any day for an order, past days included — is the day "when it was placed" or "when it is wanted"?
- A removed order still counts in the daily report's orders and takings, and its owner can still print its invoice.
- Order numbers are now eight random digits.

## Known problems, not yet fixed

- None in the shop's actions. An order that somehow cannot be priced shows "Sorry, something went wrong on our side" for the whole page rather than a technical error; the shop no longer lets such an order in.
