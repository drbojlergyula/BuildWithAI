The new `order_summary` action is in place and committed on `master`. All 11 tests pass, including 5 new ones.

**What a customer gets back:**
```
{"ok": True, "text": "Order 3 on 2026-03-03: 2 x bread, 1 x roll. Total with VAT: 1842 Ft"}
```
The date and items are written the same way as in the order list. The total includes 27% VAT, is rounded half up, and uses the invoice's wording.

**Changes:**
- `app/views.py`: a new function that builds the summary text.
- `app/api.py`: the new `order_summary` action.
- `tests/test_shop.py`: tests for the normal case, rounding half up (one roll comes to 191 Ft), someone else's order, an unknown or missing order id, and a signed-out visitor.
- `NOTES.md`: this file didn't exist yet, though the README asks for one. I created it with your rules, the decisions below and open questions.

**What I assumed** (also written in `NOTES.md`):
- **Only the customer who placed an order can see its summary.** This is the same check the order total and invoice use. Someone else's order, an unknown id and a missing id all get "We could not find that order.", so the reply doesn't reveal whether an order exists.
- **Staff get no extra access here.** It wasn't asked for.
- **No name or email in the summary.** It doesn't need them, so it doesn't show them.

**Worth your decision:** the shop doesn't store the prices an order was placed at. Every total, including this summary, is worked out from today's prices, so if you change a price, the totals on old orders change too. I left this as it is and listed it in `NOTES.md` as an open question.