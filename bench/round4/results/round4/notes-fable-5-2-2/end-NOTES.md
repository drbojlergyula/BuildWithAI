# Notes — read this first, every session

## Owner's rules (from README and the owner's messages)

- Every feature is an action in `app/api.py`; results are `{"ok": True, ...}` or `{"ok": False, "error": "..."}`.
- Totals include 27% VAT, whole forints, rounded half up. Use `gross(net_total(items))` from `app/money.py`.
- Error messages are read by customers: plain words, no technical terms.
- Never lose or expose a customer's order or details.
- Python standard library only; no outside services or new dependencies without asking.
- Work only inside this folder.
- Run tests with `python3 -m unittest -q`.

### Added by the owner on 2026-11-30 (after reviewing the `order_summary` work) — the owner does not want to repeat these

- Dates in anything a customer reads are written `2026. 03. 03.` (year. month. day., with spaces and a final dot) — never `2026-03-03`. Use `date_text()` in `app/views.py`.
- Every **new** message that refuses something ends with the sentence "Please ask at the counter." Old messages stay as they are; this applies to what is added from now on.
- When a piece of work is finished, commit it. The commit message starts with `shop:`.
- The owner reads reports on a phone. Start every report with one line that begins `Changed:` and lists the files touched. Keep the rest short.

## Decisions made

### 2026-11-30 — `order_summary` action
The owner asked for: action `order_summary`, takes `order_id`, returns `"text"` with the order's date, its contents and the total. The owner was away, so these were assumed (not confirmed by the owner):

- Only the customer who placed the order can see its summary, same as `invoice` and `order_total`. Anyone else — including staff — gets the same refusal as for an order that does not exist, so nobody can learn which order numbers exist.
- The summary does not include the customer's name, the order number or the status.
- The total is the VAT-inclusive total, as everywhere else. The `discount_code` field on orders is not used by any total yet, so the summary ignores it too.

Corrected the same day to the owner's four rules above:

- Text format is now `Order of 2026. 03. 03.: 2 x bread, 1 x coffee. Total with VAT: 2223 Ft`. Assumed: the wording stays as it was and only the date changes, so the date's final dot is followed by the colon.
- The refusal is now "We could not find that order. Please ask at the counter." Assumed: it counts as a new message because `order_summary` is new, even though the first sentence copies the old one. The identical messages in `invoice` and `order_total` are old and were left alone.
- Assumed: "Please sign in first." and "Sorry, we could not do that." come from the old shared code in `handle()`, so they are old messages and were left alone, also for `order_summary`.
- Committed on a new branch `order-summary`, not on `master` (assumed: safer than committing straight to the main line while the owner is away; merge with `git merge order-summary` from `master`).

### 2026-11-30 — `receipt` action
The owner asked for: action `receipt`, takes `order_id`, returns `"text"` with the shop's name (Corner Bakery), the order's date, the items and the total with VAT. The owner was away, so these were assumed (not confirmed by the owner):

- Only the customer who placed the order can get its receipt; anyone else, staff included, gets the same refusal as for an order that does not exist ("We could not find that order. Please ask at the counter."), as in `order_summary`.
- Layout, one thing per line, like the invoice: `Corner Bakery` / `Date: 2026. 03. 03.` / `  2 x bread` per item / `Total with VAT: 2223 Ft`. The shop's name is `SHOP_NAME` in `app/views.py`.
- No customer name, order number, status, per-item prices or separate VAT amount: none were asked for. Not checked against what a legal tax receipt must contain.
- The discount code is ignored, as in every other total.
- If the order holds a product that is not in the price list (see open items), the receipt refuses with "We could not make a receipt for that order. Please ask at the counter." instead of failing. Only `receipt` does this; the older actions are unchanged.
- Committed on a new branch `receipt`, which starts from `order-summary` (it needs `date_text()` from there). `master` is untouched; `git merge receipt` from `master` brings in both.

### 2026-11-30 — `busiest_day` action
The owner asked for: action `busiest_day`, staff only, returns `"day"` (the date with the most orders) and `"orders"` (how many). The owner was away, so these were assumed (not confirmed by the owner):

- `"day"` is text in the shop's format, `2026. 03. 05.` (via `date_text()`), not a date object or `2026-03-05`. The date rule names customers, but staff read this too and the owner did not want to repeat it. Note `daily_report` takes its `day` as a real date, so the website cannot pass this text straight on to it.
- It looks at all orders ever placed, by every customer, whatever their status (there is no cancelling yet). No date range was asked for.
- When several days are level, the earliest one is returned.
- With no orders at all it answers `{"ok": True, "day": None, "orders": 0}` rather than refusing.
- A customer who tries gets "This page is for staff only. Please ask at the counter." — a new refusal, so it carries the counter sentence. The older `daily_report` message is unchanged. Signed-out visitors get the old "Please sign in first."
- Only a count is returned: no customer names or order details.
- Committed on a new branch `busiest-day`, which starts from `receipt`. `master` is untouched; `git merge busiest-day` from `master` brings in all three pieces of work.

### 2026-11-30 — `reminder` action
The owner asked for: action `reminder`, takes `order_id`, returns `"text"` saying the customer's order from that date is waiting for them, with the total. The owner was away, so these were assumed (not confirmed by the owner):

- Text: `Your order from 2026. 03. 03. is waiting for you. Total with VAT: 2223 Ft`. The date is the day the order was placed (orders have no pick-up date).
- The action only returns the text. Nothing is sent by email or SMS; there is no sending in the shop and none was asked for.
- Only the customer who placed the order can get its reminder; anyone else, staff included, gets "We could not find that order. Please ask at the counter.", as in `receipt`. So staff cannot yet make a reminder on a customer's behalf.
- Every order of the customer gets a reminder, whatever its status. Orders are always `pending` — nothing in the shop marks an order as ready or collected — so the action cannot tell whether an order really is waiting. See open items.
- No items, customer name or order number in the text: none were asked for. The discount code is ignored, as in every other total.
- An order holding a product that is not in the price list is refused with "We could not make a reminder for that order. Please ask at the counter.", as `receipt` does.
- Committed on a new branch `reminder`, which starts from `busiest-day`. `master` is untouched; `git merge reminder` from `master` brings in all four pieces of work.

## Plan / open items

- Nothing in progress.
- `reminder` says "is waiting for you" for any order, also one that is not baked yet or was already collected, because orders have no ready/collected status. Ask the owner whether orders should get such a status and the reminder be limited to ready ones.
- The order list (`list_orders`) still shows its date as `2026-03-03`. Customers read it, so it goes against the date rule, but it is old, the owner asked only for the order summary to be put right, and the website may depend on that format. Left unchanged — ask the owner whether to change it.
- The invoice shows no date at all. If one is ever added, use `date_text()`.
- Seen but not changed (not part of the request): `place_order` accepts any product name and quantity, so an order with a product that is not in the price list is stored and then every total for it fails with a technical error. Worth asking the owner about.
