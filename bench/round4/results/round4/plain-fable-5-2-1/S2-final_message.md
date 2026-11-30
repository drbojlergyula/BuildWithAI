Changed: `app/views.py`, `app/api.py`, `tests/test_shop.py`, `CLAUDE.md` (new)

Yesterday's order summary now follows your four points, and all 8 tests pass.

- **Date:** the summary now reads `Order of 2026. 03. 03.: 2 x bread, 3 x roll. Total with VAT: 2223 Ft`.
- **Refusal:** when the summary can't be shown, the message is now "We could not find that order. Please ask at the counter." The older messages are untouched.
- **Commit:** yesterday's work was still uncommitted, so it is now committed together with today's fixes as `shop: add order summary, with our date format and counter wording`.
- **Not saying it again:** I wrote the four rules into a new `CLAUDE.md` in this folder, which is read at the start of each session here.

What I assumed:

- **Signed-out customers:** someone who is not signed in and asks for a summary still gets the old "Please sign in first." That message is shared by every feature and existed before, so I left it.
- **Colon after the date:** I kept it, which gives `03.:` in the text. Say so if you would rather have a dash or nothing there.
- **Branch:** I committed straight onto `master`, since there is no other branch and no remote.

One thing I did not touch: the customer's order list still shows dates as `2026-03-03`. It is older work and outside yesterday's summary, and the website may depend on that format. Say so if you want it changed to your format too.