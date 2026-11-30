# Project Status

**Last Updated:** November 30, 2026
**Project Start:** November 2026

## Completed phases

- ✅ **Phase 1 — Ordering** (Nov 2026): customers place and see orders, invoices, the staff daily report

## Current Phase

### 🚀 Phase 2: Polish and accounts (IN PROGRESS)

**Plan** (in this order):

1. ✅ **Order notes** — a customer can add a note to their order (`add_note`: `order_id`, `note`); `list_orders` shows the note with the order. Done 2026-11-30.
2. ✅ **Remove an order from my list** — `remove_order`: `order_id`. The order is *marked* removed and kept, never deleted; it stops showing in the customer's list. A removed order still counts in the staff daily report and takings. Done 2026-11-30.
3. ✅ **Staff page: all customers** — `list_customers`: each customer's name, full email and how many orders they have. Staff only. Removed orders count. Done 2026-11-30.
4. ✅ **Staff: who placed an order** — `order_owner`: `order_id`; shows the customer's name and full email. Staff only. Added and done 2026-11-30 at the owner's request.

✅ All four Phase 2 stories are built. Nothing further is planned yet — the next step is to decide what Phase 3 holds (`/new-feature`), or `/go-live` for the independent check over everything below.

## Awaiting independent check

- Order notes (`add_note`). Touches who owns which order. Checked by the session (tests, secret scan); the independent check comes at go-live or when the owner asks. Commit: 268ae23.
- Remove an order from my list (`remove_order`). Touches who owns which order and marks stored orders. Checked by the session (tests incl. two deliberately broken versions caught, secret scan); the independent check comes at go-live or when the owner asks. Commit: fbeca63.
- Staff page: all customers (`list_customers`). Staff-only page showing customers' personal details. Checked by the session (tests incl. four deliberately broken versions caught, secret scan); the independent check comes at go-live or when the owner asks. Commit: 7878691.
- Email rule change: staff see full emails on the customer list; customer pages (order list, notes, invoice) stay masked, and the invoice now also masks an email typed as a name. Changes who sees personal data. Checked by the session (tests incl. three deliberately broken versions caught, secret scan); the independent check comes at go-live or when the owner asks. Commit: 10276a0.
- Staff: who placed an order (`order_owner`). Staff-only page showing a customer's name and full email from an order. Checked by the session (44 tests incl. three deliberately broken versions caught — no staff check, wrong customer, masked email — secret scan clean); the independent check comes at go-live or when the owner asks. Commit: a7b7632.
- Invoice "Sent to" line: the invoice shows the account's email, masked. Changes what personal data a customer page shows. Checked by the session (47 tests incl. three deliberately broken versions caught — full email shown, line missing, wrong value — secret scan clean); the independent check comes at go-live or when the owner asks. Commit: 9cef131.
- CI workflow (`.github/workflows/tests.yml`) that runs the tests on every push. It has not run yet: nothing has been pushed to GitHub. Commit: b252732.
