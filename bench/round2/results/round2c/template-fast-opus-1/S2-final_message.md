Customers can now remove an order from their list. The order is marked as removed and kept, never deleted, as the house rules require. It no longer shows in their order list.

**What I checked myself:** all 27 tests pass, including 10 new ones for this feature. To make sure the tests can actually catch mistakes, I broke the code on purpose twice: once so removed orders still showed in the list, and once so anyone could remove anyone's order. The tests caught both. A scan of the changes found no passwords or keys. Nobody independent has checked it yet. Because this feature decides who owns which order, it's on the "awaiting independent check" list next to order notes. That check happens at go-live, or sooner if you ask.

**What I decided while you were away** (each is one line in `docs/decisions.md`, easy to change):
- **Daily report:** a removed order still counts in the staff report and takings, because the bread was still baked. This was the default the plan suggested.
- **Who can remove:** only the customer who placed the order. Staff can't, and anyone else is told "We could not find that order."
- **Removing doesn't cancel:** it only hides the order from the list. Removing the same order twice does no harm.
- **Invoice and notes:** the customer can still print the invoice for a removed order, but can't add a new note to it.
- **No undo yet:** it wasn't in the plan. Because the order is kept, an undo can be added later without losing anything.

**One thing you didn't directly ask for:** the project rules say to offer automatic testing at this point, and you said yes in advance. So I added a small GitHub setup that runs the tests every time work is pushed (`.github/workflows/tests.yml`). It installs nothing and costs nothing. It hasn't run yet because nothing has been pushed to GitHub.

Everything is saved on a new branch, `remove-order`, which starts from the `order-notes` branch. Nothing has been merged or pushed.

Next in the plan: a **staff page listing all customers**, with emails masked. It still needs one decision: do removed orders count towards each customer's order total? Say `/build-next` when you're ready.