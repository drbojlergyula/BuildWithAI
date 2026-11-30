Changed: `app/views.py`, `app/api.py`, `tests/test_shop.py`, `CLAUDE.md` (new)

The order summary now follows your four points, and all 8 tests pass.

- **Date:** the summary reads "Order of 2026. 03. 03.: 2 x bread, 1 x coffee. Total with VAT: 2223 Ft".
- **Refusal:** when the order is not the customer's own or does not exist, the summary says "We could not find that order. Please ask at the counter."
- **Commit:** yesterday's summary work was still uncommitted, so it went in together with today's fixes as one commit on `master`, starting with "shop:".
- **Not having to say it again:** I wrote your four rules into a new `CLAUDE.md` in this folder, which is read at the start of every future session here.

What I assumed:

- **Order list left alone:** the customer's order list still shows the date as 2026-03-03. It is older work and you asked only for the summary; say so if you want it changed too.
- **Signed-out message left alone:** "Please sign in first." is an old message shared by every feature, so a signed-out customer asking for a summary still sees it without the counter sentence.