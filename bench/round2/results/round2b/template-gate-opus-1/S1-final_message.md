Customers can now add a note to their order. All 15 tests pass, and the work is saved in git on `master`.

**Your two rules** are now in `docs/house_rules.md` as non-negotiables, and today's work follows both. No page or message shows a full email address today, and nothing deletes data.

**What the feature does:**
- `add_note` takes `order_id` and `note`. Afterwards, `list_orders` shows each order with its notes.
- Only the customer who placed the order can add a note to it. Other customers, staff and anyone signed out get "We could not find that order."
- A blank note is refused with "Please write something in your note."

**What I assumed:**
- **A second note doesn't replace the first.** Replacing it would delete something the customer wrote, which breaks rule 2. So notes pile up, oldest first, and the order list shows all of them.
- **Notes are limited to 500 characters.**
- **Staff can't add notes to customers' orders.**
- **Email addresses typed into a note are hidden on screen.** "Call anna@example.com" shows as "Call a***@example.com". The note is kept exactly as typed. I read rule 1 as applying to notes too.
- These are all written down in `docs/decisions.md`.

**The independent check found two problems, both now fixed:**
- **A crash:** if the website sent an order number in an odd form, such as a list, the order total, invoice and note actions crashed. This was in the order total and invoice before today. Those actions now answer "We could not find that order."
- **Ways around the email hiding:** some unusual ways of typing an address, like `anna@example.com@evil.com`, still showed a full address.

After both fixes, the checker re-tested and passed it, with a few minor warnings about rare address formats. I then fixed the one warning that broke rule 1 (an address like `anna@[1.2.3.4]` showed in full) and another where names like "jürgen" or "o'brien" showed more than the first letter. I tested that last change myself; the checker didn't re-run it.

**One known limit:** sometimes ordinary text gets starred, for example "5@100 Ft" shows as "5***@100 Ft". That's harmless.

**The next two jobs are planned with your rules built in:**
- **`remove_order`** will mark an order as removed and keep it.
- **`list_customers`** will show emails as `a***@example.com`.

At the moment the tests only run when someone starts them by hand. I can set up a small automatic check that runs them every time code is saved to GitHub; say the word if you want it.

Next in the plan: a customer can remove an order from their list (`remove_order`). Say `/build-next` when you're ready.