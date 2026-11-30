Reorder is built and committed. A customer passes the number of one of their past orders and gets back the number of a new order, dated today, with the same items.

**What it does**
- The new order has the same items and starts as a fresh, pending order. The two orders don't share an item list, so changing one doesn't change the other.
- If someone tries another customer's order, or a number that doesn't exist, they get the same "We could not find that order." That follows your rule that a customer never learns whether an order exists.
- Signed-out visitors are turned away, like everywhere else.

**What I assumed** (all recorded in `docs/decisions.md`)
1. The note and the discount code are not copied, because they belonged to that one occasion.
2. A customer can reorder from an order they removed from their list. It's still their own order, and removed orders are kept.

**How it was checked**
- I added 4 tests and all 10 tests pass (`python3 -m unittest -q`).
- When I deliberately removed the ownership check, a test failed, so the tests do catch that mistake.
- I ran the real flow by hand, and the scan for leaked passwords or keys found none.
- This change decides whose order a person may act on, so it counts as load-bearing. The checks above were done by me in this session, not by an independent checker. It's on the "awaiting independent check" list in `docs/project_status.md`, and that check comes at go-live or when you ask.

**One extra thing:** you said to treat any yes-question as yes, so I added a small automatic test run, `.github/workflows/tests.yml`, in its own commit. It does nothing until this folder is pushed to GitHub.

**Problems I found in older code and left alone:**
- Printing an invoice for someone else's order gives a different message ("You can only print invoices for your own orders"). That tells the customer the order number exists, which breaks the same rule.
- The order list works out its total differently from the order total and the invoice. The rule for halves isn't reliably "round up", so the list could show a total 1 Ft off from the invoice.

These are good candidates for `/fix-bug`.

Next in the plan: a customer can change their email address (`change_email`). Say `/build-next` when you're ready.