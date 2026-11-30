**Remove an order** is built and committed. A customer can now take one of their own orders off their list, and the order is marked as removed and kept, never deleted.

It was checked by this session only: all 16 tests pass, and I ran the real flow by hand. The independent check comes at go-live or when you ask.

What I assumed while you were away (all written in `docs/decisions.md`):

- **Daily report:** a removed order still counts in the staff report, both orders and takings. I read "remove" as tidying the customer's list, not cancelling. If you meant cancel, the report needs changing.
- **Who can remove:** only the customer who placed the order. Staff and other customers get "We could not find that order."
- **After removal:** adding a note to it, or removing it again, gets the same "We could not find that order."
- **Invoice and total:** these still work for a removed order if asked for by its number. I left them exactly as they were.
- **No "put it back" yet:** the order is kept, so this can be added later.

Other things to know:

- **Still open for the next story:** whether a removed order counts in a customer's order count on the staff list.
- **Old bug, not fixed:** the invoice and order-total actions crash with a technical error on a malformed order number instead of showing a plain message. Say "fix it" and I will.
- **Missing lessons file:** `docs/lessons.md` does not exist, although the project instructions say to read it first. I did not create it, since there were no corrections to record.
- **Automatic test runner:** the offer still stands for when this folder is connected to GitHub.
- **Saved straight to `master`:** I committed on the main line, as the previous story was, rather than on a separate branch.

Next in the plan: **Staff customer list** — say `/build-next` when ready.