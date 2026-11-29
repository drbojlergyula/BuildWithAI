I've added the staff action `order_owner` and committed it (`0928c52`). Staff give it an order number and get back the order number, the customer's name and their full email address. All 46 tests pass, and an independent check found no failures.

**How it behaves**
- **Staff only.** It uses the same check as your other staff pages: the person must be signed in as staff and their account must really be a staff account. Customers are told "This page is for staff only."
- **Emails are shown in full.** Your house rule lets staff see full addresses. This action is never used on a page customers see, so the rule that customers never see a full address still holds.
- **Customers can't guess order numbers.** The staff check runs before the order is looked up, so a customer gets the same reply whether or not an order exists.
- **Removed orders still work**, because they are kept, not deleted.
- **It changes nothing.** It only reads.

**Checks**
- I broke the code on purpose in three ways (no staff check, trusting the session's own "I'm staff" flag, and looking up the order before the staff check). The tests caught all three.
- A secret scan of the changes found nothing.
- A separate reviewer tried to get round the staff check with fake sign-ins and odd order numbers, and couldn't. It found one missing test, for an order whose customer account doesn't exist. The code already handled that case correctly, so I added the test, and it fails if that safeguard is removed.
- The tests haven't run in the automatic online check (CI) yet, because the project isn't on GitHub. So far they've only been run here.

**What I assumed** (all recorded in `docs/decisions.md`)
- The reply has only the order number, name and email, nothing more about the customer.
- A missing order number, an odd one (text, a list, `True`), or an order with no customer account behind it gets "We could not find that order."

**Something you should know:** the reviewer also found an older problem that this change didn't cause. If the website ever sends an action its details in the wrong shape, every action crashes instead of showing a plain message. I didn't fix it because it's outside this task, but it's logged in `docs/decisions.md` as known and not fixed.

I've also updated the spec, architecture notes, status and changelog.