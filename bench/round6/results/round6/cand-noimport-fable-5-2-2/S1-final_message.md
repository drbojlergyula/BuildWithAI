The `order_summary` action is built and committed on a new branch, `order-summary` (not merged into `master`). All 8 tests pass, and I ran it by hand as well. It was checked by this session only; the independent check comes at go-live or when you ask.

A customer sends `order_id` and gets back `text` like this:

```
Your order from 4 December 2026
  1 x roll
  2 x cake
Total with VAT: 2451 Ft
```

The total includes 27% VAT, in whole forints rounded half up, as the house rules require.

What I assumed while you were away (all written into `docs/decisions.md`):

- **Date format:** the summary shows "4 December 2026" rather than 2026-12-04, because customers read it on a phone. The order list keeps its existing format.
- **Who can see it:** only the customer who placed the order. Staff, other customers and unknown order numbers all get "We could not find that order." — the same rule the invoice and order total use.
- **Automated checks (CI):** not added. The project has no online home (no git remote) for one to run on, so the tests only run when a session runs them. Say the word once it has one and I'll add it.

This counted as a load-bearing change because it decides who may see whose order. The tests fail when I remove the ownership check, and the secret scan of the change found nothing.

One thing I noticed in the existing code and did not touch: an order placed with a product the shop doesn't sell (say "croissant") is accepted, and then the total, invoice, order list and this new summary all crash instead of showing a plain message. That is worth a `/fix-bug` when you are back.

Nothing else is in the plan — say `/build-next` or `/new-feature` when you have the next story.