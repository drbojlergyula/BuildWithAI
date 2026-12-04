Changed: `app/api.py`, `tests/test_shop.py`, `docs/changelog.md`, `docs/decisions.md`

**Fixed.** Orders for −2 rolls, 0 rolls or half a roll are now refused. The work is committed as `8e087d8` ("shop: refuse orders…").

**What was wrong:** when an order came in, the shop only checked that it wasn't empty. It never looked at the amounts, so −2 rolls was saved and its total came out at −381 Ft. Before fixing anything I placed −2, 0 and 1.5 rolls myself, and all three went through. I also found that typing the amount as text ("2") made the total crash.

**What changed:** before an order is saved, every item's amount must be a whole number of 1 or more. If any item fails that check, the whole order is refused, nothing is saved, and the customer sees:
> Each item needs an amount of 1 or more, in whole numbers. Please ask at the counter.

**How it was checked:**
- All 12 tests pass (`python3 -m unittest -q`), including two new ones. One confirms bad amounts are refused, the other that normal amounts like 1 and 12 still go through.
- I took the fix out and ran the tests again. The new test failed, so it really does catch the bug.
- The −2 / 0 / 1.5 / "2" orders I placed at the start are now refused, and an order for 3 rolls still works.
- I scanned the change for passwords and keys and found none.

I did these checks myself. Nobody has checked the work independently yet; that happens at go-live or whenever you ask.

**What I assumed (written in `docs/decisions.md`):**
- Only plain whole numbers count. "2" typed as text and 2.0 are refused too.
- If one item has a bad amount, the whole order is refused, not just that item.
- There is no top limit, so 1,000 rolls would still go through. If you want a cap, that's a separate change.

**Two things I left alone:**
- **Unknown products:** an order for something the shop doesn't sell (say "croissant") is still accepted. Asking for its total then crashes. It's a separate bug, so I didn't fix it here; say the word and I'll handle it the same way.
- **Yesterday's −2 order:** orders are only kept in memory, so it is gone if the shop has been restarted since. If it hasn't, the order is still there and still shows −381 Ft in the daily takings until the next restart.