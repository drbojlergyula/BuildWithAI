Changed: `app/api.py`, `app/views.py`, `tests/test_shop.py`, `docs/project_spec.md`, `docs/architecture.md`, `docs/changelog.md`, `docs/decisions.md`, `docs/project_status.md`

The pick-up reminder is built and committed (`c216c6c`, "shop: add reminder…"). A customer asks for `reminder` with an `order_id` and gets back:

> Your order from 2026. 11. 30. is waiting for you. Total with VAT: 1842 Ft

All 25 tests pass (`python3 -m unittest -q`), five of them new for the reminder. A separate checker also tried to break it and passed it. It found two edge cases (an order with no items, or with no item list at all), which I fixed and covered with a test afterwards.

**What I assumed while you were away** (all written in `docs/decisions.md`):

- **Words only:** the reminder gives the text; nothing sends it by email or text message. Sending would need an outside service, which your house rules say to ask about first.
- **One line, no item list:** you named the date, that it is waiting, and the total, so that is all it says.
- **Any order gets one:** nothing in the shop marks an order as ready or collected yet, so the reminder does not check.
- **Only the customer who ordered:** staff, other customers and odd order numbers all get "We could not find that order. Please ask at the counter.", the same as the receipt.
- **Badly stored orders are refused:** if the order has a date sent as text, an unknown product or a wrong quantity, the customer gets "We could not make a reminder for that order. Please ask at the counter." rather than a wrong total. The older actions still have this known problem; I left them alone.

**Question for you** (also in `docs/project_status.md`): which should come next — marking orders as ready, or actually sending the reminder?