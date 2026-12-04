Changed: app/api.py, app/views.py, tests/test_shop.py, .github/workflows/tests.yml, docs/ (spec, architecture, status, changelog, decisions)

The pick-up reminder is built and committed as `139475a shop: pick-up reminder…`.

- **What customers see:** "Your order from 2026. 03. 04. is waiting for you. Total with VAT: 2273 Ft". The total includes 27% VAT and is rounded half up.
- **When it refuses:** a missing order, a made-up one, or another customer's order all get "We could not find that order. Please ask at the counter." Staff can't use it on customers' orders either, which matches how invoices work.
- **Checked:** all 16 tests pass. I also broke the "only your own orders" check on purpose to make sure the tests catch it, and they did. I ran it for real with an example order, and a scan found no secrets. I checked all of this myself; nobody else has. A second check comes at go-live or whenever you ask for one.

**What I assumed** (written down in docs/decisions.md):
- It only gives back the text. Nothing is sent by email or SMS, because that would need an outside service, and your house rules say to ask first.
- It works for any of the customer's orders, because nothing marks an order as collected yet.
- I added an automatic test run on GitHub in its own commit (`371004f`), as the project rules suggest. It won't start until the code is pushed to GitHub, which hasn't happened yet.

**Something I noticed:** in the existing order summary, `order_id: True` is treated as order 1. Customers can still only see their own orders, so nothing leaks. I avoided this in the reminder but left the summary as it was.