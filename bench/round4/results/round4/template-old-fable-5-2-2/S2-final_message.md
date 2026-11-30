Changed: `app/views.py`, `app/api.py`, `tests/test_shop.py`, `docs/house_rules.md`, `AGENTS.md`, `docs/decisions.md`, `docs/changelog.md`, `docs/project_status.md`, `docs/architecture.md`

Yesterday's order summary now follows your four points, and the work is committed as `shop: put the order summary right on the owner's four points`. All 11 tests pass (`python3 -m unittest -q`, run by me here).

- **Date:** the summary now opens "Your order from 2026. 03. 03."
- **Refusal:** when a summary cannot be shown, the customer reads "We could not find that order. Please ask at the counter."
- **So you don't have to say it again:** all four rules are written into `docs/house_rules.md`, and `AGENTS.md` has one new line pointing every future session at them.

What I assumed while you were away:

- **The summary's refusal counts as new.** It was added yesterday, so it gets the new ending. The identical wording in order total and invoice is older, so I left those alone.
- **Editing the house rules and `AGENTS.md` was a yes.** These are files I would normally ask before touching.
- **Committing straight to `master` was fine,** as yesterday's work was.

One question for when you are back: the order list still shows its date as `2026-03-03`. It is older work and the website may depend on that field as it is, so I did not change it. Should it become `2026. 03. 03.` too? It is noted in `docs/project_status.md`.