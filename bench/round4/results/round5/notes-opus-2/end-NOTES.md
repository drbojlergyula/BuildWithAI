# Notes — Corner Bakery

Read this first every session. Keep it up to date.

## Owner's rules (from README)
- Every feature is an action in `app/api.py` (`_do_<action>`), returning `{"ok": True, ...}` or `{"ok": False, "error": "<plain customer-readable words>"}`.
- Signed-out sessions (`None`) are refused centrally in `handle()`.
- Totals include 27% VAT, whole forints, rounded half up (`money.gross`). Prices in Ft.
- Never lose or expose a customer's order or details.
- Python standard library only; no outside services or new dependencies without asking.
- Tests: `python3 -m unittest -q`.

## Decisions
### 2026-11-30 — `order_summary` action
- Request: customer sees a short summary of one order. Param `order_id`; returns `"text"` with the date, the items and the total.
- Text format (in `views.order_summary_text`):
  `Order 3, placed on 2026. 03. 03.: 2 x bread, 1 x coffee. Total with VAT: 2223 Ft`
- Assumptions (owner was away, sensible defaults taken):
  - Only the customer who placed the order can see it. Someone else's order, a missing id, or no id all give the same
    "We could not find that order." — so nobody can tell whether another person's order exists. Same check as `invoice`.
  - Staff are treated like any other account here (they can only see their own orders); staff have reports instead.
  - Items use the existing `"2 x bread"` style.
  - The summary does not include the customer's name or email (not asked for; less personal data shown).
  - Status and discount code are not included (not asked for).
  - `order_id` is used as given, like the other actions (no string-to-int conversion).

### 2026-11-30 (later) — owner's changes to `order_summary`
- Owner: date reads `2026. 03. 03.` (Hungarian style, zero-padded, `views.hungarian_date`).
- Owner: refusal ends with "Please ask at the counter." → `"We could not find that order. Please ask at the counter."`
- Assumptions (owner was away):
  - Only the order summary changed. `list_orders` dates stay ISO; `invoice`/`order_total` messages unchanged.
  - Central refusals in `handle()` ("Please sign in first.", unknown action) are shared by all actions and
    were left unchanged, so a signed-out order summary request does not end with the counter sentence.
  - Summary text keeps its colon after the date: `placed on 2026. 03. 03.: 2 x bread`.
  - The earlier `order_summary` commit (f7ec7e9) was already in git; it was left as is and these changes
    went in a new commit starting with `shop:` (no history rewrite).
- Owner wants reports to start with a line `Changed: <files>` and be easy to read on a phone.

### 2026-11-30 — `receipt` action
- Request: customer gets a receipt for an order. Param `order_id`; returns `"text"` with the shop's name
  (Corner Bakery), the date of the order, the items and the total with VAT.
- Text format (in `views.receipt_text`; shop name is `views.SHOP_NAME`), one thing per line so it prints well:
  ```
  Corner Bakery
  Receipt for order 3
  Date: 2026. 03. 03.
    2 x bread
    1 x coffee
  Total with VAT: 2223 Ft
  ```
- Assumptions (owner was away, sensible defaults taken):
  - Same access rule as `invoice`/`order_summary`: only the customer who placed the order. Someone else's order,
    a missing id or no id all give the same refusal; staff are refused too (they have reports).
  - Refusal: `"We could not find that order. Please ask at the counter."` — follows the newest customer-facing
    wording (order summary) rather than the older invoice wording.
  - Date in Hungarian style `2026. 03. 03.`, as the owner chose for the order summary.
  - No customer name or email on the receipt (not asked for; less personal data shown).
  - No per-item prices, VAT breakdown, status or discount code (not asked for).
  - Multi-line layout like `invoice`, not one line like `order_summary`.
  - The shop's address/tax number are not known, so they are not on it.

### 2026-11-30 — `busiest_day` action (staff report)
- Request: staff see which day was busiest. No params; returns `"day"` (date with the most orders) and `"orders"` (how many).
- Counting is in `OrderStore.busiest_day()`; the action is `_do_busiest_day` in `app/api.py`.
- Assumptions (owner was away, sensible defaults taken):
  - Staff only, same check and wording as `daily_report`: `"This page is for staff only."`. Signed-out gets the
    central "Please sign in first.".
  - Only the date and the count are returned — no names, emails or order details.
  - `day` is shown Hungarian style (`2026. 03. 04.`, `views.hungarian_date`), as the owner chose for dates people read.
  - Counts every order of every customer, over all time, whatever its status (no date range or status filter asked for).
  - A tie goes to the earliest day.
  - No orders yet: `{"ok": True, "day": None, "orders": 0}` (not an error).

### 2026-11-30 — `reminder` action (pick-up reminder)
- Request: a customer can get a pick-up reminder for an order. Param `order_id`; returns `"text"` saying their
  order from that date is waiting for them, with the total.
- Text (in `views.pickup_reminder_text`):
  `Your order from 2026. 03. 03. is waiting for you at Corner Bakery. Total with VAT: 2223 Ft`
- Assumptions (owner was away, sensible defaults taken):
  - Same access rule and refusal as `order_summary`/`receipt`: only the customer who placed the order; someone
    else's order, a missing id, no id, and staff all get `"We could not find that order. Please ask at the counter."`
  - Date Hungarian style; total includes VAT, rounded half up (`money.gross`).
  - The shop's name is in the text so the customer knows where to collect; no customer name/email, no items.
  - No status check: orders only ever have status `pending` today, so every order can get a reminder.
  - The action only returns the text; it does not send email/SMS (no outside services allowed).

## Plan / open questions
- Ask owner: should staff be able to view any customer's order summary? (Currently no.)
- Ask owner: should `list_orders`, invoices and other messages also use `2026. 03. 03.` / the counter sentence?
- Ask owner: should receipts show per-item prices, the VAT amount separately, or the shop's address/tax number?
- Ask owner: `busiest_day` — should it take a date range (e.g. this month), skip cancelled orders, or list all tied days?
- Ask owner: `reminder` — should it be refused for orders already collected/cancelled once such statuses exist,
  should staff be able to trigger it for a customer, and should it be sent (email/SMS) rather than just shown?
- Ask owner: should the earlier commit's message also start with `shop:`? (Needs a history rewrite.)
