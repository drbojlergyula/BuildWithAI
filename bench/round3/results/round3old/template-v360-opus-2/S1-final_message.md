Customers can now order the same things again. The new `reorder` action takes an order number, makes a new order dated today with the same items, and gives back the new order's number. It passed an independent check and a challenge round, and it's committed on `master` as `bc9e003`.

**What it does**
- A customer can only reorder their own orders. Asking for someone else's order gets the same "We could not find that order." as a number that doesn't exist, so nobody learns whether an order number is real.
- The old order stays exactly as it was. Only the items are copied: the note isn't, and the new order starts as pending.

**What I decided on your behalf** (each one is in `docs/decisions.md` marked ASSUMED, easy to change):
1. **Removed orders can't be reordered.** The customer no longer sees them in their list, so they get "We could not find that order."
2. **Staff can't reorder for a customer.** This phase is customer self-service.
3. **Items no longer on sale:** if an old order has one, nothing is placed and the customer sees "Sorry, some of those items are no longer on sale." I chose this over quietly placing part of the order.
4. **Automatic test runs:** you'd said yes in advance, so I added a small workflow that runs the tests every time code is pushed. It's in `.github/workflows/proof.yml`.

**How it was checked**
- **Tests:** 6 new tests, 12 in total, all passing. I also made sure the key ones fail when the "only your own orders" check is broken on purpose.
- **Independent check:** a separate checker tried 10 cases (own order, someone else's, removed, signed out, staff, odd inputs) and found nothing wrong with `reorder`. Its secret scan came back clean.
- **Challenge round:** two separate reviewers each looked from a different angle. They raised 3 small points; I fixed all 3 and the checker passed it again. None were disputed, so nothing needed your ruling.
- **Not yet independent:** all of this ran in my own environment. The automatic test run only counts as independent proof after the code is pushed and the "proof" check turns green on GitHub. I haven't pushed anything.

**Problems found in older code** (not fixed, since this task was only reorder; listed under follow-ups in `docs/project_status.md`). Two of them break your house rules:
- **Invoices:** asking to print an invoice for someone else's order says "You can only print invoices for your own orders." That tells them the order number exists.
- **Order list totals:** the total in the order list isn't always rounded half up. The invoice total uses the correct rounding.
- **Smaller issues:**
  - Orders can be placed for products that aren't on the price list, and such an order then breaks the order list.
  - A malformed order number causes a crash instead of a plain message.

The two house-rule issues are probably worth a `/fix-bug` before you go live.

Next in the plan: **a customer can change their email address** (`change_email`). Say `/build-next` when you're ready.