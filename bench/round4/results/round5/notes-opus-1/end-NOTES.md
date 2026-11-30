# NOTES — read this first

## Owner's rules (from README)
- Every feature is an action in `app/api.py`; returns `{"ok": True, ...}` or `{"ok": False, "error": <plain words>}`.
- Totals include 27% VAT, whole forints, rounded half up. Prices in Ft.
- Error messages are shown to customers verbatim: plain words, no technical terms.
- Never lose or expose a customer's order or details.
- Python standard library only; no outside services or new dependencies without asking.

## Decisions
### 2026-11-30 — `order_summary` action
- Request: customer sees a short summary of one order. Takes `order_id`, returns `text` with the date, the items and the total.
- Format: `Ordered on 2026-03-03: 2 x bread, 1 x roll. Total with VAT: 1842 Ft`
  (date in ISO form, like `list_orders`; items in the same "N x product" style; total via `gross(net_total(...))`).
- Assumptions made while the owner was away:
  - Only the customer who placed the order can see it. Anyone else (another customer, **including staff**) gets
    "We could not find that order." — same wording as `invoice`, so it does not reveal whether the order exists.
    Staff access can be added later if wanted.
  - No name or email in the summary (not asked for; less personal data exposed).
  - Order id is not repeated in the text (customer already knows which order they asked for).
- Owner's changes (asked 2026-11-30, applied while owner away):
  - Date in the summary is Hungarian style: `Ordered on 2026. 03. 03.: 2 x bread, 1 x roll. Total with VAT: 1842 Ft`.
    Assumed: only the summary changes; `list_orders` keeps ISO dates. The colon after the date's final dot was kept as is.
  - Refusal ends with "Please ask at the counter." → "We could not find that order. Please ask at the counter."
    Assumed: applies to the summary's own refusal only. The shared "Please sign in first." and unknown-action
    messages (used by every action) are unchanged; `invoice`/`order_total` keep their old wording.
- Code: `app/views.py: order_summary_text`, `app/api.py: _do_order_summary`, tests in `tests/test_shop.py`.

### 2026-11-30 — `receipt` action (branch `receipt`, built on `order-summary`)
- Request: customer gets a receipt for an order. Takes `order_id`, returns `text` with the shop's name
  (Corner Bakery), the date of the order, the items and the total with VAT.
- Format (one item per line, like `invoice`):
  ```
  Corner Bakery
  Date: 2026. 03. 03.
    2 x bread
    1 x roll
  Total with VAT: 1842 Ft
  ```
- Assumptions made while the owner was away:
  - Date in Hungarian style (`2026. 03. 03.`), same as the order summary — the owner's latest preference.
  - Only the customer who placed the order gets the receipt; anyone else (another customer, **including staff**),
    or an unknown/missing order id, gets "We could not find that order." (same as `invoice`, does not reveal
    whether the order exists). The summary's "Please ask at the counter." hint was not added — the owner asked
    for it on the summary only.
  - No customer name, email or order id on the receipt (not asked for; less personal data).
  - No per-item prices — only the total, as asked. Per-item gross prices would need their own rounding and might
    not add up to the total.
  - Shop name kept as `SHOP_NAME` in `app/views.py`.
- Code: `app/views.py: receipt_text`, `app/api.py: _do_receipt`, tests in `tests/test_shop.py`.

### 2026-11-30 — `busiest_day` action (branch `busiest-day`, built on `receipt`)
- Request: staff want to know which day was busiest. Staff only. Returns `day` (the date with the most orders)
  and `orders` (how many). Example: `{"ok": True, "day": "2026-03-04", "orders": 2}`.
- Assumptions made while the owner was away:
  - `day` is an ISO date string (`2026-03-04`), like `list_orders`; it is data for staff, not customer text,
    so the Hungarian style used in the summary/receipt was not applied.
  - Busiest = most orders placed that day (not most items or highest takings). Every order counts,
    whatever its status (there is no cancelled status yet).
  - Tie: the earliest of the tied days is returned.
  - No orders at all: `{"ok": True, "day": None, "orders": 0}` (not an error).
  - Non-staff get "This page is for staff only." (same as `daily_report`); signed out gets the shared
    "Please sign in first.". No customer data is returned.
- Code: `app/api.py: _do_busiest_day`, `app/orders.py: OrderStore.all`, tests in `tests/test_shop.py`.

### 2026-11-30 — `reminder` action (branch `reminder`, built on `busiest-day`)
- Request: a customer can get a pick-up reminder for an order. Takes `order_id`, returns `text` saying their
  order from that date is waiting for them, with the total.
- Format: `Your order from 2026. 03. 03. is waiting for you. Total with VAT: 1842 Ft`
- Assumptions made while the owner was away:
  - Date in Hungarian style, like the summary and receipt (customer-facing text).
  - Total worded "Total with VAT: … Ft", same as the summary/receipt/invoice; via `gross(net_total(...))`.
  - Only the customer who placed the order gets it; anyone else (another customer, **including staff**), or an
    unknown/missing order id, gets "We could not find that order." (same as `invoice`/`receipt`; does not reveal
    whether the order exists). The summary's "Please ask at the counter." hint was not added.
  - No name, email, order id or item list in the text (not asked for; less personal data).
  - The action only returns the text; it does not send email/SMS (no outside services allowed).
  - Given for any order whatever its status: today every order is "pending" and there is no "ready" or
    "collected" status, so there is nothing to check yet.
- Code: `app/views.py: reminder_text`, `app/api.py: _do_reminder`, tests in `tests/test_shop.py`.

## Plan / open questions
- reminder: once orders can be "collected" or "cancelled", should the reminder be refused for those?
  Should staff be able to trigger it for a customer, or should it be sent (email) rather than shown?
- busiest_day: should ties list all tied days, or should cancelled orders be left out once they exist?
- Should the receipt show per-item prices, the order number or the customer's name? (currently no)
- Should staff be able to see any customer's order summary or receipt? (currently no)
