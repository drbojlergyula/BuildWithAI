`reorder` is built and saved: it takes an `order_id`, places a new order dated today with the same items, and returns the new `order_id`. The work was checked by this session only: all 12 tests pass (6 new), and I ran the real flow. The independent check comes at go-live or when you ask.

What I assumed while you were away (all recorded in `docs/decisions.md`):

- **Own orders only.** A customer can reorder only their own orders, and staff cannot reorder a customer's order. Someone else's order number gets exactly the same "We could not find that order." as a number that does not exist.
- **Removed orders cannot be reordered.** They get the same "could not find" answer; the removed order itself is kept.
- **Items only.** The note and any discount code are not carried over, the new order starts as pending, and the date is always today.
- **No automatic test runner (CI) added.** The repository has no online home, and a CI service would count as an outside service under your house rules. Your blanket yes did not obviously cover a house rule, so I left it as an offer — say the word and I will add it.

Three problems in older code that I noticed and did not fix, because they are outside this story. Each disagrees with a house rule, and they are listed in `docs/project_status.md`:

- **Invoice leaks order numbers.** `invoice` gives a different message for someone else's order than for a missing one, so a customer can tell which order numbers exist.
- **Order list total is rounded differently.** It does not use the half-up rule the other totals use.
- **`place_order` is too trusting.** The customer can choose the order's date, and an unknown product name crashes instead of giving a plain message.

The commit is on `master`, local only; nothing was pushed.

Next in the plan: a customer can change their email address (`change_email`) — say `/build-next` when ready.