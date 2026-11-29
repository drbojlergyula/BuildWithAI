The staff customer list is built, independently verified and committed (`11ce637`). That was the last item on the plan.

**What staff get:** `list_customers` shows each customer's name, masked email (`a***@example.com`) and number of orders. Customers and anyone not signed in are refused in plain words.

**How the checking went:** the independent verifier failed it twice before passing it on the third run, with warnings.
- **First failure:** an address stored with a look-alike @ and a space before it showed part of the name.
- **Second failure:** anything stored after the domain, such as a name or phone number, was shown as written.
- **Now:** only the first letter, three stars and the domain are shown. The third run threw 106 odd addresses at it and none leaked.
- **Evidence level:** all 23 tests pass, but every check was run locally by me or the verifier; nothing automatic runs the tests yet.

**Challenge round:** 5 objections raised = 3 fixed + 0 for you to rule on + 2 notes carried.
- **Fixed:** the text-after-the-domain leak, accented names sorting after Z, and two choices that had not been written down.
- **Notes:** an address stored with no @ at all shows only `a***` with no domain; the plan item had not yet been ticked (it is now).

Both reviewers and the verifier run on the same model, so they share blind spots.

**What I assumed while you were away** (all in `docs/decisions.md`):
- **Staff are not customers:** staff accounts are left off the list.
- **Only three things per row:** name, email and number of orders — no account number.
- **Name order:** capitals and accents do not move a name, so Ágnes stands with the A names. It is not the full Hungarian alphabet order.
- **Removed orders still count:** this follows "removing is not cancelling". Your open question — does "remove" also mean "cancel"? — now affects this count too.
- **A third verification instead of stopping:** both failures were email leaks with a clear fix.
- **No automatic test run added:** the project still has no code-hosting home; the offer stays open in the status.

**Known limits, not fixed:**
- Text glued straight onto the domain with dots or hyphens (`anna@example.com.anna`) cannot be told from a longer domain, so it is shown.
- In a customer's name (not the email column), an @ followed by a number is left unmasked, such as `anna@123`.
- Nothing checks an email address when an account is created.
- Both staff pages trust the sign-in as given and do not look the account up again.

Next in the plan: nothing — the plan is finished. The leftovers listed in `docs/project_status.md` are each a `/fix-bug`, or say `/new-feature` to add to the plan.