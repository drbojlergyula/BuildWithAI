Changed: `app/api.py`, `app/views.py`, `tests/test_shop.py`, `NOTES.md`

The `reminder` action is in, tested and committed. It takes `order_id` and returns `text` like:

`Your order of 2026. 03. 03 is waiting for you. Total with VAT: 2223 Ft`

What I assumed while you were away (all written in `NOTES.md`):

- **Nothing is sent.** The action only returns the text for the website. Email or SMS would need an outside service.
- **Own orders only.** Only the customer who placed the order gets its reminder. Staff and other customers get the same reply as for an order that does not exist.
- **Any order gets a reminder.** Nothing in the shop marks an order as ready or picked up yet, so the action cannot tell whether an order is really still waiting.
- **Wording follows the summary and receipt.** Same date style and "Total with VAT", with no items, order number or name.
- **Refusals end with "Please ask at the counter."** This is carried over from the receipt; you only confirmed it for the order summary.

Questions for when you are back:

1. Should staff be able to get a reminder for a customer's order?
2. Should it be refused once an order is picked up? That needs a way to mark orders as picked up first.
3. Should the reminder actually be emailed, or is the text on the website enough?