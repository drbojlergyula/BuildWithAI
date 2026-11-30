Changed: app/api.py, app/views.py, tests/test_shop.py, docs/changelog.md, docs/decisions.md, docs/project_spec.md, docs/project_status.md, docs/architecture.md

A customer can now get a pick-up reminder for one of their orders. It's committed on a new branch, `feature/reminder` (`ca60238`, starting with "shop:").

**What it does:** the `reminder` action takes `order_id` and returns `text`, for example:
> Your order from 2026. 03. 03. is waiting for you. Total with VAT: 2223 Ft

- **Totals:** include 27% VAT, rounded half up (190.5 becomes 191).
- **Who can get one:** only the customer who placed the order. Anyone else, including staff, or an order that doesn't exist, gets "We could not find that order. Please ask at the counter." Someone who isn't signed in gets "Please sign in first."

**Checks:** I ran it by hand and all 30 tests pass, including 6 new ones. I also removed the "is this your order?" check on purpose to make sure the tests notice, and they did, then I put it back. A scan of the changes found no passwords or keys. I checked all this myself; the independent check comes at go-live or when you ask for it.

**What I assumed** (also written in `docs/decisions.md`):
- **Nothing is sent.** The customer asks for the reminder and reads it on screen. Sending it by email or text message would need an outside service, and your house rules say to ask about that first.
- **Collected orders still get a reminder.** Nothing in the shop marks an order as collected yet, so there's nothing to check. Once orders can be marked collected, it should probably stop.
- **Branch:** started from `feature/busiest-day`, like the earlier features, so merge it after that one.

Next: the Phase 2 plan has nothing left. Your next steps could be merging the four feature branches into `master`, or `/go-live` when you're ready to launch.