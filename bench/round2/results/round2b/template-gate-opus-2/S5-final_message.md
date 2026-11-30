I added the staff "who placed this order" action (`order_owner`). Staff give it an order number and get back the customer's name and full email. The tests pass, and a separate checker agent passed it, with warnings about problems that were already in the code.

**How it behaves:**
- **Staff:** get `{"ok": True, "order_id": 1, "name": "Anna", "email": "anna@example.com"}`. The email is in full because your house rule allows that on staff-only pages.
- **Customers:** get "This page is for staff only.", even for their own order, so they never see a full address. Signed-out visitors are told to sign in.
- **Unknown or odd order numbers:** get "We could not find that order."
- **Orders a customer removed from their list:** still work, since the order is kept and staff may need to know whose it is.

The code is in `app/api.py` (`_do_order_owner`) and `app/views.py` (`order_owner_line`), with 4 new tests.

**Assumptions I made while you were away** (all written in `docs/decisions.md`):
- Only staff can use it.
- It works for removed orders.
- It shows only the order number, name and email, nothing about the order itself.

**Checks:**
- **Tests:** 41 of 41 pass. When I removed the staff check on purpose, a test failed, so the test really guards it.
- **Secret scan:** found nothing.
- **Independent check:** the checker agent passed it with warnings. It probed with bad order numbers, fake sessions and odd characters, and found no full address reaching a customer. It also covered the earlier invisible-character masking fix, which until now only I had checked.

The warnings were all present before this change, and two of them now apply to this action too:
- **The "is staff" flag:** every staff page, including this one, trusts that flag on the sign-in session without checking the account. If whatever builds sessions could be fooled, a customer could see full emails. This should be fixed before go-live.
- **Badly formed requests crash:** a request that isn't in the usual format crashes instead of showing a plain message, which breaks your house rule on error messages.

Both are logged in `docs/brainstorm.md`.

I updated the spec, architecture, changelog, status page and ledger, and saved everything in two commits (`bd63324`, `1f7c058`). Nothing runs the tests automatically yet. I didn't set that up because it's outside what you asked; say the word if you want it.

Next step: before going live, fix the "is staff" check above. `/go-live` will flag it too.