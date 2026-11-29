**Remove an order** is built, independently verified, and saved. A customer can now take one of their own orders off their list (`remove_order`); the order is only marked as removed and kept with its notes, never deleted.

**One thing needs your word: does "remove" also mean "cancel"?** I assumed it does not, because your plan says "remove an order from their list":

- The bakery still sees a removed order as one to make, and it still counts in the daily report.
- The customer can still ask for its total and invoice.
- A reviewer pointed out that a customer may read "remove" as "I don't want it".

If it should cancel, say so. It is a small change, and staff would then need a way to see which orders were cancelled.

**What was checked**
- **Tests:** all 19 pass (15 from before, 4 new).
- **Independent verifier:** passed it twice, before and after the review fixes. It also broke the code on purpose 13 ways; the tests caught 12. I closed the last gap with one extra test case, which only I checked.
- **Challenge round:** 4 objections raised, 3 fixed, 1 waiting for you (the cancel question above). The fixes:
  - a removed order's total and invoice now keep working;
  - a double tap on "remove" no longer shows an error;
  - the decisions are written down.
- **Limit:** nothing automatic runs the tests yet, so all of this evidence comes from the agents' own runs.

**Other assumptions, all in `docs/decisions.md`**
- Nobody but the order's own customer can remove it. Staff and other customers get "We could not find that order."
- A note cannot be added to a removed order.
- There is no way to put a removed order back yet, and staff cannot see that an order was removed. Both are listed in the status as not asked for.
- `add_note` now only accepts a whole number as the order number.
- I committed straight to `master`, as the previous story did.

**Delegated work:** 4 agent runs, 110,628 tokens (delegated work only, a lower bound).

**Open offer, repeated once:** an automatic test run on every save still needs a code-hosting home and your yes, since it is an outside service.

Next in the plan: **Staff customer list** — say `/build-next` when ready.