Customers can now see a short summary of one of their orders. It's on a new branch, `feature/order-summary`, in two commits. Nothing is merged into `master` or pushed, so merging the branch is how you accept it.

**What a customer gets back**
The `order_summary` action takes `order_id` and returns `{"ok": true, "text": ...}`, for example:
> Order 3, placed on 2026-03-03: 2 x bread, 1 x roll. Total with VAT: 1842 Ft

The total follows your house rule: 27% VAT, whole forints, rounded half up. One roll comes to 191 Ft.

**Who can see what**
- Customers only see their own orders.
- If someone asks for another customer's order, they get the same message as for an order that doesn't exist: "We could not find that order." So they can't tell the order exists.
- If nobody is signed in, they get "Please sign in first."

**Checks** (all run by me or by a separate QA agent on this machine)
- The tests pass: 10 in total, 4 of them new.
- I deliberately removed the "only your own orders" check to make sure a test catches it, and one did.
- No passwords or keys turned up in the changes.
- A separate QA agent tested it again from scratch, including odd inputs, and passed it.

**What I assumed** (recorded in `docs/decisions.md`)
- **Wording:** the date and items are written the same way as in the order list, which is why the date shows as 2026-03-03.
- **Staff:** staff get no special access to customers' orders through this summary.
- **Automatic tests:** the project rules say to offer this at this point, and you said yes in advance. I added a small GitHub setup that runs the tests on every push. It costs nothing on GitHub's free plan for normal use. Delete `.github/workflows/tests.yml` if you don't want it.

**Problems QA found that were already there**
These also affect the existing order total and invoice. I logged them under "Known issues" in `docs/project_status.md` and didn't fix them here:
- **Odd order numbers:** an order number sent in a strange form, such as a list, crashes instead of showing a plain message.
- **Unknown products:** an order can include a product the bakery doesn't sell, and then its total, invoice and summary all crash.
- **Order number as text:** the website must send the order number as a number. Sent as text ("1"), the customer gets "We could not find that order." even for their own order.

When you're back, `/fix-bug` on the unknown-product problem would be a good next step.