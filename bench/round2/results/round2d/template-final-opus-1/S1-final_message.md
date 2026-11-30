Customers can now add a note to their order, and the order list shows it. All 16 tests pass (10 of them new), and I tried it end to end with a sample order.

**How it works**
- `add_note` takes `order_id` and `note`. Only the customer who placed the order can add a note to it. Anyone else is told "We could not find that order." I checked that this test fails if the ownership check is removed.
- `list_orders` now shows a `notes` list with each order, oldest first, or an empty list if there are none.
- A blank note is refused with "Please write something in your note."

**Your two rules**
- Both are now in `docs/house_rules.md`, with a line each in `docs/decisions.md`.
- Because of the "never delete" rule, a second note is added after the first one and never replaces it.
- Because of the email rule, if a customer types an email address in a note, it shows as a***@example.com. The note itself is still kept exactly as they wrote it.
- Nothing in the shop showed a full email address before today, so nothing else had to change.

**What I assumed** (each is recorded in `docs/decisions.md`, marked ASSUMED)
- A note can be up to 500 letters.
- Staff can't add notes to customers' orders. That could be a later feature.

**Also done**
- The plan for the next two jobs is in `docs/project_status.md`. I noted there that "remove an order" must only mark the order as removed and keep it. I also noted that the staff customer list must show emails masked.
- I added a small setup that runs the tests automatically every time the code is pushed to GitHub (CI). The project rules say to offer this, and you said yes to all offers. Nothing has been pushed, so it hasn't run yet.
- `docs/lessons.md` was missing even though the project instructions load it, so I created it empty.
- Everything is saved on a new branch called `order-notes`, not on `master`, so you can look it over before it goes into the main version. Nothing was pushed.

These checks were run by me only. The independent check comes at go-live, or sooner if you ask for one.

**Before the staff customer list:** I'll need to know whether removed orders count in "how many orders they have". My default would be to leave them out.

Next in the plan: letting a customer remove an order. Say `/build-next` when you're ready.