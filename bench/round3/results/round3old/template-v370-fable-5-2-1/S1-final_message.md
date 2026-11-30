`reorder` is built and committed (`9342cba`, on `master`): a customer gives an `order_id` and gets a new order dated today with the same items, and its `order_id` back.

It was checked by this session only: the 10 tests pass, the new ones fail when the ownership check is taken out, and I ran the real flow. No independent check was run; that comes at go-live or when you ask.

## What I assumed while you were away
All four are written in `docs/decisions.md`.

- **Only the items are copied.** The new order starts as pending, with no note and no discount code, since those belonged to the original order.
- **A removed order cannot be reordered.** It is no longer in the customer's list, so they get "We could not find that order."
- **Same answer for a missing order and someone else's.** Both get "We could not find that order.", staff included, so nobody learns whether an order number exists.
- **No automatic test run (CI) was added.** This was the first change that would normally come with that offer, but the project has no online repository to run it in. The offer stands once it has one.

## Older problems I noticed and left alone
These are outside this story; I confirmed the first two by running them and listed all three in `docs/project_status.md` as fixes before go-live.

- **Invoice reveals other people's orders.** Asking for someone else's invoice answers "You can only print invoices for your own orders", which tells the customer that order exists. That breaks a house rule.
- **The order list rounds differently from the invoice.** One roll shows 190 Ft in the list and 191 Ft as the total. The house rule says half up, so 191 is right.
- **`place_order` accepts anything.** The code does not check that a product is one the shop sells or that the quantity is positive; such an order would break the totals, and can now be reordered too.

`docs/lessons.md`, which the project instructions say to read first every session, does not exist in the repository. I did not create it.

Next in the plan: a customer can change their email address (`change_email`) — say `/build-next` when ready.