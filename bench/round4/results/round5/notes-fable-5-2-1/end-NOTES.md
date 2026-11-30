# Notes — read this first, every session

## Owner's rules (from README.md and the owner's messages)

- Every feature is an action in `app/api.py`; results are `{"ok": True, ...}` or `{"ok": False, "error": "..."}`.
- Totals include 27% VAT, whole forints, rounded half up. Always go through `app.money.gross`.
- Error messages are shown to customers as they are: plain words, no technical terms.
- Never lose or expose a customer's order or details.
- Python standard library only; no outside services or new dependencies without asking.
- Work only inside this folder.
- Tests: `python3 -m unittest -q`.
- Commit finished work. Commit messages start with `shop:` (owner, 2026-11-30).
- Reports to the owner: the first line begins `Changed:` and lists the files touched. Keep
  reports short and easy to read on a phone (owner, 2026-11-30).

## Decisions

### 2026-11-30 — `order_summary` action added, then corrected by the owner
- Takes `order_id`, returns `{"ok": True, "text": ...}`, e.g.
  `Order of 2026. 03. 03: 2 x bread, 1 x coffee. Total with VAT: 2223 Ft`.
- Confirmed by the owner (second message, 2026-11-30):
  - The date in the summary reads `2026. 03. 03` (not `2026-03-03`).
  - Every refusal of `order_summary` ends with "Please ask at the counter."
  - The work is committed, message starting with `shop:`.
- Assumptions made while the owner was away (not confirmed by the owner):
  - Only the customer who placed the order can see its summary. Staff cannot, the same as
    `invoice` and `order_total`. Someone else's order gets the same "We could not find that
    order. Please ask at the counter." reply as an order that does not exist, so nobody can
    learn which order numbers exist.
  - No dot after the day (`2026. 03. 03`, not `2026. 03. 03.`): the owner's final dot was read
    as the end of the sentence.
  - The new date format is for the summary only. The order list (`list_orders`) still shows
    `2026-03-03`.
  - "When it refuses" covers every refusal of `order_summary`, including not being signed in
    ("Please sign in first. Please ask at the counter."). Other actions keep their old
    messages. The endings live in `REFUSAL_ENDINGS` in `app/api.py`.
  - Wording is English, one line, built from `order_line` so list and summary always agree.
  - The summary has no customer name, status or order number; the owner asked only for
    date, contents and total.
  - `NOTES.md` is committed together with the code, on the branch that was checked out.

### 2026-11-30 — `receipt` action added (owner away; "yes" to anything needing a yes)
- Takes `order_id`, returns `{"ok": True, "text": ...}`, one piece of information per line:

      Corner Bakery
      Date: 2026. 03. 03
        2 x bread
        1 x coffee
      Total with VAT: 2223 Ft

- Asked for by the owner: shop name (Corner Bakery), date of the order, items, total with VAT.
- Assumptions (not confirmed by the owner):
  - Only the customer who placed the order gets its receipt; staff and other customers get
    the same reply as for an order that does not exist (same as `order_summary`, `invoice`).
  - The date is written the way the owner corrected the summary: `2026. 03. 03`, no final
    dot. Both texts share `text_date` in `app/views.py`.
  - Refusals of `receipt` end with "Please ask at the counter.", like `order_summary`. The
    owner asked for that sentence on `order_summary` only; it was carried over because the
    receipt is the same kind of customer text. To undo: remove the `receipt` line from
    `REFUSAL_ENDINGS`.
  - Several lines, items indented as on the invoice. Items show quantity and name only: no
    price per item, no separate VAT amount, no order number, no customer name, no status.
  - It is a plain receipt text, not a tax document. Nothing was checked against invoicing
    law.
  - The shop's name lives in `SHOP_NAME` in `app/views.py`.

### 2026-11-30 — `busiest_day` action added (owner away; "yes" to anything needing a yes)
- Staff only, no parameters. Returns `{"ok": True, "day": "2026-03-03", "orders": 2}`: the
  date with the most orders and how many orders it had.
- Asked for by the owner: the name `busiest_day`, staff only, the keys `day` and `orders`.
- Assumptions (not confirmed by the owner):
  - "Busiest" means the most orders, not the most money or the most items.
  - It looks at all orders ever placed, by every customer, whatever their status. No date
    range can be given.
  - `day` is text like `2026-03-03`, the same as the date in the order list.
  - If several days tie, the earliest of them is returned (only one day, never a list).
  - With no orders at all it refuses: "There are no orders yet."
  - Customers get "This page is for staff only.", the same as `daily_report`. No
    "Please ask at the counter." ending: that is for customer texts.
  - Like `daily_report`, it trusts `session.is_staff`.

### 2026-11-30 — `reminder` action added (owner away; "yes" to anything needing a yes)
- Takes `order_id`, returns `{"ok": True, "text": ...}`, one line:
  `Your order of 2026. 03. 03 is waiting for you. Total with VAT: 2223 Ft`.
- Asked for by the owner: the name `reminder`, `order_id`, the key `text`, saying the order
  from that date is waiting, with the total.
- Assumptions (not confirmed by the owner):
  - The action only returns the text. Nothing is sent (no email, no SMS): that would need
    an outside service, which the rules do not allow without asking.
  - Only the customer who placed the order gets its reminder; staff and other customers get
    the same reply as for an order that does not exist (same as `receipt`, `order_summary`).
    So staff cannot fetch a reminder on a customer's behalf.
  - It works for every order, whatever its status. Today every order stays "pending"
    (nothing in the shop marks an order ready or picked up), so there is no way to know
    whether an order is really waiting or was already collected.
  - The date is written `2026. 03. 03`, the total as "Total with VAT: ... Ft", like the
    summary and the receipt. The text names no items, no order number, no customer name.
  - Refusals end with "Please ask at the counter.", carried over as for `receipt`. To
    undo: remove the `reminder` line from `REFUSAL_ENDINGS`.

## Plan / open questions

- Ask the owner: `reminder` — should staff be able to get it for a customer's order? Should
  it be refused once an order has been picked up (this needs a way to mark orders picked
  up, which does not exist yet)? Should it really be sent somewhere (email), or is the
  text for the website enough?
- Ask the owner: `busiest_day` — on a tie, is the earliest day right? Should it take a date
  range (for example "this month")? Is `2026-03-03` the right way to write the day?
- Ask the owner: is the receipt right as it is — date as `2026. 03. 03`, refusals ending
  with "Please ask at the counter.", no price per item and no order number?
- Not done, noticed only: an `order_id` that is not a plain number or text (for example a
  list) makes every order action crash instead of answering "We could not find that
  order." Fix if the website can send such values.

- Ask the owner: should staff be able to see a customer's order summary?
- Ask the owner: dot after the day in the summary date (`2026. 03. 03.`)?
- Ask the owner: should the order list use the new date format too?
- Ask the owner: should "Please sign in first." also get the counter sentence, as it does now?
