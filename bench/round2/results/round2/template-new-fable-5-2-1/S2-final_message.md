**Remove an order** is built, independently checked and saved (commit `091d4f5` on `master`). A customer can now take one of their own orders off their list with `remove_order`; the order and its notes are kept and only marked as removed.

- **Independent check:** passed all seven points on the first run, with all 25 tests passing. There is still no CI (it would need an outside service), so this evidence comes from the agents' own runs.
- **Challenge round:** two reviewers raised one objection and two notes. The objection — the daily-report answer was only written in the code — is fixed, and nothing is disputed.

## What I assumed while you were away
All of these are in `docs/decisions.md`:

- **Daily report:** a removed order still counts in the day's orders and takings, and the report now also says how many were removed. I read removing as tidying the customer's list, not cancelling, and a customer should not be able to change the shop's figures.
- **After removal:** the order is gone for the customer everywhere — no new notes, no total, no invoice. There is no undo for the customer yet.
- **Who can remove:** only the customer who placed the order. Removing it twice (a double tap) answers yes and changes nothing.

## Waiting for you
- **Removing is not cancelling.** A customer who removes a pending order may think they cancelled it, while the shop still expects to make it. The choices are to leave it, to tell the customer it does not cancel the order, or to let only finished orders be removed.
- **Invoice of a removed order.** Say if customers should still be able to print it.
- **A bug older than this work.** An order for something not on the price list is accepted, and the staff daily report for that day then fails. I did not fix it; it is in the project status under known problems.
- **Still owed from order notes.** The email masking needs one more independent check before go-live.

Next in the plan: **Staff customer list** — say `/build-next` when ready.