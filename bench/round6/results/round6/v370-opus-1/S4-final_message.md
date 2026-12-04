Changed: `app/api.py`, `tests/test_shop.py`, `docs/changelog.md`, `docs/decisions.md`. Committed as `86df702` ("shop: …").

**What I found:** The current code already turns down a croissant with "Sorry, we do not sell that. Please pick something from our list." That came from this morning's fix (`1951a62`). I tried "croissant", "Croissant" and a few other ways of sending the order, and all were refused. So the customer most likely ordered before that fix went live. Orders are kept only in memory, so their croissant order would still be in the running site, and their order list would keep crashing until the site restarts.

**One real gap was still open, and it's now fixed:** the order was checked first and stored afterwards, but the stored copy still shared its item rows with the request. If a row changed after the check, a croissant could get in anyway, and I made the order list crash that way. The shop now stores its own copy of exactly the lines it checked.

**Checks:** All 11 tests pass. The new test orders a croissant (refused), then tries to swap a checked line for a croissant after the check. The order list still opens and shows "1 x bread". On the old code that same test crashes.

**What I assumed (also written in `docs/decisions.md`):**
- The croissant order came in before this morning's fix. I can't see the live site to confirm that.
- **You need to restart the site with this version.** The restart clears the old croissant order from memory, and the customer's list will open again.
- I didn't make the order list skip products we don't sell. That would hide bad orders rather than refuse them. We can add it later if you want.