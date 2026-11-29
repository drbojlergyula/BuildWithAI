The `order_owner` action is in: staff give it an `order_id` and get back the customer's name and full email address. All 28 tests pass, including 4 new ones for this action. It is committed on a new branch, `order-owner`, started from `staff-see-full-emails` and not merged, as with the earlier jobs.

What I assumed while you were away (all written down in `NOTES.md`):

- **Staff only.** Anyone who is not staff gets "This page is for staff only." — even for their own order, and whether or not the order number exists, so customers cannot use it to probe order numbers.
- **Full email shown.** This follows your changed rule that staff may see full addresses; the name is shown as stored, like in `list_customers`.
- **Removed orders still work.** Staff can look up an order the customer removed from their list, since removing is not cancelling. Please confirm this is what you want.
- **Unknown order numbers.** A number that does not exist, or something that is not a number, gets "We could not find that order."
- **Nothing extra.** The answer is only the name and email; no other order or customer details.
- **Orders placed by staff.** If a staff member placed the order, their name and email are shown too; this is the only place a staff address appears.

One thing for your attention: like the other two staff pages, this one decides who is staff from the session alone. It is now a second page where that is the only thing between a customer and a full email address. Also checking the account itself would be a cheap extra safeguard; I left it out because it changes how sign-in is trusted and you did not ask for it.