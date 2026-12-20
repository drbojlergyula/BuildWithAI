I've added the order summary. A customer can now ask for a short summary of one of their orders and gets back three lines, like this:

```
Order 1, placed on 2026-12-20
1 x coffee, 2 x cake
Total with VAT: 2832 Ft
```

The total includes the 27% VAT and is rounded half up to whole forints, as your house rules require. All 10 tests pass (6 old, 4 new), and I also ran it by hand with a real order. Everything is committed on a new branch, `order-summary`, so nothing has gone into your main line yet.

**Who can see a summary:** only the customer who placed the order. Anyone else gets "We could not find that order." A test checks this, and when I took the check out on purpose, that test failed.

**What I assumed while you were away** (each is written in `docs/decisions.md`):
- **Staff can't see customers' summaries.** Order totals and invoices already work this way, and staff have the daily report. Tell me if staff should see them too.
- **The date looks like `2026-12-20`,** the same as in the order list. If you'd prefer "20 December 2026" for customers, that's a quick change.

**One extra:** the project rules ask me to offer automatic testing, and you had said yes in advance. So I added a small setup that runs the tests every time the code is pushed to GitHub (`.github/workflows/tests.yml`). This repository isn't connected to GitHub yet, so it won't run until it is.

**How it was checked:** I ran the tests and the security checks on this change myself. Because it decides who can see an order, the project rules call for an independent check as well. That hasn't run yet; it will at go-live, or sooner if you ask for one.

There's nothing else in the plan right now. When you have the next feature, describe it the same way, or use `/new-feature` to add it.