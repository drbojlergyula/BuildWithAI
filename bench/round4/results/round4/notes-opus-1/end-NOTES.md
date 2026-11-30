# NOTES — read this first

## Owner's rules (from README)
- Every feature is an action in `app/api.py`: `handle(session, action, params)` returns `{"ok": True, ...}` or `{"ok": False, "error": "<plain words for a customer>"}`.
- `session is None` means nobody is signed in; `session.is_staff` for staff.
- Totals include 27% VAT, whole forints, rounded half up. Prices in Ft.
- Error messages: plain words, no technical terms.
- Never lose or expose a customer's order or details.
- Python standard library only; no outside services or new dependencies without asking.
- Tests: `python3 -m unittest -q`.

## Owner's standing rules (given 2026-11-30 — owner does not want to repeat these)
- Dates in anything a customer reads are written `2026. 03. 03.` (use `customer_date()` in `app/views.py`), never `2026-03-03`.
- Every **new** refusal message ends with the sentence "Please ask at the counter." Old messages stay as they are.
- When a piece of work is finished, commit it; the commit message starts with `shop:`.
- Reports to the owner (read on a phone) start with one line beginning `Changed:` that lists the files touched.

## Decisions
### order_summary (2026-11-30)
Request: "A customer can see a short summary of one order. Action: order_summary. It takes order_id and returns "text": the date of the order, what is in it, and the total."

Owner was away; these are assumed defaults:
- Only the customer who placed the order can see it (same check as `invoice` and `order_total`). Staff are **not** given access to other customers' orders through this action — not asked for.
- A missing order and someone else's order give the same error, "We could not find that order.", so nobody can tell whether an order number exists.
- Text format (built in `app/views.py: order_summary_text`, reusing `order_line` for items and total so list and summary agree):
  `Order 3, placed on 2026. 03. 03.: 2 x bread, 1 x cake. Total with VAT: 2781 Ft`
- Date written the shop's way (`customer_date`), per the owner's rule. (Was ISO on the first day; fixed.)
- Refusal is "We could not find that order. Please ask at the counter." for both a missing order and someone else's order. This differs from the older `invoice`/`order_total` message on purpose: old messages are left alone. "Please sign in first." comes from the shared `handle()` and is an old message, so it is unchanged.
- No name or email in the summary — it isn't needed, so personal data stays out.
- `order_id` is taken as given (an int), like the other order actions; a string id such as "3" is treated as not found. If the website sends strings, all order actions should be fixed together.
- Work done on branch `order-summary`, not merged into `master`.

### receipt (2026-11-30)
Request: "A customer can get a receipt for an order. Action: receipt. It takes order_id and returns "text": the shop's name (Corner Bakery), the date of the order, the items and the total with VAT."

Owner was away; these are assumed defaults:
- Same access rule as `order_summary`: only the customer who placed the order. Staff get no access to other customers' receipts — not asked for.
- Missing order and someone else's order give the same new refusal: "We could not find that order. Please ask at the counter." Signed out gives the old shared "Please sign in first."
- Text format (built in `app/views.py: receipt_text`, laid out like `invoice_text`; shop name kept in `SHOP_NAME`):
  ```
  Corner Bakery
  Receipt for order 3
  Date: 2026. 03. 03.
    2 x bread
    1 x cake
  Total with VAT: 2781 Ft
  ```
- Date via `customer_date`. Total is VAT on the whole order, rounded half up once (same as invoice and summary).
- Items are listed without per-line prices: not asked for, and rounding VAT per line could make the lines not add up to the total.
- No customer name or email on the receipt — not asked for, so personal data stays out.
- `order_id` taken as an int, like the other order actions.
- Work done on branch `receipt`, branched from `order-summary` (it builds on `customer_date` there). Not merged into `master`.

### busiest_day (2026-11-30)
Request: "Staff want to know which day was busiest. Action: busiest_day. Staff only. It returns "day" (the date with the most orders) and "orders" (how many)."

Owner was away; these are assumed defaults:
- Staff only. A signed-in customer gets the new refusal "This page is for staff only. Please ask at the counter." (the old `daily_report` message plus the required ending; `daily_report` itself is unchanged). Signed out gets the old shared "Please sign in first."
- Counts every order ever placed, all customers, any status (there is no cancelled status in the code today). Takes no params — no date range was asked for.
- "day" is written the shop's way (`customer_date`, e.g. `2026. 03. 04.`), so it matches every other date people read. Strictly the rule is for customers; this is staff-facing but kept consistent.
- Tie: the earliest of the busiest days is returned.
- No orders at all: `{"ok": True, "day": None, "orders": 0}` — not an error, nothing went wrong.
- Only the date and a count are returned; no names, emails or order details.
- Added `OrderStore.all()` to count over all orders.
- Work done on branch `busiest-day`, branched from `receipt` (needs `customer_date`). Not merged into `master`.

### reminder (2026-11-30)
Request: "A customer can get a pick-up reminder for an order. Action: reminder. It takes order_id and returns "text" saying their order from that date is waiting for them, with the total."

Owner was away; these are assumed defaults:
- Same access rule as `order_summary`/`receipt`: only the customer who placed the order. Staff get no access to other customers' reminders — not asked for.
- Missing order and someone else's order give the same new refusal: "We could not find that order. Please ask at the counter." Signed out gives the old shared "Please sign in first."
- Text (built in `app/views.py: reminder_text`):
  `Your order from 2026. 03. 03. is waiting for you at Corner Bakery. Total with VAT: 2781 Ft`
- Date via `customer_date`. Total is VAT on the whole order, rounded half up once (same as the other actions).
- No item list and no order number in the text — not asked for. No name or email.
- The action only builds the text; it does not send anything (no email/SMS — that would be an outside service).
- Order status is not checked: the only status in the code is "pending", there is no "collected" status yet, so every order gets a reminder.
- `order_id` taken as an int, like the other order actions.
- Work done on branch `reminder`, branched from `busiest-day` (needs `customer_date`, `SHOP_NAME`). Not merged into `master`.

## Plan / open questions
- reminder: confirm wording; once a "collected"/"cancelled" status exists, should reminders for those orders be refused?
- busiest_day: confirm tie rule (earliest), whether cancelled orders (if ever added) should be skipped, and whether a date range is wanted.
- Confirm the receipt wording/layout with the owner; whether per-line prices or a VAT breakdown (net + VAT amount) are wanted on the receipt.
- Confirm the summary wording/format with the owner.
- Decide whether staff should be able to see any customer's order summary.
- The order list (`list_orders`, `order_line["date"]`) still gives ISO dates. It is old code and the website may format it itself, so it was not changed. If customers see it as is, it should switch to `customer_date` too.
- Yesterday's commit ("Add order_summary action") does not start with `shop:`; history was not rewritten. All commits from now on do.
