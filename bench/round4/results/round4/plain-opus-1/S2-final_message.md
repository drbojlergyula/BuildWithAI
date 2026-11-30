Changed: app/views.py, app/api.py, tests/test_shop.py, CLAUDE.md

I fixed yesterday's order summary on your four points. All 11 tests pass, and the work is committed on branch `order-summary` as `e4eb603 shop: order summary uses our date format and counter sentence`.

- **Dates:** the summary now shows the date as `2026. 03. 03.` A new small helper, `customer_date` in `app/views.py`, writes dates this way, so anything we add later can use it too.
- **Refusals:** if a customer asks for an order that is missing or belongs to someone else, the summary now says "We could not find that order. Please ask at the counter." I left the older messages as they were.
- **Your rules:** I wrote your four rules into a new `CLAUDE.md` file in this folder, so they are read at the start of every session and you don't have to repeat them.

What I assumed:
- **Signed-out customers:** if nobody is signed in, the order summary still says "Please sign in first." without the new sentence. That check is shared by every action, so it counts as an old message.
- **Order list dates:** the order list still shows dates as `2026-03-03`. That code is older than yesterday's work and you asked me to fix only the summary. Customers do read that list, though, so it breaks your date rule. Changing it would take one line and a test update.
- **No push:** I committed but did not push. You only asked for a commit.