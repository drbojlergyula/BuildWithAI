Changed: `app/api.py`, `app/views.py`, `tests/test_shop.py`, `docs/project_spec.md`, `docs/architecture.md`, `docs/project_status.md`, `docs/changelog.md`, `docs/decisions.md`, `docs/brainstorm.md`

**The pick-up reminder works and is committed** (`f6a6ac2`, "shop: pick-up reminder …").

- **What the customer sees:** call `reminder` with an `order_id` and it returns text like "Your order from 2026. 03. 03. is waiting for you. Total with VAT: 1842 Ft". The total includes the 27% VAT and is rounded half up.
- **Who can get it:** only the customer who placed the order. Staff, other customers, and a missing, unknown or garbled order number all get "We could not find that order. Please ask at the counter." If nobody is signed in, the answer is "Please sign in first."

**How I checked it:** all 18 tests pass (`python3 -m unittest -q`), including 4 new ones. To make sure the new tests catch real mistakes, I broke the code on purpose twice. When I removed the "is this your order?" check, a test failed. When I removed the check on the order number, a test failed too. I also placed an order and asked for its reminder, and a scan of the change found no passwords or keys. Only this session checked the work; a second, independent check comes at go-live or whenever you ask for one.

**What I assumed** (also written in `docs/decisions.md`):
- The wording has no customer name, and the total is worded the same way as in the order summary.
- You get a reminder for any of your orders. Right now nothing marks an order as collected, so every order counts as waiting.
- The reminder only gives back the text. It doesn't send an email or SMS, because that would mean adding an outside service, which your house rules say needs your OK.
- The order number must be a plain whole number. Anything else counts as "not found".

**Found, not fixed:** the order total, invoice and order summary crash instead of showing a message if the website sends a list as the order number. The reminder already guards against this. Fixing it was outside this task, so I wrote it down in `docs/brainstorm.md`.

**Offer:** nothing runs the tests automatically yet. I can add a small GitHub setup that runs them on every push. I didn't add it while you were away because it is an outside service, which your house rules say needs a proper yes.