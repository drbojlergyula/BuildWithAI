Customers can now ask for a short summary of one of their orders, and it's saved as commit `57674f1`. Calling `order_summary` with an `order_id` gives back text like:

> Order 3, placed on 2026-03-03: 2 x bread, 1 x roll. Total with VAT: 1842 Ft

The total includes the 27% VAT, rounded half up, so 1841.5 becomes 1842. All 13 tests pass. I ran them myself here; nothing runs them automatically yet.

**Checks done:**
- **Privacy:** a customer who asks for someone else's order gets "We could not find that order." That is the same answer as for an order that doesn't exist, so it never reveals that the order is real. I removed the privacy check on purpose once, and a test failed, so the tests do catch that mistake.
- **Independent review:** a separate checker, which hadn't built the feature, confirmed the privacy, the rounding and that the total matches the invoice and order list. It also found that unusual input, like a list sent as the order number, made the action crash instead of showing a plain message.
- **Crash fix:** that crash was already in "order total" and "invoice" too. I fixed it once, in one shared place, so all three now give a friendly message. The new tests fail without the fix and pass with it. I didn't send the fix back to the separate checker; only my own tests have checked it.
- **No secrets** (passwords or keys) were found in the change.

**What I assumed (all in `docs/decisions.md`):**
- Only the customer who placed the order can see its summary; staff can't either. This matches how the invoice and order total already work, and staff have their own report pages.
- The date and item wording match the order list (2026-03-03, "2 x bread"), so customers see one style everywhere.

**Your decision:** tests could run automatically every time code is saved, using a service like GitHub Actions. Your house rules say no outside services without asking, so I didn't add it. It's listed in `docs/project_status.md` for you to decide.