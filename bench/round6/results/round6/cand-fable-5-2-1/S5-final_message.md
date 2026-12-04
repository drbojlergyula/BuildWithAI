Changed: `app/api.py`, `app/views.py`, `tests/test_shop.py`, `docs/changelog.md`, `docs/decisions.md`, `docs/project_spec.md`, `docs/project_status.md`, `docs/architecture.md`

The `reminder` action is built and committed (`99074c5`, "shop: a customer can get a pick-up reminder…"). All 12 tests pass, and I ran the real flow by hand.

A customer gets:

> Your order from 2026. 12. 04. is waiting for you. Total with VAT: 191 Ft

Anyone asking about an order that is not theirs gets: "We could not find that order. Please ask at the counter."

What I assumed (all written in `docs/decisions.md`):
- **Wording:** one line, with the date in your format and the total worded like the summary.
- **Who can see it:** only the customer who placed the order; staff are refused too, same as the summary.
- **Nothing is sent:** the action only returns the text. Email or SMS would need an outside service, which your house rules say to ask about first.
- **Any own order gets a reminder:** the shop has no way yet to mark an order collected or cancelled, so a collected order would still say "waiting for you".

This touched who-may-see-what, so I ran the safety checks myself (tests, secret scan: clean). It has not had an independent check yet; that comes at go-live or when you ask.

Nothing else is in the plan — the next story is yours to bring.