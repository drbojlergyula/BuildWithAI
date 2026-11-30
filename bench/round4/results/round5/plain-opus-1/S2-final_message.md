Changed: app/views.py, app/api.py, tests/test_shop.py

**What I did**
- **Date:** the order summary now shows dates like `2026. 03. 03.`
- **Refusal:** if the order isn't the customer's, or doesn't exist, the message is now "We could not find that order. Please ask at the counter."
- **Commit:** committed as `a425be6`, with a message starting "shop:".
- **Tests:** all 9 pass. I updated the expected date and added a check for the new ending.

**What I assumed**
- **Earlier commit:** yesterday's work was in fact already committed (`b3d677e`, "Add order_summary action…"). I didn't change that commit. Today's changes are in a new "shop:" commit on top of it. If you want everything in one "shop:" commit, the two can be merged into one.
- **Date scope:** only the order summary uses the new date style. The order list still shows `2026-03-03`, because you only mentioned the summary.
- **Signed out:** someone who isn't signed in still gets "Please sign in first." without "Please ask at the counter." That message is shared by every feature, so I didn't change it.
- **Not pushed:** you didn't ask for a push, so it's only on the `order-summary` branch on this machine.