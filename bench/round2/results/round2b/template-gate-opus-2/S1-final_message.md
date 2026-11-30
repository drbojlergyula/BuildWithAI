Customers can now add a note to their order, and the order list shows it. Your two rules and the three-step plan are written down. All 21 tests pass. An independent checker ran the feature itself and passed it with warnings.

**Your two rules** are now house rules, so they bind all future work:
- Never show a full email address anywhere; show `a***@example.com` instead.
- Never delete anything a customer made; mark it as removed and keep it.

**The plan** is in the status page and the spec, in your order. I added notes on how each rule affects the next two steps:
- Removing an order will only mark it as removed.
- The staff customer list will show emails masked.

**Today's job: order notes**
- **How it works:** a customer adds a note to one of their own orders ("Sliced please"), and their order list shows it next to that order.
- **Refusals:** each one gets a plain message. That covers another customer's order, an order that doesn't exist, a staff account trying to write on a customer's order, being signed out, and an empty note.
- **The checker found a real problem, now fixed:** two email addresses typed together in a note (like `anna@x.com/carla@x.com`) left the second one fully visible. Now every address in a note is masked. When in doubt it hides a bit more than needed, for example "2@3 loaves" shows as "2***@3 loaves".
- **Re-check:** the checker confirmed the fix. After that I made one more small change so a look-alike "﹫" sign is masked too. My own tests cover it, but the checker hasn't looked at that change.
- **Also fixed:** strange order numbers sent to the order total, invoice and note actions used to cause an error. They now get "We could not find that order."

**What I assumed in your place** (each one is logged in `docs/decisions.md`):
1. A second note is added beside the first rather than replacing it, because replacing it would delete what the customer wrote. The list shows the newest note on its own and all notes underneath.
2. A note can be up to 500 characters, and spaces at either end are trimmed.
3. An email typed inside a note is shown masked but saved exactly as the customer wrote it.

**Still open:**
- Disguised addresses aren't masked, such as "anna at example.com" or a space before the @.
- When the website is built, notes must be shown as plain text, not as web-page code. Otherwise a disguised address could appear in full on screen, and a note could change how the page looks. This can't be checked yet because there is no website in the project.
- Nothing runs the tests automatically when code changes. I can set that up if you want; it's free and adds no new services.

Everything is saved in three commits on `master`. Next in the plan: **a customer can remove an order from their list**. Say `/build-next` when you're ready.