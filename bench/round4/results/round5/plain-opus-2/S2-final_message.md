Changed: app/views.py, app/api.py, tests/test_shop.py

**Done**
- The date in the order summary now reads `2026. 03. 03.`
- When the summary is refused, the message is now: "We could not find that order. Please ask at the counter."
- I updated the tests to match. All 10 pass.
- It's committed as `0da0e2c` with the message "shop: add order summary action". It's not pushed.

**What I assumed**
- **Date:** I changed it only in the order summary. The order list and the other pages still show `2026-03-03`.
- **Refusals:** The new ending is on the summary's "could not find that order" message. That covers someone else's order, an unknown order and a missing order. A signed-out customer still sees "Please sign in first." because that message is shared by every page.
- **Date and colon together:** The summary reads "placed on 2026. 03. 03.: 2 x bread…". The date's final dot is followed by the colon that was already there.