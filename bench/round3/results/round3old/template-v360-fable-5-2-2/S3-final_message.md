The staff page for one customer's orders (`customer_orders`) is built, independently checked and saved. All 43 tests pass (`python3 -m unittest -q`), run on this machine only — the automatic run on GitHub has not happened because nothing has been pushed.

**What it does**
- Staff give a customer number (`account_id`) and get the customer's name, full email address and every order they placed.
- Each order shows its date, items, total with VAT (rounded half up), status and note.
- Anyone who is not staff gets "This page is for staff only.", whatever number they try, so a customer cannot learn whether another customer exists.
- A number that matches no customer gives staff "We could not find that customer."

**What I assumed while you were away** (all in `docs/decisions.md`)
- **Staff check:** staff is decided by the account on file, not by what the session claims, the same as `change_email`.
- **Removed orders:** they are shown to staff, marked "removed".
- **Email:** only the current address is shown, not earlier ones.
- **Order of the list:** oldest first, like the customer's own list.
- **Staff accounts:** a staff member's number counts as "no such customer".
- **Customer number as text:** `"7"` sent as text is treated as not found, the same choice `reorder` made. If the website sends numbers as text, this needs changing.
- **Orders that cannot be priced:** an order for something no longer sold still appears, with no total and a sentence saying why, so it never hides the customer's other orders.

**Checks**
- The checker passed it twice, with warnings about older problems and small things now listed in `docs/project_status.md`.
- The two reviewers raised no objections and two notes: one fixed (the unpriced-order sentence), one carried to you (the text customer number).

**Fix before going live**
The three older staff pages (`list_customers`, `order_owner`, `daily_report`) still trust the session's "I am staff" flag. The checker showed that a customer whose session claims staff gets every customer's full email from the customer list. I left them alone because they are outside this story.

**Two things you did not ask for**
- The finished `change_email` work was sitting unsaved, so I committed it as its own save point first.
- The agent runs for `change_email` were never written into the ledger. I could not recover the figures, so the ledger says so instead of guessing.

Next in the plan: a customer can download everything we hold about them (`export_my_data`) — say `/build-next` when ready.