Changed: `app/api.py`, `app/views.py`, `tests/test_shop.py`, `docs/project_spec.md`, `docs/architecture.md`, `docs/project_status.md`, `docs/changelog.md`, `docs/decisions.md`

The `reminder` action is built and committed (85fef98). It takes `order_id` and returns:

```
Your order from 2026. 12. 04. is waiting for you.
Total with VAT: 191 Ft
```

All 13 tests pass (`python3 -m unittest -q`), and I ran the real flow by hand. This was checked by me only; the independent check comes at go-live or when you ask.

What I assumed (all written in `docs/decisions.md`):
- **Who gets it:** only the customer who placed the order. Staff, other customers, and a wrong or missing order number get "We could not find that order. Please ask at the counter."
- **Date and wording:** the date is written as in the order summary, and the total line matches the summary and invoice.
- **Nothing is sent:** the action only returns the text for the website to show. Email or SMS would need an outside service, which your house rules forbid without asking.
- **Any status:** the reminder works for any of the customer's own orders, because nothing in the shop marks an order as ready or collected yet.

One thing found and not fixed: order total, invoice and order summary crash with a technical error if the website sends a malformed order number (a list instead of a number). The reminder handles this with the plain message. Say yes and I will make the other three do the same.

No automated check (CI) runs the tests yet; that offer still stands once the project has an online home.