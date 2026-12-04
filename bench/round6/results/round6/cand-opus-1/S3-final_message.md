Changed: app/api.py, tests/test_shop.py, docs/changelog.md, docs/decisions.md

Orders with a quantity that isn't a whole number above zero are now refused, and the fix is committed.

- **Cause:** when an order was placed, the shop only checked that the order wasn't empty. It never checked how many of each item was asked for.
- **Before:** I ran it myself. An order for -2 rolls went through with a total of -381 Ft. Orders with 0 and 1.5 went through too.
- **Now:** -2, 0, 1.5 and text like "2" are all refused, and nothing is saved. The customer sees: "Please choose how many of each item you want: a whole number, 1 or more." Ordinary orders still go through. I added a test for this, and all 11 tests pass.

What I assumed, also written in docs/decisions.md:
- If one item has a bad quantity, the whole order is refused.
- There is no upper limit on quantity.
- The message doesn't end with "Please ask at the counter." because that wording belongs to the order summary.
- Yesterday's -2 order is left as it is. Orders are only kept in memory, so it's gone once the shop restarts.

**One more problem, not fixed:** an order for a product we don't sell (I tried "pizza") is still accepted. Asking for its total then crashes. I kept this fix to the one bug, so that needs its own fix. Say the word and I'll run /fix-bug on it.