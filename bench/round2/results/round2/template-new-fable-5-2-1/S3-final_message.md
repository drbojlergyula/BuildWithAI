The staff customer list is built, independently checked and committed. Staff now get each customer's name, masked email (`a***@example.com`), how many orders they placed and how many of those they removed; everyone else gets "This page is for staff only."

**Evidence** (all run on this machine by the agents, no CI):
- **Tests:** `python3 -m unittest -q` passes with 30 tests. Breaking the masking and the staff check on purpose made three of them fail, so they do catch the fault.
- **Independent check:** the verifier passed all six points twice, before and after the review round, attacking the masking with about 55 awkward emails and names the second time. The secret scan found nothing and no dependency changed.
- **Not checked:** how the website draws the page — the repository only has the action behind it.

**Challenge round:** 4 objections raised = 2 fixed + 0 for you to rule on + 2 notes carried.
- **Fixed:** the count included removed orders without telling you, so there is now a separate `removed` number beside it.
- **Fixed:** a name typed as an address with gaps (`anna@ example . com`) was shown in full; any name holding an at sign now shows as first letter and three stars.
- **Carried:** an email with an unusual domain (trailing dot, look-alike at sign, `anna@[1.2.3.4]`) shows only `a***`, without the domain.
- **Carried:** the list has no sorting or search.

Both reviewers and the verifier run on the same model, so they share blind spots.

**What I assumed while you were away** (all in `docs/decisions.md`):
- Staff accounts are not listed, and customers appear in the order they joined.
- `orders` counts every order the customer placed, including removed ones, matching the daily report.
- CI was not offered again: there is still no remote, and a hosted CI is an outside service under your house rules.

**One question for you:** should "how many orders they have" count only the orders still on the customer's list? It is built to show both numbers, so staff can read it either way.

**Two older problems I found and left alone** (recorded in the status doc):
- The invoice prints the customer's name as typed, so a name that is an email address shows in full to that customer. Say "fix the invoice name" to have it fixed.
- Whether someone is staff is read from the sign-in session, not looked up on the account, and anything that is not a real session makes an action fail with a technical error.

**Delegated work cost:** four agent runs — 105,576 tokens and about 4 minutes as the tool reported them.

Next in the plan: nothing — Phase 2 is finished. Before go-live, order notes still owes one independent check and the open questions in the decision log need your answers; `/go-live` runs the launch check when you are ready.