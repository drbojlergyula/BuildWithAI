Changed: `app/views.py`, `app/api.py`, `tests/test_shop.py`, `docs/lessons.md`, `docs/changelog.md`, `docs/decisions.md`

Yesterday's order summary is put right on the date and the refusal message, and the work is committed with a "shop:" message. All 8 tests pass, and I ran the summary for real to see both outputs.

- **Date:** the summary now reads `Order from 2026. 03. 03.: 2 x bread, 1 x roll. Total with VAT: 1842 Ft`.
- **Refusal:** when the summary cannot show an order, it now says "We could not find that order. Please ask at the counter."
- **Commit:** saved on the `order-summary` branch as `shop: order summary writes the date our way and its refusal ends with "Please ask at the counter."`
- **Not said twice:** your four points are now the first four lines of `docs/lessons.md`, which every session reads before building.

What I assumed while you were away (each is written down in `docs/decisions.md`):

- **The summary's refusal counts as new.** It was added yesterday, so it gets the counter sentence. The same words on the invoice and the order total are old and stay as they were.
- **The order list still shows `2026-03-03`.** You asked for the summary only, and the list is older work the website may rely on in that form. It does break your date rule, so say the word and I will change it.
- **Yesterday's commit keeps its old message.** Rewriting saved history for a label seemed the wrong risk; "shop:" applies from this commit on.
- **The colon after the date stays.** The date's closing dot now sits next to it (`03.:`), which looks slightly clumsy; I left the wording alone rather than rephrase your sentence.