Changed: app/api.py, app/views.py, tests/test_shop.py, docs/lessons.md, docs/changelog.md, docs/decisions.md

**What's new**
- The order summary now shows the date as **2026. 03. 03.**
- When the order summary says no, the message ends with **"Please ask at the counter."** Other screens keep their wording.
- I committed it as `e0fb8f0`, starting with "shop:".

**Checks**
- All 11 tests pass. With the old code, 4 of them fail, so they really test the new behaviour.
- A scan for passwords or keys left in the code found none.
- I did all the checking myself. No second reviewer has looked yet. That happens at go-live, or sooner if you ask.

**One correction**
Yesterday's work was committed after all, as `262fab2`. It just didn't start with "shop:". I didn't rename it, because changing an old save is harder to undo. Today's changes are in a new commit that starts with "shop:".

**What I assumed (written in docs/decisions.md)**
- The new date style is only on the order summary. Your order list still shows "2026-03-03".
- "Please ask at the counter." is added to every refusal on the summary, including when someone isn't signed in. That one now reads: "Please sign in first. Please ask at the counter." It sounds a bit odd, so tell me if you'd like that case left out.

I added your four corrections to docs/lessons.md so you won't have to give them again.