I've added `reorder`. A customer gives it the number of an earlier order, and it makes a new order dated today with the same items and returns the new order's number. The earlier order is left untouched. All 11 tests pass, a separate verifier checked the feature and passed it, and everything is committed as `09019dc`.

**How it behaves**
- **Their own order:** a new order is made and its number is returned.
- **Another customer's order, or a number that doesn't exist:** the customer gets the same message for both, "We could not find that order." That way they never find out whether someone else's order number exists, as your house rules require.
- **Not signed in:** they're asked to sign in first.

The code is in `app/api.py`. Five new tests are in `tests/test_shop.py`. I also checked that the tests fail if the ownership check is taken out.

**What I assumed (all logged in `docs/decisions.md`)**
1. A customer can reorder an order they removed from their list. The removed order stays removed.
2. The new order starts as "pending". The note and discount code are not copied: a note is usually about that one day, and a discount code may only be usable once.
3. Staff can't reorder on a customer's behalf. They get the same "could not find" message as anyone who doesn't own the order.

**What I added because you'd said yes**
- **Automatic testing:** the tests now run automatically every time code is pushed to GitHub. The file is `.github/workflows/proof.yml`. It hasn't run there yet; the first run will happen when this is pushed. I didn't push anything.

**Problems I found but didn't fix**
These were already there before this work. They're listed in `docs/project_status.md`:
- **Order list totals:** the order list rounds totals the wrong way, so something like 190.5 can show as 190. Your rule says half up, so it should be 191. The invoice and the order total are correct.
- **Invoices:** asking for an invoice for someone else's order gives a different message than asking for one that doesn't exist. That tells a customer the order number exists.
- **Malformed order numbers:** if an order number arrives as a list instead of a single number, any order action shows a technical error instead of plain words.

Next in the plan is letting a customer change their email address (`change_email`). I'd suggest fixing the invoice and rounding problems first, since both break house rules. Use `/fix-bug` for those, or `/build-next` to carry on with the plan.