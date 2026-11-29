The staff page listing all customers (`list_customers`) is built. It's committed on a new branch, `list-customers`, which starts from `remove-order`. All 26 tests pass, including 5 new ones for this page.

**What it does:** staff call `list_customers` and get each customer's name, email and how many orders they have. If a customer or a signed-out visitor tries it, they get "This page is for staff only." and no data.

**One change from the plan:** the plan said to show each customer's email. Your first rule says never to show a full email to anyone, so the page shows it masked, like `a***@example.com`. If staff really need full addresses, that needs a decision from you about the rule.

**What I assumed:**
- **Staff accounts are left out.** The page lists customers only.
- **Removed orders still count.** When a customer removes an order it is only hidden from their own list and is kept, so it counts towards their total. The daily report already counts removed orders the same way.
- **Odd email addresses are fully hidden.** If an address has no `@` or nothing before it, the page shows just `***` rather than risk showing part of the real address.
- **New branch from `remove-order`.** Earlier features each got their own branch, so I did the same. Nothing is merged into `master` or pushed.

The masking is in a small helper (`mask_email` in `app/views.py`), so other pages can use it later.

That was the last item on the plan.