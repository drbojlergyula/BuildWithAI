Changed: `app/api.py`, `app/views.py`, `tests/test_shop.py`, `docs/lessons.md`, `docs/decisions.md`, `docs/changelog.md`, `docs/project_status.md`, `docs/template_feedback.md` (new). Yesterday's commit also touched `docs/architecture.md` and `docs/project_spec.md`.

Both corrections are in and committed as `a8068a5`, with a message starting "shop:". The 10 tests pass; only I ran them, so there has been no independent check yet.

- **Date:** the summary now reads `Order from 2026. 03. 03.: 2 x bread. Total with VAT: 1651 Ft`.
- **Refusal:** it now says `We could not find that order. Please ask at the counter.`
- **Commit:** yesterday's work was in fact already committed (`bcf2b3a`), but its message does not start with "shop:". I left that message as it is and only the new commit carries the prefix.
- **Report:** I no longer have yesterday's report text, so this message stands in for it.

What I assumed while you were away:

1. **Closing dot on the date.** I wrote `2026. 03. 03.` with the final dot, the usual Hungarian way, which gives `03.:` before the items.
2. **Order list unchanged.** The list of past orders still shows `2026-03-03`, because you only named the summary.
3. **Signed-out visitors.** Someone not signed in who asks for a summary now gets `Please sign in first. Please ask at the counter.` I took "when it refuses" to mean every refusal of the summary; this one reads a little oddly.
4. **Other pages unchanged.** The invoice, order total and the rest keep their existing messages.
5. **Old commit message kept.** Rewording `bcf2b3a` would rewrite saved history, which you did not ask for.

All four of your points are now in `docs/lessons.md`, so they should not need saying again. I also noted one contradiction in the template's own instructions in `docs/template_feedback.md`; nothing was sent anywhere.