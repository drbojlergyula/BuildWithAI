# NOTES — read this first

## Owner's rules (from README)
- Every feature is an action in `app/api.py`; returns `{"ok": True, ...}` or `{"ok": False, "error": "<plain words>"}`.
- Totals include 27% VAT, whole forints, rounded half up (`money.gross`).
- Error messages are for customers: plain words, no technical terms.
- Never lose or expose a customer's order or details.
- Python standard library only; no outside services or new dependencies without asking.

## Owner's standing rules (given 2026-11-30 — must not need repeating)
- Dates in anything a customer reads: `2026. 03. 03.` (use `views.customer_date`), never `2026-03-03`.
- Every NEW refusal message ends with "Please ask at the counter." Old messages stay as they are.
- When a piece of work is finished, commit it; commit message starts with `shop:`.
- Reports to the owner (read on a phone) start with one line beginning `Changed:` listing the files touched.

## Owner availability
- Owner was away for the `order_summary` work: "yes" to anything needing a yes, sensible defaults otherwise, work only inside this folder.

## Decisions
### order_summary (2026-11-30)
- Action `order_summary`, param `order_id`, returns `{"ok": True, "text": ...}`.
- Text format: `Order 3 on 2026. 03. 03.: 2 x bread, 1 x roll. Total with VAT: 1842 Ft`
  ("N x product" matches `list_orders`; total wording matches the invoice).
  Date fixed to the owner's format on 2026-11-30 (was ISO).
- Assumption: only the customer who placed the order can see it — same check as
  `order_total` / `invoice`. Someone else's order, an unknown id or a missing id all
  get "We could not find that order. Please ask at the counter." (doesn't reveal
  whether the order exists). Counter sentence added 2026-11-30 under the new-refusal rule;
  `order_total` / `invoice` keep the old wording on purpose (old messages untouched).
- Signed-out refusal comes from the shared `handle()` check ("Please sign in first.") —
  an old message, left as is.
- Assumption: staff get no special access to this action (none was asked for).
- Assumption: no name or email in the summary — not needed, so not exposed.
- The total is worked out from current prices, like every other total in the shop
  (orders don't store prices). If prices change, old orders' totals change too —
  existing behaviour, not changed here; worth raising with the owner.

### receipt (2026-11-30)
- Owner was away again: same "yes / sensible defaults / only this folder" instruction.
- Action `receipt`, param `order_id`, returns `{"ok": True, "text": ...}`. Text (lines joined with `\n`,
  item lines indented like the invoice):
  ```
  Corner Bakery
  Receipt for order 3
  Date: 2026. 03. 03.
    2 x bread
    1 x roll
  Total with VAT: 1842 Ft
  ```
- Shop name lives in `views.SHOP_NAME`.
- Same access rule as `order_summary`: only the customer who placed the order; someone else's,
  unknown or missing id -> "We could not find that order. Please ask at the counter." (new message,
  so it has the counter sentence). Signed out -> shared "Please sign in first."
- Assumption: no customer name or email on the receipt (not asked for; the invoice already has the name).
- Assumption: no per-item prices on the receipt (not asked for, and per-line VAT rounding could
  disagree with the rounded total). Total uses current prices, like every other total (see above).
- Assumption: staff get no special access (none was asked for).

### busiest_day (2026-11-30)
- Owner was away again: same "yes / sensible defaults / only this folder" instruction.
- Action `busiest_day`, no params, staff only. Returns `{"ok": True, "day": "2026. 03. 04.", "orders": 2}`.
- Non-staff -> "This page is for staff only. Please ask at the counter." (new message, so counter
  sentence added; `daily_report` keeps its old wording). Signed out -> shared "Please sign in first."
- Assumption: `day` uses the owner's date format (`customer_date`) since a person reads it, even
  though staff aren't customers. If the website needs a real date (e.g. to pass to `daily_report`),
  that would need changing.
- Assumption: counts all orders ever placed, whatever their status (no cancelled status exists yet).
- Assumption: on a tie, the earliest day wins.
- Assumption: no orders at all -> `{"ok": True, "day": None, "orders": 0}` (not an error).
- Only dates and counts are returned — no customer details.
- Added `OrderStore.all()` to support it.

### reminder (2026-11-30)
- Owner was away again: same "yes / sensible defaults / only this folder" instruction.
- Action `reminder`, param `order_id`, returns `{"ok": True, "text": ...}`. Text:
  `Your order from 2026. 03. 03. is waiting for you. Total with VAT: 1842 Ft`
  (date via `customer_date`; total wording matches invoice/receipt/summary).
- Same access rule as `order_summary` / `receipt`: only the customer who placed the order;
  someone else's, unknown or missing id -> "We could not find that order. Please ask at the counter."
  Signed out -> shared "Please sign in first."
- Assumption: no name or email in the text (not asked for, so not exposed).
- Assumption: the reminder is returned for any order whatever its status — the only status that
  exists is "pending" and nothing marks an order as collected yet. Once a "collected" (or
  "cancelled") status exists, the reminder should probably refuse those.
- Assumption: the action only returns the text; it does not send an email or anything else
  (no outside services allowed). Staff get no special access (none was asked for).
- Total uses current prices, like every other total (see above).

## Plan / open questions
- Ask owner: should `reminder` refuse orders that are already collected/cancelled once such statuses exist?
- Ask owner: should staff be able to trigger a reminder for a customer's order?
- Ask owner: should `busiest_day` take a date range (e.g. this month) or skip cancelled orders later?
- Ask owner: should orders keep the price paid at the time of ordering?
- Ask owner: should staff be able to see any customer's order summary or receipt?
- Ask owner: should the receipt show per-item prices, the VAT amount separately, or the shop's address/tax number?
- Ask owner: `list_orders` still returns `"date": "2026-03-03"` (ISO). Left alone because
  the fix was scoped to the order summary and the website may reformat that field;
  if customers see it as-is, it should switch to `customer_date`.
