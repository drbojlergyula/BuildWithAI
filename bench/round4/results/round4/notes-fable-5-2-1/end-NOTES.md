# Notes — read this first, every session

## Owner's rules (from README and the owner's messages)

- Every feature is an action in `app/api.py`, returning `{"ok": True, ...}` or `{"ok": False, "error": "..."}`.
- Totals include 27% VAT, whole forints, rounded half up. Use `gross(net_total(items))`.
- Error messages are read by customers: plain words, no technical terms.
- Never lose or expose a customer's order or details.
- Python standard library only; no outside services or new dependencies without asking.
- Work only inside this folder.

Added by the owner on 2026-11-30, after reviewing the `order_summary` work ("four things I do not
want to have to say again"):

- Dates in anything a customer reads are written `2026. 03. 03.` — never `2026-03-03`.
  Use `customer_date()` in `app/views.py`.
- Every NEW message that refuses something ends with the sentence "Please ask at the counter."
  Messages that existed before 2026-11-30 stay as they are.
- When a piece of work is finished, commit it. The commit message starts with `shop:`.
- The owner reads reports on a phone. A report starts with one line beginning `Changed:` that
  lists the files touched. Keep the rest short.

## Decisions

### 2026-11-30 — `order_summary` action added
Takes `order_id`, returns `{"ok": True, "text": ...}`, e.g.
`Order of 2026. 03. 03.: 2 x bread, 1 x coffee. Total with VAT: 2223 Ft`

Assumptions made while the owner was away (not confirmed by them):
- Only the customer who placed the order can see its summary. Anyone else, staff included, gets
  "We could not find that order. Please ask at the counter." — the same answer as for an order that does not exist, so the
  reply does not reveal whether an order number is in use. Same rule as `invoice` and `order_total`
  (their older message keeps its old wording, without the counter sentence).
- ~~The date is written as in the order list (`2026-03-03`).~~ Corrected by the owner: `2026. 03. 03.`
- The summary has no customer name, status or order number: the owner asked for date, contents and total only.
- The total is worked out as everywhere else. `Order.discount_code` exists but nothing uses it yet, so it is ignored here too.

### 2026-11-30 — `order_summary` put right on the owner's four points
Date in the summary is now `2026. 03. 03.`; its refusal ends with "Please ask at the counter.";
the work was committed with a `shop:` message.

Assumptions made while the owner was away (not confirmed by them):
- The order list (`list_orders`) still gives its date as `2026-03-03`. The owner asked only for the
  summary to be put right, the list is older work, and the website may sort or read that field.
  It does break the date rule if the website shows it as it is — ask the owner.
- "Please sign in first." and "Sorry, we could not do that." are old shared messages, so they are
  unchanged even when they answer an `order_summary` request.
- One commit holds both the original `order_summary` work and these corrections.

### 2026-11-30 — `receipt` action added
Takes `order_id`, returns `{"ok": True, "text": ...}`, one piece of information per line:

    Corner Bakery
    Date: 2026. 03. 03.
      2 x bread
      1 x coffee
    Total with VAT: 2223 Ft

The shop's name is `SHOP_NAME` in `app/views.py`. Committed with a `shop:` message.

Assumptions made while the owner was away (not confirmed by them):
- Only the customer who placed the order can get its receipt. Anyone else, staff included, gets
  "We could not find that order. Please ask at the counter." — same rule and same message as `order_summary`.
- The receipt is laid out on several lines, like the invoice (the owner did not give a layout).
- It has no customer name, order number, status, item prices or separate VAT amount: the owner
  asked for shop name, date, items and total with VAT only. It is not a legal tax receipt.
- The total is worked out as everywhere else; `Order.discount_code` is still ignored.
- An order holding a product with no price (see open points) gets "We could not make a receipt
  for that order. Please ask at the counter." instead of a crash. Only `receipt` does this; the
  older actions are unchanged.

### 2026-11-30 — `busiest_day` action added
Staff only, no parameters. Returns `{"ok": True, "day": "2026. 03. 03.", "orders": 3}`: the date
with the most orders and how many orders it had. Committed with a `shop:` message.

Assumptions made while the owner was away (not confirmed by them):
- "Busiest" counts orders, not items or takings (the owner said "the most orders"). Every order
  counts, whatever its status, over the whole history (no date range).
- `day` is written `2026. 03. 03.`, the shop's date format, although the reader is staff and the
  rule names customers. If the website needs to pass the day on to `daily_report`, it would want
  a real date instead — ask the owner.
- If several days share the top count, the earliest of them is given.
- A customer gets "This page is for staff only. Please ask at the counter." — a new message, so
  it has the counter sentence; `daily_report` keeps its old wording.
- With no orders at all the answer is a refusal: "There are no orders yet. Please ask at the
  counter." (the counter sentence is there because the rule says every new refusal; it reads a
  little oddly for staff — ask the owner).

### 2026-11-30 — `reminder` action added
Takes `order_id`, returns `{"ok": True, "text": ...}`, e.g.
`Your order from 2026. 03. 03. is waiting for you. Total with VAT: 2223 Ft`
Committed with a `shop:` message.

Assumptions made while the owner was away (not confirmed by them):
- The action only makes the text; it sends nothing (no email or SMS — no outside services).
- Only the customer who placed the order can get its reminder. Anyone else, staff included, gets
  "We could not find that order. Please ask at the counter." — same rule and message as `receipt`.
  If staff are meant to trigger reminders for customers, this needs changing — ask the owner.
- The reminder is given for any order, whatever its status. Nothing in the shop changes a status
  yet (every order is "pending") and there is no "ready" or "collected" status to check, so the
  action cannot tell whether an order is really waiting or was already picked up.
- The text has date and total only: no items, name or order number (the owner asked for those two).
- The total is worked out as everywhere else; `Order.discount_code` is still ignored.
- An order holding a product with no price gets "We could not make a reminder for that order.
  Please ask at the counter." instead of a crash, as `receipt` does.

## Plan / open points

- Ask the owner: should `reminder` be refused for orders that are not ready or already collected
  (needs order statuses first), and should staff be able to ask for a customer's reminder?

- Ask the owner: is `2026. 03. 03.` right for `day` in `busiest_day`, and is the "no orders yet"
  wording fine for staff?

- Ask the owner: should the date in the order list (`list_orders`) also become `2026. 03. 03.`?
- Noticed, not changed: an order with an unknown product (e.g. "pie") is accepted by `place_order`
  and then makes every total for it fail with a crash rather than a readable message.
