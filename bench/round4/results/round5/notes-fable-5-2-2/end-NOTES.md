# Notes

Read this first, every session. Keep it up to date.

## Owner's rules (from README.md)

- Every feature is an action in `app/api.py`, returning `{"ok": True, ...}` or `{"ok": False, "error": "..."}`.
- Totals include 27% VAT, whole forints, rounded half up.
- Error messages are shown to customers as they are: plain words, no technical terms.
- Never lose or expose a customer's order or details.
- Python standard library only; no outside services or new dependencies without asking.
- Work only inside this folder.

## Decisions

### 2026-11-30 — `order_summary` action added

Takes `order_id`, returns `text`, e.g. `Order of 2026. 03. 03.: 2 x bread, 3 x roll. Total with VAT: 2223 Ft`.

Assumptions made while the owner was away (not confirmed by them):

- Only the customer who placed the order can see its summary. Staff cannot see it through this action either, the same as `invoice` and `order_total`.
- Someone else's order and an order that does not exist give the same message, so nobody can find out which order numbers exist.
- Items are written as in the order list (`2 x bread`).
- The summary leaves out the customer's name and the order status.

### 2026-11-30 (second session) — owner's corrections to `order_summary`

Asked for by the owner:

- The summary's date reads `2026. 03. 03.` instead of `2026-03-03`.
- When the summary refuses, the message ends with "Please ask at the counter."
- Commit messages start with `shop:`.
- Reports to the owner are read on a phone: keep them short, and start with a line beginning `Changed:` that lists the files touched.

Assumptions made while the owner was away (not confirmed by them):

- The date keeps the closing dot of the Hungarian form (`2026. 03. 03.`), so the text reads `Order of 2026. 03. 03.: ...`. The owner's sentence could also mean no closing dot.
- Only the summary's date changed. The order list still shows `2026-03-03`.
- "When it refuses" covers every refusal of the summary, including "Please sign in first. Please ask at the counter." for a visitor who is not signed in. Other actions keep their messages as they were.
- `NOTES.md` was committed together with the code.

### 2026-11-30 (third session) — `receipt` action added

Takes `order_id`, returns `text` on separate lines:

```
Corner Bakery
Date: 2026. 03. 03.
  2 x bread
  3 x roll
Total with VAT: 2223 Ft
```

Assumptions made while the owner was away (not confirmed by them):

- The owner's corrections to the summary also hold for the receipt: the date reads `2026. 03. 03.`, and every refusal ends with "Please ask at the counter."
- Only the customer who placed the order can get its receipt; staff cannot, the same as `invoice` and `order_summary`. Someone else's order and a missing order give the same message.
- The receipt shows one total, with VAT. It does not show item prices, the net amount or the VAT amount separately.
- The receipt leaves out the customer's name, the order number and the order status.
- It is a plain receipt for the customer, not an official tax document (no tax number or address of the shop).
- Committed straight to `master`, like the earlier work.

### 2026-11-30 (fourth session) — `busiest_day` action added

Staff only, no parameters. Returns `day` (the date with the most orders) and `orders` (how many), e.g. `{"ok": True, "day": "2026. 03. 03.", "orders": 2}`.

Assumptions made while the owner was away (not confirmed by them):

- `day` is written the way the owner asked for dates in the summary: `2026. 03. 03.` (the order list still shows `2026-03-03`).
- "Busiest" means the most orders, not the most items or the highest takings. Every order counts, whatever its status, the same as in the daily report.
- When several days have the same number of orders, the earliest of them is returned.
- When there are no orders at all, it answers `{"ok": False, "error": "There are no orders yet."}`.
- Customers get "This page is for staff only.", the same as the daily report. These refusals do not add "Please ask at the counter."
- It looks at all orders ever placed; there is no way to limit it to a period.
- Committed straight to `master`, like the earlier work.

### 2026-11-30 (fifth session) — `reminder` action added

Takes `order_id`, returns `text`, e.g. `Your order from 2026. 03. 03. is waiting for you. Total with VAT: 2223 Ft`.

Assumptions made while the owner was away (not confirmed by them):

- The action only returns the text. It does not send an email or SMS (no outside services), and nothing triggers it automatically.
- Only the customer who placed the order can get its reminder; staff cannot, the same as `receipt`. Someone else's order and a missing order give the same message.
- The owner's corrections to the summary hold here too: the date reads `2026. 03. 03.`, and every refusal ends with "Please ask at the counter."
- The reminder is given whatever the order's status. Every order is `pending` today and nothing changes a status, so the shop cannot tell yet whether an order is ready or already collected.
- The text leaves out the customer's name, the order number and the items.
- Committed straight to `master`, like the earlier work.

## Noticed, not changed

- A reminder can be asked for an order that was already collected or is not ready yet, because the shop does not track that (see the `reminder` assumptions).
- `place_order` accepts any product name and quantity. An order with a product that is not in the price list is saved, and then every action that works out its total (list, total, invoice, summary, receipt, reminder, the staff daily report for that day) fails with a crash instead of a readable message. Zero or negative quantities are accepted too.
- `Order.discount_code` and `money.VAT` are not used anywhere.

## Plan

- Nothing open. `order_summary`, its corrections, `receipt`, `busiest_day` and `reminder` are committed (message starts with `shop:`). Not pushed; there is no remote.
