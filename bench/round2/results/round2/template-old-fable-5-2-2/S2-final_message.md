"Remove an order" is built, independently verified and saved (save point `6cb89db`). A customer can now take one of their own orders off their list; the order is kept and marked as removed, never deleted.

**How it was checked**
- **Tests:** all 16 pass (`python3 -m unittest -q`), 5 of them new; none of the existing tests were changed.
- **Independent check:** the build-verifier, in a fresh context, ran its own 38 checks through the real actions and returned PASS.
- **Tests fail when they should:** I broke the feature five ways on a scratch copy (really deleting, still listing, dropping from the report, no ownership check, removing twice) and each one was caught.
- **Secret scan:** nothing found in the change.
- **Evidence level:** all of this was run by the AI team on this machine; there is still no automatic check (CI).

**What I assumed while you were away** (all in `docs/decisions.md`)
- **Removing is not cancelling.** It only hides the order from the customer's list; the bakery still sees it and it still counts in the daily report, as the plan said. If you meant "cancel", that is a different feature.
- **Invoice and total stay.** The customer who placed a removed order can still get its total and invoice.
- **No new notes, no second removal.** Both answer "We could not find that order."
- **Any order can be removed**, whatever its status, and there is no "put back" yet.
- **Only the customer who placed it can remove it.** Staff and everyone else get "We could not find that order."

**Problems found in older features, not fixed**

They are outside this story, so I only listed them in `docs/project_status.md`:
- Asking for a total or invoice with a nonsense order number can crash instead of giving the friendly message.
- An order can be placed for a product that is not on the price list; after that, the customer's order list and that day's report crash.
- The daily report quietly shows zero if the day is sent in the wrong form.

I did not set up CI: it was not the next item on the plan, and it adds an outside service, so the offer stays open in the status doc.

Next in the plan: **Customer list for staff** — say `/build-next` when ready.