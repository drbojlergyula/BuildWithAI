Customers can now download everything we hold about them with `export_my_data`, which finishes the Self-service phase. It's saved as commit `ff4c318`, and all 43 tests pass.

**What the download contains:** their name, their email address and any earlier addresses, and every order of theirs, oldest first. Each order shows its date, status, items, note and discount code. Orders a customer removed are included and marked "removed from your list (we keep it)". A customer always gets only their own data, even if the request names another account or order.

**One thing for you to decide.** You asked for "their email", but your house rule says customers see every email address shortened (a***@example.com), "their own included". I treated your blanket "yes" as approval for routine steps, not as a change to a house rule. So the download shows the address shortened and says so plainly: *"For your safety, email addresses are shown shortened. Ask us at the counter if you need to check one in full."* If you want the full address in the download, say so and I'll add a one-line exception to the house rule. This is recorded in the decision log as parked for you.

**What I assumed (all in the decision log):**
- "Everything we hold" also covers earlier email addresses, removed orders and discount codes.
- Totals are left out, because they're worked out from today's prices rather than stored.
- Staff downloading their own data see their address in full.
- A note with line breaks can't pass for a new heading, and items that can't be read say so in plain words instead of breaking the download.

**How it was checked:** two independent checks and two reviewers. They raised five points, and I fixed four:
- The shortened address is now explained in the download.
- The discount code is now included.
- Odd items such as `"xy"` no longer show up looking like real items ("y x x").
- One docs sentence promised more than the code does, so I softened it.

The fifth point, order statuses showing the stored word (e.g. "pending"), I left as it is. The checks used the test suite, a scan for leaked secrets, and deliberately broken copies of the code to prove the tests notice. All of this was run by the agents on this machine; there's still no automatic test run on GitHub because the repository has no GitHub remote yet.

**Still open, listed in `docs/project_status.md`:**
- An email address a customer types into a note is shown as typed, not shortened, just as the order list already does. You decide whether the house rule covers notes.
- Wildly corrupted stored data (numbers thousands of digits long) can still break the download, as it already breaks the order list. A normal order can't cause this; the real fix is checking what `place_order` accepts.
- How the file looks once saved on a phone can only be checked when a web page exists.

Next step in the plan is going live. When you're back, `/go-live` runs the readiness check.