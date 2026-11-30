Staff can now look up who placed an order. The new action is `order_owner`: staff give it an `order_id` and get back the customer's name and full email address. It's saved as commit `8a78f64`.

**What it does**
- **Staff only.** Showing full email addresses on staff pages is allowed by your house rules. Customers never see them.
- **Customers are always refused,** even for their own order. They get the same answer whether the order exists or not, so they can't use it to find out which order numbers are real.
- **Removed orders still work.** If a customer removed an order from their list, staff can still see who placed it, because the bakery still has it.
- **Mistyped or missing order numbers** get a plain "We could not find that order." Nothing crashes.

**How it was checked**
- All 42 tests pass, 11 of them new.
- I broke the staff check on purpose, and separately made the email come back hidden. The new tests failed both times, so they really catch those mistakes.
- The scan for passwords or keys accidentally left in the code found nothing.
- The independent checker passed it with two warnings. Both came from an older gap: an order could be saved under a broken account id. That could crash the new lookup, or show the wrong customer's email. I fixed it at the source: orders can only be placed by a real account, and a broken account id now matches no one. I added tests for both, but only I have checked that fix; the independent checker hasn't re-run on it.
- The tests have never run on GitHub, because the project isn't on GitHub yet.

**What I assumed** (all written in `docs/decisions.md`)
1. Customers can't use this action even for their own order, since they already see their own details.
2. Removed orders still show who placed them.
3. If an order was placed by a staff member, it shows that staff member.
4. If the customer's account is missing, it says "We could not find who placed that order."
5. You asked for a specific, complete feature, so I added it straight to the list of built features. I didn't plan it as a separate phase first.

I also updated the changelog, the progress page and the architecture notes.