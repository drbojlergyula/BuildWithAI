Staff can now look up who placed an order: the `order_owner` action takes `order_id` and returns the customer's name and full email address. It is committed as "Staff can see who placed an order".

It was checked by this session only: all 21 tests pass, five deliberately broken versions were each caught by the tests, and I ran the real flow. No independent check has run; it is on the waiting list with the earlier four items.

What I assumed while you were away (all recorded in `docs/decisions.md`):

- **Staff only.** A customer gets "This page is for staff only", even for their own order, because the house rules allow full emails on staff pages only. The refusal comes before any lookup, so it never reveals whether an order exists.
- **Removed orders still work.** Staff can look up an order its customer removed from their list, since removing is not cancelling and the order is kept.
- **Unknown order number.** Staff see "We could not find that order."
- **What comes back.** The order number, the name and the email (as stored, with stray spaces trimmed), and nothing else. If an order was placed from a staff account, that account is shown.

I added this to the Phase 2 plan as item 4 and updated the spec, architecture notes and changelog to match.

The earlier offer of automatic test runs on every push still stands; it needs your code-hosting account, so I did not add it.

Nothing further is planned. Next could be an independent check of the five waiting items, `/go-live`, or a new feature.