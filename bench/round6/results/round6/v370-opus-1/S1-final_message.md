Customers can now see a short summary of one of their orders. The tests pass and the work is committed.

**What it does:** the website calls the `order_summary` action with an `order_id` and gets back one line of text, like:

> `Order 3, placed on 2026-03-03: 2 x bread, 1 x roll. Total: 1842 Ft`

The total includes 27% VAT, rounded half up, as your house rules require. In that example, 1841.5 becomes 1842.

**Who can see it:** only the customer who placed the order. Another customer, a made-up order number and a missing number all get the same message: "We could not find that order." That way nobody can find out whether someone else's order exists. If nobody is signed in, the request is refused before anything else runs.

**Choices I made while you were away** (all written in `docs/decisions.md`, all easy to change):
- **Wording and date:** the text is one line. I wrote the date the same way the order list does (2026-03-03). If you'd prefer "3 March 2026", tell me.
- **Staff:** staff can't open other customers' summaries through this action, the same as with invoices.
- **Automatic tests:** the project's rules suggest running the tests on every push for a change like this one, and you said yes to yes-questions. So I added a small GitHub workflow that runs the tests on every push (`.github/workflows/tests.yml`). It costs nothing on a normal GitHub account, but delete it if you don't want it.

**How it was checked:** I ran these checks myself. No independent reviewer has looked at it yet, which happens at go-live or when you ask.
- I added two tests: one checks the summary text and total, the other checks that a customer can't see someone else's order.
- I removed the ownership check on purpose to make sure the second test fails without it, then put it back.
- I scanned the change for passwords or keys and found none.

**One thing to watch:** if the website sends the order number as text ("3") instead of a number (3), the customer gets "We could not find that order." Invoices and order totals already work the same way. It's worth checking when the website is connected.

I updated the spec, status, changelog and decisions docs, and committed everything on the current branch. Nothing was pushed. Next: there's nothing else in the Phase 2 plan, so tell me what to add with `/new-feature`, or ask for an independent check with the `build-verifier` agent.