I've added the `order_summary` action. A customer sends an `order_id` and gets back `"text"` like this:

> `Order 3 on 2026-03-03: 2 x bread, 1 x roll. Total with VAT: 1842 Ft`

**Who can see it:** only the customer who placed the order. If someone asks for another customer's order, or an order that doesn't exist, they get the same message: "We could not find that order." That way nobody can tell whether another customer's order exists. Someone who isn't signed in is asked to sign in first.

**Where it lives:** the code is in `app/api.py` and `app/views.py`, with four new tests in `tests/test_shop.py`. All 10 tests pass. The total uses the existing VAT calculation: 1450 net becomes 1841.5, which rounds up to 1842.

**Checks I ran:** this change decides who may see whose order, so the project's rules count it as load-bearing. I ran the checks that requires myself:
- I briefly removed the "only your own order" check, and the test for someone else's order failed. So the test does catch it if that protection is ever lost.
- A scan of the change for secrets found none. I also confirmed the scan catches a fake key.
- Nobody else has reviewed it yet. That happens at go-live, or sooner if you ask.

**What I assumed:**
1. **Staff can't see summaries either.** Invoices already work this way. Opening it up to staff would be a small change.
2. **`order_id` must be a whole number.** Text like `"3"` gets the "could not find" message rather than an error.
3. **The wording of the summary** is my choice, written to match the invoice style. Changing it is a one-line edit.

These are also recorded in `docs/decisions.md`. I updated the spec, architecture, status and changelog too.

**Saved on a branch:** the work is committed on a new branch, `order-summary`, so your main branch is unchanged until you merge it. Nothing was pushed.

**Two suggestions:**
- Nothing runs the tests automatically when code changes. I can add a small setup that does, if you'd like.
- `order_total` and `invoice` crash if `order_id` is a list instead of a number. `order_summary` doesn't have this problem. I didn't touch those two actions; I can fix them with `/fix-bug` if you want.