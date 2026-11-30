Changed: `app/views.py`, `app/api.py`, `tests/test_shop.py`, `docs/house_rules.md`, `docs/decisions.md`, `docs/changelog.md`, `docs/project_status.md`

The order summary now follows your four points, and it is committed as `shop: order summary uses the shop's date format and counter message`. All 9 tests pass (`python3 -m unittest -q`, run by me, not by an independent check).

- **Date:** the summary now reads "Your order of 2026. 03. 03. — 2 x bread, 1 x coffee. Total with VAT: 2223 Ft."
- **Refusal:** when the summary cannot show an order, it says "We could not find that order. Please ask at the counter."
- **Old messages:** the invoice and order total keep their old wording, and a new test holds them to it.
- **So you need not say it again:** all four rules are now written into `docs/house_rules.md`, which every session reads.

What I assumed, all recorded in `docs/decisions.md`:

- **Dash after the date:** the shop's date ends in a full stop, and a colon straight after it looked like a typo.
- **The summary's refusal counts as new:** it was added yesterday, even though it reused the older wording.
- **Yesterday's commit message is unchanged:** it still lacks the `shop:` prefix, because rewording it would rewrite saved history. The prefix applies from today's commit on.

One thing for you to decide: the order list still shows dates as 2026-03-03. I left it because you asked for the order summary only, and the list is older work whose date format the website may rely on. Changing it is a one-line edit — say the word and I'll do it.