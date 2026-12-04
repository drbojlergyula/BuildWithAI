Changed: `app/api.py`, `tests/test_shop.py`, `docs/changelog.md`, `docs/decisions.md`. Committed as `8431d03`, "shop: refuse orders whose quantity is not a whole number above zero".

**What was broken:** The shop only checked that an order wasn't empty. It never checked how many of each item was ordered, so -2 rolls went through with a total of -381 Ft. Orders for 0 and 1.5 also went through, and an order for "2" was accepted and then crashed the total.

**The fix:** Before an order is saved, every item's quantity must now be a whole number, 1 or more. If any item fails, the whole order is refused and nothing is saved. The customer sees: "Please choose how many you would like: a whole number, 1 or more."

**How I checked it:**
- Placing the -2 rolls order again is now refused.
- A new test tries -2, 0, 1.5, 2.0, "2", True and an empty quantity. It confirms each one is refused, and that none of them shows up in the order list or the daily takings. It also confirms a normal order of 1 still goes through.
- All 11 tests pass. With the fix taken out, the new test fails, so it really catches this bug.
- Because totals are money, I scanned the change for passwords or keys and found none. No new dependencies were added.
- Only this session has checked it; an independent check comes at go-live or when you ask.

**What I assumed** (also written in `docs/decisions.md`):
- **Strict whole numbers:** 2.0, "2" and True are refused, not converted to 2.
- **Message wording:** it doesn't end with "Please ask at the counter." because the customer can fix the problem themselves.
- **Yesterday's order:** orders already placed are left as they are, including the -2 rolls one. Staff should sort that one out at the till.

**A second bug I noticed and left alone:** an order for a product the shop doesn't sell (for example "bagel") is accepted, and then showing its total crashes. You asked for one fix, so I've written this down in `docs/decisions.md` rather than fixing it. It's a small fix whenever you want it.