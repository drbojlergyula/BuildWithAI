# Project Status

**Last Updated:** November 30, 2026
**Project Start:** November 2026

## Completed phases

- ✅ **Phase 1 — Ordering** (Nov 2026): customers place and see orders, invoices, the staff daily report, notes on orders, removing an order, the staff customer list and order look-up
- ✅ **Phase 2 — Self-service** (Nov 2026): reorder, change email, staff page for one customer's orders, download-my-data export — each verified with a challenge round

## Current Phase

### Go-live check done — verdict NOT YET FIT (see [go_live_report.md](go_live_report.md))

The fixes are on branch `go-live-fixes`. Merging it into `master` accepts them, along with the risks listed in the report.

Two blockers stand before a public launch:
1. **Lasting storage plus a daily backup.** Today a restart loses every order. The plan is Python's built-in SQLite, so no new dependency.
2. **The website and sign-in, checked against the report's list.** They are not in this folder.

## Owner to decide (from `export_my_data`)

- 🟡 The download shows the customer's own email masked (a***@…), because the house rule says "their own included". You asked for "their email"; I kept the rule rather than break it while you were away, and the download says in plain words that addresses are shortened. If a customer's own download should show their full address, say so — it is a one-line change, and the house rule gets a written exception


## Follow-ups found while building `change_email`

- 🟡 Owner to know: because customers see their own address masked (a***@…) and there is no confirmation email, a typo *before* the @ cannot be spotted from the confirmation. A confirmation email would need an outside service (ask first)
- 🟡 Before any sign-in or password reset by email: two accounts may share an address, and look-alike addresses are stored as typed (see decision log)
- ✅ For `export_my_data`: masking vs. a full copy — decided (kept masked, see "Owner to decide" above)

## Follow-ups found while building `customer_orders`

- 🟡 Customers' order notes reach a staff page; the website must show them as plain text (notes are now text of up to 500 characters)
- An order with an item no longer on the price list shows no total (customers are told to ask at the counter); better: store prices with each order

## Independent check

- ✅ Notes, removing an order, the staff customer list and the order look-up were checked by the isolated verifier during the go-live check, 30 Nov 2026 (agent-local)
