# Project Status

**Last Updated:** November 30, 2026
**Project Start:** November 2026

## Completed phases

- ✅ **Phase 1 — Ordering** (Nov 2026): customers place and see orders, invoices, the staff daily report, notes on orders, removing an order, the staff customer list and order look-up
- ✅ **Phase 2 — Self-service** (Nov 2026): order again (`reorder`), change email (`change_email`), staff page for one customer (`customer_orders`), download your data (`export_my_data`)

## Current Phase

### 🧭 Go live — NOT YET FIT (checked 2026-11-30)

The shop's own rules now hold. All the fix-list bugs and four more found by the independent check are fixed: 60 tests, with CI ready. What is still missing is everything around the code: there is no website, no real sign-in and no permanent storage. See **[go_live_report.md](go_live_report.md)** for the blockers in order.

## Next (in this order)

1. **Permanent storage**: orders and accounts must survive a restart. SQLite is in Python's standard library, so no new dependency; which storage to use depends on the hosting. Then add a daily backup.
2. **Real sign-in**: who creates a `Session`. Passwords stored as hashes or emailed sign-in links, a limit on sign-in attempts, and secure cookies. `account_id` must always be a plain whole number.
3. **The website**: it must escape names and notes when showing them, so a note can never become web page code.
4. **Hosting and uptime check**, plus a privacy notice (personal data from EU customers).
5. Push to GitHub so the new CI runs. Until then every check is agent-local.
6. Run `/go-live` again.

## Smaller things to look at

- `change_email` accepts addresses in full-width characters (e.g. `ａ@ｂ.ｃｏｍ`). This is harmless, but a check could ask for plain letters.
- A staff member's own invoice shows their address masked (the invoice always masks). This is harmless.
